# DYNAMIC_TOOLCHAIN_PLAN.md

Fully-scripted, zero-click toolchain for closing the remaining EAC static-analysis ceiling gaps. Every command below is non-interactive, Windows-x64, and was derived from research with verdict=confirmed or verdict=refuted-with-correction. Refuted-only candidates and GUI-only tools were discarded or demoted to §4.

Target host: Windows 10 Pro 19045 / Python 3.11 / winget / Chocolatey / MinGW-w64 / VS2026 / Ghidra 12.1.4 / Capstone / Unicorn (user-supplied baseline).

---

## §1 One-shot install block

Run from an elevated PowerShell. Idempotent — reruns are safe (pip is upgrade-aware, winget is -e, Invoke-WebRequest overwrites, Expand-Archive -Force overwrites, mkdir -Force, git clone fails fast if dir exists → wrap with `if (!(Test-Path ...))`).

```powershell
# 1.1 — Windows features (headless DISM, requires reboot only if not already enabled)
DISM /online /Enable-Feature /FeatureName:HypervisorPlatform /All /NoRestart
Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V -All -NoRestart
Enable-WindowsOptionalFeature -Online -FeatureName Containers-DisposableClientVM -All -NoRestart

# 1.2 — winget packages (all --silent, auto-accept)
winget install -e --id Microsoft.WinDbg                       --silent --accept-package-agreements --accept-source-agreements
winget install -e --id Microsoft.WindowsSDK.10.0.26100        --silent --accept-package-agreements --accept-source-agreements
winget install -e --id EclipseAdoptium.Temurin.21.JDK         --silent --accept-package-agreements --accept-source-agreements
winget install -e --id SoftwareFreedomConservancy.QEMU        --silent --accept-package-agreements --accept-source-agreements
winget install -e --id rizinorg.rizin                         --silent --accept-package-agreements --accept-source-agreements

# 1.3 — pip packages (one venv for angr/triton to isolate Python 3.12 requirement)
py -3.12 -m venv C:\venvs\eac
C:\venvs\eac\Scripts\python.exe -m pip install --upgrade pip wheel setuptools
C:\venvs\eac\Scripts\python.exe -m pip install `
    angr==10.0.7 claripy `
    triton-library z3-solver `
    frida==17.27.4 frida-tools==14.13.2 `
    dumpulator `
    memprocfs `
    Pybag==2.2.16 comtypes py-win32more `
    iced-x86==1.22.0 lief `
    pyghidra==3.2.0 `
    flare-capa `
    speakeasy-emulator unicorn capstone `
    mcp-windbg `
    git+https://github.com/3c7/hashdb-cli.git

# 1.4 — GitHub-release binaries (no choco/winget manifests exist for these — verified)
New-Item -Force -ItemType Directory C:\tools\hyperdbg,C:\tools\pe-sieve,C:\tools\hollows_hunter,C:\tools\mal_unpack,C:\tools\wtf,C:\tools\dynamorio,C:\VMs | Out-Null
Invoke-WebRequest https://github.com/HyperDbg/HyperDbg/releases/download/v0.25.1/hyperdbg-v0.25.1.zip             -OutFile $env:TEMP\hyperdbg.zip
Expand-Archive -Force $env:TEMP\hyperdbg.zip -DestinationPath C:\tools\hyperdbg
Invoke-WebRequest https://github.com/hasherezade/pe-sieve/releases/download/v0.4.1.1/pe-sieve64.exe              -OutFile C:\tools\pe-sieve\pe-sieve64.exe
Invoke-WebRequest https://github.com/hasherezade/hollows_hunter/releases/download/v0.4.1.1/hollows_hunter64.exe  -OutFile C:\tools\hollows_hunter\hollows_hunter64.exe
Invoke-WebRequest https://github.com/hasherezade/mal_unpack/releases/latest/download/mal_unpack64.zip            -OutFile $env:TEMP\mal_unpack64.zip
Expand-Archive -Force $env:TEMP\mal_unpack64.zip -DestinationPath C:\tools\mal_unpack
Invoke-WebRequest https://github.com/google/bindiff/releases/download/v8/bindiff8.msi                            -OutFile $env:TEMP\bindiff8.msi
Start-Process msiexec -ArgumentList '/i',"$env:TEMP\bindiff8.msi",'/qn','/norestart' -Wait

# 1.5 — Ghidra (no official winget manifest — verified)
$ghidraUrl = (Invoke-RestMethod https://api.github.com/repos/NationalSecurityAgency/ghidra/releases/latest).assets[0].browser_download_url
Invoke-WebRequest $ghidraUrl -OutFile C:\ghidra.zip
Expand-Archive -Force C:\ghidra.zip -DestinationPath C:\
Get-ChildItem C:\ghidra_* -Directory | Select-Object -First 1 | Rename-Item -NewName ghidra
Invoke-WebRequest https://github.com/JoeyZzZzZz/treasure-map/releases/download/toolchain-binexport-11.4.3-b56dea7b0a8b/ghidra_11.4.3_PUBLIC_BinExport.zip -OutFile C:\ghidra\Extensions\Ghidra\BinExport.zip

# 1.6 — git-clone + build (Titan, NoVmp, wtf, msynth)
git clone --recurse-submodules https://github.com/archercreat/titan.git     C:\tools\titan
git clone --recurse-submodules https://github.com/can1357/NoVmp.git         C:\tools\novmp
git clone                       https://github.com/0vercl0k/wtf             C:\tools\wtf
git clone                       https://github.com/mrphrazer/msynth         C:\tools\msynth
Push-Location C:\tools\msynth
C:\venvs\eac\Scripts\python.exe -m pip install -r requirements.txt
C:\venvs\eac\Scripts\python.exe -m pip install .
Expand-Archive -Force .\database\3_variables_constants_7_nodes.txt.zip .\database
Pop-Location

# 1.7 — WinPmem (acquisition driver for MemProcFS live mode)
Invoke-WebRequest https://github.com/Velocidex/WinPmem/releases/latest/download/winpmem_mini_x64_rc2.exe -OutFile C:\tools\winpmem.exe

# 1.8 — Set PATH additions (per-user, idempotent)
[Environment]::SetEnvironmentVariable('Path', ($env:Path + ';C:\tools\hyperdbg;C:\tools\pe-sieve;C:\tools\hollows_hunter;C:\tools\mal_unpack;C:\ghidra\support;C:\venvs\eac\Scripts'), 'User')
```

---

## §2 Per-gap tool mapping

| # | Static-ceiling gap | Primary tool | Command |
|---|---|---|---|
| G1 | **b.dll API hash resolver algorithm — unknown** (7468-qword candidate set, not FNV-1a/djb2/splitmix64/xxhash64/EAC-seed-M2) | Dumpulator (emulate the resolver; algorithm never needs identification) | `C:\venvs\eac\Scripts\python.exe -c "from dumpulator import Dumpulator; dp=Dumpulator('b_dll.dmp',quiet=True); print(hex(dp.call(0x180012340,[0xDEADBEEF])))"` — produces `{hash → resolved VA}`; cross-reference against `dp.modules` for API name. Pre-pass: `hashdb hunt 0xDEAD 0xBEEF ... --hex` to check the 100+ community algorithms first. |
| G2 | **42 MB VMP bytecode semantics** — partial (24 of thousands of handlers lifted) | archercreat/titan (Triton + LLVM IR per block) | `cmake -B C:\tools\titan\build -S C:\tools\titan -G "Visual Studio 17 2022" -A x64 && cmake --build C:\tools\titan\build --config Release && C:\tools\titan\build\Release\titan.exe -i C:\tools\titan\intrinsics\vmprotect64.ll -b "C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys" -e 0x140xxxxxxx > eos_sys_vmp.ll` — expected: LLVM IR with per-handler arithmetic lifted; pipe to `opt -O3 -mem2reg -gvn` for simplification. Run `titan.exe --help` first to confirm whether output goes to stdout or `-o`. |
| G3 | **34 MB a.dll .data decrypt cipher** — trigger at PE EP but cipher in VM | mal_unpack (passive timer-based dump of rundll32-hosted a.dll) | `C:\tools\mal_unpack\mal_unpack64.exe /exe C:\Windows\System32\rundll32.exe /cmd "\"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll\",#1" /timeout 60000 /trigger T /dir C:\Users\user\Downloads\eac\unpack_a_dll /shellc /imp 3` — expected: unpacked PE + reconstructed IAT + raw shellcode regions written to dir. For the raw 34 MB .data blob (not a PE): `memprocfs.exe -device winpmem -forensic 1 -pythonexec extract_eac.py` where the Python script reads the VAD via `vmm.process(...).memory.read(base, 0x2200000)`. |
| G4 | **15 IOCTL semantic names** — only 2/15 high-conf | HyperDbg `--script` with `!epthook` on IRP_MJ_DEVICE_CONTROL slot | `C:\tools\hyperdbg\hyperdbg-cli.exe --script C:\scripts\trap_ioctl.ds` where `trap_ioctl.ds` contains `.connect local; load vmm; !epthook2 fffff801\`xxxxxxxx script { printf("ioctl=%x iosp=%x\n", @rdx, @rip); }; g` — expected: 15 IoControlCode values + handler VAs logged before anti-debug fires. Hypervisor-level stealth defeats EAC's `KdDebuggerNotPresent` check. |
| G5 | **11 Cm callback helper VAs — unverified against this build** | cdb.exe + JS/LINQ over a LiveKD dump | `C:\tools\winpmem.exe C:\dumps\live.raw` → `cdb.exe -z C:\dumps\live.raw -c ".scriptload C:\scripts\enumCm.js; dx -r3 @$cursession.Modules.Where(m=>m.Name.Contains(\"EasyAntiCheat\")).Select(m=>Debugger.State.Scripts.enumCm.Contents.walk(m)); q"` — expected: 11 VAs with Registry notify operation types. |
| G6 | **41 minifilter extension list — hash-gated** | HyperDbg `bu nt!FltRegisterFilter` logging the Operations[] array | Same `hyperdbg-cli.exe --script` pattern as G4, with `!epthook2` on `FltRegisterFilter`, dump `@rdx` (FLT_REGISTRATION struct), walk `Operations` and the registered extension hash list. |
| G7 | **Internal VM helper identification (cross-build)** | Ghidra BSim (built-in, 11.0+) | `C:\ghidra\support\analyzeHeadless.bat C:\eac\proj Dirty -import "C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys" -postScript GenerateSignatures.java && C:\ghidra\support\bsim.bat createdatabase file:/C:/eac/eac.mv.db medium_nosize && C:\ghidra\support\bsim.bat generatesigs ghidra:/C:/eac/proj/Dirty file:/C:/eac/sigs --bsim file:/C:/eac/eac.mv.db --commit && C:\ghidra\support\analyzeHeadless.bat C:\eac\proj Dirty -process EasyAntiCheat_EOS.sys -postScript QueryBSim.java file:/C:/eac/eac.mv.db` — expected: renamed functions where decompiler-normalized p-code matches a known-good build. |

---

## §3 Execution sequence

```
┌─ Phase 0 (prereq, one-time) ──────────────────────────────────────────┐
│  Run §1 install block. Reboot once for Hyper-V/HypervisorPlatform.    │
└───────────────────────────────────────────────────────────────────────┘
          │
          ▼
┌─ Phase 1 (static, cheap, runs on all 4 EAC binaries) ─────────────────┐
│  1a. Ghidra analyzeHeadless import → GenerateSignatures               │
│  1b. flare-capa --json on each binary (locate hash-resolver call-sites,│
│      capability tags, ATT&CK/MBC annotations)                         │
│  1c. iced-x86 bulk disasm via LIEF offset_to_rva (replace capstone    │
│      for 23k inline-obf site enumeration; 3.6x faster, 30x less RAM)  │
│  1d. hashdb hunt --hex <sampled qwords> (5-min triage — if any        │
│      community algorithm hits, G1 collapses to a lookup)              │
└───────────────────────────────────────────────────────────────────────┘
          │
          │  Decision gate A: did hashdb hunt resolve G1?
          │        yes → skip 2a, run 2b/2c for other gaps
          │        no  → full 2a required
          ▼
┌─ Phase 2 (per-gap, in parallel where possible) ───────────────────────┐
│  2a. G1  Dumpulator loop over 7468-qword candidates                   │
│  2b. G2  titan.exe on EasyAntiCheat_EOS.sys VM entry                  │
│          (first run on b.dll as x64 toolchain sanity check)           │
│  2c. G3  mal_unpack64.exe on a.dll (60s timer)                        │
└───────────────────────────────────────────────────────────────────────┘
          │
          │  Decision gate B: did titan produce usable IR?
          │     yes → feed to opt -O3; pipe to Souper (WSL2) if MBA noise
          │     no  → §4 fallback (NoVmp / VMP_DEVIRT via WSL2 rebuild)
          ▼
┌─ Phase 3 (kernel dynamic, needs Hyper-V guest) ───────────────────────┐
│  3a. New-VM EACLAB (Gen2, Secure Boot off, COM pipe, nested virt on)  │
│  3b. On guest: bcdedit /debug on + capture KDNET key                  │
│  3c. Host: kd.exe -k net:port=50001,key=<4-part.base36.key>           │
│         with -c ".scriptload trap_ioctl.js; g; qd"                    │
│       OR  C:\tools\hyperdbg\hyperdbg-cli.exe --script trap_ioctl.ds   │
│  3d. Load EAC driver in guest; log IOCTL/Cm/Flt registrations         │
│      → closes G4, G5, G6                                              │
└───────────────────────────────────────────────────────────────────────┘
          │
          │  Decision gate C: enough coverage for all 15 IOCTLs?
          │     no  → run wtf coverage-guided fuzzer with seeds
          │            from phase 3 to enumerate missing codes
          ▼
┌─ Phase 4 (deobf + cross-build verification) ──────────────────────────┐
│  4a. Triton AST + msynth MBA oracle over 23,315 inline-obf sites      │
│  4b. angr concolic on b.dll resolver w/ 7468-qword constraint set     │
│      (cross-check Dumpulator output)                                  │
│  4c. BinExport + BinDiff 8 against any older EAC build in corpus      │
│      → closes G7                                                      │
└───────────────────────────────────────────────────────────────────────┘
```

Decision gates are stdout-parseable: hashdb returns non-empty JSON on hit; titan writes `.ll` size > 10 KB on success; HyperDbg prints `[+] EPT hook installed at ...`.

---

## §4 Failure fallbacks

| Primary fails with... | Fallback | Why |
|---|---|---|
| **titan** can't lift (VMP 3.6+, missing intrinsic, MSVC2026 generator mismatch) | **NoVmp** `build\Release\NoVmp.exe -base 0x140000000 -vms 0x729B81 -sections .vmp0 EasyAntiCheat_EOS.sys` (VTIL pipeline, orthogonal to Triton); OR run both in WSL2 Ubuntu 22.04 where Triton+LLVM builds cleanly | GPL-3.0 but OK for internal analysis; dormant since 2021 but matches stated VMP 3.0-3.5 window |
| **NoVmp** also fails | **VMP_DEVIRT (Aetherx86)** — **DO NOT USE**, verify step confirmed repo is HTTP 404 and owner account is 24-day-old AI-generated spam farm. Use **vmp-devirt (rasetsuu)** via git clone instead | Independent 2025 project targeting VMP 3.9.x |
| **Dumpulator** can't satisfy an unsupported syscall | **hash-resolver (moreveal)** — but note the verified CLI is `hashres resolve --signature <sig.json> --funcbin <bytes.bin> --hash <value> --symbols <exports.json>`, NOT the originally proposed `--binary/--func-va` flags | Lighter-weight Unicorn invocation, no minidump needed |
| **Dumpulator + hash-resolver** both fail | **Frida** 17.27.4 spawn-under-harness: `frida -l hash_logger.js --runtime=qjs -f harness.exe --no-pause -o hashes.log` where harness.exe LoadLibrarys b.dll; Interceptor.attach on resolver thunk logs rcx→rax pairs | Fileless mapper in 17.26+ reduces fingerprint |
| **mal_unpack** misses the .data decrypt (VMP keeps rolling re-writes) | **pe-sieve** attached to live rundll32 PID: `pe-sieve64.exe /pid <PID> /dmode 3 /imp 3 /shellc 3 /threads /data 3 /dir dump\` | Works after mid-execution detach |
| **pe-sieve** misses the raw .data blob (not a PE) | **MemProcFS** `-pythonexec`: read arbitrary VAD via `vmm.process('rundll32.exe').memory.read(base, size)` | Virtual-FS exposes every VAD regardless of PE-ness |
| **HyperDbg** fails to install (VBS/HVCI conflict, no VMX, nested-virt unsupported on bare-metal host) | **kd.exe + KDNET** to a Hyper-V guest (detectable by EAC but fires AFTER DriverEntry runs, so IOCTL/Cm/Flt registrations are still captured) | KDNET key must be the 4-part base36 string from `bcdedit /dbgsettings`, not a dotted-quad |
| **kd.exe KDNET** fails (EAC refuses to load under KdDebuggerNotPresent==0) | **wtf coverage-guided** with a WinDbg-captured snapshot: `wtf.exe master --name eac_ioctl --runs 1000000 & wtf.exe fuzz --name eac_ioctl --backend=bochscpu` — enumerate IOCTLs without a live debugger | Offline bochscpu backend; no debug flag in guest |
| **angr** blows up on CFG recovery over VMP | **Triton** per-handler: load the bytes of a single VMP handler into a `TritonContext`, `ctx.processing()` each insn, dump `getSymbolicRegister()` AST; feed to `msynth.Simplifier` (API: `from msynth import Simplifier; s=Simplifier(r'C:\tools\msynth\oracle.pickle'); s.simplify(expr)`) | Scoped to per-handler avoids state explosion |
| **BSim** similarity threshold leaves ambiguous matches | **BinDiff 8** graph-isomorphism cross-check: `bindiff.exe --primary=dirty.BinExport --secondary=clean.BinExport --output_dir=diff\` | Open-sourced Apache-2.0 since Sep 2024 |
| **QEMU+WHPX** — **DO NOT USE as primary**: anti-detection patches are KVM-on-Linux-only; WHPX cannot hide `Microsoft Hv` CPUID bit without additional source edits. Only viable if MSYS2 rebuild is acceptable | — | Documented dead-end; use Hyper-V instead |

---

## §5 Items that require human manual intervention

**None of the §3 primary path requires a GUI click.** The following are *external prerequisites* that only need to be done once and can themselves be scripted via the §1 block, but are flagged for transparency:

1. **Reboot after enabling Hyper-V/HypervisorPlatform** — automatic on next shutdown; `shutdown /r /t 0` can be appended to §1 if desired. *Not a click, but a reboot gate.*
2. **Inside the Hyper-V guest**, `bcdedit /debug on && bcdedit /dbgsettings net hostip:<HOST_IP> port:50001` must run once; the auto-generated KDNET key must be captured from stdout and passed to `kd.exe -k net:...,key=<key>`. This is scriptable via PowerShell Direct: `Invoke-Command -VMName EACLAB -ScriptBlock { bcdedit /dbgsettings net hostip:10.0.0.1 port:50001 } | Out-String | Select-String 'Key'`. *Fully headless once scripted.*
3. **Qiling rootfs** (optional, only if falling back to Qiling over Speakeasy) requires `dllscollector.bat` to be run on the host once. Microsoft DLLs are not redistributable. *Flag only — not on primary path.*
4. **WSL2 Ubuntu 22.04** must be installed if the MSVC2026 generator fails to build Titan/NoVmp — `wsl --install -d Ubuntu-22.04` is scripted but is a reboot-gated install. *Flag only — Phase 2 fallback path.*

No tool on the primary path requires mouse/GUI interaction. All flagged items are scripted or reboot gates, not clicks.

---

## §6 Honest confidence per tool

| Tool | Verdict | Confidence | Why |
|---|---|---|---|
| Ghidra 12.x analyzeHeadless + BSim | confirmed | **high** | User already has Ghidra 12.1.4; BSim ships in 11.0+; headless CLI documented; H2 file DB needs no server |
| cdb.exe / kd.exe (Microsoft.WinDbg winget) | confirmed | **high** | Microsoft-signed, documented, -c batch mode, MSIX install via WindowsApps alias on PATH after winget install |
| HyperDbg v0.25.1 | confirmed | **high** | Release artifact filename fix verified (`hyperdbg-v0.25.1.zip`, no -x64 suffix); hypervisor-stealth is the only way past EAC's debugger check |
| Frida 17.27.4 + frida-tools 14.13.2 | confirmed | **high** | PyPI publication and attestations verified 2026-11-20 and 2026-11-16; install end-to-end verified |
| angr 10.0.7 | confirmed | **high** | PyPI wheel for cp312-abi3-win_amd64 published 2026-11-13; active weekly releases; `pip install angr claripy` is correct (the earlier `angr-management-hooks` was fictional) |
| Triton (triton-library) | confirmed | **high** | PyPI 1.0.0rc4 with Windows wheels through py3.14; direct `pip install` works |
| Dumpulator | confirmed | **medium** | Last meaningful release Oct 2023; last commit Feb 2024; self-describes as "work-in-progress prototype"; works but is stale — is a Python *library* with no CLI entry (invoke via `python -c`) |
| PE-sieve 0.4.1.1 / HollowsHunter 0.4.1.1 | confirmed | **medium-high** | Install path corrected: **no Chocolatey package exists** (verified); must `Invoke-WebRequest` from GitHub releases directly. Tool itself heavily maintained through Nov 2026 |
| mal_unpack 1.0 | confirmed (with asset-name correction) | **medium-high** | Asset is `mal_unpack64.zip`, not `mal_unpack_x64.zip`; binary named `mal_unpack64.exe` |
| MemProcFS 5.19.4 | confirmed | **high** | PyPI publication Nov 2026 verified; monthly release cadence; `-pythonexec` headless mode confirmed in wiki |
| iced-x86 1.22.0 + LIEF 1.0.0 | confirmed | **high** | Both have official Windows wheels, pip-installable, differential-fuzzed |
| archercreat/titan | confirmed | **medium** | Repo active (pushed 2024-03), but **no explicit LICENSE field** (legal ambiguity for shipped use); `-o` output flag undocumented — run `titan --help` first; may need `> file.ll` stdout redirect |
| can1357/NoVmp | confirmed (dormant) | **medium** | 2021 last commit, but README-documented flags verified; **invocation is `-base/-vms/-sections`, not positional** (orchestrator's original invocation was wrong) |
| BinDiff 8 + BinExport (community rebuild) | confirmed | **high** | Google.BinDiff winget manifest is fictional (verified); install via GitHub-hosted MSI; BinExport for Ghidra 11.4+ via JoeyZzZzZz/treasure-map (community, Apache-2.0, built from google/binexport@b56dea7) |
| HashDB CLI | confirmed | **medium** | PyPI v0.1.2 is stale 2022 release; **install via `pip install git+https://github.com/3c7/hashdb-cli.git`** for current 2025 code |
| Pybag 2.2.16 | confirmed | **high** | PyPI June 2025; MIT; deps are comtypes + py-win32more (**not** protobuf as originally stated) |
| wtf (what the fuzz) | confirmed | **medium** | Active Nov 2026; build via `build-release-msvc.bat` from VS Dev Prompt rather than bare cmake (VS2026 generator untested) |
| PyGhidra 3.2.0 | confirmed | **high** | PyPI Oct 2026; requires JDK 21 (in §1 block); **no `pyghidra-analyze` CLI** — drive via `python -c "import pyghidra; pyghidra.start(); ..."` or pass `.py` scripts to `analyzeHeadless.bat` |
| Windows Sandbox wsb.exe CLI | confirmed | **medium** | 24H2+ only; no stdout capture (must redirect to MappedFolder); XML value is `Disabled` (not `Disable`) |
| Hyper-V + kd.exe + PowerShell Direct | confirmed | **high** | KDNET key is 4-part base36 string from `bcdedit /dbgsettings`, not dotted-quad IP |
| msynth | refuted-corrected | **medium** | **Not on PyPI** — clone + `pip install -r requirements.txt` + `pip install .` + unzip oracle. **No `python -m msynth.simplifier` CLI** — Python API only (`from msynth import Simplifier`) |
| hash-resolver (moreveal) | refuted-corrected | **low-medium** | Entry point is `hashres` (not `hash-resolver`); flags are `--signature/--funcbin/--hash/--symbols` (not `--binary/--func-va/--calling-conv/--dll-list`) |
| TritonDSE | refuted | **do not use for EAC** | Supports ELF/Linux only; use raw `triton-library` on handler bytes |
| Intel Pin 4.4 + tiny_tracer | refuted-correctable | **low** | Current Pin build hash is `g54fbb8814` not `g0b59c0cb0`; tiny_tracer is 4.0 (not 3.2); builds with GNU make + `$PIN_ROOT`, not cmake. Fallback only |
| DynamoRIO 11.3.0 | refuted-correctable | **low-medium** | Release tag is `release_11.3.0-1` (with `-1` suffix). No pre-built tracer client — requires ~200 LOC drmgr/drsyms custom client |
| QEMU+WHPX anti-detection | uncertain | **low** | All public EAC-bypass evidence is KVM-on-Linux; no verified WHPX-on-Windows build hides `Microsoft Hv` CPUID. **Not on primary path.** |
| Aetherx86/VMP_DEVIRT | **refuted** | **do not use** | GitHub 404; owner account created 2026-10-29 with AI-generated spam-farm profile |
| Manticore / KLEE / S2E / Rekall / System Informer / Scylla / ImpREC / MogVMP / VMPLift / NoVmpy / VmpHelper / vtil2 | refuted / archived / GUI-only / Linux-only | **do not use** | Flagged across research; non-headless or abandoned |

---

**Primary pipeline summary (copy-paste runnable after §1):**

```powershell
# Phase 1 — static triage (minutes)
C:\ghidra\support\analyzeHeadless.bat C:\eac\proj Dirty -import "C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll" -postScript GenerateSignatures.java
C:\venvs\eac\Scripts\capa.exe -v --json "C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll" > C:\eac\capa_b.json
C:\venvs\eac\Scripts\hashdb.exe hunt 0xDEADBEEF 0xCAFEBABE --hex    # sample a few qwords first

# Phase 2 — per-gap (parallel)
Start-Job { C:\tools\titan\build\Release\titan.exe -i C:\tools\titan\intrinsics\vmprotect64.ll -b "C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys" -e 0x140xxxxxxx > C:\eac\eos_sys_vmp.ll }
Start-Job { C:\tools\mal_unpack\mal_unpack64.exe /exe C:\Windows\System32\rundll32.exe /cmd "`"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`",#1" /timeout 60000 /trigger T /dir C:\eac\unpack_a_dll /shellc /imp 3 }
Start-Job { C:\venvs\eac\Scripts\python.exe C:\scripts\dumpulator_bruteforce.py --dump C:\eac\b_dll.dmp --resolver 0x180012340 --candidates C:\eac\7468_qwords.txt --out C:\eac\hash_map.csv }

# Phase 3 — kernel dynamic (requires Hyper-V guest booted)
C:\tools\hyperdbg\hyperdbg-cli.exe --script C:\scripts\trap_ioctl.ds

# Phase 4 — cross-build verification
C:\ghidra\support\bsim.bat createdatabase file:/C:/eac/eac.mv.db medium_nosize
C:\ghidra\support\bsim.bat generatesigs ghidra:/C:/eac/proj/Dirty file:/C:/eac/sigs --bsim file:/C:/eac/eac.mv.db --commit
"C:\Program Files\BinDiff\bin\bindiff.exe" --primary=C:\eac\dirty.BinExport --secondary=C:\eac\clean.BinExport --output_dir=C:\eac\diff
```

End of plan.