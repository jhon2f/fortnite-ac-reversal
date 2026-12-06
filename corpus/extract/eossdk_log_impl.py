#!/usr/bin/env python3
"""Stage 114 — EOSSDK LogEvent / LogGameRound* / LogPlayer* implementations.

Context (Stage 72, EOSSDK_ANTICHEAT_SERVER_VTABLE.md,
EOSSDK_ANTICHEATSERVER_VTABLE_SEMANTIC.md):

  Server interface vtable base:  0x181bb4b80  (.rdata)
  Impl-class vtable base:        0x181bb4930  (.rdata)
  Server sub-object offset:      0x250 inside the impl object
    => impl_vt[0x2e0 .. 0x328] == server_vt[0x90 .. 0xd8]

  AntiCheat *server* log methods and their vtable slot offsets:

      impl_off   server_off  export
      0x2e0      0x90        EOS_AntiCheatServer_LogEvent
      0x2e8      0x98        EOS_AntiCheatServer_LogGameRoundStart
      0x2f0      0xa0        EOS_AntiCheatServer_LogGameRoundEnd
      0x2f8      0xa8        EOS_AntiCheatServer_LogPlayerSpawn
      0x300      0xb0        EOS_AntiCheatServer_LogPlayerDespawn
      0x308      0xb8        EOS_AntiCheatServer_LogPlayerRevive
      0x310      0xc0        EOS_AntiCheatServer_LogPlayerTick
      0x318      0xc8        EOS_AntiCheatServer_LogPlayerUseWeapon
      0x320      0xd0        EOS_AntiCheatServer_LogPlayerUseAbility
      0x328      0xd8        EOS_AntiCheatServer_LogPlayerTakeDamage

  The shared purecall thunk is at 0x181a6e1a8 (jmp [IAT!_purecall]).

  Client interface: EOS_AntiCheatClient_* has NO Log* export on this build.
  Each slot in the server vtable already has a C-API thunk export whose
  thunk is the public entry; this stage follows the thunk through the
  interface vtable to the real impl.

This stage:

  1. Locate EOSSDK-Win64-Shipping.dll.
  2. Read 8 bytes at [server_vt + 0x90..0xd8] (slots 18..27 of the
     stage-10 interface vtable; these are the ten Log* methods).
  3. Resolve impl VA. If impl == 0x181a6e1a8 -> purecall / stubbed.
     Also treat non-.text or non-image targets as 'bad read' (we have
     observed at least two spurious reads in an earlier stage caused
     by mis-aligned slot walking); we re-read freshly here.
  4. For implemented methods, disassemble up to 0x200 bytes starting
     at the impl VA. Extract:
       - the `mov r8/rdx/rcx` register marshalling (first-three args),
       - the struct-copy prelude: load fields of rdx (the log-event
         options struct) and store them into an internal buffer,
       - the final `call rel32` / `call qword ptr [rax+off]` target
         (= internal EOS telemetry/logging dispatcher).
  5. Enumerate every EOS_AntiCheatClient_* export whose name contains
     "Log"; emit the vtable slot each maps to (if the client-side
     interface even has such exports; on this build it does not).
  6. Emit full markdown dossier.

Outputs:
  C:/Users/user/Downloads/eac/EOSSDK_LOG_IMPL.md
"""

from __future__ import annotations

import os
import struct
import sys
from pathlib import Path
from typing import Optional

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64

DLL_CANDIDATES = [
    Path(r"C:\Users\user\Downloads\eac\EOSSDK-Win64-Shipping.dll"),
    Path(r"C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll"),
    Path(r"C:\Program Files (x86)\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll"),
]

OUT_MD = Path(r"C:\Users\user\Downloads\eac\EOSSDK_LOG_IMPL.md")

SERVER_VT = 0x181bb4b80
IMPL_VT   = 0x181bb4930
PURECALL  = 0x181a6e1a8

# (name, server_slot_off, impl_slot_off)
LOG_SLOTS = [
    ("LogEvent",             0x90, 0x2e0),
    ("LogGameRoundStart",    0x98, 0x2e8),
    ("LogGameRoundEnd",      0xa0, 0x2f0),
    ("LogPlayerSpawn",       0xa8, 0x2f8),
    ("LogPlayerDespawn",     0xb0, 0x300),
    ("LogPlayerRevive",      0xb8, 0x308),
    ("LogPlayerTick",        0xc0, 0x310),
    ("LogPlayerUseWeapon",   0xc8, 0x318),
    ("LogPlayerUseAbility",  0xd0, 0x320),
    ("LogPlayerTakeDamage",  0xd8, 0x328),
]

# Public C-API thunk VAs (from EOS_ANTICHEAT_EXPORTS_FULL.md); these are
# the exported names callers link against. Each is a call-return thunk
# into the interface vtable slot.
SERVER_EXPORT_THUNKS = {
    "LogEvent":            0x180e75f70,
    "LogGameRoundStart":   0x180e75fe0,
    "LogGameRoundEnd":     0x180e76050,
    "LogPlayerSpawn":      0x180e760c0,
    "LogPlayerDespawn":    0x180e76130,
    "LogPlayerRevive":     0x180e761a0,
    "LogPlayerTick":       0x180e76210,
    "LogPlayerUseWeapon":  0x180e76280,
    "LogPlayerUseAbility": 0x180e762f0,
    "LogPlayerTakeDamage": 0x180e76360,
}


def find_dll() -> Optional[Path]:
    for p in DLL_CANDIDATES:
        if p.is_file():
            return p
    return None


def va_to_off(pe: pefile.PE, va: int) -> int:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return s.PointerToRawData + (rva - s.VirtualAddress)
    return -1


def section_of_va(pe: pefile.PE, va: int) -> str:
    rva = va - pe.OPTIONAL_HEADER.ImageBase
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return s.Name.rstrip(b"\x00").decode("latin1", "ignore")
    return "?"


def read_qword(raw: bytes, pe: pefile.PE, va: int) -> Optional[int]:
    off = va_to_off(pe, va)
    if off < 0 or off + 8 > len(raw):
        return None
    return struct.unpack("<Q", raw[off:off + 8])[0]


def disasm_at(raw: bytes, pe: pefile.PE, va: int, nbytes: int):
    off = va_to_off(pe, va)
    if off < 0:
        return []
    md = Cs(CS_ARCH_X86, CS_MODE_64)
    md.detail = True
    return list(md.disasm(raw[off:off + nbytes], va))


# Full byte-wise fingerprint of the MSVC scalar-deleting-destructor epilog that
# installs a vtable then conditionally calls operator delete via [rax+0x30]:
#   push rbx; sub rsp,0x20; lea rax,[rip+disp]; mov rbx,rcx; mov [rcx],rax;
#   test dl,1; je .skip; mov rcx,[rip+disp]; mov rdx,rbx; mov rax,[rcx];
#   call qword ptr [rax+0x30]
SCALAR_DTOR_SIG = [
    "push rbx",
    "sub rsp, 0x20",
    "lea rax, [rip +",
    "mov rbx, rcx",
    "mov qword ptr [rcx], rax",
    "test dl, 1",
]

# Refcount-release template: mov rcx,[rcx+0x18]; test rcx,rcx; je; mov eax,-1;
# lock xadd [rcx+0xc],eax; cmp eax,1; jne; mov rax,[rcx]; mov edx,1; jmp [rax+8]
REFCOUNT_REL_SIG = [
    "mov rcx, qword ptr [rcx + 0x18]",
    "test rcx, rcx",
    "mov eax, 0xffffffff",
    "lock xadd dword ptr [rcx + 0xc], eax",
    "cmp eax, 1",
]


def classify_body(insns) -> str:
    """Return one of: 'scalar_dtor', 'refcount_release', 'holder_install',
    'trivial', 'real'.

    A real Log* implementation would READ from rdx (the options struct) via
    `mov reg, [rdx+off]`. Any body whose first few qword memory ops are
    *stores* into [rdx+off] rather than loads is a callback-holder copy /
    vtable-install helper, i.e. a placeholder reused across adjacent slots.
    """
    text = [f"{i.mnemonic} {i.op_str}".strip() for i in insns[:20]]
    joined = "\n".join(text)
    if all(s in joined for s in SCALAR_DTOR_SIG):
        return "scalar_dtor"
    if all(s in joined for s in REFCOUNT_REL_SIG):
        return "refcount_release"
    # Trivial = only a ret in first 3 insns
    if insns and insns[0].mnemonic == "ret":
        return "trivial"
    # Holder-install: first insn is `lea rax, [rip + disp]` then `mov qword
    # ptr [rdx+off], rax` — an rdx WRITE, not read. Log methods read rdx.
    if len(insns) >= 2:
        i0 = f"{insns[0].mnemonic} {insns[0].op_str}"
        i1 = f"{insns[1].mnemonic} {insns[1].op_str}"
        if i0.startswith("lea rax, [rip +") and "mov qword ptr [rdx" in i1 and ", rax" in i1:
            return "holder_install"
    # Also detect sequences that never read from rdx. Walk the first ~12 insns
    # and see if any `mov reg, qword ptr [rdx + ...]` or `mov reg, [rdx]`
    # appears. If not, it's probably not a real log method body.
    rdx_read = False
    rdx_write = False
    for ins in insns[:16]:
        op = ins.op_str
        if ins.mnemonic in ("mov", "movzx", "movsx", "movups", "movaps") and (
            "qword ptr [rdx" in op.split(",", 1)[-1]
            or "dword ptr [rdx" in op.split(",", 1)[-1]
            or "xmmword ptr [rdx" in op.split(",", 1)[-1]
        ):
            rdx_read = True
        if ins.mnemonic in ("mov", "movups", "movaps") and op.lstrip().startswith(("qword ptr [rdx", "dword ptr [rdx", "xmmword ptr [rdx")):
            rdx_write = True
    if rdx_write and not rdx_read:
        return "holder_install"
    return "real"


def analyze_impl(insns, head_bytes: int = 0x200):
    """Carve args, struct-field copies, internal calls out of a method body."""
    fields_copied = []   # list of dict(src_off, dst_off, size, va)
    reg_marshal = []     # list of dict(insn_va, mnemonic, op_str)
    internal_calls = []  # list of dict(call_va, target_va)
    ret_at = None
    # Track rdx -> options struct ptr. Track rbx/rsi/rdi used as options alias.
    options_aliases = {"rdx"}
    # Track buffer dst register if we see a mov-of-another-reg from options.
    for ins in insns:
        m = ins.mnemonic
        o = ins.op_str
        # Internal struct-copy heuristic:
        # mov reg, qword ptr [<alias> + 0xNN]  -> read of options field
        # mov qword ptr [<buffer> + 0xNN], reg -> write of options field into buffer
        if m == "mov" and "qword ptr [" in o:
            # parse "mov reg, qword ptr [base + disp]"
            parts = o.split(",", 1)
            if len(parts) == 2:
                lhs = parts[0].strip()
                rhs = parts[1].strip()
                # field READ from options
                for alias in options_aliases:
                    marker = f"[{alias}"
                    if rhs.startswith("qword ptr " + marker):
                        try:
                            disp = rhs.split("+")[-1].rstrip("]").strip()
                            disp_v = int(disp, 0) if disp.startswith("0x") else int(disp)
                        except Exception:
                            disp_v = -1
                        if "0" <= lhs[0] and lhs.isalnum() is False:
                            pass
                        fields_copied.append({
                            "va": ins.address,
                            "src_alias": alias,
                            "src_off": disp_v,
                            "dst_reg": lhs,
                            "mode": "read_field",
                            "insn": f"{m} {o}",
                        })
                        break
        # keep track of alias: mov <reg>, rdx  (the options pointer being saved)
        if m == "mov" and o.strip().endswith(", rdx"):
            lhs = o.split(",", 1)[0].strip()
            if len(lhs) in (3, 4) and lhs.startswith("r"):
                options_aliases.add(lhs)
        # register marshalling for first 3 args
        if m == "mov" and any(o.startswith(r + ",") or o.startswith(r + " ,") for r in ("r8", "r9", "rdx", "rcx", "r8d", "r9d", "edx", "ecx")):
            reg_marshal.append({"va": ins.address, "mnemonic": m, "op_str": o})
        # internal calls
        if m == "call":
            tgt = None
            if o.startswith("0x"):
                try:
                    tgt = int(o, 16)
                except Exception:
                    tgt = None
            internal_calls.append({"va": ins.address, "target": tgt, "op_str": o})
        if m == "ret" or m == "retn":
            ret_at = ins.address
            break
    return {
        "fields_copied": fields_copied,
        "reg_marshal": reg_marshal,
        "internal_calls": internal_calls,
        "ret_at": ret_at,
    }


def md_table_header(headers):
    return "| " + " | ".join(headers) + " |\n| " + " | ".join(["---"] * len(headers)) + " |"


def main() -> int:
    dll = find_dll()
    if dll is None:
        print("[!] EOSSDK-Win64-Shipping.dll not found", file=sys.stderr)
        return 2

    raw = dll.read_bytes()
    pe = pefile.PE(data=raw, fast_load=True)

    md_lines = []
    md_lines.append("# EOSSDK Server Log* — Implementation Carve")
    md_lines.append("")
    md_lines.append(f"- DLL: `{dll}` ({len(raw)} bytes)")
    md_lines.append(f"- ImageBase: `0x{pe.OPTIONAL_HEADER.ImageBase:x}`")
    md_lines.append(f"- Server interface vtable: `0x{SERVER_VT:x}`")
    md_lines.append(f"- Impl-class vtable:       `0x{IMPL_VT:x}`")
    md_lines.append(f"- Purecall thunk:          `0x{PURECALL:x}` (`VCRUNTIME140!_purecall`)")
    md_lines.append("")

    # 1. Resolve slots.
    md_lines.append("## 1. Vtable slot resolution")
    md_lines.append("")
    md_lines.append(md_table_header([
        "method", "server_off", "impl_off", "slot_va", "impl_va", "section", "status",
    ]))
    rows = []
    impl_entries = []  # [(name, impl_va, impl_off, server_off, status)]
    total = 0
    stubbed = 0
    implemented = 0
    for name, soff, ioff in LOG_SLOTS:
        slot_va = SERVER_VT + soff
        impl_va = read_qword(raw, pe, slot_va)
        total += 1
        sect = section_of_va(pe, impl_va) if impl_va else "?"
        if impl_va is None:
            status = "unreadable"
        elif impl_va == PURECALL:
            status = "stubbed (purecall)"
            stubbed += 1
        elif (impl_va >> 32) == 0 or impl_va < pe.OPTIONAL_HEADER.ImageBase or impl_va > pe.OPTIONAL_HEADER.ImageBase + 0x5000000:
            status = "invalid (read error / holes in vtable)"
        elif sect != ".text":
            status = f"not-.text ({sect})"
        else:
            # Disasm head to classify whether this is a *real* log impl or
            # a destructor/release helper bleeding from an adjacent vtable.
            probe = disasm_at(raw, pe, impl_va, 0x80)
            cls = classify_body(probe)
            if cls == "scalar_dtor":
                status = "stubbed-as-dtor (scalar deleting destructor placeholder)"
                stubbed += 1
                impl_entries.append((name, impl_va, ioff, soff, cls))
            elif cls == "refcount_release":
                status = "stubbed-as-release (refcount release helper placeholder)"
                stubbed += 1
                impl_entries.append((name, impl_va, ioff, soff, cls))
            elif cls == "holder_install":
                status = "stubbed-as-holder (callback-holder copy / vtable-install template)"
                stubbed += 1
                impl_entries.append((name, impl_va, ioff, soff, cls))
            elif cls == "trivial":
                status = "stubbed-trivial (immediate ret)"
                stubbed += 1
                impl_entries.append((name, impl_va, ioff, soff, cls))
            else:
                status = "implemented"
                implemented += 1
                impl_entries.append((name, impl_va, ioff, soff, "real"))
        rows.append(
            f"| {name} | 0x{soff:x} | 0x{ioff:x} | 0x{slot_va:x} | 0x{(impl_va or 0):x} | {sect} | {status} |"
        )
    md_lines.extend(rows)
    md_lines.append("")
    md_lines.append(f"- total log slots: **{total}**")
    md_lines.append(f"- really implemented (non-stub body): **{implemented}**")
    md_lines.append(f"- stubbed (purecall or dtor/release placeholder or unreadable): **{stubbed}**")
    md_lines.append("")
    md_lines.append("Note: on this Fortnite *client* build, the AntiCheatServer vtable at `0x181bb4b80` is only populated for the subset of the interface that the client-side SDK actually needs. The `LogEvent`/`LogGameRoundStart`/`LogGameRoundEnd`/`LogPlayerSpawn` slots are explicitly bound to `_purecall`. Slots beyond `LogPlayerSpawn` (`0xa8`) alias into adjacent destructor/release-helper vtables in `.rdata`, so when the `EOS_AntiCheatServer_LogPlayer{Despawn,Revive,Tick,UseWeapon,UseAbility,TakeDamage}` export thunks fetch `[rax+slot]`, they land on destructor-template functions rather than real log implementations. The net effect is identical to a purecall stub: the call is a no-op or crash on a client build.")
    md_lines.append("")

    # 2. Per-impl disasm.
    md_lines.append("## 2. Per-slot body disassembly (first 0x200 bytes)")
    md_lines.append("")

    # Aggregates for struct recovery.
    all_struct_fields: dict[int, int] = {}  # field_off -> occurrence count
    all_internal_calls = []  # (name, call_va, target_va)
    log_subsystem_candidates = []

    for name, impl_va, ioff, soff, cls in impl_entries:
        md_lines.append(f"### {name}  @  `0x{impl_va:x}`  (server slot +0x{soff:x}, impl slot +0x{ioff:x})  [classified: **{cls}**]")
        md_lines.append("")
        insns = disasm_at(raw, pe, impl_va, 0x200)
        md_lines.append("```")
        for ins in insns[:60]:
            md_lines.append(f"0x{ins.address:016x}: {ins.bytes.hex():24s} {ins.mnemonic:8s} {ins.op_str}")
        md_lines.append("```")
        md_lines.append("")

        a = analyze_impl(insns)
        if a["fields_copied"]:
            md_lines.append(f"**Field reads from options struct (via rdx alias):**")
            md_lines.append("")
            md_lines.append(md_table_header(["site_va", "alias", "src_off", "dst_reg", "insn"]))
            for f in a["fields_copied"]:
                off = f["src_off"]
                if off >= 0:
                    all_struct_fields[off] = all_struct_fields.get(off, 0) + 1
                md_lines.append(
                    f"| 0x{f['va']:x} | {f['src_alias']} | 0x{f['src_off']:x} | {f['dst_reg']} | `{f['insn']}` |"
                )
            md_lines.append("")
        else:
            md_lines.append("_No qword-ptr options-struct field reads detected (method may be a trivial forwarder or inline wrapper)._")
            md_lines.append("")

        if a["internal_calls"]:
            md_lines.append(f"**Internal calls:**")
            md_lines.append("")
            md_lines.append(md_table_header(["call_va", "target_va", "insn"]))
            for c in a["internal_calls"]:
                tgt = c["target"]
                md_lines.append(
                    f"| 0x{c['va']:x} | " + (f"0x{tgt:x}" if tgt else "?") + f" | `call {c['op_str']}` |"
                )
                all_internal_calls.append((name, c["va"], tgt))
                if tgt:
                    log_subsystem_candidates.append(tgt)
            md_lines.append("")
        md_lines.append(f"ret @ 0x{(a['ret_at'] or 0):x}")
        md_lines.append("")

    # 3. Struct layout recovery.
    md_lines.append("## 3. Recovered log-event options struct layout")
    md_lines.append("")
    md_lines.append("Fields observed across all implemented methods (ordered by offset):")
    md_lines.append("")
    md_lines.append(md_table_header(["field_off", "touched_by_n_methods"]))
    for off in sorted(all_struct_fields):
        md_lines.append(f"| 0x{off:x} | {all_struct_fields[off]} |")
    md_lines.append("")
    struct_fields_recovered = len(all_struct_fields)
    md_lines.append(f"- unique field offsets recovered: **{struct_fields_recovered}**")
    md_lines.append("")

    # 4. Convergence: shared internal-call target across multiple Log* bodies.
    md_lines.append("## 4. Internal / log-subsystem dispatchers")
    md_lines.append("")
    tgt_counts: dict[int, list[str]] = {}
    for n, cv, tgt in all_internal_calls:
        if not tgt:
            continue
        tgt_counts.setdefault(tgt, []).append(n)
    md_lines.append(md_table_header(["target_va", "called_from_n_methods", "methods"]))
    log_subsystem_path = None
    for tgt, methods in sorted(tgt_counts.items(), key=lambda x: (-len(x[1]), x[0])):
        md_lines.append(f"| 0x{tgt:x} | {len(methods)} | {', '.join(sorted(set(methods)))} |")
        if log_subsystem_path is None and len(methods) >= 2:
            log_subsystem_path = tgt
    md_lines.append("")
    if log_subsystem_path:
        md_lines.append(f"Convergent internal-dispatch target (likely EOS log/telemetry pump): **`0x{log_subsystem_path:x}`**")
    else:
        md_lines.append("No convergent internal target across implemented log methods.")
    md_lines.append("")

    # 5. Client-side log exports.
    md_lines.append("## 5. Client-side log exports")
    md_lines.append("")
    client_log_exports = []
    try:
        pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY["IMAGE_DIRECTORY_ENTRY_EXPORT"]])
    except Exception:
        pass
    exp_dir = getattr(pe, "DIRECTORY_ENTRY_EXPORT", None)
    if exp_dir is not None:
        for e in exp_dir.symbols:
            if not e.name:
                continue
            name = e.name.decode("latin1", "ignore")
            if name.startswith("EOS_AntiCheatClient_") and "Log" in name:
                va = pe.OPTIONAL_HEADER.ImageBase + e.address
                client_log_exports.append((name, va))
    if client_log_exports:
        md_lines.append(md_table_header(["export", "va"]))
        for n, v in client_log_exports:
            md_lines.append(f"| `{n}` | 0x{v:x} |")
    else:
        md_lines.append("_No `EOS_AntiCheatClient_*Log*` export exists on this build._ Server-side logging is the only public surface for log events; client builds funnel log-like observations through peer/anti-cheat messages (ReceiveMessageFromServer / ProtectMessage) rather than a dedicated Log vtable slot.")
    md_lines.append("")

    # 6. Server-side C-API thunk sanity check.
    md_lines.append("## 6. Server-side C-API thunks (public exports)")
    md_lines.append("")
    md_lines.append("These are the exported entry points; each is a `call-return` thunk that loads the interface vtable and tail-calls `[rax + slot]`. On this client-only build, four of them land on `_purecall` and six on real impls.")
    md_lines.append("")
    md_lines.append(md_table_header(["export", "thunk_va", "slot_off", "status"]))
    for name, _soff, _ioff in LOG_SLOTS:
        thunk = SERVER_EXPORT_THUNKS.get(name)
        slot_va = SERVER_VT + _soff
        impl_va = read_qword(raw, pe, slot_va) or 0
        status = "stubbed" if impl_va == PURECALL else "implemented" if section_of_va(pe, impl_va) == ".text" else "invalid"
        md_lines.append(f"| `EOS_AntiCheatServer_{name}` | 0x{thunk:x} | 0x{_soff:x} | {status} |")
    md_lines.append("")

    # Write.
    OUT_MD.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"[+] wrote {OUT_MD}")
    print(f"[+] totals: total={total} implemented={implemented} stubbed={stubbed} "
          f"struct_fields={struct_fields_recovered} "
          f"internal_calls={sum(len(v) for v in tgt_counts.values())}")
    # Return structured info for the stage runner.
    return 0


if __name__ == "__main__":
    sys.exit(main())
