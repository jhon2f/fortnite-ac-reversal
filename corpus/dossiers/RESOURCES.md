# EAC Every PE Resource Directory

Generated: 2026-11-23 13:41:03

Byte-verified resource-directory dump of every EAC PE.

## Summary

| binary | has_rsrc | total resources | FileVersion | ProductVersion |
|---|---|---:|---|---|
| driver | ✓ | 1 | `3.2.0.0` | `3.2.0.0` |
| bdll | — | 0 | `—` | `—` |
| adll | — | 0 | `—` | `—` |
| eossdk | ✓ | 10 | `1.20.4310.0` | `1.20.4310.0` |
| launcher | ✓ | 10 | `2.0.0.0` | `2.0.0.0` |
| svc | ✓ | 10 | `1.5.9.0` | `1.5.9.0` |

## driver

### Resource type breakdown

| type | count |
|---|---:|
| RT_VERSION | 1 |

### VERSION_INFO strings

| key | value |
|---|---|
| `CompanyName` | `EasyAntiCheat Oy` |
| `LegalCopyright` | `Copyright Epic Games, Inc. All Rights Reserved.` |
| `ProductName` | `Easy Anti-Cheat (EOS)` |
| `ProductVersion` | `3.2.0` |
| `FileDescription` | `Easy Anti-Cheat (EOS) driver` |
| `InternalName` | `EasyAntiCheat_EOS.sys` |

## bdll

_(no resources)_

## adll

_(no resources)_

## eossdk

### Resource type breakdown

| type | count |
|---|---:|
| RT_ICON | 7 |
| RT_GROUP_ICON | 1 |
| RT_VERSION | 1 |
| RT_MANIFEST | 1 |

### VERSION_INFO strings

| key | value |
|---|---|
| `CompanyName` | `Epic Games, Inc.` |
| `LegalCopyright` | `Copyright Epic Games, Inc. All Rights Reserved.` |
| `ProductName` | `Epic Online Services SDK` |
| `ProductVersion` | `1.20.4310.0-59613098@Fortnite` |
| `FileDescription` | `Epic Online Services SDK` |
| `InternalName` | `Epic Online Services SDK` |
| `OriginalFilename` | `EOSSDK-Win64-Shipping.dll` |

### MANIFEST (first 2000 bytes)

```xml
﻿<?xml version="1.0" encoding="UTF-8" standalone="yes"?>

<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0" xmlns:asmv3="urn:schemas-microsoft-com:asm.v3"><dependency><dependentAssembly><assemblyIdentity type="win32" name="Microsoft.Windows.Common-Controls" version="6.0.0.0" processorArchitecture="amd64" publicKeyToken="6595b64144ccf1df"></assemblyIdentity></dependentAssembly></dependency><ms_asmv2:trustInfo xmlns:ms_asmv2="urn:schemas-microsoft-com:asm.v2" xmlns="urn:schemas-microsoft-com:asm.v3"><ms_asmv2:security><ms_asmv2:requestedPrivileges><ms_asmv2:requestedExecutionLevel level="asInvoker" uiAccess="false"></ms_asmv2:requestedExecutionLevel></ms_asmv2:requestedPrivileges></ms_asmv2:security></ms_asmv2:trustInfo><asmv3:application><ms_asmv1:windowsSettings xmlns:ms_asmv1="urn:schemas-microsoft-com:asm.v1" xmlns:ws2="http://schemas.microsoft.com/SMI/2016/WindowsSettings"><ws2:longPathAware>true</ws2:longPathAware></ms_asmv1:windowsSettings></asmv3:application><compatibility xmlns="urn:schemas-microsoft-com:compatibility.v1"><application><supportedOS Id="{8e0f7a12-bfb3-4fe8-b9a5-48fd50a15a9a}"></supportedOS><supportedOS Id="{1f676c76-80e1-4239-95bb-83d0f6d0da78}"></supportedOS><supportedOS Id="{e2011457-1546-43c5-a5fe-008deee3d3f0}"></supportedOS><supportedOS Id="{35138b9a-5d96-4fbd-8e2d-a2440225f93a}"></supportedOS><supportedOS Id="{4a2f28e3-53b9-4441-ba9c-d69d4a4a6e38}"></supportedOS></application></compatibility></assembly>
```

## launcher

### Resource type breakdown

| type | count |
|---|---:|
| RT_ICON | 7 |
| RT_GROUP_ICON | 1 |
| RT_VERSION | 1 |
| RT_MANIFEST | 1 |

### VERSION_INFO strings

| key | value |
|---|---|
| `CompanyName` | `Epic Games, Inc.` |
| `LegalCopyright` | `Copyright Epic Games, Inc. All Rights Reserved.` |
| `ProductName` | `Easy Anti-Cheat Bootstrapper (EOS)` |
| `ProductVersion` | `2.0.0` |
| `FileDescription` | `Easy Anti-Cheat Bootstrapper (EOS)` |
| `InternalName` | `Easy Anti-Cheat Bootstrapper (EOS)` |

### MANIFEST (first 2000 bytes)

```xml
<?xml version="1.0" standalone="yes"?>
<assembly xmlns="urn:schemas-microsoft-com:asm.v1"
          manifestVersion="1.0">
  <trustInfo>
    <security>
      <requestedPrivileges>
         <requestedExecutionLevel level='asInvoker' uiAccess='false'/>
      </requestedPrivileges>
    </security>
  </trustInfo>
</assembly>

```

## svc

### Resource type breakdown

| type | count |
|---|---:|
| RT_ICON | 7 |
| RT_GROUP_ICON | 1 |
| RT_VERSION | 1 |
| RT_MANIFEST | 1 |

### VERSION_INFO strings

| key | value |
|---|---|
| `CompanyName` | `Epic Games, Inc.` |
| `LegalCopyright` | `Copyright Epic Games, Inc. All Rights Reserved.` |
| `ProductName` | `Easy Anti-Cheat Service (EOS)` |
| `ProductVersion` | `1.5.9` |
| `FileDescription` | `Easy Anti-Cheat Service (EOS)` |
| `InternalName` | `Easy Anti-Cheat Service (EOS)` |

### MANIFEST (first 2000 bytes)

```xml
﻿<?xml version="1.0" encoding="UTF-8" standalone="yes"?>

<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0"><trustInfo><security><requestedPrivileges><requestedExecutionLevel level="asInvoker" uiAccess="false"></requestedExecutionLevel></requestedPrivileges></security></trustInfo><application xmlns="urn:schemas-microsoft-com:asm.v3"><windowsSettings><dpiAware xmlns="http://schemas.microsoft.com/SMI/2005/WindowsSettings">True/PM</dpiAware></windowsSettings></application><ms_compatibility:compatibility xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1" xmlns="urn:schemas-microsoft-com:compatibility.v1"><ms_compatibility:application xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1"><ms_compatibility:supportedOS xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1" Id="{1f676c76-80e1-4239-95bb-83d0f6d0da78}"></ms_compatibility:supportedOS><ms_compatibility:supportedOS xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1" Id="{4a2f28e3-53b9-4441-ba9c-d69d4a4a6e38}"></ms_compatibility:supportedOS><ms_compatibility:supportedOS xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1" Id="{35138b9a-5d96-4fbd-8e2d-a2440225f93a}"></ms_compatibility:supportedOS><ms_compatibility:supportedOS xmlns:ms_compatibility="urn:schemas-microsoft-com:compatibility.v1" Id="{e2011457-1546-43c5-a5fe-008deee3d3f0}"></ms_compatibility:supportedOS></ms_compatibility:application></ms_compatibility:compatibility></assembly>
```

