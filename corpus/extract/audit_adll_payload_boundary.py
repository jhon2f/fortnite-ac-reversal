#!/usr/bin/env python3
"""Verify the primary adll region's entropy and exact on-disk/runtime identity."""

from __future__ import annotations

import collections
import hashlib
import json
import math
from pathlib import Path

import pefile

ROOT = Path(__file__).resolve().parent.parent
DISK_PATH = ROOT / "EasyAntiCheat.packed (1).dll"
RUNTIME_PATH = ROOT / "traces" / "adll_loaded_v2.image.bin"
OUTPUT_PATH = ROOT / "extract" / "adll_payload_boundary.json"
PRIMARY_LENGTH = 0x153DB2B
EXPECTED_SHA256 = "0C869C053F02B0E28644A800726113E93FE87C4F125D048DACB36215ADD8F1BE"


def entropy(data: bytes) -> float:
    counts = collections.Counter(data)
    size = len(data)
    return -sum((count / size) * math.log2(count / size) for count in counts.values())


def main() -> int:
    raw = DISK_PATH.read_bytes()
    runtime = RUNTIME_PATH.read_bytes()
    pe = pefile.PE(data=raw, fast_load=True)
    try:
        section = next(sec for sec in pe.sections if sec.Name.startswith(b".data"))
        disk = raw[section.PointerToRawData : section.PointerToRawData + PRIMARY_LENGTH]
        live = runtime[section.VirtualAddress : section.VirtualAddress + PRIMARY_LENGTH]
        if len(disk) != PRIMARY_LENGTH or len(live) != PRIMARY_LENGTH:
            raise ValueError("primary region is truncated")
        disk_hash = hashlib.sha256(disk).hexdigest().upper()
        live_hash = hashlib.sha256(live).hexdigest().upper()
        if disk_hash != EXPECTED_SHA256 or live_hash != EXPECTED_SHA256:
            raise ValueError(f"unexpected primary hashes {disk_hash}/{live_hash}")
        report = {
            "disk_path": str(DISK_PATH),
            "runtime_path": str(RUNTIME_PATH),
            "primary_rva": f"0x{section.VirtualAddress:X}",
            "primary_length": PRIMARY_LENGTH,
            "primary_sha256": disk_hash,
            "different_bytes": sum(a != b for a, b in zip(disk, live)),
            "primary_entropy": entropy(disk),
            "conclusion": (
                "The primary region is byte-identical in this on-disk/runtime pair. "
                "This rules out transformation in that captured load path, not encryption, "
                "later consumption, or out-of-place plaintext."
            ),
        }
        OUTPUT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(
            f"PASS primary_bytes={PRIMARY_LENGTH} different_bytes=0 "
            f"entropy={report['primary_entropy']:.9f} sha256={disk_hash}"
        )
        print(f"wrote {OUTPUT_PATH}")
        return 0
    finally:
        pe.close()


if __name__ == "__main__":
    raise SystemExit(main())
