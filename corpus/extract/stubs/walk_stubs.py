import pefile, capstone, struct, sys, json

PATH = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(PATH, fast_load=True)
image_base = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
md.detail = True

STUBS = [
    0x18000a9ee,
    0x180004550,
    0x1800045a0,
    0x180005440,
    0x180007e90,
    0x1800180a0,
    0x180001420,
    0x18000df30,
    0x180013840,
]

def read_u64(va):
    off = va - image_base
    return struct.unpack_from("<Q", data, off)[0]

def disas_from(va, max_insns=40):
    off = va - image_base
    out = []
    for i, ins in enumerate(md.disasm(data[off:off+200], va)):
        if i >= max_insns: break
        out.append(ins)
    return out

def classify(ins_list):
    movabs_k = []
    imul_regs = []
    rip_rel_reads = []
    callee_regs = []
    sub_adds = []
    disp_rel = []
    for ins in ins_list:
        s = f"{ins.mnemonic} {ins.op_str}"
        if ins.mnemonic == "movabs":
            # extract imm
            for op in ins.operands:
                if op.type == capstone.x86.X86_OP_IMM:
                    movabs_k.append((ins.address, hex(op.imm & 0xFFFFFFFFFFFFFFFF)))
        if ins.mnemonic == "imul":
            # imul reg, reg[, imm] or imul reg, [rip+..]
            if len(ins.operands) >= 2:
                for op in ins.operands:
                    if op.type == capstone.x86.X86_OP_REG:
                        imul_regs.append(ins.reg_name(op.reg))
                imul_regs.append(f"@{hex(ins.address)}:{s}")
        # [rip+disp]
        for op in ins.operands:
            if op.type == capstone.x86.X86_OP_MEM:
                base = op.mem.base
                if base and ins.reg_name(base) == "rip":
                    tgt = ins.address + ins.size + op.mem.disp
                    rip_rel_reads.append((hex(ins.address), s, hex(tgt & 0xFFFFFFFFFFFFFFFF), hex(op.mem.disp & 0xFFFFFFFFFFFFFFFF)))
        if ins.mnemonic == "call":
            for op in ins.operands:
                if op.type == capstone.x86.X86_OP_REG:
                    callee_regs.append((hex(ins.address), ins.reg_name(op.reg)))
                elif op.type == capstone.x86.X86_OP_IMM:
                    callee_regs.append((hex(ins.address), hex(op.imm & 0xFFFFFFFFFFFFFFFF)))
        if ins.mnemonic == "jmp":
            for op in ins.operands:
                if op.type == capstone.x86.X86_OP_IMM:
                    callee_regs.append((hex(ins.address), "jmp "+hex(op.imm & 0xFFFFFFFFFFFFFFFF)))
        if ins.mnemonic in ("sub","add","xor"):
            sub_adds.append((hex(ins.address), s))
    return dict(movabs_k=movabs_k, imul_regs=imul_regs, rip_rel_reads=rip_rel_reads, callee_regs=callee_regs, sub_add_xor=sub_adds)

results = {}
for stub in STUBS:
    try:
        ins_list = disas_from(stub, max_insns=80)
    except Exception as e:
        results[hex(stub)] = {"error": str(e)}
        continue
    text = []
    for ins in ins_list:
        text.append(f"0x{ins.address:x}: {ins.mnemonic:8s} {ins.op_str}")
        # stop at ret / unconditional jmp outside this stub
        if ins.mnemonic == "ret":
            break
        if ins.mnemonic == "jmp":
            break
    c = classify(ins_list[:len(text)])
    # dump qword at any rip-rel reads (base-table candidates)
    for i,(ia,s,tgt,disp) in enumerate(c["rip_rel_reads"][:8]):
        tv = int(tgt,16)
        try:
            q = read_u64(tv)
            c["rip_rel_reads"][i] = (ia, s, tgt, disp, "qword="+hex(q))
        except Exception as e:
            c["rip_rel_reads"][i] = (ia, s, tgt, disp, f"err:{e}")
    results[hex(stub)] = {"disas": text, "classify": c}

print(json.dumps(results, indent=2, default=str))
