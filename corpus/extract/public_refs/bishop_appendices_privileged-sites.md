# Remaining reachable privileged/transition site closure

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Result

All 15 conservatively reachable sites outside the separately closed CPUID/XGETBV, RDMSR/WRMSR/RDPMC, and RDTSC families are byte-validated and locally classified in the exact captured image. The closed set is four OUTs, SIDT, SGDT, two WBINVDs, INVD, XBEGIN, XEND, VMREAD, SLDT, SMSW, and STR.

## Protected interpreter operations

- `0x8e8a8` is SIDT inside PDATA `0x8c32e..0x92089`. It calls the interpreter address resolver with RCX=`[local+0x7e8]`, RDX=`[local+0x678] XOR [local+0x7d8]`, R8=RDI, then writes the 10-byte IDTR pseudo-descriptor to the resolver-returned RAX address and jumps to dispatcher `0x91d54`.
- `0x8eebe` is the identical address-resolution path followed by SGDT, writing the 10-byte GDTR pseudo-descriptor, then jumping to the same dispatcher.
- `0x8eae9` is an operand-free WBINVD interpreter operation followed directly by the shared-dispatcher jump.

The exact destination addresses and descriptor bytes remain live-interpreter-state values; the image alone does not supply them.

## Native keyed OUT bodies

PDATA `0x158a20..0x158c69` takes RCX32 as an input mask/value, DL as a mode flag, R8 as a descriptor pointer, and R9 as a key. It reads the descriptor tag at `+0x1004` and bytes `+0..2`, invokes two entry-key-decoded helpers, and conditionally executes:

- `0x158c45`: `OUT DX,EAX`, with DX=`low16((K32*-714) XOR 0x23a4)` and EAX the exact keyed OR-composition recorded in the ledger.
- `0x158c54`: `OUT DX,AX`, with DX=`low16((K32*531) XOR 0x7fa2)` and AX selected from the low 16 bits of the helper/default value, RCX32 mask, and DL mode. The function returns the full 32-bit selected value: a zero-extended helper word on helper success, otherwise the full keyed default expression.

PDATA `0x158c6a..0x158f07` takes descriptor address `RCX OR (R9<<39)`, RDX as key, R8B as enable/data, and its fifth stack argument as mode. R8B zero exits before either OUT. Its gated fallback executes:

- `0x158eda`: `OUT DX,EAX`, with DX=`low16((K32*-4448) XOR 0xfcf8)` and EAX the exact descriptor-byte/key composition in the ledger.
- `0x158ef0`: `OUT DX,AX`, with DX=`low16(R8B OR ((K32*-22078) XOR 0xffff9ffc))` and AX the exact selected-value/mask/mode composition. The function's normal return is the separately saved zero-extended word from the first decoded helper's output buffer; R8B zero returns zero before helper or port activity.

Both bodies use the same closed 64-bit key mixer. No fixed port is embedded: the formulas are exact and concrete DX/EAX/AX values require the invocation key, descriptor bytes, and decoded-helper results. No local OUT-fault recovery is visible.

## Native transition and cache helpers

- `0x237b90..0x237b99` is an empty RTM transaction probe: XBEGIN aborts to the RET at `0x237b99` with status in EAX; success reaches XEND at `0x237b96`, commits, and returns with entry RAX unchanged. Unsupported-instruction faults have no local handler or PDATA coverage.
- `0x237c20..0x237c31` is a VMREAD status helper. Its paired JZ/JNZ always converge on `VMREAD [RDX],RCX`; the skipped `48 35` bytes are dead. Success writes the selected VMCS field to qword `[RDX]`. `SETE AL; SETB CL; ADC AL,CL` returns 0 for success, 1 for VMfailValid, and 2 for VMfailInvalid.
- PDATA `0x237c83..0x237c9d` always executes WBINVD, writes RDX verbatim to qword `[RCX]`, executes INVD, and returns. Its paired JZ/JNZ likewise skips a two-byte opaque prefix.

## Descriptor-register leaf queries

- `0x238050`: SLDT AX, then RET.
- `0x238060`: SMSW AX, then RET.
- `0x238070`: STR AX, then RET.

Each changes only AX; the upper 48 bits of RAX remain the entry value. None has PDATA or a local exception path. The raw image contains a second exact `STR AX` pattern, but only `0x238070` is in the conservative reachable inventory, so the other pattern is not promoted.

## Evidence boundary

This package establishes exact image identity, opcode bytes, local-window hashes, PDATA containment, register/state formulas, continuation behavior, and visible local exception boundaries. It does not claim that any site executed during the capture epoch. Runtime keys, interpreter destinations, branch/helper outcomes, VMCS fields, selector values, and actual descriptor bytes require same-epoch state evidence.

## Verification

- Unit tests: 7/7 pass.
- Statement coverage: 95.4%.
- Validation: `pass`.
