# Device Namespace, IPC, and Authorization

The old version of this investigation said the device ACL and symbolic link were unknown. That is no longer true.

The current result is more useful: I know the namespace, symbolic-link target, security descriptors, dispatch table, CREATE/CLOSE behavior, captured handle state, and the point where deeper authorization becomes opaque.

## Namespace

The exact native objects are:

```text
Driver object   \Driver\EasyAntiCheat_EOSSys
Device object   \Device\EasyAntiCheat_EOS
Symbolic link   \GLOBAL??\EasyAntiCheat_EOS
Link target     \Device\EasyAntiCheat_EOS
```

That global DOS-device link is the Win32-visible entry point used by the captured launch components.

## Device object

The live device fields are:

| Field | Value |
| --- | --- |
| DeviceType | `0x22` (`FILE_DEVICE_UNKNOWN`) |
| Flags | `0x40` (`DO_DEVICE_HAS_NAME`) |
| Characteristics | `0x100` (`FILE_DEVICE_SECURE_OPEN`) |
| StackSize | `1` |
| DeviceExtension | null |
| AttachedDevice | null |
| CurrentIrp | null in the captured states |
| Object-header security fast-reference | null |

The device is not attached above another device in the captured state. It has no extension-backed per-device context exposed through `DeviceExtension`.

`FILE_DEVICE_SECURE_OPEN` means trailing-name checks use the device's security semantics. It does not magically explain a null captured device security fast-reference. The effective Object Manager decision path is still a separate question from the symbolic-link DACL.

## Symbolic-link security

The link has a self-relative DACL with these allow ACEs:

| Principal | SID abbreviation | Access mask |
| --- | --- | ---: |
| Everyone | WD | `0x00020001` |
| LocalSystem | SY | `0x000f0001` |
| Built-in Administrators | BA | `0x000f0001` |
| All Application Packages | AC | `0x00020001` |

The limited entries combine link-query rights with `READ_CONTROL`. SYSTEM and Administrators also receive the broader standard-rights set.

This is broad namespace visibility. It is not proof that every caller can open the target device with useful I/O rights.

## Driver-object security

The driver object has a separate descriptor:

| Principal | Access mask |
| --- | ---: |
| LocalSystem | `0x001f01ff` |
| Built-in Administrators | `0x001200a9` |

The link ACL and driver-object ACL protect different objects. Neither is a substitute for reconstructing the final device-open decision.

## Dispatch table

The 28-entry major-function table reduces to three behaviors:

```text
CREATE          EAC shared create/close dispatcher
CLOSE           EAC shared create/close dispatcher
DEVICE_CONTROL  EAC protected command dispatcher
everything else nt!IopInvalidDeviceRequest
```

`IRP_MJ_CLEANUP` is in the last group. The native invalid-request routine writes `STATUS_INVALID_DEVICE_REQUEST`, completes with `IO_NO_INCREMENT`, and returns the same status.

That is unusual but internally consistent with a CREATE/CLOSE path that allocates no per-file resources.

## CREATE and CLOSE

The exact second-capture protected model produces one shared thirteen-node path for CREATE and CLOSE.

The only IRP mutations are:

```text
IRP.IoStatus.Status      = STATUS_SUCCESS
IRP.IoStatus.Information = 0
IofCompleteRequest(IRP, IO_NO_INCREMENT)
return STATUS_SUCCESS
```

The path performs zero reads from:

- the incoming `DEVICE_OBJECT`;
- the IRP outside the two output fields;
- the current stack location;
- the `FILE_OBJECT`;
- `DesiredAccess`;
- share access;
- caller process;
- caller token.

It performs no allocation and stores no `FsContext` or `FsContext2`.

This is a useful negative because it removes a common assumption: the driver does not establish a cryptographic session, PID cookie, or per-handle context during CREATE in the closed path.

## Captured file objects and handles

The EAC-suffixed wrapper and protected game both hold persistent device handles across early and steady snapshots.

All four file-object observations agree:

```text
FsContext            0
FsContext2           0
FileObjectExtension  0
FileName             empty
```

The wrapper and game file-object flags differ slightly, but neither contains driver-owned per-handle state. Both handles have granted access `0x12019f`.

The recovered CTL-shaped candidates encode both read and write access requirements. These handles therefore satisfy the coarse I/O Manager access check before the driver sees a request.

## DEVICE_CONTROL common prefix

The command dispatcher reads:

- `IRP.CurrentStackLocation`;
- `IO_STACK_LOCATION.Parameters.DeviceIoControl.IoControlCode`.

Before delegated handler entry, the recovered common prefix does not read:

- the file object;
- `FsContext` or `FsContext2`;
- caller PID;
- current process;
- access token;
- security context.

That does not prove there is no authentication. It places any deeper authentication after dispatch selection or in a global state lookup.

## Bounded command classes

The dispatcher model separates fifteen `METHOD_NEITHER`-shaped control-flow classes. Fourteen delegate to individual handler entries; one is inline.

Recovered field behavior includes:

- handler-specific placement of the stack-location pointer across `RCX`, `RDX`, `R8`, and `R9`;
- `InputBufferLength` reads;
- `OutputBufferLength` reads on selected handlers;
- `Type3InputBuffer` reads;
- `IRP.UserBuffer` identity on one path;
- a null-Type3 early split;
- exact tested boundaries at `15/16`, `0x237/0x238`, and selected singleton lengths;
- one four-byte zero write to a handler argument;
- several internal native/protected targets.

One path forwards `(InputBufferLength, Type3InputBuffer)` and `(OutputBufferLength, UserBuffer)` into the same state-derived callee and returns the zero-extended input length in every declared probe.

These statements are exact within their seeded differential models.

## What I will not claim yet

I have not proved:

- that all fifteen candidate control values are accepted naturally;
- complete request or response structures;
- the session state required before a handler succeeds;
- caller, process, token, or image authorization inside delegated handlers;
- final completion statuses for accepted requests;
- downstream mutations or effects;
- an out-of-band process/file-object authorization map;
- original `IoCreateDevice` versus `IoCreateDeviceSecure` construction;
- original SDDL or class GUID;
- exact symbolic-link construction callsite;
- full unload deletion order.

The biggest mistake would be turning a control-flow discriminator into a client protocol. I have not done that.

## Current authorization model

What the bytes support today is:

```text
global symbolic link is query-visible
  -> target device open succeeds for captured launch components
  -> CREATE establishes no per-handle state
  -> captured handles have read/write-capable granted access
  -> I/O Manager applies CTL access bits
  -> DEVICE_CONTROL selects a protected handler
  -> deeper state/caller authorization remains unresolved
```

That is a much narrower and more accurate boundary than either “the device is open to everyone” or “EAC authenticates every handle during create.”
