# EAC Every Nt* / Zw* / Ke* etc Kernel-API Name Byte-Grep

Generated: 2026-11-23 14:35:10

Byte-grep every PE for kernel API names with prefix Nt/Zw/Ke/Mm/Ps/Ob/Io/Se/Hal/Cm/Ex/Rtl/Ki/Flt/Fs.

| binary | unique kernel-API names |
|---|---:|
| driver | 3 |
| bdll | 2 |
| adll | 21 |
| eossdk | 5 |
| launcher | 9 |
| svc | 3 |
| **union** | **40** |

## driver — 3 names

- `FltRegisterFilter`
- `PsBnH9`
- `SeBqUD`

## bdll — 2 names

- `ExH3EpH9`
- `KeUgAi`

## adll — 21 names

- `CmAnyJ`
- `CmYD0O`
- `FsSlrj8`
- `IoEnGRdiv`
- `IoKpSO`
- `KeUgAi`
- `KiGsZA`
- `MmZjI1`
- `NtAllocateVirtualMemory`
- `NtCbnp`
- `NtCreateUserProcess`
- `NtSpgy`
- `NtWow64AllocateVirtualMemory64`
- `NtWow64WriteVirtualMemory64`
- `NtWriteVirtualMemory`
- `ObAcsK`
- `ObB0j6u`
- `PsOz7d`
- `SeH0Od`
- `SeHFE6H`
- `ZwJ35wk`

## eossdk — 5 names

- `NtAllocateVirtualMemoryEx`
- `RtlAreLongPathsEnabled`
- `RtlVerifyVersionInfo`
- `RtlVirtualUnwind`
- `SeLockMemoryPrivilege`

## launcher — 9 names

- `ExD3EPE`
- `ExXMDV`
- `RtlCaptureContext`
- `RtlGetVersion`
- `RtlLookupFunctionEntry`
- `RtlPcToFileHeader`
- `RtlUnwind`
- `RtlUnwindEx`
- `RtlVirtualUnwind`

## svc — 3 names

- `NtQueryObject`
- `NtQuerySystemInformation`
- `RtlUnwind`

