# Registry-callback evidence boundary

Driver SHA-256: `3EABCFE97E8A2BDE0B3DB1AB1645C66C8183F053588699D3409D93D2235C5D2B`.

## Verdict

Old callback label `0x140225088` is not an instruction or function entry. It
starts one byte into the real instruction at `0x140225087`
(`mov rcx,[rax+rcx]`) inside PDATA function `0x140224ADA..0x140225110`.
The former entry disassembly was a mid-instruction artifact. Live Cm
registration was not reacquired, and the 11-helper/watchlist claims are not
recovered by the current probe.

## Controlled containing-function execution

```bash
python extract/probe_registry_candidate.py
```

Result: **53/53 PASS**. Each case returns status zero and performs no argument
writes. IRQL is explicit, resolver reads become sparse zero pages, and native
calls return zero.

| Case | Metadata read offsets | Path-text reads | Calls | Return |
|---|---|---:|---:|---:|
| Valid Unicode, IRQL 0 | `+8,+0,+2` | 0 | 1 at `0x140224C11` | 0 |
| Null `Buffer` | `+8` | 0 | 0 | 0 |
| Zero `Length` | `+8,+0` | 0 | 0 | 0 |
| Zero `MaximumLength` | `+8,+0,+2` | 0 | 0 | 0 |
| Valid Unicode, IRQL 2 | `+8,+0,+2` | 0 | 1 | 0 |
| Artificial mask bit `0x20` | none | 0 | 0 | 0 |

The exact current-IRQL mask for context 0/action 28 is
`0x30F8034EAA055E60`. Ordinary IRQL values 0–15 do not intersect its low mask
bits, so IRQL 2 still proceeds. The artificial `0x20` case proves the early
return without claiming that value is a real Windows IRQL.

A valid input reads only `UNICODE_STRING.Buffer`, `Length`, and
`MaximumLength` before the first runtime-dependent call. It does not read the
path text before returning under the zero-resolver model. The null-buffer,
zero-length, and zero-maximum gates stop before that call.

## Boundary

This is containing-function evidence under explicit models, not a live registry
callback verdict. It does not prove the function is the registered Cm callback,
and it provides no evidence for 11 subkey helpers, specific watched paths,
registry-event recording, blocking, telemetry emission, or bans. Further
progress requires a genuine caller or same-epoch registration/resolver state.
