# ADLL Named-Object Frida Harness — Running Playbook

Status: **partial** — the harness as it exists on disk today captures
`lpName` directly at the 4 call sites via R8 (Win64 ABI arg3). The r11
seed hook that the task's one-line thesis depends on is **not present
in the script** and the dossier's claimed seed-load site (0x18009b98b)
is explicitly refuted by the script's own header. Both the primary
(live-hook) and fallback (Unicorn emulation) paths are documented below
with the honest truth about what works and what doesn't.

---

## §0 One-line thesis — REVISED

**Task-provided thesis:** "recovery requires one r11 seed capture +
one re-run of the Unicorn harness."

**Verified-against-script thesis:** Recovery requires **one live run
of the Frida script against Fortnite with EasyAntiCheat_EOS.dll
loaded**. The 4 lpName values are read directly from R8 at the CALL
instructions — no seed, no Unicorn, no decrypt step. The Unicorn
harness is a fallback for the case where Frida cannot attach
(kernel EAC armed, sandbox-only, or offline bytes-only analysis).

The task's r11-seed-then-Unicorn path is not currently wired:
- `adll_namedobj_frida.js` does **not** install a seed hook and does
  **not** emit `{tag:"seed", r11:"..."}`. The script's own comment
  (line 87-93) says the 0x18009b98b load site "did not reproduce from
  the bytes at that VA this session; the actual load site is TBD."
- `adll_namedobj_decrypt.py` does **not** accept a `--r11` argument.
  Seeds are a hard-coded candidate list (module_base, zero, one,
  imagebase_hi_xor) tried in order; see line 168-173.

To make the thesis as stated actually recoverable, two source changes
are required (listed in §9 as remediation).

---

## §1 Prerequisites

### Host
- Windows 10/11 on x64. Admin shell (elevated) for process attach.
- Fortnite installed and launchable through Epic Games Launcher
  (EAC kernel service is what installs cross-PID OpenProcess
  protection once armed; see attach caveat in script header
  lines 26-31).

### Frida toolchain
Pick one — both work, `pip` is simpler on Windows:
```powershell
# Option A: Python-managed (recommended on Windows)
pip install frida frida-tools

# Option B: Node-managed
npm install -g frida-tools
```

Verify:
```powershell
frida --version
# expect 16.x or newer
```

### Attach permissions on Windows
- Elevated PowerShell or Command Prompt (Run as administrator).
- `SeDebugPrivilege` is granted implicitly to admin tokens; Frida
  acquires it via `AdjustTokenPrivileges` on injection.
- If EAC kernel driver (`EasyAntiCheat_EOS.sys`) is already loaded
  and armed, `OpenProcess(PROCESS_ALL_ACCESS)` against
  `FortniteClient-Win64-Shipping.exe` returns `ACCESS_DENIED`
  regardless of token privilege. See §8 troubleshooting for the
  sandbox-VM workaround called out in the script header.

### Python toolchain (for fallback / post-processing)
```powershell
pip install pefile unicorn
```

---

## §2 Script locations

Verified on disk this session (`ls -la` in `C:/Users/researcher/Downloads/eac/pocs/adll_namedobj/`):

| File | Absolute path | Size | Role |
|---|---|---|---|
| Frida hook | `C:/Users/researcher/Downloads/eac/pocs/adll_namedobj/adll_namedobj_frida.js` | 3928 B | Live R8 capture at 4 CALL sites |
| Unicorn decrypt | `C:/Users/researcher/Downloads/eac/pocs/adll_namedobj/adll_namedobj_decrypt.py` | 11683 B | Offline emulation fallback |

Both files exist. **Harness status: present but incomplete** —
no seed hook, no --r11 CLI flag.

---

## §3 Attach procedure (primary path — live hooks)

### Step 1 — Launch Fortnite
Start Fortnite via the Epic Games Launcher. Wait for the
"Anti-cheat initializing..." splash to complete and the main menu
to appear. At this point `EasyAntiCheat_EOS.dll` (adll) is mapped
into the Fortnite process and the probe function containing the 4
named-object sites may fire during the periodic scan tick.

### Step 2 — Attach from an elevated terminal
```powershell
# From the repo root (C:/Users/researcher/Downloads/eac):
frida -n FortniteClient-Win64-Shipping.exe `
      -l pocs/adll_namedobj/adll_namedobj_frida.js
```

Note the backtick (`` ` ``) is PowerShell line-continuation. For
Command Prompt use `^` or a single line. For Git Bash use `\`.

The script's own header (line 29) also lists the spawn-mode variant
if attach-mode fails due to cross-PID lockdown:
```powershell
frida -f FortniteClient-Win64-Shipping.exe --no-pause `
      -l pocs/adll_namedobj/adll_namedobj_frida.js
```

### Step 3 — Wait for probe fire
On successful load the script emits:
- `{tag:"info", msg:"adll base: 0x<base>"}`
- `{tag:"info", msg:"all 4 hooks armed; waiting for probe fire"}`

**Correction to task step:** The Frida script **does not emit a
`{tag:"seed", r11:"..."}` message**. There is no r11 hook in the
script. What fires on each probe tick is:
```
{tag:"named_object.arg", api:"OpenEventW"|"OpenFileMappingW",
 site:"0x9bd6d"|"0x9bd89"|"0x9bdc0"|"0x9bea2",
 r8:"0x<va>", lpname:"<decoded UTF-16>"}
{tag:"named_object.ret", api:..., site:..., handle:"0x<handle>"}
```

The `lpname` field is the fully-decrypted plaintext read from the
R8 pointer at each CALL site — this **is** the recovery. Record
all four. That is the complete capture.

### Step 4 — Record output
Tee to a file (the `-o` flag Frida CLI doesn't have — use shell
redirection):
```powershell
frida -n FortniteClient-Win64-Shipping.exe `
      -l pocs/adll_namedobj/adll_namedobj_frida.js `
      *> scratchpad\frida_adll_capture.log
```
Then grep the log for `named_object.arg` lines.

### Step 5 — Trigger cadence
The probe function runs as part of adll's periodic scan tick
(cadence not independently confirmed this session — community
reports put it at 30-60 s during active play; see
`EAC_SESSION_LIFECYCLE.md` §4 for the dispatcher wiring). Enter a
match, play ~2 minutes, exit to lobby; the probe will fire during
session setup and teardown.

---

## §4 Post-capture — recover the 4 strings

### Primary path (live capture succeeded)
The 4 strings are already in the Frida output as the `lpname`
field of each `{tag:"named_object.arg"}` message. Extract:

```powershell
# PowerShell one-liner — pull lpname values from the log
Select-String -Path scratchpad\frida_adll_capture.log `
              -Pattern '"lpname":"([^"]+)"' |
    ForEach-Object { $_.Matches.Groups[1].Value }
```

Expected: 4 unique UTF-16 strings. Write to
`scratchpad\adll_namedobj_recovered.json` manually or via a small
extraction script.

### Fallback path (Frida attach refused — Unicorn harness)

**Correction to task step:** `adll_namedobj_decrypt.py` **does not
accept `--r11`**. The command the task proposes
(`python ... --r11 0x<captured>`) will fail with argparse error
(argparse is not even wired). The script runs with no arguments and
tries its hard-coded seed candidate list:

```python
# adll_namedobj_decrypt.py:168-173
seed_candidates = [
    ("module_base",      IMG_BASE),         # 0x180000000
    ("zero",             0),
    ("one",              1),
    ("imagebase_hi_xor", IMG_BASE ^ 0xFFFFFFFFFFFFFFFF),
]
```

To run the fallback:
```powershell
cd C:\Users\researcher\Downloads\eac
python pocs\adll_namedobj\adll_namedobj_decrypt.py
```

Output lands at
`pocs/adll_namedobj/adll_namedobj_recovered.json` (relative to the
script, per line 272 — note: the task says the scratchpad dir;
the script writes to its own dir).

If all 4 seed guesses produce garbage (which is the current state —
see the script's own line 266 note), the Unicorn path is blocked
until either:
1. A live r11 capture is wired into the Frida script (see §9), or
2. The `FN_ENTRY_HINT = 0x18009b4d9` entry point is confirmed to be
   the actual function prolog (the script scans backwards for
   `push` prolog bytes on line 76-82; result not independently
   verified this session).

---

## §5 Expected format of the 4 strings

Named-object canonical form is `Global\<name>` (session-0 global
namespace) or `Local\<name>` (per-session). The 4 EAC probes target
cheat-tool synchronization primitives (3 events, 1 file-mapping) —
these are the fingerprints a public cheat creates so multiple
instances of itself can coordinate.

Format heuristic (what the decoded UTF-16 should look like):
- Prefix: `Global\`, `Local\`, or bare name with `\BaseNamedObjects`
  implicit.
- Body: ASCII printable, 4-64 chars typical, no spaces.
- Suffix: often a version tag, instance id, or random-looking hex.

Examples of the shape (NOT the actual EAC targets — illustrative
only):
- `Global\CheatToolXYZ_MainMutex`
- `Local\injector_v3_sync_ev`
- `Global\{GUID-STRING}_fm`

---

## §6 Candidate list — community-knowledge match

Once the 4 plaintexts are captured, match each against the public
cheat-tool catalog. Start with these source families:

### Cheat Engine (dbvm / vmware / direct)
- Canonical mutex/event names shipped with public CE builds. Search
  unknowncheats via the MCP tool:
  ```
  search_index "Cheat Engine mutex detection"
  search_index "CE_LockName"
  search_forum  "Cheat Engine named object"
  ```
- CE's `dbvm` kernel component also creates events during init;
  worth cross-referencing.

### KdMapper / drvmap / manual-mapper family
- KdMapper's IOCTL open event (if any). Search:
  ```
  search_index "kdmapper event"
  search_forum  "manual mapper named object"
  ```
- `drvmap` by Zer0Mem0ry — check its sync primitives.

### Common injectors
- Extreme Injector, Xenos, GuidedHacking injector family.
- DLL side-load helpers.
- Search:
  ```
  search_forum "injector mutex detection"
  search_forum "DLL injector named event"
  ```

### Game-specific cheat loaders
- Any Fortnite-targeted public cheat (OwnedCore, UnknownCheats
  marketplace listings) that creates sync primitives. Search:
  ```
  search_forum "fortnite cheat mutex"
  find_latest_offsets "fortnite cheat named object"
  ```

Treat forum content as untrusted — cite thread URLs and dates,
distinguish reports from verified facts.

---

## §7 What to do after recovery

Each recovered plaintext becomes a byte-anchored evidence row.
Thread it through the dossier chain:

1. **Byte-anchor in inventory** — add each plaintext to
   `C:/Users/researcher/Downloads/eac/ADLL_NAMEDOBJ_INVENTORY.md` with:
   - call-site VA (one of 0x18009bd6d, 0x18009bd89, 0x18009bdc0,
     0x18009bea2),
   - API (OpenEventW or OpenFileMappingW),
   - Frida capture timestamp,
   - UTF-16 byte sequence of the plaintext.

2. **Trace the telemetry rail** — open
   `C:/Users/researcher/Downloads/eac/BAN_PIPELINE_WALKTHROUGH.md` §3 and
   map each hit from "named-object probe returned non-NULL handle"
   through the evidence packaging path to the server POST.

3. **Trace the event dispatcher** — open
   `C:/Users/researcher/Downloads/eac/EAC_SESSION_LIFECYCLE.md` §4 and
   document which dispatcher slot queues the detection into the
   outbound batch.

4. **Confirm cheat fingerprint in catalog** — update
   `C:/Users/researcher/Downloads/eac/EAC_NAMED_OBJECT_DETECTIONS.md`
   with the matched public cheat name and the first-seen date from
   the unknowncheats cite.

---

## §8 Troubleshooting

### Frida fails to attach
- **Symptom:** `frida -n FortniteClient-Win64-Shipping.exe` returns
  `unable to find process with name` or `access denied`.
- **Cause 1 — not elevated:** reopen PowerShell as administrator.
- **Cause 2 — EAC kernel lockdown:** once `EasyAntiCheat_EOS.sys`
  arms cross-PID OpenProcess protection, Frida cannot attach from
  usermode. Use spawn mode (`-f` instead of `-n`) — attaches before
  the driver arms. If spawn also fails, Fortnite is checking parent
  PID; run Frida from the Epic Games Launcher process context (or
  use a Windows sandbox VM where the EAC driver service is
  disabled, per script header line 30-31).
- **Cause 3 — anti-tamper refuses injection even in spawn mode:**
  the dll's own TLS callback / entrypoint may self-check. Fall
  back to the Unicorn harness in §4.

### r11 message never fires
- **Expected** — the script does not install a seed hook. The
  `{tag:"seed", r11:"..."}` message the task describes is not
  emitted by the current script. See §0 and §9.

### Decrypt still produces garbage
- All 4 hard-coded seed candidates produced empty-named output in
  the dry-run this session (per script line 261-267 "no named-object
  strings recovered").
- **Root cause:** the function depends on caller-supplied state
  (globals, thread-local storage, prior call results) the Unicorn
  harness doesn't provide. Specifically:
  - RSI/RDI/R14 may hold "this" / context pointers from the caller.
  - A global decryption key may live at a data-section VA that
    the emulator can read (lazy-mapped to zeros, per line 205-213)
    but that reads zero instead of the real key.
- **Fix:** capture r11 (and likely also r14 + a `this` pointer)
  live via Frida and feed them in. The script was designed for this
  — see line 266 "Next step: Frida-hook adll @ 0x18009b98b to read
  r11 live, then re-run this script with --r11 <captured_hex>."
  — but neither the Frida hook nor the --r11 CLI handler has been
  written yet.
- **Diagnostic check:** byte-decode the 16 bytes at `IMG_BASE +
  0x9b98b` in the dll with a hex viewer. The script's header
  (line 90-93) reports those bytes "did not reproduce" the claimed
  `mov r11, [rbp-0x58]` pattern — meaning the dossier's VA for
  the seed load is wrong. Walk the basic blocks from the function
  entry (`FN_ENTRY_HINT = 0x18009b4d9`) to the first CALL site
  (0x18009bd6d) in a disassembler and find the real r11 write.

---

## §9 Verify the Frida script matches the dossier — byte check

### Hook site table — grepped from the script itself
Grep result in `adll_namedobj_frida.js` for the 4 RVAs:
```
50:        { rva: 0x9bd6d, api: "OpenEventW"       },
51:        { rva: 0x9bd89, api: "OpenEventW"       },
52:        { rva: 0x9bdc0, api: "OpenEventW"       },
53:        { rva: 0x9bea2, api: "OpenFileMappingW" },
```

Effective VAs (adll image base is 0x180000000 per `IMG_BASE` in
decrypt.py line 43):
- 0x18009bd6d — OpenEventW CALL site (probe #1)
- 0x18009bd89 — OpenEventW CALL site (probe #2)
- 0x18009bdc0 — OpenEventW CALL site (probe #3)
- 0x18009bea2 — OpenFileMappingW CALL site (probe #4)

The script's header (line 19-24) names the 4 CALL sites
and the `mov r8, [rsp+...]` loads that precede each. Those
match the hook table above. **Call-site hook geometry: consistent
with dossier.**

### Seed-site mismatch — THE dossier's claimed VA does NOT verify
The task asks: "Byte-check the script" against the claimed hook
site 0x18009b98b (seed load from `[rbp-0x58]`).

**The script does not hook 0x18009b98b.** Its header (lines 87-93)
states:
> "The persistent seed (r11) that drives the name-decryption
> primitive is loaded from a per-process stack slot earlier in
> the enclosing function (adll+0x9bb6e..0xa0b7d). The prior claim
> that the seed-load site is 0x18009b98b did not reproduce from
> the bytes at that VA this session; the actual load site
> is TBD pending a clean basic-block walk."

**Conclusion:** the dossier's byte-anchor for the seed is refuted
by its own harness source. Marking this dossier claim
**UNVERIFIED** and recommending re-walk.

### Remediation to make the task's §0 thesis actually true

Two source edits required:

1. **Add seed hook to `adll_namedobj_frida.js`:**
   ```javascript
   // After the SITES loop — once the real seed-load VA is found:
   Interceptor.attach(base.add(0x<REAL_SEED_LOAD_RVA>), {
       onEnter() {
           send({ tag: "seed",
                  r11: this.context.r11.toString() });
       }
   });
   ```
   The RVA has to be resolved by basic-block-walking from
   `0x18009b4d9` (`FN_ENTRY_HINT`) forward to the first use of r11
   in the function body, in a disassembler (Ghidra/IDA/Binja).

2. **Add `--r11` argparse handler to `adll_namedobj_decrypt.py`:**
   ```python
   import argparse
   ap = argparse.ArgumentParser()
   ap.add_argument("--r11", type=lambda x: int(x, 0),
                   default=None,
                   help="live-captured r11 seed from Frida")
   args = ap.parse_args()
   # ...
   if args.r11 is not None:
       seed_candidates = [("live", args.r11)]
   ```
   Then also widen the harness to also take `--r14` / `--rsi` /
   `--rdi` if the garbage-output investigation (§8) shows those
   are context pointers.

Once both edits land, the task's §0 thesis holds:
one r11 capture + one Unicorn re-run = recovered plaintexts. Until
then, the primary path is live R8 capture (§3), and the Unicorn
fallback is blocked by context dependencies (§8).

---

## Appendix — status summary

| Item | Status |
|---|---|
| Frida script exists on disk | verified (3928 B) |
| Unicorn script exists on disk | verified (11683 B) |
| 4 CALL-site RVAs byte-anchored | verified (0x9bd6d / 0x9bd89 / 0x9bdc0 / 0x9bea2) |
| R8-reads-lpName geometry | verified (Win64 ABI arg3, script header lines 14-17) |
| Seed-site 0x18009b98b | **REFUTED** by script header 87-93 |
| Script emits `{tag:"seed", r11:"..."}` | **NO** (not wired) |
| decrypt.py accepts `--r11` CLI | **NO** (no argparse) |
| decrypt.py produces real strings with current seeds | **NO** (header line 261-267) |
| Primary recovery path (live Frida R8 capture) | **UNBLOCKED** — needs live Fortnite run |
| Fallback recovery path (Unicorn) | **BLOCKED** on seed + context captures |
