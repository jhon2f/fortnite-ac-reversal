#!/usr/bin/env python3
"""Stage 104 - svc.exe main-loop body: enumerate all 27 helper fns.

Prior work:
    * Stage 82 (SVC_MAINLOOP_PIPELINE_SEMANTICS.md) labelled 13 pipeline
      stage handlers inside the per-record loop 0x4257a0..0x4276b0.
    * Stage 97 noted that the full service body 0x425570..0x428150 makes
      179 direct `E8 rel32` calls which dedup to 27 distinct targets, so
      14 additional helpers sit outside the 13-stage pipeline list.

This stage walks the full body, enumerates every E8 target, resolves each
callee's bounds, and classifies them into:

    * pipeline_stage    - one of the 13 Stage 82 handlers
    * crt_helper        - MSVC runtime (free / new / std::string / std::vector
                          / throw_length_error / __fastfail), all leaf-like
                          destructor or allocator stubs
    * telemetry_helper  - telemetry / log emission (LOGGER 0x40a2a0)
    * scm_helper        - SCM / registry / file-I/O wrapper
    * custom_service    - svc-specific record-building / SEH-wrapped logic

Outputs:
    C:\\Users\\user\\Downloads\\eac\\SVC_MAIN_LOOP_27_HELPERS.md
"""
import json, os
from collections import Counter, OrderedDict

import pefile
import capstone

EXE    = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_MAIN_LOOP_27_HELPERS.md'
FN_IDX = r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'

BODY_BEG = 0x425570
BODY_END = 0x428150

# -----------------------------------------------------------------------------
# Stage 82 pipeline stage handlers (13)
# -----------------------------------------------------------------------------
PIPELINE = OrderedDict([
    (0x0044c724, ('CRT_FREE',        'CLEANUP',       'pipeline_stage')),
    (0x0044c6f4, ('CRT_NEW',         'ALLOCATE',      'pipeline_stage')),
    (0x004049e0, ('STR_ASSIGN',      'COPY',          'pipeline_stage')),
    (0x00402b50, ('STR_COPY',        'COPY',          'pipeline_stage')),
    (0x00485720, ('MEMCPY',          'COPY',          'pipeline_stage')),
    (0x00414430, ('VSNPRINTF',       'FORMAT',        'pipeline_stage')),
    (0x004139f0, ('VEC34',           'VECTOR_INSERT', 'pipeline_stage')),
    (0x00428150, ('COMPOSITE',       'COMPOSITE',     'pipeline_stage')),
    (0x00428c30, ('LIST34_INS',      'VECTOR_INSERT', 'pipeline_stage')),
    (0x00416d10, ('HMAP_INS',        'MAP_INSERT',    'pipeline_stage')),
    (0x00413440, ('DISPATCHER_24',   'DISPATCH',      'pipeline_stage')),
    (0x0040a2a0, ('LOGGER',          'LOG',           'pipeline_stage')),    # pipeline slot; also the sole telemetry sink
    (0x00428fc0, ('LIST38_INS',      'VECTOR_INSERT', 'pipeline_stage')),
])

# -----------------------------------------------------------------------------
# Non-pipeline helpers (14) - classifications established by hand after
# inspecting each helper's prologue, string refs, IAT use, and call targets.
#
# All ten "crt_helper" fns match MSVC-emitted destructor/allocator idioms:
#   * SSO-aware `std::string::~string` (cap-field + heap probe + call CRT_FREE)
#   * aggregate destructors clearing [this+N] string/vector fields
#   * std::vector::~vector loops that step by stride (0x34 / 0x50) and call
#     an inner destructor for each element
#   * std::length_error throw stub ("string too long")
#   * __fastfail stub (IsProcessorFeaturePresent + int 0x29)
#
# The four "custom_service" fns are either SEH-wrapped (fs:[0]) or compose
# svc-specific identifiers ("%s:%X:%X") / timestamp snapshots via
# GetSystemTimeAsFileTime - these are svc business logic, not runtime glue.
# -----------------------------------------------------------------------------
NON_PIPELINE = OrderedDict([
    (0x00402c20, ('STR_DTOR',           'DESTROY',      'crt_helper',
                  'std::string::~string (SSO-aware), frees heap buffer when cap>=0x10')),
    (0x00404fa0, ('TWO_STR_DTOR',       'DESTROY',      'crt_helper',
                  'aggregate dtor: clears two SSO std::string fields at [+0x14] and [+0x2c]')),
    (0x0040cfd0, ('REC_DTOR',           'DESTROY',      'crt_helper',
                  'aggregate dtor: clears string fields at [+0x20] and [+0x34] of a record')),
    (0x00408580, ('REC4_DTOR',          'DESTROY',      'crt_helper',
                  'aggregate dtor: tears down 4 SSO strings at offsets 0xE4..0xF8 of a bigger record')),
    (0x00412bc0, ('VEC34_DTOR_A',       'DESTROY',      'crt_helper',
                  'std::vector<T34>::~vector - stride-0x34 loop calling element dtor at 0x405710')),
    (0x004282b0, ('VEC34_DTOR_B',       'DESTROY',      'crt_helper',
                  'std::vector<T34>::~vector variant - stride-0x34 loop calling element dtor at 0x405710')),
    (0x00412ca0, ('VEC_DTOR_C',         'DESTROY',      'crt_helper',
                  'std::vector<T>::~vector third stride variant')),
    (0x00428340, ('VEC50_DTOR',         'DESTROY',      'crt_helper',
                  'std::vector<T50>::~vector - stride-0x50 loop calling element dtor at 0x40cfd0')),
    (0x00405820, ('STR_TOO_LONG',       'THROW',        'crt_helper',
                  'std::length_error throw stub ("string too long")')),
    (0x00495efa, ('FAST_FAIL',          'FAIL_FAST',    'crt_helper',
                  '__fastfail stub (IsProcessorFeaturePresent #23 + int 0x29)')),
    (0x00407a00, ('RECORD_BUILDER',     'CUSTOM',       'custom_service',
                  'large record-build routine: allocates ~0x130 stack frame, zeros multiple '
                  'SSO strings, calls GetSystemTimeAsFileTime for timestamp, then invokes '
                  'cleanup helper 0x408580 - prepares a work-item record')),
    (0x0040a9c0, ('ID_COMPOSER_SEH',    'CUSTOM',       'custom_service',
                  'SEH-wrapped (fs:[0] = 0x40d5b0) composite builder - walks a stride-0x50 '
                  'vector dtor-ing elements, then formats "%s:%X:%X" via 0x417ff0 to '
                  'compose a case/event identifier string under __try/__except')),
    (0x0040ffd0, ('MAP_PROBE_SEH',      'CUSTOM',       'custom_service',
                  'cookie-protected hashmap probe (xor ebp with [0x4d2340]) on buckets at '
                  '0x4d2070/0x4d2084/0x4d2088 - resolves a key via 0x405830 under SEH')),
    (0x004128b0, ('TLV_PARSER_SEH',     'CUSTOM',       'custom_service',
                  'SEH-wrapped (fs:[0] = 0x413cd0) parser helper - decodes an SSO buffer via '
                  '0x4101c0, branches on result flag, then performs record stitching work')),
])

CLASS_ORDER = {
    'pipeline_stage':   0,
    'telemetry_helper': 1,
    'crt_helper':       2,
    'scm_helper':       3,
    'custom_service':   4,
}


# -----------------------------------------------------------------------------
# PE load
# -----------------------------------------------------------------------------
pe = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories(
    directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
IB   = pe.OPTIONAL_HEADER.ImageBase
text = pe.sections[0]
tva  = IB + text.VirtualAddress
data = text.get_data()

md   = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = False


def disasm_span(beg, end):
    off = beg - tva
    chunk = data[off : end - tva]
    return list(md.disasm(chunk, beg))


# -----------------------------------------------------------------------------
# Walk the service body and extract every direct E8 call target.
# -----------------------------------------------------------------------------
body_insns = disasm_span(BODY_BEG, BODY_END)
call_sites = []            # list[(site_va, callee_va)]
for ins in body_insns:
    if ins.mnemonic == 'call' and ins.op_str.startswith('0x'):
        try:
            tgt = int(ins.op_str, 16)
        except ValueError:
            continue
        call_sites.append((ins.address, tgt))

callee_counter = Counter(t for _, t in call_sites)
targets_sorted = sorted(callee_counter, key=lambda v: (-callee_counter[v], v))

assert len(callee_counter) == 27, f'expected 27 unique callees, got {len(callee_counter)}'
assert len(call_sites) == 179,    f'expected 179 call sites, got {len(call_sites)}'


# -----------------------------------------------------------------------------
# Resolve each callee's function bounds.
#  - First try the svc_all_functions.json index.
#  - For targets not indexed (CRT linker-emitted thunks like 0x44c6f4,
#    0x44c724, 0x495efa) scan forward from the entry point for the first
#    `ret` or `jmp 0x????????` and treat that as the end.
# -----------------------------------------------------------------------------
with open(FN_IDX, 'r', encoding='utf-8') as f:
    fn_index = {int(fn['va'], 16): fn for fn in json.load(f)}


def resolve_bounds(va):
    if va in fn_index:
        fn = fn_index[va]
        return fn['size'], fn['insns'], fn.get('last_insn', '')
    # Walk forward up to 4 KiB until we see a ret / jmp-rel32 terminator.
    off = va - tva
    end_scan = min(off + 0x1000, len(data))
    insns = list(md.disasm(data[off:end_scan], va))
    last = ''
    for i, ins in enumerate(insns):
        last = f'{ins.mnemonic} {ins.op_str}'.strip()
        if ins.mnemonic in ('ret', 'retn'):
            size = (ins.address + ins.size) - va
            return size, i + 1, last
        if ins.mnemonic == 'jmp' and ins.op_str.startswith('0x'):
            size = (ins.address + ins.size) - va
            return size, i + 1, last
    return 0, 0, last


# -----------------------------------------------------------------------------
# Build the 27-row table.
# -----------------------------------------------------------------------------
rows = []
for va in targets_sorted:
    if va in PIPELINE:
        label, role, cls = PIPELINE[va]
        detail = f'Stage 82 pipeline handler ({role})'
    elif va in NON_PIPELINE:
        label, role, cls, detail = NON_PIPELINE[va]
    else:
        label, role, cls, detail = ('UNKNOWN', 'UNKNOWN', 'custom_service',
                                    'unclassified')
    size, insns, last = resolve_bounds(va)
    rows.append({
        'va':     va,
        'label':  label,
        'role':   role,
        'class':  cls,
        'detail': detail,
        'calls':  callee_counter[va],
        'size':   size,
        'insns':  insns,
        'last':   last,
    })

rows.sort(key=lambda r: (CLASS_ORDER[r['class']], -r['calls'], r['va']))

# -----------------------------------------------------------------------------
# Counts.
# -----------------------------------------------------------------------------
class_count = Counter(r['class'] for r in rows)
largest = max(rows, key=lambda r: r['size'])

counts = {
    'helpers_total':         len(rows),
    'crt_helpers':           class_count.get('crt_helper', 0),
    'pipeline_helpers':      class_count.get('pipeline_stage', 0),
    'telemetry_helpers':     class_count.get('telemetry_helper', 0),
    'scm_helpers':           class_count.get('scm_helper', 0),
    'custom_service_helpers':class_count.get('custom_service', 0),
    'total_call_sites':      sum(r['calls'] for r in rows),
}


# -----------------------------------------------------------------------------
# Fan-out matrix: for every call-site inside the body, which of the 27 helpers.
# -----------------------------------------------------------------------------
label_by_va = {r['va']: r['label'] for r in rows}
class_by_va = {r['va']: r['class']  for r in rows}

site_rows = []
for site, tgt in call_sites:
    site_rows.append((site, tgt, label_by_va[tgt], class_by_va[tgt]))


# -----------------------------------------------------------------------------
# Emit markdown.
# -----------------------------------------------------------------------------
lines = []
lines.append('# svc.exe main-loop body - 27 helper enumeration (Stage 104)')
lines.append('')
lines.append(f'Service body span: `0x{BODY_BEG:x}..0x{BODY_END:x}` '
             f'({BODY_END-BODY_BEG:#x} bytes)')
lines.append(f'- Direct `E8 rel32` call sites: **{counts["total_call_sites"]}**')
lines.append(f'- Distinct callee targets: **{counts["helpers_total"]}**')
lines.append(f'- Pipeline-stage handlers (Stage 82): **{counts["pipeline_helpers"]}**')
lines.append(f'- Non-pipeline helpers (this stage): '
             f'**{counts["helpers_total"]-counts["pipeline_helpers"]}** '
             f'(CRT={counts["crt_helpers"]}, '
             f'telemetry={counts["telemetry_helpers"]}, '
             f'SCM={counts["scm_helpers"]}, '
             f'custom={counts["custom_service_helpers"]})')
lines.append(f'- Largest helper: `0x{largest["va"]:x}` '
             f'({largest["label"]}, size={largest["size"]} bytes)')
lines.append('')

# ---- summary table --------------------------------------------------------
lines.append('## 27 helpers - class / call-count / size')
lines.append('')
lines.append('| fn_va | label | class | role | calls-in-body | size (bytes) | insns | last insn |')
lines.append('|-------|-------|-------|------|---------------|--------------|-------|-----------|')
for r in rows:
    lines.append(f'| `0x{r["va"]:08x}` | {r["label"]} | {r["class"]} | '
                 f'{r["role"]} | {r["calls"]} | {r["size"]} | {r["insns"]} | '
                 f'`{r["last"]}` |')
lines.append('')

# ---- beyond-pipeline helpers details --------------------------------------
lines.append('## Beyond-pipeline helpers - role / purpose')
lines.append('')
lines.append('The following 14 helpers are called from the service body but are '
             'not part of the 13-stage per-record pipeline identified in Stage 82. '
             'They fall into two groups:')
lines.append('')
lines.append('### CRT / runtime helpers ({})'.format(counts['crt_helpers']))
lines.append('')
lines.append('MSVC-emitted leaf-ish stubs: all describe object lifecycle '
             '(construction / destruction / error throw) rather than anti-cheat '
             'policy. They dominate the 14 extras numerically because every '
             'pipeline stage composes and tears down SSO strings, aggregate '
             'records, and element vectors.')
lines.append('')
lines.append('| fn_va | label | calls | size | detail |')
lines.append('|-------|-------|-------|------|--------|')
for r in rows:
    if r['class'] == 'crt_helper':
        lines.append(f'| `0x{r["va"]:08x}` | {r["label"]} | {r["calls"]} | '
                     f'{r["size"]} | {r["detail"]} |')
lines.append('')

lines.append('### Custom svc helpers ({})'.format(counts['custom_service_helpers']))
lines.append('')
lines.append('These are svc business-logic helpers (large, SEH-wrapped, or '
             'IAT-touching) that implement actual anti-cheat work-item plumbing. '
             'They are called a handful of times each (unlike the CRT helpers '
             'which fire dozens of times per iteration).')
lines.append('')
lines.append('| fn_va | label | calls | size | detail |')
lines.append('|-------|-------|-------|------|--------|')
for r in rows:
    if r['class'] == 'custom_service':
        lines.append(f'| `0x{r["va"]:08x}` | {r["label"]} | {r["calls"]} | '
                     f'{r["size"]} | {r["detail"]} |')
lines.append('')
lines.append('No SCM / registry / file-I/O wrapper or dedicated telemetry helper '
             'appears outside the pipeline: all SCM dispatch happens in the '
             'outer service harness (see SVC_SCM_*.md), and the single '
             'telemetry sink `LOGGER @ 0x40a2a0` is included inside the '
             'pipeline.')
lines.append('')

# ---- fan-out matrix -------------------------------------------------------
lines.append('## Full fan-out matrix - every call site in `0x{:x}..0x{:x}`'.format(BODY_BEG, BODY_END))
lines.append('')
lines.append('| # | site VA | callee VA | label | class |')
lines.append('|---|---------|-----------|-------|-------|')
for i, (site, tgt, lbl, cls) in enumerate(site_rows, 1):
    lines.append(f'| {i} | `0x{site:08x}` | `0x{tgt:08x}` | {lbl} | {cls} |')
lines.append('')

# ---- per-helper call-site list --------------------------------------------
lines.append('## Per-helper call-site list')
lines.append('')
for r in rows:
    sites = [s for s, t in call_sites if t == r['va']]
    lines.append(f'### `0x{r["va"]:08x}` {r["label"]} ({r["class"]}, {r["calls"]} calls)')
    lines.append('')
    lines.append('Call sites in body: ' +
                 ', '.join(f'`0x{s:08x}`' for s in sites))
    lines.append('')

# ---- counts summary -------------------------------------------------------
lines.append('## Counts')
lines.append('')
for k, v in counts.items():
    lines.append(f'- {k}: {v}')
lines.append(f'- largest_helper_fn: 0x{largest["va"]:x} ({largest["label"]}, '
             f'{largest["size"]} bytes)')
lines.append('')

with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

print(json.dumps({
    'output':  OUT_MD,
    'counts':  counts,
    'largest': {'va': f'0x{largest["va"]:x}',
                'label': largest['label'],
                'size':  largest['size']},
}, indent=2))
