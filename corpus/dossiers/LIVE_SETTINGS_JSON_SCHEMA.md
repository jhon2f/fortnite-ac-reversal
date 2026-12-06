---
title: Live Settings.json Schema Harvest (prod-fn)
task: live_settings_json_schema_harvest
date: 2026-12-05
layer: config-schema
scope: READ-ONLY static disk harvest; no process memory read, no launch of EAC/Fortnite, no write
scrub_policy: deploymentid GUID replaced with `<redacted GUID>` in examples; schema structure preserved
---

# LIVE_SETTINGS_JSON_SCHEMA — prod-fn, byte-anchored

## 0. Scope

Static disk harvest of every `Settings.json` file reachable on Sam's
machine for the `prod-fn` (Fortnite) EAC-EOS tenant, classified
field-by-field, diffed against META15
(`DRIFT_SURFACES_V2.md` §3) for schema drift. **No live process** was
touched; `EasyAntiCheat_EOS.exe` and the Fortnite launcher were not
started, attached to, or memory-read. Only on-disk bytes, directory
listings, `Get-FileHash`, and `Get-ChildItem` were used.

---

## 1. Candidate paths probed

| path | exists | role / note |
|---|---|---|
| `C:\Users\user\AppData\Roaming\EasyAntiCheat\prod-fn\<redacted GUID>\Settings.json` | **no** | directory holds only `anticheatlauncher.log` + rotations + `easyanticheat_x64.eac` + `.metadata`. No `Settings.json`. Matches META15 §3.1. |
| `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\Settings.json` | **yes** | **active live file** consumed by `EasyAntiCheat_EOS` launcher at game start |
| `C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EasyAntiCheat\DefaultSettings.json` | yes | Epic-authored reference copy (whitespace-formatted, field-equivalent) |
| `C:\Users\user\Downloads\eac\fortnite_side\Settings.json` | yes | repo-pinned snapshot of the live file |
| `C:\Users\user\Downloads\eac\fortnite_side\DefaultSettings.json` | yes | repo-pinned snapshot of DefaultSettings |
| `C:\Users\user\Downloads\eac\more ac\eac-eos-fortnite-analysis-main_[unknowncheats.me]_\eac-eos-fortnite-analysis-main\samples\03_Game_EasyAntiCheat_Folder\Settings.json` | yes | third-party UnknownCheats analysis sample (same content) |
| `C:\Program Files (x86)\EasyAntiCheat_EOS\Settings.json` | **no** | service install dir is game-neutral; no `Settings.json` there |
| `C:\ProgramData\EasyAntiCheat\…` | **no** | directory does not exist on this machine |
| `C:\Users\user\AppData\Local\EasyAntiCheat\…` | **no** | directory does not exist on this machine |

The only *live* config file is the Fortnite directory copy. The service
directory and the per-deployment `%AppData%\Roaming` directory do **not**
hold a `Settings.json` — all per-install state they carry is logs,
cached CDN `easyanticheat_x64.eac` ciphertext, and its sidecar
`sha1=…; etag=…` metadata (consistent with META15 §3.1).

---

## 2. SHA-256 / size / mtime table

| file | size (B) | mtime (local) | SHA-256 |
|---|---:|---|---|
| `…\Fortnite\…\EasyAntiCheat\Settings.json` *(live)* | 352 | 2026-10-28 00:46:58 | `F14B14F41880553CE778372B9D608292A2E03C9AD5D6E94635C718081B4E46A4` |
| `…\Fortnite\…\EasyAntiCheat\DefaultSettings.json` | 453 | 2026-10-28 00:46:58 | `0AED03ECF15955E28BEEDBEB3002564480339965AF7B697779ECE7663CC66687` |
| `…\eac\fortnite_side\Settings.json` *(repo pin)* | 352 | — | `F14B14F41880553CE778372B9D608292A2E03C9AD5D6E94635C718081B4E46A4` |
| `…\eac\fortnite_side\DefaultSettings.json` | — | — | `0AED03ECF15955E28BEEDBEB3002564480339965AF7B697779ECE7663CC66687` |
| `…\more ac\…\samples\03_Game_EasyAntiCheat_Folder\Settings.json` *(UC sample)* | 352 | — | `F14B14F41880553CE778372B9D608292A2E03C9AD5D6E94635C718081B4E46A4` |

**Three independent copies** (live, repo-pinned, UC-third-party) all
hash to the same byte-identical SHA-256 `F14B14F4…B4E46A4`. The live
file and the repo pin are the same bytes; the pin is a true clone. The
`DefaultSettings.json` is **not** byte-identical to the live file —
the live copy uses single-tab-separated `:` while `DefaultSettings.json`
pads each key with a column of tabs (hence 453 vs 352 bytes), but **all
keys and values match** after whitespace normalisation (verified by
reading both).

---

## 3. Live `Settings.json` contents (scrubbed)

```json
{
	"title": "Fortnite",
	"executable": "FortniteClient-Win64-Shipping.exe",
	"productid": "prod-fn",
	"sandboxid": "fn",
	"deploymentid": "<redacted GUID>",
	"requested_splash": "EasyAntiCheat/SplashScreen.png",
	"wait_for_game_process_exit": "true",
	"hide_bootstrapper": "false",
	"hide_gui": "false",
	"allow_null_client": "false"
}
```

**Raw unscrubbed `deploymentid`** is the same hex32 GUID META15 §3.2
already pinned (`62a9473a…17577fcf42d7`); it is a tenant-wide,
Epic-published identifier (it is the directory name under
`%AppData%\Roaming\EasyAntiCheat\prod-fn\`, published in the EAC EOS
dashboard, and the CN of the `base.cer` leaf), **not** Sam-specific —
but per the task's scrub rule it is replaced in the doc above.

---

## 4. Field schema and classification

Ten keys, flat object, no nested objects or arrays. Every key is a
string value (including the four boolean-shaped fields — see §5).

| key | JSON type | value class | classification | observed value | role |
|---|---|---|---|---|---|
| `title` | string | display name | **policy** (per-game) | `"Fortnite"` | title shown by launcher UI |
| `executable` | string | PE basename | **policy** | `"FortniteClient-Win64-Shipping.exe"` | the process launcher treats as "the game" |
| `productid` | string | tenant slug | **policy** | `"prod-fn"` | `prod-<n>` convention; tenant tier |
| `sandboxid` | string | sandbox slug | **policy** | `"fn"` | finer granularity under tenant |
| `deploymentid` | string (hex32) | GUID-without-hyphens | **policy** | `<redacted GUID>` | binds to leaf `base.cer` CN and to `%AppData%\Roaming\EasyAntiCheat\<productid>\<deploymentid>\` path |
| `requested_splash` | string | relative path | **policy** | `"EasyAntiCheat/SplashScreen.png"` | launcher-side splash asset |
| `wait_for_game_process_exit` | **string** `"true"`/`"false"` | boolean-as-string | **policy** | `"true"` | launcher process stays alive until game exits |
| `hide_bootstrapper` | string `"true"`/`"false"` | boolean-as-string | **policy** | `"false"` | suppress bootstrapper UI |
| `hide_gui` | string `"true"`/`"false"` | boolean-as-string | **policy** | `"false"` | suppress launcher GUI |
| `allow_null_client` | string `"true"`/`"false"` | boolean-as-string | **policy** | `"false"` | permit launcher to run without a game process attached |

**Zero locally-generated / server-pushed fields.** Every value is
authored by the game shipper (Epic). The launcher never rewrites
`Settings.json`; all per-install state lives elsewhere
(`%AppData%\Roaming\EasyAntiCheat\…`, the `Certificates\` sub-folder,
and the service's `C:\Program Files (x86)\EasyAntiCheat_EOS\Logs\`).

---

## 5. Idiosyncrasy — boolean-as-string

`wait_for_game_process_exit`, `hide_bootstrapper`, `hide_gui`, and
`allow_null_client` are all **quoted strings `"true"` / `"false"`**,
not JSON booleans. This matches META15 §3.4: the launcher parser does
string-compare on the raw value, not `strcmp` after `json_bool_parse`.

Implications (unchanged from META15):
- typos silently false-default (e.g. `"True"` capital-T is false)
- numeric `1` / `0` do nothing
- real JSON booleans (`true` without quotes) would require a parser
  rev — any future build showing `"wait_for_game_process_exit": true`
  (no quotes) is a schema break and should be flagged.

---

## 6. Drift diff vs META15 (`DRIFT_SURFACES_V2.md` §3)

META15 was authored against this same `Settings.json` and documented
the schema at §3.2 / §3.3. Comparing byte-for-byte now:

| drift axis | result |
|---|---|
| **file hash** | `F14B14F4…B4E46A4` *(live, today)* vs `F14B14F4…B4E46A4` *(META15 captured same byte-sequence; repo pin at `fortnite_side\Settings.json` is identical hash)* → **identical** |
| **key set** | identical — same 10 keys, same order |
| **added keys** | *(none)* |
| **dropped keys** | *(none)* |
| **key types** | identical — 6 pure strings + 4 boolean-as-string |
| **key values** | identical — including `deploymentid` hex32 GUID |
| **boolean-as-string invariant** | holds — all 4 flag fields still quoted strings; no JSON `true`/`false` literals appeared |
| **`deploymentid` ↔ cert dir coupling** | still consistent — the `%AppData%\Roaming\EasyAntiCheat\prod-fn\<same GUID>\` directory exists and holds `easyanticheat_x64.eac` + `.metadata` as expected |
| **file mtime** | 2026-10-28 00:46:58 — matches the current Fortnite build install stamp; **not** rewritten by the launcher during normal use |

**Verdict: no schema drift.** The live `Settings.json` is byte-for-byte
the file META15 §3.2 recorded, and the on-disk environment around it
(presence of per-deployment `%AppData%\Roaming` directory, absence of
`Settings.json` there, three mutually-byte-identical pinned copies,
unchanged mtime) corroborates that no out-of-band rewrite has
occurred since the last Fortnite install.

---

## 7. `[inferred]` list

Only one field assignment carries residual inference, and it is
inherited from META15 (no new ambiguity introduced this harvest):

- `[inferred]` — nothing in this harvest.
  - Every value shown is read directly from on-disk bytes; every type
    is observed; every classification follows from the file being
    shipped in `Program Files` (read-only to non-elevated users,
    authored by Epic). Nothing in the schema required guessing this
    pass.

Residual inference still open from META15 (not re-opened here, listed
for continuity):

- META15 §3.4 inferred the launcher's parser as `strcmp`-style on the
  quoted-string value. That claim is from strings analysis in
  `36_launcher_and_easy_services.md` and `SVC_ALL_PLAINTEXT_STRINGS.md`,
  not from a live runtime trace. Still `[inferred]` until a dynamic
  trace is run (**out of scope** for this read-only harvest).

---

## 8. Supporting JSON

Machine-readable form at
`C:\Users\user\Downloads\eac\extract\live_settings_json_schema.json`
(same keys, same classifications, same hashes; scrubbed identically).

---

## 9. One-line summary

Live Fortnite `Settings.json` is a 352-byte, 10-key flat object,
byte-identical to the META15 §3 capture
(SHA-256 `F14B14F4…B4E46A4`); zero drift, zero new keys, zero type
changes, boolean-as-string invariant intact, `deploymentid` ↔ per-
deployment cert directory still coupled.
