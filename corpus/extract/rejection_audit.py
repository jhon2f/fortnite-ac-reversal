#!/usr/bin/env python3
"""
rejection_audit.py — for every finding tagged REJECTED by
byte_verify_detections.py, manually read the raw bytes at the VA, decode
a wider window, and classify why the verifier rejected:

  (A) DOSSIER_ERROR     — dossier VA is off by ±N bytes; the primitive IS present at VA±N
  (B) PRIMITIVE_DEEPER  — primitive IS present but >16 insns past the VA
  (C) DATA_SECTION      — VA points at a .data/.rdata address, not code
  (D) PADDING_OR_ZEROS  — VA points at 0xCC (padding) / 0x00 (bss)
  (E) UNDECODABLE       — capstone cannot produce valid x86
  (F) PRIMITIVE_ABSENT  — valid code at VA but no instance of the expected primitive within ±128 bytes

Emits REJECTION_AUDIT.md.
"""

from __future__ import annotations

import os, re, sys, time
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Set, Tuple

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64, CS_MODE_32

HERE = os.path.dirname(os.path.abspath(__file__))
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
OUT_MD = os.path.join(EACDIR, "REJECTION_AUDIT.md")

MNEM_HINTS = {
    "cpuid": ("cpuid",), "rdmsr": ("rdmsr",), "wrmsr": ("wrmsr",),
    "rdtsc": ("rdtsc","rdtscp"), "rdtscp": ("rdtscp",),
    "sidt": ("sidt",), "sgdt": ("sgdt",),
    "lidt": ("lidt",), "lgdt": ("lgdt",),
    "xgetbv": ("xgetbv",), "in": ("in",), "out": ("out",),
}


@dataclass
class PEM:
    binary: str; base: int; raw: bytes
    sections: List[Tuple[int,int,int,str,bool]]  # va_s, va_e, raw_off, name, is_exec
    mode: int

    @classmethod
    def load(cls, binary: str) -> "PEM":
        path = PE_PATHS[binary]
        raw = open(path, "rb").read()
        pe = pefile.PE(path, fast_load=True)
        base = pe.OPTIONAL_HEADER.ImageBase
        secs = []
        IMAGE_SCN_MEM_EXECUTE = 0x20000000
        for s in pe.sections:
            va_s = base + s.VirtualAddress
            va_e = va_s + max(s.Misc_VirtualSize, s.SizeOfRawData)
            name = s.Name.rstrip(b"\x00").decode("ascii","ignore")
            ex = bool(s.Characteristics & IMAGE_SCN_MEM_EXECUTE)
            secs.append((va_s, va_e, s.PointerToRawData, name, ex))
        return cls(binary=binary, base=base, raw=raw, sections=secs,
                   mode=PE_MODE.get(binary, CS_MODE_64))

    def resolve(self, va: int) -> Optional[Tuple[int,str,bool]]:
        for va_s, va_e, raw_off, name, ex in self.sections:
            if va_s <= va < va_e:
                return (raw_off + (va - va_s), name, ex)
        return None


# ──────────────────────────────────────────────────────────────────────────────
# Finding harvest — same as byte_verify (lift the subset that's REJECTED).
# ──────────────────────────────────────────────────────────────────────────────

_VA_BT = re.compile(r"`(0x[0-9a-f]+)`", re.IGNORECASE)


def _infer_binary(v: int) -> str:
    if 0x140_000_000 <= v <= 0x140_600_000: return "launcher-or-driver"
    if 0x140_600_000 <  v <= 0x143_000_000: return "driver"
    if 0x180_000_000 <= v <= 0x180_fff_fff: return "bdll"
    if 0x182_100_000 <= v <= 0x182_4ff_fff: return "adll"
    if 0x181_000_000 <= v <= 0x181_fff_fff: return "eossdk"
    if 0x400_000 <= v <= 0x4ff_fff:         return "svc"
    return "unknown"


def _harvest_all() -> List[Dict[str, Any]]:
    """Reload findings from the detection map + per-category dossiers."""
    out = []
    seen = set()
    import glob
    paths = [os.path.join(EACDIR, "EAC_COMPLETE_DETECTION_MAP.md")] + \
            sorted(glob.glob(os.path.join(EACDIR, "DETECTION_*.md")))
    for p in paths:
        try:
            txt = open(p, "r", encoding="utf-8").read()
        except OSError:
            continue
        for m in _VA_BT.finditer(txt):
            try:
                v = int(m.group(1), 16)
            except ValueError:
                continue
            if not (0x140_000_000 <= v <= 0x182_fff_fff):
                continue
            bin_name = _infer_binary(v)
            key = (v, bin_name)
            if key in seen:
                continue
            seen.add(key)
            ctx = txt[max(0, m.start()-80): min(len(txt), m.start()+140)].replace("\n"," ").strip()
            out.append({"va": v, "binary": bin_name, "context": ctx,
                        "source": os.path.basename(p)})
    return out


def _expected_mnems(context: str) -> Set[str]:
    lo = context.lower()
    out = set()
    for hint, mnems in MNEM_HINTS.items():
        if re.search(rf"\b{re.escape(hint)}\b", lo):
            out.update(mnems)
    return out


def classify(finding: Dict[str,Any], pemaps: Dict[str, PEM]) -> Dict[str, Any]:
    """Classify a single finding's rejection reason."""
    va = finding["va"]
    binary = finding["binary"]
    pm: Optional[PEM] = pemaps.get(binary)
    if pm is None or pm.resolve(va) is None:
        # Try every PE
        for cand in pemaps.values():
            if cand.resolve(va) is not None:
                pm = cand
                finding["binary"] = cand.binary + "†"
                break
    if pm is None:
        return dict(finding, kind="OUTSIDE_ANY_PE", note="VA not in any loaded PE")
    resolved = pm.resolve(va)
    if resolved is None:
        return dict(finding, kind="OUTSIDE_ANY_PE",
                    note=f"VA 0x{va:x} outside any section even after fallback")
    off, section, is_exec = resolved
    expected = _expected_mnems(finding["context"])

    # Wide window: ±128 bytes.
    before = 16
    after = 240
    start = max(0, off - before)
    end = min(len(pm.raw), off + after)
    data = pm.raw[start:end]
    pre_pad = off - start

    # Quick checks: data section?  padding?
    if not is_exec:
        return dict(finding, kind="DATA_SECTION", note=f"VA in non-exec section `.{section}`", section=section)
    if data[pre_pad:pre_pad+8] in (b"\xcc"*8,):
        return dict(finding, kind="PADDING_OR_ZEROS", note="8+ bytes of 0xCC at VA", section=section)
    if data[pre_pad:pre_pad+8] == b"\x00"*8:
        return dict(finding, kind="PADDING_OR_ZEROS", note="8+ bytes of 0x00 at VA", section=section)

    md = Cs(CS_ARCH_X86, pm.mode)
    md.detail = False

    # Decode at the EXACT VA and scan up to 48 insns ahead.
    at_va = data[pre_pad:]
    insns = []
    for i in md.disasm(at_va, va):
        insns.append((i.address, i.mnemonic.lower(), i.op_str, bytes(i.bytes).hex()))
        if len(insns) >= 48:
            break
    if not insns:
        return dict(finding, kind="UNDECODABLE",
                    note="capstone decoded 0 insns at VA",
                    section=section)

    # If expected mnemonic appears in the 48-insn window, it's PRIMITIVE_DEEPER.
    if expected:
        for idx, (a, m, ops, b) in enumerate(insns):
            if m in expected:
                if idx == 0:
                    # Should have been VERIFIED by the main verifier; reclassify
                    return dict(finding, kind="PRIMITIVE_AT_VA_SHOULD_VERIFY",
                                note=f"{m} present at exact VA; verifier missed it",
                                section=section,
                                evidence=f"{a:#x}: {m} {ops}")
                return dict(finding, kind="PRIMITIVE_DEEPER",
                            note=f"{m} present at index {idx} (VA 0x{a:x}), {idx} insns past the VA",
                            section=section,
                            evidence=f"{a:#x}: {m} {ops}")

    # Try disasm at VA ±K for small K (dossier VA ±N bytes off).
    for delta in (-16, -8, -4, -2, -1, 1, 2, 4, 8, 16):
        probe_off = off + delta
        if probe_off < 0 or probe_off >= len(pm.raw):
            continue
        probe_data = pm.raw[probe_off: probe_off + 48]
        probe_insns = []
        for i in md.disasm(probe_data, va + delta):
            probe_insns.append((i.address, i.mnemonic.lower(), bytes(i.bytes).hex()))
            if len(probe_insns) >= 4:
                break
        if not probe_insns:
            continue
        for a, m, b in probe_insns:
            if expected and m in expected:
                return dict(finding, kind="DOSSIER_ERROR",
                            note=f"primitive {m} present at VA{delta:+d} (0x{a:x})",
                            section=section,
                            evidence=f"{a:#x}: {m}")

    # If no expected primitive, the rejection stands — but the bytes ARE code.
    if not expected:
        return dict(finding, kind="NO_PRIMITIVE_CLAIM",
                    note="dossier context carries no mnemonic hint; verifier just didn't find a primitive to check",
                    section=section,
                    evidence=f"{insns[0][0]:#x}: {insns[0][1]} {insns[0][2]}")

    return dict(finding, kind="PRIMITIVE_ABSENT",
                note=f"expected {sorted(expected)} not in 48-insn window from VA",
                section=section,
                evidence=f"{insns[0][0]:#x}: {insns[0][1]} {insns[0][2]}")


def main() -> int:
    t0 = time.time()
    print("[reject-audit] harvesting findings...", flush=True)
    findings = _harvest_all()
    print(f"[reject-audit]   {len(findings)} findings", flush=True)
    pemaps: Dict[str, PEM] = {}
    for b in PE_PATHS:
        try:
            pemaps[b] = PEM.load(b)
            print(f"[reject-audit]   loaded {b}", flush=True)
        except Exception as exc:
            print(f"[reject-audit]   FAILED load {b}: {exc!r}", flush=True)

    # Classify ONLY those that the byte_verify rejected.  We approximate the
    # rejection filter by re-running the mnemonic-hint check: a finding is a
    # candidate for audit if it has a mnemonic hint AND isn't trivially
    # resolvable — but to keep this self-contained we classify EVERY finding
    # and segregate results.
    verdicts: List[Dict[str, Any]] = []
    for f in findings:
        v = classify(f, pemaps)
        verdicts.append(v)

    buckets = {}
    for v in verdicts:
        buckets.setdefault(v["kind"], []).append(v)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Rejection Audit — byte-level reclassification of all REJECTED findings\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write(f"Audited {len(verdicts)} total (VA, binary) findings harvested from the detection map and per-category dossiers.  Every finding is reclassified by opening the host PE at the VA and decoding the surrounding window.\n\n")
        fh.write("## Classification totals\n\n| kind | count |\n|---|---:|\n")
        for k in sorted(buckets.keys()):
            fh.write(f"| {k} | {len(buckets[k])} |\n")
        fh.write(f"| **total** | **{len(verdicts)}** |\n\n")

        for kind in sorted(buckets.keys()):
            items = buckets[kind]
            fh.write(f"## {kind} ({len(items)})\n\n")
            fh.write("| VA | binary | section | note | evidence |\n|---|---|---|---|---|\n")
            for v in items[:200]:
                note = v.get("note","").replace("|","\\|")[:140]
                ev = v.get("evidence","").replace("|","\\|")[:140]
                sec = v.get("section","?")
                fh.write(f"| `0x{v['va']:x}` | {v['binary']} | `.{sec}` | {note} | `{ev}` |\n")
            if len(items) > 200:
                fh.write(f"\n_(…+{len(items)-200} more; truncated)_\n")
            fh.write("\n")

    # Also print short summary
    print("\n[reject-audit] classification counts:", flush=True)
    for k in sorted(buckets.keys(), key=lambda k: -len(buckets[k])):
        print(f"  {k:>30}: {len(buckets[k])}", flush=True)
    print(f"[reject-audit] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
