import pefile, struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
p = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.dll"
pe = pefile.PE(p, fast_load=True)
ib = pe.OPTIONAL_HEADER.ImageBase
data = pe.get_memory_mapped_image()
md = Cs(CS_ARCH_X86, CS_MODE_64)

def scan(fn_lo, fn_hi, label):
    print(f"\n=== {label} 0x{fn_lo:x}-0x{fn_hi:x} ===")
    off = fn_lo - ib
    code = data[off:off+(fn_hi-fn_lo)]
    for insn in md.disasm(code, fn_lo):
        if insn.mnemonic in ("cmp","test","mov") and ",0x" in insn.op_str:
            # Accept only immediates that look like magics or sizes
            try:
                # Pull last immediate
                parts = insn.op_str.split(",")
                imm = parts[-1].strip()
                if imm.startswith("0x"):
                    v = int(imm,16)
                    if 0x20 <= v <= 0xFFFFFFFF and v not in (0xff,0xffff,0xffffffff) and v > 0xFF:
                        print(f"  @0x{insn.address:x} {insn.mnemonic} {insn.op_str}  [imm=0x{v:x}={v}]")
            except: pass

scan(0x1801cc138, 0x1801cdcb8, "game_bin_opener_candidate")
scan(0x1800fb2d2, 0x1800fc078, "error_formatter")
