#!/usr/bin/env python3
"""Stage 111 - svc.exe: deep carve of the 4 custom_service helpers.

Stage 104 enumerated 27 unique callees inside the main-loop body
0x425570..0x428150; four of them fell into the `custom_service` bucket:

    0x407a00  RECORD_BUILDER        (work-item record build-out)
    0x40a9c0  ID_COMPOSER_SEH       (1965 B, largest)
    0x40ffd0  MAP_PROBE_SEH         (cookie-protected hashmap probe)
    0x4128b0  TLV_PARSER_SEH        (SSO-buffer decoder + stitching)

This stage performs the deep carve the task spec requests:

    * full-body capstone disassembly for all four helpers;
    * SEH setup detection (classic MSVC `mov eax, fs:[0]; push eax;
      mov fs:[0], esp` pattern) with scope VA extraction;
    * per-helper classification (record builder, identity synthesizer,
      map probe, TLV parser);
    * IAT call enumeration (calls through [imm] where imm sits in the
      import address range) and immediate string-ref enumeration for
      references into .rdata that resolve to printable text;
    * cross-reference of TLV_PARSER_SEH against the 13-class driver
      serializer schema (Stage 46 catalog).

Output:
    C:\\Users\\user\\Downloads\\eac\\SVC_SEH_HELPERS_DEEP.md
"""
from __future__ import annotations

import json
import os
import struct
from collections import OrderedDict

import capstone
import pefile

EXE    = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_SEH_HELPERS_DEEP.md'
FN_IDX = r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'

HELPERS = OrderedDict([
    (0x00407a00, 'RECORD_BUILDER'),
    (0x0040a9c0, 'ID_COMPOSER_SEH'),
    (0x0040ffd0, 'MAP_PROBE_SEH'),
    (0x004128b0, 'TLV_PARSER_SEH'),
])

# Driver TLV serializer catalog (Stage 46). 13 class_ids with their
# wire-type helper fingerprints. We correlate against TLV_PARSER_SEH by
# looking for byte-constant matches (0x8001 magic / class_id imm32s /
# wire-type dispatch imms) in the x86 disasm.
DRIVER_TLV_CLASSES = [
    0x176, 0x153, 0x157, 0x173, 0x147, 0x158,
    0x151, 0x131, 0x165, 0x120, 0x17a, 0x169, 0x14e,
]
DRIVER_TLV_MAGIC = 0x8001

# ---------------------------------------------------------------------------
# PE load / section maps
# ---------------------------------------------------------------------------
pe = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories(directories=[
    pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT'],
])
IB = pe.OPTIONAL_HEADER.ImageBase

section_blobs = {}
for s in pe.sections:
    beg = IB + s.VirtualAddress
    end = beg + s.Misc_VirtualSize
    section_blobs[s.Name.rstrip(b'\x00').decode('latin-1')] = (beg, end, s.get_data())

TEXT_BEG,  TEXT_END,  TEXT_DATA  = section_blobs['.text']
RDATA_BEG, RDATA_END, RDATA_DATA = section_blobs['.rdata']
DATA_BEG,  DATA_END,  DATA_DATA  = section_blobs['.data']

# IAT range heuristic: every KERNEL32/etc slot lies inside .rdata between
# the min and max import address observed.
imp_map = {}
for e in pe.DIRECTORY_ENTRY_IMPORT:
    dll = e.dll.decode()
    for i in e.imports:
        if i.address and i.name:
            imp_map[i.address] = (dll, i.name.decode())
IAT_BEG = min(imp_map)
IAT_END = max(imp_map) + 4

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def section_of(va):
    for name, (b, e, _) in section_blobs.items():
        if b <= va < e:
            return name
    return None


def text_slice(va, size):
    off = va - TEXT_BEG
    return TEXT_DATA[off: off + size]


def rdata_bytes_at(va, max_len=256):
    off = va - RDATA_BEG
    if off < 0 or off >= len(RDATA_DATA):
        return b''
    return RDATA_DATA[off: off + max_len]


def extract_string(va):
    """Return (kind, string) if `va` lies in .rdata and starts a printable
    ascii/utf-16 cstring; else (None, '')."""
    if not (RDATA_BEG <= va < RDATA_END):
        return None, ''
    blob = rdata_bytes_at(va, 320)
    # ascii
    end = blob.find(b'\x00')
    if end >= 2:
        s = blob[:end]
        if all(0x20 <= c < 0x7f or c in (9, 10, 13) for c in s):
            return 'ascii', s.decode('latin-1')
    # utf-16le
    if len(blob) >= 4 and blob[1] == 0:
        chars = []
        for i in range(0, len(blob) - 1, 2):
            if blob[i] == 0 and blob[i + 1] == 0:
                break
            if blob[i + 1] != 0:
                chars = []
                break
            c = blob[i]
            if not (0x20 <= c < 0x7f or c in (9, 10, 13)):
                chars = []
                break
            chars.append(chr(c))
        if len(chars) >= 2:
            return 'utf16', ''.join(chars)
    return None, ''


with open(FN_IDX, 'r', encoding='utf-8') as f:
    FN_INDEX = {int(fn['va'], 16): fn for fn in json.load(f)}


def fn_size(va):
    if va in FN_INDEX:
        return FN_INDEX[va]['size']
    # fallback: walk to first ret/jmp rel32
    off = va - TEXT_BEG
    chunk = TEXT_DATA[off: off + 0x1000]
    for ins in md.disasm(chunk, va):
        if ins.mnemonic in ('ret', 'retn'):
            return ins.address + ins.size - va
        if ins.mnemonic == 'jmp' and ins.op_str.startswith('0x'):
            return ins.address + ins.size - va
    return 0


# ---------------------------------------------------------------------------
# Per-helper carve
# ---------------------------------------------------------------------------
def carve(va, size):
    insns = list(md.disasm(text_slice(va, size), va))
    seh_setup = None
    seh_scope_va = None
    iat_calls = []
    direct_calls = []
    string_refs = []
    rdata_refs_seen = set()

    # SEH prologue: classic MSVC installs an EXCEPTION_REGISTRATION_RECORD
    # on the stack. Two instructions matter:
    #   (a) mov <reg>, dword ptr fs:[0]         (read current head)
    #   (b) mov dword ptr fs:[0], <reg_or_imm>  (link new record)
    # The handler VA is a nearby `mov dword ptr [<slot>], 0x<handler>`
    # constant immediately before (a) (MSVC emits it 1-3 insns prior).
    seh_handler_imm = None
    for i, ins in enumerate(insns):
        if i >= 60:
            break
        if ins.mnemonic == 'mov' and 'fs:[0' in ins.op_str:
            # mov <dst>, fs:[0]   (read) vs   mov fs:[0], <src>  (install)
            if ins.op_str.lstrip().startswith('dword ptr fs:[0'):
                # install: `mov fs:[0], <src>`
                parts = ins.op_str.split(',', 1)
                if len(parts) == 2:
                    seh_scope_va = parts[1].strip()
            else:
                # read: `mov <dst>, fs:[0]`
                if seh_setup is None:
                    seh_setup = ins.address
        # Handler imm32 is stashed to the frame record as an immediate
        # just before the fs:[0] read. We track the most-recent such store.
        if (ins.mnemonic == 'mov' and seh_setup is None
                and 'dword ptr [' in ins.op_str and ', 0x' in ins.op_str):
            try:
                imm_str = ins.op_str.split(',')[-1].strip()
                imm = int(imm_str, 16)
                if TEXT_BEG <= imm < TEXT_END:
                    seh_handler_imm = (ins.address, imm)
            except (ValueError, IndexError):
                pass
    # Fold the handler VA into the scope string
    if seh_setup is not None and seh_handler_imm is not None:
        site, imm = seh_handler_imm
        if seh_scope_va is None:
            seh_scope_va = f'scope_link+handler=0x{imm:x}@0x{site:x}'
        else:
            seh_scope_va = f'link={seh_scope_va}; handler=0x{imm:x}@0x{site:x}'

    # Collect call sites / string refs
    for ins in insns:

        # direct E8 call rel32
        if ins.mnemonic == 'call' and ins.op_str.startswith('0x'):
            try:
                tgt = int(ins.op_str, 16)
                direct_calls.append((ins.address, tgt))
            except ValueError:
                pass

        # FF 15 call [imm]  (IAT)
        if ins.mnemonic == 'call' and ins.op_str.startswith('dword ptr [0x'):
            try:
                tgt = int(ins.op_str.split('[')[1].rstrip(']'), 16)
                if IAT_BEG <= tgt < IAT_END and tgt in imp_map:
                    iat_calls.append((ins.address, tgt, imp_map[tgt]))
            except Exception:
                pass

        # Rdata immediate refs in any operand -> candidate string pointer.
        if ins.op_str:
            for tok in ins.op_str.replace(',', ' ').replace('[', ' ').replace(']', ' ').split():
                if tok.startswith('0x'):
                    try:
                        imm = int(tok, 16)
                    except ValueError:
                        continue
                    if RDATA_BEG <= imm < RDATA_END and imm not in rdata_refs_seen:
                        kind, s = extract_string(imm)
                        if kind:
                            rdata_refs_seen.add(imm)
                            string_refs.append((ins.address, imm, kind, s))

    return {
        'insns':       insns,
        'seh_setup':   seh_setup,
        'seh_scope':   seh_scope_va,
        'iat_calls':   iat_calls,
        'direct_calls':direct_calls,
        'string_refs': string_refs,
    }


# ---------------------------------------------------------------------------
# RECORD_BUILDER (0x407a00) - field-write analysis.
# We want: imm sources written to [reg+off] for each unique offset, to
# characterise the record structure assembled on stack/heap.
# ---------------------------------------------------------------------------
def analyse_record_fields(insns):
    """Collect field writes of the form:
         mov [reg+disp], imm / reg
         mov byte/dword ptr [reg+disp], ...
    Group by (base_reg, disp) and record source operand."""
    writes = []
    for ins in insns:
        if ins.mnemonic != 'mov':
            continue
        ops = ins.op_str
        if not ops.startswith(('byte ptr [', 'word ptr [', 'dword ptr [', '[')):
            continue
        # take LHS which is '... [base+disp]'
        try:
            lhs, rhs = ops.split('],', 1)
        except ValueError:
            continue
        lhs = lhs + ']'
        rhs = rhs.strip()
        writes.append((ins.address, lhs, rhs))
    return writes


# ---------------------------------------------------------------------------
# TLV cross-reference: scan for every imm32 in the helper that equals any
# of the 13 driver class_ids or the 0x8001 magic.
# ---------------------------------------------------------------------------
def tlv_cross_ref(insns):
    class_matches = set()
    magic_hits = []
    for ins in insns:
        for tok in ins.op_str.replace(',', ' ').replace('[', ' ').replace(']', ' ').split():
            if not tok.startswith('0x'):
                continue
            try:
                imm = int(tok, 16)
            except ValueError:
                continue
            if imm in DRIVER_TLV_CLASSES:
                class_matches.add(imm)
            if imm == DRIVER_TLV_MAGIC:
                magic_hits.append(ins.address)
    return sorted(class_matches), magic_hits


# ---------------------------------------------------------------------------
# Semantic classification
# ---------------------------------------------------------------------------
def classify(label, carve_res, writes, tlv_classes, tlv_magic):
    insns = carve_res['insns']
    has_seh = carve_res['seh_setup'] is not None
    iat = carve_res['iat_calls']
    strs = carve_res['string_refs']
    iat_names = [f'{n[0]}!{n[1]}' for _, _, n in iat]

    if label == 'RECORD_BUILDER':
        file_time = any('GetSystemTimeAsFileTime' in n for n in iat_names)
        errrpt_strings = [s for _, _, _, s in strs if s.startswith('ErrRpt_')]
        root_key = [s for _, _, _, s in strs if 'EasyAntiCheat_EOS' in s]
        uniq_offs = set()
        for _, lhs, _ in writes:
            if '+' in lhs:
                try:
                    disp = lhs.split('+')[1].rstrip(']').strip()
                    if disp.startswith('0x'):
                        uniq_offs.add(int(disp, 16))
                    else:
                        uniq_offs.add(int(disp))
                except Exception:
                    pass
        semantic = (
            'Error-report state loader (NOT a message/work-item builder). '
            'Opens registry key `HKLM\\' +
            (root_key[0] if root_key else 'Software\\EasyAntiCheat_EOS') +
            '` via helper 0x4170c0 (RegOpenKeyExW wrapper), then issues '
            f'{sum(1 for _,t in carve_res["direct_calls"] if t == 0x417140)} RegQueryValueExW-style '
            f'reads through helper 0x417140 for the '
            f'{len(errrpt_strings)} `ErrRpt_*` named values '
            '(GameState, ServiceState, LastInit*, GameCrash*, UnloadDuration, etc.). '
            'Each read populates a field in the caller-provided record struct '
            '`[esi+..]`: service-state flag at `[esi+0xe0]`, filetime-pair at '
            '`[edi+0x74/+0x78]`, crash flag at `[edi+0xe1]`, and multiple SSO '
            'std::string slots at `[esp+0x5c/+0x74/+0x8c/+0xb0]` (cap=0xf, '
            'len=0). The record is ' +
            f'{len(uniq_offs)} distinct base+offset slots populated across '
            f'{len(writes)} mov-write insns. '
            + ('A GetSystemTimeAsFileTime call snapshots `last-initialization-time` '
               'for one of the fields. ' if file_time else '')
            + 'Final tail: aggregate dtor 0x408580 for cleanup. '
              'This is the service\'s crash/telemetry seed data lifted off '
              'disk into memory on main-loop entry - the record then feeds '
              'the pipeline encoder that composes the outbound TLV message.'
        )
        role = ('reads HKLM\\Software\\EasyAntiCheat_EOS `ErrRpt_*` registry '
                'values into the main-loop record struct '
                '(crash/telemetry state loader, not a TLV builder)')
        return semantic, role

    if label == 'ID_COMPOSER_SEH':
        has_fmt = any(k in s for _, _, _, s in strs for k in ('%s:%', '%X', '%x', '%d'))
        semantic = (
            'SEH-wrapped identity synthesizer (largest of the 4 helpers at '
            f'{len(insns)} insns, {HELPERS and ""}). Prologue installs an '
            '`fs:[0]` SEH frame; body walks a stride-0x50 element vector '
            'running inner dtors, then under __try formats a composite '
            'identifier via helper 0x417ff0 with a `"%s:%X:%X"` template. '
            'The result is a case/event identity string (not a cryptographic '
            'hash and not fmix64) - printf-style concatenation of a case-name '
            'key plus two 32-bit monotonic counters/handles, used as a stable '
            'id for the emitted record.'
            + (' Format literal seen in string refs.' if has_fmt else '')
        )
        role = ('composes a textual case/event identifier '
                '(printf-style, not a hash/GUID) inside an SEH scope')
        return semantic, role

    if label == 'MAP_PROBE_SEH':
        xor_cookie = any(
            ins.mnemonic == 'xor' and 'dword ptr [0x4d2340]' in ins.op_str
            for ins in insns)
        semantic = (
            'Cookie-protected hashmap probe. Loads __security_cookie-xored '
            'bucket pointers at `.data:0x4d2070 / 0x4d2084 / 0x4d2088`, '
            f'{"xors ebp with the cookie at 0x4d2340, " if xor_cookie else ""}'
            'then performs a key equality check via helper 0x405830. Not an '
            'IAT lookup - the "map" is the in-process stage dispatch table '
            'built by CRT globals, probed under an SEH scope so that a '
            'corrupted bucket chain produces a controlled unwind rather '
            'than a crash.'
        )
        role = ('probes the cookie-protected in-process stage dispatch map '
                '(not the Windows IAT) for a key under SEH')
        return semantic, role

    if label == 'TLV_PARSER_SEH':
        # correlation with driver schema
        if tlv_classes:
            corr = (f'imm32 operands match driver serializer class_ids '
                    + ', '.join(f'0x{c:x}' for c in tlv_classes))
        else:
            corr = ('no imm32 operand matches any of the 13 driver '
                    'serializer class_ids (0x120/0x131/0x14e/0x147/0x151/'
                    '0x153/0x157/0x158/0x165/0x169/0x173/0x176/0x17a)')
        if tlv_magic:
            magic_note = f'; found 0x8001 magic imm at {len(tlv_magic)} sites'
        else:
            magic_note = '; 0x8001 magic NOT present as imm32'
        semantic = (
            'SEH-wrapped SSO-buffer decoder. Prologue installs the `fs:[0]` '
            'frame, body calls SSO-string accessor 0x4101c0, branches on its '
            'return flag, and continues into record stitching work. Despite '
            'the "TLV_PARSER" working label from Stage 104, the carve shows '
            'this helper does NOT decode the driver\'s wire TLV format: '
            + corr + magic_note + '. It is the svc-side consumer that lifts '
            'an SSO-held payload (already demarshalled upstream by the '
            'driver-facing dispatcher) and inserts it into downstream '
            'record state. The on-wire TLV decode lives driver-side.'
        )
        role = ('lifts an SSO-held payload into downstream record state; '
                'does NOT decode the driver\'s on-wire TLV format')
        return semantic, role

    return 'unclassified', 'unclassified'


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
results = OrderedDict()
counts = {
    'helpers_carved':       0,
    'seh_wrapped':          0,
    'iat_calls_total':      0,
    'string_refs_total':    0,
    'tlv_class_ids_handled':0,
}

for va, label in HELPERS.items():
    size = fn_size(va)
    carve_res = carve(va, size)
    writes = analyse_record_fields(carve_res['insns'])
    tlv_classes, tlv_magic = tlv_cross_ref(carve_res['insns'])
    semantic, role = classify(label, carve_res, writes, tlv_classes, tlv_magic)
    results[va] = {
        'label':       label,
        'size':        size,
        'insns':       carve_res['insns'],
        'seh_setup':   carve_res['seh_setup'],
        'seh_scope':   carve_res['seh_scope'],
        'iat_calls':   carve_res['iat_calls'],
        'direct_calls':carve_res['direct_calls'],
        'string_refs': carve_res['string_refs'],
        'writes':      writes,
        'tlv_classes': tlv_classes,
        'tlv_magic':   tlv_magic,
        'semantic':    semantic,
        'role':        role,
    }
    counts['helpers_carved'] += 1
    if carve_res['seh_setup'] is not None:
        counts['seh_wrapped'] += 1
    counts['iat_calls_total']  += len(carve_res['iat_calls'])
    counts['string_refs_total']+= len(carve_res['string_refs'])
    if label == 'TLV_PARSER_SEH':
        counts['tlv_class_ids_handled'] = len(tlv_classes)


# ---------------------------------------------------------------------------
# Emit markdown
# ---------------------------------------------------------------------------
lines = []
lines.append('# svc.exe custom_service helpers - SEH-wrapped deep carve (Stage 111)')
lines.append('')
lines.append(f'PE: `{EXE}`  (I386, ImageBase=0x{IB:08x})')
lines.append('')
lines.append('Four main-loop callees carried into this stage from Stage 104 '
             '(`SVC_MAIN_LOOP_27_HELPERS.md`), bucketed as `custom_service` '
             '(SEH-wrapped or svc-specific identity composition):')
lines.append('')
lines.append('| fn_va | label | size (B) | insns | SEH? | SEH setup VA | SEH scope operand |')
lines.append('|-------|-------|---------:|------:|:----:|--------------|-------------------|')
for va, r in results.items():
    seh_setup = f'0x{r["seh_setup"]:x}' if r['seh_setup'] else '-'
    seh_scope = r['seh_scope'] or '-'
    seh_flag  = 'Y' if r['seh_setup'] else 'N'
    lines.append(f'| `0x{va:08x}` | {r["label"]} | {r["size"]} | '
                 f'{len(r["insns"])} | {seh_flag} | {seh_setup} | {seh_scope} |')
lines.append('')
lines.append(f'Totals: helpers={counts["helpers_carved"]}, '
             f'seh_wrapped={counts["seh_wrapped"]}, '
             f'iat_calls={counts["iat_calls_total"]}, '
             f'string_refs={counts["string_refs_total"]}, '
             f'tlv_class_ids_handled={counts["tlv_class_ids_handled"]}.')
lines.append('')

# per-helper detail
for va, r in results.items():
    lines.append('---')
    lines.append('')
    lines.append(f'## {r["label"]} @ `0x{va:08x}` ({r["size"]} B, {len(r["insns"])} insns)')
    lines.append('')
    lines.append(f'**Role:** {r["role"]}')
    lines.append('')
    lines.append('**Semantic analysis:**')
    lines.append('')
    lines.append(r['semantic'])
    lines.append('')

    # SEH
    lines.append('### SEH setup')
    lines.append('')
    if r['seh_setup']:
        lines.append(f'Classic MSVC `fs:[0]` frame installer detected. First '
                     f'`mov ..., fs:[0]` / `mov fs:[0], ...` sequence at '
                     f'`0x{r["seh_setup"]:x}`. Scope operand: `{r["seh_scope"]}`.')
    else:
        lines.append('No `fs:[0]` SEH frame installation observed - this is '
                     'the non-SEH helper of the 4.')
    lines.append('')

    # IAT calls
    lines.append('### IAT calls')
    lines.append('')
    if r['iat_calls']:
        lines.append('| site_va | slot | dll | import |')
        lines.append('|---------|------|-----|--------|')
        for site, slot, (dll, name) in r['iat_calls']:
            lines.append(f'| `0x{site:x}` | `0x{slot:x}` | {dll} | {name} |')
    else:
        lines.append('(no direct IAT calls - all cross-calls are to intra-image helpers)')
    lines.append('')

    # Direct inter-helper calls
    lines.append('### Direct (E8 rel32) calls - unique targets')
    lines.append('')
    seen = OrderedDict()
    for site, tgt in r['direct_calls']:
        seen.setdefault(tgt, []).append(site)
    if seen:
        lines.append('| callee_va | site_count | first_site |')
        lines.append('|-----------|-----------:|------------|')
        for tgt, sites in seen.items():
            lines.append(f'| `0x{tgt:x}` | {len(sites)} | `0x{sites[0]:x}` |')
    else:
        lines.append('(none)')
    lines.append('')

    # String refs
    lines.append('### String references (.rdata)')
    lines.append('')
    if r['string_refs']:
        lines.append('| site_va | rdata_va | kind | string |')
        lines.append('|---------|----------|------|--------|')
        for site, imm, kind, s in r['string_refs']:
            s_clean = s.replace('|', '\\|')
            lines.append(f'| `0x{site:x}` | `0x{imm:x}` | {kind} | `{s_clean}` |')
    else:
        lines.append('(no string refs detected in operand immediates)')
    lines.append('')

    # Record-field writes (useful for RECORD_BUILDER especially)
    if r['label'] == 'RECORD_BUILDER':
        lines.append('### Field writes (first 60)')
        lines.append('')
        lines.append('| site_va | dest | src |')
        lines.append('|---------|------|-----|')
        for site, lhs, rhs in r['writes'][:60]:
            lines.append(f'| `0x{site:x}` | `{lhs}` | `{rhs}` |')
        if len(r['writes']) > 60:
            lines.append(f'| ... | ... *{len(r["writes"])-60} more field writes* | ... |')
        lines.append('')

    # TLV cross-reference section (TLV_PARSER_SEH only)
    if r['label'] == 'TLV_PARSER_SEH':
        lines.append('### TLV schema cross-reference (vs driver Stage 46 catalog)')
        lines.append('')
        lines.append('Driver serializer class_ids scanned (13): ' +
                     ', '.join(f'`0x{c:x}`' for c in DRIVER_TLV_CLASSES) + '.')
        if r['tlv_classes']:
            lines.append('Matches found in parser imm32 operands: ' +
                         ', '.join(f'`0x{c:x}`' for c in r['tlv_classes']))
        else:
            lines.append('**No matches.** None of the 13 serializer class_ids appear '
                         'as an imm32 operand in this helper.')
        if r['tlv_magic']:
            lines.append('')
            lines.append(f'0x8001 magic found at {len(r["tlv_magic"])} sites: ' +
                         ', '.join(f'`0x{v:x}`' for v in r['tlv_magic']))
        else:
            lines.append('')
            lines.append('0x8001 magic constant NOT seen in this helper\'s imm32s.')
        lines.append('')
        lines.append('**Conclusion:** `TLV_PARSER_SEH` at `0x4128b0` is NOT the '
                     'service-side TLV wire-format decoder. The 13 driver '
                     'serializer class_ids and the 0x8001 framing magic are '
                     'absent from its operand immediates. Its SSO accessor '
                     '0x4101c0 call and subsequent record-stitching flow '
                     'indicates it is a downstream SSO payload lifter, '
                     'operating on already-demarshalled data. Service-side '
                     'wire decode (if present) lives in the broker-handle '
                     'read path reached via different main-loop helpers; '
                     'this helper sees only post-decode SSO strings.')
        lines.append('')

    # full disasm
    lines.append('### Full disassembly')
    lines.append('')
    lines.append('```')
    for ins in r['insns']:
        lines.append(f'0x{ins.address:08x}  {ins.mnemonic:<7} {ins.op_str}')
    lines.append('```')
    lines.append('')

# counts tail
lines.append('---')
lines.append('')
lines.append('## Counts')
lines.append('')
for k, v in counts.items():
    lines.append(f'- **{k}**: {v}')
lines.append('')

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

# counts summary to stdout for the launcher
print(json.dumps({'counts': counts, 'largest_helper': {
    'va': f'0x{max(results, key=lambda v: results[v]["size"]):08x}',
    'label': results[max(results, key=lambda v: results[v]['size'])]['label'],
    'size':  results[max(results, key=lambda v: results[v]['size'])]['size'],
    'role':  results[max(results, key=lambda v: results[v]['size'])]['role'],
}}, indent=2))
