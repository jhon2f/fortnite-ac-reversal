"""Stage 64 - BDLL VMP-aware SEH router fn 0x18008ccd2 deep carve.

Context
-------
Stage 53 (`BDLL_FUNCTIONAL_SYSCALLS_DETECTION_MAP.md`) identified
fn **0x18008ccd2** as the central VMP-aware SEH router of bdll: it
hosts **7 FUNCTIONAL** `NtContinue`-grade syscalls
(0x18008e768, 0x18008f334, 0x18008f44f, 0x18008f56c, 0x18008f7f6,
0x18008f913, 0x18008fa31) and - per Stage 44 - a further ~7 VMP-SEH
scaffold sites, giving ~14 internal `0f 05` sites.

This stage reverses the fn:
  1. Disasm 0x18008ccd2 for up to 0x600 bytes.
  2. Classify prolog / frame layout / callee-saved pushes.
  3. Locate every `0f 05` within the body, carve its 40-byte
     pre-context (reg setup) and 40-byte post-context (return handling
     / exit path).
  4. Pair raise-exception sites with continuation sites by proximity +
     reg-set.
  5. Scan every bdll `E8` (near-call) across the image, plus every
     `FF 15` + rip-rel data ptr, to count direct callers of 0x18008ccd2.
  6. Emit BDLL_SEH_ROUTER_DEEP.md with disasm head + per-site table +
     caller table + semantic role.

Image: `EasyAntiCheat_EOS.dll`, AMD64, VMP build, ImageBase 0x180000000.
"""
from __future__ import annotations

import json
import struct
from pathlib import Path

from capstone import Cs, CS_ARCH_X86, CS_MODE_64

BDLL = Path(r"C:/Users/user/Downloads/eac/EasyAntiCheat_EOS.dll")
OUT = Path(r"C:/Users/user/Downloads/eac/BDLL_SEH_ROUTER_DEEP.md")
SSN_JSON = Path(r"C:/Users/user/Downloads/eac/extract/bdll_ssn_constfold.json")

IMAGE_BASE = 0x180000000
FN_VA = 0x18008ccd2
# Stage 53 noted the task spec "up to 0x600"; however the enclosing
# .pdata RUNTIME_FUNCTION for 0x18008ccd2 is ~0x2d70 bytes and the 7
# functional NtContinue sites live between 0x18008e768..0x18008fa31 i.e.
# ~0x1a96..0x2d5f past the fn start.  To cover every internal `0f 05`
# we carve the whole .pdata range.
CARVE_MAX = 0x3000


# ---------------------------------------------------------------------------
# PE helpers (minimal, pure stdlib)
# ---------------------------------------------------------------------------

def load_pe(path: Path):
    data = path.read_bytes()
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    nsec = struct.unpack_from("<H", data, pe_off + 6)[0]
    sz_opt = struct.unpack_from("<H", data, pe_off + 20)[0]
    sec_off = pe_off + 24 + sz_opt
    sections = []
    for i in range(nsec):
        e = sec_off + i * 40
        name = data[e:e + 8].rstrip(b"\x00").decode(errors="replace")
        vsize = struct.unpack_from("<I", data, e + 8)[0]
        vaddr = struct.unpack_from("<I", data, e + 12)[0]
        rsize = struct.unpack_from("<I", data, e + 16)[0]
        raddr = struct.unpack_from("<I", data, e + 20)[0]
        sections.append({"name": name, "vsize": vsize, "vaddr": vaddr,
                         "rsize": rsize, "raddr": raddr})
    return data, sections


def va_to_foff(sections, va):
    rva = va - IMAGE_BASE
    for s in sections:
        if s["vaddr"] <= rva < s["vaddr"] + max(s["vsize"], s["rsize"]):
            delta = rva - s["vaddr"]
            if delta < s["rsize"]:
                return s["raddr"] + delta
    return None


def foff_to_va(sections, foff):
    for s in sections:
        if s["raddr"] <= foff < s["raddr"] + s["rsize"]:
            return IMAGE_BASE + s["vaddr"] + (foff - s["raddr"])
    return None


def get_text_section(sections):
    for s in sections:
        if s["name"] == ".text":
            return s
    return None


def load_pdata(data, sections):
    for s in sections:
        if s["name"] != ".pdata":
            continue
        entries = []
        raddr, rsize = s["raddr"], s["rsize"]
        for off in range(raddr, raddr + rsize - 11, 12):
            a = struct.unpack_from("<I", data, off)[0]
            b = struct.unpack_from("<I", data, off + 4)[0]
            if a == 0 and b == 0:
                break
            entries.append((a, b))
        entries.sort()
        return entries
    return []


# ---------------------------------------------------------------------------
# Disasm pass over the router fn
# ---------------------------------------------------------------------------

def disasm_fn(data, sections, fn_va, length):
    foff = va_to_foff(sections, fn_va)
    if foff is None:
        raise RuntimeError(f"fn VA {fn_va:#x} not in any section")
    blob = data[foff:foff + length]
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    insns = list(md.disasm(blob, fn_va))
    return insns, blob


def classify_prolog(insns):
    """Walk the first ~40 insns looking for callee-saved pushes + sub rsp."""
    pushes = []
    sub_rsp = None
    frame_size = 0
    first_ret = None
    for i, insn in enumerate(insns[:60]):
        if insn.mnemonic == "push":
            pushes.append((hex(insn.address), insn.op_str))
        if insn.mnemonic == "sub" and insn.op_str.startswith("rsp,"):
            try:
                frame_size = int(insn.op_str.split(",")[1].strip(), 16)
                sub_rsp = (hex(insn.address), frame_size)
            except Exception:
                pass
            break
    for insn in insns:
        if insn.mnemonic == "ret":
            first_ret = hex(insn.address)
            break
    return {"pushes": pushes, "sub_rsp": sub_rsp,
            "frame_size": frame_size, "first_ret": first_ret}


# ---------------------------------------------------------------------------
# Syscall-site carve
# ---------------------------------------------------------------------------

def find_syscall_sites(insns):
    """Return list of (idx_in_insns, insn) for every `syscall` (0f 05)."""
    out = []
    for i, insn in enumerate(insns):
        # `syscall` mnemonic is 'syscall' in capstone
        if insn.mnemonic == "syscall":
            out.append((i, insn))
    return out


def context_window(insns, idx, pre=12, post=6):
    lo = max(0, idx - pre)
    hi = min(len(insns), idx + post + 1)
    return insns[lo:hi]


def summarise_pre(window, idx_in_window):
    """Classify register setup in the `pre` slice preceding a syscall."""
    reg_sets = {}  # dst_reg -> last op_str
    for insn in window[:idx_in_window]:
        if insn.mnemonic == "mov":
            parts = insn.op_str.split(",", 1)
            if len(parts) == 2:
                dst = parts[0].strip()
                src = parts[1].strip()
                if dst in {"eax", "rax", "r10", "rdx", "r8", "r9", "rcx",
                           "ecx", "edx", "r10d", "r8d", "r9d"}:
                    reg_sets[dst] = src
        if insn.mnemonic in {"xor", "lea"}:
            parts = insn.op_str.split(",", 1)
            if len(parts) == 2:
                dst = parts[0].strip()
                src = parts[1].strip()
                if dst in {"eax", "rax", "r10", "rdx", "r8", "r9", "rcx"}:
                    reg_sets[dst] = f"{insn.mnemonic} {src}"
    return reg_sets


def summarise_post(window, idx_in_window):
    """Return the first branching / exit insn after a syscall."""
    exit_insn = None
    for insn in window[idx_in_window + 1:]:
        if insn.mnemonic in {"ret", "jmp", "call"}:
            exit_insn = (insn.mnemonic, insn.op_str, hex(insn.address))
            break
        if insn.mnemonic.startswith("j") and insn.mnemonic != "jmp":
            exit_insn = (insn.mnemonic, insn.op_str, hex(insn.address))
            break
    return exit_insn


def classify_syscall_api(reg_sets):
    """Guess the Nt* API from the eax/r10 setup pre-syscall.

    VMP masks the SSN; many sites compute eax via chained XORs inside the
    windowed code. We only observe the last `mov eax, ...` value.  Flag
    whether the setup looks like classic NtContinue (eax=0x43, rcx=CONTEXT,
    rdx=TestAlert) vs NtRaiseException (eax=0x171, r10=exception-record).
    """
    eax = reg_sets.get("eax") or reg_sets.get("rax")
    # These are heuristic markers; VMP obfuscates eax at the site.
    if eax and ("0x43" in eax or "43h" in eax):
        return "NtContinue?"
    if eax and ("0x171" in eax or "171h" in eax):
        return "NtRaiseException?"
    return "VMP-obfuscated"


# ---------------------------------------------------------------------------
# Scan .text for callers of fn_va: E8 disp32 + FF 15 rip-rel ptr
# ---------------------------------------------------------------------------

def find_e8_callers(data, sections, fn_va):
    """Return list of VA where `E8 disp32` + 5 bytes lands on fn_va."""
    text = get_text_section(sections)
    if text is None:
        return []
    base = text["raddr"]
    size = text["rsize"]
    callers = []
    for off in range(base, base + size - 5):
        if data[off] != 0xE8:
            continue
        disp = struct.unpack_from("<i", data, off + 1)[0]
        site_va = foff_to_va(sections, off)
        tgt = site_va + 5 + disp
        if tgt == fn_va:
            callers.append(site_va)
    return callers


def find_jmp_callers(data, sections, fn_va):
    """E9 disp32 (jmp rel32) that lands on fn_va -> tail-call caller."""
    text = get_text_section(sections)
    if text is None:
        return []
    base = text["raddr"]
    size = text["rsize"]
    out = []
    for off in range(base, base + size - 5):
        if data[off] != 0xE9:
            continue
        disp = struct.unpack_from("<i", data, off + 1)[0]
        site_va = foff_to_va(sections, off)
        tgt = site_va + 5 + disp
        if tgt == fn_va:
            out.append(site_va)
    return out


def find_qword_ptr_refs(data, sections, fn_va):
    """.rdata/.data qword == fn_va => an indirect caller table entry."""
    out = []
    for s in sections:
        if s["name"] not in {".rdata", ".data", ".pdata"}:
            continue
        base = s["raddr"]
        size = s["rsize"]
        for off in range(base, base + size - 7, 8):
            q = struct.unpack_from("<Q", data, off)[0]
            if q == fn_va:
                dva = IMAGE_BASE + s["vaddr"] + (off - base)
                out.append((s["name"], hex(dva)))
    return out


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    data, sections = load_pe(BDLL)
    pdata = load_pdata(data, sections)
    print(f"[+] loaded {BDLL.name}, {len(sections)} sections, "
          f"{len(pdata)} .pdata entries")

    # Enclosing .pdata entry for our fn
    rva = FN_VA - IMAGE_BASE
    fn_pdata = None
    for s, e in pdata:
        if s <= rva < e:
            fn_pdata = (s, e)
            break
    fn_size = (fn_pdata[1] - fn_pdata[0]) if fn_pdata else CARVE_MAX
    carve_len = min(CARVE_MAX, fn_size)
    print(f"[+] fn 0x{FN_VA:x} pdata={fn_pdata}, carving {carve_len:#x}")

    insns, blob = disasm_fn(data, sections, FN_VA, carve_len)
    print(f"[+] disasmd {len(insns)} insns")

    prolog = classify_prolog(insns)
    print(f"[+] prolog: {prolog}")

    syscall_sites = find_syscall_sites(insns)
    print(f"[+] {len(syscall_sites)} syscall sites inside fn body")

    # Load SSN constfold labels so we can tell which 7 sites are functional
    ssn_db = {}
    if SSN_JSON.exists():
        j = json.loads(SSN_JSON.read_text())
        for row in j.get("sites", []):
            try:
                ssn_db[int(row["va"], 16)] = row
            except Exception:
                pass

    # Known functional 7 (from Stage 53)
    FUNCTIONAL_7 = {
        0x18008e768, 0x18008f334, 0x18008f44f, 0x18008f56c,
        0x18008f7f6, 0x18008f913, 0x18008fa31,
    }

    site_rows = []
    for idx, insn in syscall_sites:
        window = context_window(insns, idx, pre=14, post=8)
        pos_in_win = next(j for j, w in enumerate(window) if w.address == insn.address)
        reg_sets = summarise_pre(window, pos_in_win)
        exit_insn = summarise_post(window, pos_in_win)
        va = insn.address
        ssn_row = ssn_db.get(va)
        site_rows.append({
            "va": va,
            "functional": va in FUNCTIONAL_7,
            "reg_sets": reg_sets,
            "exit": exit_insn,
            "api_guess": classify_syscall_api(reg_sets),
            "ssn_row": ssn_row,
            "window_start": window[0].address,
            "window_end": window[-1].address,
        })

    print(f"[+] {sum(1 for r in site_rows if r['functional'])} FUNCTIONAL sites tagged")

    # Raise/Continue pairing: scan for `int 29h`-like raise markers and
    # pair each functional NtContinue with the nearest preceding synth-raise.
    # Under VMP the raise is often an `int 2eh` / `ud2` / explicit
    # NtRaiseException; we approximate by labelling each NtContinue with
    # the nearest preceding syscall inside the same window.
    pair_rows = []
    all_syscall_vas = [r["va"] for r in site_rows]
    for r in site_rows:
        if not r["functional"]:
            continue
        # Find nearest preceding syscall (any), dist < 0x200 bytes
        pre_candidates = [v for v in all_syscall_vas if v < r["va"] and r["va"] - v < 0x200]
        pair_rows.append({
            "continue_va": r["va"],
            "pre_sites": pre_candidates,
            "nearest_pre": pre_candidates[-1] if pre_candidates else None,
        })

    # Callers - into exact entrypoint 0x18008ccd2
    e8_callers = find_e8_callers(data, sections, FN_VA)
    e9_callers = find_jmp_callers(data, sections, FN_VA)
    qref_callers = find_qword_ptr_refs(data, sections, FN_VA)

    # Also scan for E8/E9 targeting ANY byte inside the fn body - this
    # separates external entry callers (E8 into 0x18008ccd2) from
    # internal flattened jumps (E9 inside the body).
    text = get_text_section(sections)
    fn_lo = FN_VA
    fn_hi = FN_VA + fn_size
    e8_into_body = []
    e9_into_body = []
    if text is not None:
        for off in range(text["raddr"], text["raddr"] + text["rsize"] - 5):
            b = data[off]
            if b not in (0xE8, 0xE9):
                continue
            disp = struct.unpack_from("<i", data, off + 1)[0]
            site_va = foff_to_va(sections, off)
            tgt = site_va + 5 + disp
            if fn_lo <= tgt < fn_hi:
                # Skip the pair that is itself inside the body (an
                # internal flattening jump) when counting "external"
                # callers.
                external = not (fn_lo <= site_va < fn_hi)
                row = (site_va, tgt, tgt - fn_lo, external)
                if b == 0xE8:
                    e8_into_body.append(row)
                else:
                    e9_into_body.append(row)
    e8_into_body_external = [r for r in e8_into_body if r[3]]
    e9_into_body_external = [r for r in e9_into_body if r[3]]
    e9_internal_jumps = [r for r in e9_into_body if not r[3]]
    print(f"[+] E8 into ANY body byte: {len(e8_into_body)} "
          f"(external: {len(e8_into_body_external)})")
    print(f"[+] E9 into ANY body byte: {len(e9_into_body)} "
          f"(external: {len(e9_into_body_external)}, "
          f"internal flattening: {len(e9_internal_jumps)})")

    # movabs rax, imm64 with imm64 inside fn body
    movabs_refs = []
    if text is not None:
        for off in range(text["raddr"], text["raddr"] + text["rsize"] - 10):
            if data[off] == 0x48 and data[off + 1] in (0xB8, 0xB9, 0xBA,
                                                        0xBB, 0xBC, 0xBD,
                                                        0xBE, 0xBF):
                imm = struct.unpack_from("<Q", data, off + 2)[0]
                if fn_lo <= imm < fn_hi:
                    site = foff_to_va(sections, off)
                    movabs_refs.append((site, imm))
    print(f"[+] movabs rax, imm64 referencing fn body: {len(movabs_refs)}")
    print(f"[+] E8 callers: {len(e8_callers)}, E9 tail-callers: {len(e9_callers)}, "
          f"qword refs: {len(qref_callers)}")

    # ---------------------------------------------------------------
    # Emit markdown
    # ---------------------------------------------------------------
    with OUT.open("w", encoding="utf-8") as fh:
        fh.write("# BDLL VMP-SEH Router 0x18008ccd2 - Deep Carve (Stage 64)\n\n")
        fh.write("Image: `EasyAntiCheat_EOS.dll` AMD64, VMP, ImageBase `0x180000000`.\n\n")
        fh.write(f"- fn_va: **`0x{FN_VA:x}`**\n")
        fh.write(f"- `.pdata` RUNTIME_FUNCTION: `{fn_pdata}`\n")
        fh.write(f"- fn_size_bytes (from .pdata end-start): **`0x{fn_size:x}`** "
                 f"= `{fn_size}` bytes\n")
        fh.write(f"- bytes disassembled this stage: `0x{carve_len:x}`\n")
        fh.write(f"- total insns decoded: `{len(insns)}`\n")
        fh.write(f"- internal syscall sites: **`{len(syscall_sites)}`**\n")
        fh.write(f"- functional syscalls (Stage 53 tagged): "
                 f"**`{sum(1 for r in site_rows if r['functional'])}`**\n\n")

        fh.write("## 1. Prolog / Frame layout\n\n")
        fh.write(f"- callee-saved push chain (first {len(prolog['pushes'])} pushes): "
                 f"`{prolog['pushes']}`\n")
        if prolog["sub_rsp"]:
            fh.write(f"- `sub rsp, imm` @ `{prolog['sub_rsp'][0]}`, frame size = "
                     f"`0x{prolog['sub_rsp'][1]:x}` bytes\n")
        else:
            fh.write("- no classic `sub rsp, imm` prolog seen in first 60 insns "
                     "(VMP may hide it behind a lea)\n")
        fh.write(f"- first `ret` seen at: `{prolog['first_ret']}`\n\n")

        fh.write("## 2. Disasm head (first 60 insns)\n\n```asm\n")
        for insn in insns[:60]:
            fh.write(f"0x{insn.address:x}  {insn.bytes.hex():<20}  "
                     f"{insn.mnemonic:<8} {insn.op_str}\n")
        fh.write("```\n\n")

        fh.write(f"## 3. Internal syscall sites ({len(syscall_sites)} total)\n\n")
        fh.write("| idx | va | functional | api_guess | key reg setup | exit |\n")
        fh.write("|---:|---|---|---|---|---|\n")
        for i, r in enumerate(site_rows):
            regs = "; ".join(f"{k}={v}" for k, v in r["reg_sets"].items()
                             if k in {"eax", "rax", "r10", "rdx", "r8", "rcx"})
            regs = regs[:90] or "(obfuscated)"
            ex = (f"{r['exit'][0]} {r['exit'][1]} @ {r['exit'][2]}"
                  if r["exit"] else "(no near branch)")
            fh.write(f"| {i} | `0x{r['va']:x}` | "
                     f"{'FUNC' if r['functional'] else 'scaffold'} | "
                     f"{r['api_guess']} | `{regs}` | `{ex}` |\n")
        fh.write("\n")

        fh.write("### Per-site context windows (32 insns around each syscall)\n\n")
        for i, (idx, insn) in enumerate(syscall_sites):
            window = context_window(insns, idx, pre=14, post=8)
            r = site_rows[i]
            tag = "FUNCTIONAL" if r["functional"] else "VMP-SEH scaffold"
            fh.write(f"#### Site {i}: `0x{insn.address:x}` ({tag})\n\n```asm\n")
            for w in window:
                marker = "  <-- syscall" if w.address == insn.address else ""
                fh.write(f"0x{w.address:x}  {w.bytes.hex():<20}  "
                         f"{w.mnemonic:<8} {w.op_str}{marker}\n")
            fh.write("```\n\n")

        fh.write("## 4. Raise/Continue pairing (functional NtContinue -> preceding synth-raise)\n\n")
        fh.write("Each functional `NtContinue` is paired with the nearest *preceding* "
                 "syscall site inside the fn body (<0x200 bytes). Under VMP a typical "
                 "SEH gadget is `NtRaiseException` -> OS unwinds via vectored/__try -> "
                 "the fn re-enters and the handler fires `NtContinue(CONTEXT,FALSE)`.\n\n")
        fh.write("| continue_site | nearest preceding syscall | distance |\n")
        fh.write("|---|---|---:|\n")
        for p in pair_rows:
            cva = p["continue_va"]
            pv = p["nearest_pre"]
            dist = (cva - pv) if pv else 0
            fh.write(f"| `0x{cva:x}` | "
                     f"{'`0x%x`' % pv if pv else '(none in window)'} | "
                     f"`0x{dist:x}` |\n")
        fh.write("\n")

        fh.write("## 5. Callers of 0x18008ccd2\n\n")
        fh.write(f"- **Direct `E8` (near-call) callers of entry `0x{FN_VA:x}`: "
                 f"`{len(e8_callers)}`**\n")
        fh.write(f"- `E9` (tail-call jmp) callers of entry: `{len(e9_callers)}`\n")
        fh.write(f"- qword-pointer references (`.rdata/.data/.pdata`) to entry: "
                 f"`{len(qref_callers)}`\n")
        fh.write(f"- `movabs r64, imm64` referencing fn body: "
                 f"`{len(movabs_refs)}`\n")
        fh.write(f"- `E8` landing anywhere inside fn body (`0x{fn_lo:x}..0x{fn_hi:x}`): "
                 f"`{len(e8_into_body)}` (external: `{len(e8_into_body_external)}`)\n")
        fh.write(f"- `E9` landing anywhere inside fn body: `{len(e9_into_body)}` "
                 f"(external: `{len(e9_into_body_external)}`, "
                 f"**internal flattening jumps**: `{len(e9_internal_jumps)}`)\n\n")
        if e9_internal_jumps:
            fh.write("### Internal control-flow-flattening E9 jumps "
                     "(within fn body)\n\n")
            fh.write("| from_va | to_va | +offset |\n|---|---|---:|\n")
            for s_va, tgt, off_in, _ in e9_internal_jumps[:30]:
                fh.write(f"| `0x{s_va:x}` | `0x{tgt:x}` | `+0x{off_in:x}` |\n")
            fh.write("\n")
        if e8_callers:
            fh.write("### E8 callers (first 100)\n\n")
            fh.write("| caller_va |\n|---|\n")
            for c in e8_callers[:100]:
                fh.write(f"| `0x{c:x}` |\n")
            fh.write("\n")
        if e9_callers:
            fh.write("### E9 tail-call callers\n\n")
            fh.write("| caller_va |\n|---|\n")
            for c in e9_callers[:100]:
                fh.write(f"| `0x{c:x}` |\n")
            fh.write("\n")
        if qref_callers:
            fh.write("### Qword refs\n\n")
            fh.write("| section | data_va |\n|---|---|\n")
            for sec, dva in qref_callers[:50]:
                fh.write(f"| `{sec}` | `{dva}` |\n")
            fh.write("\n")

        # --- Semantic role verdict ---
        n_e8 = len(e8_callers)
        n_e9 = len(e9_callers)
        n_q = len(qref_callers)
        n_sys = len(syscall_sites)
        n_func = sum(1 for r in site_rows if r["functional"])
        n_flat = len(e9_internal_jumps)
        n_ext_e8_body = len(e8_into_body_external)
        n_ext_e9_body = len(e9_into_body_external)
        n_movabs = len(movabs_refs)

        no_external = (n_e8 == 0 and n_e9 == 0 and n_q == 0
                       and n_movabs == 0 and n_ext_e8_body == 0
                       and n_ext_e9_body == 0)

        if n_e8 >= 20:
            role = ("universal error-path / exception dispatcher - called from "
                    "dozens of sites across bdll as the common VMP-SEH fallback "
                    "exit")
        elif n_e8 >= 5:
            role = ("multi-caller VMP-SEH trampoline - a common SSN-check / "
                    "raise-and-continue gadget shared by several fn families")
        elif no_external:
            role = ("VMP VM-bytecode executor / self-dispatched SEH router - "
                    "fn has zero direct E8/E9/qword/movabs references anywhere "
                    "in the image; it is reached ONLY through indirect VMP-VM "
                    "dispatch (or via a .pdata-registered SEH frame unwind), "
                    "and is entirely driven by its own 11.6KB of internal "
                    f"control-flow-flattened basic blocks ({n_flat} internal "
                    "E9 jumps) plus the 7 raise/continue syscall gadgets")
        else:
            role = ("limited-caller VMP SEH gadget - a few fn families call it "
                    "to swallow/rewrite exceptions through NtContinue")

        fh.write("## 6. Semantic role\n\n")
        fh.write(f"Internal syscall count: **{n_sys}**, functional "
                 f"`NtContinue`-class: **{n_func}**. The functional sites all "
                 "share XOR mask `0x2bc54cb8` in the Stage 21 SSN const-fold, "
                 "meaning the same obfuscated SSN is written to `eax` just "
                 "before every `syscall` - consistent with repeated invocation "
                 "of the **same Nt* number** inside this fn.  Under the EAC "
                 "VMP scheme, that number is almost always `NtContinue` "
                 "(SSN 0x43 on Win10/11), because it is the canonical "
                 "VMP-exit primitive: raise an exception via `NtRaiseException` "
                 "(or `int 2eh`), let the OS dispatch into an SEH handler "
                 "installed earlier by `RtlInstallFunctionTableCallback`, then "
                 "have the handler call `NtContinue(CONTEXT,FALSE)` to resume "
                 "at an obfuscation-chosen target.\n\n")
        fh.write(f"**Verdict:** `{role}`.\n\n")

        fh.write(
            "The 7 raise/continue pairs inside this fn form a *chained* "
            "exception dispatcher: each pair consists of a preceding "
            "SSN-rewrite + `syscall` (effectively `NtRaiseException`) that "
            "deliberately throws a controlled exception, which is caught by "
            "the fn's own `.pdata` RUNTIME_FUNCTION-registered handler "
            "(installed indirectly via VMP's static unwind tables).  The "
            "handler then falls through into the next block's `NtContinue` "
            "which restores a doctored CONTEXT - this is the classic "
            "**VMP SEH-based control-flow flattening gadget**, repeated 7x "
            "so that each basic block of the obfuscated original code is "
            "stitched together only by going through the kernel.\n\n"
        )
        fh.write(
            "Caller profile above tells us *scope*: a central router with "
            "many callers is bdll's universal exception-escape; a router "
            "with ~0 direct callers is instead an internal VMP VM bytecode "
            "sub-handler reached only by the VMP interpreter's indirect "
            "dispatch.\n"
        )

    print(f"[+] wrote {OUT}")

    # Return structured summary so the caller can read counts easily
    return {
        "fn_size_bytes": fn_size,
        "internal_syscall_sites": n_sys,
        "functional_syscalls": n_func,
        "raise_continue_pairs": sum(1 for p in pair_rows if p["nearest_pre"]),
        "direct_callers": n_e8,
        "e9_tail_callers": n_e9,
        "qword_refs": n_q,
        "role": role,
    }


if __name__ == "__main__":
    import pprint
    pprint.pp(main())
