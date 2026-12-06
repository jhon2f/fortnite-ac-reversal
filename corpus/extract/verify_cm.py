import re, hashlib

path = r"C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.sys"
with open(path, 'rb') as f:
    data = f.read()

print(f"size={len(data):,}")
h = hashlib.sha256(data).hexdigest()
print(f"sha256={h}")

tokens = [
    "AppInit", "AppCompatFlags", "AeDebug", "SafeDllSearchMode",
    "RequireSignedAppInit_DLLs", "AppInit_DLLs", "AutodialDLL",
    "WinSock2", "CodeIdentifiers", "Image File Execution Options",
    "Safer", "AppCompat", "Session Manager", "CmRegisterCallback",
    "FltRegisterFilter", "ObRegisterCallbacks", "CmUnRegisterCallback"
]

for t in tokens:
    a = data.count(t.encode('ascii'))
    u = data.count(t.encode('utf-16le'))
    au = data.count(t.upper().encode('ascii'))
    al = data.count(t.lower().encode('ascii'))
    uu = data.count(t.upper().encode('utf-16le'))
    ul = data.count(t.lower().encode('utf-16le'))
    print(f"{t:40s}  ascii={a} utf16={u} UPPER_a={au} lower_a={al} UPPER_u={uu} lower_u={ul}")
