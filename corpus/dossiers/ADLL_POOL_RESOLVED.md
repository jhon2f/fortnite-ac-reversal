# adll Runtime-Resolved Pool API Names

Pool location: VA `0x1821d0500` in adll `.data` (RVA `0x21d0500`)
Total pool pointers (runtime-populated, user-mode hi): **1626**
Resolved to export names: **180** (11%)

## Module distribution of resolved APIs

| module | count |
|---|---:|
| kernelbase | 137 |
| kernel32 | 23 |
| ntdll | 20 |

## Full resolved pool — first 200 entries

| pool off | pool VA | runtime ptr | module | RVA | API name |
|---|---|---|---|---|---|
| `0x20cd500` | `0x1821d0500` | `0x7ffd94b80718` | kernelbase | `0x80718` | `VirtualFreeEx+0x18` |
| `0x20cd518` | `0x1821d0518` | `0x7ffd94b80780` | kernelbase | `0x80780` | `UnsubscribeStateChangeNotification+0x-10` |
| `0x20cd520` | `0x1821d0520` | `0x7ffd94b80624` | ntdll | `0x80624` | `LdrSetDllDirectory+0x14` |
| `0x20cd528` | `0x1821d0528` | `0x7ffd94b806a0` | kernelbase | `0x806a0` | `CreateDirectoryA+0x-10` |
| `0x20cd538` | `0x1821d0538` | `0x7ffd94b805f0` | ntdll | `0x805f0` | `LdrSetDefaultDllDirectories+0x20` |
| `0x20cd540` | `0x1821d0540` | `0x7ffd94b80618` | ntdll | `0x80618` | `LdrSetDllDirectory+0x8` |
| `0x20cd548` | `0x1821d0548` | `0x7ffd94b80790` | kernelbase | `0x80790` | `UnsubscribeStateChangeNotification` |
| `0x20cd568` | `0x1821d0568` | `0x7ffd94b80708` | kernelbase | `0x80708` | `VirtualFreeEx+0x8` |
| `0x20cd570` | `0x1821d0570` | `0x7ffd94b806d0` | kernelbase | `0x806d0` | `CreateDirectoryA+0x20` |
| `0x20cd580` | `0x1821d0580` | `0x7ffd94b8065c` | kernelbase | `0x8065c` | `GetProcessorSystemCycleTime+0xc` |
| `0x20cd588` | `0x1821d0588` | `0x7ffd94b80648` | kernelbase | `0x80648` | `GetProcessorSystemCycleTime+0x-8` |
| `0x20cd590` | `0x1821d0590` | `0x7ffd94b80660` | kernelbase | `0x80660` | `GetProcessorSystemCycleTime+0x10` |
| `0x20cd598` | `0x1821d0598` | `0x7ffd94b80624` | ntdll | `0x80624` | `LdrSetDllDirectory+0x14` |
| `0x20cd5a8` | `0x1821d05a8` | `0x7ffd94b80650` | kernelbase | `0x80650` | `GetProcessorSystemCycleTime` |
| `0x20cd5b0` | `0x1821d05b0` | `0x7ffd94b80668` | kernelbase | `0x80668` | `GetProcessorSystemCycleTime+0x18` |
| `0x20cd5b8` | `0x1821d05b8` | `0x7ffd94b8066c` | kernelbase | `0x8066c` | `GetProcessorSystemCycleTime+0x1c` |
| `0x20cd5c0` | `0x1821d05c0` | `0x7ffd94b80600` | ntdll | `0x80600` | `LdrSetDllDirectory+0x-10` |
| `0x20cd5c8` | `0x1821d05c8` | `0x7ffd94b80700` | kernelbase | `0x80700` | `VirtualFreeEx` |
| `0x20cd5d0` | `0x1821d05d0` | `0x7ffd94b806b8` | kernelbase | `0x806b8` | `CreateDirectoryA+0x8` |
| `0x20cd5d8` | `0x1821d05d8` | `0x7ffd94b8062c` | ntdll | `0x8062c` | `LdrSetDllDirectory+0x1c` |
| `0x20cd5e0` | `0x1821d05e0` | `0x7ffd94b80640` | kernelbase | `0x80640` | `SetThreadpoolThreadMinimum+0x20` |
| `0x20cd5e8` | `0x1821d05e8` | `0x7ffd94b806c0` | kernelbase | `0x806c0` | `CreateDirectoryA+0x10` |
| `0x20cd5f0` | `0x1821d05f0` | `0x7ffd94b806b0` | kernelbase | `0x806b0` | `CreateDirectoryA` |
| `0x20cd5f8` | `0x1821d05f8` | `0x7ffd94b806f8` | kernelbase | `0x806f8` | `VirtualFreeEx+0x-8` |
| `0x20cd600` | `0x1821d0600` | `0x7ffd94b80610` | ntdll | `0x80610` | `LdrSetDllDirectory` |
| `0x20cd608` | `0x1821d0608` | `0x7ffd94b806e8` | kernelbase | `0x806e8` | `VirtualFreeEx+0x-18` |
| `0x20cd698` | `0x1821d0698` | `0x7ffd94b8063c` | kernelbase | `0x8063c` | `SetThreadpoolThreadMinimum+0x1c` |
| `0x20cd6a0` | `0x1821d06a0` | `0x7ffd94b805ec` | ntdll | `0x805ec` | `LdrSetDefaultDllDirectories+0x1c` |
| `0x20cd6a8` | `0x1821d06a8` | `0x7ffd94b80634` | kernelbase | `0x80634` | `SetThreadpoolThreadMinimum+0x14` |
| `0x20d0ef8` | `0x1821d3ef8` | `0x7ffd96c53f60` | kernelbase | `0x3f60` | `PathRelativePathToW+0x-10` |
| `0x20d0f58` | `0x1821d3f58` | `0x7ffd96c534f0` | kernelbase | `0x34f0` | `WerRegisterCustomMetadata+0x-10` |
| `0x20d0f60` | `0x1821d3f60` | `0x7ffd96c53f80` | kernelbase | `0x3f80` | `PathRelativePathToW+0x10` |
| `0x20d0f78` | `0x1821d3f78` | `0x7ffd96c53500` | kernelbase | `0x3500` | `WerRegisterCustomMetadata` |
| `0x20d0f80` | `0x1821d3f80` | `0x7ffd96c57140` | kernel32 | `0x7140` | `GetCalendarSupportedDateRange+0x10` |
| `0x20d0f88` | `0x1821d3f88` | `0x7ffd96c53f60` | kernelbase | `0x3f60` | `PathRelativePathToW+0x-10` |
| `0x20d0f98` | `0x1821d3f98` | `0x7ffd96c53510` | kernelbase | `0x3510` | `WerRegisterCustomMetadata+0x10` |
| `0x20d0fb8` | `0x1821d3fb8` | `0x7ffd96c53520` | kernelbase | `0x3520` | `WerRegisterCustomMetadata+0x20` |
| `0x20d0fc8` | `0x1821d3fc8` | `0x7ffd96c57140` | kernel32 | `0x7140` | `GetCalendarSupportedDateRange+0x10` |
| `0x20d1020` | `0x1821d4020` | `0x7ffd96c54440` | kernelbase | `0x4440` | `AllocConsole+0x10` |
| `0x20d1080` | `0x1821d4080` | `0x7ffd96c54620` | kernelbase | `0x4620` | `IsInternetESCEnabled` |
| `0x20d10e0` | `0x1821d40e0` | `0x7ffd96c54800` | kernelbase | `0x54800` | `DuplicateHandle+0x10` |
| `0x20d1100` | `0x1821d4100` | `0x7ffd96c54ac0` | kernelbase | `0x4ac0` | `PcwEnumerateInstances+0x20` |
| `0x20d1130` | `0x1821d4130` | `0x7ffd96c544c0` | kernelbase | `0x44c0` | `IsMrtResourceRedirectionEnabled+0x10` |
| `0x20d1138` | `0x1821d4138` | `0x7ffd96c544c0` | kernelbase | `0x44c0` | `IsMrtResourceRedirectionEnabled+0x10` |
| `0x20d1170` | `0x1821d4170` | `0x7ffd96c54aa0` | kernelbase | `0x4aa0` | `PcwEnumerateInstances` |
| `0x20d1178` | `0x1821d4178` | `0x7ffd96c54aa0` | kernelbase | `0x4aa0` | `PcwEnumerateInstances` |
| `0x20d11a8` | `0x1821d41a8` | `0x7ffd96c54640` | kernelbase | `0x4640` | `IsInternetESCEnabled+0x20` |
| `0x20d1218` | `0x1821d4218` | `0x7ffd96c53f80` | kernelbase | `0x3f80` | `PathRelativePathToW+0x10` |
| `0x20d1290` | `0x1821d4290` | `0x7ffd96c54440` | kernelbase | `0x4440` | `AllocConsole+0x10` |
| `0x20d1298` | `0x1821d4298` | `0x7ffd96c54440` | kernelbase | `0x4440` | `AllocConsole+0x10` |
| `0x20d12b0` | `0x1821d42b0` | `0x7ffd96c547e0` | kernelbase | `0x547e0` | `DuplicateHandle+0x-10` |
| `0x20d12b8` | `0x1821d42b8` | `0x7ffd96c547e0` | kernelbase | `0x547e0` | `DuplicateHandle+0x-10` |
| `0x20d12e0` | `0x1821d42e0` | `0x7ffd96c54820` | kernelbase | `0x4820` | `PathIsSameRootW+0x10` |
| `0x20d12e8` | `0x1821d42e8` | `0x7ffd96c54820` | kernelbase | `0x4820` | `PathIsSameRootW+0x10` |
| `0x20d1380` | `0x1821d4380` | `0x7ffd96c546e0` | kernelbase | `0x546e0` | `DuplicateStateContainerHandle` |
| `0x20d1388` | `0x1821d4388` | `0x7ffd96c546e0` | kernelbase | `0x546e0` | `DuplicateStateContainerHandle` |
| `0x20d13d0` | `0x1821d43d0` | `0x7ffd96c54700` | kernelbase | `0x54700` | `DuplicateStateContainerHandle+0x20` |
| `0x20d13d8` | `0x1821d43d8` | `0x7ffd96c544a0` | kernelbase | `0x44a0` | `IsMrtResourceRedirectionEnabled+0x-10` |
| `0x20d1430` | `0x1821d4430` | `0x7ffd96c54720` | kernelbase | `0x4720` | `CallNamedPipeW+0x20` |
| `0x20d1438` | `0x1821d4438` | `0x7ffd96c54720` | kernelbase | `0x4720` | `CallNamedPipeW+0x20` |
| `0x20d1440` | `0x1821d4440` | `0x7ffd96c54ac0` | kernelbase | `0x4ac0` | `PcwEnumerateInstances+0x20` |
| `0x20d1468` | `0x1821d4468` | `0x7ffd96c54ac0` | kernelbase | `0x4ac0` | `PcwEnumerateInstances+0x20` |
| `0x20d14a0` | `0x1821d44a0` | `0x7ffd96c544c0` | kernelbase | `0x44c0` | `IsMrtResourceRedirectionEnabled+0x10` |
| `0x20d14c8` | `0x1821d44c8` | `0x7ffd96c544a0` | kernelbase | `0x44a0` | `IsMrtResourceRedirectionEnabled+0x-10` |
| `0x20d14e8` | `0x1821d44e8` | `0x7ffd96c544c0` | kernelbase | `0x44c0` | `IsMrtResourceRedirectionEnabled+0x10` |
| `0x20d1538` | `0x1821d4538` | `0x7ffd96c53e30` | kernelbase | `0x3e30` | `InternetTimeFromSystemTimeA+0x-10` |
| `0x20d1578` | `0x1821d4578` | `0x7ffd96c535f0` | ntdll | `0x535f0` | `RtlFlsGetValue+0x-10` |
| `0x20d1598` | `0x1821d4598` | `0x7ffd96c53600` | ntdll | `0x53600` | `RtlFlsGetValue` |
| `0x20d15b8` | `0x1821d45b8` | `0x7ffd96c53610` | ntdll | `0x53610` | `RtlFlsGetValue+0x10` |
| `0x20d15c0` | `0x1821d45c0` | `0x7ffd96c53f60` | kernelbase | `0x3f60` | `PathRelativePathToW+0x-10` |
| `0x20d15d8` | `0x1821d45d8` | `0x7ffd96c53620` | ntdll | `0x53620` | `RtlFlsGetValue+0x20` |
| `0x20d15e0` | `0x1821d45e0` | `0x7ffd96c54620` | kernelbase | `0x4620` | `IsInternetESCEnabled` |
| `0x20d1608` | `0x1821d4608` | `0x7ffd96c54620` | kernelbase | `0x4620` | `IsInternetESCEnabled` |
| `0x20d1640` | `0x1821d4640` | `0x7ffd96c54800` | kernelbase | `0x54800` | `DuplicateHandle+0x10` |
| `0x20d1668` | `0x1821d4668` | `0x7ffd96c54800` | kernelbase | `0x54800` | `DuplicateHandle+0x10` |
| `0x20d16c0` | `0x1821d46c0` | `0x7ffd96c546e0` | kernelbase | `0x546e0` | `DuplicateStateContainerHandle` |
| `0x20d16e0` | `0x1821d46e0` | `0x7ffd96c54720` | kernelbase | `0x4720` | `CallNamedPipeW+0x20` |
| `0x20d1728` | `0x1821d4728` | `0x7ffd96c546e0` | kernelbase | `0x546e0` | `DuplicateStateContainerHandle` |
| `0x20d17a0` | `0x1821d47a0` | `0x7ffd96c547e0` | kernelbase | `0x547e0` | `DuplicateHandle+0x-10` |
| `0x20d17e0` | `0x1821d47e0` | `0x7ffd96c54820` | kernelbase | `0x4820` | `PathIsSameRootW+0x10` |
| `0x20d1808` | `0x1821d4808` | `0x7ffd96c54640` | kernelbase | `0x4640` | `IsInternetESCEnabled+0x20` |
| `0x20d1828` | `0x1821d4828` | `0x7ffd96c547e0` | kernelbase | `0x547e0` | `DuplicateHandle+0x-10` |
| `0x20d1888` | `0x1821d4888` | `0x7ffd96c54820` | kernelbase | `0x4820` | `PathIsSameRootW+0x10` |
| `0x20d18a0` | `0x1821d48a0` | `0x7ffd96c54700` | kernelbase | `0x54700` | `DuplicateStateContainerHandle+0x20` |
| `0x20d1968` | `0x1821d4968` | `0x7ffd96c54720` | kernelbase | `0x4720` | `CallNamedPipeW+0x20` |
| `0x20d19d8` | `0x1821d49d8` | `0x7ffd96c53e60` | kernelbase | `0x3e60` | `InternetTimeFromSystemTimeA+0x20` |
| `0x20d1a20` | `0x1821d4a20` | `0x7ffd96c54aa0` | kernelbase | `0x4aa0` | `PcwEnumerateInstances` |
| `0x20d1ac8` | `0x1821d4ac8` | `0x7ffd96c54440` | kernelbase | `0x4440` | `AllocConsole+0x10` |
| `0x20d1c30` | `0x1821d4c30` | `0x7ffd96c544c0` | kernelbase | `0x44c0` | `IsMrtResourceRedirectionEnabled+0x10` |
| `0x20d1c38` | `0x1821d4c38` | `0x7ffd96c544c0` | kernelbase | `0x44c0` | `IsMrtResourceRedirectionEnabled+0x10` |
| `0x20d1f10` | `0x1821d4f10` | `0x7ffd96c57220` | kernel32 | `0x7220` | `AdjustCalendarDate+0x20` |
| `0x20d1f18` | `0x1821d4f18` | `0x7ffd96c57220` | kernel32 | `0x7220` | `AdjustCalendarDate+0x20` |
| `0x20d1f30` | `0x1821d4f30` | `0x7ffd96c54720` | kernelbase | `0x4720` | `CallNamedPipeW+0x20` |
| `0x20d1f38` | `0x1821d4f38` | `0x7ffd96c54720` | kernelbase | `0x4720` | `CallNamedPipeW+0x20` |
| `0x20d2060` | `0x1821d5060` | `0x7ffd96c573a0` | kernel32 | `0x73a0` | `GetCalendarDaysInMonth+0x-10` |
| `0x20d2068` | `0x1821d5068` | `0x7ffd96c573a0` | kernel32 | `0x73a0` | `GetCalendarDaysInMonth+0x-10` |
| `0x20d2280` | `0x1821d5280` | `0x7ffd96c546e0` | kernelbase | `0x546e0` | `DuplicateStateContainerHandle` |
| `0x20d2288` | `0x1821d5288` | `0x7ffd96c546e0` | kernelbase | `0x546e0` | `DuplicateStateContainerHandle` |
| `0x20d2390` | `0x1821d5390` | `0x7ffd96c56d40` | kernelbase | `0x6d40` | `AppXPreCreationExtension` |
| `0x20d2398` | `0x1821d5398` | `0x7ffd96c56d40` | kernelbase | `0x6d40` | `AppXPreCreationExtension` |
| `0x20d2400` | `0x1821d5400` | `0x7ffd96c57380` | kernelbase | `0x7380` | `GetSidSubAuthority+0x-10` |
| `0x20d2408` | `0x1821d5408` | `0x7ffd96c57380` | kernelbase | `0x7380` | `GetSidSubAuthority+0x-10` |
| `0x20d2590` | `0x1821d5590` | `0x7ffd96c54440` | kernelbase | `0x4440` | `AllocConsole+0x10` |
| `0x20d2598` | `0x1821d5598` | `0x7ffd96c54440` | kernelbase | `0x4440` | `AllocConsole+0x10` |
| `0x20d29e0` | `0x1821d59e0` | `0x7ffd96c54820` | kernelbase | `0x4820` | `PathIsSameRootW+0x10` |
| `0x20d29e8` | `0x1821d59e8` | `0x7ffd96c54820` | kernelbase | `0x4820` | `PathIsSameRootW+0x10` |
| `0x20d2ad8` | `0x1821d5ad8` | `0x7ffd96c544a0` | kernelbase | `0x44a0` | `IsMrtResourceRedirectionEnabled+0x-10` |
| `0x20d2b80` | `0x1821d5b80` | `0x7ffd96c54620` | kernelbase | `0x4620` | `IsInternetESCEnabled` |
| `0x20d2b88` | `0x1821d5b88` | `0x7ffd96c54620` | kernelbase | `0x4620` | `IsInternetESCEnabled` |
| `0x20d2c00` | `0x1821d5c00` | `0x7ffd96c54ac0` | kernelbase | `0x4ac0` | `PcwEnumerateInstances+0x20` |
| `0x20d2c08` | `0x1821d5c08` | `0x7ffd96c54ac0` | kernelbase | `0x4ac0` | `PcwEnumerateInstances+0x20` |
| `0x20d30e0` | `0x1821d60e0` | `0x7ffd96c57140` | kernel32 | `0x7140` | `GetCalendarSupportedDateRange+0x10` |
| `0x20d3140` | `0x1821d6140` | `0x7ffd96c56d60` | kernelbase | `0x6d60` | `AppXPreCreationExtension+0x20` |
| `0x20d3148` | `0x1821d6148` | `0x7ffd96c56d60` | kernelbase | `0x6d60` | `AppXPreCreationExtension+0x20` |
| `0x20d31b0` | `0x1821d61b0` | `0x7ffd96c547e0` | kernelbase | `0x547e0` | `DuplicateHandle+0x-10` |
| `0x20d31b8` | `0x1821d61b8` | `0x7ffd96c547e0` | kernelbase | `0x547e0` | `DuplicateHandle+0x-10` |
| `0x20d3470` | `0x1821d6470` | `0x7ffd96c54aa0` | kernelbase | `0x4aa0` | `PcwEnumerateInstances` |
| `0x20d3478` | `0x1821d6478` | `0x7ffd96c54aa0` | kernelbase | `0x4aa0` | `PcwEnumerateInstances` |
| `0x20d34a8` | `0x1821d64a8` | `0x7ffd96c54640` | kernelbase | `0x4640` | `IsInternetESCEnabled+0x20` |
| `0x20d34f0` | `0x1821d64f0` | `0x7ffd96c573c0` | kernel32 | `0x73c0` | `GetCalendarDaysInMonth+0x10` |
| `0x20d34f8` | `0x1821d64f8` | `0x7ffd96c573c0` | kernel32 | `0x73c0` | `GetCalendarDaysInMonth+0x10` |
| `0x20d3510` | `0x1821d6510` | `0x7ffd96c53f60` | kernelbase | `0x3f60` | `PathRelativePathToW+0x-10` |
| `0x20d3518` | `0x1821d6518` | `0x7ffd96c53f60` | kernelbase | `0x3f60` | `PathRelativePathToW+0x-10` |
| `0x20d37d0` | `0x1821d67d0` | `0x7ffd96c57200` | kernel32 | `0x7200` | `AdjustCalendarDate` |
| `0x20d37d8` | `0x1821d67d8` | `0x7ffd96c57200` | kernel32 | `0x7200` | `AdjustCalendarDate` |
| `0x20d37e0` | `0x1821d67e0` | `0x7ffd96c54800` | kernelbase | `0x54800` | `DuplicateHandle+0x10` |
| `0x20d37e8` | `0x1821d67e8` | `0x7ffd96c54800` | kernelbase | `0x54800` | `DuplicateHandle+0x10` |
| `0x20d3910` | `0x1821d6910` | `0x7ffd96c53f80` | kernelbase | `0x3f80` | `PathRelativePathToW+0x10` |
| `0x20d3918` | `0x1821d6918` | `0x7ffd96c53f80` | kernelbase | `0x3f80` | `PathRelativePathToW+0x10` |
| `0x20d3ad0` | `0x1821d6ad0` | `0x7ffd96c54700` | kernelbase | `0x54700` | `DuplicateStateContainerHandle+0x20` |
| `0x20d3ad8` | `0x1821d6ad8` | `0x7ffd96c54700` | kernelbase | `0x54700` | `DuplicateStateContainerHandle+0x20` |
| `0x20d3ae0` | `0x1821d6ae0` | `0x7ffd96c57120` | kernel32 | `0x7120` | `GetCalendarSupportedDateRange+0x-10` |
| `0x20d3ae8` | `0x1821d6ae8` | `0x7ffd96c57120` | kernel32 | `0x7120` | `GetCalendarSupportedDateRange+0x-10` |
| `0x20d3d20` | `0x1821d6d20` | `0x7ffd96c56d40` | kernelbase | `0x6d40` | `AppXPreCreationExtension` |
| `0x20d3d40` | `0x1821d6d40` | `0x7ffd96c56d60` | kernelbase | `0x6d60` | `AppXPreCreationExtension+0x20` |
| `0x20d3d68` | `0x1821d6d68` | `0x7ffd96c56d40` | kernelbase | `0x6d40` | `AppXPreCreationExtension` |
| `0x20d3d88` | `0x1821d6d88` | `0x7ffd96c56d60` | kernelbase | `0x6d60` | `AppXPreCreationExtension+0x20` |
| `0x20d3d98` | `0x1821d6d98` | `0x7ffd96c539d0` | ntdll | `0x539d0` | `LdrFindEntryForAddress+0x-10` |
| `0x20d3da8` | `0x1821d6da8` | `0x7ffd96c54aa0` | kernelbase | `0x4aa0` | `PcwEnumerateInstances` |
| `0x20d3db8` | `0x1821d6db8` | `0x7ffd96c539e0` | ntdll | `0x539e0` | `LdrFindEntryForAddress` |
| `0x20d3dd8` | `0x1821d6dd8` | `0x7ffd96c539f0` | ntdll | `0x539f0` | `LdrFindEntryForAddress+0x10` |
| `0x20d3df8` | `0x1821d6df8` | `0x7ffd96c53a00` | ntdll | `0x53a00` | `LdrFindEntryForAddress+0x20` |
| `0x20d3e98` | `0x1821d6e98` | `0x7ffd96c53e50` | kernelbase | `0x3e50` | `InternetTimeFromSystemTimeA+0x10` |
| `0x20d3f00` | `0x1821d6f00` | `0x7ffd96c544a0` | kernelbase | `0x44a0` | `IsMrtResourceRedirectionEnabled+0x-10` |
| `0x20d3f08` | `0x1821d6f08` | `0x7ffd96c54700` | kernelbase | `0x54700` | `DuplicateStateContainerHandle+0x20` |
| `0x20d4018` | `0x1821d7018` | `0x7ffd96c53b00` | kernelbase | `0x3b00` | `lstrcmpA+0x-10` |
| `0x20d4038` | `0x1821d7038` | `0x7ffd96c53b10` | kernelbase | `0x3b10` | `lstrcmpA` |
| `0x20d4058` | `0x1821d7058` | `0x7ffd96c53b20` | kernelbase | `0x3b20` | `lstrcmpA+0x10` |
| `0x20d4060` | `0x1821d7060` | `0x7ffd96c54640` | kernelbase | `0x4640` | `IsInternetESCEnabled+0x20` |
| `0x20d4078` | `0x1821d7078` | `0x7ffd96c53e40` | kernelbase | `0x3e40` | `InternetTimeFromSystemTimeA` |
| `0x20d4098` | `0x1821d7098` | `0x7ffd96c53b30` | ntdll | `0x53b30` | `RtlLoadString+0x-10` |
| `0x20d40b8` | `0x1821d70b8` | `0x7ffd96c53b40` | ntdll | `0x53b40` | `RtlLoadString` |
| `0x20d40d8` | `0x1821d70d8` | `0x7ffd96c53b50` | ntdll | `0x53b50` | `RtlLoadString+0x10` |
| `0x20d40f8` | `0x1821d70f8` | `0x7ffd96c53b60` | ntdll | `0x53b60` | `RtlLoadString+0x20` |
| `0x20d4100` | `0x1821d7100` | `0x7ffd96c57120` | kernel32 | `0x7120` | `GetCalendarSupportedDateRange+0x-10` |
| `0x20d4118` | `0x1821d7118` | `0x7ffd96c53b70` | kernelbase | `0x3b70` | `VirtualUnlockEx` |
| `0x20d4138` | `0x1821d7138` | `0x7ffd96c53b80` | kernelbase | `0x3b80` | `VirtualUnlockEx+0x10` |
| `0x20d4148` | `0x1821d7148` | `0x7ffd96c53f80` | kernelbase | `0x3f80` | `PathRelativePathToW+0x10` |
| `0x20d4158` | `0x1821d7158` | `0x7ffd96c53b90` | kernelbase | `0x3b90` | `VirtualUnlockEx+0x20` |
| `0x20d4168` | `0x1821d7168` | `0x7ffd96c57120` | kernel32 | `0x7120` | `GetCalendarSupportedDateRange+0x-10` |
| `0x20d4198` | `0x1821d7198` | `0x7ffd96c53bb0` | kernelbase | `0x3bb0` | `AreAllAccessesGranted+0x-10` |
| `0x20d41b8` | `0x1821d71b8` | `0x7ffd96c53bc0` | kernelbase | `0x3bc0` | `AreAllAccessesGranted` |
| `0x20d41d8` | `0x1821d71d8` | `0x7ffd96c53bd0` | kernelbase | `0x3bd0` | `AreAllAccessesGranted+0x10` |
| `0x20d41e0` | `0x1821d71e0` | `0x7ffd96c57200` | kernel32 | `0x7200` | `AdjustCalendarDate` |
| `0x20d41f8` | `0x1821d71f8` | `0x7ffd96c53be0` | kernelbase | `0x3be0` | `StrToIntA` |
| `0x20d4200` | `0x1821d7200` | `0x7ffd96c57220` | kernel32 | `0x7220` | `AdjustCalendarDate+0x20` |
| `0x20d4218` | `0x1821d7218` | `0x7ffd96c53bf0` | kernelbase | `0x3bf0` | `StrToIntA+0x10` |
| `0x20d4228` | `0x1821d7228` | `0x7ffd96c57200` | kernel32 | `0x7200` | `AdjustCalendarDate` |
| `0x20d4238` | `0x1821d7238` | `0x7ffd96c53c00` | kernelbase | `0x3c00` | `StrToIntA+0x20` |
| `0x20d4248` | `0x1821d7248` | `0x7ffd96c57220` | kernel32 | `0x7220` | `AdjustCalendarDate+0x20` |
| `0x20d4360` | `0x1821d7360` | `0x7ffd96c57380` | kernelbase | `0x7380` | `GetSidSubAuthority+0x-10` |
| `0x20d4380` | `0x1821d7380` | `0x7ffd96c573a0` | kernel32 | `0x73a0` | `GetCalendarDaysInMonth+0x-10` |
| `0x20d4398` | `0x1821d7398` | `0x7ffd96c53cb0` | kernelbase | `0x3cb0` | `AppPolicyGetLifecycleManagement+0x-10` |
| `0x20d43a0` | `0x1821d73a0` | `0x7ffd96c573c0` | kernel32 | `0x73c0` | `GetCalendarDaysInMonth+0x10` |
| `0x20d43a8` | `0x1821d73a8` | `0x7ffd96c57380` | kernelbase | `0x7380` | `GetSidSubAuthority+0x-10` |
| `0x20d43b8` | `0x1821d73b8` | `0x7ffd96c53cc0` | kernelbase | `0x3cc0` | `AppPolicyGetLifecycleManagement` |
| `0x20d43c8` | `0x1821d73c8` | `0x7ffd96c573a0` | kernel32 | `0x73a0` | `GetCalendarDaysInMonth+0x-10` |
| `0x20d43d8` | `0x1821d73d8` | `0x7ffd96c53cd0` | kernelbase | `0x3cd0` | `AppPolicyGetLifecycleManagement+0x10` |
| `0x20d43e8` | `0x1821d73e8` | `0x7ffd96c573c0` | kernel32 | `0x73c0` | `GetCalendarDaysInMonth+0x10` |
| `0x20d43f8` | `0x1821d73f8` | `0x7ffd96c53ce0` | kernelbase | `0x3ce0` | `AppPolicyGetLifecycleManagement+0x20` |

## Inferred module bases (from pointer density)

| base | pointer votes |
|---|---:|
| `0x7ffd96c00000` | 1580 |
| `0x7ffd96000000` | 1580 |
| `0x7ffd96c50000` | 1579 |
| `0x7ffd94b00000` | 45 |
| `0x7ffd94000000` | 45 |
