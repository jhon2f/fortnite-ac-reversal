# META3 — EAC build diff matrix
#
# Consumes the `collected/` tree produced by META3_collect_history.py and
# emits a build-to-build drift report:
#
#   1. diff_matrix.csv — one row per collected binary, columns = SHA256,
#      product-version, timestamp, entrypoint RVA, PDB path, PDB GUID+age,
#      section count, import-DLL set, export count, strings count.
#   2. per-family diffs under diff/<basename>/:
#        - imports_diff.md       added / removed DLLs between adjacent versions
#        - sections_diff.md      section layout drift
#        - strings_diff.md       ASCII+UTF-16 strings add/remove
#        - fileversion_diff.md   VS_FIXEDFILEINFO churn
#   3. summary.md — one-page synthesis across all families.
#
# Everything comes from raw PE bytes via `pefile`, no speculation.
#
# Run: python META3_build_diff_matrix.py
#      (optional: --collected <path>, default: ./collected)

import argparse
import collections
import csv
import datetime as dt
import hashlib
import json
import os
import re
import sys
from typing import Iterable

try:
    import pefile  # pefile is pre-installed in this project
except ImportError:
    print("FATAL: pefile is required. Install with `pip install pefile`.",
          file=sys.stderr)
    sys.exit(2)


# --- String carving -------------------------------------------------------

ASCII_RUN = re.compile(rb"[\x20-\x7e]{6,}")
# Code strings differ from embedded-bitmap byte patterns by two signals:
#   (1) at least one contiguous run of 4+ ASCII letters (a real word part)
#   (2) no run of 10+ consecutive non-letters (which would signal a bitmap
#       stripe or VMP pack byte-pattern)
# Length-capped at 1 KiB to keep diffs readable.
LETTER_RUN_RE = re.compile(r"[A-Za-z]{4,}")
NON_LETTER_RUN_RE = re.compile(r"[^A-Za-z]{10,}")
MAX_STR_LEN = 1024

def _looks_meaningful(s: str) -> bool:
    n = len(s)
    if n == 0 or n > MAX_STR_LEN:
        return False
    if not LETTER_RUN_RE.search(s):
        return False
    if NON_LETTER_RUN_RE.search(s):
        return False
    return True

def extract_ascii(data: bytes) -> set[str]:
    out: set[str] = set()
    for m in ASCII_RUN.finditer(data):
        s = m.group(0).decode("ascii", errors="ignore")
        if _looks_meaningful(s):
            out.add(s)
    return out

def extract_utf16(data: bytes) -> set[str]:
    out: set[str] = set()
    # UTF-16LE: pair of (printable ascii, 0x00) runs
    i, n = 0, len(data)
    cur = []
    while i + 1 < n:
        c, z = data[i], data[i + 1]
        if z == 0 and 0x20 <= c <= 0x7e:
            cur.append(chr(c))
            i += 2
            continue
        if len(cur) >= 6:
            s = "".join(cur)
            if _looks_meaningful(s):
                out.add(s)
        cur = []
        i += 2
    if len(cur) >= 6:
        s = "".join(cur)
        if _looks_meaningful(s):
            out.add(s)
    return out


# --- PE field extraction --------------------------------------------------

def pe_fields(path: str) -> dict:
    pe = pefile.PE(path, fast_load=False)
    oh = pe.OPTIONAL_HEADER
    fh = pe.FILE_HEADER

    sections = []
    for s in pe.sections:
        raw = s.get_data()
        sections.append({
            "name": s.Name.rstrip(b"\x00").decode("latin-1", errors="ignore"),
            "virtual_size": int(s.Misc_VirtualSize),
            "virtual_address": int(s.VirtualAddress),
            "raw_size": int(s.SizeOfRawData),
            "raw_sha256": hashlib.sha256(raw).hexdigest(),
            "characteristics": int(s.Characteristics),
        })

    imports: dict[str, list[str]] = {}
    if hasattr(pe, "DIRECTORY_ENTRY_IMPORT"):
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            dll = (entry.dll or b"").decode("latin-1", errors="ignore")
            fns = []
            for imp in entry.imports:
                if imp.name:
                    fns.append(imp.name.decode("latin-1", errors="ignore"))
                elif imp.ordinal is not None:
                    fns.append(f"#{imp.ordinal}")
            imports[dll] = sorted(fns)

    exports_count = 0
    if hasattr(pe, "DIRECTORY_ENTRY_EXPORT"):
        exports_count = len(pe.DIRECTORY_ENTRY_EXPORT.symbols or [])

    pdb_path, pdb_guid, pdb_age = None, None, None
    if hasattr(pe, "DIRECTORY_ENTRY_DEBUG"):
        for d in pe.DIRECTORY_ENTRY_DEBUG:
            if getattr(d.struct, "Type", None) == 2 and getattr(d, "entry", None):
                e = d.entry
                pdb_path = getattr(e, "PdbFileName", b"")
                if isinstance(pdb_path, bytes):
                    pdb_path = pdb_path.rstrip(b"\x00").decode(
                        "latin-1", errors="ignore")
                sig = getattr(e, "Signature_String", None) or getattr(
                    e, "Signature_Data4", None)
                if sig:
                    pdb_guid = str(sig)
                else:
                    pdb_guid = "{:08x}-{:04x}-{:04x}-{}".format(
                        getattr(e, "Signature_Data1", 0) or 0,
                        getattr(e, "Signature_Data2", 0) or 0,
                        getattr(e, "Signature_Data3", 0) or 0,
                        (getattr(e, "Signature_Data4", b"") or b"").hex(),
                    )
                pdb_age = getattr(e, "Age", None)
                break

    file_version = product_version = None
    try:
        if hasattr(pe, "VS_FIXEDFILEINFO") and pe.VS_FIXEDFILEINFO:
            ffi = pe.VS_FIXEDFILEINFO[0]
            file_version = "{}.{}.{}.{}".format(
                ffi.FileVersionMS >> 16, ffi.FileVersionMS & 0xFFFF,
                ffi.FileVersionLS >> 16, ffi.FileVersionLS & 0xFFFF)
            product_version = "{}.{}.{}.{}".format(
                ffi.ProductVersionMS >> 16, ffi.ProductVersionMS & 0xFFFF,
                ffi.ProductVersionLS >> 16, ffi.ProductVersionLS & 0xFFFF)
    except Exception:
        pass

    # String carving — union of ASCII + UTF-16 from data sections only.
    # .rsrc is excluded: icon/version resources carry compressed blobs that
    # fool the printable-run heuristic. .text is excluded because code bytes
    # that happen to contain long printable runs are not program strings.
    strings: set[str] = set()
    for s in pe.sections:
        name = s.Name.rstrip(b"\x00").decode("latin-1", errors="ignore").lower()
        if any(k in name for k in (".rdata", ".data")):
            raw = s.get_data()
            strings |= extract_ascii(raw)
            strings |= extract_utf16(raw)

    with open(path, "rb") as f:
        sha = hashlib.sha256(f.read()).hexdigest()

    return {
        "sha256": sha,
        "size": os.path.getsize(path),
        "machine": int(fh.Machine),
        "timestamp": int(fh.TimeDateStamp),
        "timestamp_iso": dt.datetime.utcfromtimestamp(
            fh.TimeDateStamp).isoformat() + "Z" if 0 < fh.TimeDateStamp < 0x80000000 else None,
        "entrypoint_rva": int(oh.AddressOfEntryPoint),
        "image_base": int(oh.ImageBase),
        "size_of_image": int(oh.SizeOfImage),
        "characteristics": int(fh.Characteristics),
        "subsystem": int(oh.Subsystem),
        "file_version": file_version,
        "product_version": product_version,
        "pdb_path": pdb_path,
        "pdb_guid": pdb_guid,
        "pdb_age": pdb_age,
        "section_count": len(sections),
        "sections": sections,
        "imports": imports,
        "exports_count": exports_count,
        "strings_count": len(strings),
        "strings": strings,
    }


# --- Family grouping ------------------------------------------------------

FAMILY_MAP = [
    ("driver",    re.compile(r"(EasyAntiCheat_EOS\.sys$|easyanticheat.*\.sys$|^eac\.sys$)", re.I)),
    ("bdll",      re.compile(r"EasyAntiCheat_EOS\.dll$", re.I)),
    ("adll",      re.compile(r"EasyAntiCheat\.packed.*\.dll$", re.I)),
    ("svc_exe",   re.compile(r"EasyAntiCheat_EOS\.exe$", re.I)),
    ("setup_exe", re.compile(r"EasyAntiCheat_EOS_Setup\.exe$", re.I)),
    ("eossdk",    re.compile(r"EOSSDK-Win64-Shipping\.dll$", re.I)),
    ("stub",      re.compile(r"eac_usermode_\d+\.dll$", re.I)),
    ("legacy",    re.compile(r"easyanticheat(_x64|_x86)?\.(sys|dll|exe)$", re.I)),
    ("payload",   re.compile(r"^[a-f0-9]{32}\.", re.I)),
]

def classify(basename: str) -> str:
    for name, pat in FAMILY_MAP:
        if pat.match(basename):
            return name
    return "unknown"


# --- Diff writers ---------------------------------------------------------

def set_diff_md(title: str, versions: list[dict], attr: str) -> str:
    """Render consecutive-pair set diff over a per-binary set attribute."""
    lines = [f"# {title}", ""]
    for i in range(1, len(versions)):
        prev, cur = versions[i - 1], versions[i]
        a = set(prev[attr]) if isinstance(prev[attr], (set, list)) else set()
        b = set(cur[attr]) if isinstance(cur[attr], (set, list)) else set()
        added = sorted(b - a)
        removed = sorted(a - b)
        lines.append(f"## {prev['_tag']} -> {cur['_tag']}")
        lines.append(f"Added ({len(added)}):")
        for s in added[:400]:
            lines.append(f"  + {s}")
        if len(added) > 400:
            lines.append(f"  ... +{len(added)-400} more")
        lines.append(f"Removed ({len(removed)}):")
        for s in removed[:400]:
            lines.append(f"  - {s}")
        if len(removed) > 400:
            lines.append(f"  ... -{len(removed)-400} more")
        lines.append("")
    return "\n".join(lines)


def section_diff_md(versions: list[dict]) -> str:
    lines = ["# Section layout drift", ""]
    for i in range(1, len(versions)):
        prev, cur = versions[i - 1], versions[i]
        lines.append(f"## {prev['_tag']} -> {cur['_tag']}")
        a = {s["name"]: s for s in prev["sections"]}
        b = {s["name"]: s for s in cur["sections"]}
        for name in sorted(set(a) | set(b)):
            sa, sb = a.get(name), b.get(name)
            if sa and not sb:
                lines.append(f"  - removed section {name!r} (vsize={sa['virtual_size']})")
            elif sb and not sa:
                lines.append(f"  + added   section {name!r} (vsize={sb['virtual_size']})")
            else:
                if sa["virtual_size"] != sb["virtual_size"]:
                    lines.append(
                        f"  ~ {name!r} vsize {sa['virtual_size']} -> {sb['virtual_size']}")
                if sa["raw_sha256"] != sb["raw_sha256"]:
                    lines.append(
                        f"  ~ {name!r} raw_sha256 {sa['raw_sha256'][:12]} -> {sb['raw_sha256'][:12]}")
        lines.append("")
    return "\n".join(lines)


def imports_diff_md(versions: list[dict]) -> str:
    lines = ["# Import-table drift", ""]
    for i in range(1, len(versions)):
        prev, cur = versions[i - 1], versions[i]
        lines.append(f"## {prev['_tag']} -> {cur['_tag']}")
        a_dlls = set(prev["imports"].keys())
        b_dlls = set(cur["imports"].keys())
        added_dlls = sorted(b_dlls - a_dlls)
        removed_dlls = sorted(a_dlls - b_dlls)
        common = sorted(a_dlls & b_dlls)
        if added_dlls:
            lines.append(f"DLLs added ({len(added_dlls)}):")
            for d in added_dlls:
                fns = cur["imports"][d]
                lines.append(f"  + {d}  (+{len(fns)} fns)")
        if removed_dlls:
            lines.append(f"DLLs removed ({len(removed_dlls)}):")
            for d in removed_dlls:
                fns = prev["imports"][d]
                lines.append(f"  - {d}  (-{len(fns)} fns)")
        churn = 0
        for d in common:
            af = set(prev["imports"][d])
            bf = set(cur["imports"][d])
            fn_add = sorted(bf - af)
            fn_rem = sorted(af - bf)
            if fn_add or fn_rem:
                churn += 1
                lines.append(f"  ~ {d}  (+{len(fn_add)} / -{len(fn_rem)})")
                for fn in fn_add[:30]:
                    lines.append(f"      + {fn}")
                for fn in fn_rem[:30]:
                    lines.append(f"      - {fn}")
        lines.append(f"({len(common)-churn} DLLs unchanged)")
        lines.append("")
    return "\n".join(lines)


def fileversion_diff_md(versions: list[dict]) -> str:
    lines = ["# VS_FIXEDFILEINFO + PE header drift", ""]
    for v in versions:
        lines.append(f"## {v['_tag']}")
        lines.append(f"  sha256         = {v['sha256']}")
        lines.append(f"  file_version   = {v.get('file_version')}")
        lines.append(f"  product_version= {v.get('product_version')}")
        lines.append(f"  timestamp      = {v.get('timestamp_iso')} ({v.get('timestamp')})")
        lines.append(f"  entrypoint_rva = 0x{v['entrypoint_rva']:x}")
        lines.append(f"  size_of_image  = 0x{v['size_of_image']:x}")
        lines.append(f"  pdb_path       = {v.get('pdb_path')}")
        lines.append(f"  pdb_guid/age   = {v.get('pdb_guid')} / {v.get('pdb_age')}")
        lines.append("")
    return "\n".join(lines)


# --- Matrix writer --------------------------------------------------------

def write_matrix(rows: list[dict], path: str):
    cols = [
        "family", "basename", "sha256", "size",
        "file_version", "product_version", "timestamp_iso",
        "entrypoint_rva", "size_of_image", "section_count",
        "import_dll_count", "exports_count", "strings_count",
        "pdb_path", "pdb_guid",
    ]
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in rows:
            w.writerow([
                r["family"], r["basename"], r["sha256"], r["size"],
                r.get("file_version"), r.get("product_version"),
                r.get("timestamp_iso"),
                f"0x{r['entrypoint_rva']:x}",
                f"0x{r['size_of_image']:x}",
                r["section_count"],
                len(r["imports"]),
                r["exports_count"],
                r["strings_count"],
                r.get("pdb_path"),
                r.get("pdb_guid"),
            ])


# --- Main -----------------------------------------------------------------

def walk_collected(root: str) -> Iterable[tuple[str, str]]:
    """Yield (sha_dir, pe_path) for every PE under collected/<sha256>/*."""
    if not os.path.isdir(root):
        return
    for entry in sorted(os.listdir(root)):
        subdir = os.path.join(root, entry)
        if not os.path.isdir(subdir):
            continue
        # Only expect sha256-named dirs
        if not re.fullmatch(r"[0-9a-f]{64}", entry):
            continue
        for fn in sorted(os.listdir(subdir)):
            full = os.path.join(subdir, fn)
            if not os.path.isfile(full):
                continue
            # Quick MZ magic check
            with open(full, "rb") as f:
                if f.read(2) != b"MZ":
                    continue
            yield entry, full


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--collected", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "collected"))
    ap.add_argument("--out", default=os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "diff"))
    args = ap.parse_args()

    collected = os.path.abspath(args.collected)
    out = os.path.abspath(args.out)
    os.makedirs(out, exist_ok=True)

    rows: list[dict] = []
    for sha_dir, pe_path in walk_collected(collected):
        basename = os.path.basename(pe_path)
        print(f"[parse] {basename}  (dir={sha_dir[:12]})")
        try:
            fields = pe_fields(pe_path)
        except Exception as e:
            print(f"  [skip] {pe_path}: {type(e).__name__}: {e}", file=sys.stderr)
            continue
        fields["basename"] = basename
        fields["family"] = classify(basename)
        fields["src_sha_dir"] = sha_dir
        rows.append(fields)

    print(f"[parse] {len(rows)} PE files parsed")

    # Write master matrix CSV
    csv_path = os.path.join(out, "diff_matrix.csv")
    write_matrix(rows, csv_path)
    print(f"[write] matrix -> {csv_path}")

    # Per-family diffs — order by (timestamp, sha256) ascending
    grouped: dict[str, list[dict]] = collections.defaultdict(list)
    for r in rows:
        grouped[r["family"]].append(r)
    summary_lines = ["# META3 build-drift summary",
                     f"Generated: {dt.datetime.utcnow().isoformat()}Z",
                     f"Collected corpus: {collected}",
                     f"Total PE files: {len(rows)}",
                     ""]
    for family, vs in sorted(grouped.items()):
        if len(vs) < 1:
            continue
        vs.sort(key=lambda r: (r.get("timestamp") or 0, r["sha256"]))
        for i, v in enumerate(vs):
            v["_tag"] = f"{family}#{i:02d}_{v['sha256'][:12]}"
        fam_dir = os.path.join(out, family)
        os.makedirs(fam_dir, exist_ok=True)
        with open(os.path.join(fam_dir, "fileversion_diff.md"), "w", encoding="utf-8") as f:
            f.write(fileversion_diff_md(vs))
        if len(vs) >= 2:
            with open(os.path.join(fam_dir, "sections_diff.md"), "w", encoding="utf-8") as f:
                f.write(section_diff_md(vs))
            with open(os.path.join(fam_dir, "imports_diff.md"), "w", encoding="utf-8") as f:
                f.write(imports_diff_md(vs))
            with open(os.path.join(fam_dir, "strings_diff.md"), "w", encoding="utf-8") as f:
                f.write(set_diff_md(f"{family} string-table drift",
                                    vs, "strings"))
        # Drop the raw strings sets before JSON serialization
        for v in vs:
            v["strings"] = sorted(list(v["strings"]))[:5000]
        with open(os.path.join(fam_dir, "parsed.json"), "w", encoding="utf-8") as f:
            json.dump(vs, f, indent=2, default=str)
        summary_lines.append(f"- **{family}**: {len(vs)} build(s) — "
                             + ", ".join(v["sha256"][:12] for v in vs))
    # Overall summary
    summary_path = os.path.join(out, "summary.md")
    with open(summary_path, "w", encoding="utf-8") as f:
        f.write("\n".join(summary_lines) + "\n")
    print(f"[write] summary -> {summary_path}")
    print(f"[done] per-family diffs under {out}/<family>/")


if __name__ == "__main__":
    main()
