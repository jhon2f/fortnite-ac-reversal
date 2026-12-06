#!/usr/bin/env python3
"""Extract specific telemetry events from decoded datarouter traffic."""
import subprocess
import json
import sys

PCAP = sys.argv[1] if len(sys.argv) > 1 else r"traces\EAC_Network_Trace.pcapng"
KEYLOG = sys.argv[2] if len(sys.argv) > 2 else r"C:\eac_capture\sslkeys.log"
TSHARK = r"C:\Program Files\Wireshark\tshark.exe"

WANT = {
    "Core.PlayerKicked",
    "Launcher.HardwareInfo",
    "Launcher.MachineStats",
    "Launcher.PlatformInfo",
    "Core.DriverCacheInformation",
    "Core.SettingsSnapshotV2",
    "Matchmaking.ReadyUpBlocked",
    "Core.Disconnect",
    "Combat.ClientPlayerDeath",
    "Core.ClientPerformance",
}

cmd = [
    TSHARK, "-r", PCAP,
    "-o", f"tls.keylog_file:{KEYLOG}",
    "-Y", 'http.request.method == POST && http.host == "datarouter.ol.epicgames.com"',
    "-T", "fields", "-e", "frame.time", "-e", "http.file_data"
]

result = subprocess.run(cmd, capture_output=True, text=True, errors="replace")
found = []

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
    for ev in obj.get("Events", []):
        if ev.get("EventName") in WANT:
            found.append({"time": ts, "event": ev})

with open(r"traces\EAC_Key_Telemetry.json", "w") as f:
    json.dump(found, f, indent=2)

print(f"[+] Found {len(found)} key events -> traces/EAC_Key_Telemetry.json")
for item in found:
    print(f"\n--- {item['time']} {item['event']['EventName']} ---")
    print(json.dumps(item["event"], indent=2)[:3000])
