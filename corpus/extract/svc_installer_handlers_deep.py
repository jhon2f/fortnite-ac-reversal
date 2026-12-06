#!/usr/bin/env python3
"""
Stage 80 — svc installer per-verb handler deep carve.

Reverses the full body of each of the six installer-verb handlers found in
Stage 77 (pinned at 0x41ab80 / 0x41acef / 0x41ab8f / 0x41acff / 0x41c3b0 /
0x41bb70). For each handler:

  * Resolve bounds (LLD prolog + ret heuristic + ret-padding-next-prolog).
  * Walk the full body.
  * Extract IAT calls -- categorized into file-ops / registry / SCM.
  * Extract .rdata string refs (filenames, registry paths, service names).
  * Enumerate sub-calls to local helpers (direct E8/relative).

Then specifically:

  * INSTALL (0x41ab80): enumerate every WriteFile/CopyFileW/MoveFileW argument
    chain -- i.e. the files being dropped on disk.
  * UNINSTALL (0x41acef): enumerate DeleteFileW + RegDeleteKeyW arguments.
  * QA-FACTORY-RESET (0x41bb70): enumerate what it deletes (file + reg).

Emits:  C:/Users/user/Downloads/eac/SVC_INSTALLER_HANDLERS_DEEP.md
"""
import pefile, capstone, struct, re, os, json
from collections import defaultdict

EXE    = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_INSTALLER_HANDLERS_DEEP.md'

# Verb handlers pinned by Stage 77
HANDLERS = [
    ('install',             1, 0x41ab80),
    ('uninstall',           2, 0x41acef),
    ('repair',              4, 0x41ab8f),
    ('verify-installation', 5, 0x41acff),
    ('verify-and-install',  6, 0x41c3b0),
    ('qa-factory-reset',    3, 0x41bb70),
]

# --------------------------------------------------------------- categories
FILE_OPS = {
    'CreateFileW', 'WriteFile', 'ReadFile',
    'MoveFileW', 'MoveFileExW',
    'CopyFileW', 'CopyFileExW',
    'DeleteFileW', 'RemoveDirectoryW',
    'CreateDirectoryW', 'CreateDirectoryExW',
    'SetFileAttributesW', 'GetFileAttributesW',
    'FindFirstFileW', 'FindNextFileW', 'FindClose',
    'CloseHandle',
    # Paths
    'GetModuleFileNameW', 'GetSystemDirectoryW',
    'GetWindowsDirectoryW', 'GetTempPathW', 'GetTempFileNameW',
    'SHGetFolderPathW', 'SHGetKnownFolderPath',
    'PathCombineW', 'PathAppendW',
    # Resource extraction
    'FindResourceW', 'LoadResource', 'LockResource', 'SizeofResource',
}
REG_OPS = {
    'RegOpenKeyExW', 'RegCreateKeyExW',
    'RegSetValueExW', 'RegQueryValueExW',
    'RegDeleteKeyW', 'RegDeleteKeyExW', 'RegDeleteValueW', 'RegDeleteTreeW',
    'RegCloseKey', 'RegEnumKeyExW', 'RegEnumValueW',
}
SCM_OPS = {
    'OpenSCManagerW', 'CreateServiceW', 'OpenServiceW',
    'DeleteService', 'StartServiceW', 'ControlService',
    'ChangeServiceConfig2W', 'ChangeServiceConfigW',
    'QueryServiceStatus', 'QueryServiceStatusEx',
    'QueryServiceConfigW', 'QueryServiceObjectSecurity',
    'SetServiceObjectSecurity', 'CloseServiceHandle',
    'EnumServicesStatusW', 'EnumServicesStatusExW',
}

def classify(api):
    for cat, s in (('file', FILE_OPS), ('reg', REG_OPS), ('scm', SCM_OPS)):
        if api in s: return cat
    return 'other'

# --------------------------------------------------------------- PE setup
pe = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories()
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()
text  = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
rdata = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.rdata')
dsec  = next((s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.data'), None)
md    = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True

text_raw = raw[text.PointerToRawData:text.PointerToRawData + text.SizeOfRawData]
text_va  = IB + text.VirtualAddress
text_end = text_va + text.Misc_VirtualSize

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def in_text(va):
    return text_va <= va < text_end

rdata_ranges = []
for s in pe.sections:
    nm = s.Name.rstrip(b'\x00').decode(errors='ignore')
    if nm in ('.rdata', '.data'):
        start_va = IB + s.VirtualAddress
        end_va   = start_va + max(s.Misc_VirtualSize, s.SizeOfRawData)
        rdata_ranges.append((nm, start_va, end_va))

def va_in_data_sect(va):
    for nm, a, b in rdata_ranges:
        if a <= va < b: return nm
    return None

def read_cstring(va, maxlen=400):
    off = va_to_off(va)
    if off is None: return None
    end = raw.find(b'\x00', off, off + maxlen)
    if end < 0: return None
    s = raw[off:end]
    if not s: return None
    try:
        t = s.decode('utf-8')
    except UnicodeDecodeError:
        return None
    printable = sum(1 for c in t if 0x20 <= ord(c) < 0x7f or c in '\r\n\t')
    if printable < max(3, int(0.8 * len(t))):
        return None
    return t

def read_wstring(va, maxlen=800):
    off = va_to_off(va)
    if off is None: return None
    for k in range(0, maxlen, 2):
        if off + k + 2 > len(raw): break
        if raw[off + k] == 0 and raw[off + k + 1] == 0:
            b = raw[off:off+k]
            if not b: return None
            try:
                t = b.decode('utf-16-le')
            except UnicodeDecodeError:
                return None
            printable = sum(1 for c in t if 0x20 <= ord(c) < 0x7f or c in '\r\n\t')
            if printable < max(2, int(0.75 * len(t))):
                return None
            return t
    return None

def read_any_string(va):
    w = read_wstring(va)
    if w and len(w) >= 2:
        return ('wstr', w)
    c = read_cstring(va)
    if c and len(c) >= 3:
        return ('cstr', c)
    return None

# --------------------------------------------------------------- IAT + thunk maps
iat_map = {}       # iat_va -> 'dll!Name'
for mod in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in mod.imports:
        nm = imp.name.decode() if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = f'{mod.dll.decode("latin-1")}!{nm}'

# Build thunk map: ff 25 [iat] -> iat
tramp_map = {}
for m in re.finditer(b'\xff\x25', raw):
    off = m.start()
    if off + 6 > len(raw): continue
    iat_addr = struct.unpack_from('<I', raw, off + 2)[0]
    if iat_addr in iat_map:
        # compute VA of this thunk
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                tva = IB + s.VirtualAddress + (off - s.PointerToRawData)
                tramp_map[tva] = iat_map[iat_addr]
                break

def resolve_call_target(ins):
    """Given a `call` instruction, return (iat_name_or_None, direct_tgt_or_None)."""
    op = ins.op_str
    if 'dword ptr [' in op:
        m = re.search(r'0x[0-9a-fA-F]+', op)
        if m:
            addr = int(m.group(), 16)
            return iat_map.get(addr), None
    if op.startswith('0x'):
        try:
            tgt = int(op.split()[0], 16)
        except ValueError:
            return None, None
        if tgt in tramp_map:
            return tramp_map[tgt], tgt
        return None, tgt
    return None, None

# --------------------------------------------------------------- Function bounds
# LLD prolog patterns to detect a *new* function start right after `ret`
# (so we can treat first-ret as end but extend if the following byte is nop/int3 padding).

PROLOG_RE = re.compile(
    rb'(\x55\x8b\xec|\x55\x8B\xEC|\x53\x56\x57|\x56\x57|\x8b\xff|\x8B\xFF)'
)

def next_prolog_after(off):
    """Find next prolog starting at/after off in .text raw."""
    m = PROLOG_RE.search(text_raw, off)
    if m is None: return None
    return m.start()

def detect_bounds(va, max_bytes=0x6000):
    """Return (start_va, end_va, instructions)."""
    off = va_to_off(va)
    if off is None: return None, None, None
    body = raw[off:off+max_bytes]
    insns = []
    cur_off_in_body = 0
    # iterative disasm, following ret + padding + next prolog
    reached_end = None
    for ins in md.disasm(body, va):
        insns.append(ins)
        if ins.mnemonic in ('ret', 'retn') or ins.mnemonic.startswith('ret'):
            # look forward: skip int3/nop padding until a prolog or end of scan
            next_pos = ins.address + ins.size - va  # offset from start
            j = next_pos
            while j < len(body) and body[j] in (0xCC, 0x90):
                j += 1
            # if next bytes form a prolog, this is end
            if j < len(body) - 3:
                # check prolog pattern at j
                b3 = body[j:j+3]
                b2 = body[j:j+2]
                if (b3 in (b'\x55\x8b\xec', b'\x55\x8B\xEC', b'\x53\x56\x57') or
                    b2 in (b'\x56\x57', b'\x8b\xff', b'\x8B\xFF')):
                    reached_end = ins.address + ins.size
                    break
                # pure padding with no further prolog in window: also end
                if all(b in (0xCC, 0x90) for b in body[j:j+16]):
                    reached_end = ins.address + ins.size
                    break
            else:
                reached_end = ins.address + ins.size
                break
        # unconditional jmp to outside-function is also an end candidate
        if ins.mnemonic == 'jmp' and ins.op_str.startswith('0x'):
            try:
                tgt = int(ins.op_str, 16)
                # tail-call if jmp targets an existing function
                if tgt < va or tgt >= va + 0x3000:
                    reached_end = ins.address + ins.size
                    break
            except ValueError:
                pass
    if reached_end is None and insns:
        reached_end = insns[-1].address + insns[-1].size
    return va, reached_end, insns

# --------------------------------------------------------------- Precede-arg tracking
# For a given call-site, walk backwards a short window and gather pushed/lea'd
# string operands to identify the string arguments (common i386 cdecl/stdcall).

def gather_arg_strings(insns, call_idx, window=14):
    """Return list of (dir, kind, text, va) for likely args preceding insns[call_idx]."""
    out = []
    lo = max(0, call_idx - window)
    for j in range(call_idx - 1, lo - 1, -1):
        ins = insns[j]
        op  = ins.op_str
        mn  = ins.mnemonic
        # push imm32 => direct string pointer
        if mn == 'push':
            m = re.fullmatch(r'(0x[0-9a-fA-F]+)', op.strip())
            if m:
                try:
                    imm = int(m.group(1), 16)
                except ValueError:
                    continue
                if va_in_data_sect(imm):
                    r = read_any_string(imm)
                    if r:
                        out.append(('push', r[0], r[1], imm))
                continue
        # lea reg, [imm32]
        if mn == 'lea':
            m = re.search(r',\s*\[(0x[0-9a-fA-F]+)\]', op)
            if m:
                imm = int(m.group(1), 16)
                if va_in_data_sect(imm):
                    r = read_any_string(imm)
                    if r:
                        out.append(('lea',  r[0], r[1], imm))
                    continue
        # mov [reg+...], imm32  (writing ptr to a struct slot)
        if mn == 'mov' and 'ptr [' in op and ', 0x' in op:
            m = re.search(r',\s*(0x[0-9a-fA-F]+)\s*$', op)
            if m:
                imm = int(m.group(1), 16)
                if va_in_data_sect(imm):
                    r = read_any_string(imm)
                    if r:
                        out.append(('mov',  r[0], r[1], imm))
    # Preserve order of discovery (most recent first); reverse so that earliest push shows last
    return out

# --------------------------------------------------------------- Analyze one handler
def analyze(va):
    start, end, insns = detect_bounds(va)
    if start is None: return None

    iat_calls    = []     # list of dicts
    direct_calls = []     # (site_va, tgt_va)
    strings      = []     # (ins_va, kind, text, va)
    for idx, ins in enumerate(insns):
        # String imm pickup (anywhere)
        for m in re.finditer(r'0x[0-9a-fA-F]{6,8}', ins.op_str):
            try:
                imm = int(m.group(), 16)
            except ValueError:
                continue
            if va_in_data_sect(imm) is None:
                continue
            r = read_any_string(imm)
            if r:
                strings.append((ins.address, r[0], r[1], imm))
        if ins.mnemonic != 'call':
            continue
        iat_name, direct = resolve_call_target(ins)
        if iat_name:
            api = iat_name.split('!', 1)[-1]
            cat = classify(api)
            args = gather_arg_strings(insns, idx)
            iat_calls.append({
                'site': ins.address,
                'full_name': iat_name,
                'api': api,
                'cat': cat,
                'args': args,
            })
        elif direct is not None:
            direct_calls.append((ins.address, direct))

    # dedupe strings by (va)
    seen = set()
    dedup_strings = []
    for s in strings:
        if s[3] in seen: continue
        seen.add(s[3])
        dedup_strings.append(s)

    return {
        'va': va,
        'start': start,
        'end': end,
        'size': end - start,
        'insn_count': len(insns),
        'iat_calls': iat_calls,
        'direct_calls': direct_calls,
        'strings': dedup_strings,
    }

# --------------------------------------------------------------- Run
results = []
for name, sa, va in HANDLERS:
    r = analyze(va)
    if r is None:
        continue
    r['verb'] = name
    r['setup_action'] = sa
    results.append(r)

# --------------------------------------------------------------- Aggregate specials
def arg_texts(call):
    return [a[2] for a in call['args']]

install   = next((r for r in results if r['verb'] == 'install'),    None)
uninstall = next((r for r in results if r['verb'] == 'uninstall'),  None)
qafr      = next((r for r in results if r['verb'] == 'qa-factory-reset'), None)
repair    = next((r for r in results if r['verb'] == 'repair'),     None)

def extract_api_args(res, apis):
    """From a handler result, collect (site, api, [arg strings]) for all calls to any api in apis."""
    out = []
    for c in res['iat_calls']:
        if c['api'] in apis:
            out.append({'site': c['site'], 'api': c['api'], 'args': [(a[1], a[2], a[3]) for a in c['args']]})
    return out

install_drops = []
if install:
    install_drops = extract_api_args(install,
        {'CreateFileW','WriteFile','CopyFileW','CopyFileExW','MoveFileW','MoveFileExW','CreateDirectoryW'})

uninstall_dels = []
if uninstall:
    uninstall_dels = extract_api_args(uninstall,
        {'DeleteFileW','RemoveDirectoryW','RegDeleteKeyW','RegDeleteKeyExW','RegDeleteValueW','RegDeleteTreeW'})

qafr_dels = []
if qafr:
    qafr_dels = extract_api_args(qafr,
        {'DeleteFileW','RemoveDirectoryW','RegDeleteKeyW','RegDeleteKeyExW','RegDeleteValueW','RegDeleteTreeW'})

# --------------------------------------------------------------- Count totals
reg_writes_total  = 0
reg_deletes_total = 0
install_file_drops = 0
uninstall_file_deletes = 0
qafr_file_deletes = 0

WRITE_REG = {'RegSetValueExW', 'RegCreateKeyExW'}
DEL_REG   = {'RegDeleteKeyW','RegDeleteKeyExW','RegDeleteValueW','RegDeleteTreeW'}
DROP_FILE = {'CreateFileW','WriteFile','CopyFileW','CopyFileExW','MoveFileW','MoveFileExW'}
DEL_FILE  = {'DeleteFileW','RemoveDirectoryW'}

for r in results:
    for c in r['iat_calls']:
        a = c['api']
        if a in WRITE_REG: reg_writes_total  += 1
        if a in DEL_REG:   reg_deletes_total += 1

if install:
    for c in install['iat_calls']:
        if c['api'] in DROP_FILE: install_file_drops += 1
if uninstall:
    for c in uninstall['iat_calls']:
        if c['api'] in DEL_FILE: uninstall_file_deletes += 1
if qafr:
    for c in qafr['iat_calls']:
        if c['api'] in DEL_FILE: qafr_file_deletes += 1

largest = max(results, key=lambda r: r['size']) if results else None

# --------------------------------------------------------------- Emit markdown
lines = []
lines.append('# Stage 80 — svc installer per-verb handler deep carve')
lines.append('')
lines.append('`EasyAntiCheat_EOS.exe` (I386, ImageBase `0x400000`). Deep carve of the')
lines.append('six installer-verb handlers pinned in Stage 77. For each handler the')
lines.append('full body is disassembled, bounds resolved by LLD prolog + ret heuristic')
lines.append('(with ret-padding-then-next-prolog scan), and the following extracted:')
lines.append('')
lines.append('* **IAT calls** — categorized into `file-ops` / `registry` / `SCM` / `other`.')
lines.append('* **.rdata string refs** — filenames, registry paths, service names.')
lines.append('* **Sub-calls** — direct `E8 rel32` into local helpers.')
lines.append('')
lines.append('## Handler summary table')
lines.append('')
lines.append('| verb | setup_action | fn VA | size | insns | IAT calls | sub-calls | strings |')
lines.append('|------|--------------|-------|------|-------|-----------|-----------|---------|')
for r in results:
    lines.append(f"| `{r['verb']}` | {r['setup_action']} | `{r['va']:#x}` | "
                 f"{r['size']} | {r['insn_count']} | {len(r['iat_calls'])} | "
                 f"{len(r['direct_calls'])} | {len(r['strings'])} |")
lines.append('')

# Per-verb detail blocks
for r in results:
    lines.append(f"## Verb `{r['verb']}` (setup_action={r['setup_action']}) — fn `{r['va']:#x}`")
    lines.append('')
    lines.append(f"**Bounds:** `{r['start']:#x} .. {r['end']:#x}` ({r['size']} bytes, {r['insn_count']} insns).")
    lines.append('')

    # Group IAT calls by category
    by_cat = defaultdict(list)
    for c in r['iat_calls']:
        by_cat[c['cat']].append(c)

    def emit_cat(cat_name, header):
        rows = by_cat.get(cat_name, [])
        if not rows: return
        lines.append(f"### {header} ({len(rows)})")
        lines.append('')
        lines.append('| site | api | string args |')
        lines.append('|------|-----|-------------|')
        for c in rows:
            # c['args'] entries are tuples: (how, kind, text, va)
            args_disp = ' <br> '.join(
                f"`{a[2][:90]}` (`{a[3]:#x}`, via `{a[0]}`)" for a in c['args']
            ) or '*(no inline string args)*'
            lines.append(f"| `{c['site']:#x}` | `{c['api']}` | {args_disp} |")
        lines.append('')

    emit_cat('file', 'File-ops')
    emit_cat('reg',  'Registry')
    emit_cat('scm',  'SCM')
    emit_cat('other','Other imports')

    # Sub-calls
    if r['direct_calls']:
        lines.append(f"### Local sub-calls ({len(r['direct_calls'])})")
        lines.append('')
        # frequency count
        freq = defaultdict(int)
        for site, tgt in r['direct_calls']:
            freq[tgt] += 1
        lines.append('| target | #calls |')
        lines.append('|--------|--------|')
        for tgt in sorted(freq, key=lambda t: -freq[t]):
            lines.append(f"| `{tgt:#x}` | {freq[tgt]} |")
        lines.append('')

    # Strings
    if r['strings']:
        lines.append(f"### .rdata/.data string refs ({len(r['strings'])})")
        lines.append('')
        lines.append('| ins VA | kind | string va | text |')
        lines.append('|--------|------|-----------|------|')
        for site, kind, text, va in r['strings'][:200]:
            clean = text.replace('|', '\\|').replace('\n', '\\n').replace('\r','\\r')
            lines.append(f"| `{site:#x}` | {kind} | `{va:#x}` | `{clean[:200]}` |")
        lines.append('')

# --------------------------------------------------------------- Special sections
lines.append('## INSTALL drop-file list')
lines.append('')
lines.append(f'INSTALL handler = `0x41ab80`. Enumeration of every `CreateFileW` / `WriteFile` /')
lines.append(f'`CopyFileW` / `MoveFileW` / `CreateDirectoryW` call with the inline string-arg chain ')
lines.append(f'captured by backwards push/lea scan.')
lines.append('')
if install_drops:
    lines.append('| site | api | string args (push/lea) |')
    lines.append('|------|-----|------------------------|')
    for d in install_drops:
        args_disp = ' <br> '.join(f"`{t[:90]}` (`{va:#x}`, via `{how}`)" for how, t, va in d['args']) or '*(no inline string arg; computed path)*'
        lines.append(f"| `{d['site']:#x}` | `{d['api']}` | {args_disp} |")
else:
    lines.append('*(no file-drop API calls in INSTALL body; INSTALL likely delegates to a helper.)*')
lines.append('')

lines.append('## UNINSTALL delete-file list')
lines.append('')
lines.append(f'UNINSTALL handler = `0x41acef`. Enumeration of every `DeleteFileW` / `RemoveDirectoryW` /')
lines.append(f'`RegDeleteKeyW` / `RegDeleteValueW` call with inline string args.')
lines.append('')
if uninstall_dels:
    lines.append('| site | api | string args |')
    lines.append('|------|-----|-------------|')
    for d in uninstall_dels:
        args_disp = ' <br> '.join(f"`{t[:90]}` (`{va:#x}`, via `{how}`)" for how, t, va in d['args']) or '*(no inline string arg)*'
        lines.append(f"| `{d['site']:#x}` | `{d['api']}` | {args_disp} |")
else:
    lines.append('*(no direct delete calls in UNINSTALL body; delegated to helpers.)*')
lines.append('')

lines.append('## QA-FACTORY-RESET destruction scope')
lines.append('')
lines.append(f'QA-FACTORY-RESET handler = `0x41bb70` (setup_action=3; NO product-id required).')
lines.append(f'Enumeration of every destructive call in its body.')
lines.append('')
if qafr_dels:
    lines.append('| site | api | string args |')
    lines.append('|------|-----|-------------|')
    for d in qafr_dels:
        args_disp = ' <br> '.join(f"`{t[:90]}` (`{va:#x}`, via `{how}`)" for how, t, va in d['args']) or '*(no inline string arg)*'
        lines.append(f"| `{d['site']:#x}` | `{d['api']}` | {args_disp} |")
else:
    lines.append('*(no direct destructive calls in QA-FACTORY-RESET body — delegates to helpers.)*')
lines.append('')

# Expand helpers called from QAFR / UNINSTALL / INSTALL to show their IAT usage if interesting
HELPER_PEEK_APIS = DROP_FILE | DEL_FILE | WRITE_REG | DEL_REG | {'OpenSCManagerW','CreateServiceW','DeleteService'}

def peek_helper(va):
    """Short peek — analyze helper, return list of (api, args[string texts])"""
    r = analyze(va)
    if r is None: return None, []
    rows = []
    for c in r['iat_calls']:
        if c['api'] in HELPER_PEEK_APIS:
            rows.append((c['api'], [a[2] for a in c['args']]))
    return r, rows

lines.append('### Helpers called from destructive paths (one-hop IAT peek)')
lines.append('')
lines.append('For each handler that delegates destructive work, peek one-hop into each local helper')
lines.append('and list its file/registry/SCM IAT calls.')
lines.append('')

peeked = {}
for hname, hres in (('install', install), ('uninstall', uninstall), ('qa-factory-reset', qafr), ('repair', repair)):
    if hres is None: continue
    helpers = sorted({tgt for _, tgt in hres['direct_calls']})
    lines.append(f"#### From `{hname}` ({len(helpers)} helpers)")
    lines.append('')
    lines.append('| helper VA | size | notable APIs (api : string args) |')
    lines.append('|-----------|------|----------------------------------|')
    for hva in helpers:
        if not in_text(hva):
            continue
        if hva in peeked:
            pr, rows = peeked[hva]
        else:
            pr, rows = peek_helper(hva)
            peeked[hva] = (pr, rows)
        if pr is None: continue
        if not rows:
            # skip empties to keep table lean
            continue
        api_blurb = '; '.join(
            f"`{api}`(" + ', '.join(f"`{a[:60]}`" for a in args[:3]) + ')'
            for api, args in rows[:8]
        )
        lines.append(f"| `{hva:#x}` | {pr['size']} | {api_blurb} |")
    lines.append('')

# --------------------------------------------------------------- Totals & footer
lines.append('## Totals')
lines.append('')
lines.append(f'- Handlers carved: **{len(results)}**')
lines.append(f'- Install file-drop call sites: **{install_file_drops}**')
lines.append(f'- Uninstall file-delete call sites: **{uninstall_file_deletes}**')
lines.append(f'- QA-factory-reset file-delete call sites: **{qafr_file_deletes}**')
lines.append(f'- Registry writes total (across all handlers): **{reg_writes_total}**')
lines.append(f'- Registry deletes total (across all handlers): **{reg_deletes_total}**')
if largest:
    lines.append(f'- Largest handler fn: `{largest["verb"]}` @ `{largest["va"]:#x}` ({largest["size"]} bytes).')
lines.append('')

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

summary = {
    'handlers': [
        {
            'verb': r['verb'],
            'setup_action': r['setup_action'],
            'va': hex(r['va']),
            'size': r['size'],
            'insn_count': r['insn_count'],
            'iat_calls': len(r['iat_calls']),
            'direct_calls': len(r['direct_calls']),
            'strings': len(r['strings']),
        }
        for r in results
    ],
    'counts': {
        'handlers_carved':          len(results),
        'install_file_drops':       install_file_drops,
        'uninstall_file_deletes':   uninstall_file_deletes,
        'registry_writes_total':    reg_writes_total,
        'registry_deletes_total':   reg_deletes_total,
        'qafactoryreset_file_deletes': qafr_file_deletes,
    },
    'largest_handler': {
        'verb': largest['verb'] if largest else None,
        'va': hex(largest['va']) if largest else None,
        'size': largest['size'] if largest else None,
    },
}
with open(OUT_MD + '.json', 'w') as f:
    json.dump(summary, f, indent=2)

print(f'[+] Wrote {OUT_MD}  ({os.path.getsize(OUT_MD):,} bytes)')
print(json.dumps(summary['counts'], indent=2))
print(f'[largest] {summary["largest_handler"]}')
