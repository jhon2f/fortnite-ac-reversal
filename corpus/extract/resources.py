#!/usr/bin/env python3
"""
resources.py — dump every PE's resource directory: VERSION_INFO,
MANIFEST, ICON counts, string tables, and everything else.

Output: RESOURCES.md
"""

from __future__ import annotations

import os
import sys
import time
from typing import Any, Dict, List

import pefile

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
OUT_MD = os.path.join(EACDIR, "RESOURCES.md")

RT_NAMES = {
    1: "RT_CURSOR", 2: "RT_BITMAP", 3: "RT_ICON", 4: "RT_MENU",
    5: "RT_DIALOG", 6: "RT_STRING", 7: "RT_FONTDIR", 8: "RT_FONT",
    9: "RT_ACCELERATOR", 10: "RT_RCDATA", 11: "RT_MESSAGETABLE",
    12: "RT_GROUP_CURSOR", 14: "RT_GROUP_ICON", 16: "RT_VERSION",
    17: "RT_DLGINCLUDE", 19: "RT_PLUGPLAY", 20: "RT_VXD",
    21: "RT_ANICURSOR", 22: "RT_ANIICON", 23: "RT_HTML",
    24: "RT_MANIFEST",
}


def _read_version_info(pe: pefile.PE, raw: bytes) -> Dict[str, Any]:
    """Extract VERSION_INFO StringFileInfo entries."""
    out: Dict[str, Any] = {"FileVersion": "?", "ProductVersion": "?", "strings": {}}
    try:
        if hasattr(pe, "VS_VERSIONINFO") and pe.VS_VERSIONINFO:
            vs = pe.VS_VERSIONINFO[0]
            if hasattr(pe, "FileInfo") and pe.FileInfo:
                for fi_list in pe.FileInfo:
                    for fi in fi_list:
                        if hasattr(fi, "StringTable"):
                            for st in fi.StringTable:
                                for k, v in st.entries.items():
                                    try:
                                        kk = k.decode("utf-8", "ignore") if isinstance(k, bytes) else str(k)
                                        vv = v.decode("utf-8", "ignore") if isinstance(v, bytes) else str(v)
                                        out["strings"][kk] = vv
                                    except Exception:
                                        pass
            if hasattr(pe, "VS_FIXEDFILEINFO") and pe.VS_FIXEDFILEINFO:
                vff = pe.VS_FIXEDFILEINFO[0]
                def _ver(h, l):
                    return f"{(h>>16)&0xffff}.{h&0xffff}.{(l>>16)&0xffff}.{l&0xffff}"
                out["FileVersion"]    = _ver(vff.FileVersionMS, vff.FileVersionLS)
                out["ProductVersion"] = _ver(vff.ProductVersionMS, vff.ProductVersionLS)
    except Exception as exc:
        out["error"] = repr(exc)
    return out


def dump_pe(binary: str, path: str) -> Dict[str, Any]:
    raw = open(path, "rb").read()
    pe = pefile.PE(path, fast_load=False)
    out: Dict[str, Any] = {"binary": binary, "has_rsrc": False}
    if not hasattr(pe, "DIRECTORY_ENTRY_RESOURCE") or not pe.DIRECTORY_ENTRY_RESOURCE:
        return out
    out["has_rsrc"] = True
    rsrc = pe.DIRECTORY_ENTRY_RESOURCE
    # Count resources by type
    type_counts: Dict[str, int] = {}
    total_resources = 0
    manifest_text = ""
    for entry in rsrc.entries:
        rtype = entry.id if entry.id is not None else (entry.name.string.decode("utf-8","ignore") if entry.name else "?")
        name = RT_NAMES.get(entry.id, str(rtype))
        if hasattr(entry, "directory"):
            cnt = 0
            for sub in entry.directory.entries:
                if hasattr(sub, "directory"):
                    for leaf in sub.directory.entries:
                        cnt += 1
                        total_resources += 1
                        if entry.id == 24:   # RT_MANIFEST
                            try:
                                off = leaf.data.struct.OffsetToData
                                size = leaf.data.struct.Size
                                file_off = pe.get_offset_from_rva(off)
                                manifest_text = raw[file_off:file_off+size].decode("utf-8", "ignore")
                            except Exception:
                                pass
            type_counts[name] = cnt
    out["type_counts"] = type_counts
    out["total_resources"] = total_resources
    out["manifest"] = manifest_text[:2000]
    out["version_info"] = _read_version_info(pe, raw)
    return out


def main() -> int:
    t0 = time.time()
    reports: List[Dict[str, Any]] = []
    for b, p in PE_PATHS.items():
        r = dump_pe(b, p)
        reports.append(r)
        print(f"[rsrc] {b}: has_rsrc={r['has_rsrc']}  total={r.get('total_resources',0)}", flush=True)

    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# EAC Every PE Resource Directory\n\n")
        fh.write(f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        fh.write("Byte-verified resource-directory dump of every EAC PE.\n\n")
        fh.write("## Summary\n\n")
        fh.write("| binary | has_rsrc | total resources | FileVersion | ProductVersion |\n")
        fh.write("|---|---|---:|---|---|\n")
        for r in reports:
            vi = r.get("version_info", {})
            fh.write(f"| {r['binary']} | {'✓' if r['has_rsrc'] else '—'} | "
                     f"{r.get('total_resources',0)} | "
                     f"`{vi.get('FileVersion','—')}` | "
                     f"`{vi.get('ProductVersion','—')}` |\n")
        fh.write("\n")

        for r in reports:
            if not r['has_rsrc']:
                fh.write(f"## {r['binary']}\n\n_(no resources)_\n\n")
                continue
            fh.write(f"## {r['binary']}\n\n")
            fh.write("### Resource type breakdown\n\n")
            fh.write("| type | count |\n|---|---:|\n")
            for t, c in sorted(r['type_counts'].items(), key=lambda kv: -kv[1]):
                fh.write(f"| {t} | {c} |\n")
            fh.write("\n")
            vi = r.get("version_info", {})
            if vi and vi.get("strings"):
                fh.write("### VERSION_INFO strings\n\n")
                fh.write("| key | value |\n|---|---|\n")
                for k, v in vi["strings"].items():
                    safe_v = v.replace("|", "\\|").replace("\n", " ")[:200]
                    fh.write(f"| `{k}` | `{safe_v}` |\n")
                fh.write("\n")
            if r.get("manifest"):
                fh.write("### MANIFEST (first 2000 bytes)\n\n```xml\n")
                fh.write(r["manifest"])
                fh.write("\n```\n\n")
    print(f"[rsrc] wrote {OUT_MD} ({time.time()-t0:.1f}s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
