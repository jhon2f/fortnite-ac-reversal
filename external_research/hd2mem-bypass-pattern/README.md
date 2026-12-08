# Helldivers 2 memory kit (new machine)

Everything needed to read (and write) memory of a running Helldivers 2 process on
a fresh Windows machine. Run them in order. All of them require
administrator rights; they ask for elevation themselves via UAC.

## Contents

| File | Purpose |
|---|---|
| `1-PREPARE.cmd` | turns virtualization / VBS off, then offers a reboot |
| `2-MEMORY.cmd` | starts one console session or preserves an existing session |
| `3-RESTORE.cmd` | turns protection back on and reboots |
| `hd2mem.exe` | the console tool (already included) |
| `SHA256SUMS.txt` | checksum of `hd2mem.exe` |
| `lib\Start-Session.ps1` | session runner used by `2-MEMORY` |
| `lib\Protection-State.ps1` | snapshot/restore of the protection settings |
| `RECOVERY.md` | what to do if the machine does not boot |
| `lib\Pipe-Broker.ps1` | shared pipe broker, command validation and fault handling |
| `lib\Broker-Reliability.ps1` | atomic status publication and bounded file acquisition |
| `lib\Broker-Storage.ps1` | command logs and capture maintenance |
| `lib\Memory-Console.ps1` | shared launcher lifecycle and session discovery |
| `lib\Session-Lifecycle.ps1` | concurrent-launch lock and per-boot launch record |

Expected checksum:

```
Get-FileHash .\hd2mem.exe -Algorithm SHA256
# 75F4AD7974F5AE269CF7757CB2FA64BEAF596704F95EC7AD18E39B60E291F1B1
```

The game is a normal Steam installation. The addresses and offsets used in the
research reports belong to build `26568081`; other builds need fresh offsets.

## Step 1 вЂ” disable virtualization, reboot

Double-click **1-PREPARE.cmd**, accept the UAC prompt.

What it changes:

- `bcdedit /set {current} hypervisorlaunchtype off`
  (`vsmlaunchtype` is deliberately never written - see RECOVERY.md)
- `DeviceGuard\EnableVirtualizationBasedSecurity = 0`
- `DeviceGuard\Scenarios\HypervisorEnforcedCodeIntegrity\Enabled = 0`
  (this is "Memory integrity")
- `LSA\LsaCfgFlags = 0` (Credential Guard) - only when it was `1`; a
  UEFI-locked `2` is left untouched
- `CI\Config\VulnerableDriverBlocklistEnable = 0`

Re-running step 1 before step 3 keeps the first saved baseline (it will not
record the already-disabled state as the thing to restore). Pass `-Force` to
record a new baseline on purpose.

It then prints the current state and asks whether to reboot. Answer `Y`.

Without this step the driver refuses to load with `0xC0000022`.

After the reboot check the printed state: `VBS status` must be `0` and
`memory integrity` must be `0`. If not, a policy (Intune / group policy) is
re-enabling it and has to be dealt with separately.

## Step 2 вЂ” start the memory console

**Close the game before the first console launch.** The launcher leaves the game,
helper and broker processes running if they already exist. Reusing an existing
console does not require closing the game.

Double-click **2-MEMORY.cmd**.

What it does:

- looks for an existing helper and broker in both supported session folders;
- preserves an existing session without inserting probe commands into its stream;
- blocks simultaneous launches and records the first launch attempt for this
  Windows boot in `%LOCALAPPDATA%\Hd2Memory`, outside session cleanup;
- creates one session folder and waits for a successful initialization message;
- leaves failed or uncertain sessions intact and does not retry driver loading.

Current-boot sessions created by older launchers also block another attempt.
The guard is shared with the project's `1-MEMORY.ps1`. It applies to these
launchers; directly starting the executable or broker bypasses it.

Success looks like:

```
READY. Console initialized. Start the game, then use Connect in the panel to verify game access.
```

An existing session instead reports that it was kept. `READY` does not confirm
game memory access: the panel's **Connect** performs that check after the game
loads. You can close the launcher window; its background console stays running.

The portable and installed pipe launchers now use the same broker implementation.
File or transport errors stop further commands and preserve the running helper;
they do not send an implicit `q`. Explicit `q`/`stop` still requests shutdown.
Pipe input has a bounded wait. An uncertain write is never retried, even if it
could finish later. Capture failures are detected during operation, and a failed
capture is drained without further recording while the session remains blocked.
The fault marker is kept for inspection; this is not automatic reconnection or
recovery of a failed driver. Broker changes apply to the next normally started
session. A running session is not replaced to install the update.

## Step 3 — restore protection

When you are done playing, double-click **3-RESTORE.cmd** and answer `Y`.
It replays the snapshot saved by step 1 - it never guesses `stock` values.
VBS is re-enabled only if the machine had it on *and* the CPU reports
virtualization enabled in firmware; otherwise it stays off and says so.
Never set `vsmlaunchtype` by hand: on machines without VSM it produces
`0xC0000189` and Windows stops booting. If that happens, see `RECOVERY.md`.
It stops the console, turns Hyper-V/VBS, Memory Integrity and Credential Guard
back on, sets the driver blocklist back to 1, and reboots.
After that reboot the machine is back to stock protection and the driver is gone.

If you plan to play again soon, skip step 3 and keep the machine in the
unprotected state until you are finished.

## Troubleshooting

- `0xC0000022` вЂ” virtualization is still enabled. Run step 1 again and reboot.
- `0xC0000035` вЂ” initialization reported an object-name collision. This can follow
  an earlier driver load in the same boot. The kit has no verified recovery or
  unload procedure for this state; restart Windows, then run step 2 once before
  starting the game. The launcher does not stop or replace the failed session.
- `A console launch was already attempted` вЂ” the per-boot guard blocked another
  driver load. Use the existing working session, or restart Windows if it is
  no longer usable. Deleting session folders does not clear this guard.
- `No live memory console` вЂ” run step 2 first, with the game closed.

## Notes and limits

- The launchers allow at most one new console attempt per Windows boot. Panel
  and game restarts can reuse a working console; Connect still validates it.
- This guard prevents launcher-induced replacement. It cannot recover a crashed
  or externally terminated helper; that situation may still require a reboot.
- The kit only provides memory access: read `r`, write `w`, allocate `a`.
  It does not patch or modify the game.
- Console commands are limited to 2048 bytes per read and 511 bytes per write.



