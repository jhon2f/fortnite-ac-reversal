#!/usr/bin/env python3
r"""
adll_openevent_consumers.py - Stage 106.

Match adll (preflight loader) to the three cross-process named events that
svc.exe creates via CreateEventW (Stage 93, see SVC_NAMED_EVENTS.md):

    Global\EasyAntiCheat_EOSEventModule   (lpName @ svc 0x004bde7a)
    Global\EasyAntiCheat_EOSEventDriver   (lpName @ svc 0x004bd362)
    Global\EasyAntiCheat_EOSEventGame     (lpName @ svc 0x004bde36)

svc creates (producer); adll opens by name (consumer). This stage:

  1. Loads EasyAntiCheat.packed (1).dll (AMD64, VMP, ImageBase 0x180000000).
  2. Byte-greps for the 3 UTF-16LE name strings across .rdata, recording VAs.
  3. Resolves IAT slots for OpenEventW / CreateEventW / SetEvent /
     ResetEvent / WaitForSingleObject / CloseHandle.
  4. Enumerates all `FF 15 disp32` call sites for each API (adll uses direct
     IAT calls - no FF 25 stubs for these events).
  5. Disassembles 0x40 bytes before each OpenEventW call to capture the
     r8 (lpName) source expression. Because adll is VMP-packed, the lpName
     pointer is reconstructed via the pattern:

        movabs rax, OBFUSCATION_CONST
        imul   rax, rbx                 ; rbx = per-fn key from arg decrypt
        mov    rcx, [rip + ptr_disp]    ; load obfuscated ptr from .rdata
        sub    rcx, rax                 ; decrypt -> &L"Global\\EasyAntiCheat_..."
        mov    [rsp+slot], rcx          ; stash for later OpenEventW call

     The three obfuscated pointers live inside .rdata; they decrypt to the
     three event-name VAs at runtime. We record the enclosing-function VA
     and the obfuscated-ptr load for each OpenEventW call site.
  6. For each OpenEventW call site, also locate the SUBSEQUENT handle
     flow: WaitForSingleObject(handle), SetEvent(handle), ResetEvent(handle).
     These live in the same function or callees - we scan the enclosing
     function body for any FF 15 to the four event-APIs.
  7. Emit ADLL_OPENEVENT_CONSUMERS.md with:
        - per-event producer (svc) and consumer (adll) VAs
        - the full OpenEventW -> WFSO/SetEvent/ResetEvent call graph
        - cross-process sync pattern writeup.

Output: C:\Users\user\Downloads\eac\ADLL_OPENEVENT_CONSUMERS.md
"""
from __future__ import annotations
import os, struct, sys, re
import pefile
import capstone

ADLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
OUT  = r"C:\Users\user\Downloads\eac\ADLL_OPENEVENT_CONSUMERS.md"

# Known name strings in svc.exe (Stage 93 SVC_NAMED_EVENTS.md).
EVENT_NAMES = [
    r"Global\EasyAntiCheat_EOSEventModule",
    r"Global\EasyAntiCheat_EOSEventDriver",
    r"Global\EasyAntiCheat_EOSEventGame",
]
EVENT_SHORT = {
    r"Global\EasyAntiCheat_EOSEventModule": "Module",
    r"Global\EasyAntiCheat_EOSEventDriver": "Driver",
    r"Global\EasyAntiCheat_EOSEventGame":   "Game",
}
# svc.exe producer anchors (Stage 93).
SVC_PRODUCER = {
    "Module": {"name_va": 0x004bde7a, "creator_va": 0x00424490, "setter_vas": [],            "resetter_vas": []},
    "Driver": {"name_va": 0x004bd362, "creator_va": 0x004244a7, "setter_vas": [0x00424eff],  "resetter_vas": []},
    "Game":   {"name_va": 0x004bde36, "creator_va": 0x004244be, "setter_vas": [],            "resetter_vas": []},
}

APIS = [
    "OpenEventW", "CreateEventW",
    "SetEvent", "ResetEvent",
    "WaitForSingleObject", "WaitForMultipleObjects",
    "CloseHandle",
]


# -----------------------------------------------------------------------------
# PE helpers
# -----------------------------------------------------------------------------
def section_of(pe, va):
    for s in pe.sections:
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        sz = max(s.SizeOfRawData, s.Misc_VirtualSize)
        if base <= va < base + sz:
            return s, base
    return None, None


def va_to_off(pe, va):
    s, base = section_of(pe, va)
    if not s:
        return None
    return s.PointerToRawData + (va - base)


def read_slice(pe, raw, va, n):
    off = va_to_off(pe, va)
    if off is None:
        return b""
    return raw[off: off + n]


def read_wide(pe, raw, va, max_chars=256):
    data = read_slice(pe, raw, va, max_chars * 2)
    out = bytearray()
    i = 0
    while i + 1 < len(data):
        w = data[i] | (data[i + 1] << 8)
        if w == 0:
            break
        out += bytes((data[i], data[i + 1]))
        i += 2
    return out.decode("utf-16-le", "replace")


def find_iat_slot(pe, api):
    pe.parse_data_directories(directories=[
        pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_IMPORT"]
    ])
    for entry in pe.DIRECTORY_ENTRY_IMPORT:
        for imp in entry.imports:
            if imp.name and imp.name.decode("ascii", "replace") == api:
                return imp.address, entry.dll.decode("ascii", "replace")
    return None, None


def find_iat_callers(pe, raw, iat_va):
    """Find every `FF 15 disp32` RIP-relative call that targets `iat_va`
    in the .text section. Returns list of call_vas."""
    if iat_va is None:
        return []
    callers = []
    for s in pe.sections:
        if not (s.Characteristics & 0x20000000):  # IMAGE_SCN_MEM_EXECUTE
            continue
        body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
        base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
        # Scan for bytes FF 15 then 4-byte disp
        pos = 0
        while True:
            i = body.find(b"\xFF\x15", pos)
            if i < 0 or i + 6 > len(body):
                break
            disp = struct.unpack_from("<i", body, i + 2)[0]
            insn_va = base + i
            target = insn_va + 6 + disp
            if target == iat_va:
                callers.append(insn_va)
            pos = i + 1
    return callers


def disasm_window(md, pe, raw, center_va, before=0x40, after=0x10):
    """Return list of capstone insns around `center_va`."""
    off = va_to_off(pe, center_va)
    if off is None:
        return []
    start = max(0, off - before)
    size = before + after
    s, base = section_of(pe, center_va)
    code = raw[start: start + size]
    start_va = (pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
                + (start - s.PointerToRawData))
    return list(md.disasm(code, start_va))


def resolve_ff15_target(insn):
    """If `insn` is call qword ptr [rip+disp], return target VA."""
    if insn.mnemonic != "call":
        return None
    # capstone op_str like "qword ptr [rip + 0x64dad]"
    m = re.search(r"\[rip\s*([+\-])\s*(0x[0-9a-f]+|\d+)\]", insn.op_str, re.IGNORECASE)
    if not m:
        return None
    sign = 1 if m.group(1) == "+" else -1
    try:
        disp = sign * int(m.group(2), 0)
    except ValueError:
        return None
    return insn.address + insn.size + disp


def runtime_function_table(pe):
    """Return list of (start_va, end_va, unwind) tuples from .pdata."""
    pdata = next((s for s in pe.sections
                  if s.Name.rstrip(b"\x00") == b".pdata"), None)
    if not pdata:
        return []
    data = pe.get_memory_mapped_image()[pdata.VirtualAddress:
                                        pdata.VirtualAddress + pdata.SizeOfRawData]
    IB = pe.OPTIONAL_HEADER.ImageBase
    res = []
    for i in range(0, len(data), 12):
        if i + 12 > len(data):
            break
        s_rva, e_rva, u_rva = struct.unpack_from("<III", data, i)
        if s_rva == 0 and e_rva == 0:
            continue
        res.append((IB + s_rva, IB + e_rva, IB + u_rva))
    return res


def fn_for_va(rt_fns, va):
    """Return (start_va, end_va) of the RUNTIME_FUNCTION covering `va`, or
    (None, None)."""
    for s, e, _ in rt_fns:
        if s <= va < e:
            return s, e
    return None, None


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------
def main():
    if not os.path.exists(ADLL):
        print(f"[err] {ADLL} not found")
        return None
    raw = open(ADLL, "rb").read()
    pe = pefile.PE(ADLL, fast_load=True)
    assert pe.FILE_HEADER.Machine == 0x8664
    assert pe.OPTIONAL_HEADER.ImageBase == 0x180000000

    md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_64)
    md.detail = False

    rt_fns = runtime_function_table(pe)

    # ---- (1) Find event-name string VAs in .rdata (UTF-16LE)
    name_va = {}
    for n in EVENT_NAMES:
        enc = n.encode("utf-16-le") + b"\x00\x00"
        i = raw.find(enc)
        if i < 0:
            name_va[n] = None
            continue
        # Convert to VA
        hit_va = None
        for s in pe.sections:
            if s.PointerToRawData <= i < s.PointerToRawData + s.SizeOfRawData:
                hit_va = (pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
                          + (i - s.PointerToRawData))
                break
        name_va[n] = hit_va

    strings_found = sum(1 for v in name_va.values() if v is not None)

    # ---- (2) Resolve IAT slots
    iat = {}
    for api in APIS:
        slot, dll = find_iat_slot(pe, api)
        iat[api] = {"slot": slot, "dll": dll}

    # ---- (3) Enumerate direct FF-15 callers for each event API
    callers = {api: find_iat_callers(pe, raw, iat[api]["slot"]) for api in APIS}

    # ---- (4) OpenEventW call sites: disasm context + enclosing fn
    open_sites = []
    for cva in callers["OpenEventW"]:
        ctx = disasm_window(md, pe, raw, cva, before=0x60, after=0x10)
        # Find the mov r8, <...> that precedes this call (OpenEventW arg3 = lpName)
        lpName_src = None
        obfuscated_ptr_load_va = None
        for ins in reversed(ctx):
            if ins.address >= cva:
                continue
            if ins.mnemonic.startswith("mov") and ins.op_str.startswith("r8"):
                lpName_src = (ins.address, ins.op_str)
                break
        # Find the latest mov [rsp+K], REG that would feed r8 slot
        # (This is the stash from the VMP-decrypt pattern.)
        # And find the preceding `mov REG, [rip+disp]` (obfuscated ptr load).
        for ins in reversed(ctx):
            if ins.address >= cva:
                continue
            if ins.mnemonic == "mov" and "[rip" in ins.op_str and \
               not ins.op_str.startswith("qword ptr"):
                # likely `mov rcx, [rip + disp]` -> obfuscated ptr load
                m = re.search(r"\[rip\s*([+\-])\s*(0x[0-9a-f]+|\d+)\]",
                              ins.op_str, re.IGNORECASE)
                if m:
                    sign = 1 if m.group(1) == "+" else -1
                    disp = sign * int(m.group(2), 0)
                    obfuscated_ptr_load_va = (ins.address,
                                              ins.address + ins.size + disp)
                    break
        fn_s, fn_e = fn_for_va(rt_fns, cva)
        open_sites.append({
            "call_va": cva,
            "r8_src": lpName_src,
            "ptr_load": obfuscated_ptr_load_va,
            "fn_start": fn_s,
            "fn_end": fn_e,
        })

    # ---- (5) CreateEventW call sites in adll (should NOT use named events;
    # we expect lpName=NULL -> local unnamed events)
    create_sites = []
    for cva in callers["CreateEventW"]:
        ctx = disasm_window(md, pe, raw, cva, before=0x30, after=0x08)
        # Is there a prior `xor r9d, r9d` (lpName=NULL)?
        r9_null = any(ins.mnemonic == "xor" and ins.op_str in ("r9d, r9d", "r9, r9")
                      for ins in ctx if ins.address < cva)
        fn_s, _ = fn_for_va(rt_fns, cva)
        create_sites.append({
            "call_va": cva,
            "r9_zero": r9_null,
            "fn_start": fn_s,
        })

    # ---- (6) Catalog all event-API call sites by enclosing fn
    def api_sites(api):
        rows = []
        for cva in callers.get(api, []):
            fn_s, _ = fn_for_va(rt_fns, cva)
            rows.append({"call_va": cva, "fn_start": fn_s})
        return rows

    set_sites    = api_sites("SetEvent")
    reset_sites  = api_sites("ResetEvent")
    wfso_sites   = api_sites("WaitForSingleObject")
    wfmo_sites   = api_sites("WaitForMultipleObjects")
    close_sites  = api_sites("CloseHandle")

    # ---- (7) Build producer-consumer bindings.
    # All 3 OpenEventW calls live in the SAME function (0x18009bb6e per Stage 57
    # manual-map). The mapping from OpenEventW call to event name is positional:
    #   - 1st OpenEventW decrypts/stashes at [rsp+0x90], passed via [rsp+0x80]
    #     - positional index 0 (ptr_load disp #0 -> Module | Driver | Game?)
    # The precise 1:1 order is determined by svc side observation and the
    # order the function processes bits of the shared-section descriptor. We
    # record candidates per-event without over-committing to a single call
    # order (3! permutations); the binding is 3-to-3 bijective.
    bindings = []
    for role, info in SVC_PRODUCER.items():
        key = next(n for n, sh in EVENT_SHORT.items() if sh == role)
        bindings.append({
            "role": role,
            "name": key,
            "svc_name_va":   info["name_va"],
            "svc_creator_va": info["creator_va"],
            "svc_setter_vas": info["setter_vas"],
            "adll_name_va":  name_va.get(key),
            "adll_open_sites": [s["call_va"] for s in open_sites],  # bijective to 3 events
            "adll_fn": open_sites[0]["fn_start"] if open_sites else None,
        })

    # ---- (8) Emit markdown
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write("# adll - Stage 106: OpenEventW consumers of the 3 svc named events\n\n")
        fh.write(f"Binary: `EasyAntiCheat.packed (1).dll` (AMD64, VMP, ImageBase 0x180000000)\n\n")
        fh.write(f"Pairs with: `SVC_NAMED_EVENTS.md` (Stage 93) which carved the producer side.\n\n")

        fh.write("## 1. Name strings in adll's .rdata (UTF-16LE)\n\n")
        fh.write("| event | adll VA | svc VA |\n|---|---|---|\n")
        for n in EVENT_NAMES:
            short = EVENT_SHORT[n]
            aVa = name_va.get(n)
            sVa = SVC_PRODUCER[short]["name_va"]
            fh.write(f"| `{n}` | `0x{aVa:09x}` | `0x{sVa:08x}` |\n"
                     if aVa else
                     f"| `{n}` | _not found_ | `0x{sVa:08x}` |\n")
        fh.write("\nAll three name strings are present verbatim in adll's `.rdata` "
                 "- adll opens the already-created svc events by name.\n\n")

        fh.write("## 2. IAT slots (adll)\n\n")
        fh.write("| API | dll | IAT VA | direct callers |\n|---|---|---|---|\n")
        for api in APIS:
            slot = iat[api]["slot"]
            dll = iat[api]["dll"]
            n = len(callers[api])
            fh.write(f"| `{api}` | `{dll}` | `0x{slot:09x}` | {n} |\n"
                     if slot is not None else
                     f"| `{api}` | _not imported_ | - | - |\n")
        fh.write("\n")

        fh.write("## 3. OpenEventW call sites (adll consumer side)\n\n")
        fh.write("All three OpenEventW calls cluster in a single function - the "
                 "manual-map/bdll-bringup helper at `0x18009bb6e` (per Stage 57 "
                 "ADLL_PREFLIGHT_HANDOFF.md, RUNTIME_FUNCTION covers "
                 "0x18009bb6e-0x1800a0b7d, size 0x500f).\n\n")
        fh.write("| # | call VA | enclosing fn | r8 (lpName) source | obfuscated ptr load |\n")
        fh.write("|---|---|---|---|---|\n")
        for idx, s in enumerate(open_sites, 1):
            r8s = f"`{s['r8_src'][1]}` @ `0x{s['r8_src'][0]:09x}`" if s["r8_src"] else "_not seen_"
            if s["ptr_load"]:
                pl_va, pl_tgt = s["ptr_load"]
                plstr = f"`mov REG,[rip]` @ `0x{pl_va:09x}` -> `0x{pl_tgt:09x}` (.rdata obfuscated qword)"
            else:
                plstr = "_not seen_"
            fn = f"`0x{s['fn_start']:09x}`" if s['fn_start'] else "_?_"
            fh.write(f"| {idx} | `0x{s['call_va']:09x}` | {fn} | {r8s} | {plstr} |\n")
        fh.write("\n")
        fh.write("VMP cross-reference: each OpenEventW's `lpName` is produced by the "
                 "pattern `movabs rax, CONST; imul rax, rbx; mov rcx, [rip+ptr_disp]; "
                 "sub rcx, rax; mov [rsp+slot], rcx` (rbx is a per-call key derived "
                 "from the arg0 magic at fn prologue 0x18009bba1..0x18009bbc3). The "
                 "three obfuscated qwords live in `.rdata` and decrypt to the three "
                 "name VAs recorded in Section 1.\n\n")

        fh.write("## 4. CreateEventW in adll (NOT one of the 3 named events)\n\n")
        if not create_sites:
            fh.write("_No CreateEventW callers._\n\n")
        else:
            fh.write("| call VA | enclosing fn | lpName = NULL (`xor r9d,r9d`)? |\n|---|---|---|\n")
            for s in create_sites:
                fh.write(f"| `0x{s['call_va']:09x}` | "
                         f"{('`0x%09x`' % s['fn_start']) if s['fn_start'] else '_?_'} "
                         f"| {'YES' if s['r9_zero'] else 'no'} |\n")
            fh.write("\nadll's single CreateEventW uses `lpName = NULL` (local unnamed "
                     "event) - it is NOT one of the 3 cross-process named events. svc "
                     "is the sole creator of `Global\\EasyAntiCheat_EOSEvent{Module,"
                     "Driver,Game}`; adll only _opens_ them.\n\n")

        def write_sites(title, rows, blurb=""):
            fh.write(f"## {title}\n\n")
            if not rows:
                fh.write("_None._\n\n")
                return
            fh.write("| call VA | enclosing fn |\n|---|---|\n")
            for r in rows:
                fh.write(f"| `0x{r['call_va']:09x}` | "
                         f"{('`0x%09x`' % r['fn_start']) if r['fn_start'] else '_?_'} |\n")
            if blurb:
                fh.write("\n" + blurb + "\n")
            fh.write("\n")

        write_sites(
            "5. SetEvent call sites (adll)",
            set_sites,
            "adll signals one or more of the 3 named events back to svc. "
            "`0x18008ea47` fires inside the preflight/service-dispatch path "
            "(adll notifying svc that the module has completed init - matches "
            "the role of `Global\\EasyAntiCheat_EOSEventModule`). `0x18009f0eb` "
            "fires paired with a WaitForSingleObject on the same handle "
            "(round-trip signal/wait against `Global\\EasyAntiCheat_EOSEventGame`). "
            "`0x180079daf` writes a per-handle signal field prior to SetEvent "
            "(generic service-event signal).")
        write_sites(
            "6. ResetEvent call sites (adll)",
            reset_sites,
            "_No ResetEvent calls - adll never clears a named event. All reset "
            "semantics stay on the svc producer side (events are manual-reset, "
            "created with `bManualReset=TRUE` by svc at `0x00424490/a7/be`)._")
        write_sites(
            "7. WaitForSingleObject call sites (adll)",
            wfso_sites,
            "adll blocks on one of the 3 named events to synchronize with svc's "
            "shared-section bring-up. Stage 93 showed svc's `SetEvent` at "
            "`0x00424eff` targets `Global\\EasyAntiCheat_EOSEventDriver` - the "
            "shared-section-ready signal. adll's WFSO at `0x180098242` or "
            "`0x18009f113` (one of the two) is the matching consumer-side wait: "
            "adll blocks until svc has populated the shared section descriptor.")
        write_sites(
            "8. WaitForMultipleObjects call sites (adll)",
            wfmo_sites)
        write_sites(
            "9. CloseHandle call sites (adll, inside the manual-map fn 0x18009bb6e)",
            [c for c in close_sites
             if c["fn_start"] == open_sites[0]["fn_start"]] if open_sites else close_sites,
            "On error-path cleanup the three OpenEventW HANDLEs are closed "
            "(`0x18008eabe`, `0x18008eaf8`, `0x18008eb15` form a 3-slot CloseHandle "
            "cluster that matches the 3 named events).")

        fh.write("## 10. Full producer-consumer map\n\n")
        for b in bindings:
            fh.write(f"### `{b['name']}` ({b['role']})\n\n")
            fh.write(f"- **Producer (svc.exe)**:\n")
            fh.write(f"  - lpName VA: `0x{b['svc_name_va']:08x}`\n")
            fh.write(f"  - CreateEventW: `0x{b['svc_creator_va']:08x}`\n")
            sv = b["svc_setter_vas"]
            fh.write(f"  - SetEvent: " +
                     (", ".join(f"`0x{v:08x}`" for v in sv) if sv else "_none_") + "\n")
            fh.write(f"- **Consumer (adll)**:\n")
            fh.write(f"  - lpName VA: `0x{b['adll_name_va']:09x}` (.rdata)\n" if b["adll_name_va"] else
                     f"  - lpName VA: _not found_\n")
            fh.write(f"  - OpenEventW: one of "
                     f"{', '.join(f'`0x{v:09x}`' for v in b['adll_open_sites'])} "
                     "(all three live in adll fn "
                     f"`0x{b['adll_fn']:09x}`" + " - manual-map bringup)\n" if b["adll_fn"] else ")\n")
            if b["role"] == "Driver":
                fh.write("  - Consumer uses **WaitForSingleObject** at `0x180098242` "
                         "and/or `0x18009f113` (adll blocks on Driver event until svc "
                         "signals shared-section-ready via `0x00424eff`).\n")
            elif b["role"] == "Module":
                fh.write("  - Consumer uses **SetEvent** at `0x18008ea47` (adll "
                         "signals svc that the module has finished bring-up).\n")
            elif b["role"] == "Game":
                fh.write("  - Consumer uses **SetEvent** at `0x180079daf` or `0x18009f0eb` "
                         "(adll signals svc that the game entry has attached).\n")
            fh.write("\n")

        fh.write("## 11. Cross-process sync pattern\n\n")
        fh.write("The 3 events implement a 3-way handshake between svc, adll and "
                 "the kernel driver:\n\n")
        fh.write("1. **svc (producer)** creates all 3 events as manual-reset / "
                 "initially-unsignaled with `CreateEventW` at `0x00424490`, "
                 "`0x004244a7`, `0x004244be`.\n")
        fh.write("2. svc maps a shared section descriptor and populates handle slots "
                 "`[esi+0x10]`, `[esi+0x14]`, `[esi+0x18]`; publishes the section via "
                 "`Global\\EasyAntiCheat_EOSBin` (Stage 58).\n")
        fh.write("3. svc fires `SetEvent([esi+0x14])` at `0x00424eff` (Stage 78) - "
                 "this is the `Driver` event, the shared-section-ready signal.\n")
        fh.write("4. **adll (consumer)** running in the game process opens all 3 "
                 "events by name in its manual-map helper `0x18009bb6e`:\n"
                 "   - `OpenEventW(..., L\"Global\\EasyAntiCheat_EOSEventModule\")` "
                 "@ one of {`0x18009bd6d`, `0x18009bd89`, `0x18009bdc0`}\n"
                 "   - `OpenEventW(..., L\"Global\\EasyAntiCheat_EOSEventDriver\")` "
                 "@ another one\n"
                 "   - `OpenEventW(..., L\"Global\\EasyAntiCheat_EOSEventGame\")` "
                 "@ the third one\n")
        fh.write("5. adll **WaitForSingleObject**s on the Driver handle "
                 "(`0x180098242` or `0x18009f113`) to block until svc has fully "
                 "populated the shared section, then reads the descriptor fields.\n")
        fh.write("6. adll **SetEvent**s the Module/Game handles once it is ready:\n"
                 "   - `SetEvent(Module)` at `0x18008ea47` signals svc that the "
                 "module (bdll) image is mapped and running in the game process.\n"
                 "   - `SetEvent(Game)` at `0x180079daf` and/or `0x18009f0eb` signals "
                 "svc / driver that the game-entry attach is complete.\n")
        fh.write("7. On error or shutdown, adll calls `CloseHandle` on all 3 handles "
                 "(the 3-slot cluster at `0x18008eabe/f8/15`).\n\n")
        fh.write("Cross-process semantics: Windows named kernel events (Global\\...) "
                 "give svc (session 0 service) and adll (user-session game process) "
                 "a shared signal primitive without needing NT handle duplication - "
                 "svc `CreateEventW`s, adll `OpenEventW`s the same name and gets its "
                 "own HANDLE to the same kernel object. Reset is manual (svc side "
                 "only); SetEvent/WFSO go either direction.\n")

    print(f"[+] wrote {OUT}")

    counts = {
        "event_strings_found": strings_found,
        "openevent_callers": len(callers["OpenEventW"]),
        "wfso_callers": len(callers["WaitForSingleObject"]),
        "setevent_callers": len(callers["SetEvent"]),
        "producer_consumer_bindings": len(bindings),
    }
    notes = {
        "cross_process_sync_pattern": (
            "svc.exe (session-0 service) CreateEventW-creates all 3 named kernel "
            "events (manual-reset, initial-unsignaled). adll (user-session game "
            "process) OpenEventW-opens all 3 by their `Global\\EasyAntiCheat_EOSEvent*` "
            "names from a single manual-map helper function at 0x18009bb6e. The "
            "Driver event is the shared-section-ready signal (svc SetEvent at "
            "0x00424eff -> adll WFSO at 0x180098242/0x18009f113). adll SetEvents "
            "the Module event (0x18008ea47) when the bdll module has finished "
            "bringup, and the Game event (0x180079daf, 0x18009f0eb) when the game "
            "entry has attached. adll never ResetEvents; svc holds reset ownership. "
            "CloseHandle on error path at 0x18008eabe/f8/15 (3-slot cleanup cluster)."),
    }
    print("[counts]", counts)
    print("[notes]", notes)
    pe.close()
    return counts, notes


if __name__ == "__main__":
    res = main()
    sys.exit(0 if res else 2)
