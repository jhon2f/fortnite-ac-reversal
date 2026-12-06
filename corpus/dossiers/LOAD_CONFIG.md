# EAC Every PE Load Config Directory

Generated: 2026-11-23 13:43:01

Byte-verified Load Config Directory extraction for every EAC PE.  Contains Control Flow Guard (CFG) settings, SEH handler counts, security cookies, process-wide flags.

## Summary — CFG / security key fields

| binary | has_load_config | SEHandlerCount | GuardCFFunctionCount | GuardFlags | SecurityCookie VA |
|---|---|---:|---:|---|---|
| driver | ✓ | 0 | 0 | `0x100` | `0x140327188` |
| bdll | — | — | — | — | — |
| adll | — | — | — | — | — |
| eossdk | ✓ | 0 | 0 | `0x100` | `0x182c72540` |
| launcher | ✓ | 0 | 5,759 | `0x10500` | `0x14049ed00` |
| svc | ✓ | 214 | 758 | `0x10500` | `0x4d2340` |

## driver

### Decoded GuardFlags

- `CF_INSTRUMENTED`

### Key fields (byte-verified from Load Config struct)

| field | value |
|---|---|
| `Size` | `0x140` (320) |
| `TimeDateStamp` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `SecurityCookie` | `0x140327188` (5,372,014,984) |
| `SEHandlerTable` | `0x0` (0) |
| `SEHandlerCount` | `0x0` (0) |
| `GuardCFCheckFunctionPointer` | `0x14031dde0` (5,371,977,184) |
| `GuardCFDispatchFunctionPointer` | `0x14031dde8` (5,371,977,192) |
| `GuardCFFunctionTable` | `0x0` (0) |
| `GuardCFFunctionCount` | `0x0` (0) |
| `GuardFlags` | `0x100` (256) |
| `GuardAddressTakenIatEntryTable` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x0` (0) |
| `GuardLongJumpTargetTable` | `0x0` (0) |
| `GuardLongJumpTargetCount` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `CHPEMetadataPointer` | `0x0` (0) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `HotPatchTableOffset` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardEHContinuationCount` | `0x0` (0) |

## bdll

_(no load config directory)_

## adll

_(no load config directory)_

## eossdk

### Decoded GuardFlags

- `CF_INSTRUMENTED`

### Key fields (byte-verified from Load Config struct)

| field | value |
|---|---|
| `Size` | `0x140` (320) |
| `TimeDateStamp` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `SecurityCookie` | `0x182c72540` (6,489,056,576) |
| `SEHandlerTable` | `0x0` (0) |
| `SEHandlerCount` | `0x0` (0) |
| `GuardCFCheckFunctionPointer` | `0x181a791a8` (6,470,209,960) |
| `GuardCFDispatchFunctionPointer` | `0x181a791b0` (6,470,209,968) |
| `GuardCFFunctionTable` | `0x0` (0) |
| `GuardCFFunctionCount` | `0x0` (0) |
| `GuardFlags` | `0x100` (256) |
| `GuardAddressTakenIatEntryTable` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x0` (0) |
| `GuardLongJumpTargetTable` | `0x0` (0) |
| `GuardLongJumpTargetCount` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `CHPEMetadataPointer` | `0x0` (0) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `HotPatchTableOffset` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x182b7a29c` (6,488,040,092) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardEHContinuationCount` | `0x0` (0) |

## launcher

### Decoded GuardFlags

- `CF_INSTRUMENTED`
- `CF_FUNCTION_TABLE_PRESENT`
- `CF_LONGJUMP_TABLE_PRESENT`

### Key fields (byte-verified from Load Config struct)

| field | value |
|---|---|
| `Size` | `0x140` (320) |
| `TimeDateStamp` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `SecurityCookie` | `0x14049ed00` (5,373,553,920) |
| `SEHandlerTable` | `0x0` (0) |
| `SEHandlerCount` | `0x0` (0) |
| `GuardCFCheckFunctionPointer` | `0x140469c68` (5,373,336,680) |
| `GuardCFDispatchFunctionPointer` | `0x140469c70` (5,373,336,688) |
| `GuardCFFunctionTable` | `0x14046424d` (5,373,313,613) |
| `GuardCFFunctionCount` | `0x167f` (5,759) |
| `GuardFlags` | `0x10500` (66,816) |
| `GuardAddressTakenIatEntryTable` | `0x140469c49` (5,373,336,649) |
| `GuardAddressTakenIatEntryCount` | `0x1` (1) |
| `GuardLongJumpTargetTable` | `0x140469c4d` (5,373,336,653) |
| `GuardLongJumpTargetCount` | `0x5` (5) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `CHPEMetadataPointer` | `0x0` (0) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `HotPatchTableOffset` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardEHContinuationCount` | `0x0` (0) |

## svc

### Decoded GuardFlags

- `CF_INSTRUMENTED`
- `CF_FUNCTION_TABLE_PRESENT`
- `CF_LONGJUMP_TABLE_PRESENT`

### Key fields (byte-verified from Load Config struct)

| field | value |
|---|---|
| `Size` | `0xc0` (192) |
| `TimeDateStamp` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `SecurityCookie` | `0x4d2340` (5,055,296) |
| `SEHandlerTable` | `0x4caaa8` (5,024,424) |
| `SEHandlerCount` | `0xd6` (214) |
| `GuardCFCheckFunctionPointer` | `0x4cb9d8` (5,028,312) |
| `GuardCFDispatchFunctionPointer` | `0x0` (0) |
| `GuardCFFunctionTable` | `0x4cae00` (5,025,280) |
| `GuardCFFunctionCount` | `0x2f6` (758) |
| `GuardFlags` | `0x10500` (66,816) |
| `GuardAddressTakenIatEntryTable` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x0` (0) |
| `GuardLongJumpTargetTable` | `0x0` (0) |
| `GuardLongJumpTargetCount` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `CHPEMetadataPointer` | `0x0` (0) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `HotPatchTableOffset` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardEHContinuationCount` | `0x0` (0) |

