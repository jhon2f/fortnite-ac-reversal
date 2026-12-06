#!/usr/bin/env python3
"""Extract TLS SNI and HTTP hostnames from pcapng."""
import sys
from collections import Counter
from scapy.all import PcapReader, TCP, Raw

PCAP = sys.argv[1] if len(sys.argv) > 1 else r"traces\EAC_Network_Trace.pcapng"

sni = Counter()
http_hosts = Counter()
pkt_count = 0

def extract_sni(data: bytes):
    # TLS ClientHello: look for SNI extension (type 0x0000)
    if len(data) < 5 or data[0] != 0x16:  # TLS handshake
        return None
    # Search for server_name extension pattern
    idx = data.find(b"\x00\x00")  # extension type server_name
    while idx != -1 and idx + 9 < len(data):
        ext_len = int.from_bytes(data[idx+2:idx+4], "big")
        if ext_len > 0 and ext_len < 256 and idx + 4 + ext_len <= len(data):
            # server_name list length (2), type (1), name length (2)
            if idx + 9 <= len(data):
                name_type = data[idx+6]
                if name_type == 0:  # host_name
                    name_len = int.from_bytes(data[idx+7:idx+9], "big")
                    if 0 < name_len < 256 and idx + 9 + name_len <= len(data):
                        try:
                            return data[idx+9:idx+9+name_len].decode("ascii", errors="ignore")
                        except Exception:
                            pass
        idx = data.find(b"\x00\x00", idx + 1)
    return None

print(f"[*] Scanning {PCAP} for TLS SNI and HTTP hosts...")
with PcapReader(PCAP) as pr:
    for pkt in pr:
        pkt_count += 1
        if pkt_count % 100000 == 0:
            print(f"    packets: {pkt_count}", file=sys.stderr)
        if TCP not in pkt or Raw not in pkt:
            continue
        payload = bytes(pkt[Raw].load)
        if len(payload) < 10:
            continue

        # TLS SNI
        if payload[0] == 0x16:
            host = extract_sni(payload)
            if host:
                sni[host] += 1

        # HTTP Host header
        if payload.startswith((b"GET ", b"POST ", b"HEAD ", b"PUT ", b"CONNECT ")):
            for line in payload.split(b"\r\n"):
                if line.lower().startswith(b"host:"):
                    try:
                        http_hosts[line[5:].strip().decode("ascii", errors="ignore")] += 1
                    except Exception:
                        pass
                    break

print(f"[*] Total packets scanned: {pkt_count}")
print("\n=== TLS SNI hostnames ===")
for host, count in sni.most_common(50):
    print(f"{count:6} {host}")
print("\n=== HTTP Host headers ===")
for host, count in http_hosts.most_common(50):
    print(f"{count:6} {host}")
