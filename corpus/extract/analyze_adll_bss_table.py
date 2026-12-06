#!/usr/bin/env python3
"""Resolve the captured post-b() adll BSS pointer table into code targets."""

from __future__ import annotations

import json
import struct
from pathlib import Path

import pefile

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "traces" / "adll_loaded_v2.manifest.json"
IMAGE_PATH = ROOT / "traces" / "adll_loaded_v2.image.bin"
BSS_PATH = ROOT / "tools" / "dumps" / "adll_bss_after_b.bin"
FUNCTIONS_PATH = ROOT / "extract" / "fn_dossier" / "adll_functions.json"
DEEP_PATH = ROOT / "extract" / "fn_dossier" / "adll_deep.json"
OUTPUT_JSON = ROOT / "extract" / "adll_bss_pointer_table.json"
OUTPUT_MD = ROOT / "ADLL_BSS_POINTER_TABLE.md"


def qwords(data: bytes) -> list[int]:
    count = len(data) // 8
    return list(struct.unpack(f"<{count}Q", data[: count * 8]))


def main() -> int:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    base = int(manifest["module"]["base_va"], 16)
    size = manifest["module"]["size"]
    image = IMAGE_PATH.read_bytes()
    bss = BSS_PATH.read_bytes()
    functions = json.loads(FUNCTIONS_PATH.read_text(encoding="utf-8"))
    deep = json.loads(DEEP_PATH.read_text(encoding="utf-8"))
    pe = pefile.PE(str(ROOT / "EasyAntiCheat.packed (1).dll"), fast_load=True)
    try:
        def section(rva: int) -> tuple[str, bool]:
            for sec in pe.sections:
                if sec.VirtualAddress <= rva < sec.VirtualAddress + max(
                    sec.Misc_VirtualSize, sec.SizeOfRawData
                ):
                    name = sec.Name.rstrip(b"\x00").decode("ascii", "replace") or "<unnamed>"
                    return name, bool(sec.Characteristics & 0x20000000)
            return "<outside>", False

        roots = []
        code_targets: dict[int, dict[str, object]] = {}
        for index, value in enumerate(qwords(bss)):
            if not base <= value < base + size:
                continue
            rva = value - base
            section_name, _ = section(rva)
            nested = []
            for nested_index, nested_value in enumerate(qwords(image[rva : rva + 64])):
                if not base <= nested_value < base + size:
                    continue
                nested_rva = nested_value - base
                nested_section, executable = section(nested_rva)
                record = {
                    "offset": f"0x{nested_index * 8:X}",
                    "rva": f"0x{nested_rva:X}",
                    "section": nested_section,
                }
                nested.append(record)
                if executable:
                    code_targets[nested_rva] = {
                        "va": f"0x{0x180000000 + nested_rva:X}",
                        "rva": f"0x{nested_rva:X}",
                    }
            roots.append(
                {
                    "bss_offset": f"0x{index * 8:X}",
                    "target_rva": f"0x{rva:X}",
                    "target_section": section_name,
                    "nested_module_pointers": nested,
                }
            )

        functions = {key.lower(): value for key, value in functions.items()}
        deep = {key.lower(): value for key, value in deep.items()}
        for rva, target in code_targets.items():
            key = f"0x{0x180000000 + rva:X}".lower()
            metadata = functions.get(key)
            if metadata:
                target["size"] = metadata.get("size")
                target["end"] = metadata.get("end")
                target["inferred_semantic"] = metadata.get("inferred_semantic")
            deep_metadata = deep.get(key)
            if deep_metadata:
                target["direct_call_count"] = len(deep_metadata.get("direct_calls_out", []))
                target["direct_calls_out"] = deep_metadata.get("direct_calls_out", [])
                target["iat_refs"] = deep_metadata.get("iat_refs", [])
                target["string_refs_count"] = deep_metadata.get("string_refs_count", 0)
        report = {
            "manifest": str(MANIFEST_PATH),
            "runtime_base": f"0x{base:X}",
            "root_pointer_count": len(roots),
            "code_target_count": len(code_targets),
            "roots": roots,
            "code_targets": [code_targets[rva] for rva in sorted(code_targets)],
            "scope": (
                "Pointer graph in one captured synthetic host after export b(). "
                "Membership in this table does not prove primary-blob consumption."
            ),
        }
        if len(roots) != 7 or len(code_targets) != 16:
            raise ValueError(
                f"unexpected pointer graph cardinality {len(roots)}/{len(code_targets)}"
            )
        OUTPUT_JSON.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

        lines = [
            "# adll post-b() BSS pointer table",
            "",
            "Evidence: `tools/dumps/adll_bss_after_b.bin` and the fully mapped",
            "`traces/adll_loaded_v2.image.bin` capture. Runtime base is "
            f"`0x{base:X}`; pointers are reported as image-relative RVAs to remain",
            "ASLR-independent.",
            "",
            "## Root pointers",
            "",
            "| BSS offset | Target RVA | Section | Nested module pointers |",
            "|---:|---:|---|---:|",
        ]
        for root in roots:
            lines.append(
                f"| `{root['bss_offset']}` | `{root['target_rva']}` | "
                f"`{root['target_section']}` | {len(root['nested_module_pointers'])} |"
            )
        lines += [
            "",
            "Seven roots resolve to four `.rdata` tables and three zero `.data`",
            "objects. Following the `.rdata` entries yields 16 unique executable",
            "targets. The zero `.data` objects have no pointers in the captured 64-byte",
            "window. This is a pointer graph, not a claim that every target is a vtable",
            "or that any one consumes the primary blob.",
            "",
            "## Executable targets",
            "",
            "| VA | Function size | Existing inferred label | Direct calls | IAT refs |",
            "|---:|---:|---|---:|---:|",
        ]
        for target in report["code_targets"]:
            lines.append(
                f"| `{target['va']}` | {target.get('size', '?')} | "
                f"`{target.get('inferred_semantic', '?')}` | "
                f"{target.get('direct_call_count', '?')} | {len(target.get('iat_refs', []))} |"
            )
        lines += [
            "",
            "Deep metadata is normalized case-insensitively and included in the JSON.",
            "`0x18008E986` references CloseHandle/SetEvent/UnmapViewOfFile, supporting",
            "a cleanup role. `0x18008F1B6` references preflight/environment strings and",
            "LoadLibrary/GetModuleHandleW. Neither role establishes primary-blob access.",
            "Examined direct-call targets are internal helpers rather than import thunks.",
            "",
            "The large target `0x18008F1B6` has numerous preflight/error-string",
            "references in `ADLL_ALL_UNIQUE_STRINGS.md`; that supports a preflight",
            "role, not blob-consumer attribution. The other labels come from the",
            "existing `adll_functions.json` heuristic and are not promoted to proof.",
            "",
            "No direct primary-blob read is established by this pointer graph. The",
            "natural consumer remains unresolved; these 16 targets are candidates for",
            "input-driven replay, not a completed cipher map.",
            "",
            "Reproduce: `python extract/analyze_adll_bss_table.py`.",
            "",
        ]
        OUTPUT_MD.write_text("\n".join(lines), encoding="utf-8")
        print(f"PASS roots={len(roots)} code_targets={len(code_targets)}")
        print(f"wrote {OUTPUT_JSON} and {OUTPUT_MD}")
        return 0
    finally:
        pe.close()


if __name__ == "__main__":
    raise SystemExit(main())
