"""Load a.dll in a controlled Python host and dump it after process attach.

This is a forensic capture only. The captured load path does not transform the
primary .data region; no decrypt-on-load behavior is claimed. See
ADLL_PAYLOAD_EVIDENCE_BOUNDARY.md.
"""
import ctypes
import ctypes.wintypes as wt
import os
import sys
import time
import subprocess

DLL = r"C:\Users\user\Downloads\eac\EasyAntiCheat.packed (1).dll"
PE_SIEVE = r"C:\Users\user\Downloads\eac\tools\pe-sieve64.exe"
OUT_DIR = r"C:\Users\user\Downloads\eac\tools\dumps"

os.makedirs(OUT_DIR, exist_ok=True)

k32 = ctypes.windll.kernel32
k32.LoadLibraryW.restype = wt.HMODULE
k32.LoadLibraryW.argtypes = [wt.LPCWSTR]
k32.GetLastError.restype = wt.DWORD
k32.GetCurrentProcessId.restype = wt.DWORD

pid = k32.GetCurrentProcessId()
print(f"[+] Python host PID = {pid}")
print(f"[+] Attempting LoadLibraryW on {DLL}")
print(f"[+] This captures the DLL_PROCESS_ATTACH path without assuming .data decryption")
print(f"[+] If a.dll is sensitive it may exit() or ExitProcess() the host")
print()

# Kick a background pe-sieve against our PID that'll fire after we've
# had time to let a.dll run
sieve_cmd = [
    PE_SIEVE,
    "/pid", str(pid),
    "/dir", OUT_DIR,
    "/imp", "0",          # don't try to rebuild imports (would fail — a.dll has anti-anti)
    "/data", "1",          # dump data sections (key — this is where the 34MB payload lives)
    "/dmode", "2",         # recovery mode: force dump even on failures
    "/minidmp",            # also write a minidump for forensics
    "/quiet",
]
print(f"[+] pe-sieve command (will fire in ~8s): {' '.join(sieve_cmd)}")

# Start pe-sieve in background — it'll scan us 8s from now
import threading
def delayed_sieve():
    time.sleep(8)
    print(f"\n[pe-sieve] launching with PID {pid}...")
    try:
        r = subprocess.run(sieve_cmd, capture_output=True, text=True, timeout=120)
        print(f"[pe-sieve] exit={r.returncode}")
        if r.stdout: print(f"[pe-sieve] stdout: {r.stdout[-500:]}")
        if r.stderr: print(f"[pe-sieve] stderr: {r.stderr[-500:]}")
    except Exception as e:
        print(f"[pe-sieve] exception: {e}")

t = threading.Thread(target=delayed_sieve, daemon=False)
t.start()

print(f"\n[{time.strftime('%H:%M:%S')}] Calling LoadLibraryW...")
try:
    h = k32.LoadLibraryW(DLL)
    err = k32.GetLastError() if not h else 0
    print(f"[{time.strftime('%H:%M:%S')}] LoadLibraryW returned HMODULE={h:#x} GetLastError={err}")
    if h:
        print(f"[+] a.dll loaded successfully at {h:#x}")
        print(f"[+] Waiting 15s for DLL_PROCESS_ATTACH decryption + pe-sieve scan to complete")
        time.sleep(15)
    else:
        print(f"[!] LoadLibraryW failed: {err:#x}")
except Exception as e:
    print(f"[!] LoadLibraryW raised: {e}")

print(f"\n[{time.strftime('%H:%M:%S')}] Waiting for pe-sieve to finish...")
t.join(timeout=180)
print(f"\n[+] Dumps in {OUT_DIR}")
try:
    for d in os.listdir(OUT_DIR):
        full = os.path.join(OUT_DIR, d)
        if os.path.isdir(full):
            print(f"  {d}/")
            for f in os.listdir(full):
                fp = os.path.join(full, f)
                sz = os.path.getsize(fp)
                print(f"    {f}  ({sz:,} bytes)")
except Exception as e:
    print(f"  (couldn't list: {e})")
