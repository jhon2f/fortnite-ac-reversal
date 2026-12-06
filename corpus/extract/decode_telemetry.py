#!/usr/bin/env python3
"""Decode datarouter telemetry POST bodies from tshark output."""
import subprocess
import json
import sys
from collections import Counter

PCAP = sys.argv[1] if len(sys.argv) > 1 else r"traces\EAC_Network_Trace.pcapng"
KEYLOG = sys.argv[2] if len(sys.argv) > 2 else r"C:\eac_capture\sslkeys.log"
TSHARK = r"C:\Program Files\Wireshark\tshark.exe"

cmd = [
    TSHARK, "-r", PCAP,
    "-o", f"tls.keylog_file:{KEYLOG}",
    "-Y", 'http.request.method == POST && http.host == "datarouter.ol.epicgames.com"',
    "-T", "fields", "-e", "frame.time", "-e", "http.file_data"
]

print("[*] Running tshark...", file=sys.stderr)
result = subprocess.run(cmd, capture_output=True, text=True, errors="replace")

event_names = Counter()
decoded_samples = []

for line in result.stdout.splitlines():
    parts = line.split("\t")
    if len(parts) != 2:
        continue
    ts, hexdata = parts
    if not hexdata:
        continue
    try:
        raw = bytes.fromhex(hexdata.replace(":", ""))
        obj = json.loads(raw.decode("utf-8", errors="replace"))
    except Exception:
        continue
    events = obj.get("Events", [])
    for ev in events:
        name = ev.get("EventName", "<unknown>")
        event_names[name] += 1
    if len(decoded_samples) < 3:
        decoded_samples.append({"time": ts, "event_count": len(events), "events": events[:5]})

print("=== EVENT NAMES ===")
for name, count in event_names.most_common(100):
    print(f"{count:6} {name}")

print("\n=== SAMPLES ===")
for s in decoded_samples:
    print(json.dumps(s, indent=2)[:2000])
    print("---")

with open(r"traces\EAC_Telemetry_Events.json", "w") as f:
    json.dump({"event_names": dict(event_names), "samples": decoded_samples}, f, indent=2)
print("[+] Wrote traces/EAC_Telemetry_Events.json")
