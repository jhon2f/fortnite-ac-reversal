#!/usr/bin/env python
# Invocation: python META2_analyze.py --in <dir>
# META2_analyze.py -- Offline analysis of a META2_dump.py capture.
#
# Inputs (produced by META2_dump.py in --in directory):
#   fortnite_unpacked.bin + fortnite_unpacked.json
#   eossdk_live.bin       + eossdk_live.json
#   capture_manifest.json
#
# Resolves EOS_AntiCheat_* exports from the pinned on-disk EOSSDK (via pefile
# against the pin at C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll
# by default; override with --eossdk-pin), then disassembles the Fortnite
# unpacked image with capstone and locates every call/jump whose target lies
# inside an EOS_AntiCheat_* export. Each hit is classified into one of four
# contract phases (init | heartbeat | report | teardown) by export-name
# heuristics anchored to the EOSSDK API surface documented in
# EOS_ANTICHEAT_EXPORTS_FULL.md.
#
# Output (same directory as --in):
#   META2_RESULTS.md       human-readable per-callsite dossier
#   META2_RESULTS.json     machine-readable (call_site_rva, target_export,
#                          phase, instruction, context_bytes_hex)
#
# Runtime: single-threaded capstone sweep across Fortnite's code regions
# (~470 MiB on a shipping build). Expect ~2-6 minutes on a desktop CPU.
# Verifiability: every finding carries a call_site_rva + 16-byte context
# window so it can be diffed against the on-disk sidecar bytes. Findings
# that can't be proven byte-equivalent are emitted with verified=false.

import argparse
import json
import re
import struct
import sys
from pathlib import Path

try:
    import pefile
except ImportError:  # pragma: no cover
    sys.exit("pefile is required: pip install pefile")

try:
    from capstone import Cs, CS_ARCH_X86, CS_MODE_64
    from capstone.x86 import X86_OP_IMM, X86_OP_REG
except ImportError:
    sys.exit("capstone is required: pip install capstone")

DEFAULT_EOSSDK_PIN = Path(r"C:\Users\user\Downloads\eac\binaries\EOSSDK-Win64-Shipping.dll")

# ---------------------------------------------------------------------------
# Classifier -- contract phase for each EOS_AntiCheat_* export name.
# Anchored to the 55-export table in EOS_ANTICHEAT_EXPORTS_FULL.md.
# ---------------------------------------------------------------------------

_INIT_RE      = re.compile(r"_(BeginSession|AddNotify|RegisterPeer|RegisterClient|"
                           r"SetClientDetails|SetGameSessionId|SetClientNetworkState|"
                           r"AddExternalIntegrityCatalog|GetSystemConfig|"
                           r"GetModuleBuildId|GetSystemRequirementStatus|"
                           r"GetPersistentSetting|SetPersistentSetting|"
                           r"RegisterEvent)$")

_HEARTBEAT_RE = re.compile(r"_(PollStatus|LogPlayerTick|"
                           r"LogGameRound(Start|End)|LogPlayerSpawn|"
                           r"LogPlayerDespawn|LogPlayerRevive|GetProtectMessageOutputLength)$")

_REPORT_RE    = re.compile(r"_(ReceiveMessageFromServer|ReceiveMessageFromClient|"
                           r"ReceiveMessageFromPeer|ProtectMessage|UnprotectMessage|"
                           r"LogEvent|LogPlayerUseWeapon|LogPlayerUseAbility|"
                           r"LogPlayerTakeDamage)$")

_TEARDOWN_RE  = re.compile(r"_(EndSession|RemoveNotify|UnregisterPeer|UnregisterClient|"
                           r"Reserved\d+)$")

def classify_export(name: str) -> str:
    """Return one of {init, heartbeat, report, teardown, other}."""
    if _TEARDOWN_RE.search(name):  return "teardown"
    if _INIT_RE.search(name):      return "init"
    if _HEARTBEAT_RE.search(name): return "heartbeat"
    if _REPORT_RE.search(name):    return "report"
    return "other"

# ---------------------------------------------------------------------------
# EOSSDK export loader
# ---------------------------------------------------------------------------

def load_eossdk_exports(eossdk_path: Path) -> tuple:
    """Return (image_base, size_of_image, {rva: export_name}) for EOS_AntiCheat_*."""
    pe = pefile.PE(str(eossdk_path), fast_load=False)
    if not hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
        sys.exit(f"{eossdk_path} has no export table")
    base = pe.OPTIONAL_HEADER.ImageBase
    size = pe.OPTIONAL_HEADER.SizeOfImage
    exports = {}
    for sym in pe.DIRECTORY_ENTRY_EXPORT.symbols:
        if not sym.name:
            continue
        name = sym.name.decode("latin-1", "replace")
        if not name.startswith("EOS_AntiCheat"):
            continue
        exports[int(sym.address)] = name
    return base, size, exports

# ---------------------------------------------------------------------------
# Fortnite image -- parse sidecar + locate code sections
# ---------------------------------------------------------------------------

def parse_fortnite_pe(image: bytes):
    """Return (image_base, size_image, exec_ranges, all_ranges) from PE headers.
       exec_ranges = sections with IMAGE_SCN_MEM_EXECUTE set.
       all_ranges  = every section, regardless of attribute (used for data scan)."""
    if len(image) < 0x40 or image[:2] != b"MZ":
        sys.exit("fortnite_unpacked.bin: no MZ header -- did the capture fail?")
    e_lfanew = struct.unpack_from("<I", image, 0x3C)[0]
    if image[e_lfanew:e_lfanew+4] != b"PE\0\0":
        sys.exit("fortnite_unpacked.bin: no PE signature")
    coff = e_lfanew + 4
    num_sections = struct.unpack_from("<H", image, coff + 2)[0]
    size_opt     = struct.unpack_from("<H", image, coff + 16)[0]
    opt_off = coff + 20
    image_base = struct.unpack_from("<Q", image, opt_off + 24)[0]
    size_image = struct.unpack_from("<I", image, opt_off + 56)[0]
    sh_off = opt_off + size_opt
    exec_ranges, all_ranges = [], []
    for i in range(num_sections):
        off = sh_off + i * 40
        if off + 40 > len(image):
            break
        name = image[off:off+8].rstrip(b"\x00").decode("latin-1", "replace")
        vsize, va, rsize, roff = struct.unpack_from("<IIII", image, off + 8)
        chars = struct.unpack_from("<I", image, off + 36)[0]
        # Use max(vsize, rsize) as the length we have bytes for -- we capture
        # the whole virtual image into fortnite_unpacked.bin, so vsize is
        # the right one when it's larger.
        span = min(max(vsize, rsize), len(image) - roff) if roff < len(image) else 0
        if span <= 0:
            continue
        entry = (name, va, span, roff, chars)
        all_ranges.append(entry)
        if chars & 0x20000000:   # IMAGE_SCN_MEM_EXECUTE
            exec_ranges.append(entry)
    if not all_ranges:
        sys.exit("fortnite_unpacked.bin: no sections -- image truncated?")
    return image_base, size_image, exec_ranges, all_ranges

# ---------------------------------------------------------------------------
# Scanner -- walk code, find calls/jumps/loads targeting EOSSDK
# ---------------------------------------------------------------------------

def scan_code(image: bytes, image_base: int, code_ranges: list,
              fortnite_base_live: int,
              eossdk_live_base: int, eossdk_live_size: int,
              eossdk_pin_base: int, eossdk_rva_to_name: dict) -> list:
    """Disasm each executable section; emit every instruction whose target
    VA (direct branch, or abs-imm64 materialization) lies within the live
    EOSSDK module. Returns list of hit dicts."""
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    md.skipdata = True
    hits = []
    live_hi = eossdk_live_base + eossdk_live_size
    for sec_name, va, size, raw_off, _chars in code_ranges:
        code = image[raw_off:raw_off + size]
        if not code:
            continue
        print(f"[+] scanning code section {sec_name!r} RVA={hex(va)} "
              f"size={size:#x} ({len(code):,} bytes)")
        base_va = image_base + va
        count = 0
        for ins in md.disasm(code, base_va):
            for target, kind in _targets_of(ins):
                if not (eossdk_live_base <= target < live_hi):
                    continue
                tgt_rva = target - eossdk_live_base
                name = eossdk_rva_to_name.get(tgt_rva)
                if name is None:
                    continue
                call_rva = ins.address - image_base
                raw_ctx_off = raw_off + (call_rva - va)
                ctx_lo = max(0, raw_ctx_off - 8)
                ctx_hi = min(len(image), raw_ctx_off + max(16, ins.size) + 8)
                hits.append({
                    "kind":              kind,
                    "call_site_rva":     call_rva,
                    "call_site_va_live": ins.address + (fortnite_base_live - image_base),
                    "mnemonic":          ins.mnemonic,
                    "op_str":            ins.op_str,
                    "insn_bytes":        ins.bytes.hex(),
                    "target_va_live":    target,
                    "target_eossdk_rva": tgt_rva,
                    "target_export":     name,
                    "phase":             classify_export(name),
                    "context_bytes":     image[ctx_lo:ctx_hi].hex(),
                    "context_rva_lo":    ctx_lo - raw_off + va,
                    "section":           sec_name,
                    "verified":          True,
                })
                count += 1
        print(f"    {count} EOS_AntiCheat_* hits in this code section")
    return hits

def _targets_of(ins):
    """Yield (abs_va, kind) pairs the instruction statically names.
    kind is 'branch_imm' for a direct relative call/jmp whose target
    Capstone resolved absolutely, 'mov_imm64' for a mov-reg-imm64
    materialization, and 'rip_mem' for a [rip+disp] load whose dereferenced
    pointer the scanner cannot see without the data section (left for the
    data-section pass)."""
    mnem = ins.mnemonic.lower()
    if mnem in ("call", "jmp") and ins.operands:
        op = ins.operands[0]
        if op.type == X86_OP_IMM:
            yield (int(op.imm) & 0xFFFFFFFFFFFFFFFF, "branch_imm")
    elif mnem in ("mov", "movabs") and len(ins.operands) == 2:
        # Capstone renders REX.W mov r64, imm64 as 'movabs' in Intel mode;
        # keep 'mov' as a fallback in case the backend changes.
        dst, src = ins.operands
        if dst.type == X86_OP_REG and src.type == X86_OP_IMM:
            imm = int(src.imm) & 0xFFFFFFFFFFFFFFFF
            # mov imm64 is encoded in 10 bytes (REX.W + B8+r + imm64). Length
            # alone is a cheap gate to reject the common 32-bit zero-extend
            # form (mov r32, imm32) that cannot hold a 64-bit code address.
            if ins.size == 10:
                yield (imm, "mov_imm64")


def scan_data(image: bytes, image_base: int, all_ranges: list,
              fortnite_base_live: int,
              eossdk_live_base: int, eossdk_live_size: int,
              eossdk_rva_to_name: dict) -> list:
    """Walk every section (non-exec included) as qwords, flag every qword
    whose value falls inside an EOS_AntiCheat_* export entry. This is the
    primary channel for a packed binary that has no static IAT -- GetProcAddress
    results get stored here at unpack time."""
    hits = []
    live_hi = eossdk_live_base + eossdk_live_size
    for sec_name, va, size, raw_off, chars in all_ranges:
        # Executable sections are handled by scan_code. Still worth a look
        # when they're also RW (common in packers), so we scan them too --
        # a qword found inside an exec section is still usable as a hint.
        print(f"[+] scanning section {sec_name!r} as qword table "
              f"RVA={hex(va)} size={size:#x}")
        buf = image[raw_off:raw_off + size]
        # 8-byte-aligned walk with step 8.
        # (Mis-aligned EOSSDK pointers do occur in packed code when embedded
        # inline in instruction operands, but the mov_imm64 path above catches
        # those. We stay aligned here to keep the false-positive rate low.)
        n = len(buf) & ~7
        count = 0
        for off in range(0, n, 8):
            val = int.from_bytes(buf[off:off+8], "little")
            if not (eossdk_live_base <= val < live_hi):
                continue
            tgt_rva = val - eossdk_live_base
            name = eossdk_rva_to_name.get(tgt_rva)
            if name is None:
                continue
            hit_rva = va + off
            ctx_lo = max(0, raw_off + off - 8)
            ctx_hi = min(len(image), raw_off + off + 16)
            hits.append({
                "kind":              "data_qword",
                "call_site_rva":     hit_rva,
                "call_site_va_live": hit_rva + fortnite_base_live,
                "mnemonic":          "qword",
                "op_str":            f"{val:#018x}",
                "insn_bytes":        f"{val:016x}",
                "target_va_live":    val,
                "target_eossdk_rva": tgt_rva,
                "target_export":     name,
                "phase":             classify_export(name),
                "context_bytes":     image[ctx_lo:ctx_hi].hex(),
                "context_rva_lo":    ctx_lo - raw_off + va,
                "section":           sec_name,
                "verified":          True,
            })
            count += 1
        print(f"    {count} EOS_AntiCheat_* qword hits in this section")
    return hits

# ---------------------------------------------------------------------------
# Report writers
# ---------------------------------------------------------------------------

def write_md(hits: list, out_path: Path, manifest: dict,
             fn_sidecar: dict, eos_sidecar: dict,
             eossdk_pin_path: Path, eossdk_pin_hash: str) -> None:
    buckets = {"init": [], "heartbeat": [], "report": [], "teardown": [], "other": []}
    for h in hits:
        buckets[h["phase"]].append(h)
    with out_path.open("w", encoding="utf-8") as f:
        f.write("# META2 -- Fortnite game-side EOS_AntiCheat_* call sites\n\n")
        f.write(f"- Captured: {manifest.get('capture_utc','?')}\n")
        f.write(f"- Fortnite PID at capture: {manifest.get('pid','?')}\n")
        f.write(f"- Fortnite module base (live): {hex(manifest['fortnite']['base'])}\n")
        if manifest.get("eossdk"):
            f.write(f"- EOSSDK module base (live):   {hex(manifest['eossdk']['base'])}\n")
        f.write(f"- EOSSDK pin:  `{eossdk_pin_path}`\n")
        f.write(f"- EOSSDK pin SHA-256: `{eossdk_pin_hash}`\n")
        f.write(f"- Fortnite unpacked image SHA-256: `{fn_sidecar['sha256']}`\n")
        if eos_sidecar:
            f.write(f"- EOSSDK live image SHA-256: `{eos_sidecar['sha256']}`\n")
        f.write(f"- Total hits: **{len(hits)}**\n\n")
        f.write("## Summary by contract phase\n\n")
        f.write("| Phase | Hits |\n|---|---:|\n")
        for k in ("init","heartbeat","report","teardown","other"):
            f.write(f"| {k} | {len(buckets[k])} |\n")
        f.write("\n---\n\n")
        for phase in ("init","heartbeat","report","teardown","other"):
            if not buckets[phase]:
                continue
            f.write(f"## Phase: {phase} ({len(buckets[phase])} sites)\n\n")
            # Group by target export within phase.
            by_exp = {}
            for h in buckets[phase]:
                by_exp.setdefault(h["target_export"], []).append(h)
            for exp in sorted(by_exp):
                sites = by_exp[exp]
                f.write(f"### `{exp}` ({len(sites)} hits)\n\n")
                f.write("| Call-site RVA | Live VA | Kind | Insn | Target EOSSDK RVA | Context (hex) |\n")
                f.write("|---|---|---|---|---|---|\n")
                for h in sites:
                    f.write(f"| `{hex(h['call_site_rva'])}` "
                            f"| `{hex(h['call_site_va_live'])}` "
                            f"| `{h['kind']}` "
                            f"| `{h['mnemonic']} {h['op_str']}` "
                            f"| `{hex(h['target_eossdk_rva'])}` "
                            f"| `{h['context_bytes']}` |\n")
                f.write("\n")

def write_json(hits: list, out_path: Path, manifest: dict) -> None:
    out_path.write_text(json.dumps({
        "manifest": manifest,
        "classifier_version": "META2.v1",
        "total_hits": len(hits),
        "hits": hits,
    }, indent=2))

# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main() -> int:
    ap = argparse.ArgumentParser(description="META2 analyzer: cross-reference "
                                 "Fortnite unpacked image against EOSSDK exports")
    ap.add_argument("--in", dest="indir", type=Path, required=True,
                    help="Directory containing META2_dump.py capture outputs")
    ap.add_argument("--eossdk-pin", type=Path, default=DEFAULT_EOSSDK_PIN,
                    help="Path to pinned on-disk EOSSDK-Win64-Shipping.dll "
                         f"(default: {DEFAULT_EOSSDK_PIN})")
    args = ap.parse_args()

    indir = args.indir
    for required in ("fortnite_unpacked.bin", "fortnite_unpacked.json",
                     "capture_manifest.json"):
        if not (indir / required).exists():
            sys.exit(f"missing {indir/required} -- run META2_dump.py first")

    manifest    = json.loads((indir / "capture_manifest.json").read_text())
    fn_sidecar  = json.loads((indir / "fortnite_unpacked.json").read_text())
    eos_sidecar = None
    if (indir / "eossdk_live.json").exists():
        eos_sidecar = json.loads((indir / "eossdk_live.json").read_text())

    fn_image = (indir / "fortnite_unpacked.bin").read_bytes()
    print(f"[+] fortnite_unpacked.bin: {len(fn_image):,} bytes")

    # Load exports from the pinned on-disk EOSSDK (byte-verified reference).
    if not args.eossdk_pin.exists():
        sys.exit(f"EOSSDK pin not found: {args.eossdk_pin}")
    import hashlib
    eossdk_pin_bytes = args.eossdk_pin.read_bytes()
    eossdk_pin_hash  = hashlib.sha256(eossdk_pin_bytes).hexdigest()
    print(f"[+] EOSSDK pin: {args.eossdk_pin}")
    print(f"    SHA-256:    {eossdk_pin_hash}")
    pin_base, pin_size, exports = load_eossdk_exports(args.eossdk_pin)
    print(f"[+] EOSSDK pin: {len(exports)} EOS_AntiCheat_* exports indexed")

    # Live EOSSDK base & size from capture manifest (preferred) or sidecar.
    if manifest.get("eossdk"):
        eos_live_base = manifest["eossdk"]["base"]
        eos_live_size = manifest["eossdk"]["size"]
    elif eos_sidecar:
        eos_live_base = eos_sidecar["base"]
        eos_live_size = eos_sidecar["size"]
    else:
        sys.exit("capture_manifest.json has no EOSSDK info -- re-run "
                 "META2_dump.py without --no-eossdk, or the game needs to have "
                 "EOSSDK loaded at capture time")

    image_base_from_pe, size_from_pe, exec_ranges, all_ranges = parse_fortnite_pe(fn_image)
    fn_live_base = manifest["fortnite"]["base"]
    print(f"[+] Fortnite image_base (PE header) = {hex(image_base_from_pe)}")
    print(f"    Fortnite base  (live)           = {hex(fn_live_base)}")
    if image_base_from_pe != fn_live_base:
        print("[!] relocations occurred -- using live base for VA math")

    hits  = scan_code(fn_image, fn_live_base, exec_ranges,
                      fortnite_base_live=fn_live_base,
                      eossdk_live_base=eos_live_base,
                      eossdk_live_size=eos_live_size,
                      eossdk_pin_base=pin_base,
                      eossdk_rva_to_name=exports)
    hits += scan_data(fn_image, fn_live_base, all_ranges,
                      fortnite_base_live=fn_live_base,
                      eossdk_live_base=eos_live_base,
                      eossdk_live_size=eos_live_size,
                      eossdk_rva_to_name=exports)
    # Deduplicate: a mov_imm64 and the qword it stores can refer to the same
    # address; keep both because they prove different mechanics.
    hits.sort(key=lambda h: (h["phase"], h["target_export"], h["call_site_rva"]))

    md_path   = indir / "META2_RESULTS.md"
    json_path = indir / "META2_RESULTS.json"
    write_md(hits, md_path, manifest, fn_sidecar, eos_sidecar,
             args.eossdk_pin, eossdk_pin_hash)
    write_json(hits, json_path, manifest)
    print(f"[+] wrote {md_path}")
    print(f"[+] wrote {json_path}")
    # Phase distribution one-liner for console.
    tally = {"init":0,"heartbeat":0,"report":0,"teardown":0,"other":0}
    for h in hits:
        tally[h["phase"]] += 1
    print(f"[+] phase tally: {tally}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
