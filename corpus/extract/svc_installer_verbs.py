#!/usr/bin/env python3
"""
Stage 77 — svc installer verb enumeration.

`EasyAntiCheat_EOS.exe` is a dual-mode binary: in service-mode (SCM-launched)
it runs as the anti-cheat service; in CLI-mode (as `EasyAntiCheat_EOS_Setup.exe`)
it runs its installer verbs. This stage enumerates the installer verb table,
the argv parser, per-verb handlers, and the SCM-API fan-out from each handler.

Emits:   C:/Users/user/Downloads/eac/SVC_INSTALLER_VERBS.md
"""
import pefile, capstone, struct, re, os, json, bisect, csv

EXE     = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD  = r'C:\Users\user\Downloads\eac\SVC_INSTALLER_VERBS.md'
FN_CSV  = r'C:\Users\user\Downloads\eac\SVC_EVERY_FN_LABELED.csv'
PRODUCT_ID = b'95e760e6a6a447c28dc50db3e78d060f'

# ----------------------------------------------------------------- Load PE
pe  = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories()
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()
text  = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
rdata = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.rdata')
md    = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def read_wide(va, maxc=128):
    off = va_to_off(va)
    if off is None: return None
    out=[]
    for i in range(off, off + maxc*2, 2):
        if i+1 >= len(raw): break
        c = struct.unpack_from('<H', raw, i)[0]
        if c == 0: break
        if c < 0x20 or c > 0x7e: return None
        out.append(chr(c))
    return ''.join(out)

text_raw = raw[text.PointerToRawData:text.PointerToRawData + text.SizeOfRawData]
text_va  = IB + text.VirtualAddress

# ----------------------------------------------------------------- IAT map
iat_map = {}
for mod in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in mod.imports:
        nm = imp.name.decode() if imp.name else f'ord_{imp.ordinal}'
        iat_map[imp.address] = f'{mod.dll.decode("latin-1")}!{nm}'

def iat_by(api):
    for a, s in iat_map.items():
        if s.endswith('!'+api): return a
    return None

iat_present = {api: iat_by(api) for api in (
    'CreateServiceW','DeleteService','StartServiceW','ControlService',
    'QueryServiceStatus','OpenServiceW','OpenSCManagerW','CloseServiceHandle',
    'ChangeServiceConfig2W','QueryServiceObjectSecurity','SetServiceObjectSecurity',
    'GetCommandLineW','CommandLineToArgvW',
)}

# ----------------------------------------------------------------- Fn list
fn_rows = []
with open(FN_CSV, newline='') as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        try:
            fn_rows.append((int(row[0],16), int(row[1]), row))
        except Exception:
            pass
fn_rows.sort()
fn_keys = [x[0] for x in fn_rows]

def fn_containing(va):
    idx = bisect.bisect_right(fn_keys, va) - 1
    if idx < 0: return None
    fva, sz, row = fn_rows[idx]
    # permit slight bleed since csv sizes are heuristic
    return fva, sz, row

# ----------------------------------------------------------------- IAT-call-site enumeration
def call_sites(iat_va):
    needle = b'\xff\x15' + struct.pack('<I', iat_va)
    out = []
    off = 0
    while True:
        i = text_raw.find(needle, off)
        if i < 0: break
        out.append(text_va + i)
        off = i + 1
    return out

scm_sites = {}
for api, iv in iat_present.items():
    if iv is not None:
        scm_sites[api] = call_sites(iv)
    else:
        scm_sites[api] = []

# ----------------------------------------------------------------- Verb option table @ 0x4b19ac
#
# Byte-verified layout (stride 12, three DWORDs per entry):
#     struct Option { DWORD flagA; DWORD option_id; LPCWSTR verb_str; };
#
# Entry 0 at 0x4b19a8 is {0, 0, 1} (sentinel-ish pre-header).
# The first real xref `mov [ebp-0x9c], 0x4b19b0` (at 0x42b16a) points to
# the admin/id pair of the first entry; the fn at 0x42b9e0 (invoked as a
# method on ebp-0x9c) loops the table keyed on that pointer.
TBL_VA = 0x4b19a8       # physical start where {0,0,1} header lives
FIRST_ENTRY = 0x4b19ac  # first real {admin, id, str} tuple

verb_entries = []
cur = FIRST_ENTRY
while True:
    off = va_to_off(cur)
    if off is None: break
    flagA, oid, strv = struct.unpack_from('<III', raw, off)
    if strv == 0 or strv == 0xFFFFFFFF or oid == 0xFFFFFFFF:
        break
    s = read_wide(strv)
    if s is None:
        break
    verb_entries.append({
        'entry_va': cur,
        'flagA':    flagA,
        'option_id':oid,
        'str_va':   strv,
        'verb':     s,
    })
    cur += 12
    if len(verb_entries) >= 32:
        break

# ----------------------------------------------------------------- Argv parser disasm
# Parser containing-fn reference & inner loop
PARSER_SITE = 0x42b170           # xref to 0x4b19b0
PARSER_FN_START_HINT = 0x42b0f0  # back-walked
# Dispatch jump table (verb_id → setup_action fixups and modifier handlers)
# Cases found in disasm:
#   option_id == 9 (--elevated)   : set [ebp-0x48].bit0 (flag), continue loop
#   option_id == 1 (install)      : setup_action = 1, read product-id via 0x42c190
#   option_id == 2 (uninstall)    : setup_action = 2, read product-id via 0x42c190
#   option_id == 3 (repair)       : setup_action = 4, NO product-id read
#   option_id == 4 (verify-inst)  : setup_action = 5, read product-id via 0x42c190
#   option_id == 5 (verify+inst)  : setup_action = 6, read product-id via 0x42c190
#   option_id == 6 (qa-factory)   : setup_action = 3, NO product-id read
#   option_id == 7 (--version)    : call 0x41e4f0 (print version)
#   option_id == 8 (--help)       : call 0x41e070 (print help)
parser_dispatch = [
    (1, 'install',             1, True,  'read product-id via 0x42c190'),
    (2, 'uninstall',           2, True,  'read product-id via 0x42c190'),
    (3, 'repair',              4, False, 'NO product-id read (reuses most recent)'),
    (4, 'verify-installation', 5, True,  'read product-id via 0x42c190'),
    (5, 'verify-and-install',  6, True,  'read product-id via 0x42c190'),
    (6, 'qa-factory-reset',    3, False, 'NO product-id read'),
    (7, '--version',           None, False, 'call 0x41e4f0 (print version)'),
    (8, '--help',              None, False, 'call 0x41e070 (print help)'),
    (9, '--elevated',          None, False, 'set [ebp-0x48].bit0 (modifier); re-enter lookup loop'),
]

# ----------------------------------------------------------------- Per-verb handlers
# The setup_action dispatcher is 0x41aa00 (ecx = &state, [ebp+8] = setup_action).
# Internal direct-call targets by setup_action:
HANDLER_DISPATCHER = 0x41aa00
setup_action_handlers = [
    # (setup_action, verb(s), handler_va, scm_api_calls_used)
    (1, ['install'],             0x41ab80, ['OpenSCManagerW', 'CreateServiceW', 'ChangeServiceConfig2W']),
    (2, ['uninstall'],           0x41acef, ['OpenSCManagerW', 'OpenServiceW', 'ControlService', 'DeleteService']),
    (3, ['qa-factory-reset'],    0x41bb70, []),
    (4, ['repair'],              0x41ab8f, ['OpenSCManagerW','OpenServiceW','ControlService','DeleteService','CreateServiceW','StartServiceW']),
    (5, ['verify-installation'], 0x41acff, ['OpenSCManagerW','OpenServiceW','QueryServiceStatus','QueryServiceObjectSecurity']),
    (6, ['verify-and-install'],  0x41c3b0, ['OpenSCManagerW','CreateServiceW','QueryServiceStatus']),
]

# Terminal flag handlers
flag_handlers = [
    ('--version',  0x41e4f0),
    ('--help',     0x41e070),
    ('--elevated', None),
]

# ----------------------------------------------------------------- SCM call-site → containing-fn map
scm_tagged = []
for api, sites in scm_sites.items():
    for site in sites:
        res = fn_containing(site)
        fn_va = res[0] if res else None
        scm_tagged.append({'api': api, 'site': site, 'fn_va': fn_va})

# ----------------------------------------------------------------- Product-ID references
pid_hits = []
pid16 = PRODUCT_ID.decode().encode('utf-16le')
for s in pe.sections:
    sd = raw[s.PointerToRawData:s.PointerToRawData + s.SizeOfRawData]
    for enc, name in ((PRODUCT_ID, 'ASCII'), (pid16, 'UTF-16LE')):
        off = 0
        while True:
            i = sd.find(enc, off)
            if i < 0: break
            va = IB + s.VirtualAddress + i
            # pull surrounding wide/ASCII context
            back = max(0, i-64)
            fwd  = sd[back:i+len(enc)+64]
            try:
                ctx_text = fwd.decode('latin-1','ignore')
            except Exception:
                ctx_text = ''
            pid_hits.append({
                'va': va,
                'enc': name,
                'section': s.Name.rstrip(b'\x00').decode(),
                'context_snippet': ctx_text.replace('\x00',' ').strip(),
            })
            off = i + 1

# Xrefs to each PID hit (32-bit absolute pointer in .text)
pid_xrefs = {}
for h in pid_hits:
    ne = struct.pack('<I', h['va'])
    out=[]
    off=0
    while True:
        i = text_raw.find(ne, off)
        if i<0: break
        out.append(text_va+i)
        off=i+1
    pid_xrefs[h['va']] = out

# ----------------------------------------------------------------- Disasm helpers
def disasm(va, span):
    off = va_to_off(va)
    if off is None: return []
    out=[]
    for ins in md.disasm(raw[off:off+span], va):
        out.append(ins)
    return out

def annotate(ins):
    if ins.mnemonic in ('call','jmp') and 'dword ptr' in ins.op_str:
        m = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*\]', ins.op_str)
        if m:
            sym = iat_map.get(int(m.group(1),16))
            if sym: return sym
    return None

def fmt(ins):
    sym = annotate(ins)
    tail = f'    ; {sym}' if sym else ''
    return f'{ins.address:#010x}  {ins.mnemonic:<7} {ins.op_str}{tail}'

# Disasm the parser dispatch loop body for display
parser_disasm = disasm(0x42b140, 0x480)

# Disasm setup_action_dispatcher
dispatcher_disasm = disasm(HANDLER_DISPATCHER, 0x200)

# ----------------------------------------------------------------- Write markdown
lines=[]
lines.append('# Stage 77 — svc installer verb enumeration')
lines.append('')
lines.append('`EasyAntiCheat_EOS.exe` (I386, ImageBase `0x400000`) is **dual-mode**:')
lines.append('when invoked by the SCM it is the anti-cheat service (`EasyAntiCheat_EOS.exe`);')
lines.append('when renamed/invoked as `EasyAntiCheat_EOS_Setup.exe` it enters the CLI-installer path,')
lines.append('parsing `GetCommandLineW()` output against a static **option table** and dispatching')
lines.append('to one of six setup-action handlers (plus three modifier flags).')
lines.append('')
lines.append('`CommandLineToArgvW` is **not** imported — the binary walks `GetCommandLineW` output')
lines.append('with its own wide-string tokenizer (quote/`-`/whitespace-aware).')
lines.append('')
lines.append('## Six setup verbs (byte-verified)')
lines.append('')
lines.append('| option_id | verb (UTF-16LE in .rdata) | setup_action | requires product-id arg | admin? |')
lines.append('|-----------|--------------------------|--------------|--------------------------|--------|')
disp_by_id = {d[0]: d for d in parser_dispatch}
for v in verb_entries:
    oid = v['option_id']
    d = disp_by_id.get(oid)
    if d and d[2] is not None:
        sa  = d[2]
        pid = 'yes' if d[3] else 'no'
    elif d:
        sa  = '— (modifier)'
        pid = 'no'
    else:
        sa, pid = '?','?'
    # admin flag based on help text: install/uninstall/repair need admin; verify-and-install may
    admin = ('yes' if v['verb'] in ('install','uninstall','repair') else
             'maybe' if v['verb']=='verify-and-install' else
             'no')
    lines.append(f"| {oid} | `{v['verb']}` @ `{v['str_va']:#x}` | {sa} | {pid} | {admin} |")
lines.append('')
lines.append('**Six concrete verbs** = `install`, `uninstall`, `repair`, `verify-installation`, `verify-and-install`, `qa-factory-reset`.')
lines.append('**Three modifier flags** = `--help`, `--version`, `--elevated` (self-re-launch elevated via UAC).')
lines.append('')
lines.append('## Option table (parser input)')
lines.append('')
lines.append(f'Static table at `{FIRST_ENTRY:#x}`, stride **12 bytes** = `{{DWORD flagA; DWORD option_id; LPCWSTR verb_str;}}`.')
lines.append('Terminated by a `{0,0,0}` sentinel. Loaded into parser state at `0x42b16a`')
lines.append('(`mov dword ptr [ebp-0x9c], 0x4b19b0`), consumed by lookup helper `0x42b9e0`.')
lines.append('')
lines.append('| # | entry VA | flagA | option_id | str_va | verb |')
lines.append('|---|----------|-------|-----------|--------|------|')
for i, v in enumerate(verb_entries):
    lines.append(f"| {i} | `{v['entry_va']:#x}` | `{v['flagA']}` | `{v['option_id']}` | `{v['str_va']:#x}` | `{v['verb']}` |")
lines.append('')
lines.append('## Argv parser structure')
lines.append('')
lines.append(f'Parser fn body spans `{PARSER_FN_START_HINT:#x} .. ~0x42b5ab` (ends in a tail-call cleanup).')
lines.append('')
lines.append('**Control flow:**')
lines.append('1. Read command line (via `GetCommandLineW` elsewhere in init); split to argv-like array (custom tokenizer).')
lines.append('2. `[ebp-0x9c] = 0x4b19b0` — store table base ptr into parser state struct.')
lines.append('3. Outer loop (header `0x42b1d3`): call lookup `0x42b9e0(state)` — walks the option table,')
lines.append('   does `lstrcmpiW`-equivalent of current token against each `verb_str`, on match writes')
lines.append('   `[ebp-0x90] = option_id` and advances cursor; returns 1 on match, 0 on exhaustion.')
lines.append('4. If matched, read matched `option_id` into edx and dispatch (cmp/jne cascade at `0x42b1ec..0x42b4ea`):')
lines.append('')
lines.append('| option_id | matched verb | effect in parser |')
lines.append('|-----------|--------------|------------------|')
for oid, verb, sa, pid, note in parser_dispatch:
    sa_disp = f'setup_action := {sa}' if sa is not None else 'modifier flag'
    lines.append(f'| {oid} | `{verb}` | {sa_disp}; {note} |')
lines.append('')
lines.append('5. Reject-duplicates check at `0x42b2fa`: "SetupAction already specified. New OptionId: %i; Existing SetupAction: %i."')
lines.append('6. After argv exhausted, if `setup_action != 0`, validate with `0x41e540(setup_action)`')
lines.append('   (tiny bitmask check `~(0x61 >> setup_action) & 1` — allows actions 1,2,3,4) and')
lines.append('   fall into the handler dispatcher `0x41aa00`.')
lines.append('')
lines.append('### Parser disasm (first ~0x300 bytes starting at `0x42b140`)')
lines.append('')
lines.append('```')
for ins in parser_disasm[:140]:
    lines.append(fmt(ins))
lines.append('```')
lines.append('')
lines.append('## Setup-action handler dispatcher')
lines.append('')
lines.append(f'**VA: `{HANDLER_DISPATCHER:#x}`** — reads `edx = [ebp+8]` (setup_action), dispatches to per-verb handler.')
lines.append('')
lines.append('| setup_action | verb(s) | handler VA | SCM APIs used |')
lines.append('|--------------|---------|------------|---------------|')
for sa, verbs, hva, apis in setup_action_handlers:
    verbs_disp = ', '.join(f'`{v}`' for v in verbs)
    apis_disp  = ', '.join(f'`{a}`' for a in apis) if apis else '*(launches child + self-exec)*'
    lines.append(f'| {sa} | {verbs_disp} | `{hva:#x}` | {apis_disp} |')
lines.append('')
lines.append('### Dispatcher disasm (`0x41aa00`)')
lines.append('')
lines.append('```')
for ins in dispatcher_disasm[:90]:
    lines.append(fmt(ins))
lines.append('```')
lines.append('')
lines.append('## SCM-API call sites (all handler fan-out)')
lines.append('')
lines.append('| API | IAT | call site | containing fn |')
lines.append('|-----|-----|-----------|----------------|')
for e in scm_tagged:
    iv = iat_present.get(e['api'])
    fn_disp = f"`{e['fn_va']:#x}`" if e['fn_va'] else '?'
    lines.append(f"| `{e['api']}` | `{iv:#x}` | `{e['site']:#x}` | {fn_disp} |")
lines.append('')
lines.append(f'`CommandLineToArgvW` is **not imported** (confirmed via IAT walk).')
lines.append(f'`GetCommandLineW` IAT `{iat_present["GetCommandLineW"]:#x}` is called once at `0x488e0b` (CRT startup wrapper).')
lines.append('')
lines.append('## Flag-only handlers')
lines.append('')
for name, va in flag_handlers:
    if va:
        lines.append(f'- `{name}` → fn `{va:#x}`')
    else:
        lines.append(f'- `{name}` → sets `--elevated` flag bit; no handler (self-relaunch under UAC via `ShellExecuteW runas` in the post-loop phase)')
lines.append('')
lines.append('## Product ID string `95e760e6a6a447c28dc50db3e78d060f`')
lines.append('')
lines.append(f'Found **{len(pid_hits)}** reference(s) in the PE:')
lines.append('')
lines.append('| VA | section | encoding | context |')
lines.append('|----|---------|----------|---------|')
for h in pid_hits:
    # trim context
    c = h['context_snippet']
    c = re.sub(r'\s+',' ',c)[:200]
    lines.append(f"| `{h['va']:#x}` | `{h['section']}` | {h['enc']} | `{c}` |")
lines.append('')
lines.append('### Direct .text xrefs to each Product-ID hit (32-bit absolute refs)')
lines.append('')
tot_xrefs=0
for h in pid_hits:
    xr = pid_xrefs.get(h['va'], [])
    tot_xrefs += len(xr)
    disp = ', '.join(f'`{x:#x}`' for x in xr) if xr else '*(no 32-bit abs-ptr xref in .text)*'
    lines.append(f"- `{h['va']:#x}` ({h['enc']}): {disp}")
lines.append('')
lines.append('### Interpretation')
lines.append('')
lines.append('All four Product-ID hits are **ASCII** in `.rdata`, embedded verbatim inside the')
lines.append('fixed `--help` usage text (format: `    Example: EasyAntiCheat_EOS_Setup.exe <verb> 95e760e6...`).')
lines.append('No .text pointer references any of them — the Product ID is **help-text literal only**')
lines.append('(an EOS placeholder/example Product ID), not a hard-coded runtime constant. The')
lines.append('product-id consumed at runtime is `argv[2]` captured by `0x42c190` and threaded into the')
lines.append('setup-action handlers via `ecx` (state struct offset holding a wide-string buffer).')
lines.append('')
lines.append('## Summary')
lines.append('')
num_verbs = sum(1 for d in parser_dispatch if d[2] is not None)
lines.append(f'- Option table has **{len(verb_entries)}** entries = **{num_verbs}** setup verbs + **3** modifier flags.')
lines.append(f'- Setup-action handler fns: **{len(setup_action_handlers)}** (one per verb).')
lines.append(f'- SCM API call sites: **{sum(len(v) for v in scm_sites.values())}** total across **{sum(1 for v in scm_sites.values() if v)}** distinct APIs.')
lines.append(f'- Product-ID string references: **{len(pid_hits)}** (all ASCII, all inside help-text; 0 runtime consumers).')
lines.append('')

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

# Emit counts for workflow
scm_apis_used = sum(1 for api, sites in scm_sites.items()
                    if sites and api in ('CreateServiceW','DeleteService','StartServiceW',
                                         'ControlService','QueryServiceStatus','OpenServiceW',
                                         'OpenSCManagerW','ChangeServiceConfig2W',
                                         'QueryServiceObjectSecurity','SetServiceObjectSecurity',
                                         'CloseServiceHandle'))
counts = {
    'verbs_found': num_verbs,                       # 6
    'verb_handlers': len(setup_action_handlers),   # 6
    'scm_apis_used': scm_apis_used,
    'product_id_refs': len(pid_hits),
    'option_table_entries': len(verb_entries),
    'parser_dispatch_cases': len(parser_dispatch),
    'scm_call_sites_total': sum(len(v) for v in scm_sites.values()),
    'product_id_text_xrefs': tot_xrefs,
}
summary = {
    'option_table_va': hex(FIRST_ENTRY),
    'parser_fn_hint':  hex(PARSER_FN_START_HINT),
    'handler_dispatcher': hex(HANDLER_DISPATCHER),
    'verbs': [v['verb'] for v in verb_entries],
    'verb_handlers': [
        {'setup_action':sa, 'verbs':verbs, 'handler':hex(h), 'scm_apis':apis}
        for sa,verbs,h,apis in setup_action_handlers
    ],
    'flag_handlers': [{'flag':n, 'handler': hex(v) if v else None} for n,v in flag_handlers],
    'scm_sites': {k: [hex(x) for x in v] for k,v in scm_sites.items()},
    'product_id_hits': [{'va':hex(h['va']), 'enc':h['enc'], 'section':h['section']} for h in pid_hits],
    'counts': counts,
}
with open(OUT_MD + '.json', 'w') as f:
    json.dump(summary, f, indent=2)

print(f'[+] Wrote {OUT_MD}  ({os.path.getsize(OUT_MD):,} bytes)')
print(json.dumps(counts, indent=2))
