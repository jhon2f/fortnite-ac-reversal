# Stage 87 - svc SCM service configuration (register details)

Reverses the config passed to `CreateServiceW` / `ChangeServiceConfig2W`
and the access rights requested via `OpenSCManagerW` by
`EasyAntiCheat_EOS.exe` (I386, ImageBase `0x400000`) when it runs as
the installer verb `install` (handler `0x41ab80`, Stage 77).

## IAT thunks

| API | IAT VA |
|-----|--------|
| `CreateServiceW` | `0x4cc1b0` |
| `ChangeServiceConfig2W` | `0x4cc19c` |
| `OpenSCManagerW` | `0x4cc1e8` |

- `CreateServiceW`        call sites: **2**
- `ChangeServiceConfig2W` call sites: **1**
- `OpenSCManagerW`        call sites: **5**

## 1. `CreateServiceW` - full 13-argument map

### Call site [0] @ `0x41eda5`  **(user-mode service)**

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `hSCManager` | `0x41ed9a` | `[ebp + 8]` | <memory operand `ebp + 8`> |
| 1 | `lpServiceName` | `0x41ed96` | `[ebx]` | <memory operand `ebx`> |
| 2 | `lpDisplayName` | `0x41ed92` | `[eax]` | <memory operand `eax`> |
| 3 | `dwDesiredAccess` | `0x41ed8d` | `0x000f01ff` | SERVICE_ALL_ACCESS |
| 4 | `dwServiceType` | `0x41ed8d` | `0x00000010` | SERVICE_WIN32_OWN_PROCESS |
| 5 | `dwStartType` | `0x41ed8d` | `0x00000003` | SERVICE_DEMAND_START |
| 6 | `dwErrorControl` | `0x41ed8d` | `0x00000001` | SERVICE_ERROR_NORMAL |
| 7 | `lpBinaryPathName` | `0x41ed82` | `lea ebp - 0x38` | <local/computed addr via `ebp - 0x38`> |
| 8 | `lpLoadOrderGroup` | `0x41ed7d` | `0x00000000` | constant 0 (0x0) |
| 9 | `lpdwTagId` | `0x41ed7d` | `0x00000000` | constant 0 (0x0) |
| 10 | `lpDependencies` | `0x41ed7d` | `0x00000000` | constant 0 (0x0) |
| 11 | `lpServiceStartName` | `0x41ed7d` | `0x00000000` | constant 0 (0x0) |
| 12 | `lpPassword` | `0x41ed9d` | `0x00000000` | constant 0 (0x0) |

### Call site [1] @ `0x428549`  **(kernel-driver service)**

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `hSCManager` | `0x42852e` | `esi` | <reg from unknown> |
| 1 | `lpServiceName` | `0x428541` | `0x004bd24c` | LPCWSTR "EasyAntiCheat_EOSSys" |
| 2 | `lpDisplayName` | `0x428539` | `0x004bd24c` | LPCWSTR "EasyAntiCheat_EOSSys" |
| 3 | `dwDesiredAccess` | `0x428529` | `0x00010030` | SERVICE_STOP|SERVICE_START|0x10000 |
| 4 | `dwServiceType` | `0x428529` | `0x00000001` | SERVICE_KERNEL_DRIVER |
| 5 | `dwStartType` | `0x428529` | `0x00000003` | SERVICE_DEMAND_START |
| 6 | `dwErrorControl` | `0x428529` | `0x00000000` | SERVICE_ERROR_IGNORE |
| 7 | `lpBinaryPathName` | `0x42851e` | `eax` | <reg from unknown> |
| 8 | `lpLoadOrderGroup` | `0x428519` | `0x00000000` | constant 0 (0x0) |
| 9 | `lpdwTagId` | `0x428519` | `0x00000000` | constant 0 (0x0) |
| 10 | `lpDependencies` | `0x428519` | `0x00000000` | constant 0 (0x0) |
| 11 | `lpServiceStartName` | `0x428519` | `0x00000000` | constant 0 (0x0) |
| 12 | `lpPassword` | `0x428531` | `0x00000000` | constant 0 (0x0) |

### Backward disasm window for canonical CreateServiceW call

```
0x0041ed00  sub    esp, 0x10
0x0041ed03  mov    esi, eax
0x0041ed05  jmp    0x41ed24
0x0041ed07  lea    edx, [eax + 1]
0x0041ed0a  mov    dword ptr [ebp - 0x44], edx
0x0041ed0d  mov    edx, esi
0x0041ed0f  cmp    ecx, 8
0x0041ed12  jb     0x41ed17
0x0041ed14  mov    edx, dword ptr [ebp - 0x54]
0x0041ed17  mov    word ptr [edx + eax*2], 0x22
0x0041ed1d  mov    word ptr [edx + eax*2 + 2], 0
0x0041ed24  mov    eax, dword ptr [ebp + 0x10]
0x0041ed27  movsd  xmm0, qword ptr [esi + 0x10]
0x0041ed2c  movsd  qword ptr [ebp - 0x28], xmm0
0x0041ed31  movups xmm0, xmmword ptr [esi]
0x0041ed34  movups xmmword ptr [ebp - 0x38], xmm0
0x0041ed38  mov    dword ptr [esi + 0x10], 0
0x0041ed3f  mov    dword ptr [esi + 0x14], 7
0x0041ed46  mov    word ptr [esi], 0
0x0041ed4b  cmp    dword ptr [ebp - 0x24], 8
0x0041ed4f  jb     0x41ed5f
0x0041ed51  mov    ecx, dword ptr [ebp - 0x38]
0x0041ed54  mov    ebx, dword ptr [ebp + 0xc]
0x0041ed57  cmp    dword ptr [eax + 0x14], 8
0x0041ed5b  jae    0x41ed6b
0x0041ed5d  jmp    0x41ed6d
0x0041ed5f  lea    ecx, [ebp - 0x38]
0x0041ed62  mov    ebx, dword ptr [ebp + 0xc]
0x0041ed65  cmp    dword ptr [eax + 0x14], 8
0x0041ed69  jb     0x41ed6d
0x0041ed6b  mov    eax, dword ptr [eax]
0x0041ed6d  mov    edx, dword ptr [ebp + 8]
0x0041ed70  cmp    dword ptr [ebx + 0x14], 8
0x0041ed74  mov    esi, ebx
0x0041ed76  jb     0x41ed7a
0x0041ed78  mov    esi, dword ptr [ebx]
0x0041ed7a  xorps  xmm0, xmm0
0x0041ed7d  movups xmmword ptr [esp + 0x20], xmm0
0x0041ed82  mov    dword ptr [esp + 0x1c], ecx
0x0041ed86  movaps xmm0, xmmword ptr [0x4b16c0]
0x0041ed8d  movups xmmword ptr [esp + 0xc], xmm0
0x0041ed92  mov    dword ptr [esp + 8], eax
0x0041ed96  mov    dword ptr [esp + 4], esi
0x0041ed9a  mov    dword ptr [esp], edx
0x0041ed9d  mov    dword ptr [esp + 0x30], 0
0x0041eda5  call   dword ptr [0x4cc1b0]    ; ADVAPI32.dll!CreateServiceW
```

## 2. `ChangeServiceConfig2W` - extended configuration

### Call site [0] @ `0x41eea2`

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `hService` | `0x41ee97` | `esi` | <reg from unknown> |
| 1 | `dwInfoLevel` | `0x41ee9a` | `0x00000001` | SERVICE_CONFIG_DESCRIPTION |
| 2 | `lpInfo` | `0x41ee93` | `lea ebp - 0x3c` | <local/computed addr via `ebp - 0x3c`> |

```
0x0041ee81  sub    esp, 8
0x0041ee84  cmp    dword ptr [ebp - 0x24], 8
0x0041ee88  jb     0x41ee8d
0x0041ee8a  mov    edi, dword ptr [ebp - 0x38]
0x0041ee8d  mov    dword ptr [ebp - 0x3c], edi
0x0041ee90  lea    eax, [ebp - 0x3c]
0x0041ee93  mov    dword ptr [esp + 8], eax
0x0041ee97  mov    dword ptr [esp], esi
0x0041ee9a  mov    dword ptr [esp + 4], 1
0x0041eea2  call   dword ptr [0x4cc19c]    ; ADVAPI32.dll!ChangeServiceConfig2W
```

## 3. `OpenSCManagerW` - SCM-handle access rights

### Call site [0] @ `0x41b292`

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `lpMachineName` | `0x41b290` | `0x00000000` | constant 0 (0x0) |
| 1 | `lpDatabaseName` | `0x41b28e` | `0x00000000` | constant 0 (0x0) |
| 2 | `dwDesiredAccess` | `0x41b28c` | `0x00000002` | SC_MANAGER_CREATE_SERVICE |

### Call site [1] @ `0x4284f8`

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `lpMachineName` | `0x4284f6` | `0x00000000` | constant 0 (0x0) |
| 1 | `lpDatabaseName` | `0x4284f4` | `0x00000000` | constant 0 (0x0) |
| 2 | `dwDesiredAccess` | `0x4284f2` | `0x00000002` | SC_MANAGER_CREATE_SERVICE |

### Call site [2] @ `0x430bd8`

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `lpMachineName` | `0x430bd6` | `0x00000000` | constant 0 (0x0) |
| 1 | `lpDatabaseName` | `0x430bd4` | `0x00000000` | constant 0 (0x0) |
| 2 | `dwDesiredAccess` | `0x430bd2` | `0x00000001` | SC_MANAGER_CONNECT |

### Call site [3] @ `0x430f31`

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `lpMachineName` | `0x430f2f` | `0x00000000` | constant 0 (0x0) |
| 1 | `lpDatabaseName` | `0x430f2d` | `0x00000000` | constant 0 (0x0) |
| 2 | `dwDesiredAccess` | `0x430f2b` | `0x00000001` | SC_MANAGER_CONNECT |

### Call site [4] @ `0x431397`

| arg# | name | push VA | value | interpretation |
|------|------|---------|-------|----------------|
| 0 | `lpMachineName` | `0x431395` | `0x00000000` | constant 0 (0x0) |
| 1 | `lpDatabaseName` | `0x431393` | `0x00000000` | constant 0 (0x0) |
| 2 | `dwDesiredAccess` | `0x431391` | `0x00000001` | SC_MANAGER_CONNECT |

## 4. Classification

- **Service type**  (`dwServiceType`):  `0x10` = **SERVICE_WIN32_OWN_PROCESS**
- **Start type**    (`dwStartType`):    `0x3` = **SERVICE_DEMAND_START**
- **Error control** (`dwErrorControl`): `0x1` = **SERVICE_ERROR_NORMAL**

svc registers **2 service(s)** via CreateServiceW:
  [0] call @ `0x41eda5` -> **user-mode Win32 own-process service** (SERVICE_WIN32_OWN_PROCESS = `0x10`) | start = **SERVICE_DEMAND_START** | errctl = **SERVICE_ERROR_NORMAL** | access = `0xf01ff`
  [1] call @ `0x428549` -> **kernel-driver service** (SERVICE_KERNEL_DRIVER = `0x01`) | start = **SERVICE_DEMAND_START** | errctl = **SERVICE_ERROR_IGNORE** | access = `0x10030`

EAC installs **two** services from a single binary: a user-mode Win32 own-process watchdog AND a kernel-driver pair. Both use SERVICE_DEMAND_START (SCM launches them on request, not at boot).

### Service-name / binary-path / dependencies (both registrations)

**Call @ `0x41eda5` (user-mode service)**
  - `lpServiceName`      = <memory operand `ebx`>
  - `lpDisplayName`      = <memory operand `eax`>
  - `lpBinaryPathName`   = <local/computed addr via `ebp - 0x38`>
  - `lpLoadOrderGroup`   = constant 0 (0x0)
  - `lpDependencies`     = constant 0 (0x0)
  - `lpServiceStartName` = constant 0 (0x0)  (NULL => LocalSystem)
  - `lpPassword`         = constant 0 (0x0)

**Call @ `0x428549` (kernel-driver service)**
  - `lpServiceName`      = LPCWSTR "EasyAntiCheat_EOSSys"
  - `lpDisplayName`      = LPCWSTR "EasyAntiCheat_EOSSys"
  - `lpBinaryPathName`   = <reg from unknown>
  - `lpLoadOrderGroup`   = constant 0 (0x0)
  - `lpDependencies`     = constant 0 (0x0)
  - `lpServiceStartName` = constant 0 (0x0)  (NULL => LocalSystem)
  - `lpPassword`         = constant 0 (0x0)

## 5. Counts

- CreateServiceW calls:        **2**
- ChangeServiceConfig2W calls: **1**
- OpenSCManagerW calls:        **5**
- ServiceType resolved:        **1**
- StartType resolved:          **1**
- ErrorControl resolved:       **1**
