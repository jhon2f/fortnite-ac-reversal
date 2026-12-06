#!/usr/bin/env python3
"""Stage 23 — rule-based semantic auto-labeler for every function."""
import json, os
from collections import defaultdict, Counter

DEEP_DIR = r'C:\Users\user\Downloads\eac\extract\fn_dossier'
OUT = os.path.join(DEEP_DIR, 'auto_labels')
os.makedirs(OUT, exist_ok=True)

def heuristic_label(info):
    size = info.get('size', 0)
    insns = info.get('insn_count', 0)
    iat = info.get('iat_refs', [])
    iat_s = ' '.join(iat)
    strs = info.get('string_refs', [])
    str_texts = ' '.join(t for _, _, t in strs)
    top_mnems = info.get('top_mnemonics', {})
    constants = info.get('constants', [])
    const_vals = ' '.join(c for _, c in constants)
    terminal = info.get('terminal', '')
    dcc = info.get('direct_calls_count', 0)
    icc = info.get('indirect_calls_count', 0)
    callers = info.get('callers_count', 0)

    labels = []

    if any(m.startswith('sha') for m in top_mnems):
        labels.append(('sha-primitive', 'high'))
    if '0x9e3779b185ebca87' in const_vals.lower():
        labels.append(('xxHash64-primitive', 'high'))
    if '0xcbf29ce484222325' in const_vals.lower():
        labels.append(('FNV1a-64-site', 'high'))
    if 'syscall' in top_mnems:
        labels.append(('direct-syscall', 'high'))
    if 'wrmsr' in top_mnems or 'rdmsr' in top_mnems:
        labels.append(('MSR-op', 'high'))
    if 'rdtsc' in top_mnems or 'rdtscp' in top_mnems:
        labels.append(('rdtsc-timing', 'high'))
    if 'cpuid' in top_mnems:
        labels.append(('cpuid-fingerprint', 'high'))

    if 'Tbsi_' in iat_s or 'tbs.dll' in iat_s:
        labels.append(('TPM-accessor', 'high'))
    if 'NCrypt' in iat_s:
        labels.append(('NCrypt-accessor', 'high'))
    if ('RegOpenKey' in iat_s or 'RegQueryValue' in iat_s or 'RegSetValue' in iat_s):
        labels.append(('registry-accessor', 'high'))
    if 'EnterCriticalSection' in iat_s and 'LeaveCriticalSection' in iat_s:
        labels.append(('crit-section-guarded', 'high'))
    if 'WSAGetLastError' in iat_s or 'closesocket' in iat_s or 'WSAStartup' in iat_s:
        labels.append(('winsock-net-io', 'high'))
    if 'BCrypt' in iat_s or 'CryptAcquire' in iat_s:
        labels.append(('crypto-api-user', 'high'))
    if ('CreateFileW' in iat_s or 'CreateFileA' in iat_s) and ('ReadFile' in iat_s or 'WriteFile' in iat_s):
        labels.append(('file-io', 'high'))
    if 'CreateProcess' in iat_s or 'OpenProcess' in iat_s:
        labels.append(('process-access', 'high'))
    if 'OpenSCManager' in iat_s or 'CreateService' in iat_s or 'StartService' in iat_s:
        labels.append(('service-management', 'high'))
    if 'LoadLibraryW' in iat_s and 'GetProcAddress' in iat_s:
        labels.append(('runtime-linking', 'high'))
    if 'VirtualAlloc' in iat_s or 'VirtualProtect' in iat_s:
        labels.append(('virtual-memory-op', 'high'))
    if 'IsDebuggerPresent' in iat_s or 'CheckRemoteDebuggerPresent' in iat_s:
        labels.append(('anti-debug-check', 'high'))
    if 'CreateEventW' in iat_s or 'CreateMutexW' in iat_s or 'OpenEventW' in iat_s:
        labels.append(('sync-primitive', 'high'))
    if 'OpenFileMappingW' in iat_s and 'MapViewOfFile' in iat_s:
        labels.append(('shared-memory-mapper', 'high'))
    if 'FltRegisterFilter' in iat_s:
        labels.append(('minifilter-register', 'high'))
    if 'PsSet' in iat_s:
        labels.append(('kernel-callback-register', 'high'))
    if 'ObRegisterCallbacks' in iat_s:
        labels.append(('ob-callback-register', 'high'))

    if size < 16:
        labels.append(('tiny-stub', 'high'))
    elif size < 40 and terminal == 'ret' and dcc == 0 and icc == 0:
        labels.append(('trivial-getter', 'high'))
    elif size < 48 and terminal == 'jmp':
        labels.append(('thunk', 'high'))
    elif callers > 500:
        labels.append(('hot-helper', 'high'))
    elif dcc > 20 and size > 1024:
        labels.append(('orchestrator', 'high'))
    elif icc > 3 and size > 512:
        labels.append(('dispatch-table', 'medium'))

    if 'error_' in str_texts.lower():
        labels.append(('error-path', 'medium'))
    if 'EasyAntiCheat' in str_texts or 'EAC' in str_texts:
        labels.append(('eac-identifier-user', 'high'))
    if 'Global\\' in str_texts:
        labels.append(('named-kernel-object-user', 'high'))

    if not labels:
        if size < 100 and insns < 20:
            labels.append(('small-unknown', 'low'))
        elif size > 4096:
            labels.append(('large-unlabeled', 'low'))
        else:
            labels.append(('unlabeled', 'low'))
    return labels


RESULTS = {}
for lbl in ['driver','bdll','adll','svc']:
    p = os.path.join(DEEP_DIR, lbl + '_deep.json')
    if lbl == 'svc':
        p_x86 = os.path.join(DEEP_DIR, 'svc_deep_x86.json')
        if os.path.exists(p_x86): p = p_x86
    if not os.path.exists(p): continue
    data = json.loads(open(p,'r',encoding='utf-8').read())
    labeled = {}
    counts = Counter()
    for va, info in data.items():
        L = heuristic_label(info)
        labeled[va] = {'labels': L, 'primary': L[0][0] if L else 'none'}
        for l, _ in L:
            counts[l] += 1
    RESULTS[lbl] = {'labeled': labeled, 'counts': counts}
    out = os.path.join(OUT, lbl + '_auto_labels.json')
    with open(out,'w') as f: json.dump(labeled, f, indent=1)
    print(f'{lbl}: {len(data)} fns, {len(counts)} distinct labels -> {out} ({os.path.getsize(out):,} bytes)')
    for l, c in counts.most_common(25):
        print(f'  {l:35s}: {c:4d}  ({100.0*c/len(data):5.1f}%)')

out_sum = os.path.join(OUT, '_ALL_AUTO_LABELS.md')
with open(out_sum, 'w', encoding='utf-8') as f:
    f.write('# EAC rule-based auto-labels per binary\n\n')
    for lbl in ['driver','bdll','adll','svc']:
        if lbl not in RESULTS: continue
        n = len(RESULTS[lbl]['labeled'])
        f.write(f'## {lbl} ({n} fns)\n\n')
        f.write('| Label | Count | % |\n|---|---|---|\n')
        for l, c in RESULTS[lbl]['counts'].most_common(35):
            f.write(f'| {l} | {c} | {100.0*c/n:.1f}% |\n')
        f.write('\n')
print(f'[+] -> {out_sum}')
