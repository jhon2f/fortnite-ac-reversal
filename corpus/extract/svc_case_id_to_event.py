#!/usr/bin/env python3
"""
svc_case_id_to_event.py — Stage 1b of the endgame roadmap.

Reads svc's event dispatcher at 0x00413440 and recovers:
 (1) case_id (event-enum value) → event_name — the switch table binding;
 (2) every E8 caller of the wrapper fn 0x00425570 (the single public entry
     to the 24-event emit path), with the concrete event-id argument value
     at each call site recovered by back-walking from the call to the
     nearest `push imm8` / `push imm32` within the caller's prologue window.

Output: C:\\Users\\user\\Downloads\\eac\\SVC_CASE_ID_TO_EVENT_MAP.md
"""
from __future__ import annotations
import os, struct, sys
import pefile
import capstone

SVC = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
OUT = r"C:\Users\user\Downloads\eac\SVC_CASE_ID_TO_EVENT_MAP.md"

DISPATCHER = 0x00413440
DISPATCHER_SIZE = 0x400      # body fits in <0x400 bytes (last producer site is at +0x38b)
WRAPPER_FN    = 0x00425570   # the one direct caller of the dispatcher
WRAPPER_CALLSITE_OF_DISPATCHER = 0x004267a8

# 24 producer sites (from Stage 1 output) → event short name
PRODUCER_SITE_TO_EVENT = {
    0x00413497: "DriverInitResult",
    0x004134e6: "GameTerminationAbnormal",
    0x00413523: "Theia",
    0x0041356b: "GameApplicationError",
    0x0041359d: "DriverUnloadDuration",
    0x004135da: "SandboxProcess",
    0x0041360e: "Launch",
    0x00413636: "Bugcheck",
    0x0041364d: "GameTrust",
    0x00413664: "BugcheckDetailed",
    0x00413683: "ValidateError",
    0x0041369a: "NetworkProtocol",
    0x004136b1: "DriverInitTime",
    0x004136c8: "SandboxEventInfoFile",
    0x004136ea: "TestValue",
    0x00413701: "BadOSVersion",
    0x00413718: "GameException",
    0x0041372f: "ServiceUpdateFailed",
    0x00413751: "SandboxInfo",
    0x00413765: "ChunkFailure",
    0x00413779: "AbnormalShutdown",
    0x00413798: "IntegrityViolation",
    0x004137b7: "GameHardError",
    0x004137cb: "Undefined",
}


def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        if base <= va < base + s.SizeOfRawData:
            return s, base
    return None, None


def read_range(pe, raw, va, n):
    s, base = section_of(pe, va)
    if not s: return b""
    off = s.PointerToRawData + (va - base)
    return raw[off:off + n]


def find_e8_callers(pe, raw, target):
    """Return all `call rel32` sites targeting `target` across exec sections."""
    callers = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000): continue
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        L = len(body)
        for i in range(L - 4):
            if body[i] != 0xE8: continue
            rel = struct.unpack_from("<i", body, i + 1)[0]
            tgt = base + i + 5 + rel
            if tgt == target:
                callers.append(base + i)
    return callers


def disasm_at(md, pe, raw, va, nbytes):
    bod = read_range(pe, raw, va, nbytes)
    return list(md.disasm(bod, va))


def enumerate_switch(md, pe, raw):
    """Walk the dispatcher body and emit (case_id, jump_target) pairs.

    The dispatcher has the pattern:
        mov eax, [arg2]
        ... nested range checks ...
        cmp eax, <imm>
        je  <case_target>         (or jg/jle for range splits)
    plus inline `movups xmm0, [event_va]` in each case body.

    We capture every (cmp eax, imm; je rel32) pair, resolve the je target,
    and if that target is within DISPATCHER_SIZE of the function start, we
    search forward from it for the first `movups xmm0, [imm32]` — that
    imm32 == event_va, so case_id is bound to an event name via the
    PRODUCER_SITE_TO_EVENT table.
    """
    insns = disasm_at(md, pe, raw, DISPATCHER, DISPATCHER_SIZE)
    case_pairs = []
    last_cmp_imm = None
    for insn in insns:
        if insn.mnemonic == "cmp" and insn.op_str.startswith("eax,"):
            # "cmp eax, 0x10" → extract imm
            try:
                imm = int(insn.op_str.split(",", 1)[1].strip(), 0)
                last_cmp_imm = imm
            except ValueError:
                last_cmp_imm = None
        elif insn.mnemonic == "je" and last_cmp_imm is not None:
            tgt = int(insn.op_str, 0)
            case_pairs.append((last_cmp_imm, tgt))
            last_cmp_imm = None
    # Resolve each je_target to the event via the first `movups xmm0, [imm32]`
    # inside it. The producer-site we already know is INSIDE the case block;
    # a case block starts at the je target and runs <= 0x30 bytes before the
    # movups appears.
    bound = []
    for case_id, tgt in case_pairs:
        # Scan forward up to 0x40 bytes for a movups producer site
        bod = read_range(pe, raw, tgt, 0x40)
        md.detail = False
        evt_name = None
        site_va = None
        for ins in md.disasm(bod, tgt):
            if ins.mnemonic in ("movups", "movaps", "movdqa", "movdqu"):
                # op_str = "xmm0, xmmword ptr [0x4b0bc7]"
                os_s = ins.op_str
                lb = os_s.rfind("[")
                rb = os_s.rfind("]")
                if lb < 0 or rb < 0: continue
                try:
                    _ = int(os_s[lb+1:rb], 0)
                except ValueError:
                    continue
                # Find the producer site that this instruction represents
                # — site_va of the stub entry in PRODUCER_SITE_TO_EVENT is
                # the instruction VA itself.
                if ins.address in PRODUCER_SITE_TO_EVENT:
                    evt_name = PRODUCER_SITE_TO_EVENT[ins.address]
                    site_va = ins.address
                    break
                else:
                    # Nearest known producer site within ±0x20
                    for psite, pname in PRODUCER_SITE_TO_EVENT.items():
                        if abs(psite - ins.address) <= 0x20:
                            evt_name = pname + f" (~)"
                            site_va = psite
                            break
                    if evt_name: break
        bound.append((case_id, tgt, site_va, evt_name))
    return bound


def extract_call_arg(md, pe, raw, call_va, back=0x40):
    """Return the imm value pushed as the event-id arg right before `call_va`.

    svc.exe is i386 cdecl / stdcall-ish; the event-id arg is pushed onto the
    stack. We disasm backwards up to `back` bytes and return the last
    `push imm8` / `push imm32` instruction that immediately precedes the call.
    """
    bod = read_range(pe, raw, call_va - back, back + 8)
    insns = list(md.disasm(bod, call_va - back))
    # The call instruction should be at the END; find the last `push imm`
    # that appears before it.
    last_push = None
    for ins in insns:
        if ins.address >= call_va:
            break
        if ins.mnemonic == "push":
            os_s = ins.op_str.strip()
            try:
                v = int(os_s, 0)
                last_push = (ins.address, v)
            except ValueError:
                # push register / push [mem] — not an immediate; still record
                # it in case there's no imm push and we want to note it
                last_push = (ins.address, os_s)
    return last_push


def main() -> int:
    if not os.path.exists(SVC):
        print(f"[err] {SVC} not found"); return 2
    raw = open(SVC, "rb").read()
    pe = pefile.PE(SVC, fast_load=True)
    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

    print("[+] enumerating dispatcher switch at 0x{:08x} ...".format(DISPATCHER))
    bound = enumerate_switch(md, pe, raw)
    print(f"    recovered {len(bound)} (case_id, je_target, event) triples")

    print("[+] walking E8 callers of wrapper fn 0x{:08x} ...".format(WRAPPER_FN))
    wrapper_callers = find_e8_callers(pe, raw, WRAPPER_FN)
    print(f"    found {len(wrapper_callers)} call sites into the wrapper")

    arg_at_caller = []
    for c in wrapper_callers:
        push = extract_call_arg(md, pe, raw, c)
        arg_at_caller.append((c, push))

    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# svc.exe — case-id → event name + wrapper callsite arg map\n\n")
        fh.write("Built by `extract/svc_case_id_to_event.py`. Dispatcher "
                 f"`0x{DISPATCHER:08x}` wrapped by fn `0x{WRAPPER_FN:08x}`; "
                 f"the dispatcher is called exactly once from inside the "
                 f"wrapper (at `0x{WRAPPER_CALLSITE_OF_DISPATCHER:08x}`).\n\n")

        fh.write("## Case-table (compare-and-jump chain)\n\n")
        fh.write("| case_id | `cmp eax, imm` je-target | first producer site in case | event |\n")
        fh.write("|---:|---|---|---|\n")
        for case_id, tgt, site, evt in bound:
            site_s = f"`0x{site:08x}`" if site else "`<not found>`"
            evt_s = f"`AntiCheat.*.{evt}`" if evt else "_?_"
            fh.write(f"| {case_id} | `0x{tgt:08x}` | {site_s} | {evt_s} |\n")
        fh.write("\n")

        fh.write(f"## Callers of wrapper fn `0x{WRAPPER_FN:08x}` "
                 f"(the public entry to the 24-event emit path)\n\n")
        fh.write("The imm pushed immediately before each call is the event-id "
                 "argument. Cross-reference against the case-table above to "
                 "resolve which AntiCheat.* event this detection site emits.\n\n")
        fh.write(f"Total callers: **{len(wrapper_callers)}**\n\n")
        fh.write("| caller VA | last `push` before call | resolved event (if imm) |\n")
        fh.write("|---|---|---|\n")
        case_map = {c: e for c, _, _, e in bound}
        for c, push in arg_at_caller:
            if push is None:
                fh.write(f"| `0x{c:08x}` | _no push found in ±0x40_ | — |\n")
                continue
            paddr, pval = push
            if isinstance(pval, int):
                evt = case_map.get(pval, "?")
                fh.write(f"| `0x{c:08x}` | `push 0x{pval:x}` @ `0x{paddr:08x}` | `{evt}` |\n")
            else:
                fh.write(f"| `0x{c:08x}` | `push {pval}` @ `0x{paddr:08x}` | _non-imm — trace needed_ |\n")
        fh.write("\n## Reproducibility\n\n```bash\npython svc_case_id_to_event.py\n```\n")

    print(f"[+] wrote {OUT}")
    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
