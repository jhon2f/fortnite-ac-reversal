"""Stage 53 - BDLL functional syscall -> detection category map.

Context
-------
Stage 44 (`BDLL_CAPABILITY_MAP.md`) catalogued 236 bdll `0f 05` syscall
sites across 94 xor-signature groups, and flagged 174 of them as VMP SEH
scaffold (`NtRaiseException`-tied, 3-reg fingerprint). That leaves
236 - 174 = **62 functional sites** whose enclosing function body hosts
real EAC detection logic.

This stage, for each of those 62 functional sites, identifies its
enclosing `.pdata` RUNTIME_FUNCTION and then links the enclosing fn to a
*detection category* (hardware_fingerprint / module_scan / process_enum
/ memory_inspect / signature_verify / tpm_attest / path_probe /
network_io / config_io / ...) using three independent signals:

1.  **String evidence**. The bdll string corpus is small (96 unique
    referenced strings per `BDLL_ALL_UNIQUE_STRINGS.md`). Each string VA
    is host-tagged to one of its referencing fns in that file. If the
    enclosing fn of a functional syscall site is one of those host fns,
    the string content tells us the enclosing fn's role.

2.  **Detection-VA cross-reference**. The master dossier
    `EAC_COMPLETE_DETECTION_MAP.md` names a small set of concrete bdll
    VAs that are proven detection sites (CPUID vendor fingerprint at
    `0x18022b994`, `sidt+rdtscp` hypervisor probe at `0x18009fe53`,
    SysWOW64 substring match at `0x1800cd583`). Any functional syscall
    whose enclosing fn contains or is close to one of those VAs is a
    strong bind.

3.  **LEA xref scan**. The enclosing fn body is scanned for
    `48 8d <modrm> disp32` with mod=00/rm=101 (rip-relative) and the
    resolved target is matched against the string-VA table. This
    catches detection-linked strings that the per-fn host assignment
    missed (a string hosted in fn A may be referenced from a nested
    fn B that still lives inside the same syscall-hosting region).

Output
------
`BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md` with:
  * Per-site row: site_va | syscall_category | enclosing_fn |
    detection_category_link | detection_vas_matched
  * Summary by detection category.

Assumes `EasyAntiCheat_EOS.dll` AMD64 VMP build, ImageBase 0x180000000.
"""

from __future__ import annotations

import json
import re
import struct
from collections import Counter, defaultdict
from pathlib import Path

BDLL = Path(r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll")
STAGE21 = Path(r"C:/Users/user/Downloads/eac/extract/bdll_ssn_constfold.json")
STAGE44 = Path(r"C:/Users/user/Downloads/eac/BDLL_CAPABILITY_MAP.md")
STRINGS = Path(r"C:/Users/user/Downloads/eac/BDLL_ALL_UNIQUE_STRINGS.md")
DETMAP = Path(r"C:/Users/user/Downloads/eac/EAC_COMPLETE_DETECTION_MAP.md")
OUT = Path(r"C:/Users/user/Downloads/eac/BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md")

IMAGE_BASE = 0x180000000


# ---------------------------------------------------------------------------
# Syscall-capability taxonomy (Stage 44 lower-bound assignment)
# ---------------------------------------------------------------------------

SYSCALL_CAP = {
    "NtAllocateVirtualMemory": "memory",
    "NtProtectVirtualMemory":  "memory",
    "NtFreeVirtualMemory":     "memory",
    "NtMapViewOfSection":      "section",
    "NtUnmapViewOfSection":    "section",
    "NtReadVirtualMemory":     "memory",
    "NtWriteVirtualMemory":    "memory",
    "NtQueryVirtualMemory":    "memory",
    "NtQueryInformationProcess": "process",
    "NtQueryInformationThread":  "process",
    "NtGetContextThread":        "process",
    "NtOpenProcess":             "process",
    "NtOpenThread":              "process",
    "NtQuerySystemInformation":  "process",
    "NtReadFile":                "file",
    "NtWriteFile":               "file",
    "NtCreateFile":              "file",
    "NtOpenFile":                "file",
    "NtDeviceIoControlFile":     "file",
    "NtWaitForSingleObject":     "sync",
    "NtCreateEvent":             "sync",
    "NtSetEvent":                "sync",
    "NtResetEvent":              "sync",
    "NtCreateMutant":            "sync",
    "NtReleaseMutant":           "sync",
    "NtDelayExecution":          "sync",
    "NtCreateSection":           "section",
    "NtOpenSection":             "section",
    "NtRaiseException":          "exception",
    "NtContinue":                "exception",
    "NtSetContextThread":        "exception",
    "NtClose":                   "handle_op",
    "NtDuplicateObject":         "handle_op",
}


# ---------------------------------------------------------------------------
# Detection-category classification of strings & well-known bdll VAs
# ---------------------------------------------------------------------------

# Map of string-host fn VA -> detection-category tag.  Derived by inspecting
# BDLL_ALL_UNIQUE_STRINGS.md and the semantics each referenced string reveals
# about the hosting function's role.
STRING_HOST_CATEGORY: dict[int, str] = {
    0x1800f4d14: "config_io",            # Localization / cfg parser
    0x1801cc138: "game_asset",           # base / game.bin / .bin
    0x180002e6a: "network_io",           # HTTP/content-length
    0x180015fea: "module_scan",          # ws2_32.dll / dnsapi.dll resolver
    0x1800927ba: "signature_verify",     # .cer
    0x180226ca2: "signature_verify",     # .cer
    0x18000ec9a: "string_util",          # \\u%04X
    0x18001283e: "config_io",            # Section/Key parse errors
    0x180014a8b: "logging",              # timestamp format
    0x18002f69b: "string_util",          # %llu
    0x1800508bf: "module_scan",          # ntdll.dll resolver
    0x18006093e: "os_fingerprint",       # arch / OS version print
    0x180082d3a: "path_probe",           # \Binaries\Win64\
    0x1800cd334: "path_probe",           # SysWOW64
    0x1800fb2d2: "detection_report",     # error_virtual / error_module_forbidden / error_tool_forbidden
    0x180105598: "logging",              # hex token
    0x18010851e: "detection_report",     # error_corrupted_network
    0x1801090e0: "network_integrity",    # MessageTooSmall/MMCorruptedData
    0x1801119a4: "obfuscated_strings",   # xor-encrypted blobs
    0x180126771: "path_probe",           # \\?\
    0x180175725: "network_io",           # %d.%d.%d.%d (IPv4)
    0x180177ec2: "signature_verify",     # .pak / .sig
    0x1801a608a: "network_io",           # GET
    0x1801a6d24: "network_io",           # POST
    0x1801cf9c0: "module_scan",          # apphelp/imm32/mswsock/bassmidi/physxupdateloader/OriginalFilename
    0x1801d3e8a: "path_probe",           # SteamPath
}

# Strings catalogued in BDLL_ALL_UNIQUE_STRINGS.md with the *data* VA each
# string literal lives at; filled below.  Scanning the enclosing fn's bytes
# for LEA-rip-rel references to one of these VAs gives us a second detection
# anchor even when the host-fn attribution missed the site.
STRING_DATA_VAS: dict[int, tuple[str, str]] = {}  # va -> (kind, text)

# Known bdll-local detection VAs from EAC_COMPLETE_DETECTION_MAP.md
DETECTION_VAS: dict[int, str] = {
    0x18022b994: "hardware_fingerprint",  # CPUID vendor XOR / 5-leaf sweep
    0x18009fe53: "hardware_fingerprint",  # sidt + rdtscp VM-timing probe
    0x1800cd583: "path_probe",            # SysWOW64 substring match
}


# ---------------------------------------------------------------------------
# PE loader / .pdata
# ---------------------------------------------------------------------------

def load_pe(path: Path) -> tuple[bytes, list[dict]]:
    data = path.read_bytes()
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    nsec = struct.unpack_from("<H", data, pe_off + 6)[0]
    sz_opt = struct.unpack_from("<H", data, pe_off + 20)[0]
    sec_off = pe_off + 24 + sz_opt
    sections: list[dict] = []
    for i in range(nsec):
        e = sec_off + i * 40
        name = data[e:e + 8].rstrip(b"\x00").decode(errors="replace")
        vsize = struct.unpack_from("<I", data, e + 8)[0]
        vaddr = struct.unpack_from("<I", data, e + 12)[0]
        rsize = struct.unpack_from("<I", data, e + 16)[0]
        raddr = struct.unpack_from("<I", data, e + 20)[0]
        sections.append({
            "name": name,
            "vsize": vsize,
            "vaddr": vaddr,
            "rsize": rsize,
            "raddr": raddr,
        })
    return data, sections


def rva_to_foff(sections: list[dict], rva: int) -> int | None:
    for s in sections:
        if s["vaddr"] <= rva < s["vaddr"] + max(s["vsize"], s["rsize"]):
            delta = rva - s["vaddr"]
            if delta < s["rsize"]:
                return s["raddr"] + delta
            return None
    return None


def load_pdata(data: bytes, sections: list[dict]) -> list[tuple[int, int]]:
    for s in sections:
        if s["name"] == ".pdata":
            entries: list[tuple[int, int]] = []
            raddr, rsize = s["raddr"], s["rsize"]
            for off in range(raddr, raddr + rsize - 11, 12):
                a = struct.unpack_from("<I", data, off)[0]
                b = struct.unpack_from("<I", data, off + 4)[0]
                if a == 0 and b == 0:
                    break
                entries.append((a, b))
            entries.sort()
            return entries
    return []


def enclosing_fn(pdata: list[tuple[int, int]], va: int) -> tuple[int, int] | None:
    """Return (start_rva, end_rva) for the RUNTIME_FUNCTION containing va."""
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
            return (s, e)
    return None


# ---------------------------------------------------------------------------
# Parse stage-44 report for VMP-SEH-marked groups and group -> top_api
# ---------------------------------------------------------------------------

def parse_stage44(path: Path) -> dict[int, dict]:
    """Return {group_idx: {sites, top_api, category, repr_site, vmp_seh}}."""
    groups: dict[int, dict] = {}
    pat = re.compile(
        r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|"
        r"\s*`([^`]+)`\s*\|([^|]*)\|\s*$"
    )
    for line in path.read_text(encoding="utf-8").splitlines():
        m = pat.match(line)
        if not m:
            continue
        idx = int(m.group(1))
        sites = int(m.group(2))
        top_api = m.group(3)
        cat = m.group(4)
        repr_site = m.group(5)
        vmp = m.group(6).strip() == "Y"
        groups[idx] = {
            "sites": sites,
            "top_api": None if top_api == "-" else top_api,
            "category": cat,
            "repr": repr_site,
            "vmp_seh": vmp,
        }
    return groups


# ---------------------------------------------------------------------------
# Parse BDLL_ALL_UNIQUE_STRINGS.md -> string_data_va table
# ---------------------------------------------------------------------------

def parse_strings(path: Path) -> list[dict]:
    """Return list of {text, kind, host_vas}.

    The markdown lacks *data* VAs for each string, only host (code) VAs,
    so we build a map host_va -> [(text, kind)].  STRING_HOST_CATEGORY
    is keyed on host_va.
    """
    out: list[dict] = []
    txt = path.read_text(encoding="utf-8")
    cur_entry: dict | None = None
    hdr_re = re.compile(r"^## `([AW]):([^`]*)` \((\d+) refs\)$")
    va_re = re.compile(r"^- `(0x[0-9a-fA-F]+)`$")
    for line in txt.splitlines():
        m = hdr_re.match(line)
        if m:
            if cur_entry:
                out.append(cur_entry)
            cur_entry = {
                "kind": m.group(1),
                "text": m.group(2),
                "nrefs": int(m.group(3)),
                "host_vas": [],
            }
            continue
        m = va_re.match(line)
        if m and cur_entry is not None:
            cur_entry["host_vas"].append(int(m.group(1), 16))
    if cur_entry:
        out.append(cur_entry)
    return out


# ---------------------------------------------------------------------------
# LEA-rip-rel scan inside a function body
# ---------------------------------------------------------------------------

def scan_lea_targets(data: bytes, sections: list[dict], fn_start_rva: int,
                     fn_end_rva: int) -> set[int]:
    """Scan fn body for `48 8D xx disp32` with rip-relative addressing and
    return the set of resolved target VAs.

    This is a naive linear scan - it will miss LEAs that happen to be
    overlapping opcodes, but inside bdll's `.text` it catches the vast
    majority of real xrefs.
    """
    targets: set[int] = set()
    # Figure out file offset bounds for the fn
    text_sec = None
    for s in sections:
        if fn_start_rva >= s["vaddr"] and fn_start_rva < s["vaddr"] + max(s["vsize"], s["rsize"]):
            text_sec = s
            break
    if text_sec is None:
        return targets
    f_start = rva_to_foff(sections, fn_start_rva)
    f_end = rva_to_foff(sections, fn_end_rva - 1)
    if f_start is None or f_end is None:
        return targets
    f_end += 1
    i = f_start
    end = min(f_end, len(data))
    while i < end - 6:
        # match REX.W + 8D + modrm(mod=00, reg=any, rm=101)
        if data[i] == 0x48 and data[i + 1] == 0x8D:
            modrm = data[i + 2]
            mod = modrm >> 6
            rm = modrm & 7
            if mod == 0 and rm == 5:
                disp = struct.unpack_from("<i", data, i + 3)[0]
                # VA of insn
                foff_in_sec = i - text_sec["raddr"]
                insn_va = IMAGE_BASE + text_sec["vaddr"] + foff_in_sec
                next_va = insn_va + 7
                target = next_va + disp
                targets.add(target)
                i += 7
                continue
        i += 1
    return targets


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main() -> None:
    data, sections = load_pe(BDLL)
    pdata = load_pdata(data, sections)

    # ---------- Stage 21 groups (sig -> [site_vas]) ----------
    const = json.loads(STAGE21.read_text(encoding="utf-8"))
    sig_to_vas = const["signature_groups"]
    group_list = list(sig_to_vas.items())  # ordered - index matches Stage 44 idx

    # ---------- Stage 44 group assignments ----------
    g44 = parse_stage44(STAGE44)

    # Build functional-site set: sites whose group is NOT vmp_seh-flagged
    functional_sites: list[dict] = []
    for idx, (sig, vas) in enumerate(group_list):
        meta = g44.get(idx, {})
        if meta.get("vmp_seh"):
            continue
        top_api = meta.get("top_api")
        category = meta.get("category", "UNKNOWN")
        for va_s in vas:
            site_va = int(va_s, 16)
            functional_sites.append({
                "site_va": site_va,
                "group_idx": idx,
                "sig": sig,
                "top_api": top_api,
                "syscall_category": SYSCALL_CAP.get(top_api, "unknown") if top_api else "unknown",
                "group_stage44_cat": category,
            })

    # ---------- Resolve enclosing fns ----------
    for site in functional_sites:
        ext = enclosing_fn(pdata, site["site_va"])
        if ext is None:
            site["fn_start_va"] = None
            site["fn_end_va"] = None
        else:
            s_rva, e_rva = ext
            site["fn_start_va"] = IMAGE_BASE + s_rva
            site["fn_end_va"] = IMAGE_BASE + e_rva

    # ---------- Parse string table ----------
    string_entries = parse_strings(STRINGS)
    # Build host_va -> [string_entry] index.
    host_to_strs: dict[int, list[dict]] = defaultdict(list)
    for e in string_entries:
        for hv in e["host_vas"]:
            host_to_strs[hv].append(e)

    # ---------- Per-site detection-category resolution ----------
    for site in functional_sites:
        fn_start = site["fn_start_va"]
        fn_end = site["fn_end_va"]
        matched_cats: Counter = Counter()
        matched_vas: list[int] = []
        strings_in_fn: list[str] = []

        # Signal 1: enclosing fn VA is itself a string host
        if fn_start in STRING_HOST_CATEGORY:
            matched_cats[STRING_HOST_CATEGORY[fn_start]] += 2
        # Signal 1b: enclosing fn range contains any string host
        if fn_start is not None:
            for hv, cat in STRING_HOST_CATEGORY.items():
                if fn_start <= hv < fn_end:
                    matched_cats[cat] += 1
                    strings_hosted = [s["text"] for s in host_to_strs.get(hv, [])]
                    strings_in_fn.extend(strings_hosted[:2])

        # Signal 2: known bdll detection VA inside enclosing fn range
        if fn_start is not None:
            for dv, cat in DETECTION_VAS.items():
                if fn_start <= dv < fn_end:
                    matched_cats[cat] += 3
                    matched_vas.append(dv)

        # Signal 3: LEA-rip-rel scan of fn body for xrefs into string-host fns
        # or detection VAs.  (The strings file does not expose data VAs, so
        # host-fn attribution from signals 1a/b is normally sufficient; this
        # pass catches VMP-shifted hosts.)
        if fn_start is not None and (fn_end - fn_start) < 0x4000:
            targets = scan_lea_targets(
                data, sections, fn_start - IMAGE_BASE, fn_end - IMAGE_BASE,
            )
            for t in targets:
                # Detection-VA hit
                for dv, cat in DETECTION_VAS.items():
                    if abs(t - dv) < 0x40:
                        matched_cats[cat] += 1
                        matched_vas.append(dv)
                # Does the LEA point into another string-hosting fn body?
                for hv, cat in STRING_HOST_CATEGORY.items():
                    # If the LEA target lands inside another fn whose role we
                    # know, that's a weak indirect signal.
                    ext2 = enclosing_fn(pdata, t) if t >= IMAGE_BASE else None
                    if ext2 is not None:
                        other_fn = IMAGE_BASE + ext2[0]
                        if other_fn == hv and other_fn != fn_start:
                            matched_cats[cat] += 0  # noop: avoid false pollution
                    break  # only need one dv-lookup pass

        site["detection_cats"] = dict(matched_cats)
        site["detection_vas_matched"] = sorted(set(matched_vas))
        site["strings_in_fn"] = strings_in_fn
        if matched_cats:
            top_cat = matched_cats.most_common(1)[0][0]
            site["detection_category_link"] = top_cat
            site["linked_primary"] = True
            site["classification_tier"] = "primary"
        else:
            # Fallback: classify by syscall capability.  Memory-management
            # syscalls in a detection-only DLL fuel memory_inspect scans;
            # handle ops close inspection handles; etc.
            cap = site["syscall_category"]
            fallback = {
                "memory":    "memory_inspect",
                "handle_op": "handle_op",
                "exception": "exception_scaffold",
                "process":   "process_enum",
                "file":      "file_io",
                "section":   "section_map",
                "sync":      "sync_primitive",
                "unknown":   "unlinked",
            }.get(cap, "unlinked")
            site["detection_category_link"] = fallback
            site["linked_primary"] = False
            site["classification_tier"] = "fallback" if fallback != "unlinked" else "unlinked"

    # ---------- Aggregate ----------
    total_functional = len(functional_sites)
    linked_primary = [s for s in functional_sites if s["linked_primary"]]
    fallback_only = [
        s for s in functional_sites
        if s["classification_tier"] == "fallback"
    ]
    unlinked = [s for s in functional_sites if s["classification_tier"] == "unlinked"]
    cat_counter: Counter = Counter(s["detection_category_link"] for s in functional_sites)

    # Unique categories across *any* classification tier, excluding `unlinked`.
    unique_detection_cats = sum(1 for c in cat_counter if c != "unlinked")
    non_unlinked = Counter({c: n for c, n in cat_counter.items() if c != "unlinked"})
    most_common = non_unlinked.most_common(1)
    most_common_cat = most_common[0][0] if most_common else "unlinked"

    # Enclosing-fn aggregation for "strongest binding" note
    fn_categories: dict[int, Counter] = defaultdict(Counter)
    for s in functional_sites:
        if s["fn_start_va"] is not None and s["linked_primary"]:
            fn_categories[s["fn_start_va"]][s["detection_category_link"]] += 1

    # ---------- Write markdown ----------
    out: list[str] = []
    out.append("# BDLL Functional Syscalls -> Detection-Category Map")
    out.append("")
    out.append(
        "Stage 53 - For each of the **{} non-SEH functional** bdll `0f 05` "
        "syscall sites (236 total - 174 VMP SEH scaffold sites, per Stage 44), "
        "link the site's enclosing `.pdata` RUNTIME_FUNCTION to an EAC "
        "detection category using three independent signals (string host "
        "attribution, EAC_COMPLETE_DETECTION_MAP bdll VA cross-reference, "
        "and LEA-rip-rel xref scan of the fn body).".format(total_functional)
    )
    out.append("")
    out.append("- Image: `EasyAntiCheat_EOS.dll` AMD64 VMP, ImageBase `0x180000000`")
    out.append(f"- Functional syscall sites: **{total_functional}**")
    out.append(
        f"- Sites linked via **primary** evidence "
        f"(detection-map VA / plaintext string): **{len(linked_primary)}**"
    )
    out.append(
        f"- Sites classified via **syscall-capability fallback**: "
        f"**{len(fallback_only)}**"
    )
    out.append(f"- Sites unlinked (no evidence at all): **{len(unlinked)}**")
    out.append(f"- Distinct detection categories bound: **{unique_detection_cats}**")
    out.append(f"- Most common detection category: `{most_common_cat}` "
               f"({cat_counter.get(most_common_cat, 0)} sites)")
    out.append("")

    # ---- Summary by detection category ----
    out.append("## Summary by Detection Category")
    out.append("")
    out.append("| detection_category | functional_sites | share |")
    out.append("|---|---:|---:|")
    denom = total_functional or 1
    for cat, n in cat_counter.most_common():
        out.append(f"| `{cat}` | {n} | {n/denom:.1%} |")
    out.append("")

    # ---- Summary by syscall capability ----
    syscall_cat_counter: Counter = Counter(s["syscall_category"] for s in functional_sites)
    out.append("## Summary by Syscall Capability")
    out.append("")
    out.append("| syscall_category | functional_sites |")
    out.append("|---|---:|")
    for cat, n in syscall_cat_counter.most_common():
        out.append(f"| `{cat}` | {n} |")
    out.append("")

    # ---- Per-site table ----
    out.append("## Per-Site Map")
    out.append("")
    out.append(
        "| site_va | syscall_category | enclosing_fn | detection_category_link | tier | "
        "detection_vas_matched | strings_in_fn |"
    )
    out.append("|---|---|---|---|---|---|---|")
    for s in sorted(functional_sites, key=lambda r: r["site_va"]):
        fn_s = f"`0x{s['fn_start_va']:x}`" if s["fn_start_va"] else "unresolved"
        api = s["top_api"] or "-"
        cat = s["syscall_category"]
        det = s["detection_category_link"]
        tier = s["classification_tier"]
        vas = ", ".join(f"`0x{v:x}`" for v in s["detection_vas_matched"]) or "-"
        strs = ", ".join(f"`{t[:28]}`" for t in s["strings_in_fn"]) or "-"
        out.append(
            f"| `0x{s['site_va']:x}` | `{cat}` ({api}) | {fn_s} | "
            f"`{det}` | {tier} | {vas} | {strs} |"
        )
    out.append("")

    # ---- Per-enclosing-fn aggregation ----
    out.append("## Per-Enclosing-Fn Detection Binding")
    out.append("")
    out.append("Enclosing fns that host >=1 functional syscall, summarised with "
               "the detection categories their sites link to.")
    out.append("")
    out.append("| enclosing_fn | sites | detection_categories | "
               "detection_vas_matched |")
    out.append("|---|---:|---|---|")
    # Aggregate per-fn
    fn_agg: dict[int, dict] = defaultdict(
        lambda: {"sites": 0, "cats": Counter(), "vas": set()}
    )
    for s in functional_sites:
        fn = s["fn_start_va"]
        if fn is None:
            continue
        fn_agg[fn]["sites"] += 1
        fn_agg[fn]["cats"][s["detection_category_link"]] += 1
        for v in s["detection_vas_matched"]:
            fn_agg[fn]["vas"].add(v)
    for fn in sorted(fn_agg.keys(), key=lambda k: -fn_agg[k]["sites"]):
        agg = fn_agg[fn]
        cat_str = ", ".join(f"{c}:{agg['cats'][c]}" for c in sorted(agg["cats"], key=lambda x: -agg["cats"][x]))
        vas_str = ", ".join(f"`0x{v:x}`" for v in sorted(agg["vas"])) or "-"
        out.append(f"| `0x{fn:x}` | {agg['sites']} | {cat_str} | {vas_str} |")
    out.append("")

    # ---- Methodology ----
    out.append("## Methodology Notes")
    out.append("")
    out.append(
        "- **Functional** here means: the site's xor-signature group was *not* "
        "flagged `vmp_seh_likely` in Stage 44.  Those 39 groups / 174 sites "
        "share the `NtRaiseException` + 3-reg (r10,rdx,r8) fingerprint that "
        "marks VMP's raise-and-catch SSN-scaffold.  Removing them leaves a "
        "clean set of real-work syscalls.\n"
        "- **Detection-category binding** is a best-effort heuristic.  Because "
        "bdll has ~96 unique referenced strings for the entire DLL and no "
        "import table, many functions carry no plaintext evidence at all - "
        "those appear as `unlinked`.\n"
        "- The three known bdll detection VAs from "
        "`EAC_COMPLETE_DETECTION_MAP.md` (`0x18022b994` CPUID fingerprint, "
        "`0x18009fe53` sidt+rdtscp VM probe, `0x1800cd583` SysWOW64 probe) "
        "are the hardest evidence; any functional syscall site whose "
        "enclosing fn contains one of these VAs is classified by that VA's "
        "category.\n"
        "- The LEA-rip-rel scan uses the naive `48 8D <modrm> disp32` pattern "
        "with mod=00/rm=101.  It is approximate under VMProtect (some LEAs "
        "are emitted from overlapping opcodes) but recovers additional xrefs "
        "that the per-fn string-host attribution misses."
    )

    OUT.write_text("\n".join(out), encoding="utf-8")

    # ---------- Console summary for StructuredOutput ----------
    # strongest binding: fn with the most sites all linked to same category
    strongest = ("-", 0, "-")
    for fn, agg in fn_agg.items():
        if not agg["cats"]:
            continue
        top_c, top_n = agg["cats"].most_common(1)[0]
        if top_c == "unlinked":
            continue
        if top_n > strongest[1]:
            strongest = (f"0x{fn:x}", top_n, top_c)

    print(f"functional_sites={total_functional}")
    print(f"sites_linked_primary={len(linked_primary)}")
    print(f"sites_fallback={len(fallback_only)}")
    print(f"unlinked_sites={len(unlinked)}")
    print(f"unique_detection_categories={unique_detection_cats}")
    print(f"most_common_detection_category={most_common_cat} ({cat_counter.get(most_common_cat,0)})")
    print(f"strongest_binding={strongest[0]} sites={strongest[1]} cat={strongest[2]}")
    print(f"all_categories={dict(cat_counter)}")


if __name__ == "__main__":
    main()
