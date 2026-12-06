#!/usr/bin/env python3
"""Audit the pinned EOSSDK wrappers and sanitized client-visible kick evidence."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path
from typing import Any

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path(__file__).resolve().parents[1]
PINNED_EOSSDK = ROOT / "binaries" / "EOSSDK-Win64-Shipping.dll"
PINNED_SHA256 = "7C3310271C39C19B140554F7263813853CE3C116636F7CB1C85BA35C056811E2"
EXPECTED_SIZE = 47_839_632
EXPECTED_EXPORT_COUNT = 57
EXPECTED_WRAPPERS = {
    "EOS_AntiCheatClient_AddNotifyPeerActionRequired": (0x180E74DA0, 0x20),
    "EOS_AntiCheatClient_AddNotifyClientIntegrityViolated": (0x180E74F40, 0x40),
    "EOS_AntiCheatServer_AddNotifyClientActionRequired": (0x180E75880, 0x10),
    "EOS_AntiCheatServer_UnprotectMessage": (0x180E75E80, 0x80),
}
LITERAL_PROBES = (
    b"[AntiCheatServer] [ClientActionRequired]",
    b"ClientActionRequired Client:%p Action:%i ActionReason:%i Details:%s",
    b"ApplyLocalTemporaryBan",
    b"TemporaryBan",
    b"QueuePeerKick",
)
KEY_RE = re.compile(
    r"playerkicked|kickreason|banned|violation|cooldown|integrity|"
    r"(?:^|[^a-z])ban(?:$|[^a-z])",
    re.IGNORECASE,
)
SAFE_KICK_FIELDS = (
    "EventName",
    "Platform",
    "ProviderType",
    "GameState",
    "PlaylistName",
    "PlaylistType",
    "KickReason",
)


def sha256(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest().upper()


def count_occurrences(raw: bytes, needle: bytes) -> int:
    count = 0
    start = 0
    while True:
        offset = raw.find(needle, start)
        if offset < 0:
            return count
        count += 1
        start = offset + 1


def audit_eossdk(path: Path, verify_pin: bool) -> dict[str, Any]:
    raw = path.read_bytes()
    digest = sha256(raw)
    pe = pefile.PE(data=raw, fast_load=True)
    try:
        pe.parse_data_directories(
            directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]]
        )
        base = pe.OPTIONAL_HEADER.ImageBase
        exports: dict[str, int] = {}
        for export in pe.DIRECTORY_ENTRY_EXPORT.symbols:
            if export.name and b"AntiCheat" in export.name:
                exports[export.name.decode("ascii")] = base + export.address

        md = Cs(CS_ARCH_X86, CS_MODE_64)
        wrappers: dict[str, Any] = {}
        for name, va in sorted(exports.items(), key=lambda item: item[1]):
            if name not in EXPECTED_WRAPPERS:
                continue
            offset = pe.get_offset_from_rva(va - base)
            slot = None
            instruction = None
            for insn in md.disasm(raw[offset : offset + 0x80], va):
                if insn.mnemonic == "call" and insn.op_str.startswith(
                    "qword ptr [rax"
                ):
                    match = re.search(r"\+\s*(0x[0-9a-f]+|[0-9]+)", insn.op_str)
                    if match:
                        slot = int(match.group(1), 0)
                        instruction = f"{insn.mnemonic} {insn.op_str}"
                    break
            wrappers[name] = {
                "va": f"0x{va:X}",
                "vtable_slot": None if slot is None else f"0x{slot:X}",
                "instruction": instruction,
            }

        result: dict[str, Any] = {
            "path": str(path),
            "size": len(raw),
            "sha256": digest,
            "image_base": f"0x{base:X}",
            "anticheat_prefixed_export_count": len(exports),
            "selected_wrappers": wrappers,
            "literal_occurrence_counts": {
                needle.decode("ascii"): count_occurrences(raw, needle)
                for needle in LITERAL_PROBES
            },
        }

        if verify_pin:
            problems = []
            if digest != PINNED_SHA256:
                problems.append(f"SHA256 {digest} != {PINNED_SHA256}")
            if len(raw) != EXPECTED_SIZE:
                problems.append(f"size {len(raw)} != {EXPECTED_SIZE}")
            if len(exports) != EXPECTED_EXPORT_COUNT:
                problems.append(
                    f"AntiCheat export count {len(exports)} != {EXPECTED_EXPORT_COUNT}"
                )
            for name, (expected_va, expected_slot) in EXPECTED_WRAPPERS.items():
                actual = wrappers.get(name)
                if actual is None:
                    problems.append(f"missing export {name}")
                    continue
                if actual["va"] != f"0x{expected_va:X}":
                    problems.append(f"{name} VA {actual['va']} != 0x{expected_va:X}")
                if actual["vtable_slot"] != f"0x{expected_slot:X}":
                    problems.append(
                        f"{name} slot {actual['vtable_slot']} != 0x{expected_slot:X}"
                    )
            result["pin_verification"] = {
                "passed": not problems,
                "problems": problems,
            }
            if problems:
                raise ValueError("pinned EOSSDK verification failed: " + "; ".join(problems))
        return result
    finally:
        pe.close()


def audit_telemetry(key_path: Path, events_path: Path) -> dict[str, Any]:
    key_data = json.loads(key_path.read_text(encoding="utf-8-sig"))
    event_data = json.loads(events_path.read_text(encoding="utf-8-sig"))
    result: dict[str, Any] = {}

    for name, data in ((key_path.name, key_data), (event_data and events_path.name, event_data)):
        matches: list[dict[str, Any]] = []
        kicks: list[dict[str, Any]] = []

        def walk(value: Any, path: str = "$") -> None:
            if isinstance(value, dict):
                if value.get("EventName") == "Core.PlayerKicked":
                    kicks.append(
                        {
                            "values": {
                                field: value.get(field) for field in SAFE_KICK_FIELDS
                            }
                        }
                    )
                for key, child in value.items():
                    child_path = f"{path}.{key}"
                    is_event_name = (
                        key == "EventName"
                        and isinstance(child, str)
                        and KEY_RE.search(child) is not None
                    )
                    if KEY_RE.search(key) or is_event_name:
                        match: dict[str, Any] = {"path": child_path}
                        if key in {"EventName", "KickReason"} or path == "$.event_names":
                            match["value"] = child
                        else:
                            match["value_type"] = type(child).__name__
                        matches.append(match)
                    walk(child, child_path)
            elif isinstance(value, list):
                for index, child in enumerate(value):
                    walk(child, f"{path}[{index}]")

        walk(data)
        result[name] = {
            "matching_field_count": len(matches),
            "matching_fields": matches,
            "sanitized_player_kicked_records": kicks,
        }

    key_kicks = result[key_path.name]["sanitized_player_kicked_records"]
    event_count = event_data.get("event_names", {}).get("Core.PlayerKicked")
    if len(key_kicks) != 1 or event_count != 1:
        raise ValueError(
            f"expected one kick in both extracts; key={len(key_kicks)} counts={event_count}"
        )
    reason = key_kicks[0]["values"].get("KickReason")
    if reason != "PartyKickPlayerCheating":
        raise ValueError(f"unexpected KickReason {reason!r}")
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--eossdk", type=Path, default=PINNED_EOSSDK)
    parser.add_argument("--live-eossdk", type=Path)
    parser.add_argument(
        "--key-telemetry", type=Path, default=ROOT / "traces" / "EAC_Key_Telemetry.json"
    )
    parser.add_argument(
        "--event-telemetry",
        type=Path,
        default=ROOT / "traces" / "EAC_Telemetry_Events.json",
    )
    parser.add_argument(
        "--output", type=Path, default=ROOT / "extract" / "ban_kick_audit.json"
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        report: dict[str, Any] = {
            "schema_version": 1,
            "pinned_eossdk": audit_eossdk(args.eossdk, verify_pin=True),
            "telemetry": audit_telemetry(args.key_telemetry, args.event_telemetry),
        }
        if args.live_eossdk is not None:
            report["live_eossdk"] = audit_eossdk(args.live_eossdk, verify_pin=False)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8"
        )
    except (OSError, ValueError, json.JSONDecodeError, pefile.PEFormatError) as error:
        print(f"audit failed: {error}", file=sys.stderr)
        return 1

    pinned = report["pinned_eossdk"]
    kick_count = len(
        report["telemetry"][args.key_telemetry.name]["sanitized_player_kicked_records"]
    )
    print(
        f"PASS pinned={pinned['sha256']} exports={pinned['anticheat_prefixed_export_count']} "
        f"verified_wrappers={len(pinned['selected_wrappers'])} kicks={kick_count}"
    )
    if "live_eossdk" in report:
        live = report["live_eossdk"]
        print(f"INFO live={live['sha256']} size={live['size']}")
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
