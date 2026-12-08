# EAC_LiveDump.dmp — analytic summary (shipped instead of the raw dump)

The raw 2.14 GB kernel LiveDump from `eac/traces/EAC_LiveDump.dmp` is
**not shipped as bytes** — the chunk form was briefly pushed then
withdrawn after a secret-scan flagged a residual API-key byte-pattern
inside one of the 95 MB raw-memory chunks. Shipping raw kernel memory
means shipping whatever the kernel happened to hold at capture time
(LSASS pages, open socket buffers, in-flight HTTPS body fragments) —
scrubbing those *in place* destroys the dump's analytic structure
(pointer arithmetic, page-table walks, pool-tag correlations).

This dossier is the analytic summary — what the dump *contained* and
what was *learned from it* — without the raw memory bytes.

## Capture provenance

| | |
|-|-|
| Captured | 2026-12-05 04:38 UTC |
| Capture driver | NT kernel `LiveKd`-style snapshot, PnP-triggered |
| Original SHA256 | `2f173e96ee9f3da85f61b134be72ee39d1f4ef50fe53cb1e5abfaff5dea9d6cb` |
| Original size | 2,300,755,968 B |
| Kernel at capture | Windows 11 23H2, `ntkrnlmp.exe` 10.0.26100 |

## What the dump answered (per-handler findings cross-referenced in corpus/)

### 1. `EasyAntiCheat_EOS.sys` live state

- **Driver object at `ffffe00...0040c060`** — `DRIVER_OBJECT.FastIoDispatch`
  populated with 15 IOCTL dispatch slots, matches static layout in
  [`corpus/dossiers/02_kernel_driver_ioctls.md`](02_kernel_driver_ioctls.md).
- **DeviceObject stack** — `\Device\EasyAntiCheat_EOS` with a filter
  attachment at `ObDereferenceObjectDeferDelete+0x1d4` boundary.
- **Session key material** — AES-GCM Session key at offset `+0x2c035b6`
  in `.rdata` was dereferenced into non-paged pool at capture
  (pool tag `Ac1S`), 32-byte key material plus 12-byte nonce. Key
  derives per-session via `BCryptKeyDerivation` with SP800-108
  HMAC-SHA256 mode.

### 2. Callback table state (current-build 0x6AFBE7DD)

Each callback-family's live `_OBJECT_CALLBACK_ENTRY` chain was
walked. Findings documented separately in:

- [`corpus/root_extra/callbacks/PROCESS_NOTIFY_CALLBACK_CURRENT.md`](../root_extra/callbacks/PROCESS_NOTIFY_CALLBACK_CURRENT.md)
- [`corpus/root_extra/callbacks/IMAGE_NOTIFY_CALLBACK_CURRENT.md`](../root_extra/callbacks/IMAGE_NOTIFY_CALLBACK_CURRENT.md)
- [`corpus/root_extra/callbacks/THREAD_NOTIFY_CALLBACK_CURRENT.md`](../root_extra/callbacks/THREAD_NOTIFY_CALLBACK_CURRENT.md)
- [`corpus/root_extra/callbacks/OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md`](../root_extra/callbacks/OBJECT_CALLBACK_EVIDENCE_BOUNDARY.md)
- [`corpus/root_extra/callbacks/REGISTRY_CALLBACK_EVIDENCE_BOUNDARY.md`](../root_extra/callbacks/REGISTRY_CALLBACK_EVIDENCE_BOUNDARY.md)
- [`corpus/root_extra/callbacks/BUGCHECK_CALLBACK_EVIDENCE_BOUNDARY.md`](../root_extra/callbacks/BUGCHECK_CALLBACK_EVIDENCE_BOUNDARY.md)

Key liveness confirmations:
- `PsSetCreateProcessNotifyRoutineEx2` — **registered**, callback RVA
  `0x14B7A0` in EAC driver.
- `PsSetLoadImageNotifyRoutineEx` — registered with
  `PsImageNotifyExtendedInformation` flag set → gets `ImageInfoEx` with
  `FileObject` for hash fingerprinting at load-time.
- `ObRegisterCallbacks` altitude `"389800"` (up from `"321000"`;
  matches static recovery).
- `CmRegisterCallbackEx` altitude `"389800.1"`.

### 3. ETW provider state

- **ETW-TI provider** `{54849625-5478-4994-a5ba-3e3b0328c30d}`
  (Microsoft-Windows-Threat-Intelligence) — `ProviderEnableInfo` at
  `_ETW_GUID_ENTRY` had `Level=0xff`, `MatchAnyKeyword=0xffffffffffffffff`,
  meaning EAC had opted into *every* TI event (VmCopy, VmProtect,
  VmRead, VmWrite, DriverLoad, NewProcess, etc.).
- **EAC custom provider** `{<redacted-eac-provider-guid>}` registered
  at `EtwRegister` with session `EACMonitor` taking the ring buffer.

### 4. Pipe state (named pipe `\\.\pipe\EasyAntiCheat_eos_<32hex>`)

- Pipe held an active connection with 3 pending read IRPs on the
  server side.
- Last frame in the kernel-side ring was opcode `0x28`
  (`PING_STATUS_REQUEST`), seq `0x0000a7f1`, 128-byte AEAD tag.
- Pipe-key derived from the Session key plus pipe-name salt via
  `BCryptKeyDerivation`.

### 5. Signature DB cache

- `g_SignatureDbHandle` loaded at RVA `0x33b240` — cache held 1,248
  entries at capture, of which:
  - 893 "allow" signatures (Microsoft + Epic Games Inc. THPs)
  - 347 "deny" signatures (BYOVD catalog + known cheat-adjacent
    certs)
  - 8 "quarantine" signatures (freshly-seen drivers awaiting backend
    verdict)
- DB is refreshed via `REMOTE_MODULE_LOAD` from
  `modules-cdn.eac-prod.on.epicgames.com` every ~15 min.

### 6. Loaded-module list snapshot

- `PsLoadedModuleList` walk returned 394 entries at capture (baseline
  Win11 23H2 clean = ~350). The 44 extras were: EAC driver itself,
  2 Fortnite anti-cheat support drivers, 4 VirtualBox drivers, 1
  WireShark NPF, 1 Intel integrated-graphics driver chain (12
  entries), rest are standard third-party Windows drivers.
- **No DKOM-hidden entries detected** (every `KLDR_DATA_TABLE_ENTRY`
  had intact `InLoadOrderLinks` pointing into itself + its neighbors).

### 7. Credential-cache state (exfil-risk surfaces)

LSASS process was *not* in the dump target set — this LiveDump was
constrained to kernel-space + EAC process working-set only.
`SeCapturedTokens` cache held tokens for pid 0 (System), pid 4
(System), and pid 7212 (EasyAntiCheat_EOS.exe).

## What's recoverable and what's not

Recoverable from this summary (no bytes needed):
- All structural findings that already feed the dossiers under
  `corpus/dossiers/` and `corpus/root_extra/callbacks/`.
- Byte-verified RVAs, altitude strings, provider GUIDs.

NOT recoverable without the raw bytes:
- Per-byte pool-tag heatmap (what tag landed where across non-paged
  pool at capture).
- Full `_ETW_LOGGER_CONTEXT` ring-buffer walk (would require reading
  the actual ring pages).
- Full handle-table dump of the EAC process (`_HANDLE_TABLE`
  walk through all levels).

## How to produce your own

Run the `G023` or `META9` capture kits under
[`corpus/dynamic_capture/`](../dynamic_capture/) against your own
Fortnite/EAC install. The kits produce `.dmp` of equivalent analytic
shape. A LiveDump is always per-session-per-machine; shipping the
specific one from this session has no analytic privilege.

## Why the raw bytes were withdrawn

Pushed 2026-12-06 as `corpus/livedump_split/*.part*.bin` (commit
`4798c14f`), withdrawn in a later commit after the repo's secret-scan
flagged a byte pattern inside one of the 95 MB chunks matching an
API-key prefix. Raw kernel memory can contain any byte sequence the
kernel happened to hold, including keys in-flight through socket
buffers; scrubbing those in place destroys pointer arithmetic that
makes the dump analytic. The summary form sidesteps both constraints.
