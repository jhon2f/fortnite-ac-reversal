/*
 * eac_service_emu.c
 *
 * Minimum-viable service-side emulator for EAC EOS. Stands up:
 *   - Pipe server on \\.\pipe\EasyAntiCheat_EOS
 *   - Named events in Global\ namespace (Driver/Game/Module)
 *   - Shared memory mapping Global\EasyAntiCheat_EOSBin (64KB)
 *   - 30 ErrRpt_* registry values under HKLM\Software\EasyAntiCheat_EOS
 *     (11 top-level: ServiceState, GameState, LastInitTime,
 *      LastUnloadDuration, LastInitProductId, LastInitDeploymentId,
 *      LastInitSandboxId, LastInitBuildId, LastProductId,
 *      LastInitInfo1, LastInitInfo2;
 *      5 GameCrash*: CreateTime, ExitTime, ExitStatus, PID, ProductId;
 *      14 GameCrashInfo01..14).
 *   - TPM status stubs under HKLM\SYSTEM\CurrentControlSet\Services\EasyAntiCheat_EOS\Attestation
 *
 * Build (as Administrator, 64-bit):
 *   cl /O2 /DUNICODE /D_UNICODE eac_service_emu.c /Fe:EasyAntiCheat_EOS.exe \
 *      /link advapi32.lib kernel32.lib user32.lib
 *
 * Install as service (as Administrator):
 *   sc create EasyAntiCheat_EOSSys binPath= "<fullpath>\EasyAntiCheat_EOS.exe"
 *   sc start EasyAntiCheat_EOSSys
 *
 * Install CLI mode (matches real EasyAntiCheat_EOS_Setup.exe):
 *   EasyAntiCheat_EOS.exe install <productId>
 *   EasyAntiCheat_EOS.exe verify-installation <productId>
 *
 * This is on-host emulation only. Server-side gate (Epic / EAC backend)
 * will reject any session this creates — see docs/62_protocol_recreation.md
 * Part 13 for the hard limit.
 */

#define _CRT_SECURE_NO_WARNINGS
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <sddl.h>
#include <stdio.h>
#include <string.h>
#include <stdint.h>

#define SERVICE_NAME       L"EasyAntiCheat_EOSSys"
#define PIPE_NAME          L"\\\\.\\pipe\\EasyAntiCheat_EOS"
#define SM_NAME            L"Global\\EasyAntiCheat_EOSBin"
#define EV_DRIVER          L"Global\\EasyAntiCheat_EOSEventDriver"
#define EV_GAME            L"Global\\EasyAntiCheat_EOSEventGame"
#define EV_MODULE          L"Global\\EasyAntiCheat_EOSEventModule"

#define REG_ROOT           L"Software\\EasyAntiCheat_EOS"
#define REG_ATTEST         L"SYSTEM\\CurrentControlSet\\Services\\EasyAntiCheat_EOS\\Attestation"

#define SM_SIZE            0x10000   /* 64 KB */

static SERVICE_STATUS         g_status = { 0 };
static SERVICE_STATUS_HANDLE  g_status_handle = NULL;
static HANDLE                 g_stop_event = NULL;
static HANDLE                 g_sm_handle = NULL;
static LPVOID                 g_sm_view = NULL;
static HANDLE                 g_ev_driver = NULL;
static HANDLE                 g_ev_game = NULL;
static HANDLE                 g_ev_module = NULL;

/* -------------------------- registry helpers ----------------------------- */

/*
 * The real service EXE is a 32-bit PE32 (`0x14C`) and therefore writes under
 * the WOW64 32-bit view of HKLM — the actual on-disk key when the service
 * runs is HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS. To match that
 * footprint from this 64-bit emulator we force the 32-bit view on every
 * open with `KEY_WOW64_32KEY`. Without this flag a 64-bit process writes
 * under HKLM\SOFTWARE\EasyAntiCheat_EOS, which does NOT match the real
 * service's registry footprint and will not be observed by a 32-bit
 * consumer walking its own view.
 */
#define REG_ACCESS_WOW32   (KEY_SET_VALUE | KEY_WOW64_32KEY)
#define REG_READ_WOW32     (KEY_QUERY_VALUE | KEY_WOW64_32KEY)

static LONG set_dword(HKEY root, const wchar_t* subkey, const wchar_t* name, DWORD val)
{
    HKEY h;
    LONG r = RegCreateKeyExW(root, subkey, 0, NULL, 0, REG_ACCESS_WOW32, NULL, &h, NULL);
    if (r != ERROR_SUCCESS) return r;
    r = RegSetValueExW(h, name, 0, REG_DWORD, (BYTE*)&val, sizeof(val));
    RegCloseKey(h);
    return r;
}

static LONG set_qword(HKEY root, const wchar_t* subkey, const wchar_t* name, uint64_t val)
{
    HKEY h;
    LONG r = RegCreateKeyExW(root, subkey, 0, NULL, 0, REG_ACCESS_WOW32, NULL, &h, NULL);
    if (r != ERROR_SUCCESS) return r;
    r = RegSetValueExW(h, name, 0, REG_QWORD, (BYTE*)&val, sizeof(val));
    RegCloseKey(h);
    return r;
}

static LONG set_str(HKEY root, const wchar_t* subkey, const wchar_t* name, const wchar_t* val)
{
    HKEY h;
    LONG r = RegCreateKeyExW(root, subkey, 0, NULL, 0, REG_ACCESS_WOW32, NULL, &h, NULL);
    if (r != ERROR_SUCCESS) return r;
    r = RegSetValueExW(h, name, 0, REG_SZ, (BYTE*)val,
                       (DWORD)((wcslen(val) + 1) * sizeof(wchar_t)));
    RegCloseKey(h);
    return r;
}

/* Verify that an expected value exists under the 32-bit view. Returns
 * ERROR_SUCCESS on hit, ERROR_FILE_NOT_FOUND on miss. */
static LONG probe_value(HKEY root, const wchar_t* subkey, const wchar_t* name)
{
    HKEY h;
    LONG r = RegOpenKeyExW(root, subkey, 0, REG_READ_WOW32, &h);
    if (r != ERROR_SUCCESS) return r;
    DWORD sz = 0;
    r = RegQueryValueExW(h, name, NULL, NULL, NULL, &sz);
    RegCloseKey(h);
    return r;
}

/* Write the 30 ErrRpt_* values (11 top-level + 5 GameCrash* + 14 GameCrashInfo01..14) + 2 TPM-attestation status values. All zeroed except timestamps and the install-time product id. */
static void seed_registry_baseline(void)
{
    uint64_t now;
    FILETIME ft;
    GetSystemTimeAsFileTime(&ft);
    now = ((uint64_t)ft.dwHighDateTime << 32) | ft.dwLowDateTime;

    /* Session-state baseline */
    set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_ServiceState",       1);  /* 1=running */
    set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_GameState",          0);
    set_qword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitTime",       now);
    set_qword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastUnloadDuration", 0);

    /* Last-session identifiers — write once at install, keep constant */
    set_str  (HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitProductId",
              L"95e760e6a6a447c28dc50db3e78d060f");
    set_str  (HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitDeploymentId", L"stub");
    set_str  (HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitSandboxId",    L"stub");
    set_str  (HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitBuildId",      L"0.0.0.0");
    set_str  (HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastProductId",
              L"95e760e6a6a447c28dc50db3e78d060f");
    set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitInfo1",       0);
    set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitInfo2",       0);

    /* Crash slots — all zero means "no prior crash" */
    set_qword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_GameCrashCreateTime", 0);
    set_qword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_GameCrashExitTime",   0);
    set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_GameCrashExitStatus", 0);
    set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_GameCrashPID",        0);
    set_str  (HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_GameCrashProductId",  L"");
    /* GameCrashInfo01..14 — 14 slot values.
       Byte-confirmed in the 8-binary string-scan: Info01 + Info07..14 (9 slots).
       INFERRED (not byte-confirmed): Info02..Info06 (5 slots). The gap between
       `01` and `07` is not backed by a direct string match in the shipped PEs
       as of the master dossier §4.5 audit. These are written anyway because a
       real EAC crash-info writer fills a contiguous range (slot number = crash
       frame index), and leaving them absent would be a visible drift the
       launcher could flag. If you need a strictly byte-faithful emulation,
       write only Info01 + Info07..14 and drop Info02..06. */
    for (int i = 1; i <= 14; i++) {
        wchar_t name[64];
        wsprintfW(name, L"ErrRpt_GameCrashInfo%02d", i);
        set_dword(HKEY_LOCAL_MACHINE, REG_ROOT, name, 0);
    }

    /* TPM attestation stubs.
       Live-reference value per docs/60 and protocol dossier §B.7: the service
       writes `QuoteKeyStatus = 0x2` for a provisioned AIK (status enum, not a
       boolean). Prior emulator drafts wrote `1` with a "/* 1=ok */" comment
       which is wrong — 1 is "key present but not yet quoted"; 2 is the
       "AIK provisioned + quote ready" state the launcher polls for. */
    set_dword(HKEY_LOCAL_MACHINE, REG_ATTEST, L"QuoteKeyStatus",     2);  /* 2 = provisioned AIK */
    set_dword(HKEY_LOCAL_MACHINE, REG_ATTEST, L"QuoteKeyStatusCode", 0);  /* 0 = no error */
}

/* -------------------------- IPC primitives ------------------------------- */

static int create_ipc_objects(void)
{
    SECURITY_ATTRIBUTES sa = { sizeof(sa), NULL, FALSE };
    PSECURITY_DESCRIPTOR psd = NULL;
    /* DACL design (tightened 2026-12-05 after external review round 3):
         O:SY       owner = LocalSystem
         G:SY       group = LocalSystem
         D:         DACL
           (A;;GA;;;SY)                  LocalSystem    : GENERIC_ALL
           (A;;GA;;;BA)                  BUILTIN\Admins : GENERIC_ALL
           (A;;GRGWSYNC;;;IU)            Interactive    : GenericRead + GenericWrite + SYNCHRONIZE
           (A;;GRGWSYNC;;;AC)            AppContainer   : GenericRead + GenericWrite + SYNCHRONIZE
       Prior drafts used "D:(A;;GA;;;WD)" (GENERIC_ALL to Everyone / World),
       which is unsafe when the service runs as SYSTEM — any local user,
       including unprivileged sandbox processes, could open the shared memory
       and events and tamper with the emulator's state. The real EAC service
       grants the game process (running as the interactive user) just enough
       rights to open and map/signal the objects; we approximate that by
       limiting non-SYSTEM/non-admin access to the Interactive logon SID
       with explicit GR|GW|SYNC bits (no DELETE, no WRITE_DAC, no CHANGE_NOTIFY
       on the SACL). AppContainer is included so a sandboxed EAC agent
       (WIN32_OWN_PROCESS running as LocalService in low-integrity containers)
       can still connect. */
    static const wchar_t SDDL_IPC_DACL[] =
        L"O:SYG:SYD:(A;;GA;;;SY)(A;;GA;;;BA)(A;;GRGWSYNC;;;IU)(A;;GRGWSYNC;;;AC)";
    if (!ConvertStringSecurityDescriptorToSecurityDescriptorW(
            SDDL_IPC_DACL, SDDL_REVISION_1, &psd, NULL)) {
        fprintf(stderr, "ConvertStringSecurityDescriptor failed: %lu\n",
                GetLastError());
        return 0;
    }
    sa.lpSecurityDescriptor = psd;

    g_sm_handle = CreateFileMappingW(INVALID_HANDLE_VALUE, &sa,
                                     PAGE_READWRITE, 0, SM_SIZE, SM_NAME);
    if (!g_sm_handle) {
        fprintf(stderr, "CreateFileMapping failed: %lu\n", GetLastError());
        return 0;
    }
    g_sm_view = MapViewOfFile(g_sm_handle, FILE_MAP_ALL_ACCESS, 0, 0, SM_SIZE);
    if (!g_sm_view) {
        fprintf(stderr, "MapViewOfFile failed: %lu\n", GetLastError());
        return 0;
    }
    ZeroMemory(g_sm_view, SM_SIZE);
    /* Header: magic 'EACS' (speculative — real magic is not byte-verified),
       version 1, both ring offsets, both ring sizes */
    uint32_t* hdr = (uint32_t*)g_sm_view;
    hdr[0] = 'E' | ('A'<<8) | ('C'<<16) | ('S'<<24);
    hdr[1] = 1;        /* version */
    hdr[2] = 0x100;    /* agent_ring_offset */
    hdr[3] = 0x7000;   /* agent_ring_size */
    hdr[4] = 0x7100;   /* service_ring_offset */
    hdr[5] = 0x8F00;   /* service_ring_size */

    g_ev_driver = CreateEventW(&sa, FALSE, FALSE, EV_DRIVER);
    g_ev_game   = CreateEventW(&sa, FALSE, FALSE, EV_GAME);
    g_ev_module = CreateEventW(&sa, FALSE, FALSE, EV_MODULE);
    if (!g_ev_driver || !g_ev_game || !g_ev_module) {
        fprintf(stderr, "CreateEvent failed: %lu\n", GetLastError());
        LocalFree(psd);
        return 0;
    }
    /* Kernel copies the SD into each object at creation, so we can free the
       descriptor here without affecting the already-created handles. */
    LocalFree(psd);
    return 1;
}

static void destroy_ipc_objects(void)
{
    if (g_sm_view)   { UnmapViewOfFile(g_sm_view);     g_sm_view = NULL; }
    if (g_sm_handle) { CloseHandle(g_sm_handle);       g_sm_handle = NULL; }
    if (g_ev_driver) { CloseHandle(g_ev_driver);       g_ev_driver = NULL; }
    if (g_ev_game)   { CloseHandle(g_ev_game);         g_ev_game = NULL; }
    if (g_ev_module) { CloseHandle(g_ev_module);       g_ev_module = NULL; }
}

/* -------------------------- pipe server --------------------------------- */

/* Minimum pipe frame reply — see docs/56_pipe_protocol.md.
 * This stub echoes a success envelope for any request.
 * Real format (not byte-verified exact):
 *   struct { uint32_t len; uint32_t seq; uint32_t opcode; uint32_t flags; uint8_t body[len]; };
 */
typedef struct {
    uint32_t len;
    uint32_t seq;
    uint32_t opcode;
    uint32_t flags;
} eac_frame_hdr;

static DWORD WINAPI pipe_worker(LPVOID param)
{
    HANDLE pipe = (HANDLE)param;
    uint8_t buf[0x4000];

    for (;;) {
        DWORD got = 0;
        if (!ReadFile(pipe, buf, sizeof(buf), &got, NULL) || got < sizeof(eac_frame_hdr))
            break;

        eac_frame_hdr* in = (eac_frame_hdr*)buf;
        /* Echo back a success envelope — flags bit 0 = ACK */
        eac_frame_hdr out;
        out.len    = 0;
        out.seq    = in->seq;
        out.opcode = in->opcode;
        out.flags  = 1;
        DWORD wrote = 0;
        if (!WriteFile(pipe, &out, sizeof(out), &wrote, NULL))
            break;
    }
    FlushFileBuffers(pipe);
    DisconnectNamedPipe(pipe);
    CloseHandle(pipe);
    return 0;
}

static DWORD WINAPI pipe_server(LPVOID unused)
{
    (void)unused;
    while (WaitForSingleObject(g_stop_event, 0) != WAIT_OBJECT_0) {
        /* No FILE_FLAG_OVERLAPPED — the worker below issues blocking
           ReadFile/WriteFile with a NULL OVERLAPPED, which would otherwise
           fail with ERROR_INVALID_PARAMETER on the first I/O call and the
           worker would exit before echoing a single frame. */
        HANDLE pipe = CreateNamedPipeW(
            PIPE_NAME,
            PIPE_ACCESS_DUPLEX,
            PIPE_TYPE_MESSAGE | PIPE_READMODE_MESSAGE | PIPE_WAIT,
            PIPE_UNLIMITED_INSTANCES,
            0x10000, 0x10000,
            0,
            NULL);
        if (pipe == INVALID_HANDLE_VALUE) {
            Sleep(100);
            continue;
        }
        if (!ConnectNamedPipe(pipe, NULL)
            && GetLastError() != ERROR_PIPE_CONNECTED) {
            CloseHandle(pipe);
            continue;
        }
        HANDLE t = CreateThread(NULL, 0, pipe_worker, pipe, 0, NULL);
        if (t) CloseHandle(t);
    }
    return 0;
}

/* -------------------------- service plumbing ---------------------------- */

static void WINAPI svc_ctrl(DWORD ctrl)
{
    switch (ctrl) {
    case SERVICE_CONTROL_STOP:
    case SERVICE_CONTROL_SHUTDOWN:
        g_status.dwCurrentState  = SERVICE_STOP_PENDING;
        g_status.dwControlsAccepted = 0;
        SetServiceStatus(g_status_handle, &g_status);
        SetEvent(g_stop_event);
        return;
    case SERVICE_CONTROL_INTERROGATE:
        SetServiceStatus(g_status_handle, &g_status);
        return;
    }
}

static void WINAPI svc_main(DWORD argc, LPWSTR* argv)
{
    (void)argc; (void)argv;

    g_status_handle = RegisterServiceCtrlHandlerW(SERVICE_NAME, svc_ctrl);
    if (!g_status_handle) return;

    g_status.dwServiceType   = SERVICE_WIN32_OWN_PROCESS;
    g_status.dwCurrentState  = SERVICE_START_PENDING;
    g_status.dwControlsAccepted = 0;
    SetServiceStatus(g_status_handle, &g_status);

    g_stop_event = CreateEventW(NULL, TRUE, FALSE, NULL);
    if (!g_stop_event) goto fail;

    seed_registry_baseline();
    if (!create_ipc_objects()) goto fail;

    HANDLE t = CreateThread(NULL, 0, pipe_server, NULL, 0, NULL);
    if (!t) goto fail;

    g_status.dwCurrentState       = SERVICE_RUNNING;
    g_status.dwControlsAccepted   = SERVICE_ACCEPT_STOP | SERVICE_ACCEPT_SHUTDOWN;
    SetServiceStatus(g_status_handle, &g_status);

    WaitForSingleObject(g_stop_event, INFINITE);

    /*
     * Shutdown — the pipe_server thread is blocked in ConnectNamedPipe
     * because the pipe was created without FILE_FLAG_OVERLAPPED (see the
     * rationale above pipe_server where PIPE_WAIT + blocking worker is
     * deliberate). To wake it, open a throwaway client connection against
     * our own pipe name; ConnectNamedPipe returns, the loop condition
     * re-checks g_stop_event, sees it signalled, and the thread exits.
     * Then wait on the thread handle before closing it so the service
     * shutdown is actually synchronous.
     */
    {
        HANDLE wake = CreateFileW(PIPE_NAME,
                                  GENERIC_READ | GENERIC_WRITE,
                                  0, NULL, OPEN_EXISTING, 0, NULL);
        if (wake != INVALID_HANDLE_VALUE) {
            CloseHandle(wake);
        }
    }
    DWORD joined = WaitForSingleObject(t, 5000);
    if (joined == WAIT_TIMEOUT) {
        /* Last-ditch: the thread refused to wind down inside the budget.
         * Cancel any pending synchronous I/O on it, then wait another
         * second before giving up and leaking the handle. */
        CancelSynchronousIo(t);
        WaitForSingleObject(t, 1000);
    }
    CloseHandle(t);

fail:
    destroy_ipc_objects();
    if (g_stop_event) CloseHandle(g_stop_event);
    g_status.dwCurrentState  = SERVICE_STOPPED;
    g_status.dwWin32ExitCode = 0;
    SetServiceStatus(g_status_handle, &g_status);
}

/* -------------------------- CLI mode ------------------------------------- */

/*
 * Install writes the caller-supplied product id into ErrRpt_LastInitProductId
 * + ErrRpt_LastProductId, not the stub seed. Verify re-reads them and
 * confirms they match the id passed on the command line; a missing /
 * mismatched / unreadable id is a non-zero exit so a batch script can
 * actually tell success from failure.
 */

/* cli_install / cli_uninstall — SCOPE WARNING (review round 4):
 *
 * The real EasyAntiCheat_EOS_Setup.exe performs a full two-service install:
 *   1. CreateServiceW("EasyAntiCheat_EOS")     — user-mode service (SERVICE_WIN32_OWN_PROCESS, LocalSystem)
 *   2. CreateServiceW("EasyAntiCheat_EOSSys")  — kernel driver   (SERVICE_KERNEL_DRIVER, DEMAND_START)
 * plus:
 *   3. Drop the signed EasyAntiCheat_EOS.sys into C:\Program Files (x86)\EasyAntiCheat_EOS\
 *   4. Drop the signed EasyAntiCheat_EOS.exe into the same directory
 *   5. Register the SCM descriptors, ImagePath, Type, Start, ErrorControl, LoadOrderGroup
 *   6. Seed the Attestation subkey tree (magic 0x1eac92f3, QuoteKeyStatus handling)
 *   7. Seed the HKLM\Software\EasyAntiCheat_EOS\ErrRpt_* skeleton (what we do here)
 *
 * This emulator implements ONLY step 7 (and partial step 6 via the TPM stubs
 * in seed_registry_baseline). It does NOT register SCM services, does NOT
 * drop driver/service binaries, does NOT configure LoadOrderGroup, does NOT
 * wire up Attestation magic beyond the QuoteKeyStatus/Code pair.
 *
 * Naming this `cli_install` matches the upstream setup-CLI verb table but
 * does not reproduce the upstream installation effect. Treat it as
 * "registry-skeleton seed for an already-present service shell," not as a
 * drop-in replacement for the real setup process.
 */
static int cli_install(const wchar_t* pid)
{
    seed_registry_baseline();
    if (pid && *pid) {
        LONG r1 = set_str(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastInitProductId", pid);
        LONG r2 = set_str(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_LastProductId",     pid);
        if (r1 != ERROR_SUCCESS || r2 != ERROR_SUCCESS) {
            fwprintf(stderr, L"install failed: productId write returned %ld / %ld\n", r1, r2);
            return 3;
        }
    }
    wprintf(L"install ok (registry skeleton only — see cli_install scope warning in source)\n");
    return 0;
}

static int cli_uninstall(const wchar_t* pid)
{
    (void)pid;
    /* Only removes the registry subtrees. Does NOT stop/delete any SCM
       service, does NOT remove any dropped binary — see cli_install
       scope warning. A real EAC uninstall also issues
       DeleteService("EasyAntiCheat_EOS") + DeleteService("EasyAntiCheat_EOSSys")
       and unlinks the dropped PEs under C:\Program Files (x86)\EasyAntiCheat_EOS\. */
    RegDeleteTreeW(HKEY_LOCAL_MACHINE, REG_ROOT);
    RegDeleteTreeW(HKEY_LOCAL_MACHINE, REG_ATTEST);
    wprintf(L"uninstall ok (registry skeleton only)\n");
    return 0;
}

static int cli_repair(void) { seed_registry_baseline(); wprintf(L"repair ok\n"); return 0; }

static int cli_verify(const wchar_t* pid)
{
    /* 1. Baseline presence check — any one of the expected top-level values
     *    must exist. Picks the one most likely to survive a partial install. */
    if (probe_value(HKEY_LOCAL_MACHINE, REG_ROOT, L"ErrRpt_ServiceState") != ERROR_SUCCESS) {
        fwprintf(stderr, L"verify failed: ErrRpt_ServiceState missing (did install run?)\n");
        return 4;
    }

    /* 2. Product-id match — the value stored at install time must equal the
     *    id passed on the verify command line. Empty / NULL verify arg is
     *    treated as "any id is acceptable" and only the baseline check fires. */
    if (pid && *pid) {
        HKEY h;
        LONG r = RegOpenKeyExW(HKEY_LOCAL_MACHINE, REG_ROOT, 0, REG_READ_WOW32, &h);
        if (r != ERROR_SUCCESS) {
            fwprintf(stderr, L"verify failed: cannot open %ls (err=%ld)\n", REG_ROOT, r);
            return 5;
        }
        wchar_t stored[256];
        DWORD sz = sizeof(stored);
        DWORD type = 0;
        r = RegQueryValueExW(h, L"ErrRpt_LastInitProductId", NULL, &type, (BYTE*)stored, &sz);
        RegCloseKey(h);
        if (r != ERROR_SUCCESS || type != REG_SZ) {
            fwprintf(stderr, L"verify failed: ErrRpt_LastInitProductId read err=%ld type=%lu\n", r, (unsigned long)type);
            return 6;
        }
        if (wcscmp(stored, pid) != 0) {
            fwprintf(stderr, L"verify failed: productId mismatch — stored=%ls requested=%ls\n", stored, pid);
            return 7;
        }
    }

    /* 3. TPM attestation stub — must have been seeded under REG_ATTEST. */
    if (probe_value(HKEY_LOCAL_MACHINE, REG_ATTEST, L"QuoteKeyStatus") != ERROR_SUCCESS) {
        fwprintf(stderr, L"verify failed: TPM QuoteKeyStatus missing\n");
        return 8;
    }

    wprintf(L"verify ok\n");
    return 0;
}

static int cli_factory_reset(void) { cli_uninstall(L""); wprintf(L"qa-factory-reset ok\n"); return 0; }

static int wmain(int argc, wchar_t** argv)
{
    if (argc < 2) {
        /* No args → run as service */
        SERVICE_TABLE_ENTRYW ste[] = {
            { (LPWSTR)SERVICE_NAME, svc_main },
            { NULL, NULL },
        };
        if (!StartServiceCtrlDispatcherW(ste)) {
            /* Not running under SCM — fail */
            return 1;
        }
        return 0;
    }

    if (!wcscmp(argv[1], L"install") && argc >= 3)              return cli_install(argv[2]);
    if (!wcscmp(argv[1], L"uninstall") && argc >= 3)            return cli_uninstall(argv[2]);
    if (!wcscmp(argv[1], L"repair"))                            return cli_repair();
    if (!wcscmp(argv[1], L"verify-and-install") && argc >= 3)   return cli_install(argv[2]);
    if (!wcscmp(argv[1], L"verify-installation") && argc >= 3)  return cli_verify(argv[2]);
    if (!wcscmp(argv[1], L"qa-factory-reset"))                  return cli_factory_reset();

    fwprintf(stderr, L"unknown command: %ls\n", argv[1]);
    return 2;
}
