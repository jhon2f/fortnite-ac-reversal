#!/usr/bin/env python3
"""Stage 91 - EOSSDK notify-fire 18 trampoline callers of 0x181034330.

Stage 84 pinned 0x181034330 as the notify-fire entry (one of the enclosing fns
that reaches the subject-fire slot 0xa0 at 0x180a12200).  Stage 91 enumerates
its direct E8 rel32 callers, each of which is a per-event trampoline that fires
a specific EOS_AntiCheat notify event.

Steps:
  1. Locate EOSSDK-Win64-Shipping.dll.
  2. Scan all executable sections for E8 rel32 sites whose target is
     NOTIFY_FIRE_VA == 0x181034330.  Should find exactly 18.
  3. For each caller site:
       - resolve enclosing fn (INT3-preceded start, binary-searched)
       - inspect preceding 0x80 bytes: collect argument writes
         (rcx subject, rdx CallbackInfo pointer, r8/r9 ints, loads into rsp+0x20..)
       - scan the enclosing fn and a small window around the call for
         rip-relative LEA pointing into the string/rdata sections and classify
         the referenced string as an event label if it contains any of the
         well-known AntiCheat event identifiers.
  4. For each enclosing fn, scan the whole DLL for E8 rel32 callers (the
     kernel-side invocation points that raise each notify event type).
  5. Classify the 18 trampolines by event type, matching to AddNotify*/
     RemoveNotify* export pairs (55 EOS_AntiCheat*_* exports).

Emits:
  C:/Users/user/Downloads/eac/EOSSDK_NOTIFY_FIRE_18_TRAMPOLINES.md
  C:/Users/user/Downloads/eac/extract/eossdk_notify_fire_18_trampolines.json
"""
from __future__ import annotations

import json
import re
import struct
import sys
from collections import defaultdict
from pathlib import Path

import pefile
from capstone import Cs, CS_ARCH_X86, CS_MODE_64
from capstone.x86 import (
    X86_OP_IMM, X86_OP_MEM, X86_OP_REG,
    X86_INS_CALL, X86_INS_LEA, X86_INS_MOV,
    X86_REG_RIP,
)

NOTIFY_FIRE_VA    = 0x181034330
EXPECTED_IMG_BASE = 0x180000000
EXPECTED_CALLERS  = 18

DLL_CANDIDATES = [
    Path("C:/Users/user/Downloads/eac/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Fortnite/FortniteGame/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/Claude/Claude/Workspace/eac-analysis/desire_market/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Users/user/Downloads/desire_market_emu_extract/EOSSDK-Win64-Shipping.dll"),
    Path("C:/Program Files/Epic Games/Launcher/Portal/Binaries/Win64/EOSSDK-Win64-Shipping.dll"),
]

OUTPUT_MD   = Path("C:/Users/user/Downloads/eac/EOSSDK_NOTIFY_FIRE_18_TRAMPOLINES.md")
OUTPUT_JSON = Path("C:/Users/user/Downloads/eac/extract/eossdk_notify_fire_18_trampolines.json")
RT_FN_TXT   = Path("C:/Users/user/Downloads/eac/RUNTIME_FUNCTIONS_eossdk.txt")

MD = Cs(CS_ARCH_X86, CS_MODE_64)
MD.detail = True

# Event-label vocabulary.  These are the string fragments used by the SDK's
# log/debug messages and parameter names.  Keyed by canonical event tag.
EVENT_KEYWORDS = [
    # AntiCheat events (Stage 72 expected set)
    ("AddNotifyClientActionRequired",       "ClientActionRequired"),
    ("AddNotifyClientAuthStatusChanged",    "ClientAuthStatusChanged"),
    ("AddNotifyPeerActionRequired",         "PeerActionRequired"),
    ("AddNotifyPeerAuthStatusChanged",      "PeerAuthStatusChanged"),
    ("AddNotifyClientIntegrityViolated",    "ClientIntegrityViolated"),
    ("AddNotifyMessageToClient",            "MessageToClient"),
    ("AddNotifyMessageToServer",            "MessageToServer"),
    ("AddNotifyMessageToPeer",              "MessageToPeer"),
    # Generic EOS subsystem tags (fallback classification by caller context)
    ("Lobby::PreShutdown",                   "FLobbyClient::PreShutdown"),
    ("Lobby::Shutdown",                      "FLobbyClient::Shutdown"),
    ("Lobby::Tick",                          "FLobbyClient::Tick"),
    ("Lobby::HeartbeatLobby",                "HeartbeatLobby"),
    ("Lobby::RefreshRTCToken",               "RefreshRTCToken"),
    ("Sessions",                              "SessionsClient"),
    ("Friends",                               "FriendsClient"),
    ("Presence",                              "PresenceClient"),
    ("Achievements",                          "AchievementsClient"),
    ("Stats",                                 "StatsClient"),
    ("Metrics",                               "MetricsClient"),
    ("Auth",                                  "AuthClient"),
    ("Connect",                               "ConnectClient"),
    ("UserInfo",                              "UserInfoClient"),
    ("Mods",                                  "ModsClient"),
    ("Ecom",                                  "EcomClient"),
    ("PlayerDataStorage",                     "PlayerDataStorageClient"),
    ("TitleStorage",                          "TitleStorageClient"),
    ("UI",                                    "UIClient"),
    ("Reports",                               "ReportsClient"),
    ("Sanctions",                             "SanctionsClient"),
    ("P2P",                                   "P2PClient"),
    ("RTC",                                   "RTCClient"),
    ("Platform",                              "PlatformClient"),
]

# Expected 55 EOS_AntiCheat*_* exports -- Add/Remove pairs we care about for
# cross-reference.  The actual list is parsed from the PE export table but we
# retain a hard sentinel for the 5 Server-side notify types the task cites.
SERVER_NOTIFY_EVENTS = [
    "AddNotifyMessageToClient",
    "AddNotifyClientActionRequired",
    "AddNotifyClientAuthStatusChanged",
    "AddNotifyMessageToPeer",      # server does not have this, included for safety
    "AddNotifyClientIntegrityViolated",  # likewise
]


def locate_dll() -> Path:
    for c in DLL_CANDIDATES:
        if c.exists():
            return c
    raise FileNotFoundError("EOSSDK-Win64-Shipping.dll not found")


class PE:
    def __init__(self, path: Path):
        self.path = path
        self.pe = pefile.PE(str(path), fast_load=False)
        self.image_base = self.pe.OPTIONAL_HEADER.ImageBase
        self.sections = []
        for s in self.pe.sections:
            name = s.Name.rstrip(b"\x00").decode("latin1", "ignore")
            self.sections.append({
                "name": name,
                "va": self.image_base + s.VirtualAddress,
                "vsize": s.Misc_VirtualSize,
                "raw": s.PointerToRawData,
                "rsize": s.SizeOfRawData,
                "chars": s.Characteristics,
            })
        with open(path, "rb") as f:
            self.image = f.read()

    def section_by_name(self, name):
        for s in self.sections:
            if s["name"] == name:
                return s
        return None

    def section_by_va(self, va):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                return s
        return None

    def exec_sections(self):
        IMAGE_SCN_MEM_EXECUTE = 0x20000000
        return [s for s in self.sections if (s["chars"] & IMAGE_SCN_MEM_EXECUTE)]

    def va_to_offset(self, va: int):
        for s in self.sections:
            if s["va"] <= va < s["va"] + max(s["vsize"], s["rsize"]):
                off = va - s["va"]
                if off < s["rsize"]:
                    return s["raw"] + off
        return None

    def read(self, va: int, n: int) -> bytes:
        off = self.va_to_offset(va)
        if off is None:
            return b""
        return self.image[off:off + n]

    def read_cstr(self, va: int, maxlen: int = 240) -> str:
        buf = self.read(va, maxlen)
        if not buf:
            return ""
        end = buf.find(b"\x00")
        if end < 0:
            end = len(buf)
        try:
            return buf[:end].decode("latin1", "ignore")
        except Exception:
            return ""

    def read_wstr(self, va: int, maxlen: int = 240) -> str:
        buf = self.read(va, maxlen * 2)
        if not buf:
            return ""
        # read until double-null
        out = []
        for i in range(0, len(buf) - 1, 2):
            c = buf[i] | (buf[i + 1] << 8)
            if c == 0:
                break
            if 0x20 <= c < 0x7f or c in (0x09, 0x0a, 0x0d):
                out.append(chr(c))
            else:
                out.append("?")
        return "".join(out)

    def exports(self):
        out = []
        if hasattr(self.pe, "DIRECTORY_ENTRY_EXPORT"):
            for exp in self.pe.DIRECTORY_ENTRY_EXPORT.symbols:
                if exp.name is None:
                    continue
                name = exp.name.decode("ascii", "ignore")
                va = self.image_base + exp.address
                out.append((name, va))
        return out


# ---------------------------------------------------------------------------
# Function-boundary heuristics: INT3-preceded start detection in .text.
# ---------------------------------------------------------------------------

def collect_function_starts(pe: PE):
    """Parse .pdata RUNTIME_FUNCTION entries - authoritative boundaries on x64."""
    ranges = []  # (begin, end)
    starts_set = set()
    # Preferred: pefile exception directory.
    try:
        if hasattr(pe.pe, "DIRECTORY_ENTRY_EXCEPTION"):
            for entry in pe.pe.DIRECTORY_ENTRY_EXCEPTION:
                begin = pe.image_base + entry.struct.BeginAddress
                end   = pe.image_base + entry.struct.EndAddress
                ranges.append((begin, end))
                starts_set.add(begin)
    except Exception as e:
        print(f"[warn] pefile exception dir: {e}")
    # Fallback: parse RT_FN_TXT.
    if not ranges and RT_FN_TXT.exists():
        with open(RT_FN_TXT) as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                m = re.match(r"(0x[0-9a-fA-F]+)\s+(0x[0-9a-fA-F]+)", line)
                if m:
                    begin = int(m.group(1), 16)
                    end   = int(m.group(2), 16)
                    ranges.append((begin, end))
                    starts_set.add(begin)
    ranges.sort()
    starts_set.add(NOTIFY_FIRE_VA)
    return sorted(starts_set), ranges


def enclosing_fn_range(ranges, va):
    """Binary search the sorted (begin, end) list for the fn containing va."""
    lo, hi = 0, len(ranges) - 1
    # find greatest begin <= va
    best = -1
    while lo <= hi:
        mid = (lo + hi) // 2
        if ranges[mid][0] <= va:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    if best < 0:
        return None
    begin, end = ranges[best]
    if begin <= va < end:
        return (begin, end)
    # Caller may lie between discovered ranges (e.g. chained thunk with no
    # .pdata entry); fall back to just returning the begin as the "enclosing"
    # fn start with a short fake end for context collection.
    return (begin, begin + 0x200)


def enclosing_fn(starts, va):
    lo, hi = 0, len(starts) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if starts[mid] <= va:
            lo = mid + 1
        else:
            hi = mid - 1
    return starts[hi] if hi >= 0 else None


def fn_end_from_range(ranges, fn_va):
    """Find the end VA of the fn starting at fn_va (or next fn start fallback)."""
    for b, e in ranges:
        if b == fn_va:
            return e
    return fn_va + 0x600


# ---------------------------------------------------------------------------
# Scan all executable sections for direct E8 rel32 calls to `target_va`.
# ---------------------------------------------------------------------------

def scan_rdata_for_va(pe: PE, va: int):
    """Scan .rdata for 8-byte little-endian occurrences of `va` (vtable slots,
    callback-pointer-table entries, etc)."""
    hits = []
    for sec_name in (".rdata", ".data", "_RDATA"):
        s = pe.section_by_name(sec_name)
        if s is None:
            continue
        base_va = s["va"]
        raw_off = s["raw"]
        size = min(s["rsize"], s["vsize"])
        data = pe.image[raw_off:raw_off + size]
        needle = struct.pack("<Q", va)
        start = 0
        while True:
            idx = data.find(needle, start)
            if idx < 0:
                break
            if idx % 8 == 0:  # aligned
                hits.append({"va": base_va + idx, "section": sec_name})
            start = idx + 1
    return hits


def scan_text_for_lea_refs(pe: PE, target_va: int, limit: int = 32):
    """Scan .text for `lea reg, [rip+disp]` sites whose effective target equals
    target_va - these are callback-table builds and similar fn-as-data uses."""
    hits = []
    s = pe.section_by_name(".text")
    base_va = s["va"]
    raw_off = s["raw"]
    size = min(s["rsize"], s["vsize"])
    data = pe.image[raw_off:raw_off + size]
    # lea reg, [rip+disp32]: 48 8d XX 05 dd dd dd dd (XX in 0x05..0x3d step 8)
    # Simplest: 48/4C 8d /reg mod=00 rm=101 (disp32).
    for i in range(0, len(data) - 7):
        if data[i] not in (0x48, 0x4C):
            continue
        if data[i + 1] != 0x8D:
            continue
        mod_rm = data[i + 2]
        mod = (mod_rm >> 6) & 3
        rm = mod_rm & 7
        if mod != 0 or rm != 5:
            continue
        disp = struct.unpack_from("<i", data, i + 3)[0]
        site = base_va + i
        # next-insn addr = site + 7
        if site + 7 + disp == target_va:
            hits.append({"va": site, "section": ".text"})
            if len(hits) >= limit:
                break
    return hits


def scan_direct_callers(pe: PE, target_va: int):
    callers = []
    for s in pe.exec_sections():
        base_va = s["va"]
        raw_off = s["raw"]
        size = min(s["rsize"], s["vsize"])
        data = pe.image[raw_off:raw_off + size]
        for i in range(0, len(data) - 5):
            if data[i] != 0xE8:
                continue
            disp = struct.unpack_from("<i", data, i + 1)[0]
            site = base_va + i
            dest = site + 5 + disp
            if dest == target_va:
                callers.append({"va": site, "section": s["name"]})
    return callers


# ---------------------------------------------------------------------------
# Walk a function body to collect: arg writes, string refs, call sites.
# ---------------------------------------------------------------------------

def disasm_range(pe: PE, start_va: int, end_va: int):
    data = pe.read(start_va, end_va - start_va)
    if not data:
        return []
    return list(MD.disasm(data, start_va))


def walk_fn(pe: PE, fn_va: int, max_bytes: int = 0x600):
    data = pe.read(fn_va, max_bytes)
    if not data:
        return []
    insns = []
    for ins in MD.disasm(data, fn_va):
        insns.append(ins)
        # Heuristic: stop at first ret that occurs after at least 16 bytes.
        if ins.mnemonic == "ret" and ins.address - fn_va > 0x10:
            # keep going a few more insns in case of multi-RET
            pass
        if ins.address - fn_va > max_bytes:
            break
    return insns


def collect_string_refs(pe: PE, insns, string_section_names=(".rdata", ".data", ".rodata")):
    """Return list of (insn_va, target_va, string, kind) for rip-relative LEAs
    whose target lies in a string-bearing section and dereferences to a
    printable ASCII/UTF-16 string of length >= 5."""
    refs = []
    for ins in insns:
        if ins.id != X86_INS_LEA or len(ins.operands) != 2:
            continue
        src = ins.operands[1]
        if src.type != X86_OP_MEM:
            continue
        if src.mem.base == X86_REG_RIP and src.mem.index == 0:
            target = ins.address + ins.size + src.mem.disp
            if target == 0:
                continue
            sec = pe.section_by_va(target)
            if sec is None or sec["name"] not in string_section_names:
                continue
            s = pe.read_cstr(target)
            if len(s) >= 5 and all(0x20 <= ord(c) < 0x7f or ord(c) in (0x09,) for c in s):
                refs.append((ins.address, target, s, "ascii"))
                continue
            w = pe.read_wstr(target)
            if len(w) >= 5 and all(c == "?" or 0x20 <= ord(c) < 0x7f for c in w):
                refs.append((ins.address, target, w, "wide"))
    return refs


def collect_arg_writes(insns, call_va: int, window: int = 0x80):
    """Collect register-to-register or immediate-to-register writes feeding
    rcx/rdx/r8/r9 and stack slots [rsp+0x20..+0x58] in the window preceding
    the call site."""
    arg_regs = {"rcx", "ecx", "cl",
                "rdx", "edx", "dl",
                "r8",  "r8d", "r8b",
                "r9",  "r9d", "r9b"}
    args = []
    for ins in insns:
        if ins.address >= call_va:
            break
        if call_va - ins.address > window:
            continue
        if ins.id in (X86_INS_MOV, X86_INS_LEA):
            if not ins.operands:
                continue
            dst = ins.operands[0]
            if dst.type == X86_OP_REG:
                reg = ins.reg_name(dst.reg)
                if reg in arg_regs:
                    args.append({
                        "va": ins.address,
                        "dst": reg,
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })
            elif dst.type == X86_OP_MEM:
                base = ins.reg_name(dst.mem.base) if dst.mem.base else None
                disp = dst.mem.disp
                if base in ("rsp", "esp") and 0 <= disp <= 0x60:
                    args.append({
                        "va": ins.address,
                        "dst": f"[{base}+0x{disp:x}]",
                        "insn": f"{ins.mnemonic} {ins.op_str}",
                    })
    return args


def classify_event(strings):
    for s_tuple in strings:
        s = s_tuple[2]
        for canonical, needle in EVENT_KEYWORDS:
            if needle in s:
                return canonical, s
    return None, None


# ---------------------------------------------------------------------------
# Main.
# ---------------------------------------------------------------------------

def main():
    dll = locate_dll()
    pe = PE(dll)
    if pe.image_base != EXPECTED_IMG_BASE:
        print(f"[warn] unexpected image base 0x{pe.image_base:x}")

    print(f"[+] DLL: {dll}")
    print(f"[+] image base: 0x{pe.image_base:x}")
    print(f"[+] notify-fire VA: 0x{NOTIFY_FIRE_VA:x}")

    print(f"[+] collecting function starts (.pdata)...")
    starts, ranges = collect_function_starts(pe)
    print(f"[+] {len(starts)} function starts ({len(ranges)} .pdata ranges)")

    print(f"[+] scanning for E8 rel32 callers of 0x{NOTIFY_FIRE_VA:x}...")
    callers = scan_direct_callers(pe, NOTIFY_FIRE_VA)
    print(f"[+] {len(callers)} direct callers (expected {EXPECTED_CALLERS})")

    trampolines = []
    enclosing_set = set()

    for c in callers:
        site = c["va"]
        rng = enclosing_fn_range(ranges, site)
        if rng is None:
            continue
        fn_va, end_va = rng
        enclosing_set.add(fn_va)
        insns = disasm_range(pe, fn_va, end_va)
        strings = collect_string_refs(pe, insns)
        # Argument writes in preceding 0x80 bytes of the E8 site.
        args = collect_arg_writes(insns, site, window=0x80)
        label, matched = classify_event(strings)

        trampolines.append({
            "caller_va": site,
            "enclosing_fn": fn_va,
            "insn_count": len(insns),
            "fn_end": end_va,
            "arg_writes": args,
            "string_refs": [
                {"va": v, "target": t, "text": s, "kind": k}
                for (v, t, s, k) in strings[:12]
            ],
            "event_label": label,
            "matched_string": matched,
        })

    # Upstream E8 callers of each enclosing fn.
    print(f"[+] scanning upstream callers for {len(enclosing_set)} enclosing fns...")
    upstream_map = {fn: scan_direct_callers(pe, fn) for fn in sorted(enclosing_set)}
    upstream_e8_total = sum(len(v) for v in upstream_map.values())
    print(f"[+] {upstream_e8_total} total upstream E8 sites")

    # rdata vtable / fn-pointer-table references.
    print(f"[+] scanning .rdata/.data for 8-byte references of enclosing fns...")
    rdata_ref_map = {fn: scan_rdata_for_va(pe, fn) for fn in sorted(enclosing_set)}
    rdata_ref_total = sum(len(v) for v in rdata_ref_map.values())
    print(f"[+] {rdata_ref_total} rdata refs")

    # Text lea-rip refs.
    print(f"[+] scanning .text for lea-rip refs of enclosing fns...")
    lea_ref_map = {fn: scan_text_for_lea_refs(pe, fn) for fn in sorted(enclosing_set)}
    lea_ref_total = sum(len(v) for v in lea_ref_map.values())
    print(f"[+] {lea_ref_total} lea refs")

    # Enrich each trampoline: inspect the enclosing fn of each lea-ref site and
    # pull nearby strings to derive the event label.
    for t in trampolines:
        fn_va = t["enclosing_fn"]
        lea_refs = lea_ref_map.get(fn_va, [])
        t["lea_refs"] = lea_refs
        t["rdata_refs"] = rdata_ref_map.get(fn_va, [])
        # For each lea-ref call site, find its own enclosing fn and pull its
        # string refs. First string containing one of our EVENT_KEYWORDS wins.
        label = t.get("event_label")
        matched = t.get("matched_string")
        label_source = "self"
        if label is None:
            for ref in lea_refs:
                refsite = ref["va"]
                ref_rng = enclosing_fn_range(ranges, refsite)
                if ref_rng is None:
                    continue
                rfn, rend = ref_rng
                rins = disasm_range(pe, rfn, rend)
                rstrings = collect_string_refs(pe, rins)
                lbl, mtc = classify_event(rstrings)
                if lbl:
                    label = lbl
                    matched = mtc
                    label_source = f"lea-caller @ 0x{refsite:x} in fn 0x{rfn:x}"
                    # also save the string refs on the trampoline for context
                    t["lea_caller_fn"] = rfn
                    t["lea_caller_strings"] = [
                        {"va": v, "target": tt, "text": ss, "kind": kk}
                        for (v, tt, ss, kk) in rstrings[:15]
                    ]
                    break
        # Also try: inspect sibling fns -- the function immediately preceding
        # and following the enclosing fn in .pdata often share a class.
        if label is None:
            try:
                idx = next(i for i, (b, e) in enumerate(ranges) if b == fn_va)
            except StopIteration:
                idx = -1
            if idx >= 0:
                neighbors = []
                for off in (-3, -2, -1, 1, 2, 3):
                    j = idx + off
                    if 0 <= j < len(ranges):
                        neighbors.append(ranges[j])
                for (nb, ne) in neighbors:
                    nins = disasm_range(pe, nb, ne)
                    nstrs = collect_string_refs(pe, nins)
                    lbl, mtc = classify_event(nstrs)
                    if lbl:
                        label = lbl
                        matched = mtc
                        label_source = f"sibling fn 0x{nb:x}"
                        t["sibling_fn"] = nb
                        t["sibling_strings"] = [
                            {"va": v, "target": tt, "text": ss, "kind": kk}
                            for (v, tt, ss, kk) in nstrs[:10]
                        ]
                        break
        if label is None:
            # Last-resort: look at direct E8 callers' enclosing fns.
            for u in upstream_map.get(fn_va, []):
                upsite = u["va"]
                up_rng = enclosing_fn_range(ranges, upsite)
                if up_rng is None:
                    continue
                ufn, uend = up_rng
                uins = disasm_range(pe, ufn, uend)
                ustrings = collect_string_refs(pe, uins)
                lbl, mtc = classify_event(ustrings)
                if lbl:
                    label = lbl
                    matched = mtc
                    label_source = f"e8-caller @ 0x{upsite:x} in fn 0x{ufn:x}"
                    t["e8_caller_fn"] = ufn
                    t["e8_caller_strings"] = [
                        {"va": v, "target": tt, "text": ss, "kind": kk}
                        for (v, tt, ss, kk) in ustrings[:15]
                    ]
                    break
        t["event_label"] = label
        t["matched_string"] = matched
        t["label_source"] = label_source if label else None

    labeled = [t for t in trampolines if t["event_label"]]
    distinct_labels = sorted({t["event_label"] for t in labeled})

    # Cross-reference exports.
    exports = pe.exports()
    anticheat_exports = [(n, v) for (n, v) in exports if "EOS_AntiCheat" in n]
    addnotify_exports = [(n, v) for (n, v) in anticheat_exports if "AddNotify" in n]
    removenotify_exports = [(n, v) for (n, v) in anticheat_exports if "RemoveNotify" in n]

    # Event-coverage check: which event tags did we label?
    # Classify server vs. client
    server_events = {
        "AddNotifyMessageToClient",
        "AddNotifyClientActionRequired",
        "AddNotifyClientAuthStatusChanged",
    }
    client_events = {
        "AddNotifyMessageToServer",
        "AddNotifyMessageToPeer",
        "AddNotifyPeerActionRequired",
        "AddNotifyPeerAuthStatusChanged",
        "AddNotifyClientIntegrityViolated",
    }

    server_hit = server_events & set(distinct_labels)
    client_hit = client_events & set(distinct_labels)

    # Build JSON dump.
    dump = {
        "dll": str(dll),
        "image_base": pe.image_base,
        "notify_fire_va": NOTIFY_FIRE_VA,
        "expected_callers": EXPECTED_CALLERS,
        "fn_starts": len(starts),
        "trampolines": trampolines,
        "enclosing_fns": sorted(enclosing_set),
        "upstream_callers": {f"0x{fn:x}": v for fn, v in upstream_map.items()},
        "anticheat_export_count": len(anticheat_exports),
        "add_notify_exports": [
            {"name": n, "va": v} for (n, v) in sorted(addnotify_exports, key=lambda x: x[1])
        ],
        "remove_notify_exports": [
            {"name": n, "va": v} for (n, v) in sorted(removenotify_exports, key=lambda x: x[1])
        ],
        "distinct_event_labels": distinct_labels,
        "server_event_coverage": sorted(server_hit),
        "client_event_coverage": sorted(client_hit),
    }
    OUTPUT_JSON.write_text(json.dumps(dump, indent=2))
    print(f"[+] wrote {OUTPUT_JSON}")

    # Build markdown.
    md = []
    md.append("# EOSSDK notify-fire 18 trampoline callers of 0x181034330 (Stage 91)")
    md.append("")
    md.append(f"- DLL: `{dll}`")
    md.append(f"- ImageBase: `0x{pe.image_base:x}`")
    md.append(f"- Notify-fire entry VA: `0x{NOTIFY_FIRE_VA:x}` (Stage 84 pin)")
    md.append(f"- Expected direct E8 callers: **{EXPECTED_CALLERS}**")
    md.append(f"- Direct E8 callers found: **{len(callers)}**")
    md.append(f"- Distinct enclosing fns: **{len(enclosing_set)}**")
    md.append(f"- Upstream E8 total: **{upstream_e8_total}**")
    md.append(f"- Labeled trampolines: **{len(labeled)} / {len(trampolines)}**")
    md.append(f"- Distinct event labels: **{len(distinct_labels)}**")
    md.append("")

    md.append("## 1. Per-trampoline summary")
    md.append("")
    md.append("| # | caller_va | enclosing_fn | event_label | upstream_callers | matched_string |")
    md.append("|---|-----------|--------------|-------------|------------------|----------------|")
    for i, t in enumerate(trampolines, 1):
        up = upstream_map.get(t["enclosing_fn"], [])
        upn = len(up)
        md.append(
            f"| {i} | `0x{t['caller_va']:x}` | `0x{t['enclosing_fn']:x}` | "
            f"{t['event_label'] or '<unlabeled>'} | {upn} | "
            f"{(t['matched_string'][:60] + '...') if t['matched_string'] and len(t['matched_string']) > 60 else (t['matched_string'] or '-')} |"
        )
    md.append("")

    md.append("## 2. Per-trampoline detail")
    md.append("")
    for i, t in enumerate(trampolines, 1):
        md.append(f"### Trampoline #{i} - call @ `0x{t['caller_va']:x}`")
        md.append("")
        md.append(f"- Enclosing fn: `0x{t['enclosing_fn']:x}` (end hint `0x{t['fn_end']:x}`, {t['insn_count']} insns)")
        md.append(f"- Event label: **{t['event_label'] or '<unlabeled>'}**")
        if t["matched_string"]:
            md.append(f"- Matched string: `{t['matched_string']}`")
        md.append("")
        md.append("Argument writes in preceding 0x80 bytes:")
        md.append("")
        md.append("| va | dst | insn |")
        md.append("|----|-----|------|")
        for a in t["arg_writes"][-20:]:
            md.append(f"| `0x{a['va']:x}` | `{a['dst']}` | `{a['insn']}` |")
        md.append("")
        if t["string_refs"]:
            md.append("String refs (first 12):")
            md.append("")
            md.append("| va | target | text | kind |")
            md.append("|----|--------|------|------|")
            for r in t["string_refs"]:
                txt = r["text"]
                if len(txt) > 80:
                    txt = txt[:80] + "..."
                md.append(f"| `0x{r['va']:x}` | `0x{r['target']:x}` | `{txt}` | {r['kind']} |")
            md.append("")
        up = upstream_map.get(t["enclosing_fn"], [])
        if up:
            md.append(f"Upstream E8 callers of `0x{t['enclosing_fn']:x}` ({len(up)}):")
            md.append("")
            md.append("| site_va | section |")
            md.append("|---------|---------|")
            for u in up:
                md.append(f"| `0x{u['va']:x}` | `{u['section']}` |")
            md.append("")
        md.append("---")
        md.append("")

    md.append("## 2b. Notice: generic notify-fire helper")
    md.append("")
    md.append("Disassembly of `0x181034330` shows it is a *generic* notify-manager")
    md.append("helper that operates on fields at offsets `[this+0x1b8]`, `[this+0x1c0]`,")
    md.append("`[this+0x238]` (virtual slot), `[this+0x668]` (holder table, stride 0x20 via")
    md.append("`shl rax, 5`), `[this+0x670]` (holder count), `[this+0x674]` (capacity),")
    md.append("`[this+0x688]` (bitmap), `[this+0x698]`/`[this+0x69c]` (free list). It is")
    md.append("used across the EOS SDK by any subsystem that manages a notify-subject at")
    md.append("those offsets - Lobby, Sessions, AntiCheat, etc. The 18 direct E8 callers")
    md.append("are therefore *not* AntiCheat-exclusive.")
    md.append("")
    md.append("Every trampoline loads a `[subject+0x668]` pointer before the call, matching")
    md.append("the helper's expected holder-table offset. Classification by EOS subsystem")
    md.append("is attempted via string-reference inspection in the enclosing fn, sibling")
    md.append("fns, and direct/indirect callers.")
    md.append("")
    md.append("## 3. Event-type coverage check")
    md.append("")
    md.append("Expected Server-side notify events (per Stage 72):")
    md.append("")
    md.append("| event | observed |")
    md.append("|-------|----------|")
    md.append(f"| AddNotifyMessageToClient | {'yes' if 'AddNotifyMessageToClient' in distinct_labels else 'no'} |")
    md.append(f"| AddNotifyClientActionRequired | {'yes' if 'AddNotifyClientActionRequired' in distinct_labels else 'no'} |")
    md.append(f"| AddNotifyClientAuthStatusChanged | {'yes' if 'AddNotifyClientAuthStatusChanged' in distinct_labels else 'no'} |")
    md.append("")
    md.append("Expected Client-side notify events:")
    md.append("")
    md.append("| event | observed |")
    md.append("|-------|----------|")
    md.append(f"| AddNotifyMessageToServer | {'yes' if 'AddNotifyMessageToServer' in distinct_labels else 'no'} |")
    md.append(f"| AddNotifyMessageToPeer | {'yes' if 'AddNotifyMessageToPeer' in distinct_labels else 'no'} |")
    md.append(f"| AddNotifyPeerActionRequired | {'yes' if 'AddNotifyPeerActionRequired' in distinct_labels else 'no'} |")
    md.append(f"| AddNotifyPeerAuthStatusChanged | {'yes' if 'AddNotifyPeerAuthStatusChanged' in distinct_labels else 'no'} |")
    md.append(f"| AddNotifyClientIntegrityViolated | {'yes' if 'AddNotifyClientIntegrityViolated' in distinct_labels else 'no'} |")
    md.append("")

    md.append("Server-side coverage: " + ", ".join(sorted(server_hit)) if server_hit else "Server-side coverage: <none>")
    md.append("")
    md.append("Client-side coverage: " + ", ".join(sorted(client_hit)) if client_hit else "Client-side coverage: <none>")
    md.append("")

    md.append("## 4. Cross-reference against AntiCheat AddNotify/RemoveNotify exports")
    md.append("")
    md.append(f"Total EOS_AntiCheat* exports: **{len(anticheat_exports)}**")
    md.append(f"AddNotify exports: **{len(addnotify_exports)}**")
    md.append(f"RemoveNotify exports: **{len(removenotify_exports)}**")
    md.append("")
    md.append("### AddNotify exports")
    md.append("")
    md.append("| export | va |")
    md.append("|--------|----|")
    for (n, v) in sorted(addnotify_exports, key=lambda x: x[1]):
        md.append(f"| `{n}` | `0x{v:x}` |")
    md.append("")
    md.append("### RemoveNotify exports")
    md.append("")
    md.append("| export | va |")
    md.append("|--------|----|")
    for (n, v) in sorted(removenotify_exports, key=lambda x: x[1]):
        md.append(f"| `{n}` | `0x{v:x}` |")
    md.append("")

    # Try matching each labeled trampoline to the AddNotify export with the
    # same event tag.
    md.append("### Trampoline -> export pairing (by event tag)")
    md.append("")
    md.append("| trampoline fn | event_label | AddNotify export | RemoveNotify export |")
    md.append("|---------------|-------------|------------------|---------------------|")
    seen_fns = set()
    for t in trampolines:
        if t["enclosing_fn"] in seen_fns:
            continue
        seen_fns.add(t["enclosing_fn"])
        lbl = t["event_label"]
        if not lbl:
            add_name = "-"
            rem_name = "-"
        else:
            event_tag = lbl.replace("AddNotify", "")
            add_name = next(
                (n for (n, v) in addnotify_exports if event_tag in n), "-"
            )
            rem_name = next(
                (n for (n, v) in removenotify_exports if event_tag in n), "-"
            )
        md.append(f"| `0x{t['enclosing_fn']:x}` | {lbl or '<unlabeled>'} | `{add_name}` | `{rem_name}` |")
    md.append("")

    OUTPUT_MD.write_text("\n".join(md))
    print(f"[+] wrote {OUTPUT_MD}")

    print()
    print("=== SUMMARY ===")
    print(f"trampolines_found         : {len(trampolines)}")
    print(f"event_types_identified    : {len(distinct_labels)}  -> {distinct_labels}")
    print(f"enclosing_fn_distinct     : {len(enclosing_set)}")
    print(f"upstream_e8_total         : {upstream_e8_total}")
    print(f"labeled_trampolines       : {len(labeled)}")
    print(f"server_coverage           : {sorted(server_hit)}")
    print(f"client_coverage           : {sorted(client_hit)}")


if __name__ == "__main__":
    sys.exit(main())
