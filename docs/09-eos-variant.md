# 09 — EOS variant delta

**Last audit:** 2026-12-05. Byte-verified against installed-Fortnite-on-reference-host corpus (cycles 1-3). Live driver pin `EasyAntiCheat_EOS.sys` SHA256 `3eabcfe9…c5d2b`, TimeDateStamp `0x6AFBE7DD` (2026-11-20 20:06:21 UTC), 46,171,808 B.

`EasyAntiCheat_EOS.*` is architecturally similar to classic EAC — if you've reversed classic, reversing EOS is maybe 30% additional work for the deltas. This doc is the diff.

---

## What changed

### Driver

`EasyAntiCheat_EOS.sys` live image is 46,171,808 B (SHA256 `3eabcfe9…c5d2b`, TDS 2026-11-20). Byte-verified IOCTL surface (cycle 1 G019 + G005 kit) is **15 IOCTLs in the range `0x22E007..0x22E06B`, all METHOD_NEITHER**. Only two codes are byte-anchored by semantic right now; the rest still need a live game + WinDbg dynamic kit to resolve handler shape.

| IOCTL code | Semantic (as byte-verified) | Status |
|-|-|-|
| `0x22E043` | `Nt*VirtualMemory` arbitrate channel (log-and-override; 40-byte record in/out). Called from each of the 8 stub trampolines in `eac_usermode_<rand>.dll`. | Byte-verified cycle 1 G010 |
| `0x22E007..0x22E06B` (13 others) | Shape not yet byte-anchored | Handler decode pending dynamic kit |

> *Correction vs. prior community notes:* `0x22E043` was previously described as an inline/constant-reply probe; it is in fact the `Nt*VirtualMemory` arbitrate channel. The community IOCTL-name table (`READ_MEM`, `GET_VAD`, `PATTERN_SCAN`, `CALLBACK_DUMP`, `PHYS_READ`, etc.) carried over from classic-EAC reversing is **[unverified against current corpus]** for the EOS variant — the names are a reasonable priors list but not one of them except `0x22E043` has been bound to a specific code in the EOS driver's dispatch table yet. Treat it as a hypothesis map, not a fact map.

### Transient kernel loader, persistent user-mode service

The kernel driver and the user-mode service are two separate things, and that distinction trips people up:

- **Kernel service `EasyAntiCheat_EOSSys` does NOT exist in the registry at rest** (live-verified cycle 3). The `.sys` file sits on disk inside the Fortnite install, and the user-mode service calls `NtLoadDriver` at game launch, then unloads at game exit. There is no `CurrentControlSet\Services\EasyAntiCheat_EOSSys` key between runs.
- **User-mode service `EasyAntiCheat_EOS` DOES persist** (live-verified cycle 3): `WIN32_OWN_PROCESS`, 32-bit (`IMAGE_FILE_MACHINE_I386` = `0x14C`), `SERVICE_DEMAND_START`, `LocalSystem`. `PROTECTION_LEVEL=NONE` (not PPL), `SERVICE_SID_TYPE=NONE`, `RequiredPrivileges` empty, `FailureActions` empty, default-inherited ACL.
- **SCM SDDL has a non-default ACE** `(A;;RPWPRC;;;WD)` granting Everyone `SERVICE_START + SERVICE_STOP + READ_CONTROL` — which is why the Epic Launcher can start it without a UAC prompt, and why `sc stop EasyAntiCheat_EOS` works from an unelevated prompt.

So `sc query EasyAntiCheat_EOS` **does** return state for the user-mode service; it just won't tell you whether the kernel driver is currently loaded. For that you want `!drvobj` in WinDbg or an `NtQuerySystemInformation(SystemModuleInformation)` walk.

Persistent cross-reboot anchors under `HKLM\SOFTWARE\WOW6432Node\EasyAntiCheat_EOS` (live-verified cycle 3):

- `ErrRpt_LastInitInfo1` — last driver kernel VA (survives reboot).
- `ErrRpt_LastInitInfo2` — loaded driver image size.
- `Attestation\QuoteKeyStatus = 0x2` — TPM AIK provisioned.
- `Attestation\QuoteKeyStatusCode = 0x0` — `TPM_RC_SUCCESS`.

### Symbolic link + device name

- EOS driver's user-visible DOS-device name is `\\.\EasyAntiCheat_EOS` (byte-verified cycle 1 G010 — `CreateFileW` call inside the usermode stub's IPC dispatcher at VA `0x180002902` opens this path per IOCTL).
- Classic uses `\\DosDevices\\EasyAntiCheat → \\Device\\EasyAntiCheat_<random>` [unverified against current corpus — prior community note].

### ObCallbacks altitude

Different number from classic (picked so both can be loaded simultaneously for games that integrate both). Exact altitude value is **[unverified against current corpus]** — not resolved in the driver register-callback path yet.

### Pipe name

Historical community notes record:

- Classic: `\\.\pipe\EasyAntiCheat_<session>`
- EOS: `\\.\pipe\EOS_EAC_<session>`

[unverified against current corpus — carried over from prior community notes]. The primary kernel↔user IPC in the EOS variant observed on-host is the `\\.\EasyAntiCheat_EOS` IOCTL channel (above), not a named pipe; pipe usage, if any, is between the user-mode service and the game process and has not been byte-anchored.

---

## Transport

Through the EOS SDK.

- **Endpoint:** `api.epicgames.dev` (public EOS-SDK transport endpoint).
- **Pin set:** two tables at runtime — (a) a baked-in SPKI-SHA256 table inside the agent DLL used for direct `*.easyanticheat.*` / backend-telemetry pins (same mechanism described in [04 — kernel-user bridge § Part 8](04-kernel-user-bridge.md) and [08 — agent DLL § IAT protection via name hashing](08-agent-dll.md)), and (b) a second table carried inside the EOS SDK `.rdata` used for `api.epicgames.dev` and other `*.epicgames.dev` endpoints that the EOS transport owns. The symbol-name anchors below (`EOS_HTTP::VerifyPeerCertificate`, `EOS_Platform_Tick`, `EOS_HTTPClient_Impl::OnHandshake`) are **[unverified against current corpus — carried over from prior community notes]**; EOSSDK-Win64-Shipping.dll has no stripped-symbol xrefs, and the live installed EOSSDK build on the reference host is post-2026-11-26 and has drifted from the pinned community reference. The xref-by-string-constant approach for locating pin table (b) is still structurally sound; the specific internal method names are the unverified part.
- **No legacy `easyanticheat.net` endpoints.**

The pin-patching technique is the same (`memcmp` → `mov al, 1; ret`); only the location differs from classic. Agent-baked pins (table a) still live where [04](04-kernel-user-bridge.md) and [08](08-agent-dll.md) describe them; EOS-SDK pins (table b) are what this section is about.

---

## What stayed the same

For completeness, so you know where to re-use your classic reversing:

- All kernel callbacks + semantics (`PsSetCreateProcessNotifyRoutineEx`, thread, image, `ObRegisterCallbacks`, `CmRegisterCallbackEx`).
- Handle-strip mechanism + strip masks.
- VAD walker approach (same `EPROCESS` offsets, same lock acquisition).
- Module / VAD diff logic.
- Rules engine file format (same `pbrules.bin` layout — see [06 — pbrules.bin § Layout](06-rules-bin.md)).
- Window scanner / overlay detection.
- Hook detector (with the same bundled baseline approach).
- Integrity timer + jittered interval.

---

## Things specific to EOS SDK integration

### EOS SDK handle propagation

EOS Anti-Cheat Client is exposed through:

```c
EOS_HAntiCheatClient EOS_Platform_GetAntiCheatClientInterface(EOS_HPlatform);
```

Classic EAC has its own C API that doesn't go through this handle pattern. If the game integrates via EOS SDK, the exports exposed by `EasyAntiCheat_EOS_x64.dll` match the public EOS AntiCheat Client interface signatures — the PoC in [13](13-eac-emulation.md) targets this interface.

### Trust level

EOS has an `AntiCheatTrustLevel` concept exposed via:

```c
EOS_NotificationId EOS_AntiCheatClient_AddNotifyMessageToClient(
    EOS_HAntiCheatClient, const EOS_AntiCheatClient_AddNotifyMessageToClientOptions*,
    void* ClientData, const EOS_AntiCheatClient_OnMessageToClientCallback NotificationFn);
```

(Callback registration in the EOS AntiCheat Client SDK uses the `AddNotify*` family, not `Set*Callback`. The companion `EOS_AntiCheatClient_AddNotifyMessageToPeer` registers peer-directed message notifications for server-authoritative sessions.)

Peers in a session carry a trust level the local EAC assigns (based on its judgments of them) and that server policy can act on. Reversing the trust propagation is part of understanding why "I got shadow-banned for joining a lobby with a cheater" happens — trust is transitive in some configs.

---

## Running EOS variant in a research VM

Same cautions as classic (see [14 — workflow](14-workflow-and-checklist.md)) but with one addition: `sc stop EasyAntiCheat_EOS` *does* work — it stops the user-mode service — but it does **not** unload the kernel driver, because the driver isn't a persistent kernel service in the first place (see § Transient kernel loader, persistent user-mode service above). The driver is loaded via `NtLoadDriver` at game launch and unloaded on game exit.

If you want to examine the driver at rest, copy the `.sys` from the Fortnite install's `EasyAntiCheat_EOS\` directory (on the live reference host that is `...\FortniteGame\Binaries\Win64\EasyAntiCheat\EasyAntiCheat_EOS.sys` — the containing folder has a mix of launcher binaries, driver, and `Settings.json`) before the game ever launches. Once Fortnite launches the EOS variant, it loads the driver; on game exit the driver unloads, but the file on disk may have been swapped if EAC's auto-update ran. Settings live alongside at `...\FortniteGame\Binaries\Win64\EasyAntiCheat\Settings.json` (352 B, 10 flat string-typed keys, live-verified cycle 3) — **not** under `%AppData%`.

---

**Next:** [10 — Cleaner & ban traces](10-cleaner-ban-traces.md)
