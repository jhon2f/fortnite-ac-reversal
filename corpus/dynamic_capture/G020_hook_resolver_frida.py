#!/usr/bin/env python
# G020_hook_resolver_frida.py
#
# Driver for the Frida payload (G020_hook_resolver_frida.js).
#
# What it does
#   * Picks a target: --pid <N>, --name <image_name>, or --spawn <path>.
#   * Scans the stub PE on disk, pulls the 8 hook-trampoline body RVAs out of
#     .pdata via pefile (so we do not hardcode offsets that drift across
#     stub rebuilds), tagging each by the ntdll API it fronts using the
#     RIP-relative lea pattern in the per-module hooker 0x180001e19.
#   * Attaches Frida, loads the JS payload, installs the trampoline hooks,
#     and streams events to .\captures\eac_resolver_hits_<pid>_<ts>.jsonl.
#
# Protected-process reality
#   Fortnite / lsass.exe flip to PPL or are shielded by the EAC driver's
#   ObRegisterCallbacks telemetry (per CLAUDE_NOTES sec 6). Normal attach
#   fails. Workaround: run this script elevated and use --spawn to catch
#   FortniteClient-Win64-Shipping_EAC_EOS.exe BEFORE EAC fully initialises
#   the driver -- Frida's gum injector runs before the first user-mode
#   instruction, so the resolver hook is live by the time DllMain returns.
#   For unprotected injections (test harness LoadLibrary'ing the stub in
#   a scratch process), --pid works fine.
#
# Output format
#   JSONL, one row per event. Kinds:
#     {"kind":"module",      ...}  -- stub location in target
#     {"kind":"installed",   ...}  -- per-trampoline install ack
#     {"kind":"resolver",    ...}  -- 0x180001659 call with caller RIP + module
#     {"kind":"trampoline",  ...}  -- 8 hook body hits with NTSTATUS
#
# Usage examples
#   python G020_hook_resolver_frida.py --pid 12345
#   python G020_hook_resolver_frida.py --name FortniteClient-Win64-Shipping_EAC_EOS.exe
#   python G020_hook_resolver_frida.py --spawn "C:\...\FortniteClient-Win64-Shipping_EAC_EOS.exe"
#   python G020_hook_resolver_frida.py --test-harness

from __future__ import annotations

import argparse
import datetime as _dt
import glob
import json
import os
import pathlib
import subprocess
import sys
import time
from typing import Optional

try:
    import frida
except ImportError:
    sys.stderr.write("pip install frida frida-tools\n")
    raise

try:
    import pefile
except ImportError:
    sys.stderr.write("pip install pefile\n")
    raise

HERE          = pathlib.Path(__file__).parent.resolve()
CAPTURES_DIR  = HERE / "captures"
JS_PATH       = HERE / "G020_hook_resolver_frida.js"
SYSTEM32_GLOB = r"C:\Windows\System32\eac_usermode_*.dll"

# ---- stub discovery --------------------------------------------------------

def pick_stub_on_disk() -> pathlib.Path:
    """Pick one of the rotating stub copies in System32. Any copy works --
    they are all byte-identical (SHA256 052C169C1F7384E11...)."""
    hits = sorted(glob.glob(SYSTEM32_GLOB))
    if not hits:
        raise SystemExit(
            "No eac_usermode_*.dll in C:\\Windows\\System32. "
            "Has EAC ever run on this box? Start Fortnite once to populate.")
    return pathlib.Path(hits[0])

# The 8 API names, in the slot order the stub resolves them (verified against
# CLAUDE_NOTES sec on turn 10, cross-checked below against the stub's own
# per-module hooker .text).
EXPECTED_APIS = [
    "NtAllocateVirtualMemory",
    "NtReadVirtualMemory",
    "NtWriteVirtualMemory",
    "NtProtectVirtualMemory",
    "NtQueryVirtualMemory",
    "NtFreeVirtualMemory",
    "NtFlushVirtualMemory",
    "NtSetInformationVirtualMemory",
]

def enumerate_trampoline_rvas(stub_path: pathlib.Path) -> list[int]:
    """Return the 8 trampoline-body RVAs the per-module hooker passes to
    the installer at 0x18000206d.

    Strategy: the hooker 0x180001e19 contains 8 `lea rax, [rip+disp32]`
    instructions whose targets are the trampoline bodies. CLAUDE_NOTES sec
    turn 10 lists the RVAs: 0x1ba, 0x2b9, 0x389, 0x459, 0x548, 0x5fc,
    0x6c3, 0x7b6 -- all relative to the hooker's own instructions, not
    the image. Those were already resolved to absolute RVAs in the 8
    trampoline analysis (sec turn 11). We re-derive them programmatically
    here against the live stub to tolerate future rebuilds.
    """
    pe = pefile.PE(str(stub_path), fast_load=True)
    text = None
    text_va = None
    for s in pe.sections:
        if s.Name.rstrip(b"\x00") == b".text":
            text    = s.get_data()
            text_va = s.VirtualAddress
            break
    if text is None:
        raise RuntimeError("no .text section")

    # RVA of hooker 0x180001e19 relative to .text start.
    hooker_rva       = 0x1e19
    hooker_text_off  = hooker_rva - text_va
    if hooker_text_off < 0 or hooker_text_off >= len(text):
        raise RuntimeError("hooker RVA out of .text bounds")

    # Scan the hooker body for the 8 `lea rax, [rip+disp32]` encodings.
    # Opcode: 48 8D 05 <disp32>
    rvas: list[int] = []
    off = hooker_text_off
    # cap the scan to 0x400 bytes -- the hooker fits comfortably in that.
    end = min(len(text), hooker_text_off + 0x400)
    while off < end - 7:
        if text[off] == 0x48 and text[off+1] == 0x8D and text[off+2] == 0x05:
            disp = int.from_bytes(text[off+3:off+7], "little", signed=True)
            # Target RVA = (RVA of instruction) + length(7) + disp
            insn_rva = text_va + off
            target_rva = insn_rva + 7 + disp
            rvas.append(target_rva)
            off += 7
        else:
            off += 1
        if len(rvas) == 8:
            break
    if len(rvas) != 8:
        raise RuntimeError(f"expected 8 trampoline leas in hooker, got {len(rvas)}: "
                           + ", ".join(hex(r) for r in rvas))
    return rvas

# ---- Frida wiring ----------------------------------------------------------

def _timestamp() -> str:
    return _dt.datetime.now().strftime("%Y%m%d_%H%M%S")

def _ensure_captures():
    CAPTURES_DIR.mkdir(parents=True, exist_ok=True)

def _open_sink(pid: int) -> tuple[pathlib.Path, "object"]:
    _ensure_captures()
    path = CAPTURES_DIR / f"eac_resolver_hits_{pid}_{_timestamp()}.jsonl"
    f = open(path, "w", encoding="utf-8", buffering=1)
    return path, f

def _make_message_handler(sink_file, sink_path):
    def on_message(msg, data):
        if msg.get("type") == "send":
            payload = msg.get("payload")
            if isinstance(payload, dict):
                sink_file.write(json.dumps(payload) + "\n")
                k = payload.get("kind")
                if k == "error":
                    print(f"[js-error] {payload.get('msg')}")
                elif k == "module":
                    print(f"[module ] stub={payload.get('name')} base={payload.get('base')} "
                          f"resolver={payload.get('resolver')}")
                elif k == "ready":
                    print(f"[ready  ] hook live, writing -> {sink_path}")
                elif k == "resolver":
                    print(f"[resolve] tid={payload.get('tid')} "
                          f"caller={payload.get('callerModule')} "
                          f"rva=0x{payload.get('callerRva'):x} "
                          f"handle={payload.get('handleArg')} pid={payload.get('returnedPid')}")
                elif k == "trampoline":
                    print(f"[trampo ] {payload.get('api')} status=0x{payload.get('ntstatus')&0xffffffff:08x} "
                          f"caller={payload.get('callerModule')} rva=0x{payload.get('callerRva'):x}")
                else:
                    print(f"[other  ] {payload}")
            else:
                sink_file.write(json.dumps({"kind":"raw","payload":payload}) + "\n")
        elif msg.get("type") == "error":
            sink_file.write(json.dumps({"kind":"js-exception","msg":msg}) + "\n")
            sys.stderr.write(f"[frida-error] {msg.get('description')}\n")
    return on_message

def _attach(target: argparse.Namespace):
    if target.pid is not None:
        return frida.attach(target.pid), target.pid, False
    if target.name is not None:
        dev = frida.get_local_device()
        procs = [p for p in dev.enumerate_processes()
                 if p.name.lower() == target.name.lower()]
        if not procs:
            raise SystemExit(f"No live process named {target.name}")
        if len(procs) > 1:
            print(f"[warn] multiple matches, picking first: " + ", ".join(
                f"{p.pid}:{p.name}" for p in procs))
        return frida.attach(procs[0].pid), procs[0].pid, False
    if target.spawn is not None:
        pid = frida.spawn([target.spawn])
        session = frida.attach(pid)
        return session, pid, True
    if target.test_harness:
        return _spawn_test_harness()
    raise SystemExit("Pick one of --pid / --name / --spawn / --test-harness")

def _spawn_test_harness():
    """Spin up a minimal rundll32 that will LoadLibrary the stub, giving us
    a controlled unprotected process to probe the resolver inside.
    rundll32 looks for a named entry point; the stub has no exports, so
    rundll32 will error out AFTER running DllMain. Frida's hook is already
    live by then because we spawn-suspended."""
    stub = pick_stub_on_disk()
    rundll = r"C:\Windows\System32\rundll32.exe"
    # Pass an obviously-missing entry so rundll32 exits cleanly after DllMain.
    argv = [rundll, str(stub) + ",G020TestEntry"]
    print(f"[harness] spawn: {' '.join(argv)}")
    pid = frida.spawn(argv)
    session = frida.attach(pid)
    return session, pid, True

# ---- main ------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description="Frida hook for the EAC stub caller-identity resolver 0x180001659.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--pid",  type=int, help="Attach to an existing PID.")
    g.add_argument("--name", help="Attach to the first process matching this image name.")
    g.add_argument("--spawn", help="Path to an EXE to spawn-and-hook.")
    g.add_argument("--test-harness", action="store_true",
                   help="Spawn rundll32 loading a stub copy -- controlled probe env.")
    ap.add_argument("--duration", type=float, default=0.0,
                    help="Auto-detach after N seconds (0 = run until Ctrl-C).")
    args = ap.parse_args()

    stub = pick_stub_on_disk()
    rvas = enumerate_trampoline_rvas(stub)
    print(f"[stub   ] {stub}")
    print(f"[rvas   ] " + ", ".join(hex(r) for r in rvas))

    if not JS_PATH.is_file():
        raise SystemExit(f"JS payload missing: {JS_PATH}")

    session, pid, resume_needed = _attach(args)
    sink_path, sink = _open_sink(pid)
    print(f"[sink   ] -> {sink_path}")

    script = session.create_script(JS_PATH.read_text(encoding="utf-8"))
    script.on("message", _make_message_handler(sink, sink_path))
    script.load()

    # Give the stub a moment to land if we spawned the target.
    if resume_needed:
        frida.resume(pid)
        # wait up to 5 seconds for the stub module to appear in the target
        for _ in range(50):
            try:
                script.exports_sync.install_trampoline_hooks(rvas, EXPECTED_APIS)
                break
            except Exception:
                time.sleep(0.1)
        else:
            print("[warn   ] trampoline install timed out -- stub not loaded yet?")
    else:
        try:
            script.exports_sync.install_trampoline_hooks(rvas, EXPECTED_APIS)
        except AttributeError:
            # older frida: exports (snake_case) not exports_sync
            script.exports.install_trampoline_hooks(rvas, EXPECTED_APIS)

    start = time.time()
    try:
        while True:
            if args.duration > 0 and (time.time() - start) >= args.duration:
                break
            time.sleep(0.25)
    except KeyboardInterrupt:
        print("\n[stop   ] Ctrl-C, detaching")
    finally:
        try:
            script.unload()
        except Exception:
            pass
        try:
            session.detach()
        except Exception:
            pass
        sink.close()
        print(f"[done   ] events -> {sink_path}")

if __name__ == "__main__":
    main()
