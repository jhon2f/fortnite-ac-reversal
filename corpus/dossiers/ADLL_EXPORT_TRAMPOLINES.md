# a.dll — all 5 exports are VMP trampolines (byte-verified)

Full disasm of every export byte-verified against `C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll`.

| Export | VA | First instruction | Target |
|---|---|---|---|
| `a` | `0x1800c7837` | `jmp 0x18221ce3b` | → VMP section @ 0x18221ce3b |
| `b` | `0x1800c7892` | `jmp 0x18221f6ed` | → VMP section @ 0x18221f6ed |
| `c` | `0x1800c78c1` | `jmp 0x18222083e` | → VMP section @ 0x18222083e |
| `d` | `0x18002ddb2` | `c3` (ret) | **ret trap at entry; real body follows at +2** |
| `e` | `0x1800c78f3` | `jmp 0x182223386` | → VMP section @ 0x182223386 |

## Key findings

1. **4 of 5 exports are trampolines** that jump into a.dll's VMP executable section at VAs `0x18221c000..0x1822fd000`.
2. **Export `d` has a `c3 cc` entry trap, but is not only a decoy.** A real function
   body follows at +2; `CORRECTIONS_V2.md` documents execution and its returned
   preflight status. The entry trap does not eliminate that body.
3. The ACTUAL export logic lives inside VMP-protected code. Static analysis of plain-text export entry points is useless — the real bodies are virtualized.
4. The runtime return values (a=0x0, b=0x133111EB or 2, c=0 or 0xE7CCBB0, d=0x7CF9C5ED, e=0x0) all come from executing the VMP bytecode starting at the trampoline target.

## Real-body call boundary

`ADLL_D_BODY_CALL_BOUNDARY.md` documents a VEH breakpoint at the real d body's
first computed call. The breakpoint fired, but the captured R9 target is outside
loaded modules and the host later exited; no API or natural consumer is named.
This corrects any implication that the real body was fully executed or resolved.

## Architectural consequence

a.dll's user-visible API (5 exports) is a 100% VMP-virtualized surface. To understand what any export does:

1. Follow its `jmp` to the VMP entry point in `0x18221c000..0x1822fd000`
2. VMP context prologue fires (likely at a.dll's own prologue VA — different from driver's)
3. VM bytecode executes per per-handler key schedule
4. Final `jmp rax` returns to caller

This is the same VMP 3.x pattern we fully mapped in the driver, but a.dll's VMP has smaller handler count (689 fns total vs driver's 5,602 — thus a.dll's VMP program is proportionally smaller).

## Trampoline target VAs

- 0x18221ce3b (export a target)
- 0x18221f6ed (export b target)
- 0x18222083e (export c target)
- 0x182223386 (export e target)

VA deltas between trampolines:
- b-a: 0x18221f6ed - 0x18221ce3b = 0x28b2 bytes
- c-b: 0x18222083e - 0x18221f6ed = 0x1151 bytes
- e-c: 0x182223386 - 0x18222083e = 0x2b48 bytes

Each export has a distinct VMP entry point several KB apart — consistent with separate virtualized functions.

## Confidence

Byte-verified via pefile + capstone against the shipped a.dll. Reproducible:

```python
import pefile, capstone
pe = pefile.PE(r'C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll')
pe.parse_data_directories()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
for exp in pe.DIRECTORY_ENTRY_EXPORT.symbols:
    va = pe.OPTIONAL_HEADER.ImageBase + exp.address
    # Read 16 bytes at va, disasm
```
