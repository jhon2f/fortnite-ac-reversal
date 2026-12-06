import struct
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

BDLL = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll"
with open(BDLL,"rb") as f: data = f.read()
pe_off = struct.unpack_from("<I", data, 0x3C)[0]
image_base = struct.unpack_from("<Q", data, pe_off+24+24)[0]
nsec = struct.unpack_from("<H", data, pe_off+6)[0]
szOptHdr = struct.unpack_from("<H", data, pe_off+20)[0]
sections_off = pe_off + 24 + szOptHdr
secs=[]
for i in range(nsec):
    e = sections_off + i*40
    name = data[e:e+8].rstrip(b'\x00').decode(errors='replace')
    vsize = struct.unpack_from("<I", data, e+8)[0]
    vaddr = struct.unpack_from("<I", data, e+12)[0]
    rsize = struct.unpack_from("<I", data, e+16)[0]
    raddr = struct.unpack_from("<I", data, e+20)[0]
    secs.append((name,vaddr,vsize,raddr,rsize))

def va_to_off(va):
    rva = va - image_base
    for n,v,vs,r,rs in secs:
        if v <= rva < v + max(vs,rs):
            return r + (rva - v)
    return None

fn_start_va = 0x1800fb2d2
fn_end_va   = 0x1800fc078
off0 = va_to_off(fn_start_va)
sz = fn_end_va - fn_start_va
code = data[off0:off0+sz]
print(f"Disassembling 0x{fn_start_va:x}..0x{fn_end_va:x} ({sz} bytes)")

md = Cs(CS_ARCH_X86, CS_MODE_64)
md.detail = False

# Grab all LEA instructions and their RIP-relative targets
leas = []
for i in md.disasm(code, fn_start_va):
    if i.mnemonic == "lea":
        # Parse op_str like "rcx, qword ptr [rip + 0x12345]" or "[rip - 0x..]"
        op = i.op_str
        if "rip" in op:
            try:
                # Last hex number is disp
                idx = op.find("rip")
                tail = op[idx+3:]
                # strip ] and spaces
                tail = tail.rstrip(" ]")
                # Extract sign and value
                sign = 1
                if "+" in tail: parts = tail.split("+"); hex_s = parts[1].strip()
                elif "-" in tail: parts = tail.split("-"); hex_s = parts[1].strip(); sign = -1
                else: continue
                val = int(hex_s, 16) * sign
                target_va = i.address + i.size + val
                leas.append((i.address, target_va, i.op_str))
            except Exception as ex:
                pass

print(f"LEA RIP-rel count: {len(leas)}")

def read_wide_at(va, maxlen=128):
    off = va_to_off(va)
    if off is None: return None
    s = data[off:off+maxlen*2]
    out = []
    i=0
    while i+1 < len(s):
        ch = s[i] | (s[i+1]<<8)
        if ch == 0: break
        if 0x20 <= ch < 0x7f: out.append(chr(ch))
        else: out.append("?")
        i += 2
    return "".join(out)

def read_ascii_at(va, maxlen=128):
    off = va_to_off(va)
    if off is None: return None
    s = data[off:off+maxlen]
    idx = s.find(b"\x00")
    if idx < 0: idx = len(s)
    try: return s[:idx].decode("ascii")
    except: return None

for va_src, va_tgt, opstr in leas:
    w = read_wide_at(va_tgt)
    a = read_ascii_at(va_tgt)
    # Decide: prefer ASCII if it is longer & printable
    a_ok = a is not None and len(a) >= 3 and all(32 <= ord(c) < 127 for c in a)
    w_ok = w is not None and len(w) >= 3 and "?" not in w
    if a_ok and len(a) >= (len(w) if w else 0):
        kind = "A"; s = a
    elif w_ok:
        kind = "W"; s = w
    elif a_ok:
        kind = "A"; s = a
    else:
        kind = "?"; s = f"W={w!r} A={a!r}"
    if len(s) > 80: s = s[:80] + "..."
    print(f"  src=0x{va_src:x} -> 0x{va_tgt:x} [{kind}] {s!r}")
