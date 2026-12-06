# G005 - Dynamic IOCTL semantics capture recipe (dossier)

**Gap**: G005 - WinDbg script to resolve 13/15 IOCTL semantics.

**Status**: static analysis exhausted; dynamic capture scripts shipped.

**Verification level of the artifact itself**:

- Handler VA set: **byte-verified**, cross-referenced from
  `C:\Users\user\Downloads\eac\DRIVER_IOCTL_HANDLER_STRUCTS.md` and
  confirmed to sit in `.text` of
  `C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys` (PE ImageBase
  `0x140000000`, `.text` sec lookup via pefile). See
  `C:\Users\user\Downloads\eac\dynamic_capture\G005_handlers.json`.
- WinDbg script generator output: **syntactically regenerated and
  inspected**; single-line BP actions, flat command chains, MASM
  expression mode, `j (cond) 'true' ; 'false'` for conditionals,
  one-shot `bu /1` for NTSTATUS capture at the saved return address.
- Parser: **smoke-tested** against a synthetic kd `db` block (three
  hits across two IOCTLs) in
  `C:\Users\user\AppData\Local\Temp\claude\<session>\scratchpad\g005_test.log`.
  Produced correct per-offset `const`/`tag` classifications and a
  C-struct skeleton. Test artifact deleted after verification.
- Dynamic capture itself: **not yet executed** - requires the target
  VM with EasyAntiCheat_EOS loaded and host-side kd attached. Marked
  `inferred (recipe only)` until the first live run lands.

## Why this gap could not be closed statically

The 14 resolved handler entry points are short (~0x100 bytes each)
before they tail-call into VMP-virtualized dispatchers. Static disasm
over the first `0x400` bytes of each handler produced:

- `0x22E047` is a native six-argument resolver/PE walker, not a 64-byte input
  struct with a tag at `+0x3C`; `+0x3C` is the returned image's `e_lfanew`.
  See `IOCTL_22E047_WALKER.md`. `0x22E04B` remains only a protected-entry
  byte shape; its former field-at-`+0x8` struct inference is not semantic proof.
- 12 shape-bounds-only reads for the other handlers.
- 1 handler (`0x22E04F`) with zero observable input-buffer accesses
  in the entry stub - everything is behind VMP.

The 15th IOCTL (`0x22E043`) has no distinct handler VA; it is handled
inline in the top-level `IRP_MJ_DEVICE_CONTROL` body. This dossier's
recipe does not cover 0x22E043 - it needs a separate conditional BP on
the dispatcher's switch arm, which is scoped as follow-up G005.1.

## Pipeline

```
G005_handlers.json               <-- authoritative handler table
        |
        v
G005_generate_windbg_script.py   <-- emits G005_capture.wdbg
        |
        v
G005_capture.wdbg                <-- 14 bu <addr> "<capture-action>"
        |
        v
G005_setup_target_debug.ps1      <-- enables net kernel debug on target
G005_attach_capture.ps1          <-- host-side: kd -k net:... -c "$<script"
        |
        v
G005_capture.log                 <-- raw kd capture
        |
        v
G005_parse_capture.py            <-- aggregates to per-IOCTL semantic
        |
        v
G005_summary.{json,md}           <-- byte-verified field shapes per IOCTL
```

## Files delivered

All under `C:\Users\user\Downloads\eac\dynamic_capture\`:

| File | Kind | Lines (gen) | Purpose |
|------|------|------------:|---------|
| `G005_handlers.json` | data | - | 14 handlers, image base, IRP/IoStack offset constants |
| `G005_generate_windbg_script.py` | tool | ~140 | emits `G005_capture.wdbg` |
| `G005_capture.wdbg` | generated | ~55 | the 14-BP kd command script |
| `G005_setup_target_debug.ps1` | tool | ~95 | target-side BCD config; `-Mode Net\|Local\|Revert` |
| `G005_attach_capture.ps1` | tool | ~120 | host-side kd attach + timed capture |
| `G005_parse_capture.py` | tool | ~250 | log -> summary.json + summary.md |
| `G005_capture.bat` | wrapper | ~45 | one-shot CLI for the whole pipeline |
| `G005_README.md` | docs | ~200 | full walkthrough incl. prereqs, risks, reversal |

## Captured per handler hit

- `HDR`: IOCTL code, handler RVA, caller_rip, IRP ptr, IrpSp ptr.
- `IOS`: IoControlCode, InputBufferLength, OutputBufferLength,
  Type3InputBuffer ptr, UserBuffer ptr.
- `[T3IB bytes]`: `db` dump of Type3InputBuffer up to
  `min(InputBufferLength, 0x200)`. METHOD_NEITHER user pointer - may
  be unmapped on malicious caller (prints `??`).
- `[UserBuffer bytes]`: `db` dump of IRP.UserBuffer up to
  `min(OutputBufferLength, 0x200)`.
- `RA target`: saved return address at entry.
- `EXIT ... ntstatus=`: @rax captured by one-shot BP on the saved RA.

## Parser output per IOCTL

- Hit count, NTSTATUS distribution.
- InputBufferLength / OutputBufferLength histograms.
- Per-offset classification (`const` / `tag` / `enum-like` /
  `variable` / `unmapped`).
- C-struct skeleton (byte-granularity; width-coalescing left to human
  review).
- Separate skeletons for input and output buffers.

## Expected uplift

After one 15-minute capture window of normal gameplay:

- 13 of 15 IOCTLs move from `inferred (static shape bounds only)` to
  `byte-verified (dynamic observation of field reads and NTSTATUS
  distribution)`.
- 1 IOCTL (`0x22E043`, inline) remains unresolved pending G005.1.
- Confidence in `0x22E047` and `0x22E04B` static shapes is raised to
  `byte-verified and dynamically cross-checked` (unchanged content;
  added corroboration).

## Non-reversible risks

**None.** The target machine runs `bcdedit /dbgsettings net ...` and
`bcdedit /debug on`, both of which are rolled back by the script's
`-Mode Revert` path (restores a full BCD export taken before the
edit). The capture scripts never touch driver files, registry hives,
service state, or network beyond the kd <-> target debug transport.

## Follow-ups

- **G005.1**: conditional BP on the top-level `IRP_MJ_DEVICE_CONTROL`
  dispatch arm for `IoControlCode == 0x22E043` to capture the inline
  path's shape.
- **G005.2**: once the first capture is in hand, extend
  `G005_parse_capture.py` with autocorrelation across adjacent
  offsets to fold `tag*4 -> uint32_t` / `tag*8 -> uint64_t` width
  inferences into the struct skeleton.
- **G005.3**: cross-check the tag discriminator offsets surfaced by
  `G005_parse_capture.py` against the static `cmp [rdx+<off>], imm`
  sites in `DRIVER_IOCTL_HANDLER_STRUCTS.md`. Mismatches invalidate
  the static reads and force per-handler reanalysis.
