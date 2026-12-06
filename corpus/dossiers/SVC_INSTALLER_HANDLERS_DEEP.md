# Stage 80 — svc installer per-verb handler deep carve

`EasyAntiCheat_EOS.exe` (I386, ImageBase `0x400000`). Deep carve of the
six installer-verb handlers pinned in Stage 77. For each handler the
full body is disassembled, bounds resolved by LLD prolog + ret heuristic
(with ret-padding-then-next-prolog scan), and the following extracted:

* **IAT calls** — categorized into `file-ops` / `registry` / `SCM` / `other`.
* **.rdata string refs** — filenames, registry paths, service names.
* **Sub-calls** — direct `E8 rel32` into local helpers.

## Handler summary table

| verb | setup_action | fn VA | size | insns | IAT calls | sub-calls | strings |
|------|--------------|-------|------|-------|-----------|-----------|---------|
| `install` | 1 | `0x41ab80` | 12818 | 3635 | 36 | 202 | 27 |
| `uninstall` | 2 | `0x41acef` | 12451 | 3531 | 35 | 194 | 27 |
| `repair` | 4 | `0x41ab8f` | 12803 | 3630 | 36 | 201 | 27 |
| `verify-installation` | 5 | `0x41acff` | 12435 | 3524 | 35 | 193 | 27 |
| `verify-and-install` | 6 | `0x41c3b0` | 12805 | 3669 | 27 | 168 | 42 |
| `qa-factory-reset` | 3 | `0x41bb70` | 12695 | 3617 | 27 | 173 | 39 |

## Verb `install` (setup_action=1) — fn `0x41ab80`

**Bounds:** `0x41ab80 .. 0x41dd92` (12818 bytes, 3635 insns).

### File-ops (14)

| site | api | string args |
|------|-----|-------------|
| `0x41ad18` | `CloseHandle` | *(no inline string args)* |
| `0x41aeb5` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41af80` | `CreateFileW` | *(no inline string args)* |
| `0x41afa2` | `CloseHandle` | *(no inline string args)* |
| `0x41afda` | `CreateFileW` | *(no inline string args)* |
| `0x41aff8` | `CloseHandle` | *(no inline string args)* |
| `0x41bde1` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c063` | `DeleteFileW` | *(no inline string args)* |
| `0x41c166` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c176` | `DeleteFileW` | *(no inline string args)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string args)* |
| `0x41c892` | `CloseHandle` | *(no inline string args)* |
| `0x41c913` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41cb86` | `CloseHandle` | *(no inline string args)* |

### SCM (2)

| site | api | string args |
|------|-----|-------------|
| `0x41b292` | `OpenSCManagerW` | *(no inline string args)* |
| `0x41b766` | `CloseServiceHandle` | *(no inline string args)* |

### Other imports (20)

| site | api | string args |
|------|-----|-------------|
| `0x41ac40` | `Sleep` | *(no inline string args)* |
| `0x41af99` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41afef` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41b406` | `Sleep` | *(no inline string args)* |
| `0x41b568` | `GetLastError` | *(no inline string args)* |
| `0x41b6e4` | `GetLastError` | *(no inline string args)* |
| `0x41be1a` | `GetLastError` | *(no inline string args)* |
| `0x41c071` | `GetLastError` | *(no inline string args)* |
| `0x41c080` | `GetLastError` | *(no inline string args)* |
| `0x41c08f` | `GetLastError` | *(no inline string args)* |
| `0x41c848` | `GetCurrentProcess` | *(no inline string args)* |
| `0x41c855` | `OpenProcessToken` | *(no inline string args)* |
| `0x41c86e` | `GetTokenInformation` | *(no inline string args)* |
| `0x41c967` | `GetLastError` | *(no inline string args)* |
| `0x41cb23` | `ShellExecuteExW` | *(no inline string args)* |
| `0x41cb43` | `WaitForSingleObject` | *(no inline string args)* |
| `0x41cb53` | `GetExitCodeProcess` | *(no inline string args)* |
| `0x41cb62` | `GetLastError` | *(no inline string args)* |
| `0x41cb78` | `GetLastError` | *(no inline string args)* |
| `0x41ccc5` | `GetCurrentProcessId` | `<invalid>` (`0x4be1ae`, via `mov`) <br> `Warn` (`0x4bd44e`, via `mov`) <br> `Err!` (`0x4bf092`, via `mov`) <br> `Verb` (`0x4be08a`, via `mov`) |

### Local sub-calls (202)

| target | #calls |
|--------|--------|
| `0x44c724` | 47 |
| `0x404960` | 38 |
| `0x405940` | 13 |
| `0x40cd10` | 12 |
| `0x40ced0` | 8 |
| `0x495efa` | 7 |
| `0x485720` | 6 |
| `0x49d3e0` | 6 |
| `0x42a590` | 5 |
| `0x431a30` | 4 |
| `0x41b100` | 3 |
| `0x42d920` | 2 |
| `0x41bb70` | 2 |
| `0x40b4b0` | 2 |
| `0x41cc30` | 2 |
| `0x430f00` | 2 |
| `0x41ec60` | 2 |
| `0x40f550` | 2 |
| `0x4142b0` | 2 |
| `0x41f030` | 2 |
| `0x416780` | 2 |
| `0x422d60` | 2 |
| `0x40f6c0` | 1 |
| `0x41c3b0` | 1 |
| `0x4145b0` | 1 |
| `0x41c8c0` | 1 |
| `0x41e560` | 1 |
| `0x42c6e0` | 1 |
| `0x42d7d0` | 1 |
| `0x41f1e0` | 1 |
| `0x42d500` | 1 |
| `0x41f3d0` | 1 |
| `0x41dfc0` | 1 |
| `0x41f560` | 1 |
| `0x453320` | 1 |
| `0x44c771` | 1 |
| `0x416c70` | 1 |
| `0x415cc0` | 1 |
| `0x488f0b` | 1 |
| `0x41d710` | 1 |
| `0x41db90` | 1 |
| `0x4529b8` | 1 |
| `0x423010` | 1 |
| `0x422130` | 1 |
| `0x4839ac` | 1 |
| `0x422f90` | 1 |
| `0x483ea0` | 1 |
| `0x421dc0` | 1 |
| `0x422cd0` | 1 |
| `0x4225f0` | 1 |
| `0x423120` | 1 |
| `0x413f20` | 1 |
| `0x414de0` | 1 |

### .rdata/.data string refs (27)

| ins VA | kind | string va | text |
|--------|------|-----------|------|
| `0x41ad9e` | wstr | `0x4bd33e` | `install %s` |
| `0x41b207` | wstr | `0x4becee` | `ProductId already marked as installed, no action needed.` |
| `0x41b22a` | wstr | `0x4be14c` | `EasyAntiCheat_EOS` |
| `0x41b2c1` | wstr | `0x4b155a` | `Provides security for online multiplayer games.` |
| `0x41b2e6` | wstr | `0x4b15ba` | `Easy Anti-Cheat (Epic Online Services)` |
| `0x41b572` | wstr | `0x4bd8c6` | `GetServiceImagePathByType failed with %i` |
| `0x41b66b` | wstr | `0x4b1540` | `捁散獳琠⁯敲楧瑳祲搠湥敩dProvides security for online multiplayer games.` |
| `0x41b670` | cstr | `0x4bbb79` | `setup_error.error_registry` |
| `0x41b6f2` | wstr | `0x4bd7aa` | `OpenSCManager failed with %i` |
| `0x41b7e4` | wstr | `0x4bf03c` | ` (` |
| `0x41bd12` | wstr | `0x4bec88` | `ProductId already not installed, no action needed.` |
| `0x41c096` | wstr | `0x4bd95a` | `DeleteFile failed with %i` |
| `0x41c55e` | wstr | `0x4bdffa` | `Invalid ProductId` |
| `0x41ca3f` | wstr | `0x4bdee8` | ` --elevated` |
| `0x41ca6f` | wstr | `0x4bdef6` | `ated` |
| `0x41cac8` | wstr | `0x4bd328` | `runas` |
| `0x41cc84` | wstr | `0x4bd444` | `Info` |
| `0x41cc95` | wstr | `0x4be08a` | `Verb` |
| `0x41cc9e` | wstr | `0x4bf092` | `Err!` |
| `0x41cca7` | wstr | `0x4bd44e` | `Warn` |
| `0x41ccb0` | wstr | `0x4be1ae` | `<invalid>` |
| `0x41cd67` | wstr | `0x4be11e` | `[EAC Setup] [` |
| `0x41cdd5` | wstr | `0x4be132` | `] [` |
| `0x41cea5` | wstr | `0x4bf0ec` | `] ` |
| `0x41daac` | cstr | `0x4bbc10` | `ios_base::eofbit set` |
| `0x41dab1` | cstr | `0x4bbbfa` | `ios_base::failbit set` |
| `0x41dabc` | cstr | `0x4bbc25` | `ios_base::badbit set` |

## Verb `uninstall` (setup_action=2) — fn `0x41acef`

**Bounds:** `0x41acef .. 0x41dd92` (12451 bytes, 3531 insns).

### File-ops (14)

| site | api | string args |
|------|-----|-------------|
| `0x41ad18` | `CloseHandle` | *(no inline string args)* |
| `0x41aeb5` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41af80` | `CreateFileW` | *(no inline string args)* |
| `0x41afa2` | `CloseHandle` | *(no inline string args)* |
| `0x41afda` | `CreateFileW` | *(no inline string args)* |
| `0x41aff8` | `CloseHandle` | *(no inline string args)* |
| `0x41bde1` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c063` | `DeleteFileW` | *(no inline string args)* |
| `0x41c166` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c176` | `DeleteFileW` | *(no inline string args)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string args)* |
| `0x41c892` | `CloseHandle` | *(no inline string args)* |
| `0x41c913` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41cb86` | `CloseHandle` | *(no inline string args)* |

### SCM (2)

| site | api | string args |
|------|-----|-------------|
| `0x41b292` | `OpenSCManagerW` | *(no inline string args)* |
| `0x41b766` | `CloseServiceHandle` | *(no inline string args)* |

### Other imports (19)

| site | api | string args |
|------|-----|-------------|
| `0x41af99` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41afef` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41b406` | `Sleep` | *(no inline string args)* |
| `0x41b568` | `GetLastError` | *(no inline string args)* |
| `0x41b6e4` | `GetLastError` | *(no inline string args)* |
| `0x41be1a` | `GetLastError` | *(no inline string args)* |
| `0x41c071` | `GetLastError` | *(no inline string args)* |
| `0x41c080` | `GetLastError` | *(no inline string args)* |
| `0x41c08f` | `GetLastError` | *(no inline string args)* |
| `0x41c848` | `GetCurrentProcess` | *(no inline string args)* |
| `0x41c855` | `OpenProcessToken` | *(no inline string args)* |
| `0x41c86e` | `GetTokenInformation` | *(no inline string args)* |
| `0x41c967` | `GetLastError` | *(no inline string args)* |
| `0x41cb23` | `ShellExecuteExW` | *(no inline string args)* |
| `0x41cb43` | `WaitForSingleObject` | *(no inline string args)* |
| `0x41cb53` | `GetExitCodeProcess` | *(no inline string args)* |
| `0x41cb62` | `GetLastError` | *(no inline string args)* |
| `0x41cb78` | `GetLastError` | *(no inline string args)* |
| `0x41ccc5` | `GetCurrentProcessId` | `<invalid>` (`0x4be1ae`, via `mov`) <br> `Warn` (`0x4bd44e`, via `mov`) <br> `Err!` (`0x4bf092`, via `mov`) <br> `Verb` (`0x4be08a`, via `mov`) |

### Local sub-calls (194)

| target | #calls |
|--------|--------|
| `0x44c724` | 45 |
| `0x404960` | 38 |
| `0x405940` | 13 |
| `0x40cd10` | 12 |
| `0x495efa` | 7 |
| `0x40ced0` | 7 |
| `0x485720` | 6 |
| `0x49d3e0` | 6 |
| `0x42a590` | 5 |
| `0x431a30` | 4 |
| `0x40b4b0` | 2 |
| `0x41cc30` | 2 |
| `0x430f00` | 2 |
| `0x41ec60` | 2 |
| `0x40f550` | 2 |
| `0x4142b0` | 2 |
| `0x41f030` | 2 |
| `0x416780` | 2 |
| `0x422d60` | 2 |
| `0x41bb70` | 1 |
| `0x41c3b0` | 1 |
| `0x41b100` | 1 |
| `0x4145b0` | 1 |
| `0x41c8c0` | 1 |
| `0x41e560` | 1 |
| `0x42c6e0` | 1 |
| `0x42d7d0` | 1 |
| `0x41f1e0` | 1 |
| `0x42d500` | 1 |
| `0x41f3d0` | 1 |
| `0x41dfc0` | 1 |
| `0x41f560` | 1 |
| `0x453320` | 1 |
| `0x42d920` | 1 |
| `0x44c771` | 1 |
| `0x416c70` | 1 |
| `0x415cc0` | 1 |
| `0x488f0b` | 1 |
| `0x41d710` | 1 |
| `0x41db90` | 1 |
| `0x4529b8` | 1 |
| `0x423010` | 1 |
| `0x422130` | 1 |
| `0x4839ac` | 1 |
| `0x422f90` | 1 |
| `0x483ea0` | 1 |
| `0x421dc0` | 1 |
| `0x422cd0` | 1 |
| `0x4225f0` | 1 |
| `0x423120` | 1 |
| `0x413f20` | 1 |
| `0x414de0` | 1 |

### .rdata/.data string refs (27)

| ins VA | kind | string va | text |
|--------|------|-----------|------|
| `0x41ad9e` | wstr | `0x4bd33e` | `install %s` |
| `0x41b207` | wstr | `0x4becee` | `ProductId already marked as installed, no action needed.` |
| `0x41b22a` | wstr | `0x4be14c` | `EasyAntiCheat_EOS` |
| `0x41b2c1` | wstr | `0x4b155a` | `Provides security for online multiplayer games.` |
| `0x41b2e6` | wstr | `0x4b15ba` | `Easy Anti-Cheat (Epic Online Services)` |
| `0x41b572` | wstr | `0x4bd8c6` | `GetServiceImagePathByType failed with %i` |
| `0x41b66b` | wstr | `0x4b1540` | `捁散獳琠⁯敲楧瑳祲搠湥敩dProvides security for online multiplayer games.` |
| `0x41b670` | cstr | `0x4bbb79` | `setup_error.error_registry` |
| `0x41b6f2` | wstr | `0x4bd7aa` | `OpenSCManager failed with %i` |
| `0x41b7e4` | wstr | `0x4bf03c` | ` (` |
| `0x41bd12` | wstr | `0x4bec88` | `ProductId already not installed, no action needed.` |
| `0x41c096` | wstr | `0x4bd95a` | `DeleteFile failed with %i` |
| `0x41c55e` | wstr | `0x4bdffa` | `Invalid ProductId` |
| `0x41ca3f` | wstr | `0x4bdee8` | ` --elevated` |
| `0x41ca6f` | wstr | `0x4bdef6` | `ated` |
| `0x41cac8` | wstr | `0x4bd328` | `runas` |
| `0x41cc84` | wstr | `0x4bd444` | `Info` |
| `0x41cc95` | wstr | `0x4be08a` | `Verb` |
| `0x41cc9e` | wstr | `0x4bf092` | `Err!` |
| `0x41cca7` | wstr | `0x4bd44e` | `Warn` |
| `0x41ccb0` | wstr | `0x4be1ae` | `<invalid>` |
| `0x41cd67` | wstr | `0x4be11e` | `[EAC Setup] [` |
| `0x41cdd5` | wstr | `0x4be132` | `] [` |
| `0x41cea5` | wstr | `0x4bf0ec` | `] ` |
| `0x41daac` | cstr | `0x4bbc10` | `ios_base::eofbit set` |
| `0x41dab1` | cstr | `0x4bbbfa` | `ios_base::failbit set` |
| `0x41dabc` | cstr | `0x4bbc25` | `ios_base::badbit set` |

## Verb `repair` (setup_action=4) — fn `0x41ab8f`

**Bounds:** `0x41ab8f .. 0x41dd92` (12803 bytes, 3630 insns).

### File-ops (14)

| site | api | string args |
|------|-----|-------------|
| `0x41ad18` | `CloseHandle` | *(no inline string args)* |
| `0x41aeb5` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41af80` | `CreateFileW` | *(no inline string args)* |
| `0x41afa2` | `CloseHandle` | *(no inline string args)* |
| `0x41afda` | `CreateFileW` | *(no inline string args)* |
| `0x41aff8` | `CloseHandle` | *(no inline string args)* |
| `0x41bde1` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c063` | `DeleteFileW` | *(no inline string args)* |
| `0x41c166` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c176` | `DeleteFileW` | *(no inline string args)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string args)* |
| `0x41c892` | `CloseHandle` | *(no inline string args)* |
| `0x41c913` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41cb86` | `CloseHandle` | *(no inline string args)* |

### SCM (2)

| site | api | string args |
|------|-----|-------------|
| `0x41b292` | `OpenSCManagerW` | *(no inline string args)* |
| `0x41b766` | `CloseServiceHandle` | *(no inline string args)* |

### Other imports (20)

| site | api | string args |
|------|-----|-------------|
| `0x41ac40` | `Sleep` | *(no inline string args)* |
| `0x41af99` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41afef` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41b406` | `Sleep` | *(no inline string args)* |
| `0x41b568` | `GetLastError` | *(no inline string args)* |
| `0x41b6e4` | `GetLastError` | *(no inline string args)* |
| `0x41be1a` | `GetLastError` | *(no inline string args)* |
| `0x41c071` | `GetLastError` | *(no inline string args)* |
| `0x41c080` | `GetLastError` | *(no inline string args)* |
| `0x41c08f` | `GetLastError` | *(no inline string args)* |
| `0x41c848` | `GetCurrentProcess` | *(no inline string args)* |
| `0x41c855` | `OpenProcessToken` | *(no inline string args)* |
| `0x41c86e` | `GetTokenInformation` | *(no inline string args)* |
| `0x41c967` | `GetLastError` | *(no inline string args)* |
| `0x41cb23` | `ShellExecuteExW` | *(no inline string args)* |
| `0x41cb43` | `WaitForSingleObject` | *(no inline string args)* |
| `0x41cb53` | `GetExitCodeProcess` | *(no inline string args)* |
| `0x41cb62` | `GetLastError` | *(no inline string args)* |
| `0x41cb78` | `GetLastError` | *(no inline string args)* |
| `0x41ccc5` | `GetCurrentProcessId` | `<invalid>` (`0x4be1ae`, via `mov`) <br> `Warn` (`0x4bd44e`, via `mov`) <br> `Err!` (`0x4bf092`, via `mov`) <br> `Verb` (`0x4be08a`, via `mov`) |

### Local sub-calls (201)

| target | #calls |
|--------|--------|
| `0x44c724` | 47 |
| `0x404960` | 38 |
| `0x405940` | 13 |
| `0x40cd10` | 12 |
| `0x40ced0` | 8 |
| `0x495efa` | 7 |
| `0x485720` | 6 |
| `0x49d3e0` | 6 |
| `0x42a590` | 5 |
| `0x431a30` | 4 |
| `0x42d920` | 2 |
| `0x41bb70` | 2 |
| `0x41b100` | 2 |
| `0x40b4b0` | 2 |
| `0x41cc30` | 2 |
| `0x430f00` | 2 |
| `0x41ec60` | 2 |
| `0x40f550` | 2 |
| `0x4142b0` | 2 |
| `0x41f030` | 2 |
| `0x416780` | 2 |
| `0x422d60` | 2 |
| `0x40f6c0` | 1 |
| `0x41c3b0` | 1 |
| `0x4145b0` | 1 |
| `0x41c8c0` | 1 |
| `0x41e560` | 1 |
| `0x42c6e0` | 1 |
| `0x42d7d0` | 1 |
| `0x41f1e0` | 1 |
| `0x42d500` | 1 |
| `0x41f3d0` | 1 |
| `0x41dfc0` | 1 |
| `0x41f560` | 1 |
| `0x453320` | 1 |
| `0x44c771` | 1 |
| `0x416c70` | 1 |
| `0x415cc0` | 1 |
| `0x488f0b` | 1 |
| `0x41d710` | 1 |
| `0x41db90` | 1 |
| `0x4529b8` | 1 |
| `0x423010` | 1 |
| `0x422130` | 1 |
| `0x4839ac` | 1 |
| `0x422f90` | 1 |
| `0x483ea0` | 1 |
| `0x421dc0` | 1 |
| `0x422cd0` | 1 |
| `0x4225f0` | 1 |
| `0x423120` | 1 |
| `0x413f20` | 1 |
| `0x414de0` | 1 |

### .rdata/.data string refs (27)

| ins VA | kind | string va | text |
|--------|------|-----------|------|
| `0x41ad9e` | wstr | `0x4bd33e` | `install %s` |
| `0x41b207` | wstr | `0x4becee` | `ProductId already marked as installed, no action needed.` |
| `0x41b22a` | wstr | `0x4be14c` | `EasyAntiCheat_EOS` |
| `0x41b2c1` | wstr | `0x4b155a` | `Provides security for online multiplayer games.` |
| `0x41b2e6` | wstr | `0x4b15ba` | `Easy Anti-Cheat (Epic Online Services)` |
| `0x41b572` | wstr | `0x4bd8c6` | `GetServiceImagePathByType failed with %i` |
| `0x41b66b` | wstr | `0x4b1540` | `捁散獳琠⁯敲楧瑳祲搠湥敩dProvides security for online multiplayer games.` |
| `0x41b670` | cstr | `0x4bbb79` | `setup_error.error_registry` |
| `0x41b6f2` | wstr | `0x4bd7aa` | `OpenSCManager failed with %i` |
| `0x41b7e4` | wstr | `0x4bf03c` | ` (` |
| `0x41bd12` | wstr | `0x4bec88` | `ProductId already not installed, no action needed.` |
| `0x41c096` | wstr | `0x4bd95a` | `DeleteFile failed with %i` |
| `0x41c55e` | wstr | `0x4bdffa` | `Invalid ProductId` |
| `0x41ca3f` | wstr | `0x4bdee8` | ` --elevated` |
| `0x41ca6f` | wstr | `0x4bdef6` | `ated` |
| `0x41cac8` | wstr | `0x4bd328` | `runas` |
| `0x41cc84` | wstr | `0x4bd444` | `Info` |
| `0x41cc95` | wstr | `0x4be08a` | `Verb` |
| `0x41cc9e` | wstr | `0x4bf092` | `Err!` |
| `0x41cca7` | wstr | `0x4bd44e` | `Warn` |
| `0x41ccb0` | wstr | `0x4be1ae` | `<invalid>` |
| `0x41cd67` | wstr | `0x4be11e` | `[EAC Setup] [` |
| `0x41cdd5` | wstr | `0x4be132` | `] [` |
| `0x41cea5` | wstr | `0x4bf0ec` | `] ` |
| `0x41daac` | cstr | `0x4bbc10` | `ios_base::eofbit set` |
| `0x41dab1` | cstr | `0x4bbbfa` | `ios_base::failbit set` |
| `0x41dabc` | cstr | `0x4bbc25` | `ios_base::badbit set` |

## Verb `verify-installation` (setup_action=5) — fn `0x41acff`

**Bounds:** `0x41acff .. 0x41dd92` (12435 bytes, 3524 insns).

### File-ops (14)

| site | api | string args |
|------|-----|-------------|
| `0x41ad18` | `CloseHandle` | *(no inline string args)* |
| `0x41aeb5` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41af80` | `CreateFileW` | *(no inline string args)* |
| `0x41afa2` | `CloseHandle` | *(no inline string args)* |
| `0x41afda` | `CreateFileW` | *(no inline string args)* |
| `0x41aff8` | `CloseHandle` | *(no inline string args)* |
| `0x41bde1` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c063` | `DeleteFileW` | *(no inline string args)* |
| `0x41c166` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c176` | `DeleteFileW` | *(no inline string args)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string args)* |
| `0x41c892` | `CloseHandle` | *(no inline string args)* |
| `0x41c913` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41cb86` | `CloseHandle` | *(no inline string args)* |

### SCM (2)

| site | api | string args |
|------|-----|-------------|
| `0x41b292` | `OpenSCManagerW` | *(no inline string args)* |
| `0x41b766` | `CloseServiceHandle` | *(no inline string args)* |

### Other imports (19)

| site | api | string args |
|------|-----|-------------|
| `0x41af99` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41afef` | `GetFileInformationByHandle` | *(no inline string args)* |
| `0x41b406` | `Sleep` | *(no inline string args)* |
| `0x41b568` | `GetLastError` | *(no inline string args)* |
| `0x41b6e4` | `GetLastError` | *(no inline string args)* |
| `0x41be1a` | `GetLastError` | *(no inline string args)* |
| `0x41c071` | `GetLastError` | *(no inline string args)* |
| `0x41c080` | `GetLastError` | *(no inline string args)* |
| `0x41c08f` | `GetLastError` | *(no inline string args)* |
| `0x41c848` | `GetCurrentProcess` | *(no inline string args)* |
| `0x41c855` | `OpenProcessToken` | *(no inline string args)* |
| `0x41c86e` | `GetTokenInformation` | *(no inline string args)* |
| `0x41c967` | `GetLastError` | *(no inline string args)* |
| `0x41cb23` | `ShellExecuteExW` | *(no inline string args)* |
| `0x41cb43` | `WaitForSingleObject` | *(no inline string args)* |
| `0x41cb53` | `GetExitCodeProcess` | *(no inline string args)* |
| `0x41cb62` | `GetLastError` | *(no inline string args)* |
| `0x41cb78` | `GetLastError` | *(no inline string args)* |
| `0x41ccc5` | `GetCurrentProcessId` | `<invalid>` (`0x4be1ae`, via `mov`) <br> `Warn` (`0x4bd44e`, via `mov`) <br> `Err!` (`0x4bf092`, via `mov`) <br> `Verb` (`0x4be08a`, via `mov`) |

### Local sub-calls (193)

| target | #calls |
|--------|--------|
| `0x44c724` | 45 |
| `0x404960` | 38 |
| `0x405940` | 13 |
| `0x40cd10` | 12 |
| `0x495efa` | 7 |
| `0x40ced0` | 7 |
| `0x485720` | 6 |
| `0x49d3e0` | 6 |
| `0x42a590` | 5 |
| `0x431a30` | 4 |
| `0x40b4b0` | 2 |
| `0x41cc30` | 2 |
| `0x430f00` | 2 |
| `0x41ec60` | 2 |
| `0x40f550` | 2 |
| `0x4142b0` | 2 |
| `0x41f030` | 2 |
| `0x416780` | 2 |
| `0x422d60` | 2 |
| `0x41c3b0` | 1 |
| `0x41b100` | 1 |
| `0x4145b0` | 1 |
| `0x41c8c0` | 1 |
| `0x41e560` | 1 |
| `0x42c6e0` | 1 |
| `0x42d7d0` | 1 |
| `0x41f1e0` | 1 |
| `0x42d500` | 1 |
| `0x41f3d0` | 1 |
| `0x41dfc0` | 1 |
| `0x41f560` | 1 |
| `0x453320` | 1 |
| `0x42d920` | 1 |
| `0x44c771` | 1 |
| `0x416c70` | 1 |
| `0x415cc0` | 1 |
| `0x488f0b` | 1 |
| `0x41d710` | 1 |
| `0x41db90` | 1 |
| `0x4529b8` | 1 |
| `0x423010` | 1 |
| `0x422130` | 1 |
| `0x4839ac` | 1 |
| `0x422f90` | 1 |
| `0x483ea0` | 1 |
| `0x421dc0` | 1 |
| `0x422cd0` | 1 |
| `0x4225f0` | 1 |
| `0x423120` | 1 |
| `0x413f20` | 1 |
| `0x414de0` | 1 |

### .rdata/.data string refs (27)

| ins VA | kind | string va | text |
|--------|------|-----------|------|
| `0x41ad9e` | wstr | `0x4bd33e` | `install %s` |
| `0x41b207` | wstr | `0x4becee` | `ProductId already marked as installed, no action needed.` |
| `0x41b22a` | wstr | `0x4be14c` | `EasyAntiCheat_EOS` |
| `0x41b2c1` | wstr | `0x4b155a` | `Provides security for online multiplayer games.` |
| `0x41b2e6` | wstr | `0x4b15ba` | `Easy Anti-Cheat (Epic Online Services)` |
| `0x41b572` | wstr | `0x4bd8c6` | `GetServiceImagePathByType failed with %i` |
| `0x41b66b` | wstr | `0x4b1540` | `捁散獳琠⁯敲楧瑳祲搠湥敩dProvides security for online multiplayer games.` |
| `0x41b670` | cstr | `0x4bbb79` | `setup_error.error_registry` |
| `0x41b6f2` | wstr | `0x4bd7aa` | `OpenSCManager failed with %i` |
| `0x41b7e4` | wstr | `0x4bf03c` | ` (` |
| `0x41bd12` | wstr | `0x4bec88` | `ProductId already not installed, no action needed.` |
| `0x41c096` | wstr | `0x4bd95a` | `DeleteFile failed with %i` |
| `0x41c55e` | wstr | `0x4bdffa` | `Invalid ProductId` |
| `0x41ca3f` | wstr | `0x4bdee8` | ` --elevated` |
| `0x41ca6f` | wstr | `0x4bdef6` | `ated` |
| `0x41cac8` | wstr | `0x4bd328` | `runas` |
| `0x41cc84` | wstr | `0x4bd444` | `Info` |
| `0x41cc95` | wstr | `0x4be08a` | `Verb` |
| `0x41cc9e` | wstr | `0x4bf092` | `Err!` |
| `0x41cca7` | wstr | `0x4bd44e` | `Warn` |
| `0x41ccb0` | wstr | `0x4be1ae` | `<invalid>` |
| `0x41cd67` | wstr | `0x4be11e` | `[EAC Setup] [` |
| `0x41cdd5` | wstr | `0x4be132` | `] [` |
| `0x41cea5` | wstr | `0x4bf0ec` | `] ` |
| `0x41daac` | cstr | `0x4bbc10` | `ios_base::eofbit set` |
| `0x41dab1` | cstr | `0x4bbbfa` | `ios_base::failbit set` |
| `0x41dabc` | cstr | `0x4bbc25` | `ios_base::badbit set` |

## Verb `verify-and-install` (setup_action=6) — fn `0x41c3b0`

**Bounds:** `0x41c3b0 .. 0x41f5b5` (12805 bytes, 3669 insns).

### File-ops (6)

| site | api | string args |
|------|-----|-------------|
| `0x41c892` | `CloseHandle` | *(no inline string args)* |
| `0x41c913` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41cb86` | `CloseHandle` | *(no inline string args)* |
| `0x41e5d7` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41e857` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41f59c` | `GetTempPathW` | *(no inline string args)* |

### Registry (3)

| site | api | string args |
|------|-----|-------------|
| `0x41f465` | `RegOpenKeyExW` | *(no inline string args)* |
| `0x41f476` | `RegDeleteValueW` | *(no inline string args)* |
| `0x41f47f` | `RegCloseKey` | *(no inline string args)* |

### SCM (3)

| site | api | string args |
|------|-----|-------------|
| `0x41eda5` | `CreateServiceW` | *(no inline string args)* |
| `0x41eea2` | `ChangeServiceConfig2W` | *(no inline string args)* |
| `0x41eeae` | `CloseServiceHandle` | *(no inline string args)* |

### Other imports (15)

| site | api | string args |
|------|-----|-------------|
| `0x41c848` | `GetCurrentProcess` | *(no inline string args)* |
| `0x41c855` | `OpenProcessToken` | *(no inline string args)* |
| `0x41c86e` | `GetTokenInformation` | *(no inline string args)* |
| `0x41c967` | `GetLastError` | *(no inline string args)* |
| `0x41cb23` | `ShellExecuteExW` | *(no inline string args)* |
| `0x41cb43` | `WaitForSingleObject` | *(no inline string args)* |
| `0x41cb53` | `GetExitCodeProcess` | *(no inline string args)* |
| `0x41cb62` | `GetLastError` | *(no inline string args)* |
| `0x41cb78` | `GetLastError` | *(no inline string args)* |
| `0x41ccc5` | `GetCurrentProcessId` | `<invalid>` (`0x4be1ae`, via `mov`) <br> `Warn` (`0x4bd44e`, via `mov`) <br> `Err!` (`0x4bf092`, via `mov`) <br> `Verb` (`0x4be08a`, via `mov`) |
| `0x41e895` | `Sleep` | *(no inline string args)* |
| `0x41e8c8` | `GetLastError` | *(no inline string args)* |
| `0x41e96c` | `GetLastError` | *(no inline string args)* |
| `0x41eef9` | `GetLastError` | *(no inline string args)* |
| `0x41ef3a` | `GetLastError` | *(no inline string args)* |

### Local sub-calls (168)

| target | #calls |
|--------|--------|
| `0x44c724` | 35 |
| `0x404960` | 24 |
| `0x40cd10` | 11 |
| `0x495efa` | 9 |
| `0x485720` | 6 |
| `0x49d3e0` | 5 |
| `0x41e090` | 5 |
| `0x42a590` | 4 |
| `0x40b4b0` | 3 |
| `0x405940` | 3 |
| `0x422d60` | 3 |
| `0x422130` | 3 |
| `0x4839ac` | 3 |
| `0x40f6c0` | 3 |
| `0x40ced0` | 2 |
| `0x416780` | 2 |
| `0x4529b8` | 2 |
| `0x423010` | 2 |
| `0x422f90` | 2 |
| `0x483ea0` | 2 |
| `0x421dc0` | 2 |
| `0x422cd0` | 2 |
| `0x4329c0` | 2 |
| `0x431da0` | 2 |
| `0x41f8d0` | 2 |
| `0x42d920` | 1 |
| `0x44c771` | 1 |
| `0x416c70` | 1 |
| `0x415cc0` | 1 |
| `0x488f0b` | 1 |
| `0x41d710` | 1 |
| `0x41db90` | 1 |
| `0x4225f0` | 1 |
| `0x423120` | 1 |
| `0x413f20` | 1 |
| `0x414de0` | 1 |
| `0x423380` | 1 |
| `0x402c20` | 1 |
| `0x49c010` | 1 |
| `0x42a1c0` | 1 |
| `0x41f720` | 1 |
| `0x41f7a0` | 1 |
| `0x431300` | 1 |
| `0x41fc70` | 1 |
| `0x432b60` | 1 |
| `0x4331d0` | 1 |
| `0x4332d0` | 1 |
| `0x49b3e0` | 1 |
| `0x4332f0` | 1 |
| `0x485ca0` | 1 |
| `0x433410` | 1 |
| `0x433460` | 1 |
| `0x433040` | 1 |
| `0x49a370` | 1 |

### .rdata/.data string refs (42)

| ins VA | kind | string va | text |
|--------|------|-----------|------|
| `0x41c55e` | wstr | `0x4bdffa` | `Invalid ProductId` |
| `0x41ca3f` | wstr | `0x4bdee8` | ` --elevated` |
| `0x41ca6f` | wstr | `0x4bdef6` | `ated` |
| `0x41cac8` | wstr | `0x4bd328` | `runas` |
| `0x41cc84` | wstr | `0x4bd444` | `Info` |
| `0x41cc95` | wstr | `0x4be08a` | `Verb` |
| `0x41cc9e` | wstr | `0x4bf092` | `Err!` |
| `0x41cca7` | wstr | `0x4bd44e` | `Warn` |
| `0x41ccb0` | wstr | `0x4be1ae` | `<invalid>` |
| `0x41cd67` | wstr | `0x4be11e` | `[EAC Setup] [` |
| `0x41cdd5` | wstr | `0x4be132` | `] [` |
| `0x41cea5` | wstr | `0x4bf0ec` | `] ` |
| `0x41daac` | cstr | `0x4bbc10` | `ios_base::eofbit set` |
| `0x41dab1` | cstr | `0x4bbbfa` | `ios_base::failbit set` |
| `0x41dabc` | cstr | `0x4bbc25` | `ios_base::badbit set` |
| `0x41e4f3` | cstr | `0x4bc355` | `Easy Anti-Cheat Service (EOS)` |
| `0x41e513` | cstr | `0x4bc0d4` | `1.5.9` |
| `0x41e521` | cstr | `0x4bc3d5` | ` Copyright(C) Epic Games, Inc.\n\n ` |
| `0x41e647` | wstr | `0x4bdbb4` | `Empty service executable image path` |
| `0x41e709` | wstr | `0x4beea2` | `Easy Anti-Cheat Service (EOS)` |
| `0x41e7b5` | wstr | `0x4bdbf2` | `path` |
| `0x41e7c2` | wstr | `0x4bdbe4` | ` image path` |
| `0x41e7cd` | wstr | `0x4bdbd4` | `ecutable image path` |
| `0x41e7d8` | wstr | `0x4bdbc4` | `rvice executable image path` |
| `0x41e82c` | wstr | `0x4b1690` | `Easy Anti-Cheat Service ǿ` |
| `0x41e8d2` | wstr | `0x4bdaf4` | `CopyFileData failed with %i` |
| `0x41e97a` | wstr | `0x4bd918` | `GetModuleFileName failed with %i` |
| `0x41ea60` | wstr | `0x4beeb2` | `i-Cheat Service (EOS)` |
| `0x41eb86` | wstr | `0x4b16a0` | `i-Cheat Service ǿ` |
| `0x41ebbb` | wstr | `0x4beec2` | `Service (EOS)` |
| `0x41ebcb` | wstr | `0x4b16b0` | `Service ǿ` |
| `0x41ebf7` | wstr | `0x4beed2` | `(EOS)` |
| `0x41ef4a` | wstr | `0x4bd9fe` | `CreateService failed with %i` |
| `0x41f3dc` | wstr | `0x4b1668` | `oteKeys` |
| `0x41f3e7` | wstr | `0x4b1658` | `atformQuoteKeys` |
| `0x41f3f2` | wstr | `0x4b1648` | `s\Tpm\PlatformQuoteKeys` |
| `0x41f3fd` | wstr | `0x4b1638` | `\Services\Tpm\PlatformQuoteKeys` |
| `0x41f408` | wstr | `0x4b1628` | `ntrolSet\Services\Tpm\PlatformQuoteKeys` |
| `0x41f413` | wstr | `0x4b1618` | `urrentControlSet\Services\Tpm\PlatformQuoteKeys` |
| `0x41f421` | wstr | `0x4b1608` | `SYSTEM\CurrentControlSet\Services\Tpm\PlatformQuoteKeys` |
| `0x41f42f` | wstr | `0x4b1688` | `Key` |
| `0x41f43c` | wstr | `0x4b1678` | `EacQuoteKey` |

## Verb `qa-factory-reset` (setup_action=3) — fn `0x41bb70`

**Bounds:** `0x41bb70 .. 0x41ed07` (12695 bytes, 3617 insns).

### File-ops (10)

| site | api | string args |
|------|-----|-------------|
| `0x41bde1` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c063` | `DeleteFileW` | *(no inline string args)* |
| `0x41c166` | `SetFileAttributesW` | *(no inline string args)* |
| `0x41c176` | `DeleteFileW` | *(no inline string args)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string args)* |
| `0x41c892` | `CloseHandle` | *(no inline string args)* |
| `0x41c913` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41cb86` | `CloseHandle` | *(no inline string args)* |
| `0x41e5d7` | `GetModuleFileNameW` | *(no inline string args)* |
| `0x41e857` | `SetFileAttributesW` | *(no inline string args)* |

### Other imports (17)

| site | api | string args |
|------|-----|-------------|
| `0x41be1a` | `GetLastError` | *(no inline string args)* |
| `0x41c071` | `GetLastError` | *(no inline string args)* |
| `0x41c080` | `GetLastError` | *(no inline string args)* |
| `0x41c08f` | `GetLastError` | *(no inline string args)* |
| `0x41c848` | `GetCurrentProcess` | *(no inline string args)* |
| `0x41c855` | `OpenProcessToken` | *(no inline string args)* |
| `0x41c86e` | `GetTokenInformation` | *(no inline string args)* |
| `0x41c967` | `GetLastError` | *(no inline string args)* |
| `0x41cb23` | `ShellExecuteExW` | *(no inline string args)* |
| `0x41cb43` | `WaitForSingleObject` | *(no inline string args)* |
| `0x41cb53` | `GetExitCodeProcess` | *(no inline string args)* |
| `0x41cb62` | `GetLastError` | *(no inline string args)* |
| `0x41cb78` | `GetLastError` | *(no inline string args)* |
| `0x41ccc5` | `GetCurrentProcessId` | `<invalid>` (`0x4be1ae`, via `mov`) <br> `Warn` (`0x4bd44e`, via `mov`) <br> `Err!` (`0x4bf092`, via `mov`) <br> `Verb` (`0x4be08a`, via `mov`) |
| `0x41e895` | `Sleep` | *(no inline string args)* |
| `0x41e8c8` | `GetLastError` | *(no inline string args)* |
| `0x41e96c` | `GetLastError` | *(no inline string args)* |

### Local sub-calls (173)

| target | #calls |
|--------|--------|
| `0x44c724` | 38 |
| `0x404960` | 27 |
| `0x40cd10` | 11 |
| `0x495efa` | 7 |
| `0x405940` | 6 |
| `0x485720` | 6 |
| `0x49d3e0` | 6 |
| `0x42a590` | 5 |
| `0x41e090` | 5 |
| `0x40ced0` | 4 |
| `0x40b4b0` | 3 |
| `0x422d60` | 3 |
| `0x41f030` | 2 |
| `0x431a30` | 2 |
| `0x416780` | 2 |
| `0x4529b8` | 2 |
| `0x423010` | 2 |
| `0x422130` | 2 |
| `0x4839ac` | 2 |
| `0x422f90` | 2 |
| `0x483ea0` | 2 |
| `0x421dc0` | 2 |
| `0x422cd0` | 2 |
| `0x4329c0` | 2 |
| `0x42d7d0` | 1 |
| `0x41f1e0` | 1 |
| `0x42d500` | 1 |
| `0x40f550` | 1 |
| `0x41cc30` | 1 |
| `0x41f3d0` | 1 |
| `0x430f00` | 1 |
| `0x4142b0` | 1 |
| `0x41dfc0` | 1 |
| `0x41f560` | 1 |
| `0x453320` | 1 |
| `0x42d920` | 1 |
| `0x44c771` | 1 |
| `0x416c70` | 1 |
| `0x415cc0` | 1 |
| `0x488f0b` | 1 |
| `0x41d710` | 1 |
| `0x41db90` | 1 |
| `0x4225f0` | 1 |
| `0x423120` | 1 |
| `0x413f20` | 1 |
| `0x414de0` | 1 |
| `0x423380` | 1 |
| `0x402c20` | 1 |
| `0x49c010` | 1 |
| `0x42a1c0` | 1 |
| `0x41f720` | 1 |
| `0x41f7a0` | 1 |

### .rdata/.data string refs (39)

| ins VA | kind | string va | text |
|--------|------|-----------|------|
| `0x41bc96` | wstr | `0x4b1540` | `捁散獳琠⁯敲楧瑳祲搠湥敩dProvides security for online multiplayer games.` |
| `0x41bc9b` | cstr | `0x4bbb79` | `setup_error.error_registry` |
| `0x41bd12` | wstr | `0x4bec88` | `ProductId already not installed, no action needed.` |
| `0x41bd44` | wstr | `0x4be14c` | `EasyAntiCheat_EOS` |
| `0x41be21` | wstr | `0x4bd8c6` | `GetServiceImagePathByType failed with %i` |
| `0x41beff` | wstr | `0x4bf03c` | ` (` |
| `0x41c096` | wstr | `0x4bd95a` | `DeleteFile failed with %i` |
| `0x41c55e` | wstr | `0x4bdffa` | `Invalid ProductId` |
| `0x41ca3f` | wstr | `0x4bdee8` | ` --elevated` |
| `0x41ca6f` | wstr | `0x4bdef6` | `ated` |
| `0x41cac8` | wstr | `0x4bd328` | `runas` |
| `0x41cc84` | wstr | `0x4bd444` | `Info` |
| `0x41cc95` | wstr | `0x4be08a` | `Verb` |
| `0x41cc9e` | wstr | `0x4bf092` | `Err!` |
| `0x41cca7` | wstr | `0x4bd44e` | `Warn` |
| `0x41ccb0` | wstr | `0x4be1ae` | `<invalid>` |
| `0x41cd67` | wstr | `0x4be11e` | `[EAC Setup] [` |
| `0x41cdd5` | wstr | `0x4be132` | `] [` |
| `0x41cea5` | wstr | `0x4bf0ec` | `] ` |
| `0x41daac` | cstr | `0x4bbc10` | `ios_base::eofbit set` |
| `0x41dab1` | cstr | `0x4bbbfa` | `ios_base::failbit set` |
| `0x41dabc` | cstr | `0x4bbc25` | `ios_base::badbit set` |
| `0x41e4f3` | cstr | `0x4bc355` | `Easy Anti-Cheat Service (EOS)` |
| `0x41e513` | cstr | `0x4bc0d4` | `1.5.9` |
| `0x41e521` | cstr | `0x4bc3d5` | ` Copyright(C) Epic Games, Inc.\n\n ` |
| `0x41e647` | wstr | `0x4bdbb4` | `Empty service executable image path` |
| `0x41e709` | wstr | `0x4beea2` | `Easy Anti-Cheat Service (EOS)` |
| `0x41e7b5` | wstr | `0x4bdbf2` | `path` |
| `0x41e7c2` | wstr | `0x4bdbe4` | ` image path` |
| `0x41e7cd` | wstr | `0x4bdbd4` | `ecutable image path` |
| `0x41e7d8` | wstr | `0x4bdbc4` | `rvice executable image path` |
| `0x41e82c` | wstr | `0x4b1690` | `Easy Anti-Cheat Service ǿ` |
| `0x41e8d2` | wstr | `0x4bdaf4` | `CopyFileData failed with %i` |
| `0x41e97a` | wstr | `0x4bd918` | `GetModuleFileName failed with %i` |
| `0x41ea60` | wstr | `0x4beeb2` | `i-Cheat Service (EOS)` |
| `0x41eb86` | wstr | `0x4b16a0` | `i-Cheat Service ǿ` |
| `0x41ebbb` | wstr | `0x4beec2` | `Service (EOS)` |
| `0x41ebcb` | wstr | `0x4b16b0` | `Service ǿ` |
| `0x41ebf7` | wstr | `0x4beed2` | `(EOS)` |

## INSTALL drop-file list

INSTALL handler = `0x41ab80`. Enumeration of every `CreateFileW` / `WriteFile` /
`CopyFileW` / `MoveFileW` / `CreateDirectoryW` call with the inline string-arg chain 
captured by backwards push/lea scan.

| site | api | string args (push/lea) |
|------|-----|------------------------|
| `0x41af80` | `CreateFileW` | *(no inline string arg; computed path)* |
| `0x41afda` | `CreateFileW` | *(no inline string arg; computed path)* |

## UNINSTALL delete-file list

UNINSTALL handler = `0x41acef`. Enumeration of every `DeleteFileW` / `RemoveDirectoryW` /
`RegDeleteKeyW` / `RegDeleteValueW` call with inline string args.

| site | api | string args |
|------|-----|-------------|
| `0x41c063` | `DeleteFileW` | *(no inline string arg)* |
| `0x41c176` | `DeleteFileW` | *(no inline string arg)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string arg)* |

## QA-FACTORY-RESET destruction scope

QA-FACTORY-RESET handler = `0x41bb70` (setup_action=3; NO product-id required).
Enumeration of every destructive call in its body.

| site | api | string args |
|------|-----|-------------|
| `0x41c063` | `DeleteFileW` | *(no inline string arg)* |
| `0x41c176` | `DeleteFileW` | *(no inline string arg)* |
| `0x41c1f4` | `RemoveDirectoryW` | *(no inline string arg)* |

### Helpers called from destructive paths (one-hop IAT peek)

For each handler that delegates destructive work, peek one-hop into each local helper
and list its file/registry/SCM IAT calls.

#### From `install` (53 helpers)

| helper VA | size | notable APIs (api : string args) |
|-----------|------|----------------------------------|
| `0x41b100` | 12384 | `OpenSCManagerW`(); `DeleteFileW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x41bb70` | 12695 | `DeleteFileW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x41c3b0` | 12805 | `CreateServiceW`(); `RegDeleteValueW`() |
| `0x41c8c0` | 12433 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41cc30` | 12400 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41d710` | 12286 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41db90` | 12564 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41dfc0` | 12803 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41e560` | 12911 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41ec60` | 13879 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f030` | 12903 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f1e0` | 12471 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f3d0` | 12412 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f560` | 12519 | `MoveFileW`() |
| `0x42c6e0` | 12065 | `RegCreateKeyExW`(`Software\EasyAntiCheat_EOS`); `RegSetValueExW`(`ProductsInstalled`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d500` | 12209 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d7d0` | 12243 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x430f00` | 7706 | `OpenSCManagerW`(); `DeleteService`(); `OpenSCManagerW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x431a30` | 4842 | `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `CreateFileW`(); `CreateFileW`(); `WriteFile`() |

#### From `uninstall` (52 helpers)

| helper VA | size | notable APIs (api : string args) |
|-----------|------|----------------------------------|
| `0x41b100` | 12384 | `OpenSCManagerW`(); `DeleteFileW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x41bb70` | 12695 | `DeleteFileW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x41c3b0` | 12805 | `CreateServiceW`(); `RegDeleteValueW`() |
| `0x41c8c0` | 12433 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41cc30` | 12400 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41d710` | 12286 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41db90` | 12564 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41dfc0` | 12803 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41e560` | 12911 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41ec60` | 13879 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f030` | 12903 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f1e0` | 12471 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f3d0` | 12412 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f560` | 12519 | `MoveFileW`() |
| `0x42c6e0` | 12065 | `RegCreateKeyExW`(`Software\EasyAntiCheat_EOS`); `RegSetValueExW`(`ProductsInstalled`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d500` | 12209 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d7d0` | 12243 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x430f00` | 7706 | `OpenSCManagerW`(); `DeleteService`(); `OpenSCManagerW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x431a30` | 4842 | `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `CreateFileW`(); `CreateFileW`(); `WriteFile`() |

#### From `qa-factory-reset` (52 helpers)

| helper VA | size | notable APIs (api : string args) |
|-----------|------|----------------------------------|
| `0x41cc30` | 12400 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41d710` | 12286 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41db90` | 12564 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41dfc0` | 12803 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41e090` | 12595 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f030` | 12903 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f1e0` | 12471 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f3d0` | 12412 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f560` | 12519 | `MoveFileW`() |
| `0x42d500` | 12209 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d7d0` | 12243 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x430f00` | 7706 | `OpenSCManagerW`(); `DeleteService`(); `OpenSCManagerW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x431a30` | 4842 | `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `CreateFileW`(); `CreateFileW`(); `WriteFile`() |
| `0x4329c0` | 858 | `DeleteFileW`(); `RemoveDirectoryW`(); `CreateFileW`(); `CreateFileW`(); `WriteFile`(); `DeleteFileW`(); `RemoveDirectoryW`(); `MoveFileExW`() |

#### From `repair` (53 helpers)

| helper VA | size | notable APIs (api : string args) |
|-----------|------|----------------------------------|
| `0x41b100` | 12384 | `OpenSCManagerW`(); `DeleteFileW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x41bb70` | 12695 | `DeleteFileW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x41c3b0` | 12805 | `CreateServiceW`(); `RegDeleteValueW`() |
| `0x41c8c0` | 12433 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41cc30` | 12400 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41d710` | 12286 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41db90` | 12564 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41dfc0` | 12803 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41e560` | 12911 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41ec60` | 13879 | `CreateServiceW`(); `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f030` | 12903 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f1e0` | 12471 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f3d0` | 12412 | `RegDeleteValueW`(); `MoveFileW`() |
| `0x41f560` | 12519 | `MoveFileW`() |
| `0x42c6e0` | 12065 | `RegCreateKeyExW`(`Software\EasyAntiCheat_EOS`); `RegSetValueExW`(`ProductsInstalled`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d500` | 12209 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`); `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x42d7d0` | 12243 | `RegDeleteKeyW`(`Software\EasyAntiCheat_EOS`, `Software\EasyAntiCheat_EOS`) |
| `0x430f00` | 7706 | `OpenSCManagerW`(); `DeleteService`(); `OpenSCManagerW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`() |
| `0x431a30` | 4842 | `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `DeleteFileW`(); `RemoveDirectoryW`(); `CreateFileW`(); `CreateFileW`(); `WriteFile`() |

## Totals

- Handlers carved: **6**
- Install file-drop call sites: **2**
- Uninstall file-delete call sites: **3**
- QA-factory-reset file-delete call sites: **3**
- Registry writes total (across all handlers): **0**
- Registry deletes total (across all handlers): **1**
- Largest handler fn: `install` @ `0x41ab80` (12818 bytes).
