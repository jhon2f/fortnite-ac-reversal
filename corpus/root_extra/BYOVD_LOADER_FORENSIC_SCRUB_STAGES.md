Title: How the mapper loads rage_drv.sys while hiding the fact LnvMSRIO.sys ever existed

  STAGE 0  — pre-flight scrub (launcher.cpp:528-541)
    launcher walks a blocklist of known-BYOVD service names in SCM:
      WinMsrDev, LnvMSRIO, LenovoMSR, RTCore64, MsIo, Compal_Driver,
      gdrv, iqvw64e, ene, viragt64, zambesi_x64, WinRing0_1_2_0,
      dbutil_2_3, nigctl
    any that exist get stop+delete + their .sys files get DeleteFileW'd.
    reason: a stale SCM entry from a prior aborted run would trip
    CodeIntegrity AND re-registering the same service twice BSODs 0x1E.

  STAGE 1  — BYOVD load (launcher.cpp:544-551)
    CreateServiceW(name=L"WinMsrDev", binaryPath=deploy\LnvMSRIO.sys,
                   type=SERVICE_KERNEL_DRIVER,
                   start=SERVICE_DEMAND_START)
    StartServiceW(L"WinMsrDev")
    -> Lenovo-signed .sys loads normally through NtLoadDriver (no
       CodeIntegrity rejection — WHQL signed). The vuln is CVE-2025-8061
       which exposes arbitrary MSR R/W + physmem R/W via IOCTL. The
       device name is L"\\.\WinMsrDev".

  STAGE 2  — actual mapping (mapper/main.cpp + MsrShellcode)
    mapper/fw_updater.exe opens \\.\WinMsrDev (LnvMSRIODriver::Open).
    Then the LSTAR hijack dance (ShellcodeAsm.asm + MsrShellcode.cpp):
      1. Read IA32_LSTAR MSR 0xC0000082     (nt!KiSystemCall64 address)
      2. Build a usermode trampoline page: writes Rage payload into
         a kernel-exec region via LnvMSRIO's phys-write primitive
         (Superfetch walks the PFN DB to find a target PA).
      3. Overwrite IA32_LSTAR with pointer to our trampoline.
      4. Issue a syscall from usermode — CPU jumps into our stub
         instead of KiSystemCall64; stub runs DriverEntry at
         KernelMode/PASSIVE_LEVEL for our payload (rage_drv).
      5. Restore IA32_LSTAR to original value immediately after.
    net result: rage_drv.sys executes its DriverEntry entirely in-memory.
    NO service entry was created for rage_drv. NO on-disk .sys file was
    loaded for rage_drv. NtLoadDriver was never called with our name.

  STAGE 3  — tear down BYOVD (launcher.cpp:575-579)
    Sleep(3000)                — DPC drain BEFORE stop (LnvMSRIO queues
                                  internal 1-10s kernel timers)
    svc_stop_delete(L"WinMsrDev") — ControlService(SERVICE_CONTROL_STOP)
                                    + DeleteService
    Sleep(12000)               — DPC drain AFTER stop (covers 1-10s
                                  worst-case timer firing into freed code
                                  → BSOD 0x1E STATUS_PRIVILEGED_INSTRUCTION)
    LnvMSRIO.sys is unloaded + SCM key gone. On-disk file at
    deploy\LnvMSRIO.sys is still there — launcher does NOT delete it
    because the next launch wants to reload it. If you want zero-trace,
    delete it manually post-session.

  STAGE 4  — forensic scrub (rage_drv DriverEntry, driver.cpp:880-910)
    rage_drv runs these in its own DriverEntry (NOT the mapper):
      piddb::scrub("LnvMSRIO.sys")        — RTL_AVL_TABLE PiDDBCacheTable
                                             entry removed. This is the
                                             per-session "driver loaded"
                                             record EAC walks.
      mm_unloaded::scrub("LnvMSRIO.sys")  — MmUnloadedDrivers 50-slot
                                             ring buffer entry nulled.
                                             This is Windows' own record
                                             of "driver unloaded cleanly".
      ci_hash_bucket::scrub(LnvMSRIO)     — ci.dll g_KernelHashBucketList
                                             SHA1 cert entry randomized.
                                             This is the signing-session
                                             cache that EAC correlates.
      etw_scrub::purge(L"LnvMSRIO.sys")   — walks the live ETW Kernel-
                                             Logger ring buffer and
                                             RtlZeroMemory's any
                                             EVENT_TRACE_HEADER containing
                                             the "LnvMSRIO" wchar sequence.
                                             Hits ImageLoad event #10.
      etw_scrub::mute_threat_intelligence — zero's ETW_GUID_ENTRY
                                             ProviderEnableInfo for the
                                             Threat-Intel provider, so no
                                             future kernel ops (MmCopy VM,
                                             ProtectVm, ReadVm, WriteVm)
                                             fire events while we're active.
      etw_scrub::sweep_all_sessions(needles{LnvMSRIO,RTCore64,iqvw64e,
                                             dbutil_2_3,mapper,fw_updater,
                                             NetProfSvc}) — scrubs OTHER
                                             ETW sessions (Microsoft-
                                             Windows-Kernel-Audit-API-Calls,
                                             EventLog-Microsoft-Windows-
                                             Security-Auditing) for the
                                             same needles.

  STAGE 5  — the CodeIntegrity event log (launcher-side forensics)
    Microsoft-Windows-CodeIntegrity/Operational channel records every
    driver load/unload. rage_drv->forensics::clear_event_logs calls
    EvtClearLog on:
      Microsoft-Windows-CodeIntegrity/Operational
      Microsoft-Windows-Kernel-PnP/Configuration
      Microsoft-Windows-DriverFrameworks-UserMode/Operational
      Microsoft-Windows-Kernel-ShimEngine/Operational
      Setup + System

    (wevtapi.dll is v6.9.78 front-loaded at init so the LoadLibrary
     itself doesn't race PsLoadImageNotifyRoutine outside NullScope.)
    Security log deliberately NOT cleared — clearing it emits Event 1102
    which survives the clear and names rage.exe.

  STAGE 6  — DKOM hide of rage_drv itself (dkom.hpp)
    rage_drv hides ITS OWN KLDR_DATA_TABLE_ENTRY from PsLoadedModuleList:
      * unlink from InLoadOrderLinks + InMemoryOrderLinks
      * KEEP InInitializationOrderLinks intact (defeats EAC's
        fully-ghost module heuristic — v6.9.78)
      * RtlInsertInvertedFunctionTable with our image's RUNTIME_FUNCTION
        array BEFORE the unlink so RtlLookupFunctionEntry can still
        resolve unwind data (prevents BSOD on first exception, prevents
        EAC's +X-region-with-no-owner heuristic)
      * rename BaseDllName + FullDllName buffers in-place to a benign
        "tcpip.sys" so any scanner walking via a pointer we missed
        still sees a sane name.

  WHAT EAC ACTUALLY SEES BY THE TIME IT STARTS (fortnite launch)
    - no LnvMSRIO service in SCM
    - LnvMSRIO.sys file still on disk at deploy\ (cosmetic only;
      not loaded, not registered)
    - no PiDDBCacheTable entry for LnvMSRIO (per-session record gone)
    - no MmUnloadedDrivers entry for LnvMSRIO (unload record gone)
    - no ci.dll hash bucket for LnvMSRIO (signing cache gone)
    - no ETW ImageLoad event for LnvMSRIO (ring buffer scrubbed)
    - no CodeIntegrity eventlog entry for LnvMSRIO (channel cleared)
    - no ETW-TI events from our kernel ops (provider muted)
    - rage_drv itself not in PsLoadedModuleList (DKOM'd)
    - rage_drv HAS inverted function table entry (owner visible to
      RtlLookupFunctionEntry) so +X region doesn't orphan-flag

  WHAT STILL LEAKS (residual)
    - TPM PCR 7 on boots where LnvMSRIO loaded (hardware records load,
      unspoofable — mitigated only by WBCL log scrub which covers the
      software side)
    - HVCI OFF requirement (BYOVD prerequisite; environmental)
    - LnvMSRIO.sys on-disk file is still there. If you want to go the
      extra mile, zero-fill + delete it post-session (one-liner).
