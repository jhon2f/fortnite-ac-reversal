"""Print per-binary / per-mnemonic clean-signal breakdown of the catalog."""
import re, os
text = open(r'C:\Users\user\Downloads\eac\NATIVE_PRIMITIVES_CATALOG.md', encoding='utf-8').read()
# Heading uses em-dash U+2014.  Build the pattern with the literal char.
dash = "\u2014"
heading_re = re.compile(rf'^## (\w+) {dash} (\d+) hits', re.MULTILINE)
heads = list(heading_re.finditer(text))
print(f'Found {len(heads)} per-binary sections')
clean = {"cpuid","rdmsr","sidt","sgdt","xgetbv","xsetbv","syscall","swapgs",
         "sysret","sysexit","sysenter","vmcall","vmxon","in","out","wrmsr","rdpmc"}
for i, h in enumerate(heads):
    binary = h.group(1)
    body_start = h.end()
    body_end = heads[i+1].start() if i+1 < len(heads) else len(text)
    body = text[body_start:body_end]
    print(f'\n{binary}:')
    sub = re.compile(rf'### `([a-z0-9_]+)` {dash} (\d+) sites \((\d+) documented / (\d+) undocumented\)')
    for m in sub.finditer(body):
        mn = m.group(1)
        if mn in clean:
            print(f'  {mn:>10}: total={m.group(2):>4}  doc={m.group(3):>3}  undoc={m.group(4):>4}')
