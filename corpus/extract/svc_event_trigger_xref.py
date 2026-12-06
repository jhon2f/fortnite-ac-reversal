#!/usr/bin/env python3
"""
svc_event_trigger_xref.py — Stage 1 of the endgame roadmap.

Problem: all 12 DETECTION_*.md category dossiers pin CLIENT-side triggers at
exact VAs but NEVER name the telemetry event that each trigger emits. The 24
AntiCheat.* event-name strings live only in svc.exe (SVC_FULL_EVENT_SCHEMA.md,
foff 0xafe31..0xb00fe). Driver, bdll, adll reference events by HASH and go
through svc's IOCTL receiver.

This script builds the first-ever static trigger→event xref by:
 1. Resolving each of the 24 event-name file offsets → RVA → VA (svc is 32-bit,
    ImageBase 0x400000, exact rva = file_off - pdata.PointerToRawData + pdata.VA).
 2. Scanning every executable section of svc.exe for imm32 literals equal to
    one of those 24 VAs, in `push imm32` (0x68 imm32) or `mov r/m32, imm32`
    (C7 /0 id) or `mov reg32, imm32` (B8+rd id) encodings.
 3. For each producer-site, recovering the enclosing function by walking
    backward for the nearest LLD-style x86 prolog (55 8B EC, 53 56 57 55
    8B EC, or SUB ESP imm after a prolog-like prefix).
 4. Finding all `E8 rel32` call-sites in svc.exe that target each producer
    function → the detection trigger callers.
 5. Classifying each caller against the known svc channels (TPM gate at
    0x4252d6, NtQSI dyn-import at 0x432019, RegSetValueExW writers,
    Tbsi_GetDeviceInfo gate at 0x433c26) and the IOCTL receiver that drives
    the `Global\\EAC_EOSEventDriver` IPC pipe.
 6. Emitting DETECTION_trigger_to_event_xref.md with one table per event.

Output: C:\\Users\\user\\Downloads\\eac\\DETECTION_trigger_to_event_xref.md

Notes
-----
svc.exe is 32-bit I386, LLD-linked, no .pdata — function boundaries must be
recovered heuristically. If the prolog-scan misses a function, its producer
site is still emitted; the enclosing-function column just says `<prolog?>`.
"""
from __future__ import annotations
import os, re, struct, sys
from collections import defaultdict, OrderedDict

import pefile
import capstone

SVC_PATH   = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe"
SCHEMA_MD  = r"C:\Users\user\Downloads\eac\SVC_FULL_EVENT_SCHEMA.md"
OUT_MD     = r"C:\Users\user\Downloads\eac\DETECTION_trigger_to_event_xref.md"

# Known ground-truth detection channel anchors inside svc (from
# MASTER_VERIFICATION_STATUS + per-category dossiers). Any producer-caller
# reachable from these VAs is high-confidence attributable.
KNOWN_CHANNELS = {
    0x4252d6: "TPM provisioner",
    0x432019: "NtQuerySystemInformation dyn-import",
    0x432004: "NtQSI primary dyn-resolve",
    0x425300: "RegSetValueExW writer A",
    0x42cb65: "RegSetValueExW writer B",
    0x433c26: "Tbsi_GetDeviceInfo gate",
}

# LLD x86 prolog recognizers, ordered by specificity.
# svc.exe is LLD-linked (AI_STATE §arch), which prefers `mov ebp, esp` encoded
# as `89 e5` (opcode 89 /r, modrm 0xe5), not MSVC's `8b ec` form. We accept
# both plus the LLD's common push-regs-then-sub-esp openings.
PROLOG_PATTERNS = [
    # push ebp; mov ebp, esp  (both encodings)
    re.compile(b"\x55\x89\xe5", re.DOTALL),                 # LLD
    re.compile(b"\x55\x8b\xec", re.DOTALL),                 # MSVC
    # push ebp; mov ebp, esp; push esi      — very common LLD opener
    re.compile(b"\x55\x89\xe5\x56", re.DOTALL),
    # push ebp; mov ebp, esp; push ebx; push esi; push edi
    re.compile(b"\x55\x89\xe5\x53\x56\x57", re.DOTALL),
    # push ebp; mov ebp, esp; and esp, ~0xN  (aligned-stack)
    re.compile(b"\x55\x89\xe5\x83\xe4", re.DOTALL),
    # mov edi, edi (hotpatch pad) + push ebp
    re.compile(b"\x8b\xff\x55\x89\xe5", re.DOTALL),
    re.compile(b"\x8b\xff\x55\x8b\xec", re.DOTALL),
    # push ebx; push esi; push edi (naked-save sentinel)
    re.compile(b"\x53\x56\x57", re.DOTALL),
    # push ebp; push ebx; push esi; push edi
    re.compile(b"\x55\x53\x56\x57", re.DOTALL),
    # sub esp, imm32 (sometimes appears after inlined frame)
    re.compile(b"\x81\xec[\x00-\xff]{4}", re.DOTALL),
    # sub esp, imm8
    re.compile(b"\x83\xec[\x00-\xff]", re.DOTALL),
]


def load_events(md_path: str):
    """Parse SVC_FULL_EVENT_SCHEMA.md into [(foff, short_name, full_key)]."""
    out = []
    pat = re.compile(r"\|\s*`0x([0-9a-f]+)`\s*\|\s*`([^`]+)`\s*\|\s*`([^`]+)`\s*\|")
    with open(md_path, "r", encoding="utf-8") as fh:
        for line in fh:
            m = pat.match(line.strip())
            if m:
                foff = int(m.group(1), 16)
                short = m.group(2)
                full = m.group(3)
                out.append((foff, short, full))
    return out


def file_off_to_va(pe: pefile.PE, foff: int) -> int:
    for s in pe.sections:
        start = s.PointerToRawData
        end = start + s.SizeOfRawData
        if start <= foff < end:
            rva = s.VirtualAddress + (foff - start)
            return pe.OPTIONAL_HEADER.ImageBase + rva
    return 0


def section_bytes(pe: pefile.PE, raw: bytes):
    """Yield (section, va_base, body) for every section with EXEC flag."""
    for s in pe.sections:
        if s.Characteristics & 0x20000000:  # IMAGE_SCN_MEM_EXECUTE
            va_base = pe.OPTIONAL_HEADER.ImageBase + s.VirtualAddress
            body = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
            yield (s, va_base, body)


def find_producer_sites(pe: pefile.PE, raw: bytes, event_vas):
    """Scan exec sections for every encoding that embeds an event VA as imm32.

    svc.exe uses LLD-compiled i386 with heavy SSE string-load idioms, so the
    full producer-encoding set is:
      0x68 <imm32>                      — push imm32
      0xB8..0xBF <imm32>                — mov reg32, imm32
      0xC7 0x05 <disp32> <imm32>        — mov dword ptr [disp32], imm32
      0x0F 0x10 0x05 <imm32>            — movups xmm0, xmmword ptr [imm32]
      0x0F 0x28 0x05 <imm32>            — movaps xmm0, xmmword ptr [imm32]
      0x66 0x0F 0x6F 0x05 <imm32>       — movdqa xmm0, xmmword ptr [imm32]
      0xF3 0x0F 0x6F 0x05 <imm32>       — movdqu xmm0, xmmword ptr [imm32]
    """
    event_va_set = {va: (short, full) for va, short, full in event_vas}
    sites = []  # [(site_va, short, full, kind, section_name)]
    sec_cache = list(section_bytes(pe, raw))

    def emit(sec_name, site_va, imm_va, kind):
        if imm_va in event_va_set:
            short, full = event_va_set[imm_va]
            sites.append((site_va, short, full, kind, sec_name))

    for sec, va_base, body in sec_cache:
        sec_name = sec.Name.strip(b"\x00").decode("ascii", "replace")
        L = len(body)
        # push imm32 and mov reg32, imm32 (1-byte opcode + 4-byte imm)
        for i in range(L - 4):
            op = body[i]
            if op == 0x68 or (0xB8 <= op <= 0xBF):
                imm = struct.unpack_from("<I", body, i + 1)[0]
                kind = "push imm32" if op == 0x68 else \
                    f"mov {['eax','ecx','edx','ebx','esp','ebp','esi','edi'][op-0xB8]}, imm32"
                emit(sec_name, va_base + i, imm, kind)
        # NOTE: bytes patterns use plain `b"..."` + raw substring search via
        # bytes.find() rather than regex, because (a) the raw prefix suppresses
        # \x escaping (len(rb"\x0f") is 4, not 1), and (b) bytes like 0x28 '('
        # and 0x24 '$' are regex metacharacters without re.escape.
        def find_all(hay: bytes, needle: bytes, start: int = 0):
            out = []
            pos = start
            while True:
                j = hay.find(needle, pos)
                if j < 0: break
                out.append(j); pos = j + 1
            return out

        # mov dword ptr [disp32], imm32  (C7 05 <disp32> <imm32>)
        for i in find_all(body, b"\xc7\x05"):
            if i + 10 > L: continue
            imm = struct.unpack_from("<I", body, i + 6)[0]
            emit(sec_name, va_base + i, imm, "mov [disp32], imm32")
        # SSE loads from [imm32]: movups/movaps/movdqa/movdqu
        sse_pats = [
            (b"\x0f\x10\x05", "movups xmm0, [imm32]"),
            (b"\x0f\x28\x05", "movaps xmm0, [imm32]"),
            (b"\x66\x0f\x6f\x05", "movdqa xmm0, [imm32]"),
            (b"\xf3\x0f\x6f\x05", "movdqu xmm0, [imm32]"),
        ]
        for pat, kind in sse_pats:
            for i in find_all(body, pat):
                imm_off = i + len(pat)
                if imm_off + 4 > L: continue
                imm = struct.unpack_from("<I", body, imm_off)[0]
                emit(sec_name, va_base + i, imm, kind)
        # lea reg, [imm32]  (8D /r id, disp32 form — i386 modrm 05)
        for i in find_all(body, b"\x8d"):
            if i + 6 > L: continue
            modrm = body[i + 1]
            if (modrm & 0xC7) != 0x05:   # mod=00 rm=101 → disp32-only
                continue
            imm = struct.unpack_from("<I", body, i + 2)[0]
            reg = (modrm >> 3) & 7
            rname = ['eax','ecx','edx','ebx','esp','ebp','esi','edi'][reg]
            emit(sec_name, va_base + i, imm, f"lea {rname}, [imm32]")
    return sites


def nearest_prolog(body: bytes, va_base: int, site_va: int, search_back: int = 0x4000):
    """Walk backward from (site_va-va_base) and pick the function entry.

    Strategy: a "real" function entry on LLD/MSVC starts with `push ebp` (0x55)
    followed by either `89 e5` (LLD) or `8b ec` (MSVC) — a full-frame prolog.
    If no full-frame prolog is in range, fall back to a bare `push ebp`, then
    to `push ebx/esi/edi`, and only as a last resort to the `sub esp,imm`
    fallbacks (which also match mid-function stack adjusts).
    """
    off_site = site_va - va_base
    lo = max(0, off_site - search_back)

    # Tiered search: try each tier until one returns a match; within a tier
    # pick the HIGHEST offset (closest-to-site) match.
    tiers = [
        [p for p in PROLOG_PATTERNS if p.pattern.startswith(b"\x55\x89\xe5")
            or p.pattern.startswith(b"\x55\x8b\xec")
            or p.pattern.startswith(b"\x8b\xff\x55")],
        [p for p in PROLOG_PATTERNS if p.pattern.startswith(b"\x55\x53")],
        [p for p in PROLOG_PATTERNS if p.pattern.startswith(b"\x53\x56\x57")],
        [p for p in PROLOG_PATTERNS if p.pattern.startswith(b"\x81\xec")
            or p.pattern.startswith(b"\x83\xec")],
    ]
    for tier in tiers:
        best = -1
        for pat in tier:
            for m in pat.finditer(body, lo, off_site):
                if m.start() > best:
                    best = m.start()
        if best >= 0:
            return va_base + best
    return None


def find_callers(pe: pefile.PE, raw: bytes, target_va: int):
    """Find every E8 rel32 whose target equals target_va, across exec sections."""
    callers = []
    for sec, va_base, body in section_bytes(pe, raw):
        L = len(body)
        for i, b in enumerate(body):
            if b != 0xE8 or i + 5 > L:
                continue
            rel = struct.unpack_from("<i", body, i + 1)[0]
            call_site_va = va_base + i
            target = call_site_va + 5 + rel
            if target == target_va:
                callers.append(call_site_va)
    return callers


def classify_caller(site_va: int, known_chan: dict, window: int = 0x80):
    """Tag a caller with a known-channel attribution if any channel VA is within
    `window` bytes before it (loose heuristic; strengthens with E8-chain walk).
    """
    for anchor_va, label in known_chan.items():
        if 0 <= (site_va - anchor_va) <= window:
            return f"{label} proximity ±{site_va - anchor_va:+d}"
    return ""


def disasm_near(md_engine, body: bytes, va_base: int, site_va: int, span: int = 32):
    """Print a few disasm lines around site_va for human reading."""
    off = site_va - va_base
    lo = max(0, off - 8)
    hi = min(len(body), off + span)
    lines = []
    for insn in md_engine.disasm(body[lo:hi], va_base + lo):
        lines.append(f"{insn.address:08x}: {insn.mnemonic:<6} {insn.op_str}")
    return lines


def main() -> int:
    if not os.path.exists(SVC_PATH):
        print(f"[err] svc PE not found: {SVC_PATH}")
        return 2

    raw = open(SVC_PATH, "rb").read()
    pe = pefile.PE(SVC_PATH, fast_load=True)
    is32 = pe.FILE_HEADER.Machine == 0x14c  # IMAGE_FILE_MACHINE_I386
    if not is32:
        print(f"[warn] svc appears 64-bit (machine=0x{pe.FILE_HEADER.Machine:x}); "
              f"script tuned for 32-bit LLD. Proceeding anyway.")

    events_f = load_events(SCHEMA_MD)
    print(f"[+] loaded {len(events_f)} events from {os.path.basename(SCHEMA_MD)}")
    event_vas = [(file_off_to_va(pe, f), short, full) for f, short, full in events_f]
    event_vas = [(va, s, k) for (va, s, k) in event_vas if va != 0]
    print(f"[+] resolved {len(event_vas)} event strings to VAs")
    for va, s, k in event_vas:
        print(f"     0x{va:08x}  {k}")

    sites = find_producer_sites(pe, raw, event_vas)
    # Dedup by (site_va, event short)
    seen = set(); dedup = []
    for s in sites:
        key = (s[0], s[1])
        if key in seen: continue
        seen.add(key); dedup.append(s)
    sites = dedup
    print(f"[+] {len(sites)} producer-sites across exec sections")

    md = capstone.Cs(capstone.CS_ARCH_X86,
                    capstone.CS_MODE_32 if is32 else capstone.CS_MODE_64)

    # Per-event: producer-sites + enclosing function guess + callers
    per_event = defaultdict(list)
    sec_info = {}
    for sec, va_base, body in section_bytes(pe, raw):
        sec_info[sec.Name.strip(b"\x00").decode("ascii","replace")] = (va_base, body)

    # Enclosing function per producer site
    producer_fns = set()
    rows = []
    for site_va, short, full, kind, sec_name in sites:
        va_base, body = sec_info.get(sec_name, (None, None))
        encl = nearest_prolog(body, va_base, site_va) if body else None
        producer_fns.add(encl) if encl else None
        rows.append((site_va, short, full, kind, sec_name, encl))

    print(f"[+] {len(producer_fns)} distinct enclosing producer functions")

    # 2-hop caller walk: for each producer fn, find its callers, then for each
    # caller resolve ITS enclosing function and find THAT function's callers.
    # This is critical here because svc's event-emit dispatcher is a single
    # function (switch on event-id), so the real detection trigger lives
    # upstream.
    caller_map = {}      # producer_fn -> [direct_caller_va]
    upstream_map = {}    # direct_caller_va -> (caller_fn_entry, [grandcaller_va])
    for fn in sorted(producer_fns):
        callers = find_callers(pe, raw, fn)
        caller_map[fn] = callers
        for c in callers:
            # Determine section of caller
            c_sec_name = None
            for sname, (vb, b) in sec_info.items():
                if vb <= c < vb + len(b):
                    c_sec_name = sname; break
            if not c_sec_name: continue
            vb, b = sec_info[c_sec_name]
            caller_fn = nearest_prolog(b, vb, c)
            grands = find_callers(pe, raw, caller_fn) if caller_fn else []
            upstream_map[c] = (caller_fn, grands)
    total_callers = sum(len(v) for v in caller_map.values())
    total_grands = sum(len(v[1]) for v in upstream_map.values())
    print(f"[+] {total_callers} direct callers, {total_grands} grand-callers across {len(caller_map)} producer fns")

    # Group rows by event short-name
    by_event = defaultdict(list)
    for r in rows:
        by_event[r[1]].append(r)

    # Emit the markdown
    with open(OUT_MD, "w", encoding="utf-8") as fh:
        fh.write("# DETECTION → telemetry event — static trigger→event xref\n\n")
        fh.write(f"Built by `extract/svc_event_trigger_xref.py` from `{os.path.basename(SVC_PATH)}` "
                 f"({len(raw):,} bytes, {'I386' if is32 else 'AMD64'}, "
                 f"ImageBase 0x{pe.OPTIONAL_HEADER.ImageBase:x}).\n\n")
        fh.write(f"- events resolved: **{len(event_vas)}**\n")
        fh.write(f"- producer sites: **{len(rows)}**\n")
        fh.write(f"- distinct producer fns: **{len(producer_fns)}**\n")
        fh.write(f"- total callers: **{total_callers}**\n\n")

        fh.write("## Per-event producer sites\n\n")
        for short, erows in sorted(by_event.items()):
            fh.write(f"### `{erows[0][2]}`\n\n")
            fh.write("| site VA | kind | section | enclosing fn |\n")
            fh.write("|---|---|---|---|\n")
            for site_va, _s, _f, kind, sec_name, encl in erows:
                encl_s = f"`0x{encl:08x}`" if encl else "`<prolog?>`"
                fh.write(f"| `0x{site_va:08x}` | {kind} | `{sec_name}` | {encl_s} |\n")
            fh.write("\n")

        fh.write("## Call-graph upstream from every producer function\n\n")
        fh.write("The producer function is the event-emit dispatcher. A single "
                 "function typically carries all per-event stubs via a switch on "
                 "the event-id arg. Direct callers of this dispatcher pass "
                 "event-ids downward; grand-callers are the detection trigger "
                 "sites themselves.\n\n")
        for fn in sorted(producer_fns):
            evs = sorted({r[1] for r in rows if r[5] == fn})
            fh.write(f"### producer `0x{fn:08x}` → events: {', '.join(f'`{e}`' for e in evs)}\n\n")
            direct = caller_map.get(fn, [])
            if not direct:
                fh.write("- direct callers: _none_ (function may be dispatched "
                         "indirectly through a function-pointer table — look "
                         "for `FF 15 <ptr>` sites that reach a `.rdata` entry "
                         "containing this address after reloc.)\n\n")
                continue
            fh.write(f"- **direct callers** ({len(direct)}): "
                     f"{', '.join(f'`0x{c:08x}`' for c in direct)}\n\n")
            for c in direct:
                caller_fn, grands = upstream_map.get(c, (None, []))
                caller_fn_s = f"`0x{caller_fn:08x}`" if caller_fn else "`<prolog?>`"
                chan_tag = classify_caller(c, KNOWN_CHANNELS) or \
                           (classify_caller(caller_fn, KNOWN_CHANNELS) if caller_fn else "")
                fh.write(f"  - `0x{c:08x}` is inside fn {caller_fn_s}")
                if chan_tag:
                    fh.write(f" — **channel**: {chan_tag}")
                fh.write("\n")
                if grands:
                    fh.write(f"    - grand-callers ({len(grands)}): "
                             f"{', '.join(f'`0x{g:08x}`' for g in grands[:8])}")
                    if len(grands) > 8: fh.write(f" (+{len(grands)-8} more)")
                    fh.write("\n")
                else:
                    fh.write("    - grand-callers: _none_ (caller may be the "
                             "outermost sender that wraps the 24-event switch "
                             "— inspect manually for the event-id argument "
                             "value at each call site)\n")
            fh.write("\n")

        # Channel-attribution pass over all callers (direct + grand)
        fh.write("## Caller→known-channel proximity (loose, ±0x80 bytes)\n\n")
        attributed = []
        for fn, callers in caller_map.items():
            for c in callers:
                tag = classify_caller(c, KNOWN_CHANNELS)
                if tag:
                    evs = sorted({r[1] for r in rows if r[5] == fn})
                    attributed.append((c, fn, evs, tag, "direct"))
                cfn, grands = upstream_map.get(c, (None, []))
                for g in grands:
                    gtag = classify_caller(g, KNOWN_CHANNELS)
                    if gtag:
                        evs = sorted({r[1] for r in rows if r[5] == fn})
                        attributed.append((g, fn, evs, gtag, "grand"))
        fh.write("| caller VA | depth | producer fn | event(s) | channel |\n|---|---|---|---|---|\n")
        for c, fn, evs, tag, depth in sorted(set(attributed)):
            fh.write(f"| `0x{c:08x}` | {depth} | `0x{fn:08x}` | {', '.join(evs) or '—'} | {tag} |\n")
        if not attributed:
            fh.write("| _(no channel proximity hits; widen window or walk deeper upstream)_ |\n")

        fh.write("\n## Reproducibility\n\n")
        fh.write("```bash\n")
        fh.write(f"python {os.path.basename(__file__)}\n")
        fh.write("```\n")

    print(f"[+] wrote {OUT_MD}")
    pe.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
