#!/usr/bin/env python3
# G017_capture.py
# Controller for G017_eossdk_anticheat_trace.js.
# Attaches to a running FortniteClient-Win64-Shipping.exe (or EAC_EOS variant),
# injects the Frida agent, and sinks every captured onEnter message to a
# JSON-Lines file under this directory.
#
# Usage:
#   python G017_capture.py
#       # attach to the first matching Fortnite process and write
#       # G017_capture_<yyyymmdd_HHMMSS>.jsonl in CWD.
#   python G017_capture.py --pid 12345
#   python G017_capture.py --process FortniteClient-Win64-Shipping.exe
#   python G017_capture.py --out my_run.jsonl
#
# Requires: Python 3.9+, frida (see G017_README.md for install).
# Writes ONLY under the script's directory. No network.

import argparse
import json
import os
import signal
import sys
import time
from datetime import datetime

try:
    import frida
except ImportError:
    print("[G017] frida not installed. See G017_README.md.", file=sys.stderr)
    sys.exit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
AGENT_PATH = os.path.join(HERE, "G017_eossdk_anticheat_trace.js")

# Fortnite spawns a child when EAC/EOS launcher mode is used; the launcher
# process itself is NOT the game. Accept either name, prefer the EAC_EOS
# child if both are alive (that's the one loading EOSSDK).
CANDIDATES_PRIORITY = [
    "FortniteClient-Win64-Shipping_EAC_EOS.exe",
    "FortniteClient-Win64-Shipping.exe",
    "FortniteLauncher.exe",
]


def pick_target(explicit_pid, explicit_name):
    dev = frida.get_local_device()
    procs = dev.enumerate_processes()
    if explicit_pid is not None:
        for p in procs:
            if p.pid == explicit_pid:
                return p
        raise SystemExit(f"[G017] pid {explicit_pid} not running")
    if explicit_name:
        match = [p for p in procs if p.name.lower() == explicit_name.lower()]
        if not match:
            raise SystemExit(f"[G017] no running process named {explicit_name!r}")
        return match[0]
    # Priority search
    by_name = {}
    for p in procs:
        by_name.setdefault(p.name, []).append(p)
    for name in CANDIDATES_PRIORITY:
        if name in by_name:
            return by_name[name][0]
    raise SystemExit(
        "[G017] No Fortnite process found. Launch the game, wait until past "
        "the EAC splash, then re-run this script. Expected process names: "
        + ", ".join(CANDIDATES_PRIORITY)
    )


def main():
    ap = argparse.ArgumentParser(description="EOSSDK EOS_AntiCheat_* trace (G017)")
    ap.add_argument("--pid", type=int, default=None, help="Explicit target pid")
    ap.add_argument("--process", default=None, help="Explicit target process name")
    ap.add_argument("--out", default=None, help="Output .jsonl path (default: ./G017_capture_<ts>.jsonl)")
    ap.add_argument("--quiet", action="store_true", help="Suppress per-call stdout")
    args = ap.parse_args()

    if not os.path.isfile(AGENT_PATH):
        raise SystemExit(f"[G017] agent script missing: {AGENT_PATH}")
    with open(AGENT_PATH, "r", encoding="utf-8") as f:
        agent_src = f.read()

    target = pick_target(args.pid, args.process)
    print(f"[G017] attaching to pid={target.pid} name={target.name!r}")

    if args.out:
        out_path = args.out
        if not os.path.isabs(out_path):
            out_path = os.path.join(HERE, out_path)
    else:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        out_path = os.path.join(HERE, f"G017_capture_{ts}.jsonl")

    # Containment: refuse to write outside dynamic_capture\.
    if os.path.commonpath([os.path.abspath(out_path), HERE]) != HERE:
        raise SystemExit(f"[G017] output path escapes dynamic_capture: {out_path}")

    print(f"[G017] output -> {out_path}")

    session = frida.attach(target.pid)
    script = session.create_script(agent_src)

    out_fh = open(out_path, "a", buffering=1, encoding="utf-8")
    counters = {"call": 0, "enum": 0, "ready": 0, "fatal": 0, "hook_fail": 0, "other": 0}
    seen_apis = set()

    def on_message(message, data):
        if message["type"] == "error":
            print(f"[G017][agent-error] {message.get('description')}", file=sys.stderr)
            out_fh.write(json.dumps({"evt": "agent_error", "message": message}) + "\n")
            return
        if message["type"] != "send":
            return
        payload = message.get("payload") or {}
        evt = payload.get("evt", "other")
        counters[evt] = counters.get(evt, 0) + 1
        out_fh.write(json.dumps(payload, separators=(",", ":")) + "\n")
        if evt == "enum":
            print(f"[G017] agent enumerated {payload.get('targets_total')} targets "
                  f"in {payload.get('module')}")
        elif evt == "ready":
            print(f"[G017] hooks live: {payload.get('hooks_installed')}")
        elif evt == "fatal":
            print(f"[G017][fatal] {payload.get('msg')}", file=sys.stderr)
        elif evt == "hook_fail":
            print(f"[G017][hook-fail] {payload.get('api')}: {payload.get('err')}",
                  file=sys.stderr)
        elif evt == "call" and not args.quiet:
            api = payload.get("api", "?")
            if api not in seen_apis:
                seen_apis.add(api)
                print(f"[G017] first-call: {api}  (tid={payload.get('tid')})")

    script.on("message", on_message)
    script.load()

    stop = {"val": False}

    def handle_sigint(signum, frame):
        stop["val"] = True

    signal.signal(signal.SIGINT, handle_sigint)
    try:
        signal.signal(signal.SIGBREAK, handle_sigint)  # Windows Ctrl+Break
    except (AttributeError, ValueError):
        pass

    print("[G017] capturing. Press Ctrl+C to stop.")
    try:
        while not stop["val"]:
            time.sleep(0.5)
    finally:
        try:
            script.unload()
        except Exception:
            pass
        try:
            session.detach()
        except Exception:
            pass
        out_fh.flush()
        out_fh.close()
        print(f"[G017] detached. counters={counters}")
        print(f"[G017] distinct APIs seen: {len(seen_apis)}")
        print(f"[G017] output -> {out_path}")


if __name__ == "__main__":
    main()
