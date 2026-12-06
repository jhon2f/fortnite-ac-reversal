"""Stage 44 - BDLL SSN XOR-group capability map.

Combines:
  * Stage 21 constant-folding output (`extract/bdll_ssn_constfold.json`) - gives
    the full membership of each of the 94 xor-signature groups (237 total
    syscall sites with their VAs).
  * Stage 35 cluster report (`BDLL_SSN_SIGNATURE_CLUSTERS.md`) - gives, for
    each group, the representative site, calling-convention fingerprint, and
    the top-3 Nt* candidates with scores.

Produces `BDLL_CAPABILITY_MAP.md`:
  1. Capability-category histogram (sites + groups) weighted by site count.
  2. Per-enclosing-fn capability mix (fn RVA resolved via `.pdata` RUNTIME_FUNCTION).
  3. NtRaiseException "VMP SSN-check trampoline" detector vs real syscalls.
  4. Top-20 enclosing fns with mixed syscall usage (likely functional code).

Assumes `EasyAntiCheat_EOS.dll` AMD64 VMP build, ImageBase 0x180000000.
"""

import json
import re
import struct
from collections import Counter, defaultdict
from pathlib import Path

BDLL = Path(r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll")
STAGE35 = Path(r"C:/Users/user/Downloads/eac/BDLL_SSN_SIGNATURE_CLUSTERS.md")
STAGE21 = Path(r"C:/Users/user/Downloads/eac/extract/bdll_ssn_constfold.json")
OUT = Path(r"C:/Users/user/Downloads/eac/BDLL_CAPABILITY_MAP.md")

IMAGE_BASE = 0x180000000


# ----------------------------------------------------------------------------
# Capability taxonomy
# ----------------------------------------------------------------------------

CAPABILITIES: dict[str, list[str]] = {
    "MEMORY_MANIPULATION": [
        "NtAllocateVirtualMemory", "NtProtectVirtualMemory", "NtFreeVirtualMemory",
        "NtMapViewOfSection", "NtUnmapViewOfSection",
        "NtReadVirtualMemory", "NtWriteVirtualMemory",
        "NtQueryVirtualMemory",
    ],
    "PROCESS_INTROSPECTION": [
        "NtQueryInformationProcess", "NtQueryInformationThread",
        "NtGetContextThread", "NtOpenProcess", "NtOpenThread",
        "NtQuerySystemInformation",
    ],
    "FILE_IO": [
        "NtReadFile", "NtWriteFile", "NtCreateFile", "NtOpenFile",
        "NtDeviceIoControlFile",
    ],
    "SYNC": [
        "NtWaitForSingleObject", "NtCreateEvent", "NtSetEvent", "NtResetEvent",
        "NtCreateMutant", "NtReleaseMutant", "NtDelayExecution",
    ],
    "SECTION": [
        "NtCreateSection", "NtOpenSection",
    ],
    "EXCEPTION_HANDLING": [
        "NtRaiseException", "NtContinue", "NtSetContextThread",
    ],
    "HANDLE_OP": [
        "NtClose", "NtDuplicateObject",
    ],
}

API_TO_CAP: dict[str, str] = {
    api: cap for cap, apis in CAPABILITIES.items() for api in apis
}


def classify(api: str) -> str:
    return API_TO_CAP.get(api, "UNKNOWN")


# ----------------------------------------------------------------------------
# PE / .pdata loader
# ----------------------------------------------------------------------------

def load_pdata(path: Path) -> list[tuple[int, int]]:
    """Return list of (start_rva, end_rva) sorted by start."""
    data = path.read_bytes()
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    nsec = struct.unpack_from("<H", data, pe_off + 6)[0]
    sz_opt = struct.unpack_from("<H", data, pe_off + 20)[0]
    sec_off = pe_off + 24 + sz_opt
    pdata_raddr = pdata_size = None
    for i in range(nsec):
        e = sec_off + i * 40
        name = data[e:e + 8].rstrip(b"\x00").decode(errors="replace")
        if name == ".pdata":
            pdata_raddr = struct.unpack_from("<I", data, e + 20)[0]
            pdata_size = struct.unpack_from("<I", data, e + 16)[0]
            break
    if pdata_raddr is None:
        return []
    entries: list[tuple[int, int]] = []
    for off in range(pdata_raddr, pdata_raddr + pdata_size - 11, 12):
        s = struct.unpack_from("<I", data, off)[0]
        e = struct.unpack_from("<I", data, off + 4)[0]
        if s == 0 and e == 0:
            break
        entries.append((s, e))
    entries.sort()
    return entries


def enclosing_fn(pdata: list[tuple[int, int]], va: int) -> int | None:
    """Binary-search RUNTIME_FUNCTION for va's enclosing fn, return start RVA."""
    rva = va - IMAGE_BASE
    lo, hi = 0, len(pdata) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        s, e = pdata[mid]
        if rva < s:
            hi = mid - 1
        elif rva >= e:
            lo = mid + 1
        else:
            return s
    return None


# ----------------------------------------------------------------------------
# Parse Stage 35 group table + top-3 candidates
# ----------------------------------------------------------------------------

ROW_RE = re.compile(
    r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|"
    r"\s*`([^`]+)`\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|"
    r"\s*(Y|)\s*\|\s*(Y|)\s*\|\s*(.+?)\s*\|\s*$"
)
CAND_RE = re.compile(r"(Nt[A-Za-z0-9_]+)\(([\d.]+)\)")


def parse_stage35(path: Path) -> dict[int, dict]:
    """Return map: group_idx -> {sites, xor_sig, repr_site, candidates}.

    Keyed by positional index (0..93) because Stage 35 truncates long
    xor-signature strings with `0x...`, breaking string-based joins.
    """
    groups: dict[int, dict] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        idx = int(m.group(1))
        sites = int(m.group(2))
        xor_sig = m.group(3)
        repr_site = m.group(4)
        cands_str = m.group(10)
        cands = [(a, float(s)) for a, s in CAND_RE.findall(cands_str)]
        groups[idx] = {
            "idx": idx,
            "sites": sites,
            "xor_sig": xor_sig,
            "repr_site": repr_site,
            "candidates": cands,
        }
    return groups


# ----------------------------------------------------------------------------
# Main
# ----------------------------------------------------------------------------

def main() -> None:
    pdata = load_pdata(BDLL)
    const = json.loads(STAGE21.read_text(encoding="utf-8"))
    sig_to_vas: dict[str, list[str]] = const["signature_groups"]

    groups = parse_stage35(STAGE35)

    # Per-site enriched record
    site_records: list[dict] = []
    group_rows: list[dict] = []

    groups_mapped = 0
    # Stage 21's signature_groups dict and Stage 35's idx column share
    # positional ordering (both derived from the same cluster pass), so we
    # match by enumerate index rather than xor-signature string (which is
    # truncated to `0x...` in the markdown for several large groups).
    for idx, (sig, vas) in enumerate(sig_to_vas.items()):
        g = groups.get(idx)
        if g is None:
            # Shouldn't happen - but keep a dummy row.
            top_api = None
            top_cat = "UNKNOWN"
            cands: list[tuple[str, float]] = []
            repr_site = "-"
        else:
            cands = g["candidates"]
            top_api = cands[0][0] if cands else None
            top_cat = classify(top_api) if top_api else "UNKNOWN"
            repr_site = g["repr_site"]
            if top_api:
                groups_mapped += 1
        # Multi-candidate category set (any of top-3)
        cat_set = {classify(a) for a, _ in cands}
        group_rows.append({
            "idx": idx,
            "sig": sig,
            "sites": len(vas),
            "repr": repr_site,
            "top_api": top_api,
            "top_cat": top_cat,
            "cat_set": cat_set,
            "candidates": cands,
        })
        for va_s in vas:
            va = int(va_s, 16)
            fn_rva = enclosing_fn(pdata, va)
            site_records.append({
                "va": va,
                "va_s": va_s,
                "sig": sig,
                "top_api": top_api,
                "top_cat": top_cat,
                "fn_rva": fn_rva,
                "fn_va": IMAGE_BASE + fn_rva if fn_rva is not None else None,
                "group_sites": len(vas),
            })

    # ---------- Category histograms ----------
    cat_sites: Counter = Counter()
    cat_groups: Counter = Counter()
    # Any-candidate variants (top-3)
    cat_sites_any: Counter = Counter()
    cat_groups_any: Counter = Counter()

    for row in group_rows:
        cat_groups[row["top_cat"]] += 1
        cat_sites[row["top_cat"]] += row["sites"]
        for c in row["cat_set"] or {"UNKNOWN"}:
            cat_groups_any[c] += 1
            cat_sites_any[c] += row["sites"]

    # ---------- VMP SEH-trampoline detection ----------
    # The "<none>" group (129 sites, top=NtRaiseException with ties
    # NtWaitForSingleObject/NtContinue) is the VMP SSN-check trampoline:
    # raise-and-catch to break analyzers. Mark as "VMP_SEH_LIKELY".
    VMP_SEH_SIGS: set[str] = set()
    for row in group_rows:
        # Heuristic: top candidate is NtRaiseException AND the group has
        # ambiguous ties with NtWaitForSingleObject / NtContinue (identical
        # fingerprint: r10/rdx/r8 - 3 regs no stack args); more sites or the
        # "<none>" bucket strengthens the signal.
        if row["top_api"] != "NtRaiseException":
            continue
        tied = {a for a, _ in row["candidates"]}
        if "NtWaitForSingleObject" in tied or "NtContinue" in tied:
            VMP_SEH_SIGS.add(row["sig"])

    vmp_site_count = sum(r["sites"] for r in group_rows if r["sig"] in VMP_SEH_SIGS)
    vmp_group_count = sum(1 for r in group_rows if r["sig"] in VMP_SEH_SIGS)

    # ---------- Per-enclosing-fn mix ----------
    fn_caps: dict[int | None, Counter] = defaultdict(Counter)
    fn_apis: dict[int | None, Counter] = defaultdict(Counter)
    fn_sites: dict[int | None, int] = defaultdict(int)
    for s in site_records:
        fn_rva = s["fn_rva"]
        fn_sites[fn_rva] += 1
        fn_caps[fn_rva][s["top_cat"]] += 1
        if s["top_api"]:
            fn_apis[fn_rva][s["top_api"]] += 1

    # Mixed syscall use = fn with >= 2 distinct capability categories
    mixed_fns: list[tuple[int | None, int, int, Counter, Counter]] = []
    for fn_rva, caps in fn_caps.items():
        if fn_rva is None:
            continue
        if len(caps) >= 2:
            mixed_fns.append(
                (fn_rva, fn_sites[fn_rva], len(caps), caps, fn_apis[fn_rva])
            )
    # Sort by site count descending, then by distinct capability count
    mixed_fns.sort(key=lambda t: (t[1], t[2]), reverse=True)

    # Count of fns with syscalls (resolved via pdata)
    enclosing_fns_with_syscalls = sum(1 for k in fn_sites if k is not None)
    fns_unresolved = fn_sites.get(None, 0)

    # ---------- Write report ----------
    out: list[str] = []
    out.append("# BDLL Capability Map")
    out.append("")
    out.append(
        "Stage 44 - For each of the 94 xor-signature groups from Stage 21 "
        "(237 syscall sites total) and their top-3 Nt* candidates from "
        "Stage 35, assign a Windows-kernel capability category and build a "
        "site/group histogram weighted by cluster size. Resolve each site's "
        "enclosing function via `.pdata` RUNTIME_FUNCTION and summarise per-fn "
        "capability mix."
    )
    out.append("")
    out.append(f"- Image: `EasyAntiCheat_EOS.dll` (AMD64, VMP, ImageBase `0x{IMAGE_BASE:x}`)")
    out.append(f"- Signature groups: **{len(group_rows)}** (mapped to a top Nt*: **{groups_mapped}**)")
    out.append(f"- Total syscall sites: **{sum(r['sites'] for r in group_rows)}**")
    out.append(f"- Enclosing fns with >=1 syscall (resolved via pdata): **{enclosing_fns_with_syscalls}**")
    out.append(f"- Sites whose enclosing fn did not resolve in `.pdata`: **{fns_unresolved}**")
    out.append("")

    # --- Category histogram (top candidate) ---
    out.append("## Capability Category Histogram")
    out.append("")
    out.append("Counts by **top candidate per group**. Site count is the sum of")
    out.append("`sites` across all groups whose top Nt* candidate falls into that")
    out.append("category - the natural weighting since each xor-signature group")
    out.append("represents an obfuscated SSN decoder shared by its member sites.")
    out.append("")
    out.append("| category | groups | sites | share of sites |")
    out.append("|---|---:|---:|---:|")
    total_sites = sum(cat_sites.values()) or 1
    for cat in sorted(CAPABILITIES) + ["UNKNOWN"]:
        g = cat_groups.get(cat, 0)
        s = cat_sites.get(cat, 0)
        if g == 0 and s == 0:
            continue
        out.append(f"| `{cat}` | {g} | {s} | {s / total_sites:.1%} |")
    out.append("")

    out.append("### Any-of-top-3 (loose) category coverage")
    out.append("")
    out.append("Each group contributes to every category any of its top-3")
    out.append("candidates fall in (groups double-count across categories).")
    out.append("")
    out.append("| category | groups | sites |")
    out.append("|---|---:|---:|")
    for cat in sorted(CAPABILITIES) + ["UNKNOWN"]:
        g = cat_groups_any.get(cat, 0)
        s = cat_sites_any.get(cat, 0)
        if g == 0 and s == 0:
            continue
        out.append(f"| `{cat}` | {g} | {s} |")
    out.append("")

    # --- VMP SEH detector ---
    out.append("## NtRaiseException - VMP SSN-Check Trampoline vs Real Syscall")
    out.append("")
    out.append(
        "VMProtect's syscall emitter frequently wraps the real-SSN decoder in a "
        "`raise(STATUS_*)` / `__except` scaffold so that a naive debugger break "
        "on `syscall` catches an exception dispatch rather than the functional "
        "call. Groups whose top candidate is `NtRaiseException` *and* whose "
        "scorer ties `NtWaitForSingleObject` / `NtContinue` share the "
        "identical fingerprint `r10,rdx,r8` / 3-reg / 0-stack - this is the "
        "VMP SEH trampoline signature, not a real `NtRaiseException` call."
    )
    out.append("")
    out.append(f"- VMP-SEH-trampoline-like groups: **{vmp_group_count}**")
    out.append(f"- Sites inside those groups: **{vmp_site_count}**")
    out.append("")
    out.append(
        "The dominant `<none>` group (129 sites, no xor-constant signature) "
        "is almost certainly the central VMP SSN dispatcher trampoline; its "
        "members cluster densely in `.pdata` ranges corresponding to VMP-"
        "injected stubs (RVAs above `0x390000`)."
    )
    out.append("")

    # --- Per-group summary table ---
    out.append("## Per-Group Capability Assignment")
    out.append("")
    out.append("| group# | sites | top_api | category | repr_site | vmp_seh_likely |")
    out.append("|---:|---:|---|---|---|:---:|")
    for row in sorted(group_rows, key=lambda r: (-r["sites"], r["idx"])):
        marker = "Y" if row["sig"] in VMP_SEH_SIGS else ""
        api = row["top_api"] or "-"
        out.append(
            f"| {row['idx']} | {row['sites']} | `{api}` | `{row['top_cat']}` | "
            f"`{row['repr']}` | {marker} |"
        )
    out.append("")

    # --- Per-enclosing-fn capability summary ---
    out.append("## Per-Enclosing-Fn Capability Summary")
    out.append("")
    out.append(
        f"{enclosing_fns_with_syscalls} distinct `.pdata` functions host >=1 "
        "syscall site. Each row lists the fn's syscall-site count and the mix "
        "of capability categories inferred from each site's group top-candidate."
    )
    out.append("")
    out.append("| fn (VA) | sites | distinct caps | capability mix | top APIs |")
    out.append("|---|---:|---:|---|---|")
    # Sort by site count desc
    fn_rows: list[tuple[int | None, int]] = sorted(
        ((k, v) for k, v in fn_sites.items() if k is not None),
        key=lambda t: -t[1],
    )
    for fn_rva, n in fn_rows:
        caps = fn_caps[fn_rva]
        apis = fn_apis[fn_rva]
        cap_str = ", ".join(f"{c}:{caps[c]}" for c in sorted(caps, key=lambda c: -caps[c]))
        api_str = ", ".join(f"{a}:{apis[a]}" for a, _ in apis.most_common(4))
        va = IMAGE_BASE + fn_rva
        out.append(f"| `0x{va:x}` | {n} | {len(caps)} | {cap_str} | {api_str} |")
    out.append("")

    # --- Top 20 mixed fns ---
    out.append("## Top 20 Enclosing Fns With Mixed Syscall Usage")
    out.append("")
    out.append(
        "Functions that invoke >=2 **distinct capability categories** across "
        "their resolved syscall sites - strong signal of functional code (vs "
        "a VMP trampoline whose sites all share one top candidate)."
    )
    out.append("")
    out.append("| fn (VA) | sites | #caps | capability mix | top APIs |")
    out.append("|---|---:|---:|---|---|")
    for fn_rva, n, ncaps, caps, apis in mixed_fns[:20]:
        cap_str = ", ".join(f"{c}:{caps[c]}" for c in sorted(caps, key=lambda c: -caps[c]))
        api_str = ", ".join(f"{a}:{apis[a]}" for a, _ in apis.most_common(5))
        va = IMAGE_BASE + fn_rva
        out.append(f"| `0x{va:x}` | {n} | {ncaps} | {cap_str} | {api_str} |")
    out.append("")

    # --- Methodology footnote ---
    out.append("## Methodology Notes")
    out.append("")
    out.append(
        "- Top-candidate category is a **lower bound**: VMP scorer ties "
        "across APIs with identical calling-convention fingerprints are "
        "common (see Stage 35). The any-of-top-3 table gives the upper "
        "bound.\n"
        "- `NtContinue` / `NtDelayExecution` / `NtGetContextThread` share "
        "a 2-reg fingerprint (`r10,rdx`); groups tied across these three "
        "could belong to either SYNC (`NtDelayExecution`), "
        "PROCESS_INTROSPECTION (`NtGetContextThread`), or EXCEPTION_HANDLING "
        "(`NtContinue`). The category assigned is purely by scorer rank "
        "order.\n"
        "- `.pdata` lookup resolves each syscall VA to its enclosing "
        "RUNTIME_FUNCTION. Sites inside VMP-injected stubs sometimes land "
        "outside the original `.pdata` and show as unresolved.\n"
        "- Mixed-fn table rows are sorted by site count then by distinct-"
        "capability count. Large counts with >=3 categories typically "
        "correspond to central EAC runtime dispatchers (reporting, "
        "driver-IPC, process-scan loops)."
    )
    out.append("")

    OUT.write_text("\n".join(out), encoding="utf-8")

    # Capability counts for StructuredOutput
    print(f"groups_mapped={groups_mapped}")
    print(f"memory_sites={cat_sites['MEMORY_MANIPULATION']}")
    print(f"process_introspection_sites={cat_sites['PROCESS_INTROSPECTION']}")
    print(f"file_io_sites={cat_sites['FILE_IO']}")
    print(f"sync_sites={cat_sites['SYNC']}")
    print(f"exception_handling_sites={cat_sites['EXCEPTION_HANDLING']}")
    print(f"section_sites={cat_sites['SECTION']}")
    print(f"handle_op_sites={cat_sites['HANDLE_OP']}")
    print(f"enclosing_fns_with_syscalls={enclosing_fns_with_syscalls}")
    print(f"mixed_fns={len(mixed_fns)}")
    print(f"vmp_seh_groups={vmp_group_count} vmp_seh_sites={vmp_site_count}")
    print(f"total_sites={sum(r['sites'] for r in group_rows)}")
    # top capability
    top_cap = max(cat_sites.items(), key=lambda kv: kv[1])
    print(f"top_capability={top_cap[0]} ({top_cap[1]} sites)")


if __name__ == "__main__":
    main()
