#!/usr/bin/env python3
"""
K3 integrity audit — manual-interpretation × fixed-JSON overlap.

Closes the follow-up task opened in the K3-fix review: the K3 extractor fixed
164 wrong K3 values; some manually-interpreted VM opcodes may be anchored
against the OLD values. This script computes the exact overlap matrix.

Reads:
  extract/primary_handler_full_keys.json          (prior, 9,064 entries)
  extract/primary_handler_full_keys_FIXED.json    (fixed, 9,191 entries)
  VMP_VM_OPCODES_CLASSIFIED.md                    (VA -> opcode tag, body-derived)
  K3_OPCODE_GROUPS_TOP50.md                       (K3 hex -> handler VA set)
  VMP_OPCODES_DEEP_SEMANTIC.md                    (aggregate stats, no per-K3)

Writes:
  k3_integrity_audit_output.json  (machine-readable findings)
  k3_integrity_audit_output.txt   (human-readable summary)

Run with:  python -I k3_integrity_audit.py
"""
import json
import re
import sys
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)


def load_handlers(path):
    with open(path, encoding='utf-8') as f:
        data = json.load(f)
    # Normalize to dict keyed by VA hex (lowercase, no 0x)
    out = {}
    for e in data:
        va = e['va'].lower().replace('0x', '')
        out[va] = e
    return out


def to_int(x):
    if x is None:
        return None
    if isinstance(x, int):
        return x
    s = str(x).strip().lower()
    if s.startswith('0x'):
        return int(s, 16)
    try:
        return int(s, 16)
    except ValueError:
        return None


def parse_classified_opcodes(path):
    """Parse VMP_VM_OPCODES_CLASSIFIED.md -> { VA_lower_nox : [label, ...] }"""
    va_labels = {}
    with open(path, encoding='utf-8') as f:
        text = f.read()
    # Header: "### VM opcode: `LABEL` (N handler VAs)"
    sections = re.split(r'^###\s+VM\s+opcode:\s+`([^`]+)`.*$', text, flags=re.MULTILINE)
    # sections = [preamble, label1, body1, label2, body2, ...]
    for i in range(1, len(sections), 2):
        label = sections[i].strip()
        body = sections[i + 1]
        for m in re.finditer(r'`(0x[0-9a-fA-F]+)`', body):
            va = m.group(1).lower().replace('0x', '')
            va_labels.setdefault(va, []).append(label)
    return va_labels


def parse_k3_top50(path):
    """Parse K3_OPCODE_GROUPS_TOP50.md -> { K3_int : [va_lower_nox, ...] }"""
    k3_groups = {}
    with open(path, encoding='utf-8') as f:
        text = f.read()
    # Each section: "## `0x<K3>` — N handlers" then VA list on next non-empty line
    pat = re.compile(r'^##\s+`(0x[0-9a-fA-F]+)`\s+—\s+(\d+)\s+handlers?\s*\n+(.+?)(?=^##|\Z)',
                     re.MULTILINE | re.DOTALL)
    for m in pat.finditer(text):
        k3_hex = m.group(1)
        k3_int = to_int(k3_hex)
        va_block = m.group(3)
        vas = []
        for vm in re.finditer(r'`(0x[0-9a-fA-F]+)`', va_block):
            vas.append(vm.group(1).lower().replace('0x', ''))
        if k3_int is not None and vas:
            k3_groups[k3_int] = vas
    return k3_groups


def main():
    prior = load_handlers('extract/primary_handler_full_keys.json')
    fixed = load_handlers('extract/primary_handler_full_keys_FIXED.json')
    print(f'[load] prior={len(prior)} fixed={len(fixed)}')

    # 164 corrected: in both, k3 differs
    corrected = {}
    for va in sorted(set(prior) & set(fixed)):
        pk = to_int(prior[va].get('k3'))
        fk = to_int(fixed[va].get('k3'))
        if pk is not None and fk is not None and pk != fk:
            corrected[va] = (pk, fk)
    print(f'[corrected] handlers with K3 differences: {len(corrected)}')

    # Also: shortfall (in fixed but not in prior) and k1-restored (prior k1 null, fixed k1 set)
    shortfall = sorted(set(fixed) - set(prior))
    k1_restored = []
    for va in sorted(set(prior) & set(fixed)):
        pk1 = prior[va].get('k1')
        fk1 = fixed[va].get('k1')
        if pk1 is None and fk1 is not None:
            k1_restored.append(va)
    print(f'[shortfall] handlers only in fixed JSON: {len(shortfall)}')
    print(f'[k1_restored] handlers where prior k1 was null, now set: {len(k1_restored)}')

    # Load manual-interp sources
    va_opcode_labels = parse_classified_opcodes('VMP_VM_OPCODES_CLASSIFIED.md')
    print(f'[classifier] handler VAs with explicit opcode labels: {len(va_opcode_labels)}')
    label_counts = {}
    for labels in va_opcode_labels.values():
        for l in labels:
            label_counts[l] = label_counts.get(l, 0) + 1
    print(f'[classifier] unique opcode labels: {sorted(label_counts.items(), key=lambda x: -x[1])}')

    k3_top50_groups = parse_k3_top50('K3_OPCODE_GROUPS_TOP50.md')
    print(f'[k3_top50] K3 groups with explicit handler sets: {len(k3_top50_groups)}')

    # ===== OVERLAP 1: body-derived opcode labels × corrected handlers =====
    opcode_label_overlap = {}
    for va in corrected:
        if va in va_opcode_labels:
            opcode_label_overlap[va] = {
                'prior_k3': f'0x{corrected[va][0]:016x}',
                'fixed_k3': f'0x{corrected[va][1]:016x}',
                'opcode_labels': va_opcode_labels[va],
                'derivation': 'body (first 50 insns of handler body)',
                'verdict': 'label survives — body-derived, independent of K3 bytes',
            }
    print(f'[overlap-body] corrected handlers carrying a body-derived opcode label: {len(opcode_label_overlap)}')

    # ===== OVERLAP 2: K3-indexed top-50 groups × corrected handlers =====
    # For each K3 group in top-50, see if ANY of its members are in corrected.
    # Classify the group as: intact / partial-bogus / fully-bogus.
    k3_group_impact = {}
    fully_bogus_groups = []
    partial_groups = []
    for k3_int, vas in k3_top50_groups.items():
        moved = [v for v in vas if v in corrected]
        if not moved:
            continue
        status = 'fully-bogus' if set(vas) <= set(corrected) else 'partial'
        k3_group_impact[f'0x{k3_int:x}'] = {
            'group_size_prior': len(vas),
            'members_moved_in_fix': len(moved),
            'moved_vas': moved,
            'status': status,
        }
        if status == 'fully-bogus':
            fully_bogus_groups.append(k3_int)
        else:
            partial_groups.append(k3_int)
    print(f'[k3_top50] groups with at least one corrected member: {len(k3_group_impact)}')
    print(f'[k3_top50] fully-bogus groups: {len(fully_bogus_groups)}')
    print(f'[k3_top50] partial-bogus groups: {len(partial_groups)}')

    # ===== CROSS-CHECK: specific CORRECTION_V4 example =====
    # VA 0x141faf5a5 should be in corrected; its prior K3 should be 0xd0e899d0ba13a537
    cv4_va = '141faf5a5'
    cv4_check = None
    if cv4_va in corrected:
        pk, fk = corrected[cv4_va]
        cv4_check = {
            'va': f'0x{cv4_va}',
            'prior_k3': f'0x{pk:016x}',
            'fixed_k3': f'0x{fk:016x}',
            'expected_prior': '0xd0e899d0ba13a537',
            'expected_fixed': '0x5c66e913d2f10ada',
            'prior_match': f'0x{pk:016x}' == '0xd0e899d0ba13a537',
            'fixed_match': f'0x{fk:016x}' == '0x5c66e913d2f10ada',
        }
    print(f'[cv4-check] {cv4_check}')

    # ===== CROSS-CHECK: Is 0xd0e899d0ba13a537 in top50 groups? =====
    d0e_k3 = 0xd0e899d0ba13a537
    d0e_group_in_top50 = k3_top50_groups.get(d0e_k3)
    print(f'[d0e-check] 0xd0e899d0ba13a537 in top-50 K3 groups: {d0e_group_in_top50}')

    # ===== Prior-vs-fixed k3 reuse impact =====
    # Build FIXED K3 groups to show whether corrected handlers landed on existing
    # labelled K3s or on orphan values
    fixed_k3_groups = {}
    for va, e in fixed.items():
        k3 = to_int(e.get('k3'))
        if k3 is not None:
            fixed_k3_groups.setdefault(k3, []).append(va)

    corrected_fixed_k3s = set()
    for va, (pk, fk) in corrected.items():
        corrected_fixed_k3s.add(fk)
    # Of those fixed K3s that corrected handlers landed on, how many are in top50?
    fixed_k3_in_top50 = corrected_fixed_k3s & set(k3_top50_groups.keys())
    print(f'[fixed-k3-overlap] fixed-K3 values post-correction that match top-50 K3 groups: {len(fixed_k3_in_top50)}')

    out = {
        'summary': {
            'prior_entries': len(prior),
            'fixed_entries': len(fixed),
            'corrected_handlers': len(corrected),
            'shortfall_handlers': len(shortfall),
            'k1_restored': len(k1_restored),
            'classifier_labelled_vas': len(va_opcode_labels),
            'k3_top50_groups': len(k3_top50_groups),
            'corrected_handlers_with_body_label': len(opcode_label_overlap),
            'k3_top50_groups_touched_by_correction': len(k3_group_impact),
            'fully_bogus_k3_top50_groups': len(fully_bogus_groups),
            'partial_k3_top50_groups': len(partial_groups),
            'fixed_k3s_landing_on_top50': len(fixed_k3_in_top50),
        },
        'cv4_check': cv4_check,
        'd0e899d0ba13a537_in_top50_prior': d0e_group_in_top50 if d0e_group_in_top50 else None,
        'opcode_label_overlap': opcode_label_overlap,
        'k3_group_impact_sample': dict(list(k3_group_impact.items())[:20]),
        'classifier_label_counts': label_counts,
    }

    with open('k3_integrity_audit_output.json', 'w', encoding='utf-8') as f:
        json.dump(out, f, indent=2)

    # Human-readable text report
    with open('k3_integrity_audit_output.txt', 'w', encoding='utf-8') as f:
        s = out['summary']
        f.write('K3 integrity audit — human-readable summary\n')
        f.write('=' * 60 + '\n\n')
        for k, v in s.items():
            f.write(f'{k:50s} {v}\n')
        f.write('\n')
        f.write(f'CV4 reference check (VA 0x141faf5a5):\n')
        f.write(f'  {cv4_check}\n\n')
        f.write(f'Rank-1 K3 0xd0e899d0ba13a537 in top-50 prior groups: {d0e_group_in_top50}\n\n')
        f.write('Body-derived opcode labels found on corrected handlers:\n')
        if not opcode_label_overlap:
            f.write('  (none — classifier labels do not overlap the 164-corrected set)\n')
        else:
            for va, info in sorted(opcode_label_overlap.items()):
                f.write(f'  VA 0x{va}  prior_k3={info["prior_k3"]}  fixed_k3={info["fixed_k3"]}\n')
                f.write(f'    labels={info["opcode_labels"]}\n')
                f.write(f'    verdict={info["verdict"]}\n')
        f.write('\n')
        f.write('K3-top-50 groups touched by the 164 K3 corrections:\n')
        for k3, info in sorted(k3_group_impact.items()):
            f.write(f'  K3 {k3}  status={info["status"]}  moved={info["members_moved_in_fix"]}/{info["group_size_prior"]}\n')
        f.write('\n')
        f.write('Classifier label counts (aggregate):\n')
        for l, n in sorted(label_counts.items(), key=lambda x: -x[1]):
            f.write(f'  {l:20s} {n}\n')

    print('\n=== DONE ===')
    print('JSON:  k3_integrity_audit_output.json')
    print('TEXT:  k3_integrity_audit_output.txt')


if __name__ == '__main__':
    main()
