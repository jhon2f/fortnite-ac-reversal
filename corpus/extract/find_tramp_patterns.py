#!/usr/bin/env python3
"""Search for various VMP trampoline exit patterns in driver.sys."""
import pefile, re

PATH = r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.sys"
pe = pefile.PE(PATH, fast_load=True)
IB = pe.OPTIONAL_HEADER.ImageBase
text = next(s for s in pe.sections if s.Name.rstrip(b"\x00") == b".text")
td = text.get_data()

patterns = {
    # Task's suggested pattern
    "lea[rsp-0x1C0]+call+and15+sub8+jmp": rb"\x48\x8D\xA4\x24\x40\xFE\xFF\xFF\xE8.{4}\x48\x83\xE4\xF0\x48\x83\xEC\x08\xE9",
    # Just the lea rsp,[rsp-0x1C0]
    "lea rsp,[rsp-0x1C0]": rb"\x48\x8D\xA4\x24\x40\xFE\xFF\xFF",
    # and rsp,-16 + sub rsp,8 + jmp (likely tail)
    "and rsp,-16 + sub rsp,8 + jmp": rb"\x48\x83\xE4\xF0\x48\x83\xEC\x08\xE9",
    # and rsp,-16 + sub rsp,8 + call
    "and rsp,-16 + sub rsp,8 + call": rb"\x48\x83\xE4\xF0\x48\x83\xEC\x08\xE8",
    # jmp rbx (dispatcher)
    "jmp rbx": rb"\xFF\xE3",
    # xchg rax,qword [rsp]; ret (VMP spoof return)
    "xchg [rsp],rax + ret": rb"\x48\x87\x04\x24\xC3",
    # push rN; ret trampoline
    "ret only": rb"\xC3",
    # movabs rax, imm64 + xchg [rsp], rax + ret  (VMP returns)
    "movabs rax, Q + push rax + ret": rb"\x48\xB8.{8}\x50\xC3",
    # lea rsp,[rsp+N]; xchg [rsp],reg; ret pattern
    "lea rsp + push + ret": rb"\x48\x8D\xA4\x24.{4}\x50\xC3",
    "pushfq": rb"\x9C",
    "popfq":  rb"\x9D",
}

for name, pat in patterns.items():
    hits = re.findall(pat, td, flags=re.DOTALL)
    print(f"{name:50s} {len(hits)}")
