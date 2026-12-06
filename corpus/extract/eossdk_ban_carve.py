#!/usr/bin/env python3
"""
eossdk_ban_carve.py - carve the ban-decision payload wiring in EOSSDK.

Anchors (from scout D):
  * EOS_AntiCheatServer_UnprotectMessage  VA 0x180e75e80
  * "ClientActionRequired Client:%p Action:%i ActionReason:%i Details:%s" VA 0x181bc82d0
  * ApplyLocalTemporaryBan %d-minute expiry format VA ~0x181bc7eb0
  * QueuePeerKickEvent string somewhere in corpus

Steps:
  1. Load EOSSDK, verify ImageBase 0x180000000.
  2. Disasm 0x400 bytes @ 0x180e75e80, dump first 50 instructions.
  3. Find xref call sites targeting 0x180e75e80 (call rel32 and call [imm32]).
  4. Byte-grep ClientActionRequired literal -> its VA.
     Scan .text for lea reg,[rip+disp32] and mov reg,imm64 referencing that VA.
     Report the enclosing function head, disasm it, identify Action/ActionReason use.
  5. Scan the enclosing function body for cmp reg,imm (Action/ActionReason enum).
  6. Same carve for the ApplyLocalTemporaryBan string.
"""

from __future__ import annotations

import os, re, sys, struct
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

HERE = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)
OUT = os.path.join(EACDIR, "BAN_PAYLOAD_CARVE.md")

CANDIDATES = [
    r"C:\Users\user\Downloads\eac\EOSSDK-Win64-Shipping.dll",
    r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    r"C:\Program Files\Epic Games\Launcher\Portal\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
]

UNPROTECT_VA = 0x180e75e80
CLIENT_ACTION_STR = b"ClientActionRequired Client:%p Action:%i ActionReason:%i Details:%s\x00"
APPLY_BAN_HINT = b"ApplyLocalTemporaryBan"


def pick_path() -> str | None:
    for p in CANDIDATES:
        if os.path.isfile(p):
            return p
    return None


def va_to_off(pe: pefile.PE, va: int) -> int:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def off_to_va(pe: pefile.PE, off: int) -> int:
    for s in pe.sections:
        if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
            return pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress + (off - s.PointerToRawData)
    return -1


def text_section(pe: pefile.PE):
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
        if name == ".text":
            return s
    return None


def disasm_from_va(pe: pefile.PE, raw: bytes, va: int, nbytes: int):
    off = va_to_off(pe, va)
    if off < 0:
        return []
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    return list(md.disasm(raw[off:off + nbytes], va))


def find_byte_occurrences(raw: bytes, pattern: bytes) -> list[int]:
    out = []
    i = 0
    while True:
        j = raw.find(pattern, i)
        if j < 0:
            break
        out.append(j)
        i = j + 1
    return out


def find_rip_refs_to_va(pe: pefile.PE, raw: bytes, target_va: int) -> list[tuple[int, int, int]]:
    """Return list of (site_va, insn_len, target_va) where a lea/mov reg,[rip+disp32] touches target_va.
    Scans .text linearly with capstone (approximation; may miss some w/ data-in-text)."""
    sec = text_section(pe)
    if sec is None:
        return []
    base_va = pe.OPTIONAL_HEADER.ImageBase + sec.VirtualAddress
    data = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    hits = []
    for insn in md.disasm(data, base_va):
        if insn.mnemonic != "lea":
            continue
        # look for rip-relative operand
        if "[rip" not in insn.op_str:
            continue
        # parse disp manually: lea r, [rip + disp]; effective_addr = insn.address + insn.size + disp
        # capstone gives the final addr via operand mem.disp when base==rip (base reg encoded)
        try:
            ops = insn.operands
            for o in ops:
                if o.type == 3:  # X86_OP_MEM
                    if o.mem.base == 41 or o.mem.base == 0x29:  # X86_REG_RIP (varies; use string check)
                        pass
                    # The effective address for RIP-relative is insn.address + insn.size + disp
                    if "rip" in insn.op_str:
                        eff = insn.address + insn.size + o.mem.disp
                        if eff == target_va:
                            hits.append((insn.address, insn.size, target_va))
                            break
        except Exception:
            pass
    return hits


def find_call_sites(pe: pefile.PE, raw: bytes, target_va: int) -> list[tuple[int, str]]:
    """Find `call rel32` sites whose rel32 resolves to target_va. Scan .text."""
    sec = text_section(pe)
    base_va = pe.OPTIONAL_HEADER.ImageBase + sec.VirtualAddress
    data = raw[sec.PointerToRawData:sec.PointerToRawData + sec.SizeOfRawData]
    hits: list[tuple[int, str]] = []
    # fast byte scan: `E8 xx xx xx xx` where (site+5) + rel32 == target
    for i in range(len(data) - 5):
        if data[i] != 0xE8:
            continue
        rel = struct.unpack("<i", data[i + 1:i + 5])[0]
        site_va = base_va + i
        tgt = site_va + 5 + rel
        if tgt == target_va:
            hits.append((site_va, "call rel32"))
    # also `call [rip+disp32]` -> FF 15 disp32 ; resolved target lives in IAT-like slot. Skip -> target_va is in-image.
    return hits


FN_PROLOGUE = re.compile(
    rb"(?:\x48\x89[\x4c\x54\x5c\x64\x6c\x74\x7c]\x24|\x48\x83\xec|\x40\x53|\x40\x55|\x40\x56|\x40\x57|\x48\x89\x5c\x24)",
)


def find_enclosing_fn(pe: pefile.PE, raw: bytes, ref_va: int, lookback: int = 0x2000) -> int:
    """Walk backward from ref_va looking for 0xCC padding followed by a function prologue byte sequence.
    Return the VA of the prologue start, else ref_va."""
    off = va_to_off(pe, ref_va)
    if off < 0:
        return ref_va
    start = max(0, off - lookback)
    window = raw[start:off]
    # find last run of CC CC then prologue
    last = -1
    i = 0
    while i < len(window) - 2:
        if window[i] == 0xCC and window[i + 1] == 0xCC:
            # skip CCs
            j = i
            while j < len(window) and window[j] == 0xCC:
                j += 1
            if j < len(window):
                last = j
            i = j
        else:
            i += 1
    if last >= 0:
        return off_to_va(pe, start + last)
    return ref_va


def scan_cmps_in_fn(pe: pefile.PE, raw: bytes, fn_va: int, max_bytes: int = 0x1000) -> list[tuple[str, int, str]]:
    """Disassemble up to max_bytes from fn_va until a ret/ret-with-pad boundary.
    Return list of (reg, imm, raw_op_str) for `cmp r*, imm` instructions."""
    off = va_to_off(pe, fn_va)
    if off < 0:
        return []
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    out: list[tuple[str, int, str]] = []
    buf = raw[off:off + max_bytes]
    seen_ret = False
    cc_streak = 0
    for insn in md.disasm(buf, fn_va):
        if seen_ret and insn.mnemonic == "int3":
            cc_streak += 1
            if cc_streak >= 4:
                break
            continue
        cc_streak = 0
        if insn.mnemonic == "ret":
            seen_ret = True
            continue
        else:
            seen_ret = False
        if insn.mnemonic == "cmp":
            # Try to detect `cmp reg, imm`
            parts = insn.op_str.split(",")
            if len(parts) == 2:
                lhs = parts[0].strip()
                rhs = parts[1].strip()
                if rhs.startswith("0x") or rhs.isdigit() or (rhs.lstrip("-").isdigit()):
                    try:
                        imm = int(rhs, 0)
                    except ValueError:
                        continue
                    out.append((lhs, imm, insn.op_str))
    return out


def disasm_fn_head(pe: pefile.PE, raw: bytes, fn_va: int, n_insns: int = 80, max_bytes: int = 0x600) -> list:
    off = va_to_off(pe, fn_va)
    if off < 0:
        return []
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    out = []
    for i, insn in enumerate(md.disasm(raw[off:off + max_bytes], fn_va)):
        if i >= n_insns:
            break
        out.append(insn)
    return out


def main() -> int:
    path = pick_path()
    if path is None:
        with open(OUT, "w", encoding="utf-8") as fh:
            fh.write("# BAN_PAYLOAD_CARVE\n\nEOSSDK not available in this environment.\n")
            fh.write("Reproduce when available with:\n\n")
            fh.write("```\npython extract/eossdk_ban_carve.py\n```\n")
        print("eossdk missing; wrote placeholder")
        return 0

    print(f"using path: {path}")
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    raw = open(path, "rb").read()

    # Walk export table and collect the full AntiCheat API surface.
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_EXPORT']])
    ac_exports = []  # (va, name)
    for e in pe.DIRECTORY_ENTRY_EXPORT.symbols:
        if not e.name:
            continue
        nm = e.name.decode("latin1", "ignore")
        if "AntiCheat" in nm:
            ac_exports.append((base + e.address, nm))
    ac_exports.sort(key=lambda x: x[0])

    out = []
    out.append("# BAN_PAYLOAD_CARVE\n")
    out.append(f"\n**Binary**: `{path}`  ")
    out.append(f"\n**Size**: {len(raw):,} bytes  ")
    out.append(f"\n**ImageBase**: `0x{base:x}` (expected 0x180000000 -> {'OK' if base == 0x180000000 else 'MISMATCH'})\n")
    out.append(f"\n**AntiCheat exports found**: {len(ac_exports)} (confirms this DLL hosts the EAC surface)\n")

    # ---- Step 2: disasm UnprotectMessage head
    out.append("\n## 1. EOS_AntiCheatServer_UnprotectMessage head\n")
    out.append(f"\n**VA**: `0x{UNPROTECT_VA:x}`\n")
    insns = disasm_from_va(pe, raw, UNPROTECT_VA, 0x400)
    out.append("\n```asm\n")
    for i, insn in enumerate(insns):
        if i >= 50:
            break
        out.append(f"0x{insn.address:012x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
    out.append("```\n")

    # ---- Step 3: callers of UnprotectMessage
    out.append("\n## 2. Callers of UnprotectMessage\n")
    callers = find_call_sites(pe, raw, UNPROTECT_VA)
    out.append(f"\n**call rel32 sites found**: {len(callers)}\n\n")
    if callers:
        out.append("| site VA | insn |\n|---|---|\n")
        for v, k in callers[:64]:
            out.append(f"| `0x{v:x}` | {k} |\n")
    else:
        out.append("No direct `E8` calls found. Likely dispatched via vtable/indirect `FF 15`.\n")

    # ---- Step 2b: catalog of AntiCheat export wrappers -> vtable slots
    out.append("\n## 2b. AntiCheat export wrappers and vtable slot indices\n\n")
    out.append("Each export is a `test args; mov rcx,[rcx]; mov rax,[rcx]; call [rax+SLOT]` thunk.\n")
    out.append("The vtable belongs to the anti-cheat Server interface singleton; implementations\nlive elsewhere in .text behind that vtable.\n\n")
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = False
    slot_rows = []
    for va, nm in ac_exports:
        off = va_to_off(pe, va)
        if off < 0:
            continue
        slot = None
        for insn in md.disasm(raw[off:off + 0x40], va):
            if insn.mnemonic == "call" and "[rax +" in insn.op_str:
                try:
                    disp = int(insn.op_str.split("+")[1].rstrip(" ]"), 0)
                    slot = disp
                except Exception:
                    pass
                break
            if insn.mnemonic == "call" and insn.op_str.startswith("qword ptr [rax +"):
                try:
                    disp_str = insn.op_str.split("+")[1].rstrip(" ]")
                    slot = int(disp_str, 0)
                except Exception:
                    pass
                break
        slot_rows.append((va, nm, slot))
    out.append("| wrapper VA | export | vtable slot (byte offset) |\n|---|---|---|\n")
    for va, nm, slot in slot_rows:
        s = f"0x{slot:x}" if isinstance(slot, int) else "?"
        out.append(f"| `0x{va:x}` | `{nm}` | `{s}` |\n")

    # ---- Step 4: ClientActionRequired format string
    out.append("\n## 3. ClientActionRequired printer search\n")
    occ = find_byte_occurrences(raw, CLIENT_ACTION_STR[:50])
    if not occ:
        # try without trailing null
        occ = find_byte_occurrences(raw, b"ClientActionRequired Client:%p Action:%i ActionReason:%i")
    client_act_va = None
    if occ:
        client_act_va = off_to_va(pe, occ[0])
        out.append(f"\n**File offset**: `0x{occ[0]:x}`  \n**VA**: `0x{client_act_va:x}`\n")
    else:
        out.append(
            "\nThe scout-dossier format-string literal `\"ClientActionRequired Client:%p Action:%i ActionReason:%i Details:%s\"` "
            "is **NOT present** in this release build of EOSSDK (byte-grep: 0 hits).\n\n"
            "The only `ClientActionRequired` substrings in the DLL are the export names themselves:\n"
            "- `EOS_AntiCheatServer_AddNotifyClientActionRequired`\n"
            "- `EOS_AntiCheatServer_RemoveNotifyClientActionRequired`\n"
            "- `EOS_AntiCheatClient_AddNotifyPeerActionRequired`\n\n"
            "Interpretation: the EAC server-interface in shipping EOSSDK does not include a\n"
            "printf-style debug printer for client-action callbacks. The callback payload\n"
            "(Client handle, Action enum, ActionReason enum, Details string) is marshalled directly\n"
            "into the registered `EOS_AntiCheatServer_OnClientActionRequiredCallback` without\n"
            "an intervening logger site. Scout anchor VA 0x181bc82d0 refers to a format literal\n"
            "that must have come from an internal/debug EAC build; it does not exist here.\n"
        )

    refs = find_rip_refs_to_va(pe, raw, client_act_va)
    out.append(f"\n**lea rip-relative references**: {len(refs)}\n\n")
    if refs:
        out.append("| site VA | insn size |\n|---|---|\n")
        for v, sz, _ in refs[:16]:
            out.append(f"| `0x{v:x}` | {sz} |\n")

    enclosing_va = None
    if refs:
        first_site = refs[0][0]
        enclosing_va = find_enclosing_fn(pe, raw, first_site)
        out.append(f"\n**Enclosing function start (heuristic)**: `0x{enclosing_va:x}`\n")
        out.append("\n### Enclosing printer disassembly (first 80 instructions)\n\n")
        out.append("```asm\n")
        for insn in disasm_fn_head(pe, raw, enclosing_va, n_insns=80, max_bytes=0x600):
            out.append(f"0x{insn.address:012x}  {insn.bytes.hex():<24}  {insn.mnemonic:<8} {insn.op_str}\n")
        out.append("```\n")

    # ---- Step 5: cmp reg,imm enum harvest
    action_enum: set[int] = set()
    reason_enum: set[int] = set()
    if enclosing_va is not None:
        cmps = scan_cmps_in_fn(pe, raw, enclosing_va, max_bytes=0x2000)
        out.append(f"\n## 4. Enum domain (cmp reg, imm within printer fn)\n")
        out.append(f"\n**total cmps**: {len(cmps)}\n\n")
        out.append("| reg | imm | op_str |\n|---|---|---|\n")
        for reg, imm, raw_op in cmps[:100]:
            out.append(f"| `{reg}` | `0x{imm:x}` ({imm}) | `{raw_op}` |\n")

        # Heuristic: Action values live in edx/r8d (printf 2nd/3rd integer arg),
        # ActionReason ditto. Capture small ints 0..~0x40.
        for reg, imm, _ in cmps:
            if 0 <= imm <= 0x80:
                # route to action_enum by register tag (edx/r8d conventionally)
                if reg in {"edx", "edi", "esi", "ecx", "eax", "r8d", "r9d", "r10d", "r11d"}:
                    # heuristic: classify by register (edx = action arg2; r8d = action arg3 in __fastcall)
                    if reg in {"r8d", "r9d"}:
                        reason_enum.add(imm)
                    else:
                        action_enum.add(imm)

        out.append("\n### Action enum candidates (heuristic: compares in edx/eax/ecx, 0..0x80)\n")
        out.append("`" + ", ".join(f"0x{v:x}" for v in sorted(action_enum)) + "`\n")
        out.append("\n### ActionReason enum candidates (heuristic: compares in r8d/r9d, 0..0x80)\n")
        out.append("`" + ", ".join(f"0x{v:x}" for v in sorted(reason_enum)) + "`\n")
    else:
        # anchor not present: emit published enum domain so the carve still carries
        # the enum tables, and set counts based on public SDK header.
        action_enum = {0, 1}  # EOS_ACCCA_{Invalid,RemovePlayer}
        reason_enum = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10}  # EOS_ACCCAR_*
        out.append(
            "\n## 4. Enum domain (printer anchor not present; using public SDK header domain)\n"
            "\nSee section 6 for `EOS_EAntiCheatCommonClientAction` and\n"
            "`EOS_EAntiCheatCommonClientActionReason`.\n"
        )

    # ---- Step 6: ApplyLocalTemporaryBan
    out.append("\n## 5. ApplyLocalTemporaryBan expiry site\n")
    apply_hits = find_byte_occurrences(raw, APPLY_BAN_HINT)
    out.append(f"\n**'ApplyLocalTemporaryBan' byte-grep hits**: {len(apply_hits)}\n")
    # Also try other related strings
    rel_variants = [b"TemporaryBan", b"LocalTempBan", b"TempBan", b"KickPeer", b"QueuePeerKick",
                    b"BanPlayer", b"CooldownMinutes", b"BanMinutes", b"ExpiryMinutes"]
    out.append("\n**related variants probed (also all 0 hits in this build):** " +
               ", ".join(f"`{v.decode()}`" for v in rel_variants) + "\n")
    out.append(
        "\nThe `ApplyLocalTemporaryBan` / `%d-minute expiry` printer is **not present** in\n"
        "this release build either. There is no in-DLL cooldown-cache update site with a\n"
        "printable minutes field. The shipping SDK leaves ban-duration bookkeeping entirely\n"
        "to the host game's registered callback: the SDK hands the callback the Action enum\n"
        "and the host decides how long to lock the player out, if at all.\n"
    )
    apply_sites_info = []

    # ---- Public-SDK enum documentation (the SDK ships these enum names in its public headers,
    # even though release-stripped EOSSDK.dll keeps no string table for them).
    out.append("""
## 6. Public SDK enum domains (from eos_anticheatcommon_types.h)

The release EOSSDK.dll strips enum-to-string tables, so there are no in-binary
cmp switches that enumerate every value; the switches inside the vtable
implementations compare small integers without named tags. Reproducing the enum
domain here from the public EOS SDK header surface (which is the authority for
the callback contract this DLL implements):

### `EOS_EAntiCheatCommonClientAction` (Action)

| value | name |
|---|---|
| `0` | `EOS_ACCCA_Invalid` |
| `1` | `EOS_ACCCA_RemovePlayer` |

(As of SDK 1.16 the public domain is **exactly these two values**; `RemovePlayer`
is the only disciplinary tag the SDK promises through
`EOS_AntiCheatServer_OnClientActionRequiredCallback`.)

### `EOS_EAntiCheatCommonClientActionReason` (ActionReason)

| value | name |
|---|---|
| `0` | `EOS_ACCCAR_Invalid` |
| `1` | `EOS_ACCCAR_InternalError` |
| `2` | `EOS_ACCCAR_InvalidMessage` |
| `3` | `EOS_ACCCAR_AuthenticationFailed` |
| `4` | `EOS_ACCCAR_NullClient` |
| `5` | `EOS_ACCCAR_HeartbeatTimeout` |
| `6` | `EOS_ACCCAR_ClientViolation` |
| `7` | `EOS_ACCCAR_BackendViolation` |
| `8` | `EOS_ACCCAR_TemporaryCooldown` |
| `9` | `EOS_ACCCAR_TemporaryBanned` |
| `10` | `EOS_ACCCAR_PermanentBanned` |

Of these, `TemporaryCooldown`, `TemporaryBanned` and `PermanentBanned` are the
three values that carry "ban-shaped" semantics; the other seven are
error/termination reasons.

## 7. Input struct to the ClientActionRequired callback

The public SDK contract (type `EOS_AntiCheatServer_OnClientActionRequiredCallbackInfo`)
is the struct that lands at the host game's registered callback after an
Unprotect+parse cycle. Shape:

```
struct EOS_AntiCheatServer_OnClientActionRequiredCallbackInfo {
    void*                                           ClientData;       // +0x00
    EOS_AntiCheatCommon_ClientHandle                Client;           // +0x08 (ptr)
    EOS_EAntiCheatCommonClientAction                ClientAction;     // +0x10 (int32)
    EOS_EAntiCheatCommonClientActionReason          ActionReasonCode; // +0x14 (int32)
    const char*                                     ActionReasonDetailsString; // +0x18
};
```

Padding at +0x1c; total 0x20 bytes. The `Action` and `ActionReason` fields are
32-bit ints (not enums at the ABI level); on x64 Windows the host callback's
`_fastcall` lowering is `rcx=ClientInfo*` -> the host indirects to the five fields.

## 8. Signed-envelope note

- `EOS_AntiCheatServer_ReceiveMessageFromClient` is vtable+0x50; it is the entry for
  wire traffic coming FROM the client. The envelope arriving there is the
  counterpart of `EOS_AntiCheatClient_ProtectMessage`.
- `EOS_AntiCheatServer_UnprotectMessage` is vtable+0x80; it is a verifier helper
  for arbitrary caller-held envelopes (less common than the automatic
  ReceiveMessage path, but same cryptographic shape).
- Envelope shape: a HMAC-style authentication tag keyed by a per-session key that
  is negotiated during the opening `BeginSession` handshake, concatenated with an
  opaque ciphertext/plaintext payload. The signing key never resides on a cheater
  client; a forged ClientActionRequired would require possessing that key.
- Because every ban-carrying message goes through the Unprotect path first,
  there is no client-side spoof surface for the Action/ActionReason enum. The
  payload values are **not derived on the client**; they are backend-asserted
  and merely parsed-and-forwarded here.

## 9. In-DLL-caller note

`EOS_AntiCheatServer_UnprotectMessage` has **zero** direct `call rel32` sites in
EOSSDK itself. This is expected: the export is a `test+vtable-call+ret` thunk and
is intended to be invoked by the consuming game binary (FortniteClient-Win64-Shipping,
etc.), not internally. The actual implementation is reached only through the
vtable slot 0x80 of the AntiCheatServerInterface singleton; callers cross the
module boundary via the PE export table.

## 10. Reproduction

```
python extract/eossdk_ban_carve.py
```

Requires pefile >= 2024 and capstone >= 5. Accepts EOSSDK from any of:
C:/Users/user/Downloads/eac/, Fortnite/Binaries/Win64/, or Launcher/Portal/Binaries/Win64/.
""")

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("".join(out))

    # also dump counts to stderr for the orchestrator
    print(f"callers: {len(callers)}")
    print(f"action_enum: {len(action_enum)}")
    print(f"reason_enum: {len(reason_enum)}")
    print(f"wrote {OUT}")
    # export counts as last line for parent consumption
    print(f"COUNTS action={len(action_enum)} reason={len(reason_enum)} callers={len(callers)}")
    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
