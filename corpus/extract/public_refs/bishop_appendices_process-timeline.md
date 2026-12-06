# EAC/Fortnite focused-process timeline and byte-recovery report

> **Evidence appendix.** I generated this formal report from the private evidence vault. Kernel virtual addresses are deterministic aliases, host paths are scrubbed, and private binaries, memory, peers, and secrets are not distributed. Module-relative RVAs, structure offsets, counts, hashes, and semantic boundaries are preserved.

<a id="private-evidence-reference"></a>

## Scope and evidence vocabulary

This report covers the sealed, host-only memflow capture at `<private-capture-01>/focused-process-watch/`, with the independent second memflow session at `<private-capture-02>/` used only where explicitly labelled as later confirmation. No guest command, API hook, packet trace, syscall trace, call stack, debugger, or atomic guest snapshot contributed to the focused-process evidence.

The terms in this report are deliberately strict:

- **Exact bytes** are bytes read from a sealed content-addressed memflow blob or a recovered fragment with recorded provenance. Released non-page-identical fragments carry public SHA-256 values; page-identical fragments are withheld and referenced only by canonical source-set ordinal. Those ordinals are assigned from the two explicit `--source-capture` authorities sorted by basename and resolved path, then exact ledger order; exact page paths, digests, and authority-ledger hashes remain in restricted source-map supplements. A multi-page artifact may still be time-smeared unless all pages came from one poll.
- **Observed state** is a process, module, thread, virtual range, or page state returned by memflow at a recorded poll.
- **Derived** means deterministic processing of exact bytes or observed state: address resolution, adjacent-version comparison, PE parsing, raw/virtual section mapping, or a conflict-excluding byte union.
- **Inferred** is the narrowest behavioral interpretation supported by several observations. It is not a direct call or I/O trace.
- **Gap** means unobserved time, a failed read, missing bytes, ambiguous/conflicting bytes, or a semantic question that this acquisition mode cannot answer.

## Bottom line

The first session observed the same three-stage order that the second session independently reproduced: `FortniteLauncher.exe` -> `FortniteClient-Win64-Shipping_EAC_EOS.exe` -> `EasyAntiCheat_EOS.exe`. All three survived through each focused watcher's final poll. The ordinary game image `FortniteClient-Win64-Shipping.exe` was present in readable launch material but was never observed as a process; that distinction must not be collapsed.

The wrapper and EAC service each held a raw-file-layout copy of the same x64 driver. Their first-session overlapping 18,621,754 bytes agreed exactly. The first-session union directly observed 44,658,328 of the driver's 44,666,520-byte declared raw extent, with two 4,096-byte holes and no conflicts. Those two pages were reconstructed from exact captured loaded-section bytes, producing SHA-256 `020d5da6b881408ced33be09b92dc45e12e641b8b3c91f3a327429e5027fef74`. Four complete, zero-failure raw captures in the later memflow session, plus that session's independent two-process union, reproduce the same size and SHA-256. Therefore the emitted file is now independently confirmed exact, while the first-session provenance remains a hybrid of 44,658,328 direct raw bytes and 8,192 loaded-to-raw-derived bytes.

The wrapper also contained two complete large private executable regions. Both were byte-identical after relocation in the second run. The 958,464-byte region has sampled thread pointers into it in both runs; the 794,624-byte region has executable-range state but no sampled thread pointer. Neither region has a valid embedded PE header.

Readable resident pages contain driver/service paths, Fortnite target paths, TPM/EK-certificate vocabulary, network/certificate material, configuration and bootstrap telemetry, and credential-bearing launch material. Presence supports state and phase association only; it does not prove a particular query, function call, registry access, packet, or IOCTL. Credential values are intentionally absent from every derived ledger.

## First-session acquisition coverage

The watcher armed at `2026-09-13T23:22:27.571Z`. Its baseline enumerated 103 processes and found no selector match or baseline error. The active focused interval runs from sequence 720 at `23:23:03.894Z` through sequence 1003 at `23:28:06.782Z`: 284 active polls over 302.888 seconds. The overall generated summary covers 1,004 timeline records and 339,213 ms from watcher start to final record. A separate stop marker is `23:28:32Z`, so the focused timeline ends 25.218 seconds before the stop marker.

The configured 50 ms interval did not become the effective active sampling period because each pass read processes and pages sequentially. Active poll durations were 332-3,365 ms, median 1,030 ms, mean 1,067.15 ms, p90 1,086.1 ms, p95 1,122 ms, and p99 2,418.32 ms. Adjacent active timestamps were 1,008-3,366 ms apart, median 1,031 ms and mean 1,070.28 ms. The four largest early blind intervals were:

| From -> to | UTC interval | Duration |
|---|---|---:|
| 721 -> 722 | `23:23:05.211Z` -> `23:23:08.577Z` | 3,366 ms |
| 722 -> 723 | `23:23:08.577Z` -> `23:23:11.787Z` | 3,210 ms |
| 724 -> 725 | `23:23:14.105Z` -> `23:23:17.018Z` | 2,913 ms |
| 723 -> 724 | `23:23:11.787Z` -> `23:23:14.105Z` | 2,318 ms |

At sequence 722 the 64 MiB new-range budget was saturated with 42 wrapper and 34 EAC ranges pending. At sequence 723 it was again saturated with 43 wrapper and 3 EAC ranges pending. Sequence 724 read 44,739,243 bytes without saturation but still ended with 3 pending ranges for each. The backlog was drained by sequence 725. Sequence 721 recorded the only page-read failures: six of 3,449 attempted wrapper pages; the collector did not log the six failed virtual addresses. There were no timeline error records.

Consequences: events shorter than roughly one second can begin and end unseen; startup coverage is materially coarser during the four intervals above; change-only page capture cannot prove that an unchanged page was not read or executed; and values within one pass are not simultaneous.

## Process identities and minimum lifetimes

| Observed process | PID / EPROCESS / DTB | First observation | Delay after arm | Minimum observed lifetime | Scans; final state |
|---|---|---|---:|---:|---|
| `FortniteLauncher.exe` | 5676 / `KVA-0035` / `PA-0001` | seq 720, `23:23:03.563Z` | 35,992 ms | 303,219 ms | 284; present |
| `FortniteClient-Win64-Shipping_EAC_EOS.exe` | 5400 / `KVA-0036` / `PA-0002` | seq 721, `23:23:03.896Z` | 36,325 ms | 302,886 ms | 283; present |
| `EasyAntiCheat_EOS.exe` | 5664 / `KVA-0037` / `PA-0003` | seq 722, `23:23:05.214Z` | 37,643 ms | 301,568 ms | 282; present |

Observed order is not proof of a creator/parent edge. No matching process disappeared before the final poll, so the capture supplies only minimum lifetimes, not termination times.

## Exact startup chronology

| UTC / sequence | Exact observation or derived event |
|---|---|
| `23:22:27.571Z` | Focused watcher armed; baseline had no matching process. |
| `23:23:03.563Z`, seq 720 | Launcher process first observed. |
| `23:23:03.868Z`, seq 720 | Launcher main image at `0x7ff71aae0000`, size `0x279a000`; first module set and 12 initial threads recorded. |
| `23:23:03.896Z`, seq 721 | EAC-suffixed wrapper process first observed. |
| `23:23:04.220Z`, seq 721 | Wrapper main image at `0x7ff6873f0000`, size `0x3f0000`; 42-module initial set and 11 threads recorded. TID 5668 has Win32 start `0x17f383e6e06`; TID 14056 has sampled trap RIP `0x17f384ac7b4`. Both addresses later resolve inside the same large private executable range, even though range events are recorded later in the process-then-range scan order. |
| `23:23:04.649Z`, kernel-watch seq 1485 | Named kernel module `EasyAntiCheat_EOS.sys` appears at `KVA-0001`, size 44,986,368. Empty-name/zero-size watcher churn is not treated as driver identity evidence. |
| `23:23:05.032Z`, seq 721 | Launcher adds 27 networking, crypto, trust, and name-resolution modules. |
| `23:23:05.214Z`, seq 722 | `EasyAntiCheat_EOS.exe` process first observed. |
| `23:23:05.583Z`, seq 722 | EAC x86 main image at `0x800000`, size `0x103000`; WOW64 set plus `tbs.dll`, `TpmCoreProvisioning.dll`, `WINHTTP.dll`, `webio.dll`, `schannel.dll`, `cryptnet.dll`, `ncrypt.dll`, `DPAPI.dll`, and `fwpuclnt.dll`; 12 threads initially recorded. |
| `23:23:05.653Z`, seq 722 | First raw driver PE header observed in EAC at `0x3f5001c`. |
| `23:23:07.052-.053Z`, seq 722 | Wrapper private executable ranges appear at `0x17f383e1000`, size `0xea000`, and `0x17f3a42e000`, size `0xc2000`. Collector flags both anonymous, writable, and executable. |
| `23:23:07.057Z`, seq 722 | Wrapper adds 17 network/trust modules; TID 15192 has the same private-range Win32 start at offset `+0x5e06`. |
| `23:23:08.314-.342Z`, seq 722 | All 234 pages of the `0xea000` private executable region captured. |
| `23:23:08.551-.575Z`, seq 722 | All 194 pages of the `0xc2000` private executable region captured. |
| `23:23:10.270Z`, seq 723 | Matching raw driver header observed in wrapper at `0x17f3b54001c`. |
| `23:23:10.790Z`, seq 723 | `PCPKsp.dll` appears in EAC while `TpmCoreProvisioning.dll` disappears; one sampled EAC thread also disappears in this phase. |
| `23:23:10.805Z`, seq 723 | Stable second observation of the EAC raw header copy. |
| `23:23:15.102Z` and `23:23:16.955-.956Z` | Certificate-table pages captured from EAC and wrapper respectively. |
| `23:23:17.000-.015Z`, seq 725 | Wrapper-resident bootstrap telemetry appears, including event names for bootstrap result, initialization performance, and game-window visibility duration; `Bootstrapper/1.9.5`, build date `Apr 29 2026`, and launch result 301 are resident state, not independently observed emissions. |
| `23:23:33.982-23:23:34.722Z`, `23:24:04.260-23:24:04.980Z`, `23:25:17.633-23:25:19.025Z` | Sampled thread churn clusters. Every individual TID, ETHREAD, raw start, Win32 start, trap RIP/RSP, resolution, and appearance/disappearance event is preserved in `thread-events-resolved.jsonl`. |
| `23:24:07.144Z`, seq 771 | `fwpuclnt.dll`, `webio.dll`, and `WINHTTP.dll` disappear from EAC and do not reappear before the final poll. |
| `23:28:04-05Z`, seq 1001-1002 | Further wrapper/EAC thread appearances immediately before the last samples. |
| `23:28:06.782Z`, seq 1003 | All three focused processes remain present at the final poll. |

The module phases are exact residency deltas. In particular, the TPM-provider and HTTP-module phase transitions align with resident TPM/network material, but they do not establish which exports were invoked.

## Module, thread, range, and page accounting

| Process | Modules min/max/final (named final) | Threads min/max/final | Ranges min/max/final | Page events / unique blobs | Adjacent sampled page transitions | Read failures |
|---|---:|---:|---:|---:|---:|---:|
| Launcher | 6/33/33 (32) | 7/12/8 | 300/951/949 | 1,504 / 1,249 | 85 | 0 |
| Wrapper | 42/59/59 (58) | 8/12/11 | 1,318/1,565/1,560 | 37,150 / 34,185 | 2,426 | 6 |
| EAC service | 63/66/63 (61) | 4/12/7 | 1,011/1,066/1,014 | 24,875 / 14,383 | 10,658 | 0 |

Across the run: 162 module, 66 thread, 4,735 range, and 63,529 page events; 45,105 unique content-addressed blobs; 13,169 adjacent sampled changes over 8,102 process/address pairs. Every one of the 45,105 referenced blobs passes size and SHA-256 verification.

Final range classes below repeat the collector's state flags. In this collector all emitted tuples carry `writable=true`; this is an observed collector classification, not independent page-table permission proof.

| Process | Non-anon/non-exec | Non-anon/exec | Anon/non-exec | Anon/exec |
|---|---:|---:|---:|---:|
| Launcher | 303 / 4,853,760 B | 445 / 8,970,240 B | 172 / 5,349,376 B | 29 / 118,784 B |
| Wrapper | 471 / 6,840,320 B | 871 / 13,824,000 B | 163 / 137,875,456 B | 55 / 1,970,176 B |
| EAC service | 161 / 2,646,016 B | 711 / 10,698,752 B | 138 / 47,104,000 B | 4 / 16,384 B |

The two wrapper `start_changed` records reflect changed sampled KTHREAD/trap fields while the significant Win32 start offset remains stable. They do not prove that code at the destination changed.

## Large private executable artifacts

| Process/base | Exact size and SHA-256 | Byte state | Execution evidence |
|---|---|---|---|
| Wrapper `0x17f383e1000-0x17f384cb000` | 958,464 B; `8df2667c5a3cf2358ffc09bd29db5bacaf8638fc6482cb4237a66aa7ab387812` | Complete 234-page sequence-722 capture; entropy 6.750453 bits/B; no valid embedded PE header | TIDs 5668 and 15192 point to `+0x5e06`; TID 14056 has a sampled trap RIP at `+0xcb7b4`. This is direct sampled address correlation, not a continuous execution trace. |
| Wrapper `0x17f3a42e000-0x17f3a4f0000` | 794,624 B; `6578d450f80948a88c241f5c32a35b4ba4cf07b3bd39af4e42b9875ac20d53c9` | Complete 194-page sequence-722 capture; entropy 6.510073 bits/B; no valid embedded PE header | No sampled thread pointer resolves into the region. Executable range state alone is not execution proof. |

The second run relocated these regions to `0x1e8acfe1000` and `0x1e8af02e000` and recovered the same complete sizes and SHA-256 values. It again found Win32 start `+0x5e06` within the first region, plus a sampled trap RIP at `+0x2bc95`. The second region changed collector source label from rotation to new-range, yet its exact bytes stayed identical; the source label therefore describes acquisition provenance, not mutation semantics.

Released non-page-identical first-run files and per-page provenance are under `analysis/process/generated/recovered-exact/`. Any generated file byte-identical to one sealed source page is withheld and replaced in public metadata by its canonical restricted source-page ordinal. `anonymous-execution-artifacts.json` contains the thread-correlated subset; `large-private-executable-regions.json` deliberately keeps executable memory state separate from execution proof.

## Resident PE headers and fragment boundary

Twelve valid-looking PE-header records were found in sampled anonymous/new ranges, but no candidate produced a complete mapped image. Nine are small 4-8 KiB header fragments with repeated content across processes and implausible or future timestamps. Their declared image sizes range from `0x5000` to `0x154000`; they are best described as copied, embedded, or malformed resident headers, not established module/file identities. `pe-candidates.jsonl` records exact VA, process, timestamp, architecture, declared sections, fragment boundary, and provenance for every candidate; it carries a public fragment SHA-256 only when the fragment is not byte-identical to a sealed source page, otherwise a restricted source-page ordinal.

The remaining three records are repeated observations of the driver header at the two process buffers. The 33,047,866-byte EAC `*.mapped-fragment.bin` is explicitly `time_smeared=true` and incomplete. It is not an original file and must not be used as one. The authoritative raw-file evidence is the conflict-excluding union and its offset-labelled fragments described next.

## Raw driver recovery, coverage, and tail correction

### Identity and raw layout

The common header parses as x64, COFF timestamp `2026-08-27T15:17:14Z`, preferred image base `0x140000000`, entry RVA `0x2594f8`, image size `0x2ae7000` (44,986,368), file alignment `0x200`, section alignment `0x1000`, and nine sections. The maximum section raw extent plus Security directory ends at `0x2a98e98` (44,666,520); this is the declared raw extent, not proof that an uncatalogued overlay never existed.

The exact first-session union is:

| Raw file interval | Length | Classification / artifact SHA-256 |
|---|---:|---|
| `[0x0,0x21e6fe4)` | 35,549,156 | directly observed; `157714b877e4ea037891d0e5ea003d9fcfb3fb367624e71c211c4e84055ddd48` |
| `[0x21e6fe4,0x21e7fe4)` | 4,096 | missing from raw buffers |
| `[0x21e7fe4,0x267efe4)` | 4,812,800 | directly observed; `ee0499a12a593d8102e7126be98192fb7714f7d991d5a838d1f750a86e4a0f14` |
| `[0x267efe4,0x267ffe4)` | 4,096 | missing from raw buffers |
| `[0x267ffe4,0x2a98e98)` | 4,296,372 | directly observed; `d356d807679727c62e6c62dede0474bbfeef52e3dbd2651165f53c79c49230a3` |

That is 44,658,328 direct exact bytes (99.9816596%), 8,192 missing bytes, zero conflict-excluded bytes, and 36,178 source observations. The EAC buffer begins at `0x3f5001c`; the wrapper copy begins at `0x17f3b54001c`. Their 18,621,754 comparable bytes are 100% equal: 4,546 full pages plus one common partial page, zero differing pages.

The post-stop physical snapshot found 4,858 raw-layout pages matching the canonical file, but only through raw offset `0x12ff000` (page end `0x1300000`). It therefore does **not** independently validate the tail. For `[0x1300000,0x2a98e98)`, length 24,743,576, the proper first-session classification is: 24,735,384 direct process-buffer bytes; 8,192 missing bytes; zero conflicts; 6,036 exact full pages, of which 2,222 are independently corroborated by both process copies and 6,031 match the loaded-to-raw derivative; zero have post-stop physical-raw corroboration. Lack of a post-stop hit is not evidence that the live process-buffer bytes were reused, but neither may the physical snapshot be cited as tail proof.

The two raw holes map to exact loaded-image intervals `[0x22393e4,0x223a3e4)` and `[0x26d13e4,0x26d23e4)`, with canonical source-page identities `source-page-048833` and `source-page-048834`. Inserting only those bytes yielded `analysis/process/generated/reconstructed-validated/EasyAntiCheat_EOS.sys`, size 44,666,520 and SHA-256 `020d5da6b881408ced33be09b92dc45e12e641b8b3c91f3a327429e5027fef74`. Its Authenticode PE digest is `1001323b9db779141c07e93aa86fedfeaac7a9bc75b60a151b72e5863dc24feb`, exactly the digest in signed `SpcIndirectDataContent`.

The later session removes the uncertainty about those inserted bytes and the first-session tail: its two-process direct union covers `[0x0,0x2a98e98)` completely (44,666,520/44,666,520), with 32,716 observations, no holes, and no conflicts. The two process buffers agree across 44,665,487 overlapping bytes. Four independently emitted complete raw files, two from the wrapper and two from EAC, all have zero read failures and the same SHA-256 `020d5da6...fef74`. This confirms the file bytes; it does not retroactively convert the first-run holes into direct first-run observations.

### Loaded image and raw-file distinction

The captured loaded kernel image is 44,986,368 bytes, SHA-256 `cfc623de01a9c436c239c56a016d936a9070cdd2432596c06f75a3d88ae68081`. Exact raw-to-virtual comparison gives 100% agreement for `.text`, both unnamed sections, `.rsrc`, `.reloc`, and `.pdata`; `.rdata` agrees for 96.0054% and `.data` for 83.9384%, consistent with relocation/runtime state. The six-byte PE-header difference and runtime-modified data mean the loaded image is a different representation and its whole-file hash must not substitute for the raw-file hash.

### Certificate and signer evidence

The complete `WIN_CERTIFICATE` table lies at raw offsets `[0x2a93c00,0x2a98e98)`, size 21,144, SHA-256 `191e0da9b01cf9715c58c2731834810e34c700dcba4bb59db39a43bd1c232f52`. Its 21,136-byte PKCS#7 object has SHA-256 `b8da69262ef3b4d2b52b16e6a634988de7b38a3c378943f47f372ed66cb59972` and was complete in both first-session process buffers.

`analysis/signing/authenticode-verification.json`, produced by `analysis/signing/verify_authenticode_capture.py`, is the authoritative signing ledger. It proves the exact PE digest binding; the Epic Games leaf's RSA PKCS#1 v1.5 SHA-256 CMS signature; a host-CA-anchored DigiCert chain at the verified RFC3161 time `2026-08-27T15:24:33Z`; and valid DigiCert timestamp imprint, signature, and chain. It also verifies a nested Microsoft Windows Hardware Compatibility Publisher CMS signature over the same PE digest and its Microsoft timestamp at `2026-08-27T15:35:45.526Z`. Both embedded Microsoft leaf-to-intermediate links verify, but the host CA bundle lacks Microsoft Root CA 2010, so this offline work makes no Microsoft trust-anchor or revocation-status claim.

Recovered metadata includes valid PE checksum `0x2a9a3f1`, imphash `272647242dc096a27c50c9e914b7a808`, CodeView GUID `79f520b6-91fd-c8e0-4c4c-44205044422e` age 1 and `Core.pdb`, version 3.2.0, and the single static import `FLTMGR.SYS!FltRegisterFilter`. An import is a linkage reference, not proof that the call occurred during the watch.

## Readable resident-data categories

| Derived category | String records / unique blobs / unique values | Process associations | First-last association |
|---|---:|---|---|
| Driver/service paths | 15 / 11 / 5 | EAC 16; wrapper 3 | `23:23:05.619-23:24:07.161Z` |
| Fortnite process/target paths | 111 / 90 / 41 | EAC 1; wrapper 68; launcher 58 | `23:23:03.869-23:24:07.163Z` |
| TPM provisioning/EK certificate | 552 / 140 / 110 | EAC 498; wrapper 68; launcher 15 | `23:23:04.241-23:24:07.179Z` |
| Network/URL/certificate material | 1,446 / 469 / 327 | EAC 783; wrapper 705; launcher 407 | `23:23:03.874-23:24:07.181Z` |
| EAC configuration/product metadata | 80 / 53 / 48 | wrapper 39; launcher 48 | `23:23:03.879-23:23:17.015Z` |
| Bootstrapper telemetry | 11 / 6 / 10 | wrapper 11 | `23:23:17.000-23:23:17.015Z` |
| Platform-policy messages | 69 / 60 / 18 | EAC 15; wrapper 56; launcher 14 | `23:23:03.878-23:24:07.152Z` |
| Kernel/registry paths | 1 / 1 / 1 | EAC 3; wrapper 2 | `23:23:05.761-23:23:13.214Z` |

Safe examples of observed vocabulary include `TpmCore20::RetrieveEkCertificate`, `activityTpmFetchEkCertificate`, `TpmBackedDeviceID`, a TPM `ProvisionInfo` registry path, driver/configuration paths, and bootstrap telemetry event names. These strings establish that such material was readable and resident. They do not show a call edge, result code, query order, returned certificate, network transaction, or kernel request.

## Credential exposure and data minimization

The sealed first-session source pages contain account IDs, account-derived pipe names, launch identifiers, exchange-code material including `AUTH_PASSWORD`, a signed startup token, an HTTP session cookie, and telemetry session IDs. The redacted first-run ledger contains 255 records: 38 account-derived pipe, 48 account ID, 45 exchange-code, 6 HTTP-cookie, 39 launch-auth, 40 launch-correlation, 27 signed-token, and 12 telemetry-session records. It preserves field name, captured length, canonical source-set ordinal, process/address association, and timestamp, but never the value, a value-derived digest, a raw page digest, or a raw blob path. The exact ordinal-to-page mapping is confined to a `0700` restricted supplement whose files are `0600`. The second run contains the same classes in 247 redacted records; count differences reflect sampled residency, not different schema.

Only `strings-all-redacted.jsonl`, `strings-high-signal-redacted.jsonl`, `credential-exposure-redacted.jsonl`, and the aggregate summary are published as derived string products. Unredacted source blobs remain restricted sealed evidence. The generator removes stale output before regeneration; the legacy unredacted filenames are absent from both derived directories. A sealed-source dictionary audit identified 31 distinct recognized values and found zero exact occurrences in any regenerated extracted-value field or unexpected metadata field. Matches outside value fields are limited to the intentionally preserved literal schema label `exchange_code`. Exchange/startup credentials and cookies should be revoked or rotated if still valid, access to sealed pages should be limited, and neither sealed pages nor unredacted derivatives should be uploaded publicly.

## Cross-run companion relationships and inferred data flow

High-confidence observed relationships are: identical process appearance order; identical per-role sets of named modules that ever appeared; identical EAC disappearance set (`TpmCoreProvisioning.dll`, `fwpuclnt.dll`, `webio.dll`, `WINHTTP.dll`); the same exact driver raw bytes resident in both wrapper and EAC service; the first-session named kernel-driver appearance immediately between wrapper and service startup; and the same two relocated, byte-identical wrapper private executable regions.

The narrow behavioral model supported by those observations is:

1. The launcher holds launch, account, network, and exchange material.
2. The EAC-suffixed wrapper receives or reconstructs correlated launch material, prepares two deterministic private executable components, and holds one exact raw driver copy.
3. `EasyAntiCheat_EOS.sys` becomes resident in the kernel before the EAC service is first sampled.
4. The EAC service holds a second exact raw driver copy, then transitions through TPM-provider and HTTP/network module phases while TPM/EK and network/certificate material is resident.

Steps 1-4 are companion-role inferences, not captured IPC or causality. Named-pipe strings do not prove a connection or payload. The user-mode logs do not identify the process that created the kernel service, the exact user-to-kernel transfer mechanism, IOCTL numbers/payloads, filter registration result, device handles, function calls, syscalls, packets, registry query sequence, or complete game-process lifetime. The kernel survey and static driver analysis are separate evidence domains and must be cited separately for kernel objects or static code semantics.

## Second-session lifecycle comparison

The later watcher independently observed launcher PID 2620 at `23:59:45.394Z`, wrapper PID 2184 at `23:59:45.768Z`, and EAC PID 9396 at `23:59:47.143Z`; all remained present at its `00:04:29.133Z` final poll, with minimum lifetimes 283,739, 283,365, and 281,990 ms. It produced 162 module, 63 thread, 6,257 range, and 60,265 page events; 36,670 unique blobs all verified; 12,060 adjacent sampled page transitions; and no read failure.

The nominal second-run interval was 25 ms, but its active median was still approximately 1,007 ms. Startup backlogs created 7,719 ms and 28,238 ms timestamp gaps. Consequently, the equal module sets, equal driver/private-region hashes, and equal order are stronger cross-run facts than differences in raw event counts. The wrapper's transient maximum of 686 anonymous-executable range tuples in run two fell back to the same final 55 ranges/1,970,176 bytes seen in run one; this is startup tuple churn plus sampling, not evidence for 686 persistent executable allocations.

## Reproducibility and authoritative ledgers

Regenerate and compare with:

```text
eac_process_repro=$(mktemp -d <temporary-directory>)

PYTHONDONTWRITEBYTECODE=1 python3 -B analysis/process/analyze_focused_watch.py \
  <private-capture-01> \
  --source-capture <private-capture-01> \
  --source-capture <private-capture-02> \
  --restricted-output "$eac_process_repro/restricted/launch-1" \
  --output "$eac_process_repro/launch-1-public" \
  --derived-page-correlation analysis/live-followup-20260913/derived-page-correlation.json \
  --raw-page-correlation analysis/live-followup-20260913/raw-prefix-page-correlation.json

PYTHONDONTWRITEBYTECODE=1 python3 -B analysis/process/analyze_focused_watch.py \
  <private-capture-02> \
  --source-capture <private-capture-01> \
  --source-capture <private-capture-02> \
  --restricted-output "$eac_process_repro/restricted/launch-2" \
  --output "$eac_process_repro/launch-2-public"

PYTHONDONTWRITEBYTECODE=1 python3 -B analysis/process/compare_focused_runs.py \
  "$eac_process_repro/launch-1-public" "$eac_process_repro/launch-2-public" \
  --output "$eac_process_repro/CROSS-RUN-COMPARISON.json"

PYTHONDONTWRITEBYTECODE=1 python3 -B analysis/process/audit_redaction.py \
  --pair <private-capture-01> "$eac_process_repro/launch-1-public" \
  --pair <private-capture-02> "$eac_process_repro/launch-2-public" \
  --report analysis/process/PROCESS-TIMELINE-REPORT.md \
  --output "$eac_process_repro/REDACTION-AUDIT.json"
```

The two post-stop correlation ledgers are explicit, stable, direct inputs only
to the launch-1 reconstruction. Launch 2 intentionally has no such post-stop
cross-check; output-location inference is not used.

`analysis/process/generated/EVIDENCE-INDEX.json` maps evidence class to every ledger. The primary machine-readable products are:

- `process-ledger.json`, `module-events-derived.jsonl`, `module-phases.json`, `thread-events-resolved.jsonl`, `range-summary.json`, and `timeline-change-polls.jsonl` for exhaustive observed chronology.
- `poll-coverage.json` for intervals, budgets, backlogs, failed reads, and atomicity boundaries.
- `blob-verification-ledger.jsonl` and `blob-verification-failures.json` for source-blob integrity.
- `page-content-transitions.jsonl` for every adjacent sampled page version comparison.
- `pe-candidates.jsonl`, `large-private-executable-regions.json`, and per-artifact provenance JSON for exact fragment/recovery boundaries.
- `raw-driver-buffer-recovery.json`, `raw-driver-union-source-observations.jsonl`, offset-labelled exact fragments, the sparse non-original convenience view, and the validated raw file for driver provenance.
- `resident-artifact-categories.json` and the redacted-only string/credential ledgers for readable data.
- `analysis/process/CROSS-RUN-COMPARISON.json` for role-by-role later-session confirmation.
- `analysis/process/REDACTION-AUDIT.json` for a value-free, reproducible scan of both derived directories and this report.

Each derived directory contains a self-excluding `SHA256SUMS`. The exact fragments and their provenance manifests are authoritative; `EasyAntiCheat_EOS.sys-raw-union-SPARSE-NOT-ORIGINAL.bin` fills holes with zero only for navigation and its hash is explicitly not an original-file hash.

## What remains unrecoverable from these captures

No claim of “everything that happened” is supportable from snapshot polling alone. Specifically unrecoverable are events wholly between polls, six failed first-run wrapper pages, exact ordering of reads within a poll as if simultaneous, freed/overwritten pre-observation data, direct API/function/syscall call edges, arguments and return values, packet contents and ordering, IPC payloads, creator/parent causality, execution coverage within private regions, and the lifetime of an ordinary non-EAC-suffixed game process that was never sampled. Absence from these ledgers means only “not observed under this selector and cadence,” not “did not occur.”
