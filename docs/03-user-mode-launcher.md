# 03 — User-mode launcher (`EasyAntiCheat_EOS.exe`, current)

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1–3). Driver TDS 2026-11-20, FortniteClient_EAC_EOS.exe signed 2026-11-26, EOSSDK latest signed 2026-11-09.

Thin bridge between the Fortnite launcher, the EAC service, the driver, and the game. Its job is to spawn the game with the EAC forwarder stub (`EasyAntiCheat_EOS_x64.dll` on disk) preloaded, open a named pipe for the agent, and forward messages. The real scanner (`b.dll`) is **not** the on-disk forwarder — it is decrypted from a service-held ciphertext blob and manual-mapped into the game process by the EAC service at runtime (`bdll is unsigned` per cycle 2 META10 toolchain audit). See [04 — User-mode agent, Part 2](04-user-mode-agent.md) and Part 7.5.

> Naming note: older docs (and the pre-EOS architecture) refer to `EasyAntiCheat.exe` / `EasyAntiCheat_x64.dll`. Current builds (as of the 2026-11-26 Fortnite client signing) ship as `EasyAntiCheat_EOS.exe` / `EasyAntiCheat_EOS_x64.dll`. The user-mode service's internal PE name is `EAC_EOS.exe` (cycle 2 G016 — resolver fn 0x431F50, caller 0x424D5E). Where this doc says `EasyAntiCheat_EOS_x64.dll`, treat it as the on-disk forwarder stub, not the real scanner.

> Launcher signing anomaly (cycle 2 META10): the launcher PE carries a **20d 18h delay** between its `TimeDateStamp` and its Authenticode timestamp — an unusually long gap that is flagged but not explained. Current leaf cert is "Epic Games Inc." (THP `3CD980E3BACD8FB6FB3F532AFF62753FB7DE47A8`, NotBefore 2026-02-02, NotAfter 2029-02-01), issued by DigiCert G4 CodeSigning CA1, CAB-F EV policy OID `2.23.140.1.3`. Prior community notes claiming a current "EasyAntiCheat Oy" leaf for this binary are refuted — that cert only still lives on `EasyAntiCheat_EOS_Setup.exe` (expired 2026-10-29, Authenticode-timestamp-valid).

Not where you spend most of your reversing time — but you need to understand the launcher because it holds the session-token chain that authenticates the agent to the driver.

---

## argv parsing

[unverified against current corpus — carried over from prior community notes]

- `argv[1]` — session token. Short-lived signed blob issued by `FortniteLauncher.exe`. Reported to contain expected game executable hash, timestamp, nonce. Signing authority and exact layout are not byte-verified in the current corpus.
- `argv[2]` — path to the game exe.
- `argv[3]` — the game's own command line (passed through).

---

## Flow

```
wmain:
  1. OpenSCManager + OpenService + StartService("EasyAntiCheat_EOS")
     wait for SERVICE_RUNNING
     (SCM SDDL carries a non-default (A;;RPWPRC;;;WD) ACE granting
      Everyone SERVICE_START + SERVICE_STOP + READ_CONTROL — this is
      how the Epic Launcher starts the service with no UAC prompt.
      Service is WIN32_OWN_PROCESS, 32-bit (WOW64=0x14C), DEMAND_START,
      LocalSystem, PROTECTION_LEVEL=NONE — cycle 3 live.)
  2. CreateFile("\\.\EasyAntiCheat_EOS"), probe with HEARTBEAT
     (Device name byte-confirmed from usermode-stub IPC dispatcher
      at VA 0x180002902, cycle 1 G010.)
  3. CreateNamedPipe("\\.\pipe\EasyAntiCheat_<guid>", ...)
       message-mode, overlapped, REJECT_REMOTE_CLIENTS
       [unverified — community-level claim, not byte-anchored in current corpus]
  4. CreateProcess game in CREATE_SUSPENDED
  5. inject the EAC forwarder stub (EasyAntiCheat_EOS_x64.dll) via
       VirtualAllocEx + WriteProcessMemory + CreateRemoteThread
       thread start = LoadLibraryW, arg = remote wchar path
       (this is the forwarder only — the real scanner is NOT loaded here;
        the EAC service decrypts its ciphertext blob and manual-maps it
        into the game later, with no LDR entry — see 04 Part 2)
  6. ResumeThread on the game's main thread
  7. ConnectNamedPipe, wait for the agent to come up and HELLO
  8. run the pipe server loop until the game exits
```

### Current-build injection hedge

Current builds also carry a secondary injection path using `NtCreateThreadEx` with a slightly different attribute list, as a hedge against `CreateRemoteThread` being filtered by third-party endpoint products. Both paths resolve to the same semantic: load the **forwarder stub** (`EasyAntiCheat_EOS_x64.dll`) in the game process before resume. The real scanner never goes through `LoadLibrary` on either path — it is decrypted and manual-mapped by the service after injection (see [04 Part 2](04-user-mode-agent.md)), which is why DllMain-triggered thread-creation heuristics never fire on the scanner itself.

---

## Why the injection method is boring on purpose

EAC could use any number of exotic injection techniques and has historically flirted with some. What ships is `LoadLibrary`-via-`CreateRemoteThread` because the trust isn't in the injection method — it's in the **session token handoff**.

The chain (community-reported model, exact crypto not byte-anchored in current corpus):

1. `FortniteLauncher.exe` signs a session token with an Epic key.
2. The token is passed via argv to `EasyAntiCheat_EOS.exe`.
3. `EasyAntiCheat_EOS.exe` appends it to the game's command line.
4. The game's main thread starts, the forwarder stub is injected, agent reads the token from `GetCommandLineW()`.
5. Agent presents the token back to the launcher's pipe server during `HELLO`.
6. Launcher validates the token against a pinned Epic pubkey.

Only an agent-inside-the-real-game can present a valid token because only the real `FortniteLauncher.exe` can mint one, and tokens include a short-lived timestamp so you can't replay.

This is why "inject your own code alongside `EasyAntiCheat_EOS_x64.dll`" doesn't just-work from an interoperability standpoint. Your injected code can run, but it can't produce the signed token the agent needs to reach the driver. Without driver IOCTLs (the arbitrate channel `0x22E043` plus the 14 other METHOD_NEITHER codes in `0x22E007..0x22E06B`, cycle 1 G019), the agent can't do its own scans either — you'd end up with a broken session the backend rejects immediately.

---

## Pipe server loop

Once the pipe is up and the agent has `HELLO`'d:

- Read framed messages from the agent.
- Dispatch by opcode (see [05 — pipe protocol](05-pipe-protocol.md)).
- Forward telemetry messages over a second named pipe to the **EAC service** (`EasyAntiCheat_EOS.exe` / internal PE `EAC_EOS.exe`), which owns the outbound libcurl + mbedTLS socket to the backend (see [04 Part 7.5](04-user-mode-agent.md)). TLS 1.2 PRF-label constants are byte-verified in `a.dll` (cycle 2 G014), consistent with that TLS stack living inside the scanner / service process trust boundary — not in this launcher.
- Forward `RULES_UPDATE` / `REMOTE_MODULE_LOAD` push messages from the backend (relayed back through the service) down to the agent.

The launcher is dumb — it doesn't inspect pipe payloads semantically. It's a demuxer between the agent and the service pipe, and a watchdog on the agent (if `HEARTBEAT` goes stale, it reports). The outbound TLS 1.2 session lives in the service process, not in the launcher and not in the agent.

---

## The launcher's own self-integrity

The launcher checks its own `.text` on startup (same pattern as the agent and driver do — driver minifilter registration byte-verified at `0x140311e00`, cycle 2 G009), and the on-disk forwarder (`EasyAntiCheat_EOS_x64.dll`) is validated before injection. The exact hash algorithm and where the reference digest is stored inside the launcher are not byte-pinned in the current corpus; the community-observed behavior is that **replacing `EasyAntiCheat_EOS_x64.dll` with a modified copy causes the launcher to refuse to launch the game**.

Note that this check only covers the on-disk forwarder — the real scanner image never touches disk as a loadable file; it's manual-mapped by the service from a decrypted in-memory ciphertext blob (see [04 Part 7.5](04-user-mode-agent.md)), so its integrity is enforced by the service, not by this launcher hash-check. The ciphertext primitive is behind a VMProtect stub at `0x18221a000` in `a.dll` — prior claims of "AES Rcon at `0x1800f3ee0` / `0x1800f3f38`" are byte-refuted (those sites are power-of-2 / saturating bitmask tables, cycle 2 G014).

For interoperability research (DMCA §1201(f) / EU Directive 2009/24/EC Art. 5(3)/6), the direct-launch path — running `FortniteClient-Win64-Shipping_EAC_EOS.exe` outside the EAC launcher — is documented in [13 — EAC emulation](13-eac-emulation.md).

---

**Next:** [04 — User-mode agent](04-user-mode-agent.md)
