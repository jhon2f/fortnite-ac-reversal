# EAC IMAGE_LOAD_CONFIG_DIRECTORY Full Byte-Decode

Generated: 2026-11-23 15:41:02

## Load-Config struct size per PE

| binary | has Load Config | struct size |
|---|:-:|---:|
| driver | YES | 320 |
| bdll | - | - |
| adll | - | - |
| eossdk | YES | 320 |
| launcher | YES | 320 |
| svc | YES | 192 |

## Security fields matrix (byte-verified)

| field | driver | bdll | adll | eossdk | launcher | svc |
|---|---|---|---|---|---|---|
| SecurityCookie | `0x140327188` | - | - | `0x182c72540` | `0x14049ed00` | `0x4d2340` |
| SEHandlerTable | 0 | - | - | 0 | 0 | `0x4caaa8` |
| SEHandlerCount | 0 | - | - | 0 | 0 | `0xd6` |
| GuardCFCheckFunctionPointer | `0x14031dde0` | - | - | `0x181a791a8` | `0x140469c68` | `0x4cb9d8` |
| GuardCFDispatchFunctionPointer | `0x14031dde8` | - | - | `0x181a791b0` | `0x140469c70` | 0 |
| GuardCFFunctionTable | 0 | - | - | 0 | `0x14046424d` | `0x4cae00` |
| GuardCFFunctionCount | 0 | - | - | 0 | `0x167f` | `0x2f6` |
| GuardFlags | `0x100` | - | - | `0x100` | `0x10500` | `0x10500` |
| CodeIntegrityFlags | 0 | - | - | 0 | 0 | 0 |
| GuardAddressTakenIatEntryCount | 0 | - | - | 0 | `0x1` | 0 |
| GuardLongJumpTargetCount | 0 | - | - | 0 | `0x5` | 0 |
| GuardEHContinuationCount | 0 | - | - | 0 | 0 | 0 |
| GuardXFGCheckFunctionPointer | `0x14031ddf0` | - | - | `0x181a791b8` | `0x140469c78` | 0 |

## driver - all fields

| field | value |
|---|---|
| `CHPEMetadataPointer` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `CastGuardOsDeterminedFailureMode` | `0x14031de08` (5371977224) |
| `CodeIntegrityCatalog` | `0x0` (0) |
| `CodeIntegrityCatalogOffset` | `0x0` (0) |
| `CodeIntegrityFlags` | `0x0` (0) |
| `CodeIntegrityReserved` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `DependentLoadFlags` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `EditList` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x0` (0) |
| `GuardAddressTakenIatEntryTable` | `0x0` (0) |
| `GuardCFCheckFunctionPointer` | `0x14031dde0` (5371977184) |
| `GuardCFDispatchFunctionPointer` | `0x14031dde8` (5371977192) |
| `GuardCFFunctionCount` | `0x0` (0) |
| `GuardCFFunctionTable` | `0x0` (0) |
| `GuardEHContinuationCount` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardFlags` | `0x100` (256) |
| `GuardLongJumpTargetCount` | `0x0` (0) |
| `GuardLongJumpTargetTable` | `0x0` (0) |
| `GuardMemcpyFunctionPointer` | `0x0` (0) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `GuardXFGCheckFunctionPointer` | `0x14031ddf0` (5371977200) |
| `GuardXFGDispatchFunctionPointer` | `0x14031ddf8` (5371977208) |
| `GuardXFGTableDispatchFunctionPointer` | `0x14031de00` (5371977216) |
| `HotPatchTableOffset` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `Reserved2` | `0x0` (0) |
| `Reserved3` | `0x0` (0) |
| `SEHandlerCount` | `0x0` (0) |
| `SEHandlerTable` | `0x0` (0) |
| `SecurityCookie` | `0x140327188` (5372014984) |
| `Size` | `0x140` (320) |
| `TimeDateStamp` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x0` (0) |

## eossdk - all fields

| field | value |
|---|---|
| `CHPEMetadataPointer` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `CastGuardOsDeterminedFailureMode` | `0x181a791d0` (6470210000) |
| `CodeIntegrityCatalog` | `0x0` (0) |
| `CodeIntegrityCatalogOffset` | `0x0` (0) |
| `CodeIntegrityFlags` | `0x0` (0) |
| `CodeIntegrityReserved` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `DependentLoadFlags` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `EditList` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x0` (0) |
| `GuardAddressTakenIatEntryTable` | `0x0` (0) |
| `GuardCFCheckFunctionPointer` | `0x181a791a8` (6470209960) |
| `GuardCFDispatchFunctionPointer` | `0x181a791b0` (6470209968) |
| `GuardCFFunctionCount` | `0x0` (0) |
| `GuardCFFunctionTable` | `0x0` (0) |
| `GuardEHContinuationCount` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardFlags` | `0x100` (256) |
| `GuardLongJumpTargetCount` | `0x0` (0) |
| `GuardLongJumpTargetTable` | `0x0` (0) |
| `GuardMemcpyFunctionPointer` | `0x181a791d8` (6470210008) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `GuardXFGCheckFunctionPointer` | `0x181a791b8` (6470209976) |
| `GuardXFGDispatchFunctionPointer` | `0x181a791c0` (6470209984) |
| `GuardXFGTableDispatchFunctionPointer` | `0x181a791c8` (6470209992) |
| `HotPatchTableOffset` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `Reserved2` | `0x0` (0) |
| `Reserved3` | `0x0` (0) |
| `SEHandlerCount` | `0x0` (0) |
| `SEHandlerTable` | `0x0` (0) |
| `SecurityCookie` | `0x182c72540` (6489056576) |
| `Size` | `0x140` (320) |
| `TimeDateStamp` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x182b7a29c` (6488040092) |

## launcher - all fields

| field | value |
|---|---|
| `CHPEMetadataPointer` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `CastGuardOsDeterminedFailureMode` | `0x140469c90` (5373336720) |
| `CodeIntegrityCatalog` | `0x0` (0) |
| `CodeIntegrityCatalogOffset` | `0x0` (0) |
| `CodeIntegrityFlags` | `0x0` (0) |
| `CodeIntegrityReserved` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `DependentLoadFlags` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `EditList` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x1` (1) |
| `GuardAddressTakenIatEntryTable` | `0x140469c49` (5373336649) |
| `GuardCFCheckFunctionPointer` | `0x140469c68` (5373336680) |
| `GuardCFDispatchFunctionPointer` | `0x140469c70` (5373336688) |
| `GuardCFFunctionCount` | `0x167f` (5759) |
| `GuardCFFunctionTable` | `0x14046424d` (5373313613) |
| `GuardEHContinuationCount` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardFlags` | `0x10500` (66816) |
| `GuardLongJumpTargetCount` | `0x5` (5) |
| `GuardLongJumpTargetTable` | `0x140469c4d` (5373336653) |
| `GuardMemcpyFunctionPointer` | `0x140469c98` (5373336728) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `GuardXFGCheckFunctionPointer` | `0x140469c78` (5373336696) |
| `GuardXFGDispatchFunctionPointer` | `0x140469c80` (5373336704) |
| `GuardXFGTableDispatchFunctionPointer` | `0x140469c88` (5373336712) |
| `HotPatchTableOffset` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `Reserved2` | `0x0` (0) |
| `Reserved3` | `0x0` (0) |
| `SEHandlerCount` | `0x0` (0) |
| `SEHandlerTable` | `0x0` (0) |
| `SecurityCookie` | `0x14049ed00` (5373553920) |
| `Size` | `0x140` (320) |
| `TimeDateStamp` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x0` (0) |

## svc - all fields

| field | value |
|---|---|
| `CHPEMetadataPointer` | `0x0` (0) |
| `CSDVersion` | `0x0` (0) |
| `CastGuardOsDeterminedFailureMode` | `0x4cb9dc` (5028316) |
| `CodeIntegrityCatalog` | `0x0` (0) |
| `CodeIntegrityCatalogOffset` | `0x0` (0) |
| `CodeIntegrityFlags` | `0x0` (0) |
| `CodeIntegrityReserved` | `0x0` (0) |
| `CriticalSectionDefaultTimeout` | `0x0` (0) |
| `DeCommitFreeBlockThreshold` | `0x0` (0) |
| `DeCommitTotalFreeThreshold` | `0x0` (0) |
| `DependentLoadFlags` | `0x0` (0) |
| `DynamicValueRelocTable` | `0x0` (0) |
| `DynamicValueRelocTableOffset` | `0x0` (0) |
| `DynamicValueRelocTableSection` | `0x0` (0) |
| `EditList` | `0x0` (0) |
| `EnclaveConfigurationPointer` | `0x0` (0) |
| `GlobalFlagsClear` | `0x0` (0) |
| `GlobalFlagsSet` | `0x0` (0) |
| `GuardAddressTakenIatEntryCount` | `0x0` (0) |
| `GuardAddressTakenIatEntryTable` | `0x0` (0) |
| `GuardCFCheckFunctionPointer` | `0x4cb9d8` (5028312) |
| `GuardCFDispatchFunctionPointer` | `0x0` (0) |
| `GuardCFFunctionCount` | `0x2f6` (758) |
| `GuardCFFunctionTable` | `0x4cae00` (5025280) |
| `GuardEHContinuationCount` | `0x0` (0) |
| `GuardEHContinuationTable` | `0x0` (0) |
| `GuardFlags` | `0x10500` (66816) |
| `GuardLongJumpTargetCount` | `0x0` (0) |
| `GuardLongJumpTargetTable` | `0x0` (0) |
| `GuardMemcpyFunctionPointer` | `0x0` (0) |
| `GuardRFFailureRoutine` | `0x0` (0) |
| `GuardRFFailureRoutineFunctionPointer` | `0x0` (0) |
| `GuardRFVerifyStackPointerFunctionPointer` | `0x0` (0) |
| `GuardXFGCheckFunctionPointer` | `0x0` (0) |
| `GuardXFGDispatchFunctionPointer` | `0x0` (0) |
| `GuardXFGTableDispatchFunctionPointer` | `0x0` (0) |
| `HotPatchTableOffset` | `0x0` (0) |
| `LockPrefixTable` | `0x0` (0) |
| `MajorVersion` | `0x0` (0) |
| `MaximumAllocationSize` | `0x0` (0) |
| `MinorVersion` | `0x0` (0) |
| `ProcessAffinityMask` | `0x0` (0) |
| `ProcessHeapFlags` | `0x0` (0) |
| `Reserved2` | `0x0` (0) |
| `Reserved3` | `0x0` (0) |
| `SEHandlerCount` | `0xd6` (214) |
| `SEHandlerTable` | `0x4caaa8` (5024424) |
| `SecurityCookie` | `0x4d2340` (5055296) |
| `Size` | `0xc0` (192) |
| `TimeDateStamp` | `0x0` (0) |
| `VirtualMemoryThreshold` | `0x0` (0) |
| `VolatileMetadataPointer` | `0x0` (0) |

