#!/usr/bin/env python3
"""Audit delegated EAC IOCTL labels against the current PE's native CFG.

The labels are protected dispatch continuations, not assumed VMENTER sites.
For labels covered by RUNTIME_FUNCTION data, linear decoding from the recorded
function start establishes whether the label is also a normal instruction
boundary. A mid-instruction label can still be an intentional protected entry;
it cannot be lifted as a fresh VMENTER with zeroed register context.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"
OUT_MD = ROOT / "IOCTL_ENTRY_ALIGNMENT_AUDIT.md"
OUT_JSON = ROOT / "extract" / "ioctl_entry_alignment_audit.json"
BASE = 0x140000000

# Source: extract/public_refs/bishop_appendices_device-control.md.
# These are protected continuation labels, not asserted native ABI entrypoints.
HANDLERS = {
    0x22E007: 0xC79C0,
    0x22E00F: 0xCA4A3,
    0x22E017: 0xCAEC2,
    0x22E01B: 0xCB391,
    0x22E01F: 0xCB637,
    0x22E023: 0xCC32F,
    0x22E047: 0xCC729,
    0x22E04B: 0x576E6,
    0x22E04F: 0xCD26C,
    0x22E053: 0xCD4FA,
    0x22E05B: 0xCD89E,
    0x22E063: 0xCDD2E,
    0x22E067: 0xCE12D,
    0x22E06B: 0xCE405,
}


def fmt_insn(insn) -> str:
    return f"{insn.mnemonic} {insn.op_str}".strip()


def main() -> None:
    raw = DRIVER.read_bytes()
    sha256 = hashlib.sha256(raw).hexdigest().upper()
    pe = pefile.PE(data=raw)
    assert pe.OPTIONAL_HEADER.ImageBase == BASE
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXCEPTION"]
    ])
    runtime_functions = [
        (entry.struct.BeginAddress, entry.struct.EndAddress)
        for entry in pe.DIRECTORY_ENTRY_EXCEPTION
    ]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    rows = []

    for ioctl, rva in HANDLERS.items():
        containing = next(
            ((begin, end) for begin, end in runtime_functions if begin <= rva < end),
            None,
        )
        row = {
            "ioctl": f"0x{ioctl:08X}",
            "label_rva": f"0x{rva:X}",
            "label_va": f"0x{BASE + rva:X}",
            "bytes_at_label": raw[pe.get_offset_from_rva(rva):pe.get_offset_from_rva(rva) + 16].hex(),
            "pdata": None,
            "alignment": "no_pdata",
        }
        if containing is not None:
            begin, end = containing
            instructions = list(md.disasm(pe.get_data(begin, end - begin), BASE + begin))
            exact = next((insn for insn in instructions if insn.address == BASE + rva), None)
            covering = next(
                (insn for insn in instructions if insn.address < BASE + rva < insn.address + insn.size),
                None,
            )
            row["pdata"] = {
                "begin_rva": f"0x{begin:X}",
                "end_rva": f"0x{end:X}",
                "label_offset": f"0x{rva - begin:X}",
            }
            if exact is not None:
                row["alignment"] = "instruction_start"
                row["decoded_at_label"] = fmt_insn(exact)
            elif covering is not None:
                next_insn = next(
                    (insn for insn in instructions if insn.address == covering.address + covering.size),
                    None,
                )
                row["alignment"] = "mid_instruction"
                row["covering_instruction"] = {
                    "va": f"0x{covering.address:X}",
                    "bytes": covering.bytes.hex(),
                    "text": fmt_insn(covering),
                    "label_byte_offset": BASE + rva - covering.address,
                }
                if next_insn is not None:
                    row["next_aligned_instruction"] = {
                        "va": f"0x{next_insn.address:X}",
                        "text": fmt_insn(next_insn),
                    }
            else:
                row["alignment"] = "not_reached_by_linear_decode"
        rows.append(row)

    OUT_JSON.write_text(json.dumps({
        "driver_sha256": sha256,
        "source": "extract/public_refs/bishop_appendices_device-control.md",
        "rows": rows,
    }, indent=2) + "\n", encoding="utf-8")

    mid = sum(row["alignment"] == "mid_instruction" for row in rows)
    exact = sum(row["alignment"] == "instruction_start" for row in rows)
    no_pdata = sum(row["alignment"] == "no_pdata" for row in rows)
    lines = [
        "# EAC IOCTL Entry-Alignment Audit",
        "",
        f"Driver SHA256: `{sha256}`",
        "",
        "Source labels: `extract/public_refs/bishop_appendices_device-control.md`.",
        "These are protected dispatch continuations, **not VMENTER addresses**.",
        "",
        "## Result",
        "",
        f"- `{mid}` labels land inside an instruction in their containing PDATA function.",
        f"- `{exact}` label is a normal instruction start (`0x22E047`).",
        f"- `{no_pdata}` labels have no containing PDATA entry and are marked unresolved here.",
        "- A mid-instruction label can be an intentional protected entry, but a fresh VMPLift run from it with zeroed/unrelated state is not semantic proof.",
        "",
        "## Per-IOCTL evidence",
        "",
        "| IOCTL | Label | PDATA parent | Alignment | Native instruction covering label |",
        "|---|---:|---|---|---|",
    ]
    for row in rows:
        parent = "none"
        if row["pdata"]:
            parent = f"`{row['pdata']['begin_rva']}..{row['pdata']['end_rva']}`"
        covering = row.get("covering_instruction")
        cover_text = "—"
        if covering:
            cover_text = f"`{covering['va']}: {covering['text']}` (label +{covering['label_byte_offset']})"
        lines.append(
            f"| `{row['ioctl']}` | `{row['label_va']}` | {parent} | "
            f"`{row['alignment']}` | {cover_text} |"
        )

    lines += [
        "",
        "## Corrections forced by this audit",
        "",
        "1. `0x22E00F` is source label RVA `0xCA4A3`, not `0xC74A3`.",
        "2. `0x22E017 + 1` (`0x1400CAEC3`) remains inside the `movabs rax, ...` at `0x1400CAEBC`; it is not an alignment fix.",
        "3. `IOCTL_HANDLER_PATHS.md` direct traces are quarantined as unseeded protected-entry decodes. Their zero-unknown counts do not establish IOCTL semantics.",
        "4. `0x22E023` (`0xCC32F`) and `0x22E04B` (`0x576E6`) need protected-state evidence; absence of PDATA alone does not make them VMENTER sites.",
        "",
        "## Next valid experiment",
        "",
        "Replay the top-level dispatcher with same-epoch live globals and the source ABI, or capture delegated-entry register/stack state dynamically. Do not restart VMPLift at these labels with a fabricated VIP seed.",
        "",
        "Machine-readable evidence: `extract/ioctl_entry_alignment_audit.json`.",
        "",
    ]
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] wrote {OUT_MD.name} and {OUT_JSON.relative_to(ROOT)}")
    print(f"[+] mid_instruction={mid} instruction_start={exact} no_pdata={no_pdata}")


if __name__ == "__main__":
    main()
