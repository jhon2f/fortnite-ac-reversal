# EOSSDK anti-cheat internals — byte-verified log strings

Byte-verified string hunt in `EOSSDK-Win64-Shipping.dll` revealed the
complete internal log trace catalog of EAC's SDK implementation.

## Message task types (CC* codes)

Server-side anti-cheat uses message task-type abbreviations:
- **CCKE** — likely "Client Challenge Key Exchange"
- **CCKET** — "Client Challenge Key Exchange Timeout"
- **CCRT** — "Client Challenge Response Timeout" (remote auth)
- **CCTT** — "Client Connection Trust Timeout"

## Internal result codes observed in log strings

From `[ReceiveMessageFromClient]` paths:
- `Corrupted data received and discarded`
- `Message too large`
- `Internal data corruption`
- **`Internal token mismatch`** — cryptographic token validation failed
- `Packet flow mismatch` — sequence/ordering check failed
- `Client Integrity Violation` — the cheat-detection path
- `NullClient` — null-client mode (bypass)
- `Unexpected result code`

## Session modes

`[BeginSession-%03i] Mode: %i` — there are multiple session modes:
- Client-side modes (dedicated server vs peer-to-peer?)
- Server-side has `bEnableGameplayData: %i` flag

## Authentication flow (inferred)

### Client
```
BeginSession(LocalUserId, AccessToken, PlatformUserId)
  → requires Connect login first ("Invalid LocalUserId. Verify that an
    EOS Connect login session is active and has not expired.")
```

### Server
```
BeginSession(ServerName, RegisterTimeout, bEnableGameplayData)
  → called from single thread (enforced)
  → RegisterClient(ClientHandle, ClientType, ClientPlatform, AccountId_...)
    → each client gets its own CCRT (challenge-response) timeout
  → SetClientDetails + SetClientNetworkState + SetGameSessionId
```

### Peer (P2P mode)
```
RegisterPeer(Handle, ClientType, ClientPlatform, AuthenticationT...)
  → "Token validation failed for peer: %p"
  → "Discarded data from peer: %p"
  → "Queuing kick event for peer: %p, reason: %i"
```

## Enforcement actions

- **Kick**: `[QueuePeerKickEvent] Queuing kick for peer: %p, reason: %i`
- **Temporary ban** with expiration:
  - `[ApplyLocalTemporaryBan] AccountId: %s has been temporarily banned, ban expires in %s`
  - `[ApplyLocalTemporaryBan] AccountId: %s has had their temporary ban extended, ban ex...`
- **Action required callback** (to game):
  - `[ClientActionRequired] Client: %p Action: %i ActionReason: %i Details: %s`

## Backend communication

The SDK talks to an Epic backend for authoritative anti-cheat decisions:
- `Backend message request completed`
- `Backend responded with ServiceUnavailable. Waiting %u ms (%f seconds) before query...`
- `Backend responded with unexpected error`
- `Received backend info message: %s`
- `QueryServiceStatus backend API called too many times, throttling.`
- `SendClientMessage backend API called too many times, throttling.`

### Service availability status
- `Service status updated. PreviousKicksEnabledValue: %i NewKicksEnabledValue: %i`
- `Anti-cheat service disabled on backend.`
- `Deferring client action due to service or backend status.`

This is the **backend kill switch** — Epic can disable kicks server-side.

## Thread-safety enforcement

Multiple error paths:
- `EOS_AntiCheatServer_BeginSession called from unknown thread. One thread must be used to interact with all...`
- Same for `EndSession`, `RegisterClient`, `UnregisterClient`,
  `ReceiveMessageFromClient`, `SetClientDetails`,
  `SetGameSessionId`, `SetClientNetworkState`

**All anti-cheat API calls must come from a single dedicated thread.**
This is enforced client-side AND server-side. Thread-id check is done
on every call.

## Null-client fallback paths in EOSSDK itself

- `Anti-cheat client not available, using null client`
- `Anti-cheat client not available. Verify that the game was started
   using the anti-ch...` (truncated at "anti-cheat launcher")
- `Anti-cheat client not available. Result code %i (%s).`

So EOSSDK itself falls back to null-client if EAC can't initialize.
Three distinct unavailable paths: no message, verify-launched-via-launcher,
numeric result code.

## Rate limiting

Two throttling cases:
- `QueryServiceStatus backend API called too many times, throttling.`
  (both client + server versions)
- `SendClientMessage backend API called too many times, throttling.` (server)

This prevents rogue games from DoSing the Epic backend.

## Notification system

The SDK implements a publisher-subscriber for events:
- Each `AddNotify*` returns a `NotificationId` (u64)
- `NotificationId=[%llu]` logged on every bind
- `Attempted to remove a handler with an invalid notification id` — error
- `Attempted to remove a handler that was not bound` — error
- `No handler has been bound with AddNotifyMessageToServer` — client
  must bind message-handler BEFORE `BeginSession`
- Multiple handlers:
  - AddNotifyMessageToPeer (client P2P)
  - AddNotifyMessageToServer (client CS)
  - AddNotifyPeerActionRequired (client P2P)
  - AddNotifyPeerAuthStatusChanged (client P2P)
  - AddNotifyClientIntegrityViolated (CHEAT DETECTED!)
  - AddNotifyMessageToClient (server)
  - AddNotifyClientActionRequired (server)
  - AddNotifyClientAuthStatusChanged (server)

## PollStatus mechanism

- `PollStatus: Called with NotifyClientIntegrityViolated present, the callback replace...`
- `PollStatus: Cached Violation with Type: %i Message: %s`
- `[PollStatusInternal] Could not enqueue the cached violation`
- `[PollStatusInternal] Client Violation with Type: %i Message: %s, len: %i`
- `The message provided by the client-side exceeded our capacity.`
- `Calling the ClientIntegrityViolated callback with violation information.`

So violations are captured, cached, and delivered via PollStatus OR
via the ClientIntegrityViolated callback (if registered).

## Violation types

`PollStatus: Cached Violation with Type: %i Message: %s`

Each violation has:
- Type (int enum)
- Message (string, bounded capacity)

The type enum is not visible in strings but corresponds to the
documented EOS SDK `EOS_EAntiCheatCommonClientViolationType` enum
which includes: Invalid, IntegrityCatalogNotFound, IntegrityCatalogError,
IntegrityCatalogCertificateRevoked, IntegrityCatalogMissingMainModule,
CorruptedNetworkMessageFlow, etc.

## Full EOSSDK export count summary (1,086 exports)

| Category | Count |
|----------|-------|
| EOS_TextChatClient | 64 |
| EOS_PartiesInternal | 63 |
| EOS_Platform | 57 |
| EOS_AntiCheatClient | 27 |
| EOS_AntiCheatServer | 28 |
| EOS_Lobby | 46 |
| EOS_RTCAudio | 42 |
| EOS_Ecom | 41 |
| EOS_UI | 41 |
| EOS_InventoryItem | 40 |
| EOS_Connect | 39 |
| EOS_Matchmaking | 36 |
| EOS_Sessions | 33 |
| EOS_K3S | 28 |
| EOS_Auth | 23 |
| EOS_CustomInvites | 23 |
| EOS_Audio | 22 |
| EOS_Achievements | 21 |
| EOS_GameClips | 21 |
| EOS_Presence | 21 |
| EOS_RTCAudioModeration | 21 |
| ... | ... |

## Fortnite + EAC integration model (byte-verified)

```
Game startup
  └── FortniteClient-Win64-Shipping_EAC_EOS.exe (launcher)
        ├── Loads EasyAntiCheat_EOS_Setup.exe (installs service if needed)
        ├── Downloads EAC modules from modules-cdn.eac-prod.epicgames.com
        ├── Verifies module signatures via OpenSSL CMS
        ├── Acquires EasyAntiCheatLauncherSemaphore
        └── Launches FortniteClient-Win64-Shipping.exe
              ├── TLS callback @ 0x15e4f4800 unpacks game code
              │   (builds API names on stack byte-by-byte)
              └── Game code:
                    ├── Loads EOSSDK-Win64-Shipping.dll (this binary)
                    ├── EOS_Platform_GetAntiCheatClientInterface
                    ├── Binds notification handlers:
                    │   - MessageToServer
                    │   - MessageToPeer
                    │   - PeerActionRequired
                    │   - PeerAuthStatusChanged
                    │   - ClientIntegrityViolated  ← CHEAT CALLBACK
                    ├── EOS_AntiCheatClient_BeginSession(LocalUserId, AccessToken)
                    ├── For each outbound network message:
                    │   └── ProtectMessage → wrap in EAC envelope
                    ├── For each inbound:
                    │   └── UnprotectMessage → unwrap/verify
                    ├── Every tick: PollStatus
                    └── If violation detected → ClientIntegrityViolated
                        fires → game responds (log out, show message)

Server side (dedicated server or peer-to-peer)
  ├── EOS_Platform_GetAntiCheatServerInterface
  ├── BeginSession(ServerName, RegisterTimeout, bEnableGameplayData)
  ├── For each connecting player:
  │   ├── RegisterClient(ClientHandle, ClientType, Platform, AccountId)
  │   ├── SetClientDetails + SetClientNetworkState
  │   └── (Challenge-response auth via CCKE/CCRT tasks)
  ├── Every game tick/event:
  │   ├── LogPlayerTick(...)
  │   ├── LogPlayerUseWeapon(...)
  │   ├── LogPlayerUseAbility(...)
  │   ├── LogPlayerTakeDamage(...)
  │   └── LogPlayerSpawn / LogPlayerDespawn
  └── If backend decides player cheated:
      └── NotifyClientActionRequired(Client, Action=kick/ban,
            ActionReason, Details) fires
```

## Files analyzed

- `EOSSDK-Win64-Shipping.dll` (45.6 MB)
- `FortniteClient-Win64-Shipping_EAC_EOS.exe` (5.2 MB)
- `FortniteClient-Win64-Shipping.exe` (508 MB, packed — static analysis blocked)
