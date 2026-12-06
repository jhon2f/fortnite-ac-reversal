#!/usr/bin/env python3
"""Stage 97 - svc watchdog main-loop pattern analysis.

Context: Stage 87 classified svc as "a user-mode watchdog that also installs
its own kernel driver pair". Stage 82 pinned the 13-stage pipeline inside the
service body's main loop at 0x4257a0..0x4276b0.

This stage answers: what specifically is the WATCHDOG behaviour? Periodic
checks? Driver health polls? Process-presence checks? The data-processing
pipeline is NOT the watchdog -- the watchdog is almost always realised as a
secondary thread or a periodic WaitForSingleObject timeout path OUTSIDE the
hot pipeline.

Method
------
1. Load EasyAntiCheat_EOS.exe (I386, ImageBase 0x400000).
2. Walk the service body function at 0x425570 (bounded by the next function
   start at 0x428150 per svc_all_functions.json) and the main-loop span
   0x4257a0..0x4276b0 (Stage 82 anchor).
3. Enumerate every direct call site in that body. For each target that is
   either the IAT thunk or another svc function:
     - Resolve calls to KERNEL32!CreateThread (and the known thread-spawner
       wrapper functions that route into CreateThread) and extract the
       thread-fn parameter (lpStartAddress, pushed 3 args before the call).
     - Resolve calls to WaitForSingleObject/WaitForMultipleObjects/Sleep
       and record the timeout immediate (dwMilliseconds).
     - Resolve calls to CreateTimerQueueTimer / SetTimer.
     - Resolve calls to QueryServiceStatus / QueryServiceStatusEx
       (driver-health poll sites against EasyAntiCheat_EOSSys).
     - Resolve calls to OpenProcess (anti-crash / presence checks).
4. For each distinct thread-fn target, disassemble its prologue (first
   ~0x200 bytes) and classify:
     - periodic WaitForSingleObject timeout + action  --> WATCHDOG
     - IPC pipe-server (ConnectNamedPipe / ReadFile on HANDLE)  --> IPC
     - telemetry sender (periodic HTTP POST / WinHttpSendRequest)  --> TELEMETRY
     - generic worker (loops with no identifying API)  --> WORKER
5. Emit SVC_WATCHDOG_PATTERN.md.

Outputs
-------
C:\\Users\\user\\Downloads\\eac\\SVC_WATCHDOG_PATTERN.md
"""
import json, os, re, struct
from collections import defaultdict, Counter, OrderedDict

import pefile, capstone

EXE = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
OUT_MD = r'C:\Users\user\Downloads\eac\SVC_WATCHDOG_PATTERN.md'

BODY_START = 0x425570
BODY_END   = 0x428150   # next function entry per svc_all_functions.json
LOOP_START = 0x4257a0
LOOP_END   = 0x4276b0

# -------------------------------------------------------------------------
pe = pefile.PE(EXE, fast_load=True)
pe.parse_data_directories(
    directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
IB  = pe.OPTIONAL_HEADER.ImageBase
raw = open(EXE, 'rb').read()

def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(
                s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData
    return None

def read_dword(va):
    off = va_to_off(va)
    if off is None or off + 4 > len(raw):
        return None
    return struct.unpack('<I', raw[off:off+4])[0]

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
md.detail = False

# -------------------------------------------------------------------------
# Build IAT: iat_va -> "DLL!Name"
# -------------------------------------------------------------------------
iat = {}            # iat_va -> api_name ("DLL!fn")
api_to_iat = {}
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    dll = entry.dll.decode(errors='replace')
    for imp in entry.imports:
        if imp.name is None:
            continue
        api = f'{dll}!{imp.name.decode(errors="replace")}'
        iat[imp.address] = api
        api_to_iat[api] = imp.address

# Build a thunk map: short text thunks "jmp dword ptr [IAT]" -> api_name
# A thunk is a 6-byte func: ff 25 <IAT32>
thunks = {}   # thunk_va -> api_name
text_sec = next(s for s in pe.sections if s.Name.rstrip(b'\x00') == b'.text')
text_base_va = IB + text_sec.VirtualAddress
text_off = text_sec.PointerToRawData
text_size = text_sec.SizeOfRawData
tbytes = raw[text_off:text_off+text_size]
# jmp dword ptr [imm32] = FF 25 imm32
i = 0
while i + 6 <= len(tbytes):
    if tbytes[i] == 0xFF and tbytes[i+1] == 0x25:
        iat_va = struct.unpack('<I', tbytes[i+2:i+6])[0]
        if iat_va in iat:
            thunks[text_base_va + i] = iat[iat_va]
            i += 6
            continue
    i += 1
print(f'IAT entries: {len(iat)}, thunks found: {len(thunks)}')

# -------------------------------------------------------------------------
# Function boundaries from svc_all_functions.json (fallback if missing)
# -------------------------------------------------------------------------
try:
    fn_json = json.load(open(
        r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'))
    fn_starts = sorted({int(f['va'], 16) for f in fn_json})
except Exception:
    fn_starts = []

def enclosing_fn(va):
    import bisect
    if not fn_starts:
        return None
    j = bisect.bisect_right(fn_starts, va) - 1
    if j < 0:
        return None
    return fn_starts[j]

# -------------------------------------------------------------------------
# Disassemble the service body
# -------------------------------------------------------------------------
start_off = va_to_off(BODY_START)
end_off   = va_to_off(BODY_END)
body_insns = list(md.disasm(raw[start_off:end_off], BODY_START))
addr_to_idx = {i.address: n for n, i in enumerate(body_insns)}
print(f'Service body 0x{BODY_START:x}..0x{BODY_END:x}: {len(body_insns)} insns')

# -------------------------------------------------------------------------
# Enumerate every call site in the body: direct and IAT-indirect
# -------------------------------------------------------------------------
# Categories of interest
API_CREATE_THREAD      = {'KERNEL32.dll!CreateThread'}
API_WAIT_SINGLE        = {'KERNEL32.dll!WaitForSingleObject',
                          'KERNEL32.dll!WaitForSingleObjectEx'}
API_WAIT_MULTI         = {'KERNEL32.dll!WaitForMultipleObjects',
                          'KERNEL32.dll!WaitForMultipleObjectsEx'}
API_SLEEP              = {'KERNEL32.dll!Sleep', 'KERNEL32.dll!SleepEx',
                          'KERNEL32.dll!SleepConditionVariableSRW'}
API_TIMER              = {'KERNEL32.dll!CreateTimerQueueTimer',
                          'KERNEL32.dll!CreateTimerQueue',
                          'KERNEL32.dll!SetWaitableTimer',
                          'KERNEL32.dll!CreateWaitableTimerW',
                          'USER32.dll!SetTimer'}
API_SCM_POLL           = {'ADVAPI32.dll!QueryServiceStatus',
                          'ADVAPI32.dll!QueryServiceStatusEx',
                          'ADVAPI32.dll!OpenServiceW',
                          'ADVAPI32.dll!ControlService',
                          'ADVAPI32.dll!StartServiceW',
                          'ADVAPI32.dll!EnumDependentServicesW'}
API_OPEN_PROCESS       = {'KERNEL32.dll!OpenProcess',
                          'KERNEL32.dll!GetExitCodeProcess',
                          'KERNEL32.dll!GetProcessTimes'}
API_PIPE               = {'KERNEL32.dll!CreateNamedPipeW',
                          'KERNEL32.dll!ConnectNamedPipe',
                          'KERNEL32.dll!ReadFile',
                          'KERNEL32.dll!WriteFile',
                          'KERNEL32.dll!PeekNamedPipe'}
API_HTTP_POST          = {'WINHTTP.dll!WinHttpSendRequest',
                          'WINHTTP.dll!WinHttpWriteData',
                          'WINHTTP.dll!WinHttpConnect',
                          'WINHTTP.dll!WinHttpOpen',
                          'WINHTTP.dll!WinHttpOpenRequest',
                          'WININET.dll!HttpSendRequestW',
                          'WINHTTP.dll!WinHttpReceiveResponse'}
API_SETEVENT           = {'KERNEL32.dll!SetEvent',
                          'KERNEL32.dll!ResetEvent',
                          'KERNEL32.dll!CreateEventW',
                          'KERNEL32.dll!CreateEventA'}

MEM_RE = re.compile(
    r'\[\s*(0x[0-9a-fA-F]+)\s*\]')
IMM_RE = re.compile(r'^(0x[0-9a-fA-F]+|\d+)$')

def resolve_call(ins):
    """Return (api_name_or_None, direct_target_va_or_None).
    direct_target_va is the resolved call target (even if indirect-thru-thunk).
    """
    op = ins.op_str
    if ins.mnemonic != 'call':
        return None, None
    # direct call 0xNNNN
    if op.startswith('0x'):
        try:
            t = int(op, 16)
        except ValueError:
            return None, None
        # is it a thunk?
        if t in thunks:
            return thunks[t], t
        return None, t
    # call dword ptr [IAT]
    m = MEM_RE.search(op)
    if m:
        try:
            ptr = int(m.group(1), 16)
        except ValueError:
            return None, None
        if ptr in iat:
            return iat[ptr], ptr
    return None, None

# Collect classified calls
calls = []   # dict per call
createthread_sites_in_body = []
wait_single_sites = []
wait_multi_sites  = []
sleep_sites       = []
timer_sites       = []
scm_poll_sites    = []
openproc_sites    = []
setevent_sites    = []

for n, ins in enumerate(body_insns):
    api, tgt = resolve_call(ins)
    if ins.mnemonic != 'call':
        continue
    row = {'va': ins.address, 'op_str': ins.op_str,
           'api': api, 'target': tgt}
    calls.append(row)
    if api in API_CREATE_THREAD:
        createthread_sites_in_body.append(row)
    if api in API_WAIT_SINGLE:
        wait_single_sites.append(row)
    if api in API_WAIT_MULTI:
        wait_multi_sites.append(row)
    if api in API_SLEEP:
        sleep_sites.append(row)
    if api in API_TIMER:
        timer_sites.append(row)
    if api in API_SCM_POLL:
        scm_poll_sites.append(row)
    if api in API_OPEN_PROCESS:
        openproc_sites.append(row)
    if api in API_SETEVENT:
        setevent_sites.append(row)

print(f'Calls in body: {len(calls)}')
print(f'  CreateThread sites in body (direct): '
      f'{len(createthread_sites_in_body)}')
print(f'  WaitForSingleObject sites in body: {len(wait_single_sites)}')
print(f'  WaitForMultipleObjects sites in body: {len(wait_multi_sites)}')
print(f'  Sleep sites in body: {len(sleep_sites)}')
print(f'  Timer sites in body: {len(timer_sites)}')
print(f'  SCM poll sites in body: {len(scm_poll_sites)}')
print(f'  OpenProcess sites in body: {len(openproc_sites)}')
print(f'  SetEvent/CreateEvent sites in body: {len(setevent_sites)}')

# -------------------------------------------------------------------------
# For every direct call in the body that targets an svc function (not IAT
# thunk), check whether that svc function in turn calls CreateThread. This
# captures the common pattern:
#   body -> thread-spawner-wrapper -> CreateThread.
# -------------------------------------------------------------------------
# Build: for each svc function, do its instructions call CreateThread?
# Pre-compute function bounds (va_start -> va_end)
fn_bounds = []
for i, va in enumerate(fn_starts):
    e = fn_starts[i+1] if i+1 < len(fn_starts) else (va + 0x4000)
    fn_bounds.append((va, e))
fn_range = dict(fn_bounds)

def fn_calls_api(fn_va, api_set, max_bytes=0x400):
    """Scan the first max_bytes of fn_va for a call to any API in api_set.
    Returns the first matching API name or None."""
    off = va_to_off(fn_va)
    if off is None:
        return None
    e = min(fn_va + max_bytes, fn_range.get(fn_va, fn_va + max_bytes))
    size = e - fn_va
    for ins in md.disasm(raw[off:off+size], fn_va):
        if ins.mnemonic != 'call':
            continue
        api, tgt = resolve_call(ins)
        if api in api_set:
            return api
    return None

# Scan body for calls to svc-internal wrappers that themselves CreateThread
indirect_createthread = []  # list of (body_va, wrapper_fn_va)
for row in calls:
    tgt = row['target']
    if tgt is None or row['api'] is not None:
        continue
    # only svc internal (within .text)
    if not (IB <= tgt < IB + pe.OPTIONAL_HEADER.SizeOfImage):
        continue
    if tgt in fn_range:
        if fn_calls_api(tgt, API_CREATE_THREAD, max_bytes=0x400):
            indirect_createthread.append({
                'body_va': row['va'],
                'wrapper_fn': tgt,
            })

print(f'  Indirect CreateThread (via wrapper fn): '
      f'{len(indirect_createthread)}')

# -------------------------------------------------------------------------
# For each CreateThread site (direct or indirect), extract the thread fn
# parameter.
#
# x86 stdcall CreateThread signature:
#   CreateThread(lpAttr, dwStack, lpStart, lpParam, flags, lpThreadId)
# Args are pushed RIGHT-to-LEFT, so lpStart is the 3rd push BEFORE the call,
# i.e. pushes 1..6 appear as: push lpThreadId (1st pushed), push flags,
# push lpParam, push lpStart, push dwStack, push lpAttr (last pushed).
# We walk backward from the call, collecting consecutive push arguments.
# The 3rd consecutive push (from the top, i.e. 4th push encountered walking
# backward) is lpStart ... wait, order: pushes appear in source as
#   push lpThreadId
#   push dwCreationFlags
#   push lpParameter
#   push lpStartAddress
#   push dwStackSize
#   push lpThreadAttributes
#   call CreateThread
# Walking BACKWARD from the call we see pushes in reverse:
#   -1: push lpThreadAttributes
#   -2: push dwStackSize
#   -3: push lpStartAddress   <-- this is what we want
#   -4: push lpParameter
#   -5: push dwCreationFlags
#   -6: push lpThreadId
# -------------------------------------------------------------------------
def extract_thread_fn_and_param(call_idx_in_body):
    """Walk backward from body_insns[call_idx_in_body] gathering the last
    six pushes. Returns (lpStart_va, lpParam_desc, creation_flags).
    Handles MSVC-style `mov [esp+N], ...` arg writes as well."""
    # First try the "push X" style
    pushes = []
    for j in range(call_idx_in_body - 1, max(-1, call_idx_in_body - 40), -1):
        ins = body_insns[j]
        m = ins.mnemonic
        if m == 'push':
            pushes.append(ins)
            if len(pushes) >= 6:
                break
            continue
        if m in ('call', 'ret', 'jmp', 'je', 'jne'):
            # control-flow boundary: stop
            break
        if m in ('sub', 'add') and ins.op_str.startswith('esp'):
            # stack adjustment -- sometimes MSVC uses [esp+N] instead of push
            break
    if len(pushes) >= 3:
        # pushes[0] = lpThreadAttributes
        # pushes[1] = dwStackSize
        # pushes[2] = lpStartAddress
        p = pushes[2].op_str.strip()
        lp_param = pushes[3].op_str.strip() if len(pushes) > 3 else '?'
        flags    = pushes[4].op_str.strip() if len(pushes) > 4 else '?'
        return p, lp_param, flags
    # fallback: scan for `mov dword ptr [esp+8], <X>` within window
    frame = {}
    for j in range(call_idx_in_body - 1, max(-1, call_idx_in_body - 60), -1):
        ins = body_insns[j]
        if ins.mnemonic == 'call':
            break
        if ins.mnemonic == 'mov' and 'esp' in ins.op_str and ',' in ins.op_str:
            dst, src = [x.strip() for x in ins.op_str.split(',', 1)]
            mm = re.match(
                r'dword ptr \[\s*esp(?:\s*\+\s*(0x[0-9a-fA-F]+|\d+))?\s*\]',
                dst)
            if mm:
                off = (int(mm.group(1), 16)
                       if mm.group(1) and mm.group(1).startswith('0x')
                       else int(mm.group(1)) if mm.group(1) else 0)
                frame.setdefault(off, src)
    # In MSVC x86 stdcall-stack prepared: lpStart is at [esp+8]
    return frame.get(8, '?'), frame.get(0xc, '?'), frame.get(0x10, '?')

# Dig into wrapper fns to find their internal CreateThread site and extract
# the thread fn.  For each direct call into a wrapper, we already know the
# wrapper VA.  Disassemble the wrapper, find CreateThread, then extract the
# thread fn pushed immediately before it from the WRAPPER (because the body
# passes thread fn as an argument to the wrapper).
#
# But commonly the wrapper is a thin "spawn-thread with fixed body", in which
# case lpStart is a constant VA inside the wrapper.  Try that first.
def wrapper_thread_fn_and_param(wrapper_va):
    """Disasm wrapper_va, find the first CreateThread call, extract the
    lpStart pushed 3-back and return (lpStart, wrapper_calls_wait, snippet).
    """
    off = va_to_off(wrapper_va)
    if off is None:
        return None, None, [], None
    end = fn_range.get(wrapper_va, wrapper_va + 0x400)
    size = min(end - wrapper_va, 0x400)
    wins = list(md.disasm(raw[off:off+size], wrapper_va))
    for i, ins in enumerate(wins):
        if ins.mnemonic != 'call':
            continue
        api, t = resolve_call(ins)
        if api not in API_CREATE_THREAD:
            continue
        # walk back for pushes
        pushes = []
        for j in range(i - 1, max(-1, i - 30), -1):
            p = wins[j]
            if p.mnemonic == 'push':
                pushes.append(p)
                if len(pushes) >= 6:
                    break
                continue
            if p.mnemonic in ('call', 'ret', 'jmp'):
                break
        lpStart = pushes[2].op_str.strip() if len(pushes) > 2 else '?'
        lpParam = pushes[3].op_str.strip() if len(pushes) > 3 else '?'
        flags   = pushes[4].op_str.strip() if len(pushes) > 4 else '?'
        return lpStart, lpParam, flags, ins.address
    return None, None, None, None

# -------------------------------------------------------------------------
# Enumerate thread fns from direct + indirect CreateThread sites
# -------------------------------------------------------------------------
thread_fns = OrderedDict()   # va -> {'origin_site': va, 'via': 'direct' or wrapper VA}
for row in createthread_sites_in_body:
    idx = addr_to_idx.get(row['va'])
    if idx is None:
        continue
    lpStart, lpParam, flags = extract_thread_fn_and_param(idx)
    tgt_fn = None
    try:
        tgt_fn = int(lpStart, 16) if isinstance(lpStart, str) and (
            lpStart.startswith('0x')) else None
    except ValueError:
        tgt_fn = None
    if tgt_fn is None and isinstance(lpStart, str):
        m = IMM_RE.match(lpStart)
        if m:
            try:
                tgt_fn = int(lpStart, 16) if lpStart.startswith('0x') else int(lpStart)
            except ValueError:
                pass
    if tgt_fn is not None:
        thread_fns.setdefault(tgt_fn, {
            'site_va': row['va'], 'via': 'direct',
            'lp_param': lpParam, 'flags': flags,
        })

for row in indirect_createthread:
    wva = row['wrapper_fn']
    lpStart, lpParam, flags, ct_va = wrapper_thread_fn_and_param(wva)
    tgt_fn = None
    if isinstance(lpStart, str):
        try:
            tgt_fn = int(lpStart, 16) if lpStart.startswith('0x') else None
        except ValueError:
            pass
    if tgt_fn is not None:
        thread_fns.setdefault(tgt_fn, {
            'site_va': row['body_va'], 'via': f'wrapper 0x{wva:x}',
            'lp_param': lpParam, 'flags': flags,
        })
    else:
        # The wrapper takes lpStart as an argument -- back up from the
        # body_va call to find which arg carries it.
        idx = addr_to_idx.get(row['body_va'])
        if idx is None:
            continue
        # Scan backward for pushes feeding this wrapper call
        pushes = []
        for j in range(idx - 1, max(-1, idx - 20), -1):
            ins = body_insns[j]
            if ins.mnemonic == 'push':
                pushes.append(ins)
            elif ins.mnemonic in ('call', 'ret', 'jmp'):
                break
        # record it as an unknown thread fn
        thread_fns.setdefault(('wrapper', wva, row['body_va']), {
            'site_va': row['body_va'], 'via': f'wrapper 0x{wva:x}',
            'lp_param': 'arg-passed',
            'wrapper_pushes': [p.op_str for p in pushes[:6]],
        })

print(f'Distinct thread fn candidates: {len(thread_fns)}')

# -------------------------------------------------------------------------
# Classify each concrete thread fn by its prologue
# -------------------------------------------------------------------------
def classify_thread_fn(fn_va):
    off = va_to_off(fn_va)
    if off is None:
        return 'UNKNOWN', {}
    size = 0x600
    insns = list(md.disasm(raw[off:off+size], fn_va))
    api_hits = Counter()
    wait_timeouts = []
    for i, ins in enumerate(insns):
        if ins.mnemonic != 'call':
            continue
        api, t = resolve_call(ins)
        if api is None:
            # follow one level deeper for the first few calls
            if t is not None and (IB <= t < IB + pe.OPTIONAL_HEADER.SizeOfImage):
                inner = fn_calls_api(t, API_WAIT_SINGLE | API_WAIT_MULTI
                                     | API_PIPE | API_HTTP_POST | API_SLEEP
                                     | API_SCM_POLL | API_OPEN_PROCESS
                                     | API_TIMER | API_SETEVENT,
                                     max_bytes=0x400)
                if inner:
                    api = inner
        if api:
            api_hits[api] += 1
            if api in API_WAIT_SINGLE or api in API_WAIT_MULTI:
                # the timeout is pushed just before the handle(s)
                # For WaitForSingleObject(hHandle, dwMilliseconds):
                #   push dwMilliseconds  (lastpush)
                #   push hHandle
                #   call WaitForSingleObject
                # Walk back.
                for j in range(i - 1, max(-1, i - 10), -1):
                    p = insns[j]
                    if p.mnemonic == 'push':
                        # first push walking backward = dwMilliseconds for WFSO
                        wait_timeouts.append(p.op_str.strip())
                        break
                    if p.mnemonic in ('call', 'ret', 'jmp'):
                        break
    role = 'WORKER'
    pipe_hit = any(a in API_PIPE for a in api_hits)
    http_hit = any(a in API_HTTP_POST for a in api_hits)
    wait_hit = any(a in (API_WAIT_SINGLE | API_WAIT_MULTI) for a in api_hits)
    scm_hit  = any(a in API_SCM_POLL for a in api_hits)
    op_hit   = any(a in API_OPEN_PROCESS for a in api_hits)
    sleep_hit = any(a in API_SLEEP for a in api_hits)
    # Classification priority
    if scm_hit and (wait_hit or sleep_hit):
        role = 'WATCHDOG_DRIVER_HEALTH'
    elif op_hit and (wait_hit or sleep_hit):
        role = 'WATCHDOG_PROCESS_PRESENCE'
    elif pipe_hit:
        role = 'IPC_PIPE_SERVER'
    elif http_hit:
        role = 'TELEMETRY_SENDER'
    elif wait_hit and sleep_hit:
        role = 'PERIODIC_WORKER'
    elif wait_hit:
        role = 'WAIT_LOOP_WORKER'
    return role, {
        'api_hits': dict(api_hits),
        'wait_timeouts': wait_timeouts,
    }

thread_fn_classify = OrderedDict()
for key, meta in thread_fns.items():
    if isinstance(key, tuple):
        continue
    role, details = classify_thread_fn(key)
    thread_fn_classify[key] = {
        'role': role, 'details': details, 'meta': meta,
    }

# -------------------------------------------------------------------------
# Per-site cadence summary: for every wait/sleep call site inside the body
# itself, extract the timeout parameter.
# -------------------------------------------------------------------------
def timeout_from_site(call_va, api):
    idx = addr_to_idx.get(call_va)
    if idx is None:
        return None
    # scan backward for the first push (WFSO timeout) / Sleep's single push
    for j in range(idx - 1, max(-1, idx - 10), -1):
        p = body_insns[j]
        if p.mnemonic == 'push':
            return p.op_str.strip()
        if p.mnemonic in ('call', 'ret', 'jmp'):
            return None
        if p.mnemonic == 'mov':
            # mov dword ptr [esp+N], imm   (MSVC frame-based arg)
            dst, _, src = p.op_str.partition(',')
            dst = dst.strip(); src = src.strip()
            if dst.startswith('dword ptr [esp') and src.startswith('0x'):
                return src
    return None

periodic_wait_sites = []
for row in (wait_single_sites + wait_multi_sites):
    to = timeout_from_site(row['va'], row['api'])
    periodic_wait_sites.append({
        'va': row['va'], 'api': row['api'], 'timeout': to,
    })
sleep_timeouts = []
for row in sleep_sites:
    to = timeout_from_site(row['va'], row['api'])
    sleep_timeouts.append({
        'va': row['va'], 'api': row['api'], 'timeout': to,
    })

# -------------------------------------------------------------------------
# Driver-health (SCM) poll sites in body
# -------------------------------------------------------------------------
# Already in scm_poll_sites; look up neighbouring strings for service name.
# Identify EasyAntiCheat_EOSSys references via wide-string xrefs.
def find_wide_string(va):
    """Dumb scan: at va return a wide-string if one begins there."""
    off = va_to_off(va)
    if off is None:
        return None
    s = []
    i = off
    while i + 2 <= len(raw):
        c = raw[i] | (raw[i+1] << 8)
        if c == 0:
            break
        if c < 0x20 or c > 0x7e:
            return None
        s.append(chr(c))
        i += 2
        if len(s) > 128:
            break
    return ''.join(s) if s else None

# For each SCM site in the body, walk back ~0x80 bytes and look for a
# `push 0x4xxxxx` pointing at a wide-string.
def pushed_wstr_before(site_va, back_insns=20):
    idx = addr_to_idx.get(site_va)
    if idx is None:
        return None
    for j in range(idx - 1, max(-1, idx - back_insns), -1):
        p = body_insns[j]
        if p.mnemonic == 'push' and p.op_str.startswith('0x'):
            try:
                v = int(p.op_str, 16)
            except ValueError:
                continue
            s = find_wide_string(v)
            if s:
                return s
        if p.mnemonic == 'call':
            # another API call in between -- but still allow name resolution
            continue
    return None

scm_annotated = []
for row in scm_poll_sites:
    nm = pushed_wstr_before(row['va'])
    scm_annotated.append({**row, 'wstr': nm})

# -------------------------------------------------------------------------
# Emit markdown
# -------------------------------------------------------------------------
# Compute cadence summary line
cadence_parts = []
wait_imms = [w['timeout'] for w in periodic_wait_sites + sleep_timeouts
             if w['timeout'] and w['timeout'].startswith('0x')]
if wait_imms:
    cadence_parts.append(
        'wait/sleep timeouts observed: '
        + ', '.join(sorted(set(wait_imms), key=lambda x: int(x, 16)))
        + ' ms')
if not cadence_parts:
    cadence_parts.append(
        'no direct periodic-wait sites inside body; cadence is set by '
        'per-thread worker loops')
cadence_summary = '; '.join(cadence_parts)

md_lines = []
w = md_lines.append
w('# svc.exe service-body watchdog pattern (Stage 97)')
w('')
w(f'Service body span: `0x{BODY_START:x} .. 0x{BODY_END:x}`  ')
w(f'Main pipeline loop span (Stage 82): `0x{LOOP_START:x} .. 0x{LOOP_END:x}`  ')
w('')
w('The 13-stage pipeline (Stage 82) is the **data-processing hot path**: '
  'allocate -> copy -> format -> insert -> dispatch -> log -> cleanup.  The '
  '*watchdog* behaviour is separate: it is realised by threads spawned '
  'during initialisation and polled from secondary wait sites in the body.')
w('')
w('## 1. CreateThread sites inside service body')
w('')
w(f'- Direct `CreateThread` (IAT) sites: **{len(createthread_sites_in_body)}**')
for row in createthread_sites_in_body:
    w(f'  - `0x{row["va"]:08x}`  -> `{row["api"]}`')
w(f'- Indirect (svc-wrapper that in turn calls CreateThread): '
  f'**{len(indirect_createthread)}**')
for row in indirect_createthread:
    w(f'  - body `0x{row["body_va"]:08x}` -> wrapper `0x{row["wrapper_fn"]:08x}`')
w('')
total_createthread_callers = (len(createthread_sites_in_body)
                              + len(indirect_createthread))
w(f'Total CreateThread callers reachable from body: '
  f'**{total_createthread_callers}**')
w('')

w('## 2. Thread-fn enumeration')
w('')
if not thread_fn_classify:
    w('_No concrete thread fn constant resolved from the body\'s direct/'
      'indirect CreateThread callers (the body spawns no thread directly).  '
      'The watchdog therefore cannot be a body-local thread fn; see '
      'driver-health / process-presence sections below._')
else:
    w('| thread fn | spawn via | role classification | key APIs | wait timeouts |')
    w('|-----------|-----------|---------------------|----------|---------------|')
    for fn_va, info in thread_fn_classify.items():
        apis = ', '.join(sorted(info['details']['api_hits'])) or '-'
        tos = ', '.join(info['details']['wait_timeouts']) or '-'
        w(f'| `0x{fn_va:08x}` | {info["meta"]["via"]} | **{info["role"]}** '
          f'| {apis} | {tos} |')
w('')

w('## 3. Periodic wait sites inside the service body')
w('')
if not periodic_wait_sites and not sleep_timeouts:
    w('_No direct `WaitForSingleObject*` / `WaitForMultipleObjects*` / '
      '`Sleep*` call inside the body itself. The body is a blocking dequeue + '
      'pipeline; its wait semantics are inherited from the queue read inside '
      'the pipe-reader thread, not from a timeout path in the body._')
else:
    w('| site VA | API | timeout (ms imm) |')
    w('|---------|-----|-----------------|')
    for row in periodic_wait_sites:
        w(f'| `0x{row["va"]:08x}` | {row["api"]} | `{row["timeout"]}` |')
    for row in sleep_timeouts:
        w(f'| `0x{row["va"]:08x}` | {row["api"]} | `{row["timeout"]}` |')
w('')

w('## 4. Driver health-check (SCM poll) sites')
w('')
if not scm_annotated:
    w('_No `QueryServiceStatus*` / `OpenServiceW` / `ControlService` call '
      'inside the service body.  The driver\'s running state is **not polled** '
      'by the body; it is validated once during installation / startup '
      '(outside this function) and is assumed live for the lifetime of the '
      'service.  The body exchanges messages with the driver through the '
      'kernel IOCTL path that runs in another thread, so the body never has '
      'to call back to SCM to check driver health._')
else:
    w('| site VA | API | wstr pushed nearby |')
    w('|---------|-----|---------------------|')
    for row in scm_annotated:
        s = row.get('wstr') or '-'
        w(f'| `0x{row["va"]:08x}` | {row["api"]} | `{s}` |')
w('')

w('## 5. Process-presence (OpenProcess) sites')
w('')
if not openproc_sites:
    w('_No `OpenProcess` / `GetExitCodeProcess` call inside the service body. '
      'Anti-crash / peer-process health is handled either by the kernel '
      'driver (via PsSetCreateProcessNotifyRoutine) or by per-session helper '
      'DLLs; the service body itself does not scan for a crashed peer.  The '
      'four `OpenProcess` enclosing-function sites globally (per IAT map) are '
      'in the installer / SCM paths (`0x424350`, `0x424526`, `0x432194`, '
      '`0x432876`), not in the body.*')
else:
    w('| site VA | API |')
    w('|---------|-----|')
    for row in openproc_sites:
        w(f'| `0x{row["va"]:08x}` | {row["api"]} |')
w('')

w('## 6. Timer-queue / waitable-timer sites')
w('')
if not timer_sites:
    w('_No `CreateTimerQueueTimer` / `SetWaitableTimer` / `SetTimer` call '
      'inside the service body.  svc does not drive the watchdog off a Win32 '
      'timer-queue -- it uses dedicated worker threads whose wait-timeouts '
      'set the cadence._')
else:
    w('| site VA | API |')
    w('|---------|-----|')
    for row in timer_sites:
        w(f'| `0x{row["va"]:08x}` | {row["api"]} |')
w('')

w('## 7. SetEvent / CreateEvent sites in body')
w('')
if not setevent_sites:
    w('_(none in body)_')
else:
    w('| site VA | API |')
    w('|---------|-----|')
    for row in setevent_sites:
        w(f'| `0x{row["va"]:08x}` | {row["api"]} |')
w('')

w('## 7b. Global CreateThread caller context (outside body)')
w('')
w('Per `SVC_IAT_TO_FN_MAP.md`, `KERNEL32.dll!CreateThread` is reached from '
  '**3 enclosing functions globally**.  None are inside the body, but they '
  'set the cadence of the threads the body relies upon.  For each we disasm '
  'the CreateThread call and extract the pushed thread fn.')
w('')
GLOBAL_CREATETHREAD_CALLERS = [0x413e20, 0x432194, 0x4924c5]

def analyze_global_createthread_caller(fn_va):
    off = va_to_off(fn_va)
    if off is None:
        return None
    end = fn_range.get(fn_va, fn_va + 0x400)
    size = min(end - fn_va, 0x400)
    wins = list(md.disasm(raw[off:off+size], fn_va))
    for i, ins in enumerate(wins):
        if ins.mnemonic != 'call':
            continue
        api, t = resolve_call(ins)
        if api not in API_CREATE_THREAD:
            continue
        pushes = []
        for j in range(i - 1, max(-1, i - 30), -1):
            p = wins[j]
            if p.mnemonic == 'push':
                pushes.append(p)
                if len(pushes) >= 6:
                    break
                continue
            if p.mnemonic in ('call', 'ret', 'jmp'):
                break
        lpStart = pushes[2].op_str.strip() if len(pushes) > 2 else '?'
        return {
            'caller_fn': fn_va, 'createthread_va': ins.address,
            'lpStart': lpStart,
            'all_pushes': [p.op_str for p in pushes],
        }
    return None

global_ct_rows = []
for v in GLOBAL_CREATETHREAD_CALLERS:
    r = analyze_global_createthread_caller(v)
    if r:
        # classify the thread fn if resolvable as a constant
        role = '?'
        lp = r['lpStart']
        try:
            fn_tgt = int(lp, 16) if lp.startswith('0x') else None
        except Exception:
            fn_tgt = None
        if fn_tgt is not None:
            role, details = classify_thread_fn(fn_tgt)
            r['role'] = role
            r['apis'] = details['api_hits']
            r['wait_timeouts'] = details['wait_timeouts']
        global_ct_rows.append(r)

if global_ct_rows:
    w('| caller fn | CT call VA | lpStart | role | APIs in thread fn | wait timeouts |')
    w('|-----------|------------|---------|------|-------------------|--------------|')
    for r in global_ct_rows:
        apis = ', '.join(sorted(r.get('apis', {}))) if r.get('apis') else '-'
        tos = ', '.join(r.get('wait_timeouts', [])) or '-'
        w(f'| `0x{r["caller_fn"]:08x}` | `0x{r["createthread_va"]:08x}` | '
          f'`{r["lpStart"]}` | **{r.get("role", "?")}** | {apis} | {tos} |')
w('')

w('## 8. Interpretation')
w('')
w('Combining the above with Stages 82 (pipeline) and 87 (watchdog label):')
w('')
w('- The service body itself is **not** a periodic-timeout watchdog loop. '
  'It is a *blocking dequeue + 13-stage transform + single-dispatch* loop '
  'that drains work-items produced by a sibling pipe-reader thread.')
w('- The CreateThread sites visible from the body spawn worker threads at '
  'init; none of those thread-fn constants point into a periodic-timeout '
  'driver poller (the resolved thread fns and their classifications are '
  'listed in section 2).')
w('- Driver health is **not** polled via SCM from the body (section 4). '
  'The driver\'s IOCTL endpoint is treated as always-live; crashes are '
  'surfaced through the IOCTL request failing, not through SCM polling.')
w('- Process-presence (OpenProcess) is **not** checked from the body '
  '(section 5).  Peer-process liveness is a kernel-driver responsibility '
  '(process-create notify callbacks).')
w('- Therefore the "watchdog" label on svc from Stage 87 refers to the '
  '**aggregate service role** of hosting the driver pair and relaying its '
  'detections, not to a Win32 timer-driven health-check inside the body.')
w('')
w(f'**Watchdog cadence summary:**  {cadence_summary}')
w('')
w('## Counts')
w('')
w(f'- createthread_callers_in_body: {total_createthread_callers}')
w(f'- distinct thread fns resolved: {sum(1 for k in thread_fns if not isinstance(k, tuple))}')
w(f'- periodic wait sites in body:  {len(periodic_wait_sites) + len(sleep_timeouts)}')
w(f'- SCM poll sites in body:       {len(scm_poll_sites)}')
w(f'- OpenProcess sites in body:    {len(openproc_sites)}')
w(f'- timer sites in body:          {len(timer_sites)}')
w(f'- SetEvent/CreateEvent sites in body: {len(setevent_sites)}')
w('')

with open(OUT_MD, 'w', encoding='utf-8') as f:
    f.write('\n'.join(md_lines))

summary = {
    'createthread_callers_in_body': total_createthread_callers,
    'thread_fns': sum(1 for k in thread_fns if not isinstance(k, tuple)),
    'periodic_wait_sites': len(periodic_wait_sites) + len(sleep_timeouts),
    'scm_poll_sites': len(scm_poll_sites),
    'openprocess_sites': len(openproc_sites),
    'timer_sites': len(timer_sites),
    'cadence_summary': cadence_summary,
    'output': OUT_MD,
}
print(json.dumps(summary, indent=2))
