# Image-notify callback — current controlled evidence

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Identity and ABI

The LiveKD callback walk identifies image notify at RVA `0x13790A`
(VA `0x14013790A`), whose first instruction is `jmp 0x1403FA0F5`.
WDK `10.0.26100.0/km/ntddk.h:11343-11347` verifies:

```cpp
void callback(PUNICODE_STRING FullImageName, HANDLE ProcessId,
              PIMAGE_INFO ImageInfo);
```

The compiled WDK layout check proves `UNICODE_STRING=0x10`, `IMAGE_INFO=0x28`,
`ImageBase=+0x8`, `ImageSize=+0x18`, and `SystemModeImage` mask `0x100`.

## Controlled callback execution

```bash
python extract/probe_image_notify.py
```

Result: **136/136 PASS**. All cases complete 19 outer VM steps with zero unknown
operations.

| Case | PID | SystemModeImage | Path class | Classified ops | Branch |
|---|---:|---:|---|---:|---|
| Null name | `0x1234` | 0 | pointer null | 18 | shallow/no-name |
| User image | `0x1234` | 0 | ordinary user DLL | 56 | named user-image |
| System flag only | `0x1234` | 1 | same user DLL | 56 | named user-image |
| Driver path only | `0x1234` | 0 | `\SystemRoot\System32\drivers\...` | 56 | named user-image |
| PID zero only | 0 | 0 | same user DLL | 204 | deep kernel-image |
| Kernel model | 0 | 1 | driver path | 204 | deep kernel-image |

`ProcessId == 0`, not path or `SystemModeImage`, selects the deep kernel path.
The old `\drivers\` exclusion remains retracted.

Every case reads `ImageInfo+1` (`SystemModeImage`). Named cases also read name
Length/MaximumLength/Buffer and `ImageInfo->ImageBase`. Null name avoids all
name-buffer reads. No argument writes occur.

## Native path-tail helper `0x14002308A`

Sixteen Unicorn cases prove this helper returns AL=1 and a `UNICODE_STRING` for
the final backslash-delimited component. Empty input, trailing backslash, and a
colon in the selected component return AL=0. Forward slash is not a separator.

## Shallow-name protected helper `0x140186640`

Named nonzero-PID cases call this helper at outer site `0x1404231C8` with
`(stack_context, 0x7D317F0BD567D8CD, 0, stack_output)`. VMPLift now executes it
with caller VM/resolver state.

Across user, system-flag-only, and driver-path-only cases:

- the helper adds 21 fully classified operations;
- writer `0x1401633B1` updates frame-anchor global `0x140377D18`;
- nested return at `0x1403B4819` is RAX=0;
- the outer callback resumes and retains 19 VIP steps.

Null-name and PID-zero deep paths do not call this helper and retain their
18/204 operation counts.

## Deep-image protected helper `0x140180D51`

PID-zero deep cases call this helper at outer site `0x1404849E9` with
`(stack_context, ImageBase, 0x2000, salt)`. It adds 23 classified operations,
writer `0x142AF288F` updates `0x140377D18`, nested return at `0x14039CB8E` is
RAX=0, and the outer callback resumes. Shallow/null cases do not call it.

All image writes use synthetic controlled stack state; they are not live
detection records.

## Boundary

This is controlled native/VMP execution, not a live image event. Computed
process/image bridges and record/blacklist verdicts remain unresolved. No
authenticode hashing, PE parsing, signer validation, blocking, telemetry, or ban
decision is inferred.
