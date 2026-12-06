#!/usr/bin/env python3
# G006_postprocess.py
# Post-process the two tracerpt XML files produced by G006_capture_etw.ps1
# (kernel_file.xml + kernel_proc.xml) and emit a ranked candidate report
# identifying which PE module(s) the driver IOCTL 0x22E047 PE-walker
# (EasyAntiCheat_EOS+0xCC729) most likely parses.
#
# Scoring heuristic:
#   + 3 : PE image loaded by a process whose image name matches an EAC hint
#         (EasyAntiCheat_EOS.exe, EACService, eac_*, etc.)
#   + 2 : PE file created/opened (Kernel-File event 12/36) by that same proc
#   + 1 : PE image loaded by a "client" process (one that itself loaded
#         eac_usermode_*.dll or EasyAntiCheat_EOS.dll) - that's the game
#   - 2 : path is under %SystemRoot%\(System32|SysWOW64|WinSxS)\ and is NOT
#         a known EAC artifact (OS modules get downranked but not dropped)
#
# Output:
#   <capture-dir>/ranked_candidates.md
#   <capture-dir>/events_summary.json
#
# Writes only under <capture-dir>. No network, no uploads.
#
# Python 3.8+; stdlib only.

import argparse
import datetime
import json
import os
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

NS = 'http://schemas.microsoft.com/win/2004/08/events/event'
NSMAP = {'e': NS}

PE_EXTS = {'.dll', '.exe', '.sys', '.cpl', '.ocx', '.ax', '.efi', '.scr',
           '.drv', '.mui'}

EAC_PROC_HINTS = (
    'easyanticheat', 'eac_', 'eacservice', 'anticheatlauncher',
    'eac_usermode', 'eac_eos', 'easyanti',
)

CLIENT_LOAD_HINTS = (
    'eac_usermode_', 'easyanticheat_eos.dll', 'easyanticheat_eos.sys',
    'easyanticheat_x64', 'anticheatbase',
)

OS_PATH_PENALTY_RE = re.compile(
    r'(?:\\device\\harddiskvolume\d+)?\\windows\\(?:system32|syswow64|winsxs)\\',
    re.IGNORECASE
)


def _clear(elem):
    elem.clear()


def iter_events(xml_path):
    """Stream-parse an EventRecord XML file with memory held constant."""
    if not os.path.isfile(xml_path):
        return
    try:
        for _, elem in ET.iterparse(xml_path, events=('end',)):
            tag = elem.tag.split('}', 1)[-1]
            if tag == 'Event':
                yield elem
                _clear(elem)
    except ET.ParseError as ex:
        print(f'[G006.post][warn] XML parse error in {xml_path}: {ex}',
              file=sys.stderr)


def _find(elem, local):
    """Find a first-level child by local name, namespace-agnostic."""
    hit = elem.find(f'e:{local}', NSMAP)
    if hit is not None:
        return hit
    for child in elem:
        if child.tag.split('}', 1)[-1] == local:
            return child
    return None


def event_sys(elem):
    return _find(elem, 'System')


def event_id(sysn):
    if sysn is None:
        return None
    eid = _find(sysn, 'EventID')
    if eid is None or not eid.text:
        return None
    try:
        return int(eid.text)
    except ValueError:
        return None


def event_time(sysn):
    if sysn is None:
        return None
    tc = _find(sysn, 'TimeCreated')
    return tc.get('SystemTime') if tc is not None else None


def event_exec_pid(sysn):
    if sysn is None:
        return None
    ex = _find(sysn, 'Execution')
    if ex is None:
        return None
    try:
        return int(ex.get('ProcessID'))
    except (TypeError, ValueError):
        return None


def event_data(elem):
    """Return dict of EventData children by Name attribute."""
    d = _find(elem, 'EventData')
    if d is None:
        d = _find(elem, 'UserData')
    if d is None:
        return {}
    out = {}
    for child in d:
        # <Data Name="FileName">...</Data>  -- key in Name attr
        # <SomeName>val</SomeName>          -- key is the local tag
        key = child.get('Name') or child.tag.split('}', 1)[-1]
        txt = (child.text or '').strip()
        out[key] = txt
        # Nested children (rare, for UserData-style events): capture them too.
        for sub in child:
            sk = sub.get('Name') or sub.tag.split('}', 1)[-1]
            out.setdefault(sk, (sub.text or '').strip())
    return out


def parse_proc_xml(path):
    """Return (processes dict pid->meta, images_by_pid dict pid->list)."""
    procs = {}
    imgs  = defaultdict(list)
    for elem in iter_events(path):
        sysn = event_sys(elem)
        eid = event_id(sysn)
        if eid not in (1, 2, 5, 6, 11, 15):
            continue
        data = event_data(elem)
        ts = event_time(sysn)
        # Event IDs:
        #   1  ProcessStart / 11 ProcessRundown  -> add to procs
        #   2  ProcessStop                        -> set stopped
        #   5  ImageLoad / 15 ImageRundown        -> add to imgs
        #   6  ImageUnload                        -> ignore (we only need load)
        if eid in (1, 11):
            try:
                pid = int(data.get('ProcessID', '0') or '0')
            except ValueError:
                pid = 0
            name = (data.get('ImageName') or
                    data.get('ImageFileName') or
                    data.get('ImageFilename') or '')
            if pid:
                procs[pid] = {
                    'pid': pid,
                    'name': name,
                    'started': ts,
                    'stopped': None,
                    'parent': data.get('ParentProcessID', ''),
                    'session': data.get('SessionID', ''),
                }
        elif eid == 2:
            try:
                pid = int(data.get('ProcessID', '0') or '0')
            except ValueError:
                pid = 0
            if pid and pid in procs:
                procs[pid]['stopped'] = ts
        elif eid in (5, 15):
            try:
                pid = int(data.get('ProcessID', '0') or '0')
            except ValueError:
                pid = 0
            name = data.get('ImageName') or ''
            if pid and name:
                imgs[pid].append({
                    'path':  name,
                    'base':  data.get('ImageBase', ''),
                    'size':  data.get('ImageSize', ''),
                    'csum':  data.get('ImageCheckSum', ''),
                    'tds':   data.get('TimeDateStamp', ''),
                    'defbase': data.get('DefaultBase', ''),
                    'ts':    ts,
                    'eid':   eid,
                })
    return procs, imgs


def parse_file_xml(path):
    """Return files_by_pid dict pid -> [event dicts]."""
    files = defaultdict(list)
    for elem in iter_events(path):
        sysn = event_sys(elem)
        eid = event_id(sysn)
        if eid not in (12, 30, 36):
            # 12 FileCreate, 30 NameCreate/Rundown, 36 MapFile
            continue
        data = event_data(elem)
        name = data.get('FileName') or data.get('OpenPath') or ''
        if not name:
            continue
        pid = event_exec_pid(sysn)
        if pid is None:
            try:
                pid = int(data.get('ProcessID', '0') or '0')
            except ValueError:
                pid = 0
        files[pid or 0].append({
            'path': name,
            'ts':   event_time(sysn),
            'eid':  eid,
            'irp':  data.get('Irp', ''),
            'fo':   data.get('FileObject', ''),
            'opts': data.get('CreateOptions', ''),
        })
    return files


def is_pe_path(p):
    _, ext = os.path.splitext(p.lower())
    return ext in PE_EXTS


def contains_any(hay, needles):
    hay = hay.lower()
    return any(n in hay for n in needles)


def classify_processes(procs, imgs):
    """Return (eac_pids, client_pids) sets."""
    eac = set()
    client = set()
    for pid, meta in procs.items():
        if contains_any(meta.get('name', ''), EAC_PROC_HINTS):
            eac.add(pid)
    for pid, iml in imgs.items():
        for i in iml:
            if contains_any(i['path'], CLIENT_LOAD_HINTS):
                client.add(pid)
                break
    # Processes in `eac` are the service/stub side; `client` is game side.
    return eac, client


def dedup_by_path(evs):
    seen = {}
    for e in evs:
        key = e['path'].lower()
        if key not in seen:
            seen[key] = e
    return list(seen.values())


def score_candidates(procs, imgs, files, eac_pids, client_pids):
    scored = Counter()
    sources = defaultdict(list)

    for pid in eac_pids:
        for i in dedup_by_path(imgs.get(pid, [])):
            if not is_pe_path(i['path']):
                continue
            scored[i['path']] += 3
            sources[i['path']].append(('imageload:eac', pid, i['ts']))
        for f in dedup_by_path(files.get(pid, [])):
            if not is_pe_path(f['path']):
                continue
            scored[f['path']] += 2
            sources[f['path']].append(('fileopen:eac', pid, f['ts']))

    for pid in client_pids:
        for i in dedup_by_path(imgs.get(pid, [])):
            if not is_pe_path(i['path']):
                continue
            scored[i['path']] += 1
            sources[i['path']].append(('imageload:client', pid, i['ts']))

    # Penalize generic OS paths (ntdll etc.) that will appear in every
    # process. They're not dropped - they may still be the target - but
    # we push them below the noise floor.
    for path in list(scored.keys()):
        if OS_PATH_PENALTY_RE.search(path) and not contains_any(
                path, ('easyanticheat', 'eac_')):
            scored[path] -= 2

    return scored, sources


def _lookup_pid(procs, pid):
    m = procs.get(pid)
    return f"{pid} `{m['name']}`" if m else f"{pid} <unknown>"


def write_markdown(out_path, procs, imgs, files, eac_pids, client_pids,
                   scored, sources):
    now = datetime.datetime.now().isoformat(timespec='seconds')
    total_imgs  = sum(len(v) for v in imgs.values())
    total_files = sum(len(v) for v in files.values())

    lines = []
    lines.append('# G006 - Ranked candidates for IOCTL 0x22E047 PE-walker input module')
    lines.append('')
    lines.append(f'Generated: `{now}`')
    lines.append('')
    lines.append('Driver: `EasyAntiCheat_EOS.sys`  -  Handler VA `0x1400CC729`')
    lines.append('(reads `[rax+0x3C]` as `e_lfanew`, validates MZ/PE with XOR keys,')
    lines.append('walks IMAGE_SECTION_HEADER table at `rdx + 0x18 + SizeOfOptionalHeader`).')
    lines.append('')
    lines.append('---')
    lines.append('')
    lines.append('## Session summary')
    lines.append('')
    lines.append(f'- Processes seen        : **{len(procs)}**')
    lines.append(f'- Image-load events     : **{total_imgs}**')
    lines.append(f'- File-create/map events: **{total_files}**')
    lines.append(f'- EAC-like processes    : **{len(eac_pids)}**')
    lines.append(f'- Client processes      : **{len(client_pids)}**')
    lines.append('')
    lines.append('## Suspected EAC processes')
    lines.append('')
    if eac_pids:
        lines.append('| PID | Image | Started | Stopped |')
        lines.append('|---:|---|---|---|')
        for pid in sorted(eac_pids):
            m = procs[pid]
            lines.append(f"| {pid} | `{m['name']}` | "
                         f"{m.get('started','') or ''} | "
                         f"{m.get('stopped','') or ''} |")
    else:
        lines.append('_None observed in capture window. If the game actually ran,'
                     ' retry with longer `-DurationSeconds` and start the capture'
                     ' BEFORE launching the game so the service start events are'
                     ' recorded._')
    lines.append('')
    lines.append('## Client processes (loaded eac_usermode or EasyAntiCheat)')
    lines.append('')
    if client_pids:
        lines.append('| PID | Image |')
        lines.append('|---:|---|')
        for pid in sorted(client_pids):
            m = procs.get(pid, {})
            lines.append(f"| {pid} | `{m.get('name','?')}` |")
    else:
        lines.append('_None observed._')
    lines.append('')
    lines.append('## Ranked PE-module candidates')
    lines.append('')
    lines.append('Scoring: +3 image-load in EAC proc, +2 file-open in EAC proc, '
                 '+1 image-load in client proc, -2 generic %SystemRoot% module.')
    lines.append('')
    if not scored:
        lines.append('_No scored candidates. Likely causes:_')
        lines.append('_(a) capture window missed service start,_')
        lines.append('_(b) game never actually reached IOCTL traffic,_')
        lines.append('_(c) tracerpt dropped events under buffer pressure (check buffers lost in ETL header)._')
    else:
        lines.append('| Rank | Score | Module | Evidence (first 4) |')
        lines.append('|---:|---:|---|---|')
        for rank, (mod, sc) in enumerate(scored.most_common(200), 1):
            ev_rows = sources.get(mod, [])[:4]
            ev = '; '.join(f'{k}@pid={p}' for (k, p, _t) in ev_rows)
            lines.append(f'| {rank} | {sc} | `{mod}` | {ev} |')
    lines.append('')
    lines.append('## Top candidate detail (first 5)')
    lines.append('')
    for rank, (mod, sc) in enumerate(scored.most_common(5), 1):
        lines.append(f'### {rank}. `{mod}`  (score {sc})')
        lines.append('')
        for (kind, pid, ts) in sources.get(mod, [])[:16]:
            who = _lookup_pid(procs, pid)
            lines.append(f'- `{kind}` by pid {who} at `{ts}`')
        lines.append('')
    lines.append('## Interpretation guide')
    lines.append('')
    lines.append('A correct identification should satisfy ALL of:')
    lines.append('')
    lines.append('1. PE module loaded by a process that also loaded EAC artifacts.')
    lines.append('2. Timing: loaded BEFORE the first IOCTL traffic window '
                 '(correlate against `baseline.txt` game-start time).')
    lines.append('3. `pefile` on the module confirms the section whose 8-byte name '
                 'matches an observed `rdi` value from the WinDbg hook '
                 '(`G006_windbg_handler_bp.txt`).')
    lines.append('')
    lines.append('If the handler is called against the EAC driver itself to self-'
                 'anchor its own `.text`/`.pdata` sections, the top candidate will be'
                 ' `EasyAntiCheat_EOS.sys`. If the handler scans a game-side module, '
                 'expect `FortniteClient-Win64-Shipping.exe`, `EOSSDK-Win64-Shipping.dll`, '
                 'or a game-bundled DLL. If it parses the user-mode stub, expect '
                 '`eac_usermode_<nonce>.dll`.')
    lines.append('')
    with open(out_path, 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(lines))


def write_summary_json(out_path, procs, imgs, files, eac_pids, client_pids,
                       scored):
    summary = {
        'processes_total': len(procs),
        'imageload_events': sum(len(v) for v in imgs.values()),
        'filecreate_events': sum(len(v) for v in files.values()),
        'eac_pids':   sorted(list(eac_pids)),
        'client_pids': sorted(list(client_pids)),
        'top50': [[m, s] for (m, s) in scored.most_common(50)],
    }
    with open(out_path, 'w', encoding='utf-8') as fh:
        json.dump(summary, fh, indent=2)


def main():
    ap = argparse.ArgumentParser(description=(
        'Post-process G006 ETW capture; rank candidate PE modules for the '
        '0x22E047 PE-walker input.'))
    ap.add_argument('--capture-dir', required=True,
                    help='Directory holding kernel_file.xml and kernel_proc.xml')
    args = ap.parse_args()

    cap_dir = os.path.abspath(args.capture_dir)
    if not os.path.isdir(cap_dir):
        print(f'[G006.post] not a dir: {cap_dir}', file=sys.stderr)
        sys.exit(2)

    file_xml = os.path.join(cap_dir, 'kernel_file.xml')
    proc_xml = os.path.join(cap_dir, 'kernel_proc.xml')
    out_md   = os.path.join(cap_dir, 'ranked_candidates.md')
    out_json = os.path.join(cap_dir, 'events_summary.json')

    # Containment: refuse to write outside capture-dir.
    for p in (out_md, out_json):
        if os.path.commonpath([os.path.abspath(p), cap_dir]) != cap_dir:
            raise SystemExit(f'[G006.post] output escapes capture dir: {p}')

    print(f'[G006.post] capture-dir = {cap_dir}')
    print(f'[G006.post] kernel_file.xml = '
          f'{"ok" if os.path.isfile(file_xml) else "MISSING"}')
    print(f'[G006.post] kernel_proc.xml = '
          f'{"ok" if os.path.isfile(proc_xml) else "MISSING"}')

    procs, imgs = parse_proc_xml(proc_xml) if os.path.isfile(proc_xml) else ({}, defaultdict(list))
    files        = parse_file_xml(file_xml) if os.path.isfile(file_xml) else defaultdict(list)

    eac_pids, client_pids = classify_processes(procs, imgs)
    scored, sources = score_candidates(procs, imgs, files, eac_pids, client_pids)

    write_markdown(out_md, procs, imgs, files, eac_pids, client_pids,
                   scored, sources)
    write_summary_json(out_json, procs, imgs, files, eac_pids, client_pids,
                       scored)

    print(f'[G006.post] procs={len(procs)} imgs={sum(len(v) for v in imgs.values())} '
          f'files={sum(len(v) for v in files.values())} eac={len(eac_pids)} '
          f'client={len(client_pids)}')
    print(f'[G006.post] ranked -> {out_md}')
    print('[G006.post] top 10:')
    for i, (m, s) in enumerate(scored.most_common(10), 1):
        print(f'  {i:2d}. score={s:4d}  {m}')


if __name__ == '__main__':
    main()
