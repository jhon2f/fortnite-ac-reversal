"""Audit verification: dispatcher-base immediate constants (v2).

Resolves CORRECTION_V5 (both bases 0x140003DC3) vs Nov-25 dossiers
(alt base 0x14004DCC3) by reading the sample bytes. The seed subs use
`48 C7 C0` (mov rax, imm32 sign-extended), not `48 B8` (movabs).
Also verifies the call sites that supply the return addresses.
"""
import json
import struct
from pathlib import Path

ROOT = Path(r"C:\Users\user\Downloads\eac")
raw = (ROOT / "EasyAntiCheat_EOS.sys").read_bytes()
e_lfanew = struct.unpack_from("<I", raw, 0x3C)[0]
coff = e_lfanew + 4
nsec = struct.unpack_from("<H", raw, coff + 2)[0]
opt_size = struct.unpack_from("<H", raw, coff + 16)[0]
opt = coff + 20
image_base = struct.unpack_from("<Q", raw, opt + 24)[0]
secs = []
sh = opt + opt_size
for i in range(nsec):
    o = sh + i * 40
    name = raw[o:o + 8].rstrip(b"\x00").decode(errors="replace")
    vsize, va, rawsize, rawptr = struct.unpack_from("<IIII", raw, o + 8)
    secs.append((name, va, vsize, rawsize, rawptr))


def va_to_off(va):
    rva = va - image_base
    for name, sva, vsize, rawsize, rawptr in secs:
        if sva <= rva < sva + rawsize:
            return rva - sva + rawptr
    raise ValueError(f"VA {va:#x} not file-backed")


def find_call_to(start_va, target_va, span=300):
    o = va_to_off(start_va)
    b = raw[o:o + span]
    hits = []
    for i in range(len(b) - 5):
        if b[i] == 0xE8:
            rel = struct.unpack_from("<i", b, i + 1)[0]
            nxt = start_va + i + 5
            if nxt + rel == target_va:
                hits.append({"call_va": hex(start_va + i), "retaddr": hex(nxt)})
    return hits


CASES = [
    ("primary", 0x14038D063, 0x14038D171),
    ("alt", 0x14038D2B0, 0x14038D3BB),
]
result = {}
for name, disp_va, sub_va in CASES:
    calls = find_call_to(disp_va, sub_va)
    o = va_to_off(sub_va)
    b = raw[o:o + 24]
    assert b[:2] == b"\x50\x53", f"{name}: expected push rax; push rbx"
    assert b[2:5] == b"\x48\xc7\xc0", f"{name}: expected mov rax, imm32"
    imm32 = struct.unpack_from("<I", b, 5)[0]
    simm = imm32 - (1 << 32) if imm32 >> 31 else imm32
    entry = {
        "sub_va": hex(sub_va),
        "file_offset": hex(o),
        "bytes": b.hex(" "),
        "opcode": "48 C7 C0 (mov rax, imm32 sign-extended)",
        "imm32": hex(imm32),
        "signed": hex(simm),
        "call_sites": calls,
    }
    if calls:
        ret = int(calls[0]["retaddr"], 16)
        entry["derived_base"] = hex(ret + simm)
    result[name] = entry
    print(f"{name} sub @ {sub_va:#x}: {b.hex(' ')}")
    print(f"  imm32={imm32:#x} signed={simm:#x} ({simm:#x})")
    print(f"  call sites: {calls}")
    if calls:
        print(f"  derived base = {entry['derived_base']}")

ok = (result["primary"].get("derived_base") == "0x140003dc3"
      and result["alt"].get("derived_base") == "0x140003dc3")
result["conclusion"] = (
    "Both seed subs derive 0x140003DC3 — CORRECTION_V5 confirmed against sample bytes; "
    "the -0x389565E / 0x14004DCC3 constant in the Nov-25 dossiers is not present in the binary."
    if ok else "UNEXPECTED — inspect manually"
)
print("\nCONCLUSION:", result["conclusion"])
(ROOT / "audit" / "dispatcher_base_check.json").write_text(
    json.dumps(result, indent=1), encoding="utf-8")

inv = json.loads((ROOT / "audit" / "inventory.json").read_text(encoding="utf-8"))
mt = {f["path"]: f["mtime"] for f in inv["files"]}
docs = [
    "CORRECTION_V5_DISPATCHER_BASE_UNIFIED.md", "ALT_DISPATCHER_SEED_SUB.md",
    "_CONSOLIDATED_FINDINGS_NOV23.md", "NEW_FINDINGS_INDEX.md",
    "SESSION_FINAL_ARCHITECTURE_SUMMARY.md", "FINAL_SESSION_TALLY_V3.md",
    "VMP_ARCHITECTURE_COMPLETE.md", "VMP_CHAIN_PROGRAM_GRAPH.md",
    "DRIVER_VMP_ALT_DISPATCHER_DEEP.md", "VMP_ALT_CHAIN_REWALK.md",
    "CORRECTIONS.md", "REPO_READY_FACTS_ONLY.md", "OBF_LAYER_MAP.md",
    "MASTER_VERIFICATION_STATUS.md", "_THE_MASTER_FILE.md",
    "ALL_CONFIRMED_SEMANTIC_NAMES.md", "ALL_CONFIRMED_SEMANTIC_NAMES_V3.md",
]
print("\nchronology:")
for d in docs:
    print(f"  {mt.get(d, 'MISSING')}  {d}")
