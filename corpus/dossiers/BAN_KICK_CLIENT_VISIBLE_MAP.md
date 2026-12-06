# Client-visible kick and ban evidence map

**Date:** 2026-12-05  
**Scope:** the captured Fortnite client, pinned EOSSDK, and public EOS contract.
Server-side detection scoring, account state, ban duration, and hardware-scope
decisions are not observable in these artifacts.

## Evidence tiers

| Tier | What is established |
|---|---|
| **Observed telemetry** | One captured client DataRouter event is `Core.PlayerKicked` with `KickReason=PartyKickPlayerCheating`. |
| **Pinned bytes** | Selected EOSSDK AntiCheat exports and their vtable slots are verified; the tested historical ban/printer strings are absent. |
| **Public SDK contract** | `RemovePlayer=1`; action reasons include client/backend violations, cooldown, temporary ban, and permanent ban. |
| **Host-game policy** | Fortnite emits a cheating-labelled kick event. The captured fields do not identify the triggering check or an EOS reason code. |
| **Server-side decision** | Not recovered: verdict rule, confidence/score, account/HWID scope, duration, delay/wave decision, or appeal state. |

## Observed kick record

The decrypted client telemetry contains exactly one matching record. Sensitive
session and identity values are intentionally omitted:

```json
{
  "EventName": "Core.PlayerKicked",
  "Platform": "Windows",
  "ProviderType": "Client",
  "GameState": "Athena_GameState_C",
  "PlaylistName": "Playlist_DefaultSquad",
  "PlaylistType": "BR",
  "KickReason": "PartyKickPlayerCheating"
}
```

Provenance: `extract/decode_telemetry.py` decodes DataRouter POST bodies from
`traces/EAC_Network_Trace.pcapng` using the local TLS key log;
`extract/extract_key_telemetry.py` selects key events. The aggregate extract also
counts `Core.PlayerKicked` once.

A recursive scan of `traces/EAC_Key_Telemetry.json` and
`traces/EAC_Telemetry_Events.json` found no other field/event names matching
`PlayerKicked`, `KickReason`, `Banned`, `Violation`, `Cooldown`, `Integrity`, or a
standalone `Ban` token. This is a negative for these bounded extracts, not proof
that such events never exist.

## What the kick does and does not prove

**Established:**

- The client emitted a kick telemetry event labelled `PartyKickPlayerCheating`.
- The event belongs to Fortnite's client-visible/DataRouter telemetry surface.
- It is distinct from a pre-launch refusal and from the SDK's numeric
  `EOS_EAntiCheatCommonClientActionReason` contract.

**Not established:**

- Which EAC driver, service, adll, or game check caused the kick.
- Whether the corresponding server action was `ClientViolation`,
  `BackendViolation`, a cooldown, or a temporary/permanent ban.
- Whether any persistent account or hardware action occurred.
- The exact game-server callback, network message, or host function that preceded
  this telemetry event.
- A general Fortnite policy from this single sample.

`PartyKickPlayerCheating` is a host-game string, not an EOS SDK enum member. It
must not be translated into a numeric action reason without a captured mapping.

## SDK enforcement boundary

The pinned client DLL exports
`EOS_AntiCheatClient_AddNotifyPeerActionRequired` at VA `0x180E74DA0`, vtable
`+0x20`, and `EOS_AntiCheatClient_AddNotifyClientIntegrityViolated` at
`0x180E74F40`, vtable `+0x40`. The server-side
`EOS_AntiCheatServer_AddNotifyClientActionRequired` wrapper is at `0x180E75880`,
vtable `+0x10`.

These exports establish available integration surfaces only. A server callback
about a client, a client callback about a remote peer, and Fortnite's later
`Core.PlayerKicked` telemetry are separate observations. No dynamic trace in this
corpus joins them into one causal chain.

See `BAN_PAYLOAD_CARVE.md` for the byte checks, official enum sources, callback
layout, and correction of the NetProtect/UnprotectMessage conflation.

## Host-linkage capture boundary

`HOST_KICK_STATIC_SURFACE.md` records the current packed Fortnite image hash and
zero plaintext kick-string hits, plus the bounded EOSSDK `KickReason` negative.
A live attempt obtained a process handle but all 8,964 sampled memory reads and
module enumeration failed with Win32 5. No host-function mapping was recovered.
The capture tool now reports this access-denied cause correctly instead of a
misleading missing-module error.

## Remaining evidence required

1. A same-session game-side trace linking an inbound action/kick path to the
   emitted `Core.PlayerKicked` event, with sensitive identities redacted.
2. A captured host mapping from SDK action/reason fields to Fortnite kick/error
   presentation; absent that, the mapping remains unknown.
3. Backend or authoritative account-enforcement evidence for bans, durations,
   hardware scope, and delayed/wave decisions. Client binaries cannot supply
   this server-side logic.

## Reproduction

```powershell
cd C:\Users\user\Downloads\eac
python extract/audit_ban_kick.py --live-eossdk "C:\Program Files\Epic Games\Fortnite\FortniteGame\Binaries\Win64\EOSSDK-Win64-Shipping.dll"
```

Verified result: pinned hash/export/wrapper checks pass, one sanitized kick is
found, and all tested historical printer/ban strings are absent from both pinned
and current installed SDK copies. Output is sanitized to exclude session and
account identifiers.
