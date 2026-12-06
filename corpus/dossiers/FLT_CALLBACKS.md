# EAC Driver — FltRegisterFilter Callback Enumeration

Generated: 2026-11-23 12:43:16

## Context — the import is resolved dynamically

Byte-verified fact: the FltRegisterFilter IAT thunk sits at `0x14031de78`, but **zero** 8-byte absolute references and **zero** `48 ff 15 ...` / `ff 15 ...` instructions in the entire 46 MB driver resolve to that VA.  The call to FltRegisterFilter is **only** reached via a VMP-decrypted `movabs rax, <imm64>; call rax` chain, which is why the static IAT-resolve pass finds 0 call sites.

Static import exists purely to force the Windows loader to pin `fltmgr.sys` into kernel memory — the actual function pointer is re-derived at runtime through VMP.

## Signature-based FLT_REGISTRATION scan

Scanned every non-executable section for a struct whose:
- `Size` ∈ {0x40, 0x48, 0x50, 0x58, 0x60}
- `Version` ∈ {0x0100, 0x0101, 0x0200, 0x0201, 0x0203, 0x0204, 0x0210, 0x0220}
- `Flags` ≤ 0x1f
- `OperationRegistration` points into a data section
- `UnloadCallback` / `SetupCallback` (if non-null) point into exec sections
- `OperationRegistration` walks a valid, properly-terminated IRP_MJ list

**0 signature-shape candidates found, 0 verified via operation-array walk.**

Implication: either the FLT_REGISTRATION struct is also encrypted / built on the stack / assembled at runtime by VMP, or its layout differs materially from the public SDK (unlikely — fltmgr requires the published layout).

## Top 20 shape-matching candidates (for manual review)

| VA | section | size | version | flags | op_reg | unload | setup |
|---|---|---:|---:|---:|---|---|---|
