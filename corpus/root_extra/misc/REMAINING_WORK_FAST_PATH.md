# Remaining work — fastest valid acquisition plan

Last completed full regression: **48/48 PASS**. The later 51-claim run was
interrupted by application exit and is not counted as verified.

## Highest-impact speedups

1. **Run one combined live capture instead of separate sessions.** Start
   ProcMon, WPR/ETW, packet capture, and LiveKD before Fortnite; then launch EAC,
   trigger controlled registry/process/thread events, and play until a kick.
   This single session can advance ErrRpt provenance, callback linkage, host-kick
   correlation, and same-epoch driver extraction.
2. **Use a Hyper-V checkpoint for kernel-debug work.** Ob/Cm registration and
   bugcheck callbacks are fastest under a disposable VM with kernel debugging,
   not by reinterpreting static labels on the host.
3. **Stop brute-forcing fmix salts.** The hash kernel is already reversed; the
   constants are per-site salts, not API-name hashes. Capture runtime inputs and
   resolved targets instead.
4. **Do not repeat SNI/keylog decoding.** The existing keys decrypt 607 requests,
   but 53 security-relevant hosts remain SNI-only. Plaintext requires instrumenting
   the actual TLS client path.
5. **Do not repeat synthetic callback sweeps.** All seven in-image `E9` nested
   targets observed in controlled Ps callback logs now execute.

## Gap-by-gap fast path

| Gap | Fastest valid method | Expected focused time | What not to repeat |
|---|---|---:|---|
| Interrupted 51-claim harness | Rerun `python extract/verify_harness.py --run`; expected ~8–10 min | 10 min | Do not infer success from the lost task |
| `ErrRpt_*` writer identity | ProcMon boot/normal capture filtered to `Path contains ErrRpt_`, operation `RegSetValue`, with event stacks; include kernel symbols | 30–60 min | More direct-xref scans; all visible xrefs are readers |
| Ob callback identity/effect | VM kernel debugger: break on `nt!ObRegisterCallbacks` during EAC start, record registration structures, then trigger controlled OpenProcess/duplicate operations | 1–2 h | Old mid-instruction callback labels |
| Cm callback identity/dispatch | VM kernel debugger: break on `nt!CmRegisterCallbackEx`, capture callback/context/cookie, then perform controlled registry reads/writes | 1–2 h | Re-probing the rejected `0x140225088` label |
| Bugcheck reason callbacks | VM checkpoint, break on `nt!KeRegisterBugCheckReasonCallback`, then intentionally bugcheck and inspect the resulting dump | 1–2 h | Host bugcheck or static non-entry fragments |
| Same-epoch driver state | Elevated LiveKD/kernel snapshot after EAC initialization; run `runbook/22-extract-live-driver.ps1` immediately and preserve the exact driver/service/game epoch | 30–60 min capture | Synthetic DriverEntry/IOCTL state fabrication |
| 13 unresolved IOCTL semantics | From the same-epoch snapshot, capture real request buffers and VM context at delegated entries; replay those exact contexts | 3–6 h after capture | Quarantined direct-handler runs and wider synthetic fuzzing |
| `0x22E047` parsed PE identity | Break/trace its natural caller and resolver, record the section/object pointer and backing image during a real request | 1–2 h after live KD | Static parser reruns; parser semantics already pass 11/11 |
| Full DriverEntry | Capture live post-initialization VM context/globals and replay the closed loop with real state | 2–4 h after capture | Closed selector, `+0x1B0`, trampoline, and nested-return sweeps |
| Host callback → kick linkage | Synchronized WPR/ETW + ProcMon + packet capture + EOSSDK callback/status timestamps in one disposable session | 2–4 h | Treating `PartyKickPlayerCheating` alone as an EOS/backend verdict |
| adll primary-blob consumer | Disposable VM: page-access/EPT read trap on the primary range during natural execution; log first reader RIP and call stack | 4–12 h | Whole-process churn, export `b(2)`, direct pointer scans |
| SNI-only config/security responses | Instrument the actual Schannel plaintext boundary (`DecryptMessage` path) or use the existing WinINet ETW fallback where applicable, inside a disposable VM | 2–4 h | Re-decrypting the same PCAP with the same key log |
| fmix target naming / G022 | Capture runtime `x`, salt, computed index, table slot, and resolved target at priority sites; map target to PDB/export | 1–3 h priority set | 51M-name brute force; salts are not preimages |
| Backend ban scoring/duration/HWID scope | Public EOS documentation plus controlled account/server observations | Not recoverable client-side | Claiming backend policy from client strings or one kick |

## Best combined session

### Session A — host/passive plus elevated snapshot

1. Start ProcMon with registry/process/thread capture and stack collection.
2. Start WPR/ETW and packet capture.
3. Start Fortnite/EAC.
4. After EAC initialization, run elevated `runbook/22-extract-live-driver.ps1`.
5. Trigger benign process/thread/registry events.
6. Play until a kick or fixed 20-minute window.
7. Stop all traces with synchronized timestamps.

Expected yield: ErrRpt writer, live driver image, callback timing, service/game
correlation, and possibly kick linkage.

### Session B — disposable VM kernel debug

1. Restore checkpoint and attach kernel debugger.
2. Break on `ObRegisterCallbacks`, `CmRegisterCallbackEx`, and
   `KeRegisterBugCheckReasonCallback` before EAC starts.
3. Record exact registration arguments and callback addresses.
4. Trigger controlled handle/registry operations.
5. Restore checkpoint; separately trigger a bugcheck for dump-callback behavior.

Expected yield: Ob/Cm/BugCheck identity and behavior without risking the host.

### Session C — only if still needed

Use EPT/PageGuard or Schannel-boundary instrumentation for the adll consumer and
SNI-only bodies. These are the most invasive and should follow the passive/live-KD
sessions.

## Sources

- Microsoft LiveKD: https://learn.microsoft.com/en-us/sysinternals/downloads/livekd
- Microsoft ProcMon: https://learn.microsoft.com/en-us/sysinternals/downloads/procmon
- WPR/ETW providers: https://learn.microsoft.com/en-us/windows-hardware/test/wpt/providers
- `ObRegisterCallbacks`: https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/nf-wdm-obregistercallbacks
- `CmRegisterCallbackEx`: https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/wdm/nf-wdm-cmregistercallbackex
- Bugcheck reason callback: https://learn.microsoft.com/en-us/windows-hardware/drivers/kernel/writing-a-bug-check-callback-routine
- EOS `PollStatus`: https://dev.epicgames.com/docs/api-ref/functions/eos-anti-cheat-client-poll-status
- EOS sanctions guide: https://dev.epicgames.com/docs/epic-online-services/trust-and-safety/sanctions-interface/sanctions-guide/set-up-sanctions

## Realistic completion boundary

The client-side gaps can likely be reduced substantially in **8–16 focused
hours** if the combined traces and VM kernel-debug sessions succeed. Complete
backend ban policy—scoring, duration, delayed enforcement, and account/HWID
scope—cannot be guaranteed from client binaries or client-observed traffic alone.
