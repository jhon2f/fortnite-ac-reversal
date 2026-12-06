#!/usr/bin/env python3
"""Parse pcapng for IP:port endpoints and EAC-related flows."""
import sys
import json
from collections import Counter
from scapy.all import PcapReader, IP, IPv6, TCP, UDP

PCAP = sys.argv[1] if len(sys.argv) > 1 else r"traces\EAC_Network_Trace.pcapng"
OUT  = sys.argv[2] if len(sys.argv) > 2 else r"traces\EAC_Network_Endpoints.json"

eac_keywords = [
    "easyanticheat", "eac", "epicgames", "epic", "fortnite",
    "battlebreakers", "unrealengine", "eos", "onlineservices",
    "aws", "amazon", "cloudfront", "akamai", "fastly",
    "doubleverify", "appsflyer", "singular", "adjust",
]

def is_eac_host(name: str) -> bool:
    n = name.lower()
    return any(k in n for k in eac_keywords)

flows = Counter()          # (proto, src_ip, src_port, dst_ip, dst_port)
local_ports = Counter()    # ip -> number of flows where ip is src with ephemeral port
remote_hits = Counter()    # ip -> packets seen as dst
pkt_count = 0
ip_count = 0

print(f"[*] Reading {PCAP} ...")
with PcapReader(PCAP) as pr:
    for pkt in pr:
        pkt_count += 1
        if pkt_count % 50000 == 0:
            print(f"    packets: {pkt_count}, flows: {len(flows)}", file=sys.stderr)

        ip = pkt.getlayer(IP) or pkt.getlayer(IPv6)
        if not ip:
            continue
        ip_count += 1
        src_ip = ip.src
        dst_ip = ip.dst

        if TCP in pkt:
            proto = "TCP"
            sport = pkt[TCP].sport
            dport = pkt[TCP].dport
        elif UDP in pkt:
            proto = "UDP"
            sport = pkt[UDP].sport
            dport = pkt[UDP].dport
        else:
            continue

        flow = (proto, src_ip, sport, dst_ip, dport)
        flows[flow] += 1

        # Heuristic: local host uses ephemeral src ports and receives inbound traffic.
        if sport > 1024:
            local_ports[src_ip] += 1
        if dport > 1024:
            remote_hits[dst_ip] += 1

# Decide local IP: the one that initiated the most ephemeral-port flows.
local_ip = local_ports.most_common(1)[0][0] if local_ports else None
print(f"[*] Detected local IP: {local_ip}")

# Build endpoint lists
out_eps = Counter()   # remote endpoints we connected to
in_eps = Counter()    # remote endpoints that connected to us
for (proto, src, sport, dst, dport), count in flows.items():
    if src == local_ip:
        out_eps[(proto, dst, dport)] += count
    elif dst == local_ip:
        in_eps[(proto, src, sport)] += count
    else:
        # Could not determine; treat as out by default
        out_eps[(proto, dst, dport)] += count

ep_list = []
for (proto, ip, port), count in out_eps.most_common(500):
    ep_list.append({
        "protocol": proto,
        "ip": ip,
        "port": port,
        "direction": "out",
        "packets": count,
    })
for (proto, ip, port), count in in_eps.most_common(100):
    ep_list.append({
        "protocol": proto,
        "ip": ip,
        "port": port,
        "direction": "in",
        "packets": count,
    })

flow_list = []
for (proto, src, sport, dst, dport), count in flows.most_common(200):
    flow_list.append({
        "protocol": proto,
        "src": f"{src}:{sport}",
        "dst": f"{dst}:{dport}",
        "packets": count,
    })

result = {
    "file": PCAP,
    "local_ip": local_ip,
    "total_packets": pkt_count,
    "ip_packets": ip_count,
    "unique_flows": len(flows),
    "top_outbound": [{"protocol": p, "ip": i, "port": po, "packets": c}
                     for (p, i, po), c in out_eps.most_common(100)],
    "top_inbound": [{"protocol": p, "ip": i, "port": po, "packets": c}
                    for (p, i, po), c in in_eps.most_common(50)],
    "top_flows": flow_list,
}

with open(OUT, "w") as f:
    json.dump(result, f, indent=2)

print(f"[+] Wrote {OUT}")
