#!/usr/bin/env python3
"""
G021_parse_stub_rotation.py

Parses the tracerpt-decoded XML dump of a Microsoft-Windows-Kernel-File
ETW capture, isolates file-create / file-delete events touching paths
that match 'eac_usermode_*.dll', and produces:

  * per-filename timeline with creator/deleter PIDs resolved to image names
  * inter-birth interval stats (min / max / mean / median / stdev)
  * pre / post directory snapshot diff
  * create-disposition tallies (OPEN vs CREATE vs OPEN_IF ...)

Pure stdlib. Uses streaming ElementTree so multi-GB XMLs don't OOM.

Inputs
  --xml   path to tracerpt-decoded XML
  --pre   PS-emitted JSON of pre-capture stub snapshot
  --post  PS-emitted JSON of post-capture stub snapshot
  --pmap  PS-emitted CSV mapping pid -> image path at Start time
  --json  destination for machine-readable report
  --txt   destination for human-readable report

Design notes
  * Microsoft-Windows-Kernel-File event IDs we consume:
      11  NameDelete      (file name torn down)
      12  Create          (file handle create or open; carries FileName)
      26  SetDelete       (SetDispositionInformationFile delete flag)
      30  DeletePath      (NtDeleteFile + SetDelete commit; carries FilePath)
  * CreateOptions field packs CreateDisposition in bits 24..27:
      0 SUPERSEDE  1 OPEN  2 CREATE  3 OPEN_IF
      4 OVERWRITE  5 OVERWRITE_IF
  * We treat the earliest Create event (any disposition) for a filename
    that was never seen before this capture as the 'birth' for cadence.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree as ET

STUB_RE = re.compile(r'eac_usermode_[0-9A-Za-z]+\.dll', re.IGNORECASE)

EVENT_CREATE      = 12
EVENT_NAME_DELETE = 11
EVENT_SET_DELETE  = 26
EVENT_DELETE_PATH = 30

EVENTS_WE_WANT = {EVENT_CREATE, EVENT_NAME_DELETE, EVENT_SET_DELETE,
                  EVENT_DELETE_PATH}

NS = 'http://schemas.microsoft.com/win/2004/08/events/event'
NS_PREFIX = '{' + NS + '}'

DISPOSITION_NAME = {
    0: 'SUPERSEDE', 1: 'OPEN', 2: 'CREATE', 3: 'OPEN_IF',
    4: 'OVERWRITE', 5: 'OVERWRITE_IF',
}


def parse_time(s: str) -> datetime | None:
    if not s:
        return None
    # tracerpt sometimes emits '...Z', sometimes '+00:00'; normalise.
    try:
        if s.endswith('Z'):
            s = s[:-1] + '+00:00'
        return datetime.fromisoformat(s).astimezone(timezone.utc)
    except Exception:
        return None


def stream_events(xml_path: Path):
    """Yield one <Event> element at a time, clearing after each."""
    for _, elem in ET.iterparse(str(xml_path), events=('end',)):
        if elem.tag == NS_PREFIX + 'Event':
            yield elem
            elem.clear()


def extract_data(elem) -> dict:
    out = {}
    for data in elem.iter(NS_PREFIX + 'Data'):
        name = data.attrib.get('Name', '')
        out[name] = data.text or ''
    return out


def extract_sys(elem) -> dict:
    out = {}
    sysn = elem.find(NS_PREFIX + 'System')
    if sysn is None:
        return out
    eid = sysn.find(NS_PREFIX + 'EventID')
    if eid is not None and eid.text:
        try:
            out['EventID'] = int(eid.text)
        except ValueError:
            out['EventID'] = 0
    tc = sysn.find(NS_PREFIX + 'TimeCreated')
    if tc is not None:
        out['SystemTime'] = tc.attrib.get('SystemTime')
    ex = sysn.find(NS_PREFIX + 'Execution')
    if ex is not None:
        try:
            out['ProcessID'] = int(ex.attrib.get('ProcessID', '0') or '0')
        except ValueError:
            out['ProcessID'] = 0
        try:
            out['ThreadID'] = int(ex.attrib.get('ThreadID', '0') or '0')
        except ValueError:
            out['ThreadID'] = 0
    return out


def load_snapshot(path: Path) -> list[dict]:
    if not path.exists():
        return []
    raw = path.read_text(encoding='utf-8-sig').strip()
    if not raw:
        return []
    doc = json.loads(raw)
    if isinstance(doc, dict):
        return [doc]
    if isinstance(doc, list):
        return doc
    return []


def load_pmap(path: Path) -> dict[int, dict]:
    pmap: dict[int, dict] = {}
    if not path.exists():
        return pmap
    with path.open('r', encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                pid = int(row.get('ProcessId', '') or '0')
            except ValueError:
                continue
            pmap[pid] = {
                'Name':           row.get('Name', ''),
                'ExecutablePath': row.get('ExecutablePath', ''),
                'CommandLine':    row.get('CommandLine', ''),
            }
    return pmap


def live_tasklist() -> dict[int, str]:
    """Best-effort: current tasklist so we can resolve PIDs still alive."""
    out: dict[int, str] = {}
    try:
        r = subprocess.run(
            ['tasklist', '/FO', 'CSV', '/NH'],
            capture_output=True, text=True, timeout=30, check=False,
        )
    except Exception:
        return out
    for line in r.stdout.splitlines():
        parts = [p.strip().strip('"') for p in line.split('","')]
        if len(parts) < 2:
            continue
        name = parts[0].lstrip('"')
        try:
            pid = int(parts[1])
        except ValueError:
            continue
        out[pid] = name
    return out


def resolve_pid(pid: int, pmap: dict, live: dict) -> str:
    if pid in pmap and pmap[pid].get('Name'):
        return pmap[pid]['Name']
    if pid in live:
        return live[pid]
    return '?'


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--xml',  required=True, type=Path)
    ap.add_argument('--pre',  required=True, type=Path)
    ap.add_argument('--post', required=True, type=Path)
    ap.add_argument('--pmap', required=True, type=Path)
    ap.add_argument('--json', required=True, type=Path)
    ap.add_argument('--txt',  required=True, type=Path)
    args = ap.parse_args()

    if not args.xml.exists():
        print(f'[!] XML not found: {args.xml}', file=sys.stderr)
        return 2

    pre  = load_snapshot(args.pre)
    post = load_snapshot(args.post)
    pmap = load_pmap(args.pmap)
    live = live_tasklist()

    pre_names  = {s.get('Name', '') for s in pre  if s.get('Name')}
    post_names = {s.get('Name', '') for s in post if s.get('Name')}

    # per_file: name -> aggregated record
    per_file: dict[str, dict] = {}

    def touch(name: str, ts: datetime) -> dict:
        rec = per_file.setdefault(name, {
            'first_seen':    ts,
            'last_seen':     ts,
            'create_count':  0,
            'delete_count':  0,
            'creators':      {},      # pid -> hit count
            'deleters':      {},
            'dispositions':  {},      # disp name -> count
            'first_create':  None,
            'first_delete':  None,
        })
        if ts < rec['first_seen']:
            rec['first_seen'] = ts
        if ts > rec['last_seen']:
            rec['last_seen'] = ts
        return rec

    event_total = 0
    events_matched = 0

    for ev in stream_events(args.xml):
        event_total += 1
        sys_d = extract_sys(ev)
        eid = sys_d.get('EventID', 0)
        if eid not in EVENTS_WE_WANT:
            continue

        data = extract_data(ev)
        path = data.get('FileName') or data.get('FilePath') or ''
        if not path or not STUB_RE.search(path):
            continue

        events_matched += 1
        ts  = parse_time(sys_d.get('SystemTime', '') or '') \
              or datetime.now(timezone.utc)
        pid = sys_d.get('ProcessID', 0)
        name = path.rsplit('\\', 1)[-1]
        rec = touch(name, ts)

        if eid == EVENT_CREATE:
            rec['create_count'] += 1
            rec['creators'][pid] = rec['creators'].get(pid, 0) + 1
            if rec['first_create'] is None or ts < rec['first_create']:
                rec['first_create'] = ts
            try:
                copt = int(data.get('CreateOptions', '0') or '0')
            except ValueError:
                copt = 0
            disp_val = (copt >> 24) & 0xFF
            disp_name = DISPOSITION_NAME.get(disp_val, f'DISP_{disp_val}')
            rec['dispositions'][disp_name] = \
                rec['dispositions'].get(disp_name, 0) + 1
        else:
            # NameDelete / SetDelete / DeletePath all count as 'delete-side'
            rec['delete_count'] += 1
            rec['deleters'][pid] = rec['deleters'].get(pid, 0) + 1
            if rec['first_delete'] is None or ts < rec['first_delete']:
                rec['first_delete'] = ts

    # --- cadence over 'births' ---
    # A 'birth' = earliest Create event for a filename that was NOT present
    # in the pre-snapshot. That's the clean definition; a name that existed
    # before the capture and got re-opened mid-run isn't a rotation event.
    births = []
    for name, rec in per_file.items():
        if rec['first_create'] is None:
            continue
        if name in pre_names:
            continue   # already existed when capture started, not a birth
        births.append((rec['first_create'], name))
    births.sort()

    intervals = [
        (births[i][0] - births[i - 1][0]).total_seconds()
        for i in range(1, len(births))
    ]

    cadence = {
        'total_events_in_xml':     event_total,
        'events_matched_stub':     events_matched,
        'unique_names_seen':       len(per_file),
        'births_during_capture':   len(births),
        'total_create_events':     sum(r['create_count'] for r in per_file.values()),
        'total_delete_events':     sum(r['delete_count'] for r in per_file.values()),
        'birth_interval_seconds': {
            'count':  len(intervals),
            'min':    min(intervals)          if intervals else None,
            'max':    max(intervals)          if intervals else None,
            'mean':   statistics.mean(intervals)   if intervals else None,
            'median': statistics.median(intervals) if intervals else None,
            'stdev':  statistics.stdev(intervals)  if len(intervals) > 1 else None,
        },
    }

    # --- serialise per-file (ISO timestamps + pid->name labels) ---
    def label_pid(p: int) -> str:
        return f'{p} ({resolve_pid(p, pmap, live)})'

    per_file_out = {}
    for name, rec in per_file.items():
        per_file_out[name] = {
            'first_seen':    rec['first_seen'].isoformat(),
            'last_seen':     rec['last_seen'].isoformat(),
            'first_create':  rec['first_create'].isoformat() if rec['first_create'] else None,
            'first_delete':  rec['first_delete'].isoformat() if rec['first_delete'] else None,
            'create_count':  rec['create_count'],
            'delete_count':  rec['delete_count'],
            'creators':      {label_pid(p): c for p, c in rec['creators'].items()},
            'deleters':      {label_pid(p): c for p, c in rec['deleters'].items()},
            'dispositions':  rec['dispositions'],
            'was_pre':       name in pre_names,
            'is_post':       name in post_names,
        }

    diff = {
        'vanished_during_capture': sorted(pre_names - post_names),
        'born_during_capture':     sorted(post_names - pre_names),
        'survived_both':           sorted(pre_names & post_names),
    }

    # Sha256 content-identity check on pre / post
    def hash_map(snap):
        m = {}
        for s in snap:
            n = s.get('Name', '')
            h = s.get('Sha256', '')
            if n and h:
                m[n] = h
        return m
    pre_hash  = hash_map(pre)
    post_hash = hash_map(post)
    all_hashes = sorted(set(pre_hash.values()) | set(post_hash.values()))

    report = {
        'generated_utc':         datetime.now(timezone.utc).isoformat(),
        'xml_input':             str(args.xml),
        'pre_snapshot_count':    len(pre),
        'post_snapshot_count':   len(post),
        'cadence':               cadence,
        'diff':                  diff,
        'content_hashes_seen':   all_hashes,
        'content_rotation':      len(all_hashes) > 1,
        'per_file':              per_file_out,
    }

    args.json.write_text(
        json.dumps(report, indent=2, default=str),
        encoding='utf-8',
    )

    # --- text summary ---
    lines = []
    lines.append('=== G021 STUB-ROTATION CADENCE REPORT ===')
    lines.append(f'XML input          : {args.xml}')
    lines.append(f'Generated          : {report["generated_utc"]}')
    lines.append('')
    lines.append(f'Pre-snapshot files : {len(pre)}  ({", ".join(sorted(pre_names)) or "-"})')
    lines.append(f'Post-snapshot files: {len(post)}  ({", ".join(sorted(post_names)) or "-"})')
    lines.append(f'Vanished           : {len(diff["vanished_during_capture"])}  {diff["vanished_during_capture"]}')
    lines.append(f'Born               : {len(diff["born_during_capture"])}  {diff["born_during_capture"]}')
    lines.append(f'Survived both ends : {len(diff["survived_both"])}')
    lines.append('')
    lines.append(f'Distinct content SHA256 across pre+post: {len(all_hashes)}')
    for h in all_hashes:
        lines.append(f'  {h}')
    lines.append(f'Content rotation   : {"YES" if report["content_rotation"] else "NO (filename-only churn)"}')
    lines.append('')
    lines.append(f'Total events in XML       : {cadence["total_events_in_xml"]}')
    lines.append(f'Events matching stub path : {cadence["events_matched_stub"]}')
    lines.append(f'Unique stub names observed: {cadence["unique_names_seen"]}')
    lines.append(f'Births during capture     : {cadence["births_during_capture"]}')
    lines.append(f'Total create events       : {cadence["total_create_events"]}')
    lines.append(f'Total delete events       : {cadence["total_delete_events"]}')
    lines.append('')
    bi = cadence['birth_interval_seconds']
    lines.append('Inter-birth interval (seconds):')
    lines.append(f'  count = {bi["count"]}')
    lines.append(f'  min   = {bi["min"]}')
    lines.append(f'  max   = {bi["max"]}')
    lines.append(f'  mean  = {bi["mean"]}')
    lines.append(f'  median= {bi["median"]}')
    lines.append(f'  stdev = {bi["stdev"]}')
    lines.append('')
    lines.append('Per-filename timeline:')
    # Sort by first_seen so the operator reads the rotation in order.
    sorted_names = sorted(per_file_out.items(), key=lambda kv: kv[1]['first_seen'])
    for name, rec in sorted_names:
        flag = []
        if rec['was_pre']:  flag.append('was_pre')
        if rec['is_post']:  flag.append('is_post')
        flag_s = ' [' + ','.join(flag) + ']' if flag else ''
        lines.append(f'  {name}{flag_s}')
        lines.append(f'    first_seen    = {rec["first_seen"]}')
        lines.append(f'    last_seen     = {rec["last_seen"]}')
        lines.append(f'    first_create  = {rec["first_create"]}')
        lines.append(f'    first_delete  = {rec["first_delete"]}')
        lines.append(f'    create_count  = {rec["create_count"]}  '
                     f'delete_count = {rec["delete_count"]}')
        if rec['creators']:
            lines.append(f'    creators      = {rec["creators"]}')
        if rec['deleters']:
            lines.append(f'    deleters      = {rec["deleters"]}')
        if rec['dispositions']:
            lines.append(f'    dispositions  = {rec["dispositions"]}')

    args.txt.write_text('\n'.join(lines), encoding='utf-8')

    print(f'[+] wrote {args.json}')
    print(f'[+] wrote {args.txt}')
    print(f'[+] matched {events_matched} stub events out of {event_total} total')
    return 0


if __name__ == '__main__':
    sys.exit(main())
