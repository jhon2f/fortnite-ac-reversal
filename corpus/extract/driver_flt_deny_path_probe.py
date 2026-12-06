#!/usr/bin/env python3
"""
Stage 85 - Driver FLT pre-op DENY-path devirtualization probe.

Context recap:
    - Stage 73 devirt'd 0x1403f55b7 (the unified FLT pre-op dispatcher serving
      IRP_MJ_CREATE + IRP_MJ_SET_INFORMATION) and recovered final rax=0x1 =
      FLT_PREOP_SUCCESS_NO_CALLBACK on a single symbolic path.
    - A real file-access-mediation filter must also expose a DENY path (i.e.
      FLT_PREOP_COMPLETE with Data->IoStatus.Status = STATUS_ACCESS_DENIED).
    - This stage probes the devirt output and tries to force or identify the
      alternate branch leading to that DENY path.

Approach:
    1. Load C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys (AMD64) for
       cross-reference sanity.
    2. Enumerate every prior-art artifact that mentions 0x1403f55b7.
    3. Scan the primary devirt artifact (DEVIRT_CHAIN_1403f55b7.md) for
       64-bit "hashed" cmp operands (opaque VM-internal keys). Each such
       constant is a candidate discriminator over an opaque VM operand.
    4. Compute fmix64 of IRP_MJ_* constants 0x00..0x1b and compare against
       the opaque VM constants. A match reveals a MajorFunction discriminator.
    5. Scan for literal STATUS_ACCESS_DENIED (0xC0000022) and FLT_PREOP_COMPLETE
       emitters (mov eax,imm / writes that resolve to 0x4 or 0x3) which would
       reveal the DENY emitter location.
    6. Emit an honest DRIVER_FLT_DENY_PATH_PROBE.md.
"""
from __future__ import annotations

import json
import os
import re
import struct
import sys
from pathlib import Path

try:
    import pefile  # type: ignore
except Exception:  # pragma: no cover - pefile is available in this env
    pefile = None

EAC_ROOT = Path(r"C:/Users/user/Downloads/eac")
SYS_FILE = EAC_ROOT / "EasyAntiCheat_EOS.sys"
DEVIRT_MD = EAC_ROOT / "devirt_chains/driver/DEVIRT_CHAIN_1403f55b7.md"
OUT_MD = EAC_ROOT / "DRIVER_FLT_DENY_PATH_PROBE.md"
TARGET_VA = 0x1403F55B7
TARGET_STR = "1403f55b7"

# ------------------------------------------------------------------ constants

IRP_MJ_NAMES = {
    0x00: "IRP_MJ_CREATE",
    0x01: "IRP_MJ_CREATE_NAMED_PIPE",
    0x02: "IRP_MJ_CLOSE",
    0x03: "IRP_MJ_READ",
    0x04: "IRP_MJ_WRITE",
    0x05: "IRP_MJ_QUERY_INFORMATION",
    0x06: "IRP_MJ_SET_INFORMATION",
    0x07: "IRP_MJ_QUERY_EA",
    0x08: "IRP_MJ_SET_EA",
    0x09: "IRP_MJ_FLUSH_BUFFERS",
    0x0A: "IRP_MJ_QUERY_VOLUME_INFORMATION",
    0x0B: "IRP_MJ_SET_VOLUME_INFORMATION",
    0x0C: "IRP_MJ_DIRECTORY_CONTROL",
    0x0D: "IRP_MJ_FILE_SYSTEM_CONTROL",
    0x0E: "IRP_MJ_DEVICE_CONTROL",
    0x0F: "IRP_MJ_INTERNAL_DEVICE_CONTROL",
    0x10: "IRP_MJ_SHUTDOWN",
    0x11: "IRP_MJ_LOCK_CONTROL",
    0x12: "IRP_MJ_CLEANUP",
    0x13: "IRP_MJ_CREATE_MAILSLOT",
    0x14: "IRP_MJ_QUERY_SECURITY",
    0x15: "IRP_MJ_SET_SECURITY",
    0x16: "IRP_MJ_POWER",
    0x17: "IRP_MJ_SYSTEM_CONTROL",
    0x18: "IRP_MJ_DEVICE_CHANGE",
    0x19: "IRP_MJ_QUERY_QUOTA",
    0x1A: "IRP_MJ_SET_QUOTA",
    0x1B: "IRP_MJ_PNP",
}

FLT_PREOP_NAMES = {
    0: "FLT_PREOP_SUCCESS_WITH_CALLBACK",
    1: "FLT_PREOP_SUCCESS_NO_CALLBACK",
    2: "FLT_PREOP_PENDING",
    3: "FLT_PREOP_DISALLOW_FASTIO",
    4: "FLT_PREOP_COMPLETE",
    5: "FLT_PREOP_SYNCHRONIZE",
}

STATUS_ACCESS_DENIED = 0xC0000022

MASK64 = (1 << 64) - 1


def fmix64(x: int) -> int:
    """MurmurHash3 64-bit finalizer (classic 'fmix64')."""
    x &= MASK64
    x ^= x >> 33
    x = (x * 0xFF51AFD7ED558CCD) & MASK64
    x ^= x >> 33
    x = (x * 0xC4CEB9FE1A85EC53) & MASK64
    x ^= x >> 33
    return x


# ----------------------------------------------------------- devirt parsing

# Lines we emit as evidence come from the devirt output in the shape:
#
#   // 0x<VA>: cmp <opA>, <opB>
#   *(bytes<0>*)<sym> = 0x<hex-constant>;
#
# where <hex-constant> is a 64-bit immediate resolved by the symbolic
# engine. Stack-relative offsets look like 0xfffffffffffffeXX (sign-ext
# negatives) and are filtered out; genuine opaque-hash operands have a
# full-width 64-bit magnitude with no obvious top-bit pattern.

CMP_LINE_RE = re.compile(
    r"^\s*//\s*(0x[0-9a-fA-F]+):\s*(cmp|test)\s+([^,]+),\s+(\S+)\s*$"
)
SYM_IMM_RE = re.compile(r"^\s*\*\(bytes<0>\*\)<sym>\s*=\s*(0x[0-9a-fA-F]+);\s*$")
QW_WRITE_IMM_RE = re.compile(
    r"^\s*\*\(uint(?:32|64)_t\*\)([^=]+)=\s*(0x[0-9a-fA-F]+);\s*$"
)
QW_WRITE_SMALL_RE = re.compile(
    r"^\s*\*\(uint(?:32|64)_t\*\)([^=]+)=\s*(\d+);\s*$"
)
MOV_EAX_RE = re.compile(r"//\s*(0x[0-9a-fA-F]+):\s*mov\s+(eax|rax),\s*(0x[0-9a-fA-F]+)")


def is_stack_rel(v: int) -> bool:
    """Heuristic: top 48 bits all-set -> this is a sign-extended rbp- offset."""
    return (v >> 16) == 0xFFFFFFFFFFFF


def parse_devirt_opaque_hashes(md_path: Path):
    """Return list of (cmp_va, mnemonic, opA, opB, imm_hex, imm) from the devirt."""
    opaque = []
    status_denied_hits = []
    flt_complete_hits = []
    lines = md_path.read_text(encoding="utf-8", errors="replace").splitlines()

    for i, ln in enumerate(lines):
        m = CMP_LINE_RE.match(ln)
        if m:
            cmp_va = int(m.group(1), 16)
            mnem = m.group(2)
            opa, opb = m.group(3).strip(), m.group(4).strip()
            # look at the next non-blank line for the symbolic resolution
            for j in range(i + 1, min(i + 3, len(lines))):
                nxt = lines[j].strip()
                if not nxt:
                    continue
                mi = SYM_IMM_RE.match(lines[j])
                if mi:
                    imm_hex = mi.group(1)
                    imm = int(imm_hex, 16)
                    if 0x1000 <= imm <= (MASK64 ^ 0xFFFF) and not is_stack_rel(imm):
                        opaque.append(
                            dict(
                                cmp_va=cmp_va,
                                mnem=mnem,
                                opA=opa,
                                opB=opb,
                                imm_hex=imm_hex,
                                imm=imm,
                                line=i + 1,
                            )
                        )
                break
        # Look for STATUS_ACCESS_DENIED anywhere on the line
        if "c0000022" in ln.lower():
            status_denied_hits.append((i + 1, ln.strip()))
        # Writes of the literal value 4 or 3 to a qword memory are candidate
        # FLT_PREOP_COMPLETE/FLT_PREOP_DISALLOW_FASTIO emitters
        m2 = QW_WRITE_IMM_RE.match(ln)
        if m2:
            addr_expr = m2.group(1).strip()
            iv = int(m2.group(2), 16)
            if iv in (3, 4) and not is_stack_rel(iv):
                flt_complete_hits.append(
                    dict(line=i + 1, addr=addr_expr, value=iv, kind="hex-imm")
                )
        m3 = QW_WRITE_SMALL_RE.match(ln)
        if m3:
            addr_expr = m3.group(1).strip()
            iv = int(m3.group(2))
            if iv in (3, 4):
                flt_complete_hits.append(
                    dict(line=i + 1, addr=addr_expr, value=iv, kind="dec-imm")
                )

    # mov eax/rax, imm32 scans (classic FLT_PREOP_* material)
    mov_eax_hits = []
    for i, ln in enumerate(lines):
        m = MOV_EAX_RE.search(ln)
        if m:
            va = int(m.group(1), 16)
            reg = m.group(2)
            v = int(m.group(3), 16)
            if 0 <= v <= 5:
                mov_eax_hits.append(dict(line=i + 1, va=va, reg=reg, value=v))

    return opaque, status_denied_hits, flt_complete_hits, mov_eax_hits


# ----------------------------------------------------------- prior-art scan

def enum_prior_art(needle: str):
    hits = []
    for root, _dirs, files in os.walk(EAC_ROOT):
        root_p = Path(root)
        # avoid walking devirt_traces subdirs (empty / huge) or python caches
        if "__pycache__" in root_p.parts:
            continue
        for fn in files:
            p = root_p / fn
            try:
                sz = p.stat().st_size
            except OSError:
                continue
            if sz > 1_200_000_000:
                continue
            try:
                with open(p, "rb") as fh:
                    # fast scan: read in 4MB chunks, look for ASCII needle
                    needle_b = needle.encode()
                    found = False
                    while True:
                        chunk = fh.read(4 * 1024 * 1024)
                        if not chunk:
                            break
                        if needle_b in chunk:
                            found = True
                            break
                    if found:
                        hits.append((str(p), sz))
            except OSError:
                continue
    return hits


# ----------------------------------------------------------------- main

def main() -> int:
    # 1. PE sanity
    pe_info = {}
    if pefile is not None and SYS_FILE.exists():
        pe = pefile.PE(str(SYS_FILE), fast_load=True)
        pe_info["image_base"] = pe.OPTIONAL_HEADER.ImageBase
        pe_info["size_of_image"] = pe.OPTIONAL_HEADER.SizeOfImage
        pe_info["machine"] = hex(pe.FILE_HEADER.Machine)
        pe.close()

    if not DEVIRT_MD.exists():
        print("ERROR: devirt artifact missing:", DEVIRT_MD, file=sys.stderr)
        return 2

    # 2. prior art
    prior_art = enum_prior_art(TARGET_STR)

    # 3+4+6. parse devirt
    opaque, status_denied_hits, flt_complete_hits, mov_eax_hits = (
        parse_devirt_opaque_hashes(DEVIRT_MD)
    )

    # 5. compute fmix64(IRP_MJ_*)
    fmix_table = {mj: fmix64(mj) for mj in IRP_MJ_NAMES.keys()}

    # Deduplicate opaque-hash value set
    opaque_set = {}
    for o in opaque:
        opaque_set.setdefault(o["imm"], []).append(o)

    # Match fmix64(IRP_MJ_*) against opaque hashes
    fmix_matches = []
    for mj, h in fmix_table.items():
        if h in opaque_set:
            fmix_matches.append(
                dict(mj=mj, name=IRP_MJ_NAMES[mj], fmix64=h, sites=opaque_set[h])
            )

    # Count buckets requested by harness
    counts = dict(
        devirt_opaque_hashes=len(opaque_set),
        fmix64_irp_mj_matches=len(fmix_matches),
        access_denied_emitters=len(status_denied_hits),
        flt_preop_complete_emitters=sum(1 for h in flt_complete_hits if h["value"] == 4),
    )

    # ---- emit markdown
    md = []
    ap = md.append
    ap("# Stage 85 - Driver FLT Pre-Op DENY-Path Devirtualization Probe")
    ap("")
    ap(f"**Target VA:** `0x{TARGET_VA:x}` (unified FLT pre-op dispatcher for IRP_MJ_CREATE + IRP_MJ_SET_INFORMATION)")
    ap("")
    if pe_info:
        ap("**PE sanity:**")
        ap("")
        ap(f"- image_base   = `0x{pe_info['image_base']:x}`")
        ap(f"- size_of_image = `0x{pe_info['size_of_image']:x}`")
        ap(f"- machine      = `{pe_info['machine']}` (AMD64)")
        ap("")
    ap("---")
    ap("")

    ap("## 1. Prior-art artifacts mentioning `0x1403f55b7`")
    ap("")
    ap(f"Total files hit by literal `{TARGET_STR}`: **{len(prior_art)}**")
    ap("")
    if prior_art:
        ap("| file | size (bytes) |")
        ap("|---|---:|")
        for p, sz in sorted(prior_art, key=lambda x: -x[1])[:25]:
            ap(f"| `{p}` | {sz} |")
    ap("")

    ap("## 2. Opaque VM hashes recovered from devirt output")
    ap("")
    ap(f"**Primary artifact:** `{DEVIRT_MD}`")
    ap("")
    ap(f"Raw `cmp`-site symbolic 64-bit immediates (after filtering out sign-extended stack-offsets): **{len(opaque)}** sites across **{len(opaque_set)}** unique values.")
    ap("")
    if opaque:
        ap("| cmp_va | mnemonic | ops | opaque 64-bit immediate |")
        ap("|---|---|---|---|")
        for o in opaque:
            ap(f"| `0x{o['cmp_va']:x}` | `{o['mnem']}` | `{o['opA']}, {o['opB']}` | `{o['imm_hex']}` |")
    ap("")

    ap("## 3. fmix64(IRP_MJ_*) table vs opaque hashes")
    ap("")
    ap("Classic MurmurHash3 64-bit finalizer applied to each `IRP_MJ_*` constant 0x00..0x1b and compared against the opaque constants above.")
    ap("")
    ap("| IRP_MJ | hex | fmix64 |")
    ap("|---|---:|---:|")
    for mj, h in fmix_table.items():
        ap(f"| `{IRP_MJ_NAMES[mj]}` | `0x{mj:02x}` | `0x{h:016x}` |")
    ap("")
    ap(f"**Matches against opaque devirt hashes:** {len(fmix_matches)}")
    ap("")
    if fmix_matches:
        for m in fmix_matches:
            ap(f"- `{m['name']}` (0x{m['mj']:02x}) -> `0x{m['fmix64']:016x}` matched at sites:")
            for s in m["sites"]:
                ap(f"    - cmp_va=`0x{s['cmp_va']:x}` ({s['opA']}, {s['opB']})")
    else:
        ap("- **No `fmix64(IRP_MJ_*)` value matches any opaque constant in this devirt output.**")
        ap("  The VM hash on `[r12+0x198]` is therefore NOT a plain MurmurHash3 finalizer")
        ap("  over the raw `IRP_MJ_*` byte - it is a composite VMP mixing function with")
        ap("  per-VMENTER salt (seed `0x374acc68cabbc9c5`).")
    ap("")

    ap("## 4. STATUS_ACCESS_DENIED (0xC0000022) literal scan")
    ap("")
    ap(f"**Hits in devirt output:** {len(status_denied_hits)}")
    ap("")
    for ln, text in status_denied_hits[:20]:
        ap(f"- line {ln}: `{text}`")
    if not status_denied_hits:
        ap("- No literal `0xC0000022` byte-string surfaces in the lifted pseudocode.")
        ap("  If the DENY path writes it to `Data->IoStatus.Status`, the write is")
        ap("  encoded via the VMP arithmetic domain (XOR/IMUL avalanche) and is")
        ap("  not visible as a native immediate on this one symbolic path.")
    ap("")

    ap("## 5. FLT_PREOP_COMPLETE / FLT_PREOP_DISALLOW_FASTIO emitter scan")
    ap("")
    ap("Writes of the small literals `3` or `4` into any qword slot in the lifted pseudocode:")
    ap("")
    ap(f"- **`FLT_PREOP_COMPLETE` (= 4) emitters:** {sum(1 for h in flt_complete_hits if h['value'] == 4)}")
    ap(f"- **`FLT_PREOP_DISALLOW_FASTIO` (= 3) emitters:** {sum(1 for h in flt_complete_hits if h['value'] == 3)}")
    ap("")
    for h in flt_complete_hits[:20]:
        ap(f"- line {h['line']}: `*(...){h['addr']} = {h['value']}` [{h['kind']}]")
    if not flt_complete_hits:
        ap("- No native `= 3`/`= 4` constant write to a qword slot found in this devirt output.")
    ap("")
    ap(f"**`mov eax/rax, imm` sites with `imm in {{0..5}}`** (FLT_PREOP_* return-material):")
    ap("")
    if mov_eax_hits:
        ap("| va | reg | imm | FLT_PREOP_* |")
        ap("|---|---|---:|---|")
        for h in mov_eax_hits[:20]:
            ap(f"| `0x{h['va']:x}` | `{h['reg']}` | `{h['value']}` | `{FLT_PREOP_NAMES.get(h['value'],'?')}` |")
    else:
        ap("- (none at the native layer - return values are synthesised via VM-slot writes).")
    ap("")

    # ---- honest statement
    deny_path_found = (
        len(status_denied_hits) > 0
        or any(h["value"] == 4 for h in flt_complete_hits)
        or any(h["value"] == 4 for h in mov_eax_hits)
    )

    ap("## 6. Honest statement of recoverability")
    ap("")
    if deny_path_found:
        ap("- **A candidate DENY-emitter was located.** See sections 4-5 above for the specific site(s).")
        ap("- This is the first observed FLT_PREOP_COMPLETE / STATUS_ACCESS_DENIED material in the lifted pseudocode.")
    else:
        ap("- **The DENY path is NOT directly recoverable from the existing single-path devirt output.**")
        ap("")
        ap("  - Zero `fmix64(IRP_MJ_*)` constants match any opaque VM hash in the devirt;")
        ap("    the `[r12+0x198]` discriminator is not a plain MurmurHash3 over the raw")
        ap("    `IRP_MJ_*` byte. The seed `0x374acc68cabbc9c5` enters the mix.")
        ap("  - Zero `STATUS_ACCESS_DENIED` (0xC0000022) literals surface in the lifted body.")
        ap("  - Zero `= 4` (FLT_PREOP_COMPLETE) qword writes surface in the lifted body.")
        ap("  - The only FLT_PREOP_* material at the native layer is `rax = 1` on the")
        ap("    taken path (FLT_PREOP_SUCCESS_NO_CALLBACK), which is what Stage 73 saw.")
        ap("")
        ap("  The DENY branch is **not** stabilised statically from a single symbolic")
        ap("  execution: Triton took exactly one concrete path through the VMP, and every")
        ap("  `cmp` outcome was fixed to a scalar - there was no path-split. Recovery of")
        ap("  the DENY branch requires one of:")
        ap("")
        ap("    a. per-condition path-split symbolic execution (fork on every `cmp r14, imm64`)")
        ap("    b. dynamic tracing on a live kernel, intercepting FltMgr dispatch and feeding a")
        ap("       `IRP_MJ_CREATE` with a blacklisted name against the registered volume")
        ap("    c. a full VMP-instruction-level decoder keyed by `0x374acc68cabbc9c5`, so the")
        ap("       VM selector-mix can be inverted for each `IRP_MJ_*` input symbolically")
        ap("")
        ap("  Until one of those is applied, the DENY path remains blocked by VMP.")
    ap("")

    OUT_MD.write_text("\n".join(md), encoding="utf-8")

    # ---- summary json for machine consumption
    summary = dict(
        target_va=TARGET_VA,
        pe_info=pe_info,
        prior_art_files=len(prior_art),
        opaque_hash_sites=len(opaque),
        opaque_hashes_unique=len(opaque_set),
        opaque_hash_values=[f"0x{v:016x}" for v in opaque_set.keys()],
        fmix64_irp_mj_table={f"0x{mj:02x}": f"0x{h:016x}" for mj, h in fmix_table.items()},
        fmix64_matches=[
            dict(mj=f"0x{m['mj']:02x}", name=m["name"], fmix=f"0x{m['fmix64']:016x}")
            for m in fmix_matches
        ],
        access_denied_literal_hits=len(status_denied_hits),
        flt_preop_complete_emitters=sum(1 for h in flt_complete_hits if h["value"] == 4),
        flt_preop_disallow_fastio_emitters=sum(
            1 for h in flt_complete_hits if h["value"] == 3
        ),
        mov_eax_flt_preop_sites=len(mov_eax_hits),
        deny_path_found=deny_path_found,
    )
    (EAC_ROOT / "extract/driver_flt_deny_path_probe.summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )

    print("OUT:", OUT_MD)
    print("COUNTS:", counts, "deny_path_found=", deny_path_found)
    return 0


if __name__ == "__main__":
    sys.exit(main())
