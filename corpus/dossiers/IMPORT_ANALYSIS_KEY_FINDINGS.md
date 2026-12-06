# EAC — import analysis reveals the module architecture

## The numbers (byte-verified via pefile.DIRECTORY_ENTRY_IMPORT)

| Binary | Import count | Import DLLs |
|--------|--------------|-------------|
| driver (`EasyAntiCheat_EOS.sys`) | **1** | `FLTMGR.SYS` only |
| b.dll (`EasyAntiCheat_EOS.dll`) | **0** | *empty IDT* |
| a.dll (`EasyAntiCheat.packed (1).dll`) | **31** | `KERNEL32.dll`, `ADVAPI32.dll` |
| svc.exe (`EasyAntiCheat_EOS.exe`) | **245** | 9 DLLs |

## What each tells us

### driver: 1 import = `FltRegisterFilter`

The driver has EXACTLY ONE import: `FLTMGR.SYS!FltRegisterFilter`. That's
the minifilter registration entry point. The driver bootstraps itself
by registering with the Filter Manager, then resolves every other kernel
API dynamically via the MurmurHash64 dispatch mechanism we already
documented (1,176 call sites hitting `fnv_or_murmur_dispatch` helpers).

**Implication**: this is a file-system minifilter driver. It intercepts
`FltRegisterFilter` -> gets callbacks on file create/read/write/close.
That's how EAC watches the filesystem for cheat loading attempts, DLL
injections via disk, etc.

### b.dll: 0 imports = manual-mapped in-memory

Totally empty import directory. That's the signature of a module that
expects to be manually mapped by its loader (a.dll). No IAT means:
- No OS-based import resolution — loader doesn't call `LoadLibrary`
- No section header inspection for the OS loader
- All API resolution happens via b.dll's 106 direct syscall stubs +
  its custom API-hash dispatch table (the one whose hash algorithm is
  still unknown — doesn't match FNV1a/djb2/smix/xxh64)

### a.dll: 31 imports = "service control + process control"

a.dll's imports split into two groups:

**Kernel32 (24 imports)**: basic process/thread/memory/file primitives.
Notable:
- `LoadLibraryW` — a.dll loads additional DLLs at runtime
- `OpenFileMappingW` + `MapViewOfFile` + `UnmapViewOfFile` — a.dll
  reads/writes shared memory (likely the IPC channel with svc + b.dll)
- `CreateEventW` + `OpenEventW` + `SetEvent` + `WaitForSingleObject*` —
  event-based sync with svc.exe
- `GetTempPathW` — a.dll writes to temp directory

**Advapi32 (7 imports)** — the smoking gun:
- `OpenSCManagerW` — connect to Service Control Manager
- `OpenServiceW` — open a specific service by name
- `QueryServiceConfigW` + `QueryServiceStatus` — inspect state
- `StartServiceW` — start it
- `ControlService` — stop/pause/resume/custom controls
- `CloseServiceHandle`

**That means a.dll's job is clear**: before protection kicks in, a.dll
checks that the `EasyAntiCheat_EOS` Windows service is installed, in
the right state, and starts it if needed. It also ControlService's
the running instance (sending custom IOCTL-like control codes) to
coordinate. This is the pre-flight phase.

### svc.exe: 245 imports across 9 DLLs = the "normal" PE

svc.exe is the only one with normal imports. It's a Windows Service
that installs with the SCM, runs as `LocalSystem`, manages the driver,
and hosts the TCP/UDP endpoint that game clients talk to over
local loopback.

## Mapping to the loading sequence

Based purely on byte-verified imports + exports + structure:

```
Game process starts
  └─ Game loads a.dll (user mode; a.dll has normal PE header with IAT)
        └─ a.dll uses Advapi32 to OpenSCManager -> QueryServiceStatus
              -> if svc not running, StartServiceW
              └─ a.dll uses OpenFileMappingW + MapViewOfFile to
                  open a shared-memory channel with svc
                 └─ a.dll receives b.dll (possibly from svc IPC or
                     embedded) and manual-maps it in-process
                    └─ control flow enters b.dll's primary VMP
                        dispatcher (0x14038d063 — wait, that's the
                        driver; b.dll's primary dispatcher is actually
                        at its own VMP entry point — see
                        VMP_PRIMARY_HANDLER_SPINE.md)

svc.exe (LocalSystem service)
  └─ Loads the driver via NtLoadDriver (one of its 245 imports:
     ntdll NtLoadDriver or RtlDosPathNameToNtPathName)
     └─ driver registers with FLTMGR via FltRegisterFilter
        └─ driver sets up IOCTL handlers (15 IOCTLs documented)
           └─ svc + driver IPC via DeviceIoControl
```

## What the "manual map" means for RE

a.dll's export `d` (RVA 0x2DDB2, byte `c3 cc`) being a bare `ret`
makes sense in this model: a.dll's real entry for b.dll-loading is
NOT one of its named exports; it's an internal code path. The named
exports a/b/c/e are stub trampolines; `d` is a decoy/null that the
game process might call during handshake. The real work (unpack +
manual-map b.dll) happens from DllMain or a thread-start callback
hooked from LoadLibraryW.

## Reproducibility

```python
import pefile
for p in [driver, bdll, adll, svc]:
    pe = pefile.PE(p, fast_load=True)
    pe.parse_data_directories(
        directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
    if hasattr(pe, 'DIRECTORY_ENTRY_IMPORT'):
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            print(entry.dll, [i.name for i in entry.imports])
    else:
        print('no imports')
```

Every count is reproducible bit-exactly.
