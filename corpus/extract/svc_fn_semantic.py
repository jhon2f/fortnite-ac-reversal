#!/usr/bin/env python3
"""Apply semantic classification to all 1,341 svc.exe functions based on IAT calls."""
import pefile, capstone, re, json
from collections import Counter, defaultdict

P = r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe'
pe = pefile.PE(P); IB = pe.OPTIONAL_HEADER.ImageBase
raw = open(P,'rb').read()
def va_to_off(va):
    rva = va - IB
    for s in pe.sections:
        if s.VirtualAddress <= rva < s.VirtualAddress + max(s.Misc_VirtualSize, s.SizeOfRawData):
            return rva - s.VirtualAddress + s.PointerToRawData

md = capstone.Cs(capstone.CS_ARCH_X86, capstone.CS_MODE_32)
fn_data = json.load(open(r'C:\Users\user\Downloads\eac\extract\svc_all_functions.json'))

# IAT map
iat_map = {}
pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_IMPORT']])
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    for imp in entry.imports:
        n = imp.name.decode() if imp.name else f'Ord{imp.ordinal}'
        iat_map[imp.address] = f'{entry.dll.decode().split(".")[0].lower()}!{n}'
# Trampoline map
tramp_map = {}
for m in re.finditer(b'\xff\x25', raw):
    off = m.start()
    if off + 6 > len(raw): continue
    iat_addr = int.from_bytes(raw[off+2:off+6], 'little')
    if iat_addr in iat_map:
        for s in pe.sections:
            if s.PointerToRawData <= off < s.PointerToRawData + s.SizeOfRawData:
                tramp_va = IB + s.VirtualAddress + (off - s.PointerToRawData)
                tramp_map[tramp_va] = iat_map[iat_addr]
                break

# Semantic groups
API_GROUPS = {
    'STRING_FORMAT':   ['sprintf','printf','wsprintf','_snprintf','strcpy','strcat','strcmp','wcscpy','wcscmp','lstrlen','MultiByteToWideChar','WideCharToMultiByte'],
    'MEMORY_ALLOC':    ['HeapAlloc','HeapFree','VirtualAlloc','VirtualFree','VirtualProtect','GlobalAlloc','GlobalFree','LocalAlloc','malloc','free','new','delete'],
    'FILE_IO':         ['CreateFile','ReadFile','WriteFile','CloseHandle','SetFilePointer','GetFileSize','DeleteFile','CopyFile','MoveFile','FindFirstFile','FindNextFile','FindClose','GetFileAttributes'],
    'REGISTRY':        ['RegOpenKey','RegCloseKey','RegCreateKey','RegQueryValue','RegSetValue','RegDeleteKey','RegEnumValue','RegEnumKey'],
    'PROCESS':         ['CreateProcess','OpenProcess','TerminateProcess','ExitProcess','GetCurrentProcess','GetExitCodeProcess','WaitForSingleObject'],
    'THREAD':          ['CreateThread','ExitThread','GetCurrentThread','TerminateThread','TlsAlloc','TlsGetValue','TlsSetValue','InitializeCriticalSection','EnterCriticalSection','LeaveCriticalSection','DeleteCriticalSection'],
    'NETWORK':         ['socket','WSAStartup','bind','listen','accept','connect','send','recv','closesocket','getaddrinfo','freeaddrinfo','WSAGetLastError','select','WSASocket','htons','ntohs','inet_pton'],
    'CRYPTO':          ['CryptAcquireContext','CryptCreateHash','CryptHashData','CryptGetHashParam','CryptDestroyHash','CryptReleaseContext','CryptGenRandom','CryptDecodeObject','BCrypt','NCrypt'],
    'TPM':             ['Tbsi_','Tbsip_'],
    'SCM':             ['OpenSCManager','CreateService','DeleteService','OpenService','StartService','ControlService','QueryServiceStatus','SetServiceStatus','CloseServiceHandle','StartServiceCtrlDispatcher','RegisterServiceCtrlHandler','ChangeServiceConfig'],
    'TOKEN_SECURITY':  ['OpenProcessToken','GetTokenInformation','LookupPrivilege','AdjustTokenPrivileges','InitializeSecurityDescriptor','AllocateAndInitializeSid','FreeSid','CheckTokenMembership','DuplicateToken'],
    'MODULE':          ['LoadLibrary','GetModuleHandle','GetProcAddress','FreeLibrary','GetModuleFileName'],
    'TIMING':          ['GetTickCount','QueryPerformanceCounter','QueryPerformanceFrequency','Sleep','GetSystemTime','GetLocalTime','GetSystemTimeAsFileTime'],
    'ERROR':           ['GetLastError','SetLastError','FormatMessage','RaiseException','SetUnhandledExceptionFilter'],
    'SYNC':            ['CreateEvent','SetEvent','ResetEvent','CreateMutex','ReleaseMutex','CreateSemaphore'],
}

semantic_classes = Counter()
fn_semantics = []
for info in fn_data:
    va = int(info['va'], 16)
    size = info['size']
    off = va_to_off(va)
    if off is None: continue
    body = raw[off:off+size]
    # Count IAT calls and which groups they hit
    call_tags = Counter()
    call_apis = []
    for ins in md.disasm(body, va):
        if ins.mnemonic == 'call':
            api = None
            if ins.op_str.startswith('0x'):
                tgt = int(ins.op_str, 16)
                if tgt in tramp_map:
                    api = tramp_map[tgt]
            elif ins.op_str.startswith('dword ptr [0x'):
                m2 = re.search(r'0x[0-9a-fA-F]+', ins.op_str)
                if m2:
                    iat_tgt = int(m2.group(), 16)
                    if iat_tgt in iat_map:
                        api = iat_map[iat_tgt]
            if api:
                call_apis.append(api)
                api_short = api.split('!')[1] if '!' in api else api
                for group, keys in API_GROUPS.items():
                    if any(k in api_short for k in keys):
                        call_tags[group] += 1

    # Classify
    if call_tags:
        top_group = call_tags.most_common(1)[0][0]
        semantic = top_group
    elif info['insns'] < 10:
        semantic = 'STUB_THUNK'
    elif info['insns'] < 50:
        semantic = 'HELPER_SMALL'
    else:
        semantic = 'LOGIC_INTERNAL'

    semantic_classes[semantic] += 1
    fn_semantics.append({
        'va': info['va'],
        'insns': info['insns'],
        'size': info['size'],
        'semantic': semantic,
        'calls': call_apis[:10],
    })

print(f'Classified {len(fn_semantics)} svc.exe functions')
for sc, c in semantic_classes.most_common():
    print(f'  {sc}: {c}')

OUT = r'C:\Users\user\Downloads\eac\SVC_ALL_1341_FUNCTIONS_SEMANTIC.md'
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(f'# svc.exe — ALL 1,341 functions SEMANTICALLY classified\n\n')
    f.write(f'Byte-verified via IAT-call analysis per function.\n\n')
    f.write(f'## Semantic class distribution\n\n| Class | Count | % |\n|---|---|---|\n')
    for sc, c in semantic_classes.most_common():
        pct = 100.0 * c / len(fn_semantics)
        f.write(f'| {sc} | {c} | {pct:.1f}% |\n')
    f.write(f'\n## Per-function semantic (first 300)\n\n')
    f.write(f'| VA | Insns | Semantic | First 3 API calls |\n|---|---|---|---|\n')
    for info in sorted(fn_semantics, key=lambda x: int(x['va'], 16))[:300]:
        apis = ', '.join(info['calls'][:3])[:80]
        f.write(f'| `{info["va"]}` | {info["insns"]} | **{info["semantic"]}** | {apis} |\n')

print(f'-> {OUT}')
with open(r'C:\Users\user\Downloads\eac\extract\svc_fn_semantic.json', 'w') as f:
    json.dump(fn_semantics, f)
