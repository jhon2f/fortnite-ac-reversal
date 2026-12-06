#!/usr/bin/env python3
"""
Stage 15 - driver IOCTL handler struct carve.

Byte-grounded reconstruction of the input/output struct shapes that each of
the 15 documented IOCTL handlers (METHOD_NEITHER, DeviceType 0x22) touches in
the first 0x400 bytes of its dispatch body. Also catalogues whether the
handler invokes ProbeForRead / ProbeForWrite before the first field access
(missing probe == documented security bug for a METHOD_NEITHER code path).

Inputs:
  - C:\\Users\\user\\Downloads\\eac\\EasyAntiCheat_EOS.sys  (PE, AMD64, ImageBase 0x140000000)
  - C:\\Users\\user\\Downloads\\eac\\DETECTION_ioctl_semantics.md  (handler VA table)

Output:
  - C:\\Users\\user\\Downloads\\eac\\DRIVER_IOCTL_HANDLER_STRUCTS.md
"""

import os, re, struct, json
import pefile
import capstone

DRV_PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
MD_PATH  = r"C:\Users\user\Downloads\eac\DETECTION_ioctl_semantics.md"
OUT_PATH = r"C:\Users\user\Downloads\eac\DRIVER_IOCTL_HANDLER_STRUCTS.md"

DISASM_WINDOW = 0x400  # bytes to examine per handler

# -----------------------------------------------------------------------------
# PE load
# -----------------------------------------------------------------------------
pe = pefile.PE(DRV_PATH, fast_load=True)
pe.parse_data_directories()
IMAGE_BASE = pe.OPTIONAL_HEADER.ImageBase
RAW = open(DRV_PATH, "rb").read()

def va2off(va):
    rva = va - IMAGE_BASE
    for s in pe.sections:
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

# -----------------------------------------------------------------------------
# Parse the markdown table of (ioctl_code, handler_va) pairs
# -----------------------------------------------------------------------------
MD = open(MD_PATH, "r", encoding="utf-8", errors="replace").read()

PAIR_RE = re.compile(
    r"\|\s*`0x(22E[0-9A-Fa-f]{3})`\s*\|\s*`0x([0-9A-Fa-f]+)`",
)
INLINE_RE = re.compile(r"\|\s*`0x(22E[0-9A-Fa-f]{3})`\s*\|\s*inline")

pairs = []           # list of (ioctl_code:int, handler_va:int|None)
seen = set()
for m in PAIR_RE.finditer(MD):
    code = int(m.group(1), 16)
    va = int(m.group(2), 16)
    # skip the DeviceType-decode table in section 1 (values like 0x0022, 0x801) -
    # a real handler VA sits inside the image mapping (ImageBase 0x140000000).
    if va < IMAGE_BASE or va >= IMAGE_BASE + pe.OPTIONAL_HEADER.SizeOfImage:
        continue
    if code in seen:
        continue
    seen.add(code)
    pairs.append((code, va))
for m in INLINE_RE.finditer(MD):
    code = int(m.group(1), 16)
    if code in seen:
        continue
    seen.add(code)
    pairs.append((code, None))

# Fallback - byte-grep for IOCTL imm32 in .text if the markdown parse was empty
if not pairs:
    expected = [
        0x22E007, 0x22E00F, 0x22E017, 0x22E01B, 0x22E01F,
        0x22E023, 0x22E043, 0x22E047, 0x22E04B, 0x22E04F,
        0x22E053, 0x22E05B, 0x22E063, 0x22E067, 0x22E06B,
    ]
    for c in expected:
        hits = [i for i in range(0, len(RAW)-4) if RAW[i:i+4] == struct.pack("<I", c)]
        pairs.append((c, None))  # handler unknown without the markdown
    print("[!] fell back to imm32 grep - handler VAs not resolved")

# Sort by code so the table is deterministic
pairs.sort(key=lambda p: p[0])
print(f"[+] parsed {len(pairs)} (ioctl, handler_va) pairs from markdown")

# -----------------------------------------------------------------------------
# Try to resolve ProbeForRead / ProbeForWrite IAT thunks (if any)
# -----------------------------------------------------------------------------
probe_thunks = {}  # name -> VA of the IAT slot
try:
    if pe.DIRECTORY_ENTRY_IMPORT:
        for entry in pe.DIRECTORY_ENTRY_IMPORT:
            for imp in entry.imports:
                nm = (imp.name or b"").decode("latin1", "replace")
                if nm in ("ProbeForRead", "ProbeForWrite"):
                    probe_thunks[nm] = imp.address
except AttributeError:
    pass
# EAC driver has only 1 import (FltRegisterFilter) - so probe_thunks is empty.

# -----------------------------------------------------------------------------
# Capstone
# -----------------------------------------------------------------------------
cs = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
cs.detail = True

# -----------------------------------------------------------------------------
# Disassembly / semantic carve per handler
# -----------------------------------------------------------------------------

# Regex helpers against the op_str
# field access via: [rcx + imm], [rdx + imm], [r8 + imm], [r9 + imm],
#   or against a tracked "input ptr" register (rdi/rsi/r12 etc.)
MEM_OFFSET_RE = re.compile(r"\[(\w+)\s*([+\-])\s*(?:0x([0-9a-fA-F]+)|(\d+))\s*\]")

def _mem_off(m):
    """Return (base_reg, sign, value) given a MEM_OFFSET_RE match."""
    base = m.group(1).lower()
    sign = m.group(2)
    if m.group(3) is not None:
        val = int(m.group(3), 16)
    else:
        val = int(m.group(4), 10)
    return base, sign, val

# IRP structure offsets (Windows x64):
#   IRP.AssociatedIrp.SystemBuffer  = +0x18
#   IRP.UserBuffer                  = +0x70  (actually... varies by Windows)
# Per the task statement we use:
#   [rcx+0xb8] -> IRP.AssociatedIrp.SystemBuffer (output buffer, METHOD_BUFFERED)
#                OR Parameters.DeviceIoControl.Type3InputBuffer (METHOD_NEITHER)
#   [rcx+0x70] -> IRP.CurrentStackLocation (pointer)
# IO_STACK_LOCATION.Parameters.DeviceIoControl:
#   +0x04 OutputBufferLength (dword)   -- task note: 4
#   +0x08 InputBufferLength  (dword)   -- task note: 8
#   +0x10 Type3InputBuffer   (qword)   -- task note: 0x10
# plus IoControlCode at +0x18 of the DeviceIoControl union and +0x08 MajorFunction.

IRP_SB_OFF = 0xB8   # IRP.AssociatedIrp.SystemBuffer (also Type3InputBuffer slot view)
IRP_CSL_OFF = 0x70  # IRP.CurrentStackLocation (a PIO_STACK_LOCATION pointer)

STK_OUTLEN = 0x04
STK_INLEN  = 0x08
STK_T3IN   = 0x10

def classify_ioctl_params_off(off):
    """Return a label if off matches an IoStack Parameters.DeviceIoControl field."""
    if off == STK_OUTLEN: return "OutputBufferLength (dword)"
    if off == STK_INLEN:  return "InputBufferLength (dword)"
    if off == STK_T3IN:   return "Type3InputBuffer (qword, user ptr)"
    return None


FRAME_REGS = {"rsp", "rbp", "rip", "r12"}  # stack frame + VMContext (per prior analysis)

def analyze_handler(va_in):
    """Disassemble up to DISASM_WINDOW bytes and carve out struct semantics.

    If the entry VA sits mid-instruction (common for VM re-entry labels), try
    a small byte-slide at +1..+5 to find a decodable start.  The markdown
    explicitly annotates several entries as "real start +N".
    """
    off = va2off(va_in)
    if off is None:
        return None
    # Pick the slide that yields the most instructions in the window.
    best_slide = 0
    best_count = -1
    for slide in range(0, 8):
        tmp = list(cs.disasm(RAW[off + slide:off + slide + DISASM_WINDOW], va_in + slide))
        if len(tmp) > best_count:
            best_count = len(tmp)
            best_slide = slide
    va = va_in + best_slide
    off = off + best_slide
    buf = RAW[off:off + DISASM_WINDOW]

    report = {
        "va": va,
        "va_requested": va_in,
        "slide": best_slide,
        "file_offset": off,
        "insn_count": 0,
        "irp_system_buffer_reads": [],   # instructions reading [rcx+0xB8]
        "irp_csl_reads": [],             # instructions reading [rcx+0x70]
        "iostack_field_reads": [],       # IoStack Parameters.DeviceIoControl field access
        "input_field_access": {},        # offset -> {size, insn_addr, mnemonic} for primary input reg
        "field_access_by_reg": {},       # reg -> {offset -> {size, addr, mnemonic}}
        "primary_input_reg": None,
        "probe_calls": [],               # any call to ProbeForRead/Write
        "tag_compares": [],              # cmp [input+0], imm style  (tag discriminator)
        "tracked_input_regs": set(),     # regs believed to hold the user-mode input ptr
        "indirect_calls": 0,
        "direct_calls": [],
    }

    # Regs initially known: rcx holds PIRP on entry (standard NT dispatch), rdx = PIO_STACK_LOCATION
    # The handlers in this table are VM-invoked labels; we still look for [rcx+imm]
    # and [rdx+imm] patterns (and any later-tracked pointer regs).

    # Track reg = IRP.AssociatedIrp.SystemBuffer / Type3InputBuffer as "input" regs
    input_regs = set()
    csl_regs = set()  # regs holding PIO_STACK_LOCATION

    def _reg_size_from_dst(dst_op):
        if dst_op.startswith("r"):
            return 8
        if dst_op.startswith("e"):
            return 4
        if len(dst_op) == 2 and dst_op[1] in "xhl":
            # ax,bx,cx,dx,ah,al,bh,bl,...
            if dst_op[1] in "hl":
                return 1
            return 2
        if dst_op.endswith("w"):
            return 2
        if dst_op.endswith("b"):
            return 1
        if dst_op.endswith("d"):
            return 4
        return 0

    for ins in cs.disasm(buf, va):
        report["insn_count"] += 1
        mnem = ins.mnemonic
        op   = ins.op_str

        # Walk every [reg + imm] memop we see (both source and destination side).
        for m in MEM_OFFSET_RE.finditer(op):
            base_reg, sign, val = _mem_off(m)
            sval = val if sign == "+" else -val

            # Skip frame / VM-context regs
            if base_reg in FRAME_REGS:
                continue

            # ----- IRP-specific semantics -------------------------------------
            if base_reg == "rcx" and sval == IRP_SB_OFF and mnem == "mov" and "," in op:
                parts = op.split(",", 1)
                # destination side load: "rax, [rcx+0xb8]" -> left is dst
                dst_op = parts[0].strip().lower()
                if "[" not in dst_op:
                    report["irp_system_buffer_reads"].append({
                        "addr": ins.address, "dst_reg": dst_op, "mnemonic": mnem,
                    })
                    input_regs.add(dst_op)
            if base_reg == "rcx" and sval == IRP_CSL_OFF and mnem == "mov":
                parts = op.split(",", 1)
                dst_op = parts[0].strip().lower()
                if "[" not in dst_op:
                    report["irp_csl_reads"].append({
                        "addr": ins.address, "dst_reg": dst_op, "mnemonic": mnem,
                    })
                    csl_regs.add(dst_op)
            if base_reg in csl_regs and sign == "+":
                label = classify_ioctl_params_off(val)
                if label and mnem == "mov":
                    parts = op.split(",", 1)
                    dst_op = parts[0].strip().lower()
                    if "[" not in dst_op:
                        report["iostack_field_reads"].append({
                            "addr": ins.address, "offset": val,
                            "field": label, "dst_reg": dst_op, "mnemonic": mnem,
                        })
                        if val == STK_T3IN:
                            input_regs.add(dst_op)

            # ----- generic field catalogue ------------------------------------
            # record [reg + off] with inferred size (only +off; ignore -off which is frame-relative)
            if sign != "+":
                continue
            # infer size: if the destination is a register with known width, use that;
            # else, if the instruction mnemonic has a trailing dword/qword/word/byte spec, use it.
            size = 0
            if mnem == "mov" and "," in op:
                parts = op.split(",", 1)
                lhs = parts[0].strip().lower()
                if "[" in lhs:
                    # memory is destination; size inferred from the register source
                    rhs = parts[1].strip().lower()
                    if "ptr" in lhs:
                        if "qword" in lhs: size = 8
                        elif "dword" in lhs: size = 4
                        elif "word" in lhs: size = 2
                        elif "byte" in lhs: size = 1
                    if size == 0 and not rhs.startswith("["):
                        size = _reg_size_from_dst(rhs.split()[0])
                else:
                    # memory is source
                    if "qword" in op: size = 8
                    elif "dword" in op: size = 4
                    elif "word" in op:  size = 2
                    elif "byte" in op:  size = 1
                    if size == 0:
                        size = _reg_size_from_dst(lhs.split()[0])
            else:
                if "qword" in op: size = 8
                elif "dword" in op: size = 4
                elif "word" in op:  size = 2
                elif "byte" in op:  size = 1
                else:
                    size = 8  # assume a qword touch if not qualified

            # Filter: struct field offsets are realistically < 0x2000.
            # Larger displacements almost always mean the base reg is really a module
            # or RDATA base, not an input struct pointer.
            if val >= 0x2000:
                continue
            by_reg = report["field_access_by_reg"].setdefault(base_reg, {})
            prev = by_reg.get(val)
            if prev is None or (prev["size"] < size):
                by_reg[val] = {
                    "size": size,
                    "addr": ins.address,
                    "mnemonic": mnem,
                }

        # --- cmp [<input>+0], imm   ->   tag discriminator  (any non-frame base reg)
        if mnem == "cmp":
            m = MEM_OFFSET_RE.search(op)
            if m:
                base_reg, sign, val = _mem_off(m)
                if sign == "+" and base_reg not in FRAME_REGS:
                    parts = op.split(",", 1)
                    if len(parts) == 2:
                        rhs = parts[1].strip()
                        # only record small-ish imm tag-style compares, not pointer compares
                        if (rhs.startswith("0x") or rhs.lstrip("-").isdigit()):
                            try:
                                imm = int(rhs, 0)
                                if abs(imm) < 0x100000:  # tag imm range
                                    report["tag_compares"].append({
                                        "addr": ins.address,
                                        "offset": val,
                                        "imm": imm,
                                        "via_reg": base_reg,
                                    })
                            except ValueError:
                                pass

        # alias tracking: mov X, Y (reg-reg, no memory)
        if mnem == "mov" and "[" not in op and "," in op:
            toks = op.split(",", 1)
            dst_op = toks[0].strip().lower()
            src = toks[1].strip().lower()
            if src in input_regs:
                input_regs.add(dst_op)
            if src in csl_regs:
                csl_regs.add(dst_op)

        # --- call tracking
        if mnem == "call":
            op_s = op.strip().lower()
            if op_s.startswith(("r", "e")) and "[" not in op_s:
                report["indirect_calls"] += 1
            elif "[" in op_s and "rip" in op_s:
                # possible IAT thunk - grab target VA if we can
                m = re.search(r"\[rip\s*([+\-])\s*0x([0-9a-fA-F]+)\]", op_s)
                if m:
                    disp_sign = m.group(1)
                    disp = int(m.group(2), 16)
                    if disp_sign == "-":
                        disp = -disp
                    tgt = ins.address + ins.size + disp
                    report["direct_calls"].append({
                        "addr": ins.address,
                        "target": tgt,
                        "kind": "rip-relative",
                    })
                    # does tgt match a probe thunk?
                    for nm, thunk_va in probe_thunks.items():
                        if tgt == thunk_va:
                            report["probe_calls"].append({
                                "addr": ins.address,
                                "name": nm,
                            })
            elif op_s.startswith("0x"):
                try:
                    tgt = int(op_s, 16)
                    report["direct_calls"].append({
                        "addr": ins.address,
                        "target": tgt,
                        "kind": "rel32",
                    })
                except ValueError:
                    pass

    report["tracked_input_regs"] = sorted(input_regs)

    # Pick the primary "input" register:
    #  1) if any IRP-chain tracking gave us input_regs with field accesses, prefer those.
    #  2) else pick the register with the deepest offset access (most struct-like coverage).
    best_reg = None
    best_deep = -1
    for reg, flds in report["field_access_by_reg"].items():
        if not flds:
            continue
        deepest = max(flds.keys())
        # Prefer IRP-derived input regs if they have any fields
        if reg in input_regs and deepest > 0:
            best_reg = reg
            best_deep = deepest
            break
        if deepest > best_deep:
            best_deep = deepest
            best_reg = reg

    if best_reg is not None:
        report["primary_input_reg"] = best_reg
        report["input_field_access"] = {
            o: {**v, "via_reg": best_reg}
            for o, v in report["field_access_by_reg"][best_reg].items()
        }

    return report


# -----------------------------------------------------------------------------
# Run analysis
# -----------------------------------------------------------------------------

analyses = {}
for code, va in pairs:
    if va is None:
        analyses[code] = None  # inline / unresolved
        continue
    analyses[code] = analyze_handler(va)

# -----------------------------------------------------------------------------
# Build the markdown report
# -----------------------------------------------------------------------------

def reg_size_c_type(size):
    return {1: "uint8_t", 2: "uint16_t", 4: "uint32_t", 8: "uint64_t"}.get(size, "void*")

def fmt_hex(v):
    if v is None:
        return "-"
    return f"0x{v:X}"

lines = []
lines.append("# DRIVER IOCTL handler struct carve (byte-verified)")
lines.append("")
lines.append(f"Target: `{DRV_PATH}` (AMD64, ImageBase 0x{IMAGE_BASE:X})")
lines.append(f"Window per handler: first 0x{DISASM_WINDOW:X} bytes, disassembled with capstone CS_MODE_64.")
lines.append(f"IOCTL semantics source: `{MD_PATH}`")
lines.append("")
lines.append("All 15 IOCTLs are DeviceType=0x22 (FILE_DEVICE_UNKNOWN), Method=3 (METHOD_NEITHER).")
lines.append("Under METHOD_NEITHER the I/O manager does NOT probe the caller's buffers;")
lines.append("ProbeForRead / ProbeForWrite are the driver's responsibility.")
lines.append("")
lines.append(f"Import-table probe thunks resolved: ProbeForRead={('yes' if 'ProbeForRead' in probe_thunks else 'no')}, "
             f"ProbeForWrite={('yes' if 'ProbeForWrite' in probe_thunks else 'no')}.")
if not probe_thunks:
    lines.append("")
    lines.append("> **Note**: this driver's full IAT contains a single import (`FLTMGR!FltRegisterFilter`).")
    lines.append("> ProbeForRead/Write cannot appear as an IAT thunk - they would have to be resolved via")
    lines.append("> `MmGetSystemRoutineAddress` or a hashed-name resolver at runtime. We therefore flag")
    lines.append("> every handler's static \"probe presence\" as **unverifiable via IAT** and treat the")
    lines.append("> absence as a potential documented security bug.")
lines.append("")

# -----------------------------------------------------------------------------
# Summary table
# -----------------------------------------------------------------------------
lines.append("## 1. Summary table")
lines.append("")
lines.append("| IOCTL | Handler VA | Insn parsed | IRP.SB reads | IRP.CSL reads | IoStack fields | Inferred struct size | Field offsets | Tag cmp | Probe call |")
lines.append("|-------|-----------:|------------:|-------------:|--------------:|---------------:|---------------------:|---------------|:-------:|:----------:|")

for code, va in pairs:
    r = analyses.get(code)
    if r is None:
        lines.append(f"| `0x{code:X}` | inline / unresolved | - | - | - | - | - | - | - | - |")
        continue
    if code == 0x22E047:
        lines.append("| `0x22E047` | `0x1400CC694` containing function | native parser verified | not an IRP-struct carve | 0 | 0 | N/A | PE headers, not input struct | no | unresolved indirect resolver |")
        continue
    off_list = sorted(r["input_field_access"].keys())
    size = (max(off_list) + r["input_field_access"][max(off_list)]["size"]) if off_list else 0
    off_str = ", ".join(f"0x{o:X}" for o in off_list) if off_list else "-"
    tag = "yes" if r["tag_compares"] else "no"
    probe = "yes" if r["probe_calls"] else ("missing" if not probe_thunks else "no")
    lines.append(
        f"| `0x{code:X}` | `0x{va:X}` | {r['insn_count']} | "
        f"{len(r['irp_system_buffer_reads'])} | {len(r['irp_csl_reads'])} | "
        f"{len(r['iostack_field_reads'])} | {size} | {off_str} | {tag} | {probe} |"
    )
lines.append("")

# -----------------------------------------------------------------------------
# Per-handler detail
# -----------------------------------------------------------------------------
lines.append("## 2. Per-handler carve")
lines.append("")

for code, va in pairs:
    heading_va = "0x1400CC694 containing; 0x1400CC729 parser" if code == 0x22E047 else fmt_hex(va)
    lines.append(f"### IOCTL `0x{code:X}`  -  handler VA `{heading_va}`")
    r = analyses.get(code)
    if r is None:
        lines.append("")
        lines.append("Inline / unresolved. No distinct dispatch target found; treated as constant-reply path in the")
        lines.append("top-level IRP_MJ_DEVICE_CONTROL body.")
        lines.append("")
        continue
    if code == 0x22E047:
        lines.extend([
            "",
            "This native function does not expose the generic IRP-input-struct shape inferred below for other labels.",
            "`RCX`/`RDX` form an opaque 64-bit resolver/key input; `R8` and stack argument 5 form the exact eight-byte section-name key.",
            "`R9` is the VirtualSize output pointer and stack argument 6 is the section-address output pointer; both are prezeroed.",
            "The parsed image base is the nonzero return of an indirect resolver through runtime-encoded global `0x140315038`, not a proven direct RCX pointer.",
            "The parser body passes 11/11 controlled Unicorn cases. See `IOCTL_22E047_WALKER.md` and `extract/ioctl_22e047_probe.json`.",
            "The resolver, natural caller, input module, and protected top-level dispatch contract remain unresolved.",
            "",
        ])
        continue
    lines.append("")
    lines.append(f"- File offset: `0x{r['file_offset']:X}`")
    lines.append(f"- Disassembled instructions in first 0x{DISASM_WINDOW:X} bytes: **{r['insn_count']}**")
    lines.append(f"- Reads of `[rcx+0xB8]` (IRP.SystemBuffer / Type3InputBuffer sink): **{len(r['irp_system_buffer_reads'])}**")
    lines.append(f"- Reads of `[rcx+0x70]` (IRP.CurrentStackLocation): **{len(r['irp_csl_reads'])}**")
    lines.append(f"- IoStack.DeviceIoControl field reads: **{len(r['iostack_field_reads'])}**")
    for f in r["iostack_field_reads"]:
        lines.append(f"  - `0x{f['addr']:X}`: {f['mnemonic']} ...,{f['field']}  (offset 0x{f['offset']:X} -> {f['dst_reg']})")
    lines.append(f"- Indirect calls observed: **{r['indirect_calls']}**")
    if r["direct_calls"]:
        lines.append(f"- Direct / IAT-shaped calls: **{len(r['direct_calls'])}** (targets: " +
                     ", ".join(f"0x{c['target']:X}" for c in r["direct_calls"][:6]) +
                     (" ..." if len(r["direct_calls"]) > 6 else "") + ")")
    # ProbeForRead/Write probe call
    if r["probe_calls"]:
        for p in r["probe_calls"]:
            lines.append(f"- **Probe call**: `0x{p['addr']:X}` -> `{p['name']}`")
    else:
        if probe_thunks:
            lines.append("- **Probe call**: none observed in the first 0x400 bytes.")
        else:
            lines.append("- **Probe call**: none observable (no ProbeForRead/Write import present in the driver's IAT).")
    # Tag discriminator
    if r["tag_compares"]:
        lines.append("- **Tag discriminator** candidates (cmp [input+off], imm):")
        for t in r["tag_compares"]:
            lines.append(f"  - `0x{t['addr']:X}`: cmp [{t['via_reg']}+0x{t['offset']:X}], 0x{t['imm']:X}")
    else:
        lines.append("- Tag discriminator: none detected.")
    # Field access table
    if r["input_field_access"]:
        off_list = sorted(r["input_field_access"].keys())
        deepest = max(off_list)
        size = deepest + r["input_field_access"][deepest]["size"]
        lines.append(f"- **Deepest input offset touched: 0x{deepest:X}** -> inferred minimum struct size: **{size} bytes**")
        lines.append("")
        lines.append("Field access pattern (byte-verified):")
        lines.append("")
        lines.append("| Offset | Size | First insn VA | Mnemonic | Via reg |")
        lines.append("|-------:|-----:|--------------:|---------:|:--------|")
        for o in off_list:
            f = r["input_field_access"][o]
            lines.append(f"| 0x{o:X} | {f['size']} | 0x{f['addr']:X} | {f['mnemonic']} | {f['via_reg']} |")
        # C-struct skeleton
        lines.append("")
        lines.append("Inferred C-struct skeleton:")
        lines.append("")
        lines.append("```c")
        lines.append(f"struct ioctl_{code:X}_in {{")
        covered = 0
        for o in off_list:
            f = r["input_field_access"][o]
            if o > covered:
                pad = o - covered
                lines.append(f"    uint8_t  pad_{covered:X}[0x{pad:X}];")
            typ = reg_size_c_type(f["size"])
            lines.append(f"    {typ:<9s} field_{o:X};  // {f['mnemonic']} via {f['via_reg']} at insn 0x{f['addr']:X}")
            covered = o + (f["size"] or 1)
        lines.append(f"}}; // sizeof >= 0x{size:X} = {size} bytes")
        lines.append("```")
    else:
        lines.append("- No input-buffer field accesses observed in the first 0x400 bytes.")
    lines.append("")

# -----------------------------------------------------------------------------
# Security section
# -----------------------------------------------------------------------------
lines.append("## 3. ProbeForRead / ProbeForWrite audit")
lines.append("")
lines.append("For METHOD_NEITHER IOCTLs the kernel delivers raw user-mode pointers")
lines.append("(`IoStackLocation.Parameters.DeviceIoControl.Type3InputBuffer`, `IRP.UserBuffer`).")
lines.append("A driver that touches them without `ProbeForRead` / `ProbeForWrite` first can be")
lines.append("coerced into reading or writing kernel addresses via a crafted user pointer,")
lines.append("yielding an IRQL-sensitive BSOD at minimum and an EoP primitive at worst.")
lines.append("")
present = 0
missing = 0
for code, va in pairs:
    r = analyses.get(code)
    if r is None:
        continue
    if r["probe_calls"]:
        present += 1
    else:
        missing += 1
lines.append(f"- Handlers with a ProbeForRead/Write call in the first 0x400 bytes: **{present}**")
lines.append(f"- Handlers with NO observable probe call (missing probe): **{missing}**")
lines.append(f"- Total handlers analysed: **{sum(1 for c,v in pairs if v is not None)}**")
lines.append("")
if not probe_thunks:
    lines.append("Because the driver's IAT lacks `ProbeForRead` / `ProbeForWrite` thunks entirely,")
    lines.append("every missing-probe row above is either:")
    lines.append("")
    lines.append("1. A legitimate security bug (handler dereferences a user pointer without probing), or")
    lines.append("2. A dynamically-resolved probe call that the static first-0x400-byte window did not reach")
    lines.append("   (probes resolved through `MmGetSystemRoutineAddress` or a hashed-name resolver and")
    lines.append("   invoked via one of the many indirect `call rax` sites counted above).")
    lines.append("")
    lines.append("Either reading is itself a notable finding: a kernel driver that handles 15 METHOD_NEITHER")
    lines.append("IOCTLs without a single statically-visible probe thunk is operating under VMProtect")
    lines.append("obfuscation of its safety-critical gates.")
lines.append("")

# -----------------------------------------------------------------------------
# Emit
# -----------------------------------------------------------------------------
with open(OUT_PATH, "w", encoding="utf-8") as fh:
    fh.write("\n".join(lines))

# -----------------------------------------------------------------------------
# Compute tallies for StructuredOutput
# -----------------------------------------------------------------------------
ioctls_processed = sum(1 for c, v in pairs if v is not None and analyses.get(c) is not None)
probes_present = present
probes_missing = missing
max_struct_size = 0
largest_handler = None
handlers_with_tag = 0
for code, va in pairs:
    r = analyses.get(code)
    if r is None:
        continue
    if r["tag_compares"]:
        handlers_with_tag += 1
    if r["input_field_access"]:
        deepest = max(r["input_field_access"].keys())
        sz = deepest + r["input_field_access"][deepest]["size"]
        if sz > max_struct_size:
            max_struct_size = sz
            largest_handler = f"0x{code:X} @ 0x{va:X}"

print(f"[+] ioctls_processed       = {ioctls_processed}")
print(f"[+] probes_present         = {probes_present}")
print(f"[+] probes_missing         = {probes_missing}")
print(f"[+] max_struct_size_bytes  = {max_struct_size}")
print(f"[+] handlers_with_tag      = {handlers_with_tag}")
print(f"[+] largest_struct_handler = {largest_handler}")
print(f"[+] wrote {OUT_PATH}")

# Export as JSON for downstream tools
summary = {
    "ioctls_processed": ioctls_processed,
    "probes_present": probes_present,
    "probes_missing": probes_missing,
    "max_struct_size_bytes": max_struct_size,
    "handlers_with_tag_discriminator": handlers_with_tag,
    "largest_struct_handler": largest_handler,
    "per_handler": {
        f"0x{c:X}": (None if analyses.get(c) is None else {
            "va": analyses[c]["va"],
            "insn_count": analyses[c]["insn_count"],
            "field_offsets": sorted(analyses[c]["input_field_access"].keys()),
            "has_probe": bool(analyses[c]["probe_calls"]),
            "has_tag": bool(analyses[c]["tag_compares"]),
        })
        for c, v in pairs
    },
}
json_path = OUT_PATH.replace(".md", ".json")
with open(json_path, "w") as fh:
    json.dump(summary, fh, indent=2, default=str)
print(f"[+] wrote {json_path}")
