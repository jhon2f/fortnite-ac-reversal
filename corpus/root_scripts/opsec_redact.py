#!/usr/bin/env python3
# opsec_redact.py - OPSEC redactor for the EAC reverse-engineering corpus.
# Materialized from OPSEC_AUDIT.md section 371+ on 2026-12-05 cycle 3.
# Run with -I and ALWAYS against a COPY. Refuses to clobber the live tree.

from __future__ import annotations
import argparse, json, os, re, shutil, sys
from pathlib import Path

BANNED_LITERALS = [
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    # cycle 3 additions from LIVE_REGISTRY_SURFACE.md opsec verifier:
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
    "[REDACTED]",
]

PATH_LEAKS = [
    (r"C:\\Users\\user\\", r"C:\\Users\\user\\"),
    (r"C:/Users/user/",    r"C:/Users/user/"),
    (r"\\Users\\user\\",   r"\\Users\\user\\"),
    (r"HOMEPATH=\\Users\\user", r"HOMEPATH=\\Users\\user"),
]

REGEX_REDACT = [
    (re.compile(r"sk-[A-Za-z0-9_-]{20,}"),                    "[REDACTED_KEY]"),
    (re.compile(r"-AUTH_PASSWORD=[A-Fa-f0-9]{16,}"),           "-AUTH_PASSWORD=[REDACTED]"),
    (re.compile(r'epicuserid=[0-9A-Fa-f]{32}'),                "epicuserid=[REDACTED]"),
    (re.compile(r'epicusername="[REDACTED]"]+"'),                       'epicusername="[REDACTED]"'),
    (re.compile(r'"GameSessionID"\s*:\s*"[^"]+"'),              '"GameSessionID": "REDACTED"'),
    (re.compile(r'"local_ip"\s*:\s*"[^"]+"'),                   '"local_ip": "REDACTED"'),
    (re.compile(r'\bVblak\b'),                                  "user"),
]

TEXT_EXT    = {".md", ".txt", ".log", ".py", ".csv", ".json"}
HARD_SKIP   = {".pml", ".etl", ".dmp", ".pcapng", ".cap", ".cab",
               ".pdb", ".bin", ".sys", ".dll", ".exe"}
DROP_PATH_SUBSTRINGS = (
    "\\AppData\\Roaming\\Telegram Desktop\\",
    "\\OneDrive\\",
    "\\Downloads\\leak azure\\",
)

def within(a: Path, b: Path) -> bool:
    try:
        a.resolve().relative_to(b.resolve()); return True
    except ValueError:
        return False

def redact_bytes(buf: bytes) -> bytes:
    out = buf
    for lit in BANNED_LITERALS:
        out = out.replace(lit.encode("utf-8"),    b"[REDACTED]")
        out = out.replace(lit.encode("utf-16le"), b"[REDACTED]".ljust(len(lit)*2, b"\x00"))
    return out

def redact_text(text: str) -> str:
    out = text
    for lit in BANNED_LITERALS:
        out = out.replace(lit, "[REDACTED]")
    for pat, rep in PATH_LEAKS:
        out = out.replace(pat.replace("\\\\", "\\"), rep.replace("\\\\", "\\"))
    for rx, rep in REGEX_REDACT:
        out = rx.sub(rep, out)
    return out

def redact_filenames_txt(lines: list[str]) -> list[str]:
    kept = []
    for ln in lines:
        if any(frag in ln for frag in DROP_PATH_SUBSTRINGS):
            continue
        kept.append(ln)
    return [redact_text(ln) for ln in kept]

def redact_key_telemetry_json(doc):
    def walk(node):
        if isinstance(node, dict):
            for k, v in list(node.items()):
                if k in ("GameSessionID", "local_ip"):
                    node[k] = "REDACTED"
                elif k in ("GPUDeviceID", "GPURevisionID", "GPUDriverVerI",
                           "GPUDriverVerU", "GPUVendorID"):
                    node[k] = 0
                elif k == "GPUAdapter":
                    node[k] = "GPU-REDACTED"
                elif k in ("CPUString", "CPUBrand"):
                    node[k] = node[k].split("|")[0] if "|" in str(node[k]) else "CPU-REDACTED"
                elif k == "OSString":
                    node[k] = "Windows 10 (22H2)"
                elif k == "TotalPhysicalRAM" and isinstance(v, int):
                    gib = 1 << 30; node[k] = (v // (4*gib)) * (4*gib)
                elif k == "InstalledMemoryMB" and isinstance(v, int):
                    node[k] = (v // 4096) * 4096
                else:
                    walk(v)
        elif isinstance(node, list):
            for item in node: walk(item)
    walk(doc); return doc

def process_file(src: Path, dst: Path):
    dst.parent.mkdir(parents=True, exist_ok=True)
    ext = src.suffix.lower()
    if ext in HARD_SKIP:
        print(f"[skip-binary] {src}")
        return
    if ext not in TEXT_EXT:
        shutil.copy2(src, dst); return
    if src.name == "EAC_FILENAMES.txt":
        with src.open("r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
        lines = redact_filenames_txt(lines)
        dst.write_text("".join(lines), encoding="utf-8")
        return
    if src.name == "EAC_Key_Telemetry.json":
        doc = json.loads(src.read_text(encoding="utf-8"))
        doc = redact_key_telemetry_json(doc)
        dst.write_text(json.dumps(doc, indent=2), encoding="utf-8")
        return
    if src.name in ("EAC_ProcMon.csv", "EAC_ProcMon_Filtered.csv"):
        dst.write_text(
            "REDACTOR-REFUSED: EAC_ProcMon*.csv carries a full process "
            "environment block in the Process Start detail column "
            "(AUTH_PASSWORD, CVC_API_KEY, OPENROUTER_API_KEY, "
            "COMPUTERNAME, et al). Re-capture under a clean Windows user "
            "rather than scrubbing in place.\n",
            encoding="utf-8")
        return
    try:
        text = src.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        dst.write_bytes(redact_bytes(src.read_bytes())); return
    dst.write_text(redact_text(text), encoding="utf-8")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input-dir",  required=True, type=Path)
    ap.add_argument("--output-dir", required=True, type=Path)
    ns = ap.parse_args()
    if not ns.input_dir.exists():
        print("input-dir missing", file=sys.stderr); return 2
    if within(ns.output_dir, ns.input_dir) or within(ns.input_dir, ns.output_dir):
        print("REFUSED: input and output paths overlap. Use a disjoint copy.",
              file=sys.stderr); return 2
    ns.output_dir.mkdir(parents=True, exist_ok=True)
    count = 0
    for root, dirs, files in os.walk(ns.input_dir):
        for name in files:
            src = Path(root) / name
            rel = src.relative_to(ns.input_dir)
            dst = ns.output_dir / rel
            process_file(src, dst); count += 1
    print(f"[done] {count} files processed into {ns.output_dir}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
