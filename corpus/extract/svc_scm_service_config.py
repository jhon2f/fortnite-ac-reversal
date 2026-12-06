#!/usr/bin/env python3
"""
Stage 87 — svc SCM service configuration (CreateServiceW argmap).

For `EasyAntiCheat_EOS.exe` (I386, ImageBase 0x400000):

1. Find IAT thunks for CreateServiceW, ChangeServiceConfig2W, OpenSCManagerW.
2. Enumerate `call dword ptr [iat]` sites for each.
3. For each call site, walk backwards collecting the stacked arguments
   (I386 stdcall for Win32 APIs: right-to-left pushes just before the call).
4. Decode immediates as wide-string literals when they land in .rdata/.data;
   decode constants against SERVICE_TYPE / SERVICE_START / SERVICE_ERROR tables.
5. Emit full argument map and classify svc's service type + start type.

Writes:  C:/Users/user/Downloads/eac/SVC_SCM_SERVICE_CONFIG.md
"""
import pefile, capstone, struct, re, os, json, bisect, csv

EXE     = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD  = r'C:\Users\user\Downloads\eac\SVC_SCM_SERVICE_CONFIG.md'

# -------------------------------------------------- Load PE
pe = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories()
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()
text  = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
md    = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = True

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def section_of(va):
    rva = va - IB
    for s in pe.sections:
        sz = max(s.Misc_VirtualSize, s.SizeOfRawData)
        if s.VirtualAddress <= rva < s.VirtualAddress + sz:
            return s.Name.rstrip(b'\x00').decode('latin-1')
    return None

def read_wide(va, maxc=256):
    off = va_to_off(va)
    if off is None: return None
    out = []
    for i in range(off, min(off + maxc*2, len(raw)), 2):
        if i+1 >= len(raw): break
        c = struct.unpack_from('<H', raw, i)[0]
        if c == 0: break
        if c < 0x09 or (c > 0x7e and c != 0x0a and c != 0x0d):
            return None
        out.append(chr(c))
    return ''.join(out) if out else ''

def read_ascii(va, maxc=256):
    off = va_to_off(va)
    if off is None: return None
    out = []
    for i in range(off, min(off + maxc, len(raw))):
        c = raw[i]
        if c == 0: break
        if c < 0x20 or c > 0x7e: return None
        out.append(chr(c))
    return ''.join(out) if out else ''

text_raw = raw[text.PointerToRawData:text.PointerToRawData + text.SizeOfRawData]
text_va  = IB + text.VirtualAddress

# -------------------------------------------------- IAT map
iat_map = {}
for mod in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in mod.imports:
        nm = imp.name.decode() if imp.name else f'ord_{imp.ordinal}'
        iat_map[imp.address] = f'{mod.dll.decode("latin-1")}!{nm}'

def iat_of(api):
    for a, s in iat_map.items():
        if s.endswith('!' + api): return a
    return None

IAT = {
    'CreateServiceW':         iat_of('CreateServiceW'),
    'ChangeServiceConfig2W':  iat_of('ChangeServiceConfig2W'),
    'OpenSCManagerW':         iat_of('OpenSCManagerW'),
    'CloseServiceHandle':     iat_of('CloseServiceHandle'),
    'DeleteService':          iat_of('DeleteService'),
    'OpenServiceW':           iat_of('OpenServiceW'),
    'StartServiceW':          iat_of('StartServiceW'),
    'ControlService':         iat_of('ControlService'),
    'QueryServiceStatus':     iat_of('QueryServiceStatus'),
}

# -------------------------------------------------- Function table (for aligned disasm)
FN_CSV = r'C:\Users\user\Downloads\eac\SVC_EVERY_FN_LABELED.csv'
fn_rows = []
try:
    with open(FN_CSV, newline='') as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            try:
                fn_rows.append((int(row[0],16), int(row[1])))
            except Exception:
                pass
except FileNotFoundError:
    pass
fn_rows.sort()
fn_keys = [x[0] for x in fn_rows]

def fn_containing(va):
    idx = bisect.bisect_right(fn_keys, va) - 1
    if idx < 0: return None
    fva, sz = fn_rows[idx]
    # permit slight bleed, since call_va may sit at end of fn
    if fva <= va <= fva + sz + 0x40:
        return fva, sz
    return None

# -------------------------------------------------- Call site enumeration
def call_sites(iat_va):
    if iat_va is None: return []
    needle = b'\xff\x15' + struct.pack('<I', iat_va)
    out, off = [], 0
    while True:
        i = text_raw.find(needle, off)
        if i < 0: break
        out.append(text_va + i)
        off = i + 1
    return out

sites = {api: call_sites(iv) for api, iv in IAT.items()}

# -------------------------------------------------- Backward push walker
#
# Starting ~128 bytes before the call, disasm linearly, and build a list of
# (push_va, push_operand_repr, interp_value) in order of occurrence; then
# slice the trailing N pushes (one per API arg). This is best-effort: it
# matches the dominant pattern (contiguous pushes immediately before the
# call), with fallbacks for `lea eax,[...]; push eax` and
# `mov eax,const; push eax` etc.
#
def walk_pushes_before(call_va, nargs, window=0x180):
    # Prefer aligned disasm starting at the containing-function start,
    # so instruction boundaries match the compiler's.
    #
    # Handles TWO calling-convention emission styles:
    #   (A) push-based:   push arg13 ... push arg0 ; call
    #   (B) mov-to-esp:   sub esp, 0x34
    #                     mov [esp+N], valN   (one per arg; last write wins)
    #                     call
    # Returns a list of pseudo-pushes in arg order [0..nargs-1] with None
    # placeholders if a slot was not observed.
    fn = fn_containing(call_va)
    if fn is not None:
        start = fn[0]
    else:
        start = call_va - window
    off = va_to_off(start)
    if off is None: return []
    end_off = va_to_off(call_va)
    if end_off is None: return []
    buf = raw[off:end_off]
    instrs = list(md.disasm(buf, start))
    # Track register taint: last known value loaded into each GPR.
    reg_val  = {}      # reg_name -> ('imm', v) / ('mem', expr) / ('lea_abs', va) / ('lea', expr) / ('reg', name)
    reg_src_ins = {}
    xmm_val  = {}      # xmm reg -> list[4] of ('imm', v) or None
    pushes = []
    # Slot-write tracking: [esp+N] := src   (last write wins; esp_base reset on sub-esp / call)
    slot_writes = {}   # offset (int) -> {'va','src','form','raw'}
    def set_reg(dst, src, va):
        reg_val[dst] = src; reg_src_ins[dst] = va
    def value_of(opval):
        """Return a ('form', ...) tuple describing operand opval given taint."""
        # Immediate literal?
        mi = re.fullmatch(r'(0x[0-9a-fA-F]+|-?\d+)', opval)
        if mi:
            v = int(mi.group(1), 16) if 'x' in mi.group(1) else int(mi.group(1))
            return ('imm', v & 0xffffffff)
        if opval in reg_val:
            return reg_val[opval]
        # dword ptr [addr]
        mp = re.fullmatch(r'dword ptr \[([^\]]+)\]', opval)
        if mp:
            return ('mem', mp.group(1))
        return ('unknown', opval)

    for ins in instrs:
        mn = ins.mnemonic
        op = ins.op_str
        if mn == 'mov':
            m = re.match(r'(.+?),\s*(.+)$', op)
            if m:
                dst, src = m.group(1).strip(), m.group(2).strip()
                # mov [esp+N], src  OR  mov dword ptr [esp+N], src
                me = re.fullmatch(r'(?:dword ptr )?\[esp(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\]', dst)
                if me:
                    noff = 0
                    if me.group(1):
                        noff = int(me.group(1), 16) if 'x' in me.group(1) else int(me.group(1))
                    val = value_of(src)
                    slot_writes[noff] = {'va': ins.address, 'raw': src, 'src': val}
                    continue
                # Normal mov into register
                if re.fullmatch(r'\w+', dst):
                    # imm
                    mi = re.fullmatch(r'(0x[0-9a-fA-F]+|-?\d+)', src)
                    if mi:
                        v = int(mi.group(1), 16) if 'x' in mi.group(1) else int(mi.group(1))
                        set_reg(dst, ('imm', v & 0xffffffff), ins.address); continue
                    mm = re.fullmatch(r'dword ptr \[([^\]]+)\]', src)
                    if mm:
                        set_reg(dst, ('mem', mm.group(1)), ins.address); continue
                    mr = re.fullmatch(r'(\w+)', src)
                    if mr and mr.group(1) in reg_val:
                        set_reg(dst, reg_val[mr.group(1)], ins.address); continue
                    reg_val.pop(dst, None)
                continue
        elif mn == 'lea':
            m = re.match(r'(\w+),\s*\[([^\]]+)\]$', op)
            if m:
                dst, expr = m.group(1), m.group(2).strip()
                me = re.fullmatch(r'(0x[0-9a-fA-F]+)', expr)
                if me:
                    set_reg(dst, ('lea_abs', int(me.group(1), 16)), ins.address)
                else:
                    set_reg(dst, ('lea', expr), ins.address)
        elif mn == 'xor':
            m = re.fullmatch(r'(\w+),\s*(\w+)', op)
            if m and m.group(1) == m.group(2):
                set_reg(m.group(1), ('imm', 0), ins.address)
        elif mn in ('xorps','xorpd','pxor'):
            m = re.fullmatch(r'(xmm\d+),\s*(xmm\d+)', op)
            if m and m.group(1) == m.group(2):
                xmm_val[m.group(1)] = [('imm', 0)] * 4
        elif mn in ('movaps','movups','movdqa','movdqu'):
            # Split on the FIRST comma that is outside brackets.
            depth = 0; split_at = None
            for ci, ch in enumerate(op):
                if ch == '[': depth += 1
                elif ch == ']': depth -= 1
                elif ch == ',' and depth == 0:
                    split_at = ci; break
            m = (op[:split_at].strip(), op[split_at+1:].strip()) if split_at is not None else None
            if m:
                dst, src = m
                # Load from absolute memory: movaps xmmN, xmmword ptr [abs]
                if re.fullmatch(r'xmm\d+', dst):
                    mm = re.fullmatch(r'xmmword ptr \[(0x[0-9a-fA-F]+)\]', src)
                    if mm:
                        v_addr = int(mm.group(1), 16)
                        d_off = va_to_off(v_addr)
                        if d_off is not None and d_off + 16 <= len(raw):
                            dws = struct.unpack_from('<4I', raw, d_off)
                            xmm_val[dst] = [('imm', dws[i]) for i in range(4)]
                        continue
                    mr = re.fullmatch(r'(xmm\d+)', src)
                    if mr and mr.group(1) in xmm_val:
                        xmm_val[dst] = xmm_val[mr.group(1)]
                        continue
                    xmm_val.pop(dst, None)
                else:
                    me = re.fullmatch(r'xmmword ptr \[esp(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\]', dst)
                    if me and src in xmm_val:
                        base = 0
                        if me.group(1):
                            base = int(me.group(1), 16) if 'x' in me.group(1) else int(me.group(1))
                        for i in range(4):
                            v = xmm_val[src][i]
                            slot_writes[base + i*4] = {
                                'va': ins.address, 'raw': f'{src}[{i}]', 'src': v}
                        continue
            continue
        elif mn in ('movsd','movq'):
            # movsd qword ptr [esp+N], xmmK — 2 dwords
            m = re.match(r'(.+?),\s*(.+)$', op)
            if m:
                dst, src = m.group(1).strip(), m.group(2).strip()
                me = re.fullmatch(r'qword ptr \[esp(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\]', dst)
                if me and src in xmm_val:
                    base = 0
                    if me.group(1):
                        base = int(me.group(1), 16) if 'x' in me.group(1) else int(me.group(1))
                    for i in range(2):
                        v = xmm_val[src][i]
                        slot_writes[base + i*4] = {
                            'va': ins.address, 'raw': f'{src}[{i}]', 'src': v}
        elif mn == 'push':
            opval = op.strip()
            mi = re.fullmatch(r'(0x[0-9a-fA-F]+|-?\d+)', opval)
            if mi:
                v = int(mi.group(1), 16) if 'x' in mi.group(1) else int(mi.group(1))
                pushes.append({'va': ins.address, 'form': 'push_imm',
                               'raw': opval, 'value': v & 0xffffffff}); continue
            mp = re.fullmatch(r'dword ptr \[([^\]]+)\]', opval)
            if mp:
                pushes.append({'va': ins.address, 'form': 'push_mem',
                               'raw': opval, 'mem': mp.group(1)}); continue
            if opval in reg_val:
                pushes.append({'va': ins.address, 'form': 'push_reg',
                               'raw': opval, 'src': reg_val[opval],
                               'src_ins': reg_src_ins.get(opval)}); continue
            pushes.append({'va': ins.address, 'form': 'push_reg',
                           'raw': opval, 'src': ('unknown', opval)})
        elif mn == 'call':
            # Inner call consumes prior pushes/slot writes.
            pushes = []
            slot_writes = {}
            # Any caller-save register (eax/ecx/edx) is clobbered.
            for cs in ('eax','ecx','edx'):
                reg_val.pop(cs, None)
        elif mn in ('sub','add') and op.startswith('esp'):
            # Reserving / releasing stack frame for a call — reset slot tracking.
            slot_writes = {}
    # Prefer slot-write capture if we have at least one slot write;
    # otherwise fall back to push-based.
    if slot_writes:
        out = []
        for i in range(nargs):
            noff = i * 4
            w = slot_writes.get(noff)
            if w is None:
                out.append(None); continue
            src = w['src']; form = src[0]
            if form == 'imm':
                out.append({'va': w['va'], 'form': 'push_imm',
                            'raw': str(src[1]), 'value': src[1]})
            elif form == 'lea_abs':
                out.append({'va': w['va'], 'form': 'push_reg',
                            'raw': w['raw'], 'src': src})
            elif form == 'lea':
                out.append({'va': w['va'], 'form': 'push_reg',
                            'raw': w['raw'], 'src': src})
            elif form == 'mem':
                out.append({'va': w['va'], 'form': 'push_mem',
                            'raw': w['raw'], 'mem': src[1]})
            else:
                out.append({'va': w['va'], 'form': 'push_reg',
                            'raw': w['raw'], 'src': src})
        return out
    # Push-style fallback (pushes are reverse-order on stack; last pushed = arg0)
    tail = pushes[-nargs:]
    tail.reverse()
    # Pad to nargs
    while len(tail) < nargs:
        tail.append(None)
    return tail

# -------------------------------------------------- Constant tables
SERVICE_TYPE = {
    0x00000001: 'SERVICE_KERNEL_DRIVER',
    0x00000002: 'SERVICE_FILE_SYSTEM_DRIVER',
    0x00000010: 'SERVICE_WIN32_OWN_PROCESS',
    0x00000020: 'SERVICE_WIN32_SHARE_PROCESS',
    0x00000050: 'SERVICE_WIN32_OWN_PROCESS|SERVICE_INTERACTIVE_PROCESS',
    0x00000100: 'SERVICE_INTERACTIVE_PROCESS',
}
START_TYPE = {
    0: 'SERVICE_BOOT_START',
    1: 'SERVICE_SYSTEM_START',
    2: 'SERVICE_AUTO_START',
    3: 'SERVICE_DEMAND_START',
    4: 'SERVICE_DISABLED',
}
ERROR_CONTROL = {
    0: 'SERVICE_ERROR_IGNORE',
    1: 'SERVICE_ERROR_NORMAL',
    2: 'SERVICE_ERROR_SEVERE',
    3: 'SERVICE_ERROR_CRITICAL',
}
SCM_ACCESS = {
    0x0001: 'SC_MANAGER_CONNECT',
    0x0002: 'SC_MANAGER_CREATE_SERVICE',
    0x0004: 'SC_MANAGER_ENUMERATE_SERVICE',
    0x0008: 'SC_MANAGER_LOCK',
    0x0010: 'SC_MANAGER_QUERY_LOCK_STATUS',
    0x0020: 'SC_MANAGER_MODIFY_BOOT_CONFIG',
    0xF003F: 'SC_MANAGER_ALL_ACCESS',
    0x20000: 'READ_CONTROL',
    0x10000: 'DELETE',
    0x40000: 'WRITE_DAC',
    0x80000: 'WRITE_OWNER',
    0x100000:'SYNCHRONIZE',
    0x1F0000:'STANDARD_RIGHTS_REQUIRED',
    0x02000000:'MAXIMUM_ALLOWED',
    0x10000000:'GENERIC_ALL',
}
SERVICE_ACCESS = {
    0x0001: 'SERVICE_QUERY_CONFIG',
    0x0002: 'SERVICE_CHANGE_CONFIG',
    0x0004: 'SERVICE_QUERY_STATUS',
    0x0008: 'SERVICE_ENUMERATE_DEPENDENTS',
    0x0010: 'SERVICE_START',
    0x0020: 'SERVICE_STOP',
    0x0040: 'SERVICE_PAUSE_CONTINUE',
    0x0080: 'SERVICE_INTERROGATE',
    0x0100: 'SERVICE_USER_DEFINED_CONTROL',
    0xF01FF: 'SERVICE_ALL_ACCESS',
}
INFO_LEVEL = {
    1: 'SERVICE_CONFIG_DESCRIPTION',
    2: 'SERVICE_CONFIG_FAILURE_ACTIONS',
    3: 'SERVICE_CONFIG_DELAYED_AUTO_START_INFO',
    4: 'SERVICE_CONFIG_FAILURE_ACTIONS_FLAG',
    5: 'SERVICE_CONFIG_SERVICE_SID_INFO',
    6: 'SERVICE_CONFIG_REQUIRED_PRIVILEGES_INFO',
    7: 'SERVICE_CONFIG_PRESHUTDOWN_INFO',
    8: 'SERVICE_CONFIG_TRIGGER_INFO',
    9: 'SERVICE_CONFIG_PREFERRED_NODE',
    10:'SERVICE_CONFIG_LAUNCH_PROTECTED',
}

def decode_access_flags(v, table):
    if v == 0: return '0'
    # Prefer longest exact-match (ALL_ACCESS)
    if v in table: return table[v]
    hits = []
    remaining = v
    for bit in sorted(table.keys(), reverse=True):
        if bit == 0: continue
        if (remaining & bit) == bit and bit != 0:
            hits.append(table[bit])
            remaining &= ~bit
    if remaining:
        hits.append(f'0x{remaining:x}')
    return '|'.join(hits) if hits else f'0x{v:x}'

def interp_arg(push):
    """Produce a (value_repr, interpretation) tuple for a captured push."""
    form = push['form']
    if form == 'push_imm':
        v = push['value']
        # Try string VA
        if 0x400000 <= v < 0x600000:
            w = read_wide(v)
            if w is not None and len(w) >= 1:
                return (f'0x{v:08x}', f'LPCWSTR "{w}"')
            a = read_ascii(v)
            if a is not None and len(a) >= 1:
                return (f'0x{v:08x}', f'LPCSTR "{a}"')
            return (f'0x{v:08x}', f'<ptr into {section_of(v) or "?"}>')
        return (f'0x{v:08x}', f'constant {v} (0x{v:x})')
    if form == 'push_reg':
        src = push.get('src')
        if src is None:
            return (push['raw'], '<reg, unknown src>')
        tag = src[0]
        if tag == 'imm':
            v = src[1]
            if 0x400000 <= v < 0x600000:
                w = read_wide(v)
                if w is not None and len(w) >= 1:
                    return (f'0x{v:08x}', f'LPCWSTR "{w}"')
                return (f'0x{v:08x}', f'<ptr into {section_of(v) or "?"}>')
            return (f'0x{v:08x}', f'constant {v} (0x{v:x}) via {push["raw"]}')
        if tag == 'lea_abs':
            v = src[1]
            w = read_wide(v)
            if w is not None and len(w) >= 1:
                return (f'&0x{v:08x}', f'LPCWSTR "{w}"')
            return (f'&0x{v:08x}', f'<addr in {section_of(v) or "?"}>')
        if tag == 'lea':
            return (f'lea {src[1]}', f'<local/computed addr via `{src[1]}`>')
        if tag == 'mem':
            return (f'[{src[1]}]', f'<loaded from `{src[1]}`>')
        return (push['raw'], f'<reg from {tag}>')
    if form == 'push_mem':
        return (f'[{push["mem"]}]', f'<memory operand `{push["mem"]}`>')
    return (push.get('raw','?'), '?')

# -------------------------------------------------- CreateServiceW analysis
CSW_ARG_NAMES = [
    'hSCManager',
    'lpServiceName',
    'lpDisplayName',
    'dwDesiredAccess',
    'dwServiceType',
    'dwStartType',
    'dwErrorControl',
    'lpBinaryPathName',
    'lpLoadOrderGroup',
    'lpdwTagId',
    'lpDependencies',
    'lpServiceStartName',
    'lpPassword',
]

csw_calls = []
service_type_vals  = []
start_type_vals    = []
error_control_vals = []

for site in sites['CreateServiceW']:
    pushes = walk_pushes_before(site, 13, window=0x200)
    args = []
    for i, name in enumerate(CSW_ARG_NAMES):
        p = pushes[i] if i < len(pushes) else None
        if p is not None:
            vrepr, interp = interp_arg(p)
            push_va = p['va']
        else:
            vrepr, interp, push_va = '?', '<not captured>', None
        # Specialised interpretations
        if p is not None and p['form'] == 'push_imm':
            if name == 'dwServiceType':
                v = p['value']
                interp = SERVICE_TYPE.get(v, decode_access_flags(v, SERVICE_TYPE))
                service_type_vals.append(v)
            elif name == 'dwStartType':
                v = p['value']
                interp = START_TYPE.get(v, f'0x{v:x}')
                start_type_vals.append(v)
            elif name == 'dwErrorControl':
                v = p['value']
                interp = ERROR_CONTROL.get(v, f'0x{v:x}')
                error_control_vals.append(v)
            elif name == 'dwDesiredAccess':
                v = p['value']
                interp = decode_access_flags(v, SERVICE_ACCESS)
        args.append({'name': name, 'push_va': push_va, 'value': vrepr, 'interp': interp,
                     'raw': p})
    csw_calls.append({'call_va': site, 'args': args})

# -------------------------------------------------- ChangeServiceConfig2W (3 args)
csc2_calls = []
for site in sites['ChangeServiceConfig2W']:
    pushes = walk_pushes_before(site, 3, window=0x120)
    names = ['hService', 'dwInfoLevel', 'lpInfo']
    args = []
    for i, name in enumerate(names):
        p = pushes[i] if i < len(pushes) else None
        if p is not None:
            vrepr, interp = interp_arg(p)
            push_va = p['va']
            if name == 'dwInfoLevel' and p['form'] == 'push_imm':
                v = p['value']
                interp = INFO_LEVEL.get(v, f'0x{v:x}')
        else:
            vrepr, interp, push_va = '?', '<not captured>', None
        args.append({'name': name, 'push_va': push_va, 'value': vrepr, 'interp': interp,
                     'raw': p})
    csc2_calls.append({'call_va': site, 'args': args})

# -------------------------------------------------- OpenSCManagerW (3 args)
oscm_calls = []
for site in sites['OpenSCManagerW']:
    pushes = walk_pushes_before(site, 3, window=0x120)
    names = ['lpMachineName', 'lpDatabaseName', 'dwDesiredAccess']
    args = []
    for i, name in enumerate(names):
        p = pushes[i] if i < len(pushes) else None
        if p is not None:
            vrepr, interp = interp_arg(p)
            push_va = p['va']
            if name == 'dwDesiredAccess' and p['form'] == 'push_imm':
                v = p['value']
                interp = decode_access_flags(v, SCM_ACCESS)
        else:
            vrepr, interp, push_va = '?', '<not captured>', None
        args.append({'name': name, 'push_va': push_va, 'value': vrepr, 'interp': interp,
                     'raw': p})
    oscm_calls.append({'call_va': site, 'args': args})

# -------------------------------------------------- Classify every CreateServiceW
# The installer verb `install` (handler 0x41ab80 per Stage 77) invokes two
# service-registration helpers — one registers the user-mode Win32 service,
# the other registers the kernel-driver service. Both are canonical.
def classify(canonical):
    if canonical is None: return (None,None,None,None)
    st, sta, ec, acc = None, None, None, None
    for a in canonical['args']:
        if a['name']=='dwServiceType'  and a['raw'] and a['raw']['form']=='push_imm':
            st = a['raw']['value']
        if a['name']=='dwStartType'    and a['raw'] and a['raw']['form']=='push_imm':
            sta= a['raw']['value']
        if a['name']=='dwErrorControl' and a['raw'] and a['raw']['form']=='push_imm':
            ec = a['raw']['value']
        if a['name']=='dwDesiredAccess' and a['raw'] and a['raw']['form']=='push_imm':
            acc = a['raw']['value']
    return st, sta, ec, acc

csw_classified = []
for c in csw_calls:
    st, sta, ec, acc = classify(c)
    role = 'kernel-driver' if st == 0x01 else ('user-mode' if st == 0x10 else 'unknown')
    csw_classified.append({'call': c, 'st':st, 'start':sta, 'err':ec, 'acc':acc, 'role':role})

# Canonical values = whichever was resolved; prefer the user-mode call for the
# high-level summary (it is the primary watchdog service); the kernel-driver
# call is reported as a secondary registration.
primary = next((x for x in csw_classified if x['role']=='user-mode'), None)
driver  = next((x for x in csw_classified if x['role']=='kernel-driver'), None)
canonical_csw = (primary or driver or (csw_classified[0] if csw_classified else {'call':None}))['call']

if primary is not None:
    C_ST, C_START, C_ERR = primary['st'], primary['start'], primary['err']
elif driver is not None:
    C_ST, C_START, C_ERR = driver['st'], driver['start'], driver['err']
else:
    C_ST = C_START = C_ERR = None

# -------------------------------------------------- Disasm snippet for canonical
def disasm_window(end_va, window=0x180):
    # Prefer aligned disasm from the containing function start.
    fn = fn_containing(end_va)
    if fn is not None and (end_va - fn[0]) <= window + 0x40:
        start = fn[0]
    else:
        start = end_va - window
    off = va_to_off(start)
    end_off = va_to_off(end_va + 6)
    if off is None or end_off is None: return []
    return list(md.disasm(raw[off:end_off], start))

def fmt_ins(ins):
    sym = ''
    if ins.mnemonic in ('call','jmp') and 'dword ptr' in ins.op_str:
        m = re.search(r'\[\s*(0x[0-9a-fA-F]+)\s*\]', ins.op_str)
        if m:
            s = iat_map.get(int(m.group(1), 16))
            if s: sym = f'    ; {s}'
    return f'{ins.address:#010x}  {ins.mnemonic:<6} {ins.op_str}{sym}'

# -------------------------------------------------- Write markdown
L = []
L.append('# Stage 87 - svc SCM service configuration (register details)')
L.append('')
L.append('Reverses the config passed to `CreateServiceW` / `ChangeServiceConfig2W`')
L.append('and the access rights requested via `OpenSCManagerW` by')
L.append('`EasyAntiCheat_EOS.exe` (I386, ImageBase `0x400000`) when it runs as')
L.append('the installer verb `install` (handler `0x41ab80`, Stage 77).')
L.append('')
L.append('## IAT thunks')
L.append('')
L.append('| API | IAT VA |')
L.append('|-----|--------|')
for api in ('CreateServiceW','ChangeServiceConfig2W','OpenSCManagerW'):
    iv = IAT[api]
    L.append(f'| `{api}` | ' + (f'`{iv:#x}`' if iv else '*(not imported)*') + ' |')
L.append('')
L.append(f'- `CreateServiceW`        call sites: **{len(sites["CreateServiceW"])}**')
L.append(f'- `ChangeServiceConfig2W` call sites: **{len(sites["ChangeServiceConfig2W"])}**')
L.append(f'- `OpenSCManagerW`        call sites: **{len(sites["OpenSCManagerW"])}**')
L.append('')
L.append('## 1. `CreateServiceW` - full 13-argument map')
L.append('')
for idx, c in enumerate(csw_calls):
    role = next((e['role'] for e in csw_classified if e['call'] is c), 'unknown')
    L.append(f'### Call site [{idx}] @ `{c["call_va"]:#x}`  **({role} service)**')
    L.append('')
    L.append('| arg# | name | push VA | value | interpretation |')
    L.append('|------|------|---------|-------|----------------|')
    for i, a in enumerate(c['args']):
        pva = f'`{a["push_va"]:#x}`' if a['push_va'] else '-'
        L.append(f'| {i} | `{a["name"]}` | {pva} | `{a["value"]}` | {a["interp"]} |')
    L.append('')

if canonical_csw:
    L.append('### Backward disasm window for canonical CreateServiceW call')
    L.append('')
    L.append('```')
    for ins in disasm_window(canonical_csw['call_va'], 0x180):
        L.append(fmt_ins(ins))
    L.append('```')
    L.append('')

L.append('## 2. `ChangeServiceConfig2W` - extended configuration')
L.append('')
if not csc2_calls:
    L.append('*(no call sites captured)*')
    L.append('')
for idx, c in enumerate(csc2_calls):
    L.append(f'### Call site [{idx}] @ `{c["call_va"]:#x}`')
    L.append('')
    L.append('| arg# | name | push VA | value | interpretation |')
    L.append('|------|------|---------|-------|----------------|')
    for i, a in enumerate(c['args']):
        pva = f'`{a["push_va"]:#x}`' if a['push_va'] else '-'
        L.append(f'| {i} | `{a["name"]}` | {pva} | `{a["value"]}` | {a["interp"]} |')
    L.append('')
    L.append('```')
    for ins in disasm_window(c['call_va'], 0x80):
        L.append(fmt_ins(ins))
    L.append('```')
    L.append('')

L.append('## 3. `OpenSCManagerW` - SCM-handle access rights')
L.append('')
if not oscm_calls:
    L.append('*(no call sites captured)*')
    L.append('')
for idx, c in enumerate(oscm_calls):
    L.append(f'### Call site [{idx}] @ `{c["call_va"]:#x}`')
    L.append('')
    L.append('| arg# | name | push VA | value | interpretation |')
    L.append('|------|------|---------|-------|----------------|')
    for i, a in enumerate(c['args']):
        pva = f'`{a["push_va"]:#x}`' if a['push_va'] else '-'
        L.append(f'| {i} | `{a["name"]}` | {pva} | `{a["value"]}` | {a["interp"]} |')
    L.append('')

# Classification
L.append('## 4. Classification')
L.append('')

def fmt_const(v, table):
    if v is None: return '**UNRESOLVED**'
    s = table.get(v, f'0x{v:x}')
    return f'`0x{v:x}` = **{s}**'

L.append(f'- **Service type**  (`dwServiceType`):  {fmt_const(C_ST, SERVICE_TYPE)}')
L.append(f'- **Start type**    (`dwStartType`):    {fmt_const(C_START, START_TYPE)}')
L.append(f'- **Error control** (`dwErrorControl`): {fmt_const(C_ERR, ERROR_CONTROL)}')
L.append('')

# Determine human-readable summary — report EACH resolved CreateServiceW.
def one_classify(entry):
    st, sta, ec, acc = entry['st'], entry['start'], entry['err'], entry['acc']
    parts = []
    if st == 0x10:
        parts.append('**user-mode Win32 own-process service** (SERVICE_WIN32_OWN_PROCESS = `0x10`)')
    elif st == 0x01:
        parts.append('**kernel-driver service** (SERVICE_KERNEL_DRIVER = `0x01`)')
    elif st is not None:
        parts.append(f'service of type `0x{st:x}` ({SERVICE_TYPE.get(st, "unrecognised")})')
    start_name = START_TYPE.get(sta, f'0x{sta:x}') if sta is not None else '?'
    err_name = ERROR_CONTROL.get(ec, f'0x{ec:x}') if ec is not None else '?'
    parts.append(f'start = **{start_name}**')
    parts.append(f'errctl = **{err_name}**')
    if acc is not None:
        parts.append(f'access = `0x{acc:x}`')
    return ' | '.join(parts)

def classify_summary():
    if not csw_classified:
        return 'No CreateServiceW calls captured.'
    lines = ['svc registers **{} service(s)** via CreateServiceW:'.format(len(csw_classified))]
    for i, e in enumerate(csw_classified):
        c = e['call']
        lines.append(f'  [{i}] call @ `{c["call_va"]:#x}` -> {one_classify(e)}')
    if primary and driver:
        lines.append('')
        lines.append('EAC installs **two** services from a single binary: a user-mode '
                     'Win32 own-process watchdog AND a kernel-driver pair. Both use '
                     'SERVICE_DEMAND_START (SCM launches them on request, not at boot).')
    elif primary:
        lines.append('Only the user-mode service registration was captured.')
    elif driver:
        lines.append('Only the kernel-driver service registration was captured.')
    return '\n'.join(lines)

SVC_SUMMARY = classify_summary()
L.append(SVC_SUMMARY)
L.append('')

L.append('### Service-name / binary-path / dependencies (both registrations)')
L.append('')
for e in csw_classified:
    c = e['call']
    svc_name = disp_name = bin_path = load_ord = deps = start_acc = pwd = '?'
    for a in c['args']:
        if a['name']=='lpServiceName':      svc_name  = a['interp']
        if a['name']=='lpDisplayName':      disp_name = a['interp']
        if a['name']=='lpBinaryPathName':   bin_path  = a['interp']
        if a['name']=='lpLoadOrderGroup':   load_ord  = a['interp']
        if a['name']=='lpDependencies':     deps      = a['interp']
        if a['name']=='lpServiceStartName': start_acc = a['interp']
        if a['name']=='lpPassword':         pwd       = a['interp']
    L.append(f"**Call @ `{c['call_va']:#x}` ({e['role']} service)**")
    L.append(f'  - `lpServiceName`      = {svc_name}')
    L.append(f'  - `lpDisplayName`      = {disp_name}')
    L.append(f'  - `lpBinaryPathName`   = {bin_path}')
    L.append(f'  - `lpLoadOrderGroup`   = {load_ord}')
    L.append(f'  - `lpDependencies`     = {deps}')
    L.append(f'  - `lpServiceStartName` = {start_acc}  (NULL => LocalSystem)')
    L.append(f'  - `lpPassword`         = {pwd}')
    L.append('')

L.append('## 5. Counts')
L.append('')
L.append(f'- CreateServiceW calls:        **{len(csw_calls)}**')
L.append(f'- ChangeServiceConfig2W calls: **{len(csc2_calls)}**')
L.append(f'- OpenSCManagerW calls:        **{len(oscm_calls)}**')
L.append(f'- ServiceType resolved:        **{1 if C_ST is not None else 0}**')
L.append(f'- StartType resolved:          **{1 if C_START is not None else 0}**')
L.append(f'- ErrorControl resolved:       **{1 if C_ERR is not None else 0}**')
L.append('')

os.makedirs(os.path.dirname(OUT_MD), exist_ok=True)
with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(L))

# JSON side-dump
summary = {
    'iat':            {k:(hex(v) if v else None) for k,v in IAT.items()},
    'call_sites':     {k:[hex(x) for x in v] for k,v in sites.items()},
    'createservicew': [
        {'call_va':hex(c['call_va']),
         'args':[{k:(hex(v) if isinstance(v,int) else v) for k,v in a.items() if k!='raw'} for a in c['args']]}
        for c in csw_calls
    ],
    'changeserviceconfig2w': [
        {'call_va':hex(c['call_va']),
         'args':[{k:(hex(v) if isinstance(v,int) else v) for k,v in a.items() if k!='raw'} for a in c['args']]}
        for c in csc2_calls
    ],
    'openscmanagerw': [
        {'call_va':hex(c['call_va']),
         'args':[{k:(hex(v) if isinstance(v,int) else v) for k,v in a.items() if k!='raw'} for a in c['args']]}
        for c in oscm_calls
    ],
    'classification': {
        'service_type':   (hex(C_ST)   if C_ST   is not None else None),
        'service_type_name':   SERVICE_TYPE.get(C_ST),
        'start_type':     (hex(C_START) if C_START is not None else None),
        'start_type_name':     START_TYPE.get(C_START),
        'error_control':  (hex(C_ERR) if C_ERR is not None else None),
        'error_control_name':  ERROR_CONTROL.get(C_ERR),
        'summary': SVC_SUMMARY,
    }
}
with open(OUT_MD + '.json','w') as f:
    json.dump(summary, f, indent=2)

counts = {
    'createservicew_calls':        len(csw_calls),
    'changeserviceconfig2w_calls': len(csc2_calls),
    'openscmanagerw_calls':        len(oscm_calls),
    'service_type_resolved':       sum(1 for e in csw_classified if e['st']   is not None),
    'start_type_resolved':         sum(1 for e in csw_classified if e['start']is not None),
    'error_control_resolved':      sum(1 for e in csw_classified if e['err']  is not None),
}
print(f'[+] Wrote {OUT_MD}  ({os.path.getsize(OUT_MD):,} bytes)')
print(json.dumps(counts, indent=2))
print('Summary:', SVC_SUMMARY)
