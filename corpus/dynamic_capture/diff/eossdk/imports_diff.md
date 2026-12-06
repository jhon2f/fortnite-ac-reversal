# Import-table drift

## eossdk#00_c65abd47aa78 -> eossdk#01_7c3310271c39
  ~ CRYPT32.dll  (+0 / -1)
      - CryptMsgGetParam
  ~ KERNEL32.dll  (+8 / -8)
      + CreateSemaphoreA
      + GetThreadGroupAffinity
      + InitOnceBeginInitialize
      + InitOnceComplete
      + InitializeConditionVariable
      + ReleaseSemaphore
      + SleepConditionVariableCS
      + WakeConditionVariable
      - IsDebuggerPresent
      - IsProcessorFeaturePresent
      - LocalAlloc
      - RtlCaptureContext
      - RtlLookupFunctionEntry
      - SetUnhandledExceptionFilter
      - TerminateProcess
      - UnhandledExceptionFilter
  ~ MSVCP140.dll  (+1 / -2)
      + ??_7?$basic_ostream@DU?$char_traits@D@std@@@std@@6B@
      - ??1?$basic_ostream@DU?$char_traits@D@std@@@std@@UEAA@XZ
      - ?_Pninc@?$basic_streambuf@DU?$char_traits@D@std@@@std@@IEAAPEADXZ
  ~ VCRUNTIME140.dll  (+2 / -0)
      + __intrinsic_setjmp
      + longjmp
  ~ WINTRUST.dll  (+2 / -0)
      + WTHelperGetProvSignerFromChain
      + WTHelperProvDataFromStateData
  ~ api-ms-win-crt-heap-l1-1-0.dll  (+2 / -0)
      + _aligned_free
      + _aligned_malloc
  ~ api-ms-win-crt-string-l1-1-0.dll  (+3 / -0)
      + strcpy
      + wcscmp
      + wcscpy
(22 DLLs unchanged)
