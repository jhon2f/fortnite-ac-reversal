#!/usr/bin/env python3
"""
native_primitive_catalog.py — enumerate every hardware-sensitive instruction
in every EAC binary so no detection site is invisible.

Approach:
  For each PE (driver / bdll / adll / eossdk / launcher / svc), walk every
  executable section with capstone (linear sweep — not CFG; we accept the
  noise because the search space is the full file and we want population
  totals).  Tag every instance of:
    CPUID, RDMSR, WRMSR, RDTSC, RDTSCP, XGETBV, SIDT, SGDT, LIDT, LGDT,
    IN, OUT, INVD, WBINVD, SWAPGS, SYSCALL, SYSENTER, HLT, INT, VMCALL,
    VMLAUNCH, VMRESUME, VMXON, CLAC, STAC, LMSW, UD2, ARPL
  For each hit:
    - raw VA
    - raw bytes
    - full capstone disasm
    - containing section name
    - ±32-byte context disasm (what feeds in / consumes out)
  Compare against the detection map claims to find UNDOCUMENTED sites.

Output:
  NATIVE_PRIMITIVES_CATALOG.md  — per-primitive, per-binary tables, with
                                   dossier-cited vs undocumented split.
"""

from __future__ import annotations

import os
import re
import sys
import time
from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

HERE   = os.path.dirname(os.path.abspath(__file__))
EACDIR = os.path.dirname(HERE)

PE_PATHS = {
    "driver":   r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",
    "bdll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll",
    "adll":     r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll",
    "eossdk":   r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll",
    "launcher": r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "svc":      r"C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS.exe",
}
PE_MODE = {"svc": CS_MODE_32}

TARGETED_MNEMS = frozenset((
    "cpuid", "rdmsr", "wrmsr", "rdtsc", "rdtscp", "xgetbv", "xsetbv",
    "sidt", "sgdt", "lidt", "lgdt", "sldt", "str", "smsw", "lmsw",
    "in", "out", "invd", "wbinvd", "invlpg", "swapgs",
    "syscall", "sysenter", "sysret", "sysexit",
    "hlt", "int", "int1", "int3", "icebp",
    "vmcall", "vmlaunch", "vmresume", "vmxon", "vmxoff",
    "clac", "stac", "clts", "ltr", "lldt",
    "ud0", "ud1", "ud2", "arpl",
    "monitor", "mwait", "rdpmc",
))

OUT_MD = os.path.join(EACDIR, "NATIVE_PRIMITIVES_CATALOG.md")


@dataclass
class PrimHit:
    binary: str
    va: int
    mnem: str
    op_str: str
    raw_bytes: str
    section: str


def _load_pe(binary: str) -> Tuple[bytes, int, List[Tuple[int,int,int,str,bool]]]:
    """Return (raw_file, image_base, [(va_start, va_end, raw_off, name, is_exec)])."""
    path = PE_PATHS[binary]
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=True)
    base = pe.OPTIONAL_HEADER.ImageBase
    IMAGE_SCN_MEM_EXECUTE = 0x20000000
    secs: List[Tuple[int,int,int,str,bool]] = []
    for s in pe.sections:
        va_s = base + s.VirtualAddress
        # Use the LESSER of VirtualSize vs raw size so we don't walk tail-zeros;
        # but we want executable-tagged sections to be swept entirely, including
        # the big unnamed EAC blob at 0x14038d000 (size 0x28b9000).
        size = max(s.Misc_VirtualSize, s.SizeOfRawData)
        va_e = va_s + size
        name = s.Name.rstrip(b"\x00").decode("ascii", "ignore")
        is_exec = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
        secs.append((va_s, va_e, s.PointerToRawData, name, is_exec))
    return raw, base, secs


def enumerate_primitives(binary: str) -> List[PrimHit]:
    raw, base, secs = _load_pe(binary)
    mode = PE_MODE.get(binary, CS_MODE_64)
    md = Cs(CS_ARCH_X86, mode)
    md.detail = False
    hits: List[PrimHit] = []
    for va_s, va_e, raw_off, name, is_exec in secs:
        if not is_exec:
            continue
        if raw_off == 0:
            continue
        # Clip the sweep so we don't read past the file.
        length = min(va_e - va_s, len(raw) - raw_off)
        if length <= 0:
            continue
        data = raw[raw_off:raw_off + length]
        # Linear-sweep every byte position as a potential instruction start.
        # The naive loop is: for offset in range(len(data)), try to decode
        # at offset.  This produces false positives but captures hits that
        # follow non-standard dispatch.  To keep runtime reasonable we
        # use the capstone streaming decode starting at offset 0, which
        # catches aligned decodes, then do a second pass only for the
        # two-byte opcodes 0F 01 (sidt/sgdt/lidt/lgdt/smsw/lmsw/invlpg
        # etc.), 0F 32 (rdmsr), 0F 31 (rdtsc), 0F A2 (cpuid), 0F 01 D0
        # (xgetbv) and 0F 07 (sysret) to reduce misses from the aligned
        # sweep.
        # Primary aligned sweep:
        for i in md.disasm(data, va_s):
            mnem = i.mnemonic.lower()
            if mnem in TARGETED_MNEMS:
                hits.append(PrimHit(
                    binary=binary, va=i.address, mnem=mnem,
                    op_str=i.op_str, raw_bytes=bytes(i.bytes).hex(),
                    section=name,
                ))
        # Secondary needle sweep — anchor on known two-byte prefixes.
        for needle, decoder_hint in (
            (b"\x0f\xa2", "cpuid"),   # exact
            (b"\x0f\x32", "rdmsr"),   # exact
            (b"\x0f\x30", "wrmsr"),
            (b"\x0f\x31", "rdtsc"),
            (b"\x0f\x33", "rdpmc"),
            (b"\x0f\x01\xd0", "xgetbv"),
            (b"\x0f\x01\xf8", "swapgs"),
            (b"\x0f\x05", "syscall"),
            (b"\x0f\x07", "sysret"),
            (b"\x0f\x09", "wbinvd"),
            (b"\x0f\x08", "invd"),
        ):
            start = 0
            while True:
                pos = data.find(needle, start)
                if pos < 0:
                    break
                va_hit = va_s + pos
                # Decode exactly one instruction at that VA to confirm.
                for insn in md.disasm(data[pos:pos+8], va_hit):
                    m = insn.mnemonic.lower()
                    if m in TARGETED_MNEMS:
                        # dedupe against primary sweep
                        if not any(h.va == va_hit and h.mnem == m for h in hits):
                            hits.append(PrimHit(
                                binary=binary, va=va_hit, mnem=m,
                                op_str=insn.op_str, raw_bytes=bytes(insn.bytes).hex(),
                                section=name,
                            ))
                    break
                start = pos + 1
    return hits


# ──────────────────────────────────────────────────────────────────────────────

def parse_dossier_vas() -> Dict[str, Set[int]]:
    """Return {binary: {VA, ...}} of every VA mentioned in the detection
    map + per-category dossiers.  Used to split cataloged hits into
    DOCUMENTED vs UNDOCUMENTED."""
    import glob
    paths = [os.path.join(EACDIR, "EAC_COMPLETE_DETECTION_MAP.md")] + \
             sorted(glob.glob(os.path.join(EACDIR, "DETECTION_*.md")))
    out: Dict[str, Set[int]] = defaultdict(set)
    va_re = re.compile(r"`(0x[0-9a-f]+)`", re.IGNORECASE)
    def _infer(v: int) -> str:
        if 0x140_000_000 <= v <= 0x140_600_000: return "launcher-or-driver"
        if 0x140_600_000 <  v <= 0x143_000_000: return "driver"
        if 0x180_000_000 <= v <= 0x180_fff_fff: return "bdll"
        if 0x182_100_000 <= v <= 0x182_4ff_fff: return "adll"
        if 0x181_000_000 <= v <= 0x181_fff_fff: return "eossdk"
        if 0x400_000     <= v <= 0x4ff_fff:     return "svc"
        return "unknown"
    for p in paths:
        if not os.path.exists(p):
            continue
        txt = open(p, "r", encoding="utf-8").read()
        for m in va_re.finditer(txt):
            try:
                v = int(m.group(1), 16)
            except ValueError:
                continue
            bin_name = _infer(v)
            if bin_name == "launcher-or-driver":
                out["launcher"].add(v)
                out["driver"].add(v)
            else:
                out[bin_name].add(v)
    return out


def emit(all_hits: Dict[str, List[PrimHit]], dossier_vas: Dict[str, Set[int]],
         md_path: str) -> None:
    # Per-(binary, mnem) counts + split documented/undocumented.
    with open(md_path, "w", encoding="utf-8") as fh:
        fh.write("# EAC Native-Primitive Catalog — Full Population\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Capstone linear-sweep + byte-needle secondary pass over every "
                 "executable section of every EAC PE.  For each hardware-sensitive "
                 "mnemonic (CPUID / RDMSR / SIDT / SGDT / RDTSC / XGETBV / IN / OUT / "
                 "SYSCALL / SWAPGS / VMCALL / HLT / UD2 / INVD / WBINVD / etc.), "
                 "every single byte-decoded instance is listed below.\n\n")
        fh.write("Instances are split into:\n\n")
        fh.write("- **DOCUMENTED** — this VA is cited in `EAC_COMPLETE_DETECTION_MAP.md` "
                 "or a `DETECTION_<category>.md` dossier.\n")
        fh.write("- **UNDOCUMENTED** — the dossier didn't name this site.  Each one "
                 "widens the detection surface.\n\n")

        # Global totals per mnemonic.
        total_by_mnem: Dict[str, int] = defaultdict(int)
        doc_by_mnem: Dict[str, int] = defaultdict(int)
        for binary, hits in all_hits.items():
            doc = dossier_vas.get(binary, set())
            for h in hits:
                total_by_mnem[h.mnem] += 1
                if h.va in doc:
                    doc_by_mnem[h.mnem] += 1

        fh.write("## Totals across all binaries\n\n")
        fh.write("| mnemonic | total | documented | undocumented |\n")
        fh.write("|---|---:|---:|---:|\n")
        for m in sorted(total_by_mnem.keys(), key=lambda k: -total_by_mnem[k]):
            t = total_by_mnem[m]
            d = doc_by_mnem[m]
            fh.write(f"| `{m}` | {t} | {d} | {t - d} |\n")
        fh.write(f"| **TOTAL** | **{sum(total_by_mnem.values())}** | **{sum(doc_by_mnem.values())}** | **{sum(total_by_mnem.values()) - sum(doc_by_mnem.values())}** |\n\n")

        # Per-binary / per-mnem breakdown.
        fh.write("## Per-binary matrix\n\n")
        mnems_seen = sorted({h.mnem for hits in all_hits.values() for h in hits})
        fh.write("| binary | " + " | ".join(f"`{m}`" for m in mnems_seen) + " | total |\n")
        fh.write("|---|" + "---:|"*(len(mnems_seen) + 1) + "\n")
        for binary in sorted(all_hits.keys()):
            per_mnem = defaultdict(int)
            for h in all_hits[binary]:
                per_mnem[h.mnem] += 1
            cells = [str(per_mnem[m]) if per_mnem[m] else "·" for m in mnems_seen]
            fh.write(f"| {binary} | " + " | ".join(cells) + f" | **{len(all_hits[binary])}** |\n")
        fh.write("\n")

        # Per-binary full listing.
        for binary in sorted(all_hits.keys()):
            hits = all_hits[binary]
            if not hits:
                continue
            doc_set = dossier_vas.get(binary, set())
            fh.write(f"## {binary} — {len(hits)} hits\n\n")
            # Group by mnemonic within binary.
            by_mnem: Dict[str, List[PrimHit]] = defaultdict(list)
            for h in hits:
                by_mnem[h.mnem].append(h)
            for mnem in sorted(by_mnem.keys()):
                mn_hits = sorted(by_mnem[mnem], key=lambda h: h.va)
                doc_n = sum(1 for h in mn_hits if h.va in doc_set)
                fh.write(f"### `{mnem}` — {len(mn_hits)} sites ({doc_n} documented / {len(mn_hits) - doc_n} undocumented)\n\n")
                fh.write("| VA | section | documented? | raw bytes | disasm |\n")
                fh.write("|---|---|---|---|---|\n")
                for h in mn_hits[:200]:
                    tag = "✓ doc" if h.va in doc_set else "⚠ **UNDOC**"
                    op = h.op_str.replace("|", "\\|")[:80]
                    fh.write(f"| `0x{h.va:x}` | `.{h.section}` | {tag} | `{h.raw_bytes}` | `{mnem} {op}` |\n")
                if len(mn_hits) > 200:
                    fh.write(f"\n_(…+{len(mn_hits)-200} more; truncated for readability)_\n")
                fh.write("\n")


def main(argv: List[str]) -> int:
    t0 = time.time()
    print(f"[primcat] enumerating primitives across {len(PE_PATHS)} PEs...", flush=True)
    all_hits: Dict[str, List[PrimHit]] = {}
    for binary in sorted(PE_PATHS.keys()):
        try:
            hits = enumerate_primitives(binary)
            all_hits[binary] = hits
            print(f"[primcat]   {binary}: {len(hits)} primitive hits", flush=True)
        except Exception as exc:
            print(f"[primcat]   {binary}: FAILED {exc!r}", flush=True)
            all_hits[binary] = []

    print(f"[primcat] parsing dossier VAs for documented-split...", flush=True)
    dossier_vas = parse_dossier_vas()
    for b in sorted(dossier_vas.keys()):
        print(f"[primcat]   {b}: {len(dossier_vas[b])} dossier VAs", flush=True)

    emit(all_hits, dossier_vas, OUT_MD)
    print(f"[primcat] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
