# Check if hashes of CmRegisterCallbackEx appear
import struct

def murmur3_fmix64(x):
    x ^= x >> 33; x = (x * 0xff51afd7ed558ccd) & ((1<<64)-1)
    x ^= x >> 33; x = (x * 0xc4ceb9fe1a85ec53) & ((1<<64)-1)
    x ^= x >> 33; return x

def fnv1a_64(s):
    h = 0xcbf29ce484222325
    for b in s:
        h ^= b; h = (h * 0x100000001b3) & ((1<<64)-1)
    return h

def crc32c(data):
    poly = 0x82f63b78; c = 0xffffffff
    for b in data:
        c ^= b
        for _ in range(8):
            c = (c>>1) ^ (poly & -(c&1))
            c &= 0xffffffff
    return c ^ 0xffffffff

targets = ['CmRegisterCallback', 'CmRegisterCallbackEx', 'CmUnRegisterCallback',
           'ObRegisterCallbacks', 'ObUnRegisterCallbacks',
           'PsSetCreateProcessNotifyRoutineEx', 'FltRegisterFilter',
           'FltStartFiltering', 'PsSetLoadImageNotifyRoutine']

data = open(r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys",'rb').read()

for t in targets:
    s_bytes_a = t.encode('ascii')
    # Try with and without trailing null
    for suffix_label, suf in [('', b''), ('_null', b'\x00')]:
        b = s_bytes_a + suf
        h_m = murmur3_fmix64(sum((c << (i*8)) for i,c in enumerate(b[:8])))  # not real murmur - skip
    # fnv1a-64
    h_f = fnv1a_64(s_bytes_a)
    # crc32c
    h_c = crc32c(s_bytes_a)
    
    # Scan as little-endian QWORD/DWORD
    cnt_f_q = data.count(h_f.to_bytes(8,'little'))
    cnt_c_d = data.count(h_c.to_bytes(4,'little'))
    print(f"{t:40s}  fnv1a-64=0x{h_f:016x} hits={cnt_f_q}   crc32c=0x{h_c:08x} hits={cnt_c_d}")
