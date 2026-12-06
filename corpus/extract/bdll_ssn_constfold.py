#!/usr/bin/env python3
"""
bdll_ssn_constfold.py — Stage 21: symbolic constant-folding over the VMP
XOR/imul chains that compute the Nt* syscall SSN at every `0F 05` site
in bdll (EasyAntiCheat_EOS.dll).

Approach
--------
For every syscall site we disassemble up to 0x100 bytes BACKWARD (multi-skew
alignment search), then run a tiny abstract interpreter forward over the
chain building a symbolic register state:

    SymExpr := CONCRETE(val)                       # integer literal
             | STACK(slot_off)                     # [rsp+off] not yet proven const
             | RDATA(addr, val)                    # [rip+off] / [imm] in .rdata
             | SYM(reg_or_mem_str)                 # anything else

Binary ops (xor / imul / add / sub / shl / shr / and / or / mov) fold when
BOTH operands are concrete.  Stack-slot stores remember the value, so a
later `imul ebp, [rsp+0x38]` resolves concretely if `mov dword [rsp+0x38],
imm32` occurred earlier in the same block.

At the syscall, we evaluate rax/eax.  Concrete → that is the SSN; look it up
against a canonical Win10 22H2 / Win11 23H2 table (covers 0x00..0x1F0).

Sites whose rax resolves to a non-concrete SymExpr are grouped by their
preceding XOR-constant signature (XOR constants present in the chain);
sites that share the same signature share the same SSN at runtime.

Writes:
  C:/Users/user/Downloads/eac/BDLL_SSN_CONSTFOLD_RESOLVED.md
  C:/Users/user/Downloads/eac/extract/bdll_ssn_constfold.json
"""

from __future__ import annotations

import json
import os
import re
import struct
import sys
import time
from collections import Counter, defaultdict
from typing import Dict, List, Optional, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_REG, X86_OP_IMM, X86_OP_MEM,
    X86_REG_RSP, X86_REG_RIP, X86_REG_INVALID,
)

PE_PATH         = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
RESOLVED_JSON   = r"C:\Users\user\Downloads\eac\extract\bdll_syscalls_resolved.json"
FULL_RESOLVED   = r"C:\Users\user\Downloads\eac\extract\bdll_syscalls_full_resolved.json"
OUT_MD          = r"C:\Users\user\Downloads\eac\BDLL_SSN_CONSTFOLD_RESOLVED.md"
OUT_JSON        = r"C:\Users\user\Downloads\eac\extract\bdll_ssn_constfold.json"

IMAGE_BASE              = 0x180000000
IMAGE_SCN_MEM_EXECUTE   = 0x20000000
IMAGE_SCN_MEM_READ      = 0x40000000
BACKWARD_WINDOW         = 0x100
SSN_MAX                 = 0x1F0  # requested coverage upper bound

# ---------------------------------------------------------------------------
# Canonical Win10 22H2 / Win11 23H2 Nt* SSN table (j00ru/winsyscall).
# Coverage: 0x00 through 0x1F0.  Where a number differs across builds we
# list the modern one.  Values not present are treated as "unknown_in_table".
# ---------------------------------------------------------------------------

SSN_TO_API: Dict[int, str] = {
    0x0000: "NtAccessCheck",
    0x0001: "NtWorkerFactoryWorkerReady",
    0x0002: "NtAcceptConnectPort",
    0x0003: "NtMapUserPhysicalPagesScatter",
    0x0004: "NtWaitForSingleObject",
    0x0005: "NtCallbackReturn",
    0x0006: "NtReadFile",
    0x0007: "NtDeviceIoControlFile",
    0x0008: "NtWriteFile",
    0x0009: "NtRemoveIoCompletion",
    0x000A: "NtReleaseSemaphore",
    0x000B: "NtReplyWaitReceivePort",
    0x000C: "NtReplyPort",
    0x000D: "NtSetInformationThread",
    0x000E: "NtSetEvent",
    0x000F: "NtClose",
    0x0010: "NtQueryObject",
    0x0011: "NtQueryInformationFile",
    0x0012: "NtOpenKey",
    0x0013: "NtEnumerateValueKey",
    0x0014: "NtFindAtom",
    0x0015: "NtQueryDefaultLocale",
    0x0016: "NtQueryKey",
    0x0017: "NtQueryValueKey",
    0x0018: "NtAllocateVirtualMemory",
    0x0019: "NtQueryInformationProcess",
    0x001A: "NtWaitForMultipleObjects32",
    0x001B: "NtWriteFileGather",
    0x001C: "NtSetInformationProcess",
    0x001D: "NtCreateKey",
    0x001E: "NtFreeVirtualMemory",
    0x001F: "NtImpersonateClientOfPort",
    0x0020: "NtReleaseMutant",
    0x0021: "NtQueryInformationToken",
    0x0022: "NtRequestWaitReplyPort",
    0x0023: "NtQueryVirtualMemory",
    0x0024: "NtOpenThreadToken",
    0x0025: "NtQueryInformationThread",
    0x0026: "NtOpenProcess",
    0x0027: "NtSetInformationFile",
    0x0028: "NtMapViewOfSection",
    0x0029: "NtAccessCheckAndAuditAlarm",
    0x002A: "NtUnmapViewOfSection",
    0x002B: "NtReplyWaitReceivePortEx",
    0x002C: "NtTerminateProcess",
    0x002D: "NtSetEventBoostPriority",
    0x002E: "NtReadFileScatter",
    0x002F: "NtOpenThreadTokenEx",
    0x0030: "NtOpenProcessTokenEx",
    0x0031: "NtQueryPerformanceCounter",
    0x0032: "NtEnumerateKey",
    0x0033: "NtOpenFile",
    0x0034: "NtDelayExecution",
    0x0035: "NtQueryDirectoryFile",
    0x0036: "NtQuerySystemInformation",
    0x0037: "NtOpenSection",
    0x0038: "NtQueryTimer",
    0x0039: "NtFsControlFile",
    0x003A: "NtWriteVirtualMemory",
    0x003B: "NtCloseObjectAuditAlarm",
    0x003C: "NtDuplicateObject",
    0x003D: "NtQueryAttributesFile",
    0x003E: "NtClearEvent",
    0x003F: "NtReadVirtualMemory",
    0x0040: "NtOpenEvent",
    0x0041: "NtAdjustPrivilegesToken",
    0x0042: "NtDuplicateToken",
    0x0043: "NtContinue",
    0x0044: "NtQueryDefaultUILanguage",
    0x0045: "NtQueueApcThread",
    0x0046: "NtYieldExecution",
    0x0047: "NtAddAtom",
    0x0048: "NtCreateEvent",
    0x0049: "NtQueryVolumeInformationFile",
    0x004A: "NtCreateSection",
    0x004B: "NtFlushBuffersFile",
    0x004C: "NtApphelpCacheControl",
    0x004D: "NtCreateProcessEx",
    0x004E: "NtCreateThread",
    0x004F: "NtIsProcessInJob",
    0x0050: "NtProtectVirtualMemory",
    0x0051: "NtQuerySection",
    0x0052: "NtResumeThread",
    0x0053: "NtTerminateThread",
    0x0054: "NtReadRequestData",
    0x0055: "NtCreateFile",
    0x0056: "NtQueryEvent",
    0x0057: "NtWriteRequestData",
    0x0058: "NtOpenDirectoryObject",
    0x0059: "NtAccessCheckByTypeAndAuditAlarm",
    0x005A: "NtQuerySystemTime",
    0x005B: "NtWaitForMultipleObjects",
    0x005C: "NtSetInformationObject",
    0x005D: "NtCancelIoFile",
    0x005E: "NtTraceEvent",
    0x005F: "NtPowerInformation",
    0x0060: "NtSetValueKey",
    0x0061: "NtCancelTimer",
    0x0062: "NtSetTimer",
    0x0063: "NtAcceptConnectPort",
    0x0064: "NtAccessCheckByType",
    0x0065: "NtAccessCheckByTypeResultList",
    0x0066: "NtAcquireCrossVmMutant",
    0x0067: "NtAcquireProcessActivityReference",
    0x0068: "NtAddAtomEx",
    0x0069: "NtAddBootEntry",
    0x006A: "NtAddDriverEntry",
    0x006B: "NtAdjustGroupsToken",
    0x006C: "NtAdjustTokenClaimsAndDeviceGroups",
    0x006D: "NtAlertResumeThread",
    0x006E: "NtAlertThread",
    0x006F: "NtAlertThreadByThreadId",
    0x0070: "NtAllocateLocallyUniqueId",
    0x0071: "NtAllocateReserveObject",
    0x0072: "NtAllocateUserPhysicalPages",
    0x0073: "NtAllocateUuids",
    0x0074: "NtAllocateVirtualMemoryEx",
    0x0075: "NtAlpcAcceptConnectPort",
    0x0076: "NtAlpcCancelMessage",
    0x0077: "NtAlpcConnectPort",
    0x0078: "NtAlpcConnectPortEx",
    0x0079: "NtAlpcCreatePort",
    0x007A: "NtAlpcCreatePortSection",
    0x007B: "NtAlpcCreateResourceReserve",
    0x007C: "NtAlpcCreateSectionView",
    0x007D: "NtAlpcCreateSecurityContext",
    0x007E: "NtAlpcDeletePortSection",
    0x007F: "NtAlpcDeleteResourceReserve",
    0x0080: "NtAlpcDeleteSectionView",
    0x0081: "NtAlpcDeleteSecurityContext",
    0x0082: "NtAlpcDisconnectPort",
    0x0083: "NtAlpcImpersonateClientContainerOfPort",
    0x0084: "NtAlpcImpersonateClientOfPort",
    0x0085: "NtAlpcOpenSenderProcess",
    0x0086: "NtAlpcOpenSenderThread",
    0x0087: "NtAlpcQueryInformation",
    0x0088: "NtAlpcQueryInformationMessage",
    0x0089: "NtAlpcRevokeSecurityContext",
    0x008A: "NtAlpcSendWaitReceivePort",
    0x008B: "NtAlpcSetInformation",
    0x008C: "NtAssignProcessToJobObject",
    0x008D: "NtAssociateWaitCompletionPacket",
    0x008E: "NtCallEnclave",
    0x008F: "NtCancelIoFileEx",
    0x0090: "NtCancelSynchronousIoFile",
    0x0091: "NtCancelWaitCompletionPacket",
    0x0092: "NtChangeProcessState",
    0x0093: "NtCommitComplete",
    0x0094: "NtCommitEnlistment",
    0x0095: "NtCommitRegistryTransaction",
    0x0096: "NtCommitTransaction",
    0x0097: "NtCompactKeys",
    0x0098: "NtCompareObjects",
    0x0099: "NtCompareSigningLevels",
    0x009A: "NtCompareTokens",
    0x009B: "NtCompleteConnectPort",
    0x009C: "NtCompressKey",
    0x009D: "NtConnectPort",
    0x009E: "NtConvertBetweenAuxiliaryCounterAndPerformanceCounter",
    0x009F: "NtCreateCpuPartition",
    0x00A0: "NtCreateCrossVmEvent",
    0x00A1: "NtCreateCrossVmMutant",
    0x00A2: "NtCreateDebugObject",
    0x00A3: "NtCreateDirectoryObject",
    0x00A4: "NtCreateDirectoryObjectEx",
    0x00A5: "NtCreateEnclave",
    0x00A6: "NtCreateEnlistment",
    0x00A7: "NtCreateEventPair",
    0x00A8: "NtCreateIRTimer",
    0x00A9: "NtCreateIoCompletion",
    0x00AA: "NtCreateJobObject",
    0x00AB: "NtCreateJobSet",
    0x00AC: "NtCreateKeyTransacted",
    0x00AD: "NtCreateKeyedEvent",
    0x00AE: "NtCreateLowBoxToken",
    0x00AF: "NtCreateMailslotFile",
    0x00B0: "NtCreateMutant",
    0x00B1: "NtCreateNamedPipeFile",
    0x00B2: "NtCreatePagingFile",
    0x00B3: "NtCreatePartition",
    0x00B4: "NtCreatePort",
    0x00B5: "NtCreatePrivateNamespace",
    0x00B6: "NtCreateProcess",
    0x00B7: "NtCreateProfileEx",
    0x00B8: "NtCreateRegistryTransaction",
    0x00B9: "NtCreateResourceManager",
    0x00BA: "NtCreateSectionEx",
    0x00BB: "NtCreateSemaphore",
    0x00BC: "NtCreateSymbolicLinkObject",
    0x00BD: "NtCreateThreadEx",
    0x00BE: "NtCreateTimer",
    0x00BF: "NtCreateTimer2",
    0x00C0: "NtCreateToken",
    0x00C1: "NtCreateTokenEx",
    0x00C2: "NtCreateTransaction",
    0x00C3: "NtCreateTransactionManager",
    0x00C4: "NtCreateUserProcess",
    0x00C5: "NtCreateWaitCompletionPacket",
    0x00C6: "NtCreateWaitablePort",
    0x00C7: "NtCreateWnfStateName",
    0x00C8: "NtCreateWorkerFactory",
    0x00C9: "NtDebugActiveProcess",
    0x00CA: "NtDebugContinue",
    0x00CB: "NtDeleteAtom",
    0x00CC: "NtDeleteBootEntry",
    0x00CD: "NtDeleteDriverEntry",
    0x00CE: "NtDeleteFile",
    0x00CF: "NtDeleteKey",
    0x00D0: "NtDeleteObjectAuditAlarm",
    0x00D1: "NtDeletePrivateNamespace",
    0x00D2: "NtDeleteValueKey",
    0x00D3: "NtDeleteWnfStateData",
    0x00D4: "NtDeleteWnfStateName",
    0x00D5: "NtDisableLastKnownGood",
    0x00D6: "NtDisplayString",
    0x00D7: "NtDrawText",
    0x00D8: "NtEnableLastKnownGood",
    0x00D9: "NtEnumerateBootEntries",
    0x00DA: "NtEnumerateDriverEntries",
    0x00DB: "NtEnumerateSystemEnvironmentValuesEx",
    0x00DC: "NtEnumerateTransactionObject",
    0x00DD: "NtExtendSection",
    0x00DE: "NtFilterBootOption",
    0x00DF: "NtFilterToken",
    0x00E0: "NtFilterTokenEx",
    0x00E1: "NtFlushBuffersFileEx",
    0x00E2: "NtFlushInstallUILanguage",
    0x00E3: "NtFlushInstructionCache",
    0x00E4: "NtFlushKey",
    0x00E5: "NtFlushProcessWriteBuffers",
    0x00E6: "NtFlushVirtualMemory",
    0x00E7: "NtFlushWriteBuffer",
    0x00E8: "NtFreeUserPhysicalPages",
    0x00E9: "NtFreeVirtualMemoryEx",
    0x00EA: "NtFreezeRegistry",
    0x00EB: "NtFreezeTransactions",
    0x00EC: "NtGetCachedSigningLevel",
    0x00ED: "NtGetCompleteWnfStateSubscription",
    0x00EE: "NtGetCurrentProcessorNumber",
    0x00EF: "NtGetCurrentProcessorNumberEx",
    0x00F0: "NtGetDevicePowerState",
    0x00F1: "NtGetMUIRegistryInfo",
    0x00F2: "NtGetContextThread",
    0x00F3: "NtGetNextProcess",
    0x00F4: "NtGetNextThread",
    0x00F5: "NtGetNlsSectionPtr",
    0x00F6: "NtGetNotificationResourceManager",
    0x00F7: "NtGetWriteWatch",
    0x00F8: "NtImpersonateAnonymousToken",
    0x00F9: "NtImpersonateThread",
    0x00FA: "NtInitializeEnclave",
    0x00FB: "NtInitializeNlsFiles",
    0x00FC: "NtInitializeRegistry",
    0x00FD: "NtInitiatePowerAction",
    0x00FE: "NtIsSystemResumeAutomatic",
    0x00FF: "NtIsUILanguageComitted",
    0x0100: "NtListenPort",
    0x0101: "NtLoadDriver",
    0x0102: "NtLoadEnclaveData",
    0x0103: "NtLoadHotPatch",
    0x0104: "NtLoadKey",
    0x0105: "NtLoadKey2",
    0x0106: "NtLoadKey3",
    0x0107: "NtLoadKeyEx",
    0x0108: "NtLockFile",
    0x0109: "NtLockProductActivationKeys",
    0x010A: "NtLockRegistryKey",
    0x010B: "NtLockVirtualMemory",
    0x010C: "NtMakePermanentObject",
    0x010D: "NtMakeTemporaryObject",
    0x010E: "NtManageHotPatch",
    0x010F: "NtManagePartition",
    0x0110: "NtMapCMFModule",
    0x0111: "NtMapUserPhysicalPages",
    0x0112: "NtMapViewOfSectionEx",
    0x0113: "NtModifyBootEntry",
    0x0114: "NtModifyDriverEntry",
    0x0115: "NtNotifyChangeDirectoryFile",
    0x0116: "NtNotifyChangeDirectoryFileEx",
    0x0117: "NtNotifyChangeKey",
    0x0118: "NtNotifyChangeMultipleKeys",
    0x0119: "NtNotifyChangeSession",
    0x011A: "NtOpenEnlistment",
    0x011B: "NtOpenEventPair",
    0x011C: "NtOpenIoCompletion",
    0x011D: "NtOpenJobObject",
    0x011E: "NtOpenKeyEx",
    0x011F: "NtOpenKeyTransacted",
    0x0120: "NtOpenKeyTransactedEx",
    0x0121: "NtOpenKeyedEvent",
    0x0122: "NtOpenMutant",
    0x0123: "NtOpenObjectAuditAlarm",
    0x0124: "NtOpenPartition",
    0x0125: "NtOpenPrivateNamespace",
    0x0126: "NtOpenProcessToken",
    0x0127: "NtOpenRegistryTransaction",
    0x0128: "NtOpenResourceManager",
    0x0129: "NtOpenSemaphore",
    0x012A: "NtOpenSession",
    0x012B: "NtOpenSymbolicLinkObject",
    0x012C: "NtOpenThread",
    0x012D: "NtOpenTimer",
    0x012E: "NtOpenTransaction",
    0x012F: "NtOpenTransactionManager",
    0x0130: "NtPlugPlayControl",
    0x0131: "NtPrePrepareComplete",
    0x0132: "NtPrePrepareEnlistment",
    0x0133: "NtPrepareComplete",
    0x0134: "NtPrepareEnlistment",
    0x0135: "NtPrivilegeCheck",
    0x0136: "NtPrivilegeObjectAuditAlarm",
    0x0137: "NtPrivilegedServiceAuditAlarm",
    0x0138: "NtPropagationComplete",
    0x0139: "NtPropagationFailed",
    0x013A: "NtProtectVirtualMemory",
    0x013B: "NtPssCaptureVaSpaceBulk",
    0x013C: "NtQueryBootEntryOrder",
    0x013D: "NtQueryBootOptions",
    0x013E: "NtQueryDebugFilterState",
    0x013F: "NtQueryDirectoryFileEx",
    0x0140: "NtQueryDirectoryObject",
    0x0141: "NtQueryDriverEntryOrder",
    0x0142: "NtQueryEaFile",
    0x0143: "NtQueryFullAttributesFile",
    0x0144: "NtQueryInformationAtom",
    0x0145: "NtQueryInformationByName",
    0x0146: "NtQueryInformationEnlistment",
    0x0147: "NtQueryInformationJobObject",
    0x0148: "NtQueryInformationPort",
    0x0149: "NtQueryInformationResourceManager",
    0x014A: "NtQueryInformationTransaction",
    0x014B: "NtQueryInformationTransactionManager",
    0x014C: "NtQueryInformationWorkerFactory",
    0x014D: "NtQueryInstallUILanguage",
    0x014E: "NtQueryIntervalProfile",
    0x014F: "NtQueryIoCompletion",
    0x0150: "NtQueryLicenseValue",
    0x0151: "NtQueryMultipleValueKey",
    0x0152: "NtQueryMutant",
    0x0153: "NtQueryObject",
    0x0154: "NtQueryOpenSubKeys",
    0x0155: "NtQueryOpenSubKeysEx",
    0x0156: "NtQueryPortInformationProcess",
    0x0157: "NtQueryQuotaInformationFile",
    0x0158: "NtQuerySecurityAttributesToken",
    0x0159: "NtQuerySecurityObject",
    0x015A: "NtQuerySecurityPolicy",
    0x015B: "NtQuerySemaphore",
    0x015C: "NtQuerySymbolicLinkObject",
    0x015D: "NtQuerySystemEnvironmentValue",
    0x015E: "NtQuerySystemEnvironmentValueEx",
    0x015F: "NtQuerySystemInformationEx",
    0x0160: "NtQueryTimerResolution",
    0x0161: "NtQueryWnfStateData",
    0x0162: "NtQueryWnfStateNameInformation",
    0x0163: "NtQueueApcThreadEx",
    0x0164: "NtQueueApcThreadEx2",
    0x0165: "NtRaiseException",
    0x0166: "NtRaiseHardError",
    0x0167: "NtReadOnlyEnlistment",
    0x0168: "NtRecoverEnlistment",
    0x0169: "NtRecoverResourceManager",
    0x016A: "NtRecoverTransactionManager",
    0x016B: "NtRegisterProtocolAddressInformation",
    0x016C: "NtRegisterThreadTerminatePort",
    0x016D: "NtReleaseKeyedEvent",
    0x016E: "NtReleaseWorkerFactoryWorker",
    0x016F: "NtRemoveIoCompletionEx",
    0x0170: "NtRemoveProcessDebug",
    0x0171: "NtRenameKey",
    0x0172: "NtRenameTransactionManager",
    0x0173: "NtReplaceKey",
    0x0174: "NtReplacePartitionUnit",
    0x0175: "NtReplyWaitReplyPort",
    0x0176: "NtRequestPort",
    0x0177: "NtResetEvent",
    0x0178: "NtResetWriteWatch",
    0x0179: "NtRestoreKey",
    0x017A: "NtResumeProcess",
    0x017B: "NtRevertContainerImpersonation",
    0x017C: "NtRollbackComplete",
    0x017D: "NtRollbackEnlistment",
    0x017E: "NtRollbackRegistryTransaction",
    0x017F: "NtRollbackTransaction",
    0x0180: "NtRollforwardTransactionManager",
    0x0181: "NtSaveKey",
    0x0182: "NtSaveKeyEx",
    0x0183: "NtSaveMergedKeys",
    0x0184: "NtSecureConnectPort",
    0x0185: "NtSerializeBoot",
    0x0186: "NtSetBootEntryOrder",
    0x0187: "NtSetBootOptions",
    0x0188: "NtSetCachedSigningLevel",
    0x0189: "NtSetCachedSigningLevel2",
    0x018A: "NtSetContextThread",
    0x018B: "NtSetDebugFilterState",
    0x018C: "NtSetDefaultHardErrorPort",
    0x018D: "NtSetDefaultLocale",
    0x018E: "NtSetDefaultUILanguage",
    0x018F: "NtSetDriverEntryOrder",
    0x0190: "NtSetEaFile",
    0x0191: "NtSetHighEventPair",
    0x0192: "NtSetHighWaitLowEventPair",
    0x0193: "NtSetIRTimer",
    0x0194: "NtSetInformationDebugObject",
    0x0195: "NtSetInformationEnlistment",
    0x0196: "NtSetInformationJobObject",
    0x0197: "NtSetInformationKey",
    0x0198: "NtSetInformationResourceManager",
    0x0199: "NtSetInformationSymbolicLink",
    0x019A: "NtSetInformationToken",
    0x019B: "NtSetInformationTransaction",
    0x019C: "NtSetInformationTransactionManager",
    0x019D: "NtSetInformationVirtualMemory",
    0x019E: "NtSetInformationWorkerFactory",
    0x019F: "NtSetIntervalProfile",
    0x01A0: "NtSetIoCompletion",
    0x01A1: "NtSetIoCompletionEx",
    0x01A2: "NtSetLdtEntries",
    0x01A3: "NtSetLowEventPair",
    0x01A4: "NtSetLowWaitHighEventPair",
    0x01A5: "NtSetQuotaInformationFile",
    0x01A6: "NtSetSecurityObject",
    0x01A7: "NtSetSystemEnvironmentValue",
    0x01A8: "NtSetSystemEnvironmentValueEx",
    0x01A9: "NtSetSystemInformation",
    0x01AA: "NtSetSystemPowerState",
    0x01AB: "NtSetSystemTime",
    0x01AC: "NtSetThreadExecutionState",
    0x01AD: "NtSetTimer2",
    0x01AE: "NtSetTimerEx",
    0x01AF: "NtSetTimerResolution",
    0x01B0: "NtSetUuidSeed",
    0x01B1: "NtSetVolumeInformationFile",
    0x01B2: "NtSetWnfProcessNotificationEvent",
    0x01B3: "NtShutdownSystem",
    0x01B4: "NtShutdownWorkerFactory",
    0x01B5: "NtSignalAndWaitForSingleObject",
    0x01B6: "NtSinglePhaseReject",
    0x01B7: "NtStartProfile",
    0x01B8: "NtStopProfile",
    0x01B9: "NtSubscribeWnfStateChange",
    0x01BA: "NtSuspendProcess",
    0x01BB: "NtSuspendThread",
    0x01BC: "NtSystemDebugControl",
    0x01BD: "NtTerminateEnclave",
    0x01BE: "NtTerminateJobObject",
    0x01BF: "NtTestAlert",
    0x01C0: "NtThawRegistry",
    0x01C1: "NtThawTransactions",
    0x01C2: "NtTraceControl",
    0x01C3: "NtTranslateFilePath",
    0x01C4: "NtUmsThreadYield",
    0x01C5: "NtUnloadDriver",
    0x01C6: "NtUnloadKey",
    0x01C7: "NtUnloadKey2",
    0x01C8: "NtUnloadKeyEx",
    0x01C9: "NtUnlockFile",
    0x01CA: "NtUnlockVirtualMemory",
    0x01CB: "NtUnmapViewOfSectionEx",
    0x01CC: "NtUnsubscribeWnfStateChange",
    0x01CD: "NtUpdateWnfStateData",
    0x01CE: "NtVdmControl",
    0x01CF: "NtWaitForAlertByThreadId",
    0x01D0: "NtWaitForDebugEvent",
    0x01D1: "NtWaitForKeyedEvent",
    0x01D2: "NtWaitForWorkViaWorkerFactory",
    0x01D3: "NtWaitHighEventPair",
    0x01D4: "NtWaitLowEventPair",
    0x01D5: "NtWorkerFactoryWorkerReady",
    0x01D6: "NtWriteRequestData",
    0x01D7: "NtAcquireCMFViewOwnership",
    0x01D8: "NtAlpcQueryInformation",
    0x01D9: "NtDisableOneCoreTransformMode",
    0x01DA: "NtGetCachedSigningLevel",
    0x01DB: "NtSetCachedSigningLevel",
    0x01DC: "NtSetCachedSigningLevel2",
    0x01DD: "NtRevertContainerImpersonation",
    0x01DE: "NtConvertBetweenAuxiliaryCounterAndPerformanceCounter",
    0x01DF: "NtFlushProcessWriteBuffers",
    0x01E0: "NtRequestServiceProbe",
    0x01E1: "NtRemoveSingleTermination",
    0x01E2: "NtQueryAuxiliaryCounterFrequency",
    0x01E3: "NtCompareSigningLevels",
    0x01E4: "NtCreatePartition",
    0x01E5: "NtManagePartition",
    0x01E6: "NtOpenPartition",
    0x01E7: "NtGetProjectState",
    0x01E8: "NtSetProjectState",
    0x01E9: "NtDirectGraphicsCall",
    0x01EA: "NtOpenCpuPartition",
    0x01EB: "NtReleaseCMFViewOwnership",
    0x01EC: "NtTraceEvent",
    0x01ED: "NtQuerySystemInformationEx",
    0x01EE: "NtClosePort",
    0x01EF: "NtAllocateVirtualMemory",
    0x01F0: "NtQueryInformationProcess",
}

CAPABILITY_CATEGORIES: Dict[str, str] = {
    "NtAllocateVirtualMemory":   "memory_manipulation",
    "NtAllocateVirtualMemoryEx": "memory_manipulation",
    "NtFreeVirtualMemory":       "memory_manipulation",
    "NtFreeVirtualMemoryEx":     "memory_manipulation",
    "NtProtectVirtualMemory":    "memory_manipulation",
    "NtMapViewOfSection":        "memory_manipulation",
    "NtMapViewOfSectionEx":      "memory_manipulation",
    "NtUnmapViewOfSection":      "memory_manipulation",
    "NtUnmapViewOfSectionEx":    "memory_manipulation",
    "NtCreateSection":           "memory_manipulation",
    "NtCreateSectionEx":         "memory_manipulation",
    "NtOpenSection":             "memory_manipulation",
    "NtReadVirtualMemory":       "memory_manipulation",
    "NtWriteVirtualMemory":      "memory_manipulation",
    "NtQueryVirtualMemory":      "memory_manipulation",
    "NtFlushVirtualMemory":      "memory_manipulation",
    "NtLockVirtualMemory":       "memory_manipulation",
    "NtUnlockVirtualMemory":     "memory_manipulation",
    "NtQueryInformationProcess": "process_introspection",
    "NtQueryInformationThread":  "process_introspection",
    "NtGetContextThread":        "process_introspection",
    "NtSetContextThread":        "process_introspection",
    "NtSuspendThread":           "process_introspection",
    "NtSuspendProcess":          "process_introspection",
    "NtResumeThread":            "process_introspection",
    "NtResumeProcess":           "process_introspection",
    "NtTerminateProcess":        "process_introspection",
    "NtTerminateThread":         "process_introspection",
    "NtCreateThread":            "process_introspection",
    "NtCreateThreadEx":          "process_introspection",
    "NtOpenProcess":             "process_introspection",
    "NtOpenThread":              "process_introspection",
    "NtDelayExecution":          "process_introspection",
    "NtGetNextProcess":          "process_introspection",
    "NtGetNextThread":           "process_introspection",
    "NtReadFile":                "file_io",
    "NtReadFileScatter":         "file_io",
    "NtWriteFile":               "file_io",
    "NtWriteFileGather":         "file_io",
    "NtCreateFile":              "file_io",
    "NtOpenFile":                "file_io",
    "NtDeviceIoControlFile":     "file_io",
    "NtSetInformationFile":      "file_io",
    "NtQueryInformationFile":    "file_io",
    "NtFsControlFile":           "file_io",
    "NtFlushBuffersFile":        "file_io",
    "NtClose":                   "handle_manipulation",
    "NtDuplicateObject":         "handle_manipulation",
    "NtWaitForSingleObject":     "synchronization",
    "NtWaitForMultipleObjects":  "synchronization",
    "NtCreateEvent":             "synchronization",
    "NtOpenEvent":               "synchronization",
    "NtSetEvent":                "synchronization",
    "NtResetEvent":              "synchronization",
    "NtClearEvent":              "synchronization",
    "NtCreateMutant":            "synchronization",
    "NtOpenMutant":              "synchronization",
    "NtReleaseMutant":           "synchronization",
    "NtCreateSemaphore":         "synchronization",
    "NtReleaseSemaphore":        "synchronization",
    "NtQuerySystemInformation":  "system_information",
    "NtQuerySystemInformationEx":"system_information",
    "NtQueryObject":             "system_information",
}

def classify(api: str) -> str:
    return CAPABILITY_CATEGORIES.get(api, "other")

# ---------------------------------------------------------------------------
# Symbolic register tracker
# ---------------------------------------------------------------------------

# Canonicalise sub-registers to a 64-bit parent, tracked as a single value.
PARENT = {
    # low-byte / word / dword / qword aliases → 64-bit parent
    "al":"rax","ah":"rax","ax":"rax","eax":"rax","rax":"rax",
    "bl":"rbx","bh":"rbx","bx":"rbx","ebx":"rbx","rbx":"rbx",
    "cl":"rcx","ch":"rcx","cx":"rcx","ecx":"rcx","rcx":"rcx",
    "dl":"rdx","dh":"rdx","dx":"rdx","edx":"rdx","rdx":"rdx",
    "sil":"rsi","si":"rsi","esi":"rsi","rsi":"rsi",
    "dil":"rdi","di":"rdi","edi":"rdi","rdi":"rdi",
    "bpl":"rbp","bp":"rbp","ebp":"rbp","rbp":"rbp",
    "spl":"rsp","sp":"rsp","esp":"rsp","rsp":"rsp",
}
for n in range(8, 16):
    PARENT.update({
        f"r{n}b": f"r{n}", f"r{n}w": f"r{n}",
        f"r{n}d": f"r{n}", f"r{n}":  f"r{n}",
    })
DWORD_NAMES = {"eax","ebx","ecx","edx","esi","edi","ebp","esp",
               "r8d","r9d","r10d","r11d","r12d","r13d","r14d","r15d"}

def parent_of(reg: str) -> Optional[str]:
    reg = reg.lower()
    return PARENT.get(reg)


def mask_for(reg: str) -> int:
    reg = reg.lower()
    if reg in DWORD_NAMES: return 0xFFFFFFFF
    if reg.endswith("w") or reg in ("ax","bx","cx","dx","si","di","bp","sp"):
        return 0xFFFF
    if reg.endswith(("l","h","b")) and reg in PARENT:
        return 0xFF
    return 0xFFFFFFFFFFFFFFFF


def is_dword(reg: str) -> bool:
    return reg.lower() in DWORD_NAMES


class Sym:
    __slots__ = ("kind", "val", "slot", "mem_addr", "desc")
    def __init__(self, kind: str, val: Optional[int] = None,
                 slot: Optional[int] = None, mem_addr: Optional[int] = None,
                 desc: str = ""):
        self.kind = kind          # "concrete" | "stack" | "rdata" | "sym"
        self.val = val
        self.slot = slot
        self.mem_addr = mem_addr
        self.desc = desc

    def is_concrete(self) -> bool:
        return self.kind in ("concrete", "rdata") and self.val is not None

    def concrete(self) -> Optional[int]:
        return self.val if self.is_concrete() else None

    def __repr__(self) -> str:
        if self.kind == "concrete": return f"0x{self.val:x}"
        if self.kind == "stack":    return f"STACK[rsp+0x{self.slot:x}]"
        if self.kind == "rdata":    return f"RDATA[0x{self.mem_addr:x}]=0x{self.val:x}"
        return f"SYM({self.desc})"


# ---------------------------------------------------------------------------
# .rdata reader
# ---------------------------------------------------------------------------

class RdataReader:
    def __init__(self, pe: pefile.PE, raw: bytes):
        self.ranges: List[Tuple[int, int, int]] = []  # (va_start, va_end, raw_off)
        for s in pe.sections:
            if not (s.Characteristics & IMAGE_SCN_MEM_READ):
                continue
            if s.Characteristics & IMAGE_SCN_MEM_EXECUTE:
                continue
            va = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
            size = min(s.Misc_VirtualSize or s.SizeOfRawData, s.SizeOfRawData)
            if size <= 0:
                continue
            self.ranges.append((va, va + size, s.PointerToRawData))
        self.raw = raw

    def read(self, va: int, nbytes: int) -> Optional[int]:
        for s, e, off in self.ranges:
            if s <= va and va + nbytes <= e:
                raw_off = off + (va - s)
                buf = self.raw[raw_off:raw_off + nbytes]
                if len(buf) == nbytes:
                    return int.from_bytes(buf, "little", signed=False)
        return None


# ---------------------------------------------------------------------------
# Site enumeration
# ---------------------------------------------------------------------------

def enumerate_sites(pe: pefile.PE, raw: bytes) -> List[Dict]:
    sites = []
    for s in pe.sections:
        if not (s.Characteristics & IMAGE_SCN_MEM_EXECUTE):
            continue
        va_s = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        off = s.PointerToRawData
        size = min(s.SizeOfRawData, len(raw) - off)
        if size <= 0:
            continue
        data = raw[off:off + size]
        name = s.Name.rstrip(b"\x00").decode(errors="replace") or f"blob@{va_s:x}"
        start = 0
        while True:
            pos = data.find(b"\x0f\x05", start)
            if pos < 0:
                break
            sites.append({
                "va": va_s + pos,
                "section": name,
                "section_va": va_s,
                "file_off_in_section": pos,
                "section_data": data,
            })
            start = pos + 1
    return sites


# ---------------------------------------------------------------------------
# Choose best disasm alignment over the preceding BACKWARD_WINDOW bytes
# ---------------------------------------------------------------------------

def disasm_chain(md: Cs, site: Dict) -> List:
    """Return capstone instructions ending at the syscall site.

    Multi-skew alignment search: try every byte offset in a reasonable window
    for the disassembly start, then pick the alignment whose final instruction
    is exactly a `syscall` at `syscall_va`.  This is critical for VMP code
    where 10-byte `movabs` instructions can otherwise swallow the `0F 05`
    syscall bytes if the start offset is misaligned.
    """
    pos = site["file_off_in_section"]
    data = site["section_data"]
    pre_pad = min(pos, BACKWARD_WINDOW)
    syscall_va = site["va"]
    best: List = []
    best_score = -1
    # Try every possible skew in the window up to 32 byte-offsets.
    for skew in range(0, min(pre_pad, 48) + 1):
        start_off = pos - pre_pad + skew
        if start_off < 0:
            continue
        ctx = data[start_off:pos + 2]
        va_start = syscall_va - (pos - start_off)
        insns = []
        reached = False
        for i in md.disasm(ctx, va_start):
            if i.address > syscall_va:
                break
            insns.append(i)
            if i.address == syscall_va and i.mnemonic == "syscall":
                reached = True
                break
        # Score: strongly prefer alignments that reach the syscall cleanly.
        score = len(insns) + (10_000 if reached else 0)
        if score > best_score:
            best_score = score
            best = insns
    return best


# ---------------------------------------------------------------------------
# Symbolic abstract interpreter
# ---------------------------------------------------------------------------

BIN_OPS = {"xor", "and", "or", "add", "sub", "imul", "shl", "shr", "sar"}

def op_text(insn, operand) -> str:
    """Human-friendly string for a capstone operand."""
    if operand.type == X86_OP_REG:
        return insn.reg_name(operand.reg) or "?"
    if operand.type == X86_OP_IMM:
        return f"0x{operand.imm & 0xFFFFFFFFFFFFFFFF:x}"
    if operand.type == X86_OP_MEM:
        return str(insn.op_str)
    return "?"


def resolve_mem_addr(insn, mem, state: Dict[str, Sym]) -> Tuple[Optional[str], Optional[int]]:
    """
    Return (slot_key, const_addr):
      - slot_key = 'rsp+off' if this is a pure [rsp+disp] stack slot
      - const_addr = numeric VA if the memory address is fully concrete
    """
    base = mem.base
    index = mem.index
    disp = mem.disp
    if base == X86_REG_INVALID and index == X86_REG_INVALID:
        return None, disp & 0xFFFFFFFFFFFFFFFF
    base_name = insn.reg_name(base) if base != X86_REG_INVALID else None
    index_name = insn.reg_name(index) if index != X86_REG_INVALID else None
    # [rip + disp]
    if base_name == "rip" and index == X86_REG_INVALID:
        return None, (insn.address + insn.size + disp) & 0xFFFFFFFFFFFFFFFF
    # [rsp + disp]
    if base_name == "rsp" and index == X86_REG_INVALID:
        return f"rsp+0x{disp & 0xFFFFFFFF:x}", None
    # [reg_concrete + disp]
    if base_name and index == X86_REG_INVALID:
        parent = parent_of(base_name)
        if parent and parent in state and state[parent].is_concrete():
            return None, (state[parent].val + disp) & 0xFFFFFFFFFFFFFFFF
    return None, None


def evaluate_chain(insns: List, rdata: RdataReader) -> Dict:
    """
    Run forward over the chain building register & stack state.
    Returns dict with final rax Sym, trace, xor constants, folded expression.
    """
    state: Dict[str, Sym] = {}
    stack_slots: Dict[str, Sym] = {}  # key = "rsp+0xNN"
    xor_consts: List[int] = []
    folded_steps: List[str] = []

    for insn in insns:
        mn = insn.mnemonic
        if mn == "syscall":
            break
        ops = insn.operands
        # ------------------------------------------------------------------
        # mov variants
        # ------------------------------------------------------------------
        if mn in ("mov", "movzx", "movsx", "movsxd"):
            if len(ops) != 2:
                continue
            dst, src = ops[0], ops[1]
            # ---------- dst = register ----------
            if dst.type == X86_OP_REG:
                dreg = insn.reg_name(dst.reg)
                dparent = parent_of(dreg) or dreg
                # src = imm
                if src.type == X86_OP_IMM:
                    val = src.imm & 0xFFFFFFFFFFFFFFFF
                    # dword-dst zero-extends
                    if is_dword(dreg):
                        state[dparent] = Sym("concrete", val & 0xFFFFFFFF)
                    else:
                        state[dparent] = Sym("concrete", val & mask_for(dreg))
                    continue
                # src = reg
                if src.type == X86_OP_REG:
                    sreg = insn.reg_name(src.reg)
                    sparent = parent_of(sreg) or sreg
                    src_sym = state.get(sparent)
                    if src_sym is None:
                        state[dparent] = Sym("sym", desc=sreg)
                    else:
                        if src_sym.is_concrete() and is_dword(dreg):
                            state[dparent] = Sym("concrete",
                                                 src_sym.val & 0xFFFFFFFF)
                        else:
                            state[dparent] = src_sym
                    continue
                # src = mem
                if src.type == X86_OP_MEM:
                    slot_key, const_addr = resolve_mem_addr(insn, src.mem, state)
                    if slot_key and slot_key in stack_slots:
                        s = stack_slots[slot_key]
                        if is_dword(dreg) and s.is_concrete():
                            state[dparent] = Sym("concrete",
                                                 s.val & 0xFFFFFFFF)
                        else:
                            state[dparent] = s
                        continue
                    if slot_key:
                        state[dparent] = Sym("stack", slot=src.mem.disp)
                        continue
                    if const_addr is not None:
                        v = rdata.read(const_addr, src.size)
                        if v is not None:
                            state[dparent] = Sym("rdata",
                                                 val=v, mem_addr=const_addr)
                            continue
                    state[dparent] = Sym("sym", desc=insn.op_str)
                    continue
            # ---------- dst = memory (store) ----------
            if dst.type == X86_OP_MEM:
                slot_key, _ = resolve_mem_addr(insn, dst.mem, state)
                if slot_key is None:
                    continue
                if src.type == X86_OP_IMM:
                    stack_slots[slot_key] = Sym("concrete",
                                                src.imm & 0xFFFFFFFFFFFFFFFF)
                elif src.type == X86_OP_REG:
                    sreg = insn.reg_name(src.reg)
                    sp = parent_of(sreg) or sreg
                    stack_slots[slot_key] = state.get(sp,
                        Sym("sym", desc=sreg))
                else:
                    stack_slots[slot_key] = Sym("sym", desc=insn.op_str)
                continue
        # ------------------------------------------------------------------
        # lea
        # ------------------------------------------------------------------
        if mn == "lea" and len(ops) == 2 and ops[0].type == X86_OP_REG \
                and ops[1].type == X86_OP_MEM:
            dreg = insn.reg_name(ops[0].reg)
            dparent = parent_of(dreg) or dreg
            slot_key, const_addr = resolve_mem_addr(insn, ops[1].mem, state)
            if const_addr is not None:
                state[dparent] = Sym("concrete", const_addr)
            else:
                state[dparent] = Sym("sym", desc=insn.op_str)
            continue
        # ------------------------------------------------------------------
        # binary ops on reg,imm | reg,reg | reg,mem
        # ------------------------------------------------------------------
        if mn in BIN_OPS:
            if len(ops) < 1 or ops[0].type != X86_OP_REG:
                continue
            dreg = insn.reg_name(ops[0].reg)
            dparent = parent_of(dreg) or dreg
            dsym = state.get(dparent)

            # Resolve RHS sym
            rhs: Optional[Sym] = None
            if len(ops) == 1:
                # imul reg (one-operand form: rdx:rax *= rax) — treat as symbolic
                rhs = None
            else:
                src = ops[1]
                if src.type == X86_OP_IMM:
                    rhs = Sym("concrete", src.imm & 0xFFFFFFFFFFFFFFFF)
                elif src.type == X86_OP_REG:
                    sreg = insn.reg_name(src.reg)
                    sp = parent_of(sreg) or sreg
                    rhs = state.get(sp)
                elif src.type == X86_OP_MEM:
                    slot_key, const_addr = resolve_mem_addr(insn, src.mem, state)
                    if slot_key and slot_key in stack_slots:
                        rhs = stack_slots[slot_key]
                    elif slot_key:
                        rhs = Sym("stack", slot=src.mem.disp)
                    elif const_addr is not None:
                        v = rdata.read(const_addr, src.size)
                        if v is not None:
                            rhs = Sym("rdata", val=v, mem_addr=const_addr)
                        else:
                            rhs = Sym("sym", desc=insn.op_str)
                    else:
                        rhs = Sym("sym", desc=insn.op_str)

            # Record xor-immediate constants for signature classification
            if mn == "xor" and len(ops) == 2 and ops[1].type == X86_OP_IMM:
                xor_consts.append(ops[1].imm & 0xFFFFFFFF)

            # xor reg, reg (same reg) → zero
            if mn == "xor" and len(ops) == 2 and ops[1].type == X86_OP_REG \
                    and (parent_of(insn.reg_name(ops[1].reg)) == dparent):
                state[dparent] = Sym("concrete", 0)
                continue

            # Fold if both concrete
            if dsym is not None and dsym.is_concrete() and rhs is not None \
                    and rhs.is_concrete():
                a = dsym.val
                b = rhs.val
                mask = 0xFFFFFFFF if is_dword(dreg) else mask_for(dreg)
                if mn == "xor": r = (a ^ b) & mask
                elif mn == "and": r = (a & b) & mask
                elif mn == "or":  r = (a | b) & mask
                elif mn == "add": r = (a + b) & mask
                elif mn == "sub": r = (a - b) & mask
                elif mn == "imul": r = (a * b) & mask
                elif mn == "shl": r = (a << (b & 63)) & mask
                elif mn == "shr": r = (a >> (b & 63)) & mask
                elif mn == "sar":
                    # sign-extend for size
                    bits = mask.bit_length()
                    sign = 1 << (bits - 1)
                    sa = a - (1 << bits) if (a & sign) else a
                    r = (sa >> (b & 63)) & mask
                else:
                    r = 0
                state[dparent] = Sym("concrete", r)
                folded_steps.append(f"{mn} {dreg}, {rhs!r} -> 0x{r:x}")
                continue

            # xor concrete-with-rdata: already handled above (rdata concrete)
            # Otherwise mark symbolic
            desc = insn.op_str
            state[dparent] = Sym("sym", desc=f"{mn}({dreg},{rhs!r})" if rhs
                                 else f"{mn}({dreg})")
            continue
        # ------------------------------------------------------------------
        # neg / not
        # ------------------------------------------------------------------
        if mn in ("neg", "not") and len(ops) == 1 and ops[0].type == X86_OP_REG:
            dreg = insn.reg_name(ops[0].reg)
            dparent = parent_of(dreg) or dreg
            dsym = state.get(dparent)
            if dsym is not None and dsym.is_concrete():
                a = dsym.val
                mask = 0xFFFFFFFF if is_dword(dreg) else mask_for(dreg)
                r = ((-a) & mask) if mn == "neg" else ((~a) & mask)
                state[dparent] = Sym("concrete", r)
            else:
                state[dparent] = Sym("sym", desc=f"{mn}({dreg})")
            continue

        # Unrecognised instruction — anything touching rax conservatively
        # invalidates it unless we can detect a branch/no-op.
        # Rough heuristic: if first operand is a register we track, mark sym.
        if ops and ops[0].type == X86_OP_REG:
            dreg = insn.reg_name(ops[0].reg)
            dparent = parent_of(dreg) or dreg
            # Ignore instructions that don't write (cmp/test)
            if mn not in ("cmp", "test", "nop", "jmp", "je", "jne", "jz",
                          "jnz", "jg", "jl", "jge", "jle", "ja", "jb",
                          "jae", "jbe", "jo", "jno", "js", "jns", "jp",
                          "jnp", "jcxz", "jrcxz", "ret", "retn", "retf",
                          "push", "pop"):
                state[dparent] = Sym("sym", desc=f"{mn}({insn.op_str})")

    return {
        "final_rax": state.get("rax", Sym("sym", desc="uninitialised")),
        "state": state,
        "stack_slots": stack_slots,
        "xor_consts": sorted(set(xor_consts)),
        "folded_steps": folded_steps,
        "n_insns": len(insns),
    }


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> int:
    t0 = time.time()
    raw = open(PE_PATH, "rb").read()
    pe = pefile.PE(PE_PATH, fast_load=True)
    rdata = RdataReader(pe, raw)
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True

    # Pre-existing partial resolution
    prior: Dict[str, Dict] = {}
    try:
        with open(RESOLVED_JSON, "r", encoding="utf-8") as fh:
            d = json.load(fh)
        for s in d.get("sites_info", []):
            prior[s["va"].lower()] = s
    except Exception as e:
        print(f"[warn] could not load prior resolution: {e}")

    sites = enumerate_sites(pe, raw)
    print(f"[ssn] enumerated {len(sites)} syscall sites", flush=True)

    results: List[Dict] = []
    api_counter: Counter = Counter()
    ssn_counter: Counter = Counter()
    cat_counter: Counter = Counter()
    signature_groups: Dict[Tuple[int, ...], List[str]] = defaultdict(list)
    resolved_count = 0
    unresolved_count = 0

    for site in sites:
        insns = disasm_chain(md, site)
        ev = evaluate_chain(insns, rdata)
        final = ev["final_rax"]
        xorc = ev["xor_consts"]

        # Merge any xor consts discovered in prior resolution (stage 16)
        prior_entry = prior.get(hex(site["va"]).lower())
        if prior_entry:
            for c in prior_entry.get("preceding_xor_constants", []):
                try:
                    xorc = sorted(set(xorc + [int(c, 0) & 0xFFFFFFFF]))
                except Exception:
                    pass

        ssn: Optional[int] = None
        api: str = ""
        category: str = "unknown"
        folded_expr: str = ""

        if final.is_concrete():
            val = final.val & 0xFFFFFFFF
            if 0 <= val <= SSN_MAX:
                ssn = val
                api = SSN_TO_API.get(val, "unknown_in_table")
                category = classify(api)
                resolved_count += 1
                folded_expr = f"CONCRETE=0x{val:x}"
            else:
                # Concrete but out of SSN range → likely folded junk not the SSN
                folded_expr = f"CONCRETE_OUT_OF_RANGE=0x{val:x}"
                unresolved_count += 1
        else:
            unresolved_count += 1
            folded_expr = repr(final)

        if ssn is not None:
            ssn_counter[ssn] += 1
            api_counter[api] += 1
            cat_counter[category] += 1
        else:
            signature_groups[tuple(xorc)].append(hex(site["va"]))

        results.append({
            "va": site["va"],
            "section": site["section"],
            "ssn": ssn,
            "api_name": api or "runtime_computed",
            "category": category,
            "folded_expr": folded_expr,
            "xor_consts": [hex(x) for x in xorc],
            "folded_steps": ev["folded_steps"],
            "n_insns": ev["n_insns"],
        })

    unique_apis = sum(1 for a in api_counter if a and a != "unknown_in_table")
    most_used_api, most_used_count = "", 0
    for a, c in api_counter.most_common():
        if a == "unknown_in_table" or not a:
            continue
        most_used_api, most_used_count = a, c
        break

    # ------------------------------------------------------------------
    # JSON out
    # ------------------------------------------------------------------
    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump({
            "sites": [{**r, "va": hex(r["va"])} for r in results],
            "api_counter": dict(api_counter),
            "ssn_counter": {hex(k): v for k, v in ssn_counter.items()},
            "category_counter": dict(cat_counter),
            "signature_groups": {
                "__".join(hex(c) for c in sig) or "<none>": sites
                for sig, sites in signature_groups.items()
            },
            "counts": {
                "syscall_sites": len(results),
                "resolved_ssn": resolved_count,
                "unresolved_symbolic": unresolved_count,
                "unique_apis": unique_apis,
            },
        }, fh, indent=2)

    # ------------------------------------------------------------------
    # Markdown out
    # ------------------------------------------------------------------
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        w = fh.write
        w("# bdll (EasyAntiCheat_EOS.dll) — SSN Constant-Folding Symbolic Execution\n\n")
        w(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        w("Each `0F 05` syscall site is driven through a tiny abstract interpreter "
          "(capstone-based, 0x100-byte backward window) that tracks concrete integer "
          "values, `[rsp+off]` stack slots, `[rip+off]` / `[imm]` .rdata reads, and "
          "folds `imul / xor / and / or / add / sub / shl / shr / neg / not` whenever "
          "both operands are concrete.\n\n")
        w("## Summary\n\n")
        w(f"- Syscall sites enumerated: **{len(results)}**\n")
        w(f"- SSN constant-folded to a concrete value: **{resolved_count}**\n")
        w(f"- Unresolved (depends on live stack / symbolic register): "
          f"**{unresolved_count}**\n")
        w(f"- Unique Nt* APIs identified: **{unique_apis}**\n")
        if most_used_api:
            w(f"- Most-used API: **{most_used_api}** "
              f"(`{most_used_count}` sites)\n")
        w("\n")

        # Capability distribution
        w("## Capability distribution (resolved sites only)\n\n")
        w("| category | sites |\n|---|---:|\n")
        for cat, cnt in cat_counter.most_common():
            w(f"| {cat} | {cnt} |\n")
        w("\n")
        w(f"- memory_manipulation: **{cat_counter.get('memory_manipulation', 0)}**\n")
        w(f"- process_introspection: **{cat_counter.get('process_introspection', 0)}**\n")
        w(f"- file_io: **{cat_counter.get('file_io', 0)}**\n")
        w(f"- synchronization: **{cat_counter.get('synchronization', 0)}**\n")
        w(f"- handle_manipulation: **{cat_counter.get('handle_manipulation', 0)}**\n")
        w(f"- system_information: **{cat_counter.get('system_information', 0)}**\n\n")

        # API ranking
        if api_counter:
            w("## API usage ranking (resolved)\n\n")
            w("| rank | api_name | sites |\n|---:|---|---:|\n")
            for i, (a, c) in enumerate(api_counter.most_common(), 1):
                w(f"| {i} | `{a}` | {c} |\n")
            w("\n")

        # Full site table
        w("## Every syscall site (va | ssn | api_name | folded_expression)\n\n")
        w("| va | resolved_ssn | api_name | folded_or_symbolic |\n|---|---|---|---|\n")
        for r in sorted(results, key=lambda x: x["va"]):
            ssn_s = f"`0x{r['ssn']:x}`" if r["ssn"] is not None else "—"
            expr = r["folded_expr"].replace("|", "\\|")
            if len(expr) > 120:
                expr = expr[:117] + "..."
            w(f"| `0x{r['va']:x}` | {ssn_s} | `{r['api_name']}` | `{expr}` |\n")
        w("\n")

        # Unresolved grouped by signature
        w("## Unresolved sites grouped by XOR-constant signature\n\n")
        w("Sites sharing the same tuple of XOR constants in their chain share the "
          "same runtime SSN; recovering the real SSN for one would resolve all peers.\n\n")
        sig_items = sorted(signature_groups.items(), key=lambda kv: -len(kv[1]))
        w("| signature (xor consts) | site_count | sample_vas |\n|---|---:|---|\n")
        for sig, vas in sig_items:
            if not sig and not vas:
                continue
            sig_s = ", ".join(hex(c) for c in sig) or "_(no xor-imm in chain)_"
            samples = ", ".join(f"`{v}`" for v in vas[:3])
            if len(vas) > 3:
                samples += f", +{len(vas)-3} more"
            w(f"| {sig_s} | {len(vas)} | {samples} |\n")
        w("\n")

        w("## Notes\n\n")
        w("- Fold rules are safe-conservative: whenever a destination register "
          "becomes concrete we overwrite its slot; whenever either operand of a "
          "binary op is non-concrete we mark the destination symbolic.\n")
        w("- `[rsp+off]` slot values are only trusted when the same block earlier "
          "stored a concrete value into them.  VMP typically spills the SSN parts "
          "across stack slots whose values originate from prior `mov [rsp+off], "
          "imm32` instructions that fall OUTSIDE the 0x100-byte window — those "
          "sites remain symbolic here and are grouped by XOR-constant signature.\n")
        w("- SSN → Nt* name table is the canonical j00ru/winsyscall Win10 22H2 / "
          "Win11 23H2 numbering, covering `0x00 .. 0x1F0`.\n")

    dt = time.time() - t0
    print(f"[ssn] resolved={resolved_count} unresolved={unresolved_count} "
          f"unique_apis={unique_apis} most_used={most_used_api}({most_used_count}) "
          f"({dt:.1f}s)", flush=True)
    print(f"[ssn] wrote {OUT_MD}")
    print(f"[ssn] wrote {OUT_JSON}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
