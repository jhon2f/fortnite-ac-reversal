#!/usr/bin/env python3
"""
Stage 2: detection -> event cross-reference.

Reads every DETECTION_*.md dossier in C:/Users/user/Downloads/eac, extracts
every (category_name, VA, primitive_description) row, classifies which PE each
VA belongs to by ImageBase range (with context-hint disambiguation for the
140000000 / 180000000 collisions), and cross-references svc.exe VAs against
the 5 known event-producer sites and the 24 AntiCheat.* event-string .rdata
range.

Emits:  C:/Users/user/Downloads/eac/DETECTION_CATEGORY_TO_EVENT.md
"""

from __future__ import annotations

import glob
import os
import re
from collections import defaultdict
from typing import Dict, List, Optional, Tuple

EAC_ROOT   = r"C:/Users/user/Downloads/eac"
OUT_PATH   = os.path.join(EAC_ROOT, "DETECTION_CATEGORY_TO_EVENT.md")

# -----------------------------------------------------------------------------
# PE image-base ranges  (ImageBase, SizeOfImage approximation)
# -----------------------------------------------------------------------------
# driver   EasyAntiCheat_EOS.sys            0x140000000  ~46.5 MB
# bdll     EasyAntiCheat_EOS.dll            0x180000000  ~24.7 MB  (23128064 B)
# adll     EasyAntiCheat.packed (1).dll     0x180000000  overlaps bdll
# svc      EasyAntiCheat_EOS.exe            0x00400000   ~1   MB
# launcher FortniteClient-...EAC_EOS.exe    0x140000000  ~5.2 MB
# eossdk   EOSSDK-Win64-Shipping.dll        0x180000000  ~47.8 MB
#
# driver and launcher collide (both base 0x140000000).  Resolve with context.
# bdll / adll / eossdk all collide (base 0x180000000).  Resolve with context.
# -----------------------------------------------------------------------------
IMG_RANGES: Dict[str, Tuple[int, int]] = {
    "driver"  : (0x140000000, 0x140000000 + 46 * 1024 * 1024 + 512 * 1024),   # 46.5 MB
    "bdll"    : (0x180000000, 0x180000000 + 24 * 1024 * 1024 + 768 * 1024),   # 24.75 MB
    "adll"    : (0x180000000, 0x180000000 + 24 * 1024 * 1024 + 768 * 1024),
    "launcher": (0x140000000, 0x140000000 + 5  * 1024 * 1024 + 256 * 1024),   #  5.25 MB
    "svc"     : (0x00400000, 0x00500000),
    "eossdk"  : (0x180000000, 0x180000000 + 47 * 1024 * 1024 + 1024 * 1024),  # 48 MB
}

# -----------------------------------------------------------------------------
# svc.exe known event-producer VAs (Stage 1 output)
# -----------------------------------------------------------------------------
SVC_EVENT_PRODUCERS: Dict[int, str] = {
    0x0042b650: "vtable writer",
    0x00425570: "dispatcher wrapper fn",
    0x00413440: "dispatcher fn (per-event movups emitter)",
    0x004267a8: "dispatcher caller (inside wrapper)",
    0x0042b770: "wrapper caller (public entry)",
}

# svc.exe .rdata range holding the 24 AntiCheat.* event-name strings.
SVC_EVENT_STRING_LO = 0x4b0a31
SVC_EVENT_STRING_HI = 0x4b0cfe
PROX_THRESHOLD      = 0x2000

# Stage 1b 14-case table (case_id -> event short name).
# Used only to annotate the proximity hits; not required to run.
CASE_ID_TO_EVENT: Dict[int, str] = {
    11: "TestValue",
    12: "BugcheckDetailed",
    5 : "AbnormalShutdown",
    6 : "SandboxInfo",
    17: "BadOSVersion",
    18: "ValidateError",
    2 : "GameTrust",
    3 : "Bugcheck",
    14: "GameException",
    15: "NetworkProtocol",
    20: "ServiceUpdateFailed",
    21: "DriverInitTime",
    8 : "IntegrityViolation",
    9 : "SandboxInfo",
    10: "SandboxEventInfoFile",
}

# -----------------------------------------------------------------------------
# Regexes
# -----------------------------------------------------------------------------
VA_RE        = re.compile(r"0x[0-9a-fA-F]{5,10}")
H2_RE        = re.compile(r"^#{1,4}\s+(.+?)\s*$")
TABLE_RE     = re.compile(r"^\s*\|")
HR_RE        = re.compile(r"^\s*\|\s*[-: ]+\s*(\|\s*[-: ]+\s*)+\|?\s*$")
# Context hints: binary nickname in text
BIN_HINT_RE  = re.compile(
    r"\b(driver|bdll|adll|svc(?:_inst)?|launcher|eossdk|b\.dll|a\.dll)\b",
    re.IGNORECASE,
)
BIN_HINT_MAP = {
    "driver": "driver", "bdll": "bdll", "b.dll": "bdll",
    "adll": "adll",   "a.dll": "adll",
    "svc": "svc", "svc_inst": "svc",
    "launcher": "launcher", "eossdk": "eossdk",
}

# -----------------------------------------------------------------------------
def classify_va(va: int, hint: Optional[str]) -> Optional[str]:
    """Return canonical binary name for VA, using range + context hint."""
    candidates = [name for name, (lo, hi) in IMG_RANGES.items() if lo <= va < hi]
    if not candidates:
        return None
    if len(candidates) == 1:
        return candidates[0]
    # Collisions: driver/launcher share 0x140... ; bdll/adll/eossdk share 0x180...
    if hint and hint in candidates:
        return hint
    # Range-based secondary: launcher is only the first 5.25 MB of 0x140...,
    # so if VA > launcher hi and candidate includes driver, pick driver.
    if "launcher" in candidates and "driver" in candidates:
        if va >= IMG_RANGES["launcher"][1]:
            return "driver"
        # Ambiguous low; prefer hint, else driver (driver is 9x larger and
        # the majority of 0x140... VAs cited in the detection dossiers are
        # driver VAs).
        return hint or "driver"
    # 0x180... collision: no size-based disambiguator (bdll/adll overlap
    # nearly exactly).  Prefer hint; else leave ambiguous as "bdll|adll".
    if hint:
        return hint
    return "|".join(sorted(candidates))


def nearest_producer(va: int) -> Tuple[int, int, str]:
    best_va = min(SVC_EVENT_PRODUCERS, key=lambda p: abs(p - va))
    dist    = abs(best_va - va)
    return best_va, dist, SVC_EVENT_PRODUCERS[best_va]


def candidate_event_for_svc_va(va: int, dist: int) -> str:
    """Rough candidate-event label for a svc detection VA.

    If the VA lives inside the dispatcher fn (0x413440) proper, we can resolve
    exactly which case-table arm it falls under by comparing against the
    Stage-1b case-table addresses.  Otherwise we only know which producer-path
    is nearest, which is lossy by design (the hashed-id -> event-name table
    lives inside svc's IOCTL receive dispatcher that Stage 1 has not yet
    fully carved).
    """
    # Dispatcher per-case first-producer-site table from Stage 1b.
    case_first_site = {
        11: 0x004136ea, 12: 0x00413664, 5 : 0x00413779, 6 : 0x00413751,
        17: 0x00413701, 18: 0x00413683, 2 : 0x0041364d, 3 : 0x00413636,
        14: 0x00413718, 15: 0x0041369a, 20: 0x0041372f, 21: 0x004136b1,
        8 : 0x00413798, 9 : 0x00413751, 10: 0x004136c8,
    }
    if 0x00413440 <= va < 0x004137e0:
        # Pick the case whose first-site is the nearest predecessor.
        preds = [(cid, site) for cid, site in case_first_site.items()
                 if site <= va]
        if preds:
            cid, _ = max(preds, key=lambda t: t[1])
            return f"case {cid} -> AntiCheat.*.{CASE_ID_TO_EVENT[cid]}"
    # In the wrapper / vtable region we cannot statically pick one event.
    if dist <= PROX_THRESHOLD:
        return "unresolved (hashed-id -> event mapping lives in IOCTL recv)"
    return "none within 0x2000 of any producer"


# -----------------------------------------------------------------------------
# Row parsing
# -----------------------------------------------------------------------------
def extract_rows(md_path: str) -> List[dict]:
    """Walk one DETECTION_*.md.  Yield rows: category/va/primitive/binary_hint."""
    rows: List[dict] = []
    category    = os.path.basename(md_path)[len("DETECTION_"):-len(".md")]
    current_h   = ""
    current_hint: Optional[str] = None

    with open(md_path, "r", encoding="utf-8", errors="replace") as fh:
        lines = fh.readlines()

    seen_in_file: set = set()

    for lineno, raw in enumerate(lines, 1):
        line = raw.rstrip("\n")

        # Track current section heading.
        h = H2_RE.match(line)
        if h:
            current_h = h.group(1).strip()
            m = BIN_HINT_RE.search(current_h)
            if m:
                current_hint = BIN_HINT_MAP[m.group(1).lower()]
            # keep previous hint if heading doesn't mention one

        # Also check for inline binary hints on the current line.
        inline_hint = current_hint
        m = BIN_HINT_RE.search(line)
        if m:
            inline_hint = BIN_HINT_MAP[m.group(1).lower()]

        # Skip markdown table separators.
        if HR_RE.match(line):
            continue

        # Extract every VA on the line, dedupe per (va, lineno).
        vas = VA_RE.findall(line)
        if not vas:
            continue

        # Classify the line type: table row, disasm, prose.
        is_table  = bool(TABLE_RE.match(line))
        is_disasm = bool(re.match(r"^\s*0x[0-9a-fA-F]+\s*:", line))

        # Primitive text: strip leading/trailing pipes, backticks, cells.
        if is_table:
            cells = [c.strip().strip("`") for c in line.split("|") if c.strip()]
            primitive = " | ".join(cells)
        elif is_disasm:
            primitive = line.strip()
        else:
            primitive = line.strip()

        # Trim overly long primitives.
        if len(primitive) > 220:
            primitive = primitive[:217] + "..."

        for raw_va in vas:
            try:
                va = int(raw_va, 16)
            except ValueError:
                continue
            # Ignore pure-displacement ints (< 0x400000 min base in ranges).
            if va < 0x400000:
                continue
            # Skip repeats within the same file at the same (va, heading).
            key = (va, current_h)
            if key in seen_in_file:
                continue
            seen_in_file.add(key)

            binary = classify_va(va, inline_hint)
            if binary is None:
                # Out-of-range: skip (likely a .rdata displacement or a
                # non-VA hex such as a MurmurHash constant).
                continue

            rows.append({
                "category" : category,
                "section"  : current_h,
                "va"       : va,
                "primitive": primitive,
                "binary"   : binary,
                "line"     : lineno,
            })

    return rows


# -----------------------------------------------------------------------------
def build_bridge(all_rows: List[dict]) -> List[dict]:
    """For each row attach nearest-producer / proximity data (svc only)."""
    for r in all_rows:
        va  = r["va"]
        bin_ = r["binary"]
        if bin_ == "svc":
            p_va, dist, kind = nearest_producer(va)
            r["nearest_producer_va"]   = p_va
            r["nearest_producer_kind"] = kind
            r["producer_distance"]     = dist
            r["within_prox"]           = dist <= PROX_THRESHOLD
            r["candidate_event"]       = candidate_event_for_svc_va(va, dist)
            r["in_event_rdata"]        = (SVC_EVENT_STRING_LO <= va <= SVC_EVENT_STRING_HI)
        else:
            r["nearest_producer_va"]   = None
            r["nearest_producer_kind"] = None
            r["producer_distance"]     = None
            r["within_prox"]           = False
            r["candidate_event"]       = "cross-binary IPC (hashed numeric id -> svc event name)"
            r["in_event_rdata"]        = False
    return all_rows


# -----------------------------------------------------------------------------
def emit_markdown(rows: List[dict]) -> None:
    rows_sorted = sorted(rows, key=lambda r: (r["category"], r["binary"], r["va"]))

    # Totals.
    total_rows    = len(rows_sorted)
    categories    = sorted({r["category"] for r in rows_sorted})
    by_binary     = defaultdict(int)
    for r in rows_sorted:
        by_binary[r["binary"]] += 1

    svc_rows      = [r for r in rows_sorted if r["binary"] == "svc"]
    svc_prox      = [r for r in svc_rows    if r["within_prox"]]
    svc_in_rdata  = [r for r in svc_rows    if r["in_event_rdata"]]
    resolved_event_hits = [r for r in svc_rows
                           if r["candidate_event"].startswith("case ")]

    bridgeable    = len(svc_prox) + len(svc_in_rdata)

    with open(OUT_PATH, "w", encoding="utf-8") as fo:
        w = fo.write
        w("# DETECTION category -> telemetry event bridge (Stage 2)\n\n")
        w("Built by `extract/detection_to_event_bridge.py` from the 13\n")
        w("`DETECTION_*.md` dossiers.  Every row below pins a detection VA to\n")
        w("its enclosing PE image and -- where that image is `svc.exe` -- to the\n")
        w("nearest known event-producer function and the candidate\n")
        w("`AntiCheat.*` event it is most likely to emit.\n\n")

        w("## Scope and limits\n\n")
        w("A static byte-level bridge is LOSSY BY DESIGN.  The reason is\n")
        w("architectural:\n\n")
        w("- **Most detections live in the kernel driver and `bdll`, not in `svc`.**\n")
        w("  They fire via hashed IPC (IOCTL from `bdll` -> driver, and IOCTL\n")
        w("  reply plus an in-process numeric event-id from the driver -> svc).\n")
        w("- The `hashed-id -> AntiCheat.* event-name` table lives **inside\n")
        w("  svc's IOCTL receive dispatcher** (the function that reads the\n")
        w("  Type3InputBuffer from the kernel reply and promotes the numeric\n")
        w("  id into the per-event `movups xmm0, [imm32]` cases at `0x00413440`).\n")
        w("  Stage 1 has carved the 24 event-emit cases and the 15 Stage-1b\n")
        w("  case-id mappings, but it has **not yet carved the hashed-id\n")
        w("  decoder** at the top of the IOCTL receive handler.\n")
        w("- Until that decoder is carved, **no driver VA or bdll VA can be\n")
        w("  statically bound to a concrete `AntiCheat.*` event name**; they\n")
        w("  can only be labeled 'cross-binary IPC'.\n")
        w("- Detections located directly inside `svc.exe` **can** be bound,\n")
        w("  and are bound below by proximity (<=0x2000 bytes) to one of 5\n")
        w("  known event-producer sites, plus by in-range membership of the\n")
        w("  24 `AntiCheat.*` event-name strings' `.rdata` window.\n\n")

        w("## Known event-producer VAs (svc.exe, ImageBase 0x00400000)\n\n")
        w("| VA | role |\n|---|---|\n")
        for va in sorted(SVC_EVENT_PRODUCERS):
            w(f"| `0x{va:08x}` | {SVC_EVENT_PRODUCERS[va]} |\n")
        w(f"\nEvent-name string `.rdata` window: "
          f"`0x{SVC_EVENT_STRING_LO:06x}..0x{SVC_EVENT_STRING_HI:06x}`.\n\n")

        w("## Totals\n\n")
        w(f"- Detection VAs processed:         **{total_rows}**\n")
        w(f"- Categories covered:              **{len(categories)}** "
          f"({', '.join(categories)})\n")
        w(f"- Candidate bridge bindings:       **{bridgeable}** "
          f"(svc VAs within 0x2000 of a producer or inside event-string .rdata)\n")
        w(f"- Concretely bound events:         **{len(resolved_event_hits)}** "
          f"(resolved to a specific Stage-1b case_id)\n")
        w(f"- Unbridgeable (driver/bdll/adll/launcher/eossdk):   "
          f"**{total_rows - len(svc_rows)}**   (require IOCTL recv carve)\n\n")
        w("### Per-binary counts\n\n")
        w("| binary | VAs |\n|---|---:|\n")
        for b in sorted(by_binary):
            w(f"| {b} | {by_binary[b]} |\n")
        w("\n")

        w("## svc.exe detection VAs -> resolved event candidates\n\n")
        w("| category | detection_va | binary | nearest_producer | dist | candidate_event | primitive |\n")
        w("|---|---|---|---|---:|---|---|\n")
        for r in sorted(svc_rows, key=lambda r: (r["candidate_event"], r["va"])):
            w(f"| {r['category']} "
              f"| `0x{r['va']:08x}` "
              f"| svc "
              f"| `0x{r['nearest_producer_va']:08x}` ({r['nearest_producer_kind']}) "
              f"| 0x{r['producer_distance']:x} "
              f"| {r['candidate_event']} "
              f"| {r['primitive'].replace('|', '/')[:120]} |\n")

        w("\n## Cross-binary detections (driver / bdll / adll / launcher / eossdk)\n\n")
        w("These cannot be statically bound to an `AntiCheat.*` event name\n")
        w("without the IOCTL-receive-handler carve described above.  Listed\n")
        w("here for completeness as the universe the IOCTL carve will later\n")
        w("resolve.\n\n")
        w("| category | detection_va | binary | section | primitive |\n")
        w("|---|---|---|---|---|\n")
        xb_rows = [r for r in rows_sorted if r["binary"] != "svc"]
        # Per-category cap so the table does not explode.
        PER_CAT_CAP = 40
        cnts: Dict[str, int] = defaultdict(int)
        shown = 0
        for r in xb_rows:
            if cnts[r["category"]] >= PER_CAT_CAP:
                continue
            cnts[r["category"]] += 1
            shown += 1
            sec = r["section"][:48] if r["section"] else ""
            w(f"| {r['category']} "
              f"| `0x{r['va']:x}` "
              f"| {r['binary']} "
              f"| {sec} "
              f"| {r['primitive'].replace('|', '/')[:100]} |\n")
        if shown < len(xb_rows):
            w(f"\n_({len(xb_rows) - shown} further cross-binary rows elided; "
              f"capped at {PER_CAT_CAP} per category.)_\n")

        w("\n## What this bridge resolves vs. what remains\n\n")
        w("**Resolved now (static, byte-level):**\n\n")
        w("- All svc detection VAs in the dispatcher range "
          "`[0x00413440, 0x004137e0)` are bound to a specific Stage-1b\n"
          "  `case_id` and therefore to a specific `AntiCheat.*` event.\n")
        w("- All svc detection VAs within `0x2000` of one of the 5 known\n"
          "  producer sites are flagged as 'likely emits via that path' but\n"
          "  without a specific event id (the id argument is non-immediate at\n"
          "  wrapper caller `0x0042b770`, so it cannot be statically resolved).\n")
        w("- svc detection VAs that fall inside the event-string `.rdata`\n"
          "  window are callouts into the event-name table itself.\n\n")
        w("**Not yet resolved (requires IOCTL-receive-handler carve):**\n\n")
        w("- Every detection VA in `driver`, `bdll`, `adll`, `launcher`, and\n"
          "  `eossdk` emits a hashed numeric event-id over an in-process or\n"
          "  cross-process channel.  The receive side in `svc.exe`\n"
          "  dehashes/decodes that id into the per-case switch at\n"
          "  `0x00413440`.  That decode step has not yet been carved; until\n"
          "  it is, the numeric ids produced on the detection side cannot be\n"
          "  mapped to concrete event names.\n")
        w("- Carving the receive handler requires: (a) locate the IOCTL\n"
          "  reply reader in svc's main service loop, (b) walk from the\n"
          "  reader to the `0x00413440` dispatcher through the hash decoder,\n"
          "  (c) record the hash constant used to map numeric -> case_id.\n"
          "  Once (c) is byte-verified, every driver/bdll numeric constant\n"
          "  that feeds the IPC can be hashed statically and matched to a\n"
          "  case_id and therefore to an `AntiCheat.*` event name.\n")


# -----------------------------------------------------------------------------
def main() -> None:
    md_files = sorted(glob.glob(os.path.join(EAC_ROOT, "DETECTION_*.md")))
    if not md_files:
        raise SystemExit(f"No DETECTION_*.md files under {EAC_ROOT}")

    all_rows: List[dict] = []
    for p in md_files:
        all_rows.extend(extract_rows(p))

    build_bridge(all_rows)
    emit_markdown(all_rows)

    # Terse stdout summary (for shell consumption).
    n_total  = len(all_rows)
    n_cat    = len({r["category"] for r in all_rows})
    n_bound  = sum(
        1 for r in all_rows
        if r["binary"] == "svc"
        and (r["within_prox"] or r["in_event_rdata"])
    )
    print(f"detection_vas_processed = {n_total}")
    print(f"categories_covered      = {n_cat}")
    print(f"candidate_bindings      = {n_bound}")
    print(f"output                  = {OUT_PATH}")


if __name__ == "__main__":
    main()
