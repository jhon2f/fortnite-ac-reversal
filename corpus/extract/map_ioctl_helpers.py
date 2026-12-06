#!/usr/bin/env python3
"""Map unresolved EAC IOCTL handlers to native helper call targets."""
from pathlib import Path
import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

ROOT = Path(__file__).resolve().parent.parent
DRIVER = ROOT / "EasyAntiCheat_EOS.sys"

HANDLERS = {
    0x22E007: 0xC79C0, 0x22E017: 0xCAEC3, 0x22E01B: 0xCB391,
    0x22E01F: 0xCB637, 0x22E023: 0xCC32F, 0x22E04F: 0xCD26C,
    0x22E053: 0xCD4FA, 0x22E05B: 0xCD89E, 0x22E063: 0xCDD2E,
    0x22E067: 0xCE12D, 0x22E06B: 0xCE405,
}

HELPERS = {
    0x14027BF40: "memmove",
    0x14027C200: "memset",
    0x14027BE40: "memcmp",
    0x140248220: "SafeDispatch_PreserveFlags",
    0x1402482A0: "SafeDispatch_UserCallback",
}

pe = pefile.PE(str(DRIVER), fast_load=True)
base = pe.OPTIONAL_HEADER.ImageBase
raw = DRIVER.read_bytes()
md = Cs(CS_ARCH_X86, CS_MODE_64)

lines = [
    "# EAC IOCTL Handler — Native Helper Map",
    "",
    "| IOCTL | Handler VA | Native helper calls |",
    "|---|---|---|",
]

for code, rva in HANDLERS.items():
    off = pe.get_offset_from_rva(rva)
    calls = []
    for ins in md.disasm(raw[off:off + 0x400], base + rva):
        if ins.mnemonic != "call":
            continue
        target = None
        if ins.op_str.startswith("0x"):
            try:
                target = int(ins.op_str, 16)
            except ValueError:
                pass
        if target:
            calls.append(f"`0x{target:X}` ({HELPERS.get(target, 'unknown')})")
    lines.append(f"| `0x{code:X}` | `0x{base + rva:X}` | {', '.join(calls) if calls else 'none in first 0x400 bytes'} |")

out = ROOT / "IOCTL_HELPER_MAP.md"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"[+] wrote {out}")
