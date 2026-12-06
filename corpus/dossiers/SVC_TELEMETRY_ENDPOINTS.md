# svc.exe — telemetry endpoints and event schema (byte-verified)

Found in `.rdata` of `EasyAntiCheat_EOS.exe` at offset ~0xafc00.

## HTTP endpoints

**Endpoint 1 — EOS SDK telemetry**:
```
https://api.epicgames.dev/telemetry/data/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=sdkevents
  &AppID=EOSSDK.AntiCheatExt.Service
  &SessionId=<SessionId>
```

**Endpoint 2 — Legacy EAC telemetry**:
```
https://datarouter.ol.epicgames.com/datarouter/api/v1/public/data
  ?AppVersion=1.0.0
  &AppEnvironment=Production
  &UploadType=eteventstream
  &AppID=easyanticheat
  &SessionId=<SessionId>
```

Both endpoints are Epic Games' event-telemetry service. Services
submit JSON event payloads over HTTPS.

## HTTP headers sent

- `User-Agent: Service/1.5.9` (also seen as `Easy Anti-Cheat EOS/1.0.0`)
- `Content-Type: application/json`

**`Service/1.5.9`** is the EAC service version string (byte-verified).

## Telemetry payload schema

JSON object with fields (keys byte-verified in .rdata):
- `entId` — entity ID (likely unique session identifier)
- `OSName` — operating system name
- `OSVer` — operating system version
- `BuildId` — EAC build identifier

## Event names (byte-verified prefix `AntiCheat.`)

- `AntiCheat.Generic.TestValue` — generic debug event for testing
- `AntiCheat.Error.Bugcheck` — BSOD / bugcheck report
- `AntiCheat.Error.BugcheckDe…` (truncated — likely
  `BugcheckDescription`)

These are the event names published to Epic's telemetry pipeline.
The `AntiCheat.Error.Bugcheck` event suggests svc reports **system
crashes (BSODs)** that may be caused by the driver or by cheat
software interfering with the kernel.

## OS info collection

svc reads this registry key to extract OS info for the `OSName` /
`OSVer` / `BuildId` fields:

```
SOFTWARE\Microsoft\Windows NT\CurrentVersion
```

This is the standard Windows build info location (reads
`CurrentBuild`, `ProductName`, `ReleaseId`, etc).

## Protocol summary

```
svc → [TLS, pinned cert] → https://api.epicgames.dev/.../v1/public/data
  POST
  User-Agent: Service/1.5.9
  Content-Type: application/json
  Body: {
    "entId": "...",
    "OSName": "Windows 11",
    "OSVer": "...",
    "BuildId": "...",
    "events": [
      { "name": "AntiCheat.Error.Bugcheck", "ts": "...", ... }
    ]
  }
```

## Implications

- **svc reports anti-cheat telemetry to Epic**: detections, errors,
  crashes.
- **Certificate-pinned TLS** (confirmed earlier) prevents MITM of
  this reporting channel. Cheat devs can't easily spoof/block it.
- **BuildId tracking**: Epic can correlate detections to specific
  Windows build revisions.
- **SessionId in URL**: each svc session gets a unique identifier,
  likely tied to the game launch.

## Reproducibility

```python
raw = open(r'C:\Users\user\Downloads\eac\EasyAntiCheat_EOS.exe', 'rb').read()
assert b'api.epicgames.dev/telemetry' in raw
assert b'datarouter.ol.epicgames.com' in raw
assert b'Service/1.5.9' in raw
assert b'AntiCheat.Error.Bugcheck' in raw
assert b'EOSSDK.AntiCheatExt.Service' in raw
```
