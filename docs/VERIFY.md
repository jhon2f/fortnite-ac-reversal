# Verifying claims in this repo

**Scope of reproducibility (review round 5 downgrade).** Byte-anchored
claims marked `VERIFIED` in [`STATUS.md`](STATUS.md) are re-derivable
from the shipped EAC + Fortnite binaries with the recipes below.
Everything else — `PARTIAL`, `RECONSTRUCTED`, `INFERRED`, `COMMUNITY`,
`UNRESOLVED`, `WAITING` — is **not** fully reproducible from this repo
alone. In particular:

- The **live named-pipe protocol** cannot be reproduced from the
  repository. No live-protocol tracer is included (see §3 below).
- The **capture directory** `corpus/captures/` is not populated with
  the per-session captures some claims would need.
- The `pbrules.bin` / `game.bin` artifacts are **missing** from the
  extracted artifact set (see `docs/57`).
- The current `a.dll` + `b.dll` byte-for-byte hashes are **not
  independently published here**; the pin is the PE TimeDateStamp
  plus prefix-SHA in `STATUS.md` row A.2–A.3.
- Some findings depend on **unpublished local research material**
  (chain dumps, VMP devirt traces, kernel-live sweeps on the
  reference host) that stays local because of OPSEC / size.

If your claim depends on one of the above, the right status is
`WAITING` / `UNRESOLVED` / `COMMUNITY`, not `VERIFIED`. Use the
recipes below only for claims that genuinely re-derive from the
shipped sample; do not interpret this doc as a repo-wide
reproducibility promise.

The rest of this file is the standing procedure for verifying one
claim at a time.

## 0. Prerequisites

Pin the sample:

- `EasyAntiCheat_EOS.sys` — `TimeDateStamp 0x6AFBE7DD` (2026-11-17 05:36:29 UTC), SHA256 `3eabcfe9…c5d2b`, 46,171,808 B.
- `EasyAntiCheat_EOS.dll` — Nov 17 2026 PE build (file-system mtime ~Nov 20 2026).
- `a.dll`, `b.dll` — Nov 17 2026 PE builds (TDS `2026-11-17 13:34:50 UTC`
  and `2026-11-17 13:40:14 UTC` respectively; file-system mtime ~Nov 20).
  See `STATUS.md` rows A.2 + A.3 and `pocs/README.md`
  "Sample-pin reconciliation" for the full table. The **Feb 2026 b.dll**
  is retained as a secondary RVA-layout reference only (export shape
  structurally stable since Feb); the current anchor is the Nov-17 PE.

If your pulled sample doesn't match the pin, record the new
TimeDateStamp + SHA256 in your issue when flagging a claim that
won't reproduce — most rotations shift offsets by ±1 cycle, not
behavior.

Install the tool versions in [`../TOOLS.md`](../TOOLS.md). Different
versions of NoVmp / Ghidra / IDA produce different VTIL output; cite
version drift when it changes the claim.

## 1. Byte-level RVA claims

Format in docs looks like:

> `b.dll` fn `0x1801cf9c0` emits the suspicious-DLL list.

Reproduction:

```powershell
dumpbin /DISASM:NOBYTES b.dll > b.disasm.txt
Select-String -Path b.disasm.txt -Pattern "0x1801cf9c0"
```

Or in Ghidra: open `b.dll`, Go To → `0x1801cf9c0`, confirm the
function body matches the dossier's description.

If RVA disagrees but the function body matches, the sample rotated —
log the delta and the dossier's authoritative version gets updated
in the next pass.

## 2. Hash-dispatch claims

Any claim of the form "N sites use the MurmurHash3-style finalizer
`0xFF51AFD7ED558CCD`" is reproducible via the enumerator in
[`../pocs/hash_dispatch/`](../pocs/hash_dispatch/):

```powershell
cd ..\pocs\hash_dispatch
python find_murmur_sites.py --target ..\..\sample\b.dll --constant 0xFF51AFD7ED558CCD
```

The script emits a CSV of every site. The dossier's count is the
`wc -l` of this CSV minus one (header). Current corpus pins:
1,176 driver sites, 1,973 b.dll sites.

## 3. Pipe-protocol claims

**Not reproducible from this repo alone.** This repository does **not**
ship a live-protocol tracer. The [`../pocs/eac-service-emu/`](../pocs/eac-service-emu/)
directory is a **server-side stub** that implements its own four-32-bit-field
wire format against anonymous test clients — it is not an EAC pipe tracer
and does not demonstrate the real service's framing. The `corpus/captures/`
path referenced in earlier drafts of this doc is not populated.

To reproduce a pipe-framing claim against the current build you need an
out-of-tree tracer (e.g. an RPCView / IPC-tracing frame hook on
`NtWriteFile` against the EAC service pipe handle, or an attached
WinDbg kernel-mode session logging `FltCreate`/`ZwWriteFile` on the
pipe FO). The authoritative pipe name for the current build is itself
unresolved — three variants appear across the corpus:

- `\\.\pipe\EasyAntiCheat_EOS` (service-emu PoC default)
- `\\.\pipe\EasyAntiCheat_<session-guid>` (docs/56, historical note)
- `\\.\pipe\EOS_EAC_<session>` (docs/62, cross-referenced from the
  EOS SDK convention)

None of the three is byte-anchored against the Nov-26-2026 FortniteClient
sample as of this audit. Treat every pipe-framing claim in this repo as
**reconstructed, not byte-verified**, and tag it `[inf]` or `[ext]`
rather than `[byte]` when citing.

## 4. Backend endpoint claims

**Scope of what the `curl -I` recipe below proves.** `curl -sI` against
the CDN root establishes **only**: (a) the DNS name resolves, (b) TLS
handshakes complete and the leaf cert chains to a well-known CA, and
(c) the server returns an HTTP status (usually a 403, 404, or
redirect at the root path — the specific status doesn't matter for
our purpose). It **does not** prove:

- That the specific endpoint path referenced in a claim actually
  accepts the documented request shape.
- That the authentication requirements the claim describes are
  correct.
- That the payload format on either direction matches the claim.
- That the backend behaviour (session scoping, rate limits, error
  codes) is what the claim says.

In other words, this check is **DNS + TLS + connectivity**, not
backend protocol verification. Full backend-protocol claims would
require authenticated session flows against an authorised test
sandbox (which this repo does not conduct — see `SECURITY.md`
"out of scope"). Keep endpoint-reachability claims separate from
endpoint-semantics claims in-doc.

Reachability check:

```bash
curl -sI https://modules-cdn.eac-prod.on.epicgames.com/
# → check SNI + cert chain + HTTP status
```

Cert chain details live in `docs/19_driver_signature_and_cert_chain.md`
and in `research/EAC_CRYPTO_PRIMITIVES.md`.

## 5. Driver IOCTL surface

Each of the 15 IOCTLs at `0x22E007 – 0x22E06B` is enumerable via:

```powershell
# Use the ioctl walker in corpus/tools/
python ioctl_walker.py --target EasyAntiCheat_EOS.sys
```

The walker emits the full handler table. Cross-check against
`docs/27_ioctl_handlers_full_walk.md`.

## 6. Confidence tier reminder

Every claim in this repo carries one of:

- `[byte]` — reproducible from the shipped sample with the procedure above.
- `[inf]` — inferred from behaviour (live traces, pipe captures, telemetry);
  the shape holds, specific bytes may rotate.
- `[ext]` — external source, cited inline.
- `[verify]` — external source, site-root anchored only (freshness
  unverified — reader decides).

If you find a `[byte]` claim that doesn't reproduce with the pinned
sample + pinned tool versions, open an issue tagged `repro:fail`.
If the pin itself rotated, open an issue tagged `pin:rotate` with
the new TimeDateStamp + SHA256 so the dossier can be updated.
