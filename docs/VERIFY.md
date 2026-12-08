# Verifying claims in this repo

Every byte-anchored claim in this repo is re-derivable from the
shipped EAC + Fortnite binaries. This doc is the standing procedure
for verifying one.

## 0. Prerequisites

Pin the sample:

- `EasyAntiCheat_EOS.sys` — `TimeDateStamp 0x6AFBE7DD` (2026-11-17 05:36:29 UTC), SHA256 `3eabcfe9…c5d2b`, 46,171,808 B.
- `EasyAntiCheat_EOS.dll` — Nov 20 2026 build.
- `a.dll`, `b.dll` — Feb / Nov 2026 pins; see
  `research/EAC_SOURCE_BINARIES_MANIFEST.md` for full table.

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

Any claim about pipe framing / opcodes / handshake is reproducible via
the pipe tracer in [`../pocs/eac-service-emu/`](../pocs/eac-service-emu/).
Cross-reference against the live pipe captures under `corpus/captures/`.

The service exposes `\\.\pipe\EasyAntiCheat_EOS`; attach with the
tracer during a Fortnite launch, capture the handshake, diff against
`docs/56_pipe_protocol.md`.

## 4. Backend endpoint claims

Any claim naming a host under `api.epicgames.dev` /
`modules-cdn.eac-prod.on.epicgames.com` / `account-public-service-prod.ol.epicgames.com`
is live-verifiable via `curl`:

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
