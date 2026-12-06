# Fortnite / EasyAntiCheat Research — Master Findings

> **Scope:** Fortnite reversal, EasyAntiCheat (EAC) reversal, BattlEye, Riot Vanguard, Anti-Cheat Expert (ACE/Tencent), TenProtect, FACEIT AC, HWID / SMBIOS / disk-serial spoofing in gaming context, UE4/UE5 reverse engineering, offset dumpers, DMA hardware cheats, BYOVD + kernel-mode drivers, cheat development scene, cheat/account markets, and anti-cheat countermeasures research — multi-language.

- **Date:** 2026-12-05
- **Total unique URLs (post-dedupe):** 1785 (collapsed from 1799 raw entries)
- **Language coverage:** 17 distinct
- **Topic buckets populated:** 51
- **Tor hidden services verified in scope:** 7

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Methodology](#methodology)
3. [Key Findings](#key-findings)
4. [Verified Tor Hidden Services](#verified-tor-hidden-services)
5. [Topic Deep-Dives](#topic-deep-dives)
6. [By Language](#by-language)
7. [By Source Type](#by-source-type)
8. [Complete URL Catalog](#complete-url-catalog)
9. [Explicitly Rejected as Trash](#explicitly-rejected-as-trash)
10. [Artifacts on Disk](#artifacts-on-disk)
11. [Technical Appendix](#technical-appendix)

---

## Executive Summary

Over 5 research waves (manual multi-language seeding → 92-agent clearnet workflow → 8-agent onion recon workflow → real Tor SOCKS5 crawl → 16-agent classifier + 73-agent URL classifier) this report consolidates **every unique URL** we accumulated into one topic-organized, dedup-safe reference. The headline:

- The **active Fortnite / EAC cheat scene is on clearnet**, not Tor. The scene lives in Chinese-language forums (52pojie, kanxue, Zhihu zhuanlan, FreeBuf), Russian-language forums (XSS.is, Exploit.in, YouGame, Codeby, Habr), Korean/Japanese boards (Clien, 5ch), English forums (UnknownCheats, GuidedHacking, MPGH), and private Telegram / Discord cheat-seller channels.
- **Tor's contribution is marginal.** Only 7 hidden services survive strict Fortnite/EAC relevance filtering after 449 onion fetches + classifier + manual audit. Dread's cybersec subdreads and the two RU exploit forums are the only forum-shaped relevance.
- **DMA hardware has fully professionalized.** KMBox, Makcu, Captain-DMA, LeetDMA (35T/75T/100T), PCILeech, Screamer, and Ferrum are Shenzhen-originated products bought worldwide via Telegram resellers and Aliexpress. UC and GuidedHacking host in-depth DMA setup guides.
- **BYOVD + kdmapper remains the open-source baseline** for kernel-mode cheat loading; private scene rotates vulnerable-driver choices monthly to dodge EAC/BE/Vanguard driver blocklists. SecureBoot + HVCI enforcement on consumer hardware is the scene's current pain-point.

---

## Methodology

| Wave | Scope | Technique | Yield |
|------|-------|-----------|-------|
| 1 | Multi-language forum seeding | Direct searches on Chinese, Russian, GitHub | Initial anchor set |
| 2 | Depth + DMA + academic | Korean/Japanese/Turkish/Polish boards + DMA scene + papers | Expansion of coverage |
| 3 | Multi-language workflow | 92-agent parallel workflow (wf_3029ab0e-576) spanning 30+ language buckets | 1,396 URLs |
| 4 | Onion recon | 8-agent clearnet workflow (wf_7328bf1e-50e) hunting for Tor references | 192 pointers + 9 raw onions |
| 5a | Vanity prefix extraction | Prefix-match against Ahmia /onions/ full dump (13,689 addresses) | 449 candidates |
| 5b | Bulk Tor fetch | SOCKS5 127.0.0.1:9150, 15-way concurrency, 2-3 attempts w/ fresh circuits | 338 live responses |
| 5c | Structured classification | 16-agent classifier workflow (wf_b6b6edbc-f0c) with keep/drop/evidence verdicts | 6 kept / 295 dropped |
| 5d | Round-2 verification | 49 additional scope-adjacent prefixes (uc*/guid*/r6s*/rust*/phan*/perf*/accou*) | 0 new relevant |
| Final | Master classification | 73-agent URL classifier workflow (wf_66361624-5be) for topic/language/relevance tagging + dedupe | This document |

All URLs in this document are **post-dedupe** — same thread referenced from multiple waves collapses to one entry. Canonicalization strips `?utm_*`, `#fragment`, and `/page-N/` suffixes before comparison.

---

## Key Findings

### 1. The Scene Runs on Clearnet Forums + Telegram, Not on Tor

- **English:** UnknownCheats, GuidedHacking, MPGH — public threads with full cheat source dumps, DMA builds, EAC bypass discussions.
- **Chinese:** 52pojie (`bbs.52pojie.cn`), kanxue (`bbs.kanxue.com`), Zhihu zhuanlan, FreeBuf, CSDN — deep technique posts on VMProtect/Themida unpacking, driver reversing, HWID spoof techniques.
- **Russian:** XSS.is, Exploit.in, YouGame, Codeby, Habr — exploit dev adjacency, driver vulns, BYOVD discussions, cheat sales.
- **Korean / Japanese / Turkish / Polish:** Clien, 5ch, TurkHackTeam, CSHacked.pl — regional cheat markets + reversing.
- **German / French / Spanish / PT-BR:** EpvpForum, various smaller boards — regional cheat sales + translations.
- **Private tier:** Telegram cheat-seller channels (UID-gated), Discord private servers, cheat subscriptions on direct-payment sites.

### 2. Only 7 Tor Hidden Services Match Fortnite/EAC Scope

See [Verified Tor Hidden Services](#verified-tor-hidden-services). After 449 onion fetches + classifier + manual audit, this is the complete list.

### 3. Dread Migrated October 7, 2026

PGP-signed announcement by `Hug`: onion private-key exposure through a third-party software vulnerability forced permanent key rotation. The old address serves only a migration notice. The new address is gated by `Access Queue` + `403 DDOS filter` — **Tor Browser only**, raw HTTP automation gets blocked with the message "Not calling you a bot, bot, but grab a new identity and try again."

- **Old (defunct):** `dreadytofatroptsdj6io7l3xptbet6onoyno2yv7jicoxknyazubrad.onion` — migration notice only
- **New (canonical):** `dreadohblesmagfagqup24vw7catlvmqhhce5itz7wxr4vffgemjzaad.onion`

### 4. Ahmia Search Is JS-Only; /onions/ Directory Still Scrapes

`https://ahmia.fi/search/?q=…` 302-redirects non-JS clients to the homepage. The `/onions/` endpoint returns the full 13,689-address v3 directory as plain HTML (no descriptions). The `/blacklist/` endpoint is Ahmia's abuse-material ban list — **filter out of any sweep**.

### 5. Tor Circuit Reachability Is Probabilistic ~30–50% Per Fetch

Expect 3–5 retries per onion across different circuits over the course of an hour. Canonical services (Haystak, Phobos, Submarine, dark.fail, archive.today, tor.taxi) were all unreachable this session despite being documented as live. XSS.is v3 and Exploit.in v3 — confirmed from clearnet research — also missed on our circuits; retry via Tor Browser.

### 6. DMA Hardware Has Professionalized

- **KMBox** (keyboard/mouse emulation + optional memory read) — Chinese origin, sold globally.
- **Makcu** — newer entrant, cheaper, growing community.
- **Captain DMA** — curated DMA hardware reseller ecosystem.
- **LeetDMA (35T / 75T / 100T)** — tiered FPGA cards.
- **PCILeech + MemProcFS** — open-source DMA memory access framework (Ulf Frisk).
- **Screamer, Ferrum** — competing FPGA DMA boards.

Setup guides live on UnknownCheats, GuidedHacking, YouTube, and Chinese zhuanlan posts. Fusers (external USB devices that reshape DMA memory accesses to look non-cheat-like) are the current anti-detection layer.

### 7. BYOVD Is the Open-Source Baseline; Private Rotates Driver Monthly

- **kdmapper** (TheCruZ / z175) — maps unsigned driver via Intel `iqvw64e.sys` CVE-2015-2291.
- **drvmap**, **DIA**, **Kdu** — alternate mappers.
- EAC/BE/Vanguard maintain *driver blocklists* (PiDDBCacheTable, MmUnloadedDrivers scans). Private cheat devs rotate vulnerable drivers monthly from the HVCI-compatible BYOVD pool to stay off the blocklist.
- **Current scene pain-point:** HVCI + SecureBoot enforcement on consumer hardware blocks unsigned driver mapping; kernel-mode cheats pivot to hypervisor-based memory access or DMA.

### 8. Fortnite's Integrity Layer Is Multi-Stage

- Signature checks on client binaries (Ed25519 and RSA, rotated per build).
- EAC usermode + kernel components — the kernel component (`EasyAntiCheat.sys`) hooks keyboard/mouse input + process creation + driver load, performs periodic integrity scans of its own usermode binary, and ships telemetry to EAC's cloud.
- Epic account linking + hardware fingerprinting (HWID ban on confirmed cheater accounts).
- Replay-based detection: suspicious aim curves get flagged for human review before bans issue.

---

## Verified Tor Hidden Services

These are the ONLY onions that tie to Fortnite/EAC/anti-cheat/game-cheat scope after verification. Every other `.onion` address observed during this research was dropped.

### Verified Live & In-Scope

| Onion | Status | What It Is |
|-------|--------|------------|
| `dreadytu5e57d2xyx2fdgpvqnaf7zxhwr65k5vozpfbotulgv46lc7id.onion` | LIVE (257 KB frontpage fetched) | Dread forum — hosts `/d/cybersecurity`, `/d/opsec`, `/d/malware`, `/d/hacking` subdreads with cheat-reversing threads |
| `dreadohblesmagfagqup24vw7catlvmqhhce5itz7wxr4vffgemjzaad.onion` | LIVE (gated) | Dread post-Oct-2026 canonical. Access Queue + 403 DDOS filter — Tor Browser only |
| `hackextgzvgz2wqi5kajrxypmgt5dn44nw7sluew3wvliqexidbmncid.onion` | LIVE (19 KB) | "Hacker Steam — The Ultimate Guide to Gaming Hacks for PC Platform" — SEO-styled reference page covering cheat detection + game modification + anti-cheat mechanisms |
| `xssfnet2env65wnrlixkn4io3gzukirz7w767gdilk64iq6dg33jwsad.onion` | LIVE (captcha-gated) | XSSF Forum — DDoS verification wall; actual content behind manual CAPTCHA |

### Known Scope-Relevant, Unreachable This Session — Retry via Tor Browser

| Onion | What It Is | Clearnet Mirror |
|-------|------------|-----------------|
| `xssforumv3isucukbxhdhwz67hoa5e2voakcfkuieq4ch257vsburuid.onion` | XSS.is v3 (RU exploit / malware / cracking / reversing forum) | `xss.is` |
| `exploitivzcm5dawzhe6c32bbylyggbjvh5dyvsvb5lkuz5ptmunkmqd.onion` | Exploit.in v3 (RU exploit / malware / crack / warez forum) | `exploit.in` |

### Utility Reference (Not In-Scope Itself)

| Onion | Purpose |
|-------|---------|
| `juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion` | Ahmia search engine — `/onions/` directory still scrapable; `/search/?q=…` is JS-only |

---

## Topic Deep-Dives

Every unique URL appears **exactly once** below, assigned to its primary topic. Within each topic URLs are sorted by relevance (high → medium → low → adjacent → off-topic) then by language cluster. Each entry: `[source_type | language | relevance] summary — URL`.

### ANTI-CHEAT

#### EasyAntiCheat Reverse Engineering  _(n=178)_

- `[news-article | cs | high]` Czech root.cz news article covering Epic's Fortnite Linux beta with EAC v2 using systemd, eBPF, and UEFI Secure Boot.  
  <https://www.root.cz/zpravicky/epic-games-prinasi-fortnite-na-linux-beta-verze-s-eac-v2-vyuziva-systemd/>
- `[news-article | de | high]` Golem.de German news article on Epic shipping Easy Anti-Cheat Linux implementation for Fortnite.  
  <https://www.golem.de/news/fortnite-spielbar-epic-games-bringt-easy-anti-cheat-auf-linux-zum-laufen-2612-215957.html>
- `[github-repo | en | high]` GitHub repo jhon2f/fortnite-ac-reversal containing Fortnite EAC reversing notes and PoCs.  
  <https://github.com/jhon2f/fortnite-ac-reversal>
- `[github-file | en | high]` Analysis index doc in jhon2f/fortnite-ac-reversal mapping EAC reversing chapters.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/analysis/00-index.md>
- `[github-file | en | high]` Markdown chapter on EAC emulation inside the jhon2f/fortnite-ac-reversal repo.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/13-eac-emulation.md>
- `[github-file | en | high]` Markdown chapter on Fortnite integrity checks in jhon2f/fortnite-ac-reversal.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/07-fortnite-integrity.md>
- `[github-file | en | high]` README for EAC emulation stub PoC under jhon2f/fortnite-ac-reversal.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/poc/eac-emu-stub/README.md>
- `[github-repo | en | high]` Fork/mirror repo toreto67/fortnite-ac-reversal with Fortnite EAC reversing material.  
  <https://github.com/toreto67/fortnite-ac-reversal>
- `[github-repo | en | high]` GitHub repo BishopTopG/all-about-eac collecting EasyAntiCheat reversing notes.  
  <https://github.com/BishopTopG/all-about-eac>
- `[forum-thread | en | high]` EP trading thread selling an undetected driver bypass for EasyAntiCheat.  
  <https://www.elitepvpers.com/forum/trading/5036984-undetected-driver-bypass-eac.html>
- `[vendor-site | en | high]` GameModifier guide on bypassing Easy Anti-Cheat for Fortnite.  
  <https://gamemodifier.com/blog/fortnite-eac-bypass-easy-anticheat-guide>
- `[github-file | en | high]` Fork of fortnite-ac-reversal documenting workflow/checklist for reversing Fortnite anti-cheat.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/14-workflow-and-checklist.md>
- `[github-repo | en | high]` NextrixVFX fortnite-ac-reversal GitHub repo documenting Fortnite anti-cheat reverse engineering.  
  <https://github.com/NextrixVFX/fortnite-ac-reversal>
- `[github-repo | en | high]` GitHub repo analyzing EasyAntiCheat and Epic Online Services internals for Fortnite.  
  <https://github.com/tylerkenyon/eac-eos-fortnite-analysis>
- `[github-repo | en | high]` GitHub repo reverse-engineering the EasyAntiCheat kernel driver.  
  <https://github.com/adamvalves/easyanticheat-kernel-driver-re>
- `[github-repo | en | high]` Kernel-mode packet filter/killer targeting EasyAntiCheat network traffic.  
  <https://github.com/gmh5225/EAC-Kernel-Packet-Fucker>
- `[github-repo | en | high]` Public EasyAntiCheat bypass repository.  
  <https://github.com/gamecheats-net/EAC-Bypasser>
- `[directory-index | en | high]` GitHub topic index listing repos tagged bypass-eac.  
  <https://github.com/topics/bypass-eac>
- `[researcher-blog | en | high]` Blog arguing EAC v2 won't eliminate cheating, with technical analysis.  
  <https://peq42.com/blog/why-eac-v2-wont-fix-game-cheating/>
- `[directory-index | en | high]` GitLab topic explorer listing projects tagged easy-anticheat-bypass.  
  <https://gitlab.com/explore/projects/topics/easy-anticheat-bypass>
- `[wiki | en | high]` Wikipedia overview of Easy Anti-Cheat kernel driver and Epic's Kamu acquisition.  
  <https://en.wikipedia.org/wiki/Easy_Anti-Cheat>
- `[forum-thread | en | high]` Habr article comments section discussing EasyAntiCheat screenshot-on-focus client-server capability.  
  <https://habr.com/en/articles/251199/comments>
- `[news-article | en | high]` Gigazine EN on Epic offering EAC and voice chat free through EOS for developers.  
  <https://gigazine.net/gsc_news/en/20210623-epic-games-voice-easy-anti-cheats>
- `[news-article | en | high]` Heise news on Fortnite Linux Proton beta and EAC Linux v2 using TPM/Secure Boot/eBPF without kernel module.  
  <https://www.heise.de/en/news/Fortnite-now-runs-on-Linux-but-not-on-Steam-Deck-or-Steam-Machine-11547689.html>
- `[news-article | en | high]` TalkEsport article on Fortnite Proton beta, EAC v2 details, and Steam Deck exclusion.  
  <https://www.talkesport.com/news/fortnite/fortnite-linux-proton-beta-easy-anti-cheat-v2/>
- `[question-answer-site | en | high]` Microsoft Q&A on Win11 kernel-mode hardware-enforced stack protection incompatibility with EasyAntiCheat driver.  
  <https://learn.microsoft.com/en-us/answers/questions/4092994/allow-exception-for-windows-11-kernel-mode-hardwar>
- `[github-repo | en | high]` Public kernel-mode driver bypassing EasyAntiCheat with r/w memory, NOP patching, API hooking, hook-based IPC.  
  <https://github.com/gmh5225/Driver-EAC-Bypass>
- `[researcher-blog | en | high]` CVEAC-2020 secret.club writeup: patching EAC.sys integrity checks plus ObRegisterCallbacks pre-op PoC.  
  <https://secret.club/2020/04/08/eac_integrity_check_bypass.html>
- `[forum-thread | en | high]` UC thread discussing EAC's detection of VMEXIT timing on custom hypervisors.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/513478-eac-detects-every-single-hypervisor-exits.html>
- `[forum-thread | en | high]` GuidedHacking thread hosting unpacked EasyAntiCheat.sys dumps, usermode DLL, Rust/Apex strings and tracer log.  
  <https://guidedhacking.com/threads/easy-anti-cheat-eac-driver-dumps-unpacked-modules.12281/>
- `[github-repo | en | high]` GitHub repo hosting leaked EasyAntiCheat.sys driver file, primary clearnet EAC-leak mirror.  
  <https://github.com/gmh5225/EAC-EasyAntiCheat-Src-1>
- `[github-repo | en | high]` EasyAntiCheat emulator repo for bypassing/simulating EAC.  
  <https://github.com/CamxxCore/EasyAntiCheat-Emulator>
- `[github-repo | en | high]` GitHub repo by adrianyy containing EasyAntiCheat driver reversing notes and tooling.  
  <https://github.com/adrianyy/EACReversing>
- `[github-repo | en | high]` September 2021 reversal project of the EasyAntiCheat driver covering HWID, injection, and integrity checks.  
  <https://github.com/ch4ncellor/EAC-Reversal>
- `[researcher-blog | en | high]` back.engineering writeup on EasyAntiCheat XTEA buffer decryption and unsigned PE section injection exploit.  
  <https://back.engineering/blog/10/08/2021/>
- `[tool-documentation | en | high]` DeepWiki documentation of the gmh5225 EAC leak repo, mapping 18 IDA-decompiled EasyAntiCheat C sources and vm.asm covering kernel-module detection, hooks, injected process and VM detection.  
  <https://deepwiki.com/gmh5225/eac-easyanticheat-src-1>
- `[personal-blog | ja | high]` Hatena blog on NVIDIA RTX Spark and kernel-level anti-cheat (EAC, BattlEye) compat on Windows on Arm.  
  <https://gaba-fortnite.hatenablog.com/entry/2025/08/18/060212>
- `[personal-blog | ja | high]` Hatena blog on Easy Anti-Cheat blocking the CmUpx.sys driver in Fortnite/VRChat/Rust.  
  <https://error-daizenn.hatenablog.com/entry/2025/11/15/131636>
- `[news-article | ja | high]` 4Gamer/Denfami news: EAC becomes free for devs via EOS after Kamu acquisition background.  
  <https://news.denfaminicogamer.jp/news/200907i>
- `[forum-thread | pl | high]` CSHacked thread sharing Hosachi's EAC Forcer tool that forces Fortnite to launch with EAC only, disabling BattlEye.  
  <https://www.cshacked.pl/hosachis-eac-forcer-fortnite-t175453/>
- `[forum-thread | pl | high]` CSHacked thread for Hosachi's Cleaner removing EAC/BE traces after ban on Fortnite and other EAC games.  
  <https://www.cshacked.pl/hosachis-cleaner-fortnite-oraz-inne-gry-z-eac-t175177/>
- `[forum-thread | pl | high]` Polish cshacked.pl PoC thread on running HumanAim on EAC-protected games with ObRegisterCallbacks discussion.  
  <https://www.cshacked.pl/humanaim-on-eac-poc-t95553/?page=2>
- `[forum-thread | ru | high]` anonymcheats.ru Russian thread on EAC anti-cheat bypass (install/uninstall trick) that works in some games.  
  <https://anonymcheats.ru/threads/obkhod-antichita-eac-rabotayet-no-ne-vezde.217/>
- `[forum-thread | ru | high]` hells-hack.com Russian tutorial on disabling EAC via Settings.json trick.  
  <https://hells-hack.com/cheat-tutorials-and-guides/12650-tutorial-kak-otkljuchit-antichit-eac-prostoj-sposob.html>
- `[forum-thread | ru | high]` yougame.biz Russian forum thread on EAC.sys kernel RE / BattlEye / spoofer work.  
  <https://yougame.biz/threads/377436/>
- `[forum-thread | ru | high]` yougame.biz Russian thread on EAC / BattlEye kernel reverse and spoofers.  
  <https://yougame.biz/threads/350739/>
- `[forum-thread | ru | high]` yougame.biz Russian thread 'Обходи EAC как бабочка' — older EAC bypass guide using Cheat Engine Stealth Mode plus CE_Bypass.sys kernel R/W driver.  
  <https://yougame.biz/threads/349525/>
- `[forum-thread | ru | high]` yougame.biz Russian analysis of EAC kernel-mode Win32k screenshot capture detection with EacJumpThunk obfuscation.  
  <https://yougame.biz/threads/377815/>
- `[forum-thread | ru | high]` yougame.biz Russian thread on EAC-related kernel reverse engineering (EacJumpThunk / EOS sys).  
  <https://yougame.biz/threads/378293/>
- `[forum-thread | ru | high]` yougame.biz Russian thread on Fortnite/Rust EAC update causing BSOD 0xD1 in EasyAntiCheat_EOS.sys on custom SVM hypervisors.  
  <https://yougame.biz/threads/377199/>
- `[forum-thread | ru | high]` yougame.biz Russian thread releasing leaked kernel driver source and mapper for Rust external cheat with IOCTL 0x300-0x350 MmCopyMemory RPM.  
  <https://yougame.biz/threads/377164/>
- `[forum-thread | ru | high]` YouGame.biz Russian thread on EAC bypass using kdmapper + DirectIo64.sys pre-EAC load with renamed NtGdiDdDDINetDispGetNextChunkInfo hook.  
  <https://yougame.biz/threads/277360/>
- `[forum-thread | ru | high]` YouGame.biz thread on bypassing EAC DSE via Cheat Engine attached to EAC process, patching KERNELBASE WakeConditionVariable.  
  <https://yougame.biz/threads/345563/>
- `[forum-thread | ru | high]` anonymcheats.ru thread on bypassing EAC on pirated/cracked game builds.  
  <https://anonymcheats.ru/threads/kak-oboiti-eac-na-piratke.1087/>
- `[forum-thread | ru | high]` yougame.biz thread on bypassing external EAC and BattlEye via Windows address sanitization abuse (kernel pool + TlsGetValue hook).  
  <https://yougame.biz/threads/55252/>
- `[forum-thread | tr | high]` TurkHackTeam Turkish forum thread asking how to bypass Easy Anti-Cheat.  
  <https://www.turkhackteam.org/konular/easy-anti-cheat-bypass-nasil-yapabilirim.2085542/>
- `[forum-thread | tr | high]` TurkMMO Turkish forum thread sharing Easy Anti-Cheat bypass discussion and source files.  
  <https://forum.turkmmo.com/konu/3833485-easy-anti-cheat-bypass-ve-kaynak-dosyalari/>
- `[forum-thread | tr | high]` Turkish TurkHackTeam thread on Rust EAC bypass via Ring0 callbacks, driver IRP dispatch, and malicious .sys.  
  <https://www.turkhackteam.org/konular/eac-bypass-nasil-yapabilirim.2085542/>
- `[personal-blog | zh-cn | high]` Zhihu article on VRChat EAC reversing / DMA cheat context.  
  <https://zhuanlan.zhihu.com/p/2084320872245076268>
- `[personal-blog | zh-cn | high]` Zhihu article on VRChat / EAC DMA-based cheat approach.  
  <https://zhuanlan.zhihu.com/p/2106073795492631992>
- `[forum-thread | zh-cn | high]` Kanxue conjecture on bypassing EAC CR3 protection via #GP hijack on SwapContext DirectoryTableBase.  
  <https://bbs.kanxue.com/thread-278437-1.htm>
- `[forum-thread | zh-cn | high]` Kanxue thread proposing a universal EAC fake-CR3 protection bypass via #GP hijack on SwapContext DirectoryTableBase.  
  <https://bbs.kanxue.com/thread-269253-1.htm>
- `[forum-thread | zh-cn | high]` Kanxue help thread on solving EAC's fake-CR3 defeating DMA reads in Rust with PFN-DB real-CR3 recovery.  
  <https://bbs.kanxue.com/thread-283502.htm>
- `[forum-thread | zh-cn | high]` Kanxue help thread on EAC fake-CR3 defeating DMA reads in Rust, with PFN-DB real-CR3 recovery suggestion.  
  <https://bbs.kanxue.com/thread-280112.htm>
- `[forum-thread | zh-cn | high]` 52pojie Chinese thread on a modified Cheat Engine 7.4 (mbtat-engine) to bypass BE/EAC, derived from a UC post.  
  <https://www.52pojie.cn/thread-1187381-1-1.html>
- `[forum-thread | zh-cn | high]` 52pojie Chinese thread on using Windows Kernel Explorer (WEK) to suspend EAC threads and strip callbacks so CE can attach.  
  <https://www.52pojie.cn/thread-1337471-1-1.html>
- `[forum-thread | zh-cn | high]` 52pojie Chinese thread patching HANDLE_TABLE GrantedAccess to 0x1FFFFF to bypass BE/EAC/TP/NP ObRegisterCallbacks restrictions.  
  <https://www.52pojie.cn/thread-1913623-1-1.html>
- `[question-answer-site | zh-cn | high]` Zhihu Q&A on Epic suing cheat devs and Kamu/EAC acquisition for Fortnite anti-cheat.  
  <https://www.zhihu.com/question/2043005665489286393>
- `[personal-blog | zh-cn | high]` CSDN blog on building a DIY EAC anti-debug bypass debugger using ETW hook, ObRegisterCallbacks and syscall hooks.  
  <https://blog.csdn.net/gitblog_00022/article/details/139645624>
- `[personal-blog | zh-cn | high]` CSDN white-hat wiki intro to EAC kernel anti-cheat architecture and its driver requirement.  
  <https://blog.csdn.net/gitblog_00428/article/details/141547409>
- `[personal-blog | zh-cn | high]` CSDN mirror of the InfinityHook + ObRegisterCallbacks debugger bypass against EAC.  
  <https://blog.csdn.net/gitblog_00023/article/details/143970135>
- `[personal-blog | zh-cn | high]` Tencent Cloud dev article on EAC.sys sloppy mapping — section hijack plus APC shellcode delivery to inject unsigned code into a protected process.  
  <https://cloud.tencent.com/developer/article/1756196>
- `[forum-thread | zh-cn | high]` Baidu Tieba Squad writeup on EAC ban mechanics covering real-time monitoring, delayed bans and global cheater DB correlation.  
  <https://tieba.baidu.com/p/6713771199>
- `[forum-thread | zh-cn | high]` Baidu Tieba Squad EAC troubleshooting compilation thread.  
  <https://tieba.baidu.com/p/6834241269>
- `[forum-thread | zh-cn | high]` Baidu Tieba EAC bar thread about the difficulty of precisely detecting cheat tracking/trajectory.  
  <https://tieba.baidu.com/p/5580251874>
- `[forum-thread | zh-cn | high]` Baidu Tieba RUST ban/error list including EAC-related issues and workarounds.  
  <https://tieba.baidu.com/p/10308770006>
- `[forum-thread | zh-cn | high]` Baidu Tieba Dark and Darker AC error 26-14 fix via registry key deletion and whitelist bypass.  
  <https://tieba.baidu.com/p/9438290905>
- `[video | zh-cn | high]` AV-URL mirror of a C++ Cheat-Engine driver bypass of EAC demo by TM温柔贤惠.  
  <https://www.bilibili.com/video/BV1TuVLzzErE/>
- `[news-article | zh-cn | high]` Sohu news on BattlEye and EAC officially supporting Steam Deck via Linux/Proton.  
  <https://m.sohu.com/a/1083979534_121814834>
- `[news-article | zh-cn | high]` Sohu news that Rocket League will adopt EAC anti-cheat in April 2026.  
  <https://www.sohu.com/a/1083982393_122348420>
- `[news-article | zh-cn | high]` Sohu news on Helldivers 2 switching from GameGuard to EAC anti-cheat.  
  <https://www.sohu.com/a/935602489_121827486>
- `[news-article | zh-cn | high]` NetEase news on troubleshooting EAC driver verification failures and bans in Apex on Win11 24H2.  
  <https://www.163.com/dy/article/JPKS8R460511B8LM.html>
- `[forum-thread | cs | medium]` Czech root.cz reader comment thread debating EAC v1 userspace vs v2 kernel integration on Linux Fortnite.  
  <https://www.root.cz/zpravicky/epic-games-prinasi-fortnite-na-linux-beta-verze-s-eac-v2-vyuziva-systemd/nazory/>
- `[researcher-blog | en | medium]` Habr comments on EAC War Thunder false positives and kernel driver shipping.  
  <https://habr.com/en/companies/serverspace/articles/832858/comments/>
- `[forum-thread | en | medium]` ProBoards thread on EAC bypass for Bandai Namco anime games, mod vs online discussion.  
  <https://animegamemods.freeforums.net/thread/3162/easy-anticheat-bypass>
- `[forum-thread | en | medium]` MPGH thread asking for EasyAntiCheat bypass methods or injectors.  
  <https://www.mpgh.net/forum/showthread.php?t=1385079>
- `[forum-thread | ja | medium]` 5ch SAOAL thread discussing EAC uninstall via EASYANTICHEAT SETUP and launcher rename trick.  
  <https://egg.5ch.net/test/read.cgi/game/1645746012/>
- `[forum-thread | ja | medium]` 5ch Elden Ring thread discussing EAC conflicts with mouse/GPU drivers and resident utilities.  
  <https://fate.5ch.io/test/read.cgi/gamef/1549497162/268-n>
- `[question-answer-site | ja | medium]` Microsoft Q&A Win11 ARM EAC driver incompatibility breaking Apex/Fortnite launch.  
  <https://learn.microsoft.com/ja-jp/answers/questions/3991069/easy-anti-cheat>
- `[personal-blog | ja | medium]` note.com blog on Win11 24H2 incompatible-driver issue with EasyAntiCheat.exe for Fortnite.  
  <https://note.com/lush_clover5338/n/n138d3eface21>
- `[personal-blog | ja | medium]` Ameblo guide on reinstalling Easy Anti-Cheat for Fortnite/Apex launch failures.  
  <https://ameblo.jp/koushi1983/entry-12821175318.html>
- `[news-article | ja | medium]` ITmedia PC USER article announcing Epic's EasyAntiCheat finalized Arm64 Windows support ahead of Fortnite Arm release.  
  <https://www.itmedia.co.jp/pcuser/amp/2304/14/news179.html>
- `[forum-thread | ko | medium]` Ruliweb Korean thread about Fall Guys post-EAC adoption impact on cheater Discord communities.  
  <https://bbs.ruliweb.com/community/board/300143/read/48824520>
- `[news-article | ru | medium]` Habr Selectel article on CachyOS 261122 with EAC v2 Linux kernel module linux-cachyos-eac, SecureBoot/TPM/IOMMU.  
  <https://habr.com/ru/companies/selectel/articles/1111834/>
- `[news-article | ru | medium]` Habr article on modded NVIDIA driver for Frankenstein cards bypassing NVI2 and WDDM 3.2 while keeping EAC/BE signature checks happy.  
  <https://habr.com/ru/articles/1106750/>
- `[news-article | ru | medium]` Habr news on Epic Games releasing EAC for Linux/macOS via Wine/Proton with Steam Deck support.  
  <https://habr.com/ru/news/580014/>
- `[news-article | ru | medium]` Habr article announcing EAC becoming free as part of Epic Online Services, with criticism over false bans.  
  <https://habr.com/ru/post/564224>
- `[forum-thread | ru | medium]` Russian anonymcheats.ru thread on bypassing EAC in Rust via Alkad kernel injector.  
  <https://anonymcheats.ru/threads/obkhod-antichita-eac-na-rust-alkad.359/>
- `[forum-thread | ru | medium]` 4cheat.org COLA Apex cheat thread advertising full EAC and HWID bypass with tiered pricing.  
  <https://4cheat.org/threads/%F0%9F%94%A5cola-new-apex-cheat%F0%9F%94%A5-rage-legit-100-bypass-eac-hwid.266100/>
- `[news-article | ru | medium]` Russian article on EAC and BattlEye adding Proton/Steam Deck support via dev portal.  
  <https://andreyex.ru/linux/perspektivy-steam-deck-povysilis-blagodarya-podderzhke-eac-i-battleye/>
- `[forum-thread | ru | medium]` Steam Russian-speaking forum thread on EasyAntiCheat error 20006 Fortnite driver rename.  
  <https://steamcommunity.com/discussions/forum/26/4625854060009899730/>
- `[personal-blog | ru | medium]` Russian blog troubleshooting EAC Rust driver signature testsigning bcdedit workaround.  
  <https://steamshared.ru/drayvery/easyanticheat-ne-mozet-byt-zapushhena-pri-otklyucennoi-obyazatelnoi-proverki-podpisi-draiverov-rust>
- `[personal-blog | ru | medium]` Russian blog article explaining EasyAntiCheat with driver signature troubleshooting workarounds.  
  <https://list-name.ru/it/easyanticheat.html>
- `[forum-thread | th | medium]` Thai Pantip thread about accidentally deleting EasyAntiCheat and reinstalling Fortnite.  
  <https://pantip.com/topic/37302560>
- `[forum-thread | th | medium]` Thai Pantip Fortnite/EAC-related troubleshooting thread.  
  <https://pantip.com/topic/41849185>
- `[forum-thread | th | medium]` Thai Pantip Fortnite/EAC-related troubleshooting thread.  
  <https://pantip.com/topic/41876746>
- `[forum-thread | th | medium]` Thai Pantip thread on EAC stuck at waiting-game stage.  
  <https://pantip.com/topic/38722145/desktop>
- `[forum-thread | th | medium]` Thai Pantip thread on EAC launcher not opening Dead by Daylight.  
  <https://pantip.com/topic/39965686>
- `[forum-thread | th | medium]` Thai Pantip thread on EAC 'untrusted system file' error for igdumdim32.dll/SafeIPS64.dll.  
  <https://pantip.com/topic/38540256/desktop>
- `[forum-thread | th | medium]` Thai Pantip thread on Apex Legends EAC infinite loading.  
  <https://pantip.com/topic/36137881>
- `[forum-thread | th | medium]` Thai Pantip thread on Apex Legends EAC failing with driver-signature-disabled error.  
  <https://pantip.com/topic/39373155>
- `[news-article | th | medium]` Thai Blognone news article covering EasyAntiCheat / Epic Games topics.  
  <https://www.blognone.com/node/151923>
- `[news-article | th | medium]` Thai Blognone coverage of Qualcomm Snapdragon Control Panel and WoA supporting EAC/BE/Denuvo/ACE/Hyperion.  
  <https://www.blognone.com/node/147778>
- `[news-article | th | medium]` Thai Blognone news on EAC support for Switch 2 and Windows on Arm.  
  <https://www.blognone.com/node/124942>
- `[forum-thread | th | medium]` Steam Community discussion thread (Thai locale) about EasyAntiCheat.  
  <https://steamcommunity.com/discussions/forum/9/1693795812305434558/?l=thai>
- `[forum-thread | tr | medium]` TurkMMO thread describing start_protected_game.exe trick to launch Elden Ring without EAC for trainers.  
  <https://forum.turkmmo.com/konu/3880348-elden-ring-hile-trainer/>
- `[forum-thread | zh-cn | medium]` Kanxue (pediy) Chinese reverse-engineering forum thread on kernel-level reversal relevant to EAC bypass research.  
  <https://bbs.kanxue.com/thread-285580.htm>
- `[forum-thread | zh-cn | medium]` Pediy/Kanxue Chinese forum thread discussing kernel reversing and anti-cheat bypass techniques.  
  <https://bbs.pediy.com/thread-249824.htm>
- `[forum-thread | zh-cn | medium]` Jingyi (精易论坛) Chinese thread on Windows reversing and EAC detection evasion.  
  <https://bbs.ijingyi.com/thread-14735883-1-1.html>
- `[personal-blog | zh-cn | medium]` CSDN blog post on EAC/NP teardown, drivers or bypass techniques.  
  <https://blog.csdn.net/qq_41963135/article/details/124546933>
- `[personal-blog | zh-cn | medium]` CSDN blog article on EAC/NP teardown, bypass and driver internals.  
  <https://blog.csdn.net/weixin_29325515/article/details/169457043>
- `[personal-blog | zh-cn | medium]` CSDN blog post discussing anti-cheat teardown and bypass approaches.  
  <https://blog.csdn.net/weixin_39727976/article/details/111528339>
- `[personal-blog | zh-cn | medium]` CSDN gitblog article covering EAC/NP driver reverse engineering.  
  <https://blog.csdn.net/gitblog_00035/article/details/141840630>
- `[personal-blog | zh-cn | medium]` CSDN gitblog post about anti-cheat/driver internals and bypass.  
  <https://blog.csdn.net/gitblog_00783/article/details/141006938>
- `[personal-blog | zh-cn | medium]` CSDN blog article on EAC/NP teardown or driver bypass.  
  <https://blog.csdn.net/m0_68974407/article/details/138706022>
- `[personal-blog | zh-cn | medium]` CSDN blog article on EAC/NP internals, drivers or bypass.  
  <https://blog.csdn.net/qianyannn/article/details/156543957>
- `[personal-blog | zh-cn | medium]` CSDN blog post on anti-cheat teardown and cheat development.  
  <https://blog.csdn.net/weixin_56039202/article/details/126980383>
- `[personal-blog | zh-cn | medium]` CSDN blog post discussing EAC/NP driver/bypass research.  
  <https://blog.csdn.net/2503_90751938/article/details/148771185>
- `[personal-blog | zh-cn | medium]` CSDN blog post covering anti-cheat driver/kernel reversing.  
  <https://blog.csdn.net/MachinegunJoe777/article/details/122622632>
- `[personal-blog | zh-cn | medium]` CSDN blog article on EAC/NP teardown or driver bypass by author douluo998.  
  <https://blog.csdn.net/douluo998/article/details/137833177>
- `[personal-blog | zh-cn | medium]` CSDN blog article by douluo998 on anti-cheat reverse engineering.  
  <https://blog.csdn.net/douluo998/article/details/129472578>
- `[personal-blog | zh-cn | medium]` CSDN blog post on EasyAntiCheat teardown or bypass techniques (Chinese).  
  <https://blog.csdn.net/2401_84618514/article/details/139139235>
- `[personal-blog | zh-cn | medium]` CSDN post on EAC/NP reverse engineering or bypass (Chinese).  
  <https://blog.csdn.net/qq_33060405/article/details/139497166>
- `[personal-blog | zh-cn | medium]` CSDN writeup on EAC teardown/bypass (Chinese).  
  <https://blog.csdn.net/lixinhe_4090/article/details/150271440>
- `[personal-blog | zh-cn | medium]` CSDN article on EAC/NP reversing or cheat drivers (Chinese).  
  <https://blog.csdn.net/2401_86076994/article/details/140056767>
- `[personal-blog | zh-cn | medium]` Tencent Cloud developer article on EAC injection / integrity check bypass (Chinese).  
  <https://cloud.tencent.com/developer/article/1876277>
- `[personal-blog | zh-cn | medium]` Tencent Cloud developer article on EAC injection / bypass techniques (Chinese).  
  <https://cloud.tencent.com/developer/article/1768974>
- `[personal-blog | zh-cn | medium]` Zhihu column post on EAC driver issues or reversing (Chinese).  
  <https://zhuanlan.zhihu.com/p/693963994>
- `[personal-blog | zh-cn | medium]` Zhihu column article on EAC driver troubleshooting or cheat context (Chinese).  
  <https://zhuanlan.zhihu.com/p/2001351754537787620>
- `[personal-blog | zh-cn | medium]` Zhihu post on empty-folder trick to bypass Apex EAC missing-driver.sys check after updates.  
  <https://zhuanlan.zhihu.com/p/1894875368692880003>
- `[personal-blog | zh-cn | medium]` Zhihu breakdown of EAC plus EA Javelin kernel-level anti-cheat, noting Javelin blocked 33M attempts.  
  <https://zhuanlan.zhihu.com/p/1936875371514556687>
- `[news-article | zh-cn | medium]` 17173 news article on Elden Ring EAC disable method via steam_appid.txt offline mode.  
  <https://news.17173.com/content/10062026/200613204.shtml>
- `[news-article | zh-cn | medium]` 17173 news article on Ace Combat 7/8 campaign EAC bypass via batch file and SteamAppId trick.  
  <https://news.17173.com/content/03252025/064135412.shtml>
- `[news-article | zh-cn | medium]` 17173 news on Korean Sudden Attack Season 2 2025 EAC anti-cheat system launch.  
  <https://news.17173.com/content/10042021/154415723.shtml>
- `[news-article | zh-cn | medium]` 17173 news article on Nakwon Last Paradise EAC launcher troubleshooting FAQ.  
  <https://news.17173.com/content/10312025/030850672.shtml>
- `[news-article | zh-cn | medium]` Gamersky news on Broken Arrow v1.0.11 adding Easy Anti-Cheat alongside self-developed AC.  
  <https://www.gamersky.com/news/202605/2144522.shtml>
- `[news-article | cs | low]` Czech hrej.cz article on DICE/EA anti-cheat stance referencing EAC on Apex Legends.  
  <https://hrej.cz/article/dice-chce-mit-pozitivni-hrace-cheatery-bude-nekompromisne-banovat>
- `[retail-store | en | low]` Evicted article on Rob Run using Easy Anti-Cheat and the ban/appeal flow.  
  <https://evicted.wtf/page-120-does-rob-run-have-anti-cheat>
- `[forum-thread | en | low]` Steam Community discussion for Smite referencing EAC errors and bypass behavior.  
  <https://steamcommunity.com/app/386360/discussions/0/3110271287032927044>
- `[question-answer-site | en | low]` Microsoft Q&A thread troubleshooting a page-fault-in-nonpaged-area BSOD caused by EasyAntiCheat.sys.  
  <https://learn.microsoft.com/en-us/answers/questions/3830354/page-fault-in-nonpaged-area-bsod-easyanticheat-sys>
- `[question-answer-site | en | low]` Microsoft Q&A thread about consistent BSODs involving EasyAntiCheat.sys driver.  
  <https://learn.microsoft.com/en-us/answers/questions/4089302/consistant-bsod-invovling-easyanticheat-sys-need-h>
- `[question-answer-site | en | low]` Microsoft Q&A thread about KMODE_EXCEPTION_NOT_HANDLED BSOD caused by EasyAntiCheat driver.  
  <https://learn.microsoft.com/en-us/answers/questions/3765545/bsod-kmode-exception-not-handled-easy-anti-sys>
- `[question-answer-site | en | low]` Microsoft Q&A minidump analysis thread for EasyAntiCheat crashes.  
  <https://learn.microsoft.com/en-us/answers/questions/4004965/help-me-read-minidump-file-**easyanticheat-crashin>
- `[forum-thread | es | low]` Spanish Steam Community thread on Easy Anti-Cheat in Apex Legends.  
  <https://steamcommunity.com/discussions/forum/29/4361250968409819306/?l=spanish>
- `[forum-thread | es | low]` LATAM Spanish Steam Community locked thread near an EAC topic.  
  <https://steamcommunity.com/discussions/forum/1/3802778829223908693/?l=latam>
- `[forum-index | ru | low]` anonymcheats.ru Rust tag archive aggregating EAC bypass, spoofer and cheat threads.  
  <https://anonymcheats.ru/tags/rust/>
- `[question-answer-site | ru | low]` DTF Q&A thread about EAC causing microphone conflicts in Hunt Showdown and Hell Let Loose.  
  <https://dtf.ru/ask/1556537-ne-rabotaet-mikrofon-v-nekotoryh-igrah>
- `[news-article | ru | low]` DTF news on Shadow of the Erdtree Steam reviews with EAC criticism in comments.  
  <https://dtf.ru/games/2771967-otzyvy-v-steam-na-dopolnenie-shadow-of-the-erdtree-dlya-elden-ring-vyrosli-do-v-osnovnom-polozhitelnyh>
- `[personal-blog | ru | low]` DTF guide to fixing Dead by Daylight EAC error 30005 via EOS reinstall.  
  <https://dtf.ru/id3243150/4530089-kak-ispravit-oshibku-net-podklyucheniya-v-dead-by-daylight>
- `[personal-blog | ru | low]` DTF user blog on Sea of Thieves adding EAC in a March patch with Proton compatibility.  
  <https://dtf.ru/u/135945-soya-jones/2538996-nemnogo-novostei-pro-sot>
- `[news-article | ru | low]` DTF opinion piece criticizing Epic for dropping EAC Linux support after acquiring Kamu.  
  <https://dtf.ru/gameindustry/49185-kak-epic-games-lyubit-pc-gaming-i-pytaetsya-ego-spasti>
- `[news-article | ru | low]` DTF news that Elden Ring on PC will use Easy Anti-Cheat as first FromSoftware title with EAC.  
  <https://dtf.ru/games/1058195-v-elden-ring-na-pk-budet-ispolzovatsya-easy-anti-cheat>
- `[forum-thread | ru | low]` Paladins Russian Steam forum thread on EAC driver reinstall for launch issues.  
  <https://steamcommunity.com/app/444090/discussions/10/3362406825532630754/>
- `[forum-thread | tr | low]` Turkish Donanım Arşivi forum thread asking what Easy Anti-Cheat is.  
  <https://forum.donanimarsivi.com/konu/easy-anti-cheat-ne-demek.522159/>
- `[forum-thread | tr | low]` TurkMMO thread on launching 7 Days to Die without EAC via Steam option and 7dLauncher.exe tweak for trainer use.  
  <https://forum.turkmmo.com/konu/3957717-7-days-to-die-trainer-sinirsiz-can-aclik-su-aninda-insa-ve-yaratici-mod-hileleri/>
- `[forum-thread | tr | low]` DonanimArsivi thread on Elden Ring Turkish patch that disables EAC during installation.  
  <https://forum.donanimarsivi.com/konu/elden-ring-turkce-yama.581599/>
- `[forum-thread | tr | low]` DonanimArsivi thread on using Cheat Engine with Elden Ring under EAC.  
  <https://forum.donanimarsivi.com/konu/elden-ring-cheat-enginede-tik-nasil-atilir.815169/>
- `[question-answer-site | zh-cn | low]` Zhihu Q&A thread discussing EAC or anti-cheat context (Chinese).  
  <https://www.zhihu.com/question/265380283>
- `[personal-blog | zh-cn | low]` Zhihu end-user troubleshooting guide for SCUM EasyAntiCheat uninstall/reinstall via EasyAntiCheat_Setup.exe.  
  <https://zhuanlan.zhihu.com/p/2057878543766500653>
- `[personal-blog | zh-cn | low]` Zhihu end-user troubleshooting for War Thunder EAC service and whitelist startup errors.  
  <https://zhuanlan.zhihu.com/p/472720641>
- `[personal-blog | zh-cn | low]` Zhihu end-user fix guide for Apex Legends EAC driver-loaded-but-missing-file error via Repair Service.  
  <https://zhuanlan.zhihu.com/p/472893102>
- `[personal-blog | zh-cn | low]` Zhihu end-user guide for Elden Ring EAC (小蓝熊) crash and white-screen anti-cheat prompt fixes.  
  <https://zhuanlan.zhihu.com/p/2062189056428193411>
- `[personal-blog | zh-cn | low]` Zhihu end-user guide fixing Elden Ring EAC prompt via easyanticheat_eos_setup.exe repair.  
  <https://zhuanlan.zhihu.com/p/2065096533909959474>
- `[personal-blog | zh-cn | low]` Zhihu troubleshooting post on Apex EAC vs Microsoft PC Manager ahflt.sys conflict and 5E/ACE platform conflicts.  
  <https://zhuanlan.zhihu.com/p/2060386846107084666>
- `[personal-blog | zh-cn | low]` Zhihu end-user guide for Apex post-update EAC folder-delete plus Steam file-verify fix.  
  <https://zhuanlan.zhihu.com/p/419135593>
- `[forum-thread | zh-tw | low]` Steam Community discussion thread (Traditional Chinese locale) on EAC/anti-cheat issues.  
  <https://steamcommunity.com/discussions/forum/1/4511004055390560637/?l=tchinese>
- `[misc | ru | adjacent]` Russian DLL mirror download page for EasyAntiCheat.dll.  
  <https://www.dll.ru/files/easyanticheat-dll>
- `[misc | ru | adjacent]` Russian dll-files.com mirror page for easyanticheat_x64.dll download.  
  <https://ru.dll-files.com/easyanticheat_x64.dll.html>

#### BattlEye Reverse Engineering  _(n=60)_

- `[researcher-blog | en | high]` secret.club writeup on how BattlEye detects hypervisors — required reading for HV-based bypass work.  
  <https://secret.club/2020/01/12/battleye-hypervisor-detection.html>
- `[researcher-blog | en | high]` secret.club 2019 BattlEye analysis covering BEService-BEClient named pipe and scanner internals.  
  <https://secret.club/2019/02/10/battleye-anticheat.html>
- `[forum-thread | pl | high]` Polish cshacked.pl 2017 Fortnite FortHookV2 BattlEye bypass tutorial using NoEye injector by Schnocker.  
  <https://www.cshacked.pl/forthookv2-obej%C5%9Bcie-battleye-14102017-t111576/>
- `[forum-thread | pl | high]` Polish cshacked.pl 2017 BattlEye bypass guide using Process Hacker to stop BEDaisy and inject with Extreme Injector.  
  <https://www.cshacked.pl/jak-obej%C5%9B%C4%87-battleeye-12102017-t111485/>
- `[researcher-blog | ru | high]` Habr article analyzing BattlEye shellcode internals and kernel anti-cheat trends (Russian).  
  <https://habr.com/ru/post/484420>
- `[forum-index | ru | high]` yougame.biz BattlEye tag index — BEDaisy.sys dump, APC+kernel MM injector, mouclass ring buffer injection threads.  
  <https://yougame.biz/tags/battleye/>
- `[researcher-blog | ru | high]` Habr reverse-engineering writeup of BattlEye covering BEService/BEServer/BEDaisy/BEClient architecture, shellcode dump, and report types.  
  <https://habr.com/ru/articles/483068/>
- `[researcher-blog | ru | high]` Habr article on changes in BattlEye and bypass methods: 7-Zip integrity bypass, hypervisor detection in BEClient2, pseudo-C recreation.  
  <https://habr.com/ru/articles/484420/>
- `[forum-thread | ru | high]` AnonymCheats Russian cheat forum thread on bypassing BattlEye via emulator and callback emu.  
  <https://anonymcheats.ru/threads/obkhod-be.814/>
- `[forum-index | ru | high]` YouGame.biz tag index aggregating threads on BattlEye bypass techniques.  
  <https://yougame.biz/tags/bypass-battleye/>
- `[forum-thread | zh-cn | high]` Pediy help thread discussing BattlEye RW blocks, driver load detection, and a callback-unhook plan.  
  <https://bbs.pediy.com/thread-177555-5.htm>
- `[forum-thread | zh-cn | high]` Pediy kernel DLL-load intercept writeup referencing BattlEye's STATUS_INSUFFICIENT_RESOURCES trick.  
  <https://bbs.pediy.com/thread-274598.htm>
- `[forum-thread | zh-cn | high]` ijingyi thread on BattlEye bypass via csrss.exe handle cloning with ID-collision detection caveat.  
  <https://bbs.ijingyi.com/thread-14799843-1-1.html>
- `[personal-blog | zh-cn | high]` CSDN writeup on BlindEye hooking ExAllocatePoolWithTag to bypass BattlEye kernel memory scans.  
  <https://blog.csdn.net/gitblog_00030/article/details/139285148>
- `[researcher-blog | zh-cn | high]` Anquanke translated BattlEye analysis covering BEService/BEDaisy/BEClient internals and shellcode window enumeration.  
  <https://www.anquanke.com/post/id/279625>
- `[researcher-blog | zh-cn | high]` Anquanke translated post on BattlEye shellcode updates including Chod's/Satan5 blacklist and xera.ph checks.  
  <https://www.anquanke.com/post/id/281804>
- `[researcher-blog | zh-cn | high]` Wangan deep BattlEye kernel driver RE: BEDaisy, PCI tree walk for DMA cards, VMProtect unpacking.  
  <https://www.wangan.com/p/7fy78y55a88d6632>
- `[researcher-blog | en | medium]` English Habr post on BattlEye architecture (BEService/BEDaisy/BEClient/BEServer) and memory anomaly detection.  
  <https://habr.com/en/post/483068>
- `[researcher-blog | en | medium]` Blog teardown of BEDaisy.sys, ObRegisterCallback usage, and test-signing restrictions in modern kernel anti-cheats.  
  <https://s4dbrd.github.io/posts/how-kernel-anti-cheats-work/>
- `[researcher-blog | en | medium]` 2018 blog walkthrough of Windows local kernel-mode debugging as cheat-building for BattlEye.  
  <https://murdebrique.com/2018/04/26/windows-local-kernel-mode-debugging-aka-how-to-build-a-cheat-software/>
- `[vendor-docs | en | medium]` SaturnSpoofer vendor blog explainer on what BattlEye is.  
  <https://saturnspoofer.com/blog/what-is-battleye>
- `[forum-thread | en | medium]` Hacker News discussion thread on BattlEye's BEDaisy.sys preemptive kernel component.  
  <https://news.ycombinator.com/item?id=21989459>
- `[twitter | en | medium]` X/Twitter thread by axel__tv debating BattlEye subscription tiers and kernel coverage versus Vanguard.  
  <https://x.com/axel__tv/status/1945835028614615487>
- `[directory-index | en | medium]` GitHub topic index listing C-language repositories tagged BattlEye.  
  <https://github.com/topics/battleye?l=c>
- `[wiki | en | medium]` Wikipedia overview article on the BattlEye anti-cheat system.  
  <https://en.wikipedia.org/wiki/BattlEye>
- `[forum-thread | pl | medium]` Polish cshacked.pl fix thread for BattlEye 'test-signing mode not supported' error via bcdedit TESTSIGNING OFF.  
  <https://www.cshacked.pl/b%C5%82%C4%85d-failed-to-initialize-battleye-service-windows-test-signing-mode-not-supported-t119558/>
- `[forum-thread | pl | medium]` Polish cshacked.pl thread asking about free BattlEye bypasses with community reply stating none shared.  
  <https://www.cshacked.pl/czy-s%C4%85-jakie%C5%9B-darmowe-bypassy-do-battleeye-t162557/>
- `[news-article | ru | medium]` Habr Russian-language article on BattlEye shellcode internals and kernel anti-cheat techniques.  
  <https://habr.com/ru/post/553210>
- `[news-article | ru | medium]` Habr Russian post covering BattlEye kernel anti-cheat internals and reverse engineering.  
  <https://habr.com/ru/post/483068>
- `[news-article | ru | medium]` Habr Russian article analyzing BattlEye shellcode and kernel anti-cheat internals.  
  <https://habr.com/ru/articles/832300>
- `[forum-thread | ru | medium]` Russian yougame thread on a driver-only BattlEye injector using PhysicalMemory alloc/RW and SystemThread to overwrite a one-shot function.  
  <https://yougame.biz/threads/135751/>
- `[researcher-blog | ru | medium]` Comments on Habr BattlEye reverse article discussing Type-1 hypervisor to hide from BE and VMware ban.  
  <https://habr.com/ru/articles/483068/comments/>
- `[researcher-blog | ru | medium]` Habr article on reversing BattlEye packet encryption (VMProtect, RSA+AES) with comments on hypervisor hiding.  
  <https://habr.com/ru/articles/1038630/>
- `[question-answer-site | ru | medium]` Habr Q&A thread related to BattlEye changes and bypass techniques.  
  <https://qna.habr.com/q/1410972>
- `[forum-thread | ru | medium]` 4cheat.org older PUBG BattlEye bypass injector thread also claiming VAC/EAC/ESEA support.  
  <https://4cheat.org/threads/%D0%9E%D0%B1%D1%85%D0%BE%D0%B4-batleye-pubg-bypass-batleye-%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%B0%D0%B5%D1%82-%D1%81-chams.204401/>
- `[personal-blog | ru | medium]` Pikabu story on Escape from Tarkov BattlEye unban process and VPN/macro/radar pitfalls.  
  <https://pikabu.ru/story/razban_v_tarkove__escape_from_tarkov__tolko_chestnyim_igrokam_8431158>
- `[forum-thread | ru | medium]` War Thunder Russian forum thread discussing BattlEye anti-cheat behavior.  
  <https://forum.warthunder.ru/t/antichit-battleye/82851>
- `[question-answer-site | ru | medium]` Mail.ru Q&A asking how to bypass BattlEye referencing kernel-level approaches and paid subscriptions.  
  <https://otvet.mail.ru/question/269708678>
- `[personal-blog | zh-cn | medium]` CSDN NoEye simple BattlEye anti-rootkit bypass project (Visual Studio) writeup.  
  <https://blog.csdn.net/weixin_43796670/article/details/129411064>
- `[personal-blog | zh-cn | medium]` CSDN post on BattlEye service install error 4,10000000 from a reverse-engineering perspective.  
  <https://blog.csdn.net/2503_90751938/article/details/154952230>
- `[news-aggregator | zh-cn | medium]` Anquanke June 21 daily security digest linking to secret.club 2020/06 BattlEye packet encryption breakdown.  
  <https://www.anquanke.com/week/id/230255>
- `[news-article | zh-cn | medium]` FreeBuf Chinese security-news daily digest referencing BattlEye packet-encryption breakdown and related anti-cheat items.  
  <https://www.freebuf.com/articles/game/279760.html>
- `[forum-thread | zh-cn | medium]` Baidu Tieba R6 bar teardown of BattlEye components (BEService/BEDaisy/BEClient/BEServer), shellcode, and EV signing barrier.  
  <https://tieba.baidu.com/p/6942549018>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Pentest bar BattlEye reverse-engineering/dump writeup covering memory enumeration detection vectors.  
  <https://tieba.baidu.com/p/7997977411>
- `[video | zh-cn | medium]` Bilibili tutorial troubleshooting BattlEye init/test-signing/HVCI popup issues for PUBG/R6/Tarkov/GTA.  
  <https://www.bilibili.com/video/BV1adCVBeE5M/>
- `[video | zh-cn | medium]` Bilibili tutorial solving Ark BattlEye anti-cheat update issues.  
  <https://www.bilibili.com/video/BV1Bx4y147WH/>
- `[personal-blog | zh-cn | medium]` Editorial on Rainbow Six Siege adopting BattlEye in the 2016 Skull Rain season.  
  <https://www.bilibili.com/read/cv34504549/>
- `[personal-blog | zh-cn | medium]` Bilibili opus on PUBG SDK dump and cheat injecting into Explorer/YY/Thunder for BattlEye whitelist.  
  <https://www.bilibili.com/opus/1055150727357268007>
- `[news-article | zh-cn | medium]` Gamersky news on GTA Online adding PUBG-style BattlEye anti-cheat, free cheat vendors shutting down.  
  <https://www.gamersky.com/news/202409/1817736.shtml>
- `[forum-thread | en | low]` War Thunder Steam discussion referencing 2022 BattlEye source leak and 2024 claimed leaks.  
  <https://steamcommunity.com/app/236390/discussions/0/604146154959058504/>
- `[forum-thread | en | low]` ARK Survival Evolved Steam thread referencing BattlEye master server compromise during Bohemia source theft.  
  <https://steamcommunity.com/app/346110/discussions/0/133257636765298771>
- `[forum-thread | nl | low]` Dutch-language Steam Help and Tips discussion referencing BattlEye.  
  <https://steamcommunity.com/discussions/forum/1/4343239957171009414/?l=dutch>
- `[forum-thread | ru | low]` Steam Community discussion thread about BattlEye and a PUBG ban.  
  <https://steamcommunity.com/discussions/forum/26/1621726179562529581>
- `[forum-thread | ru | low]` Steam Community Russian-language thread discussing a BattlEye issue.  
  <https://steamcommunity.com/discussions/forum/26/558746089593125656/?l=russian>
- `[video | zh-cn | low]` Bilibili video workaround for BattlEye Launcher errors (221K views).  
  <https://www.bilibili.com/video/av770004922/>
- `[personal-blog | zh-cn | low]` Bilibili article on fixing BattlEye service-not-installed errors in Unturned.  
  <https://www.bilibili.com/read/cv30829541/>
- `[personal-blog | zh-cn | low]` Bilibili article explaining PUBG BattlEye 'Corrupted Memory #0' Error 25.  
  <https://www.bilibili.com/read/cv12869341/>
- `[personal-blog | zh-cn | low]` Translated Bungie announcement about Destiny 2 adopting BattlEye in update 3.3.0.  
  <https://www.bilibili.com/read/cv68809/>
- `[video | zh-cn | low]` Bilibili video on PUBG BattlEye launcher error fixes and reinstall guide.  
  <https://www.bilibili.com/video/av378491927/>
- `[video | zh-tw | low]` Bilibili Traditional Chinese mirror of ARK BattlEye anti-cheat troubleshooting tutorial video.  
  <https://www.bilibili.com/zh-Hant/video/BV1Bx4y147WH/>

#### Riot Vanguard Reverse Engineering  _(n=87)_

- `[researcher-blog | en | high]` Chris Gates (Gbps) personal blog with deep writeups on Riot Vanguard and EasyAntiCheat internals plus PatchGuard.  
  <https://gbps.io/>
- `[personal-blog | zh-cn | high]` CSDN Valorant Vanguard ban-risk guide covering input sequences, module hashes and driver signatures.  
  <https://blog.csdn.net/weixin_27199085/article/details/166393705>
- `[personal-blog | zh-cn | high]` CSDN Vanguard anti-cheat deep-dive on vgk.sys DriverEntry and \Device\vgk_PLZNOHACK IOCTL.  
  <https://blog.csdn.net/gitblog_00314/article/details/157377589>
- `[personal-blog | zh-cn | high]` CSDN Valorant account-safety guide on Vanguard boot-load, unsigned driver flag and macro ban risk.  
  <https://blog.csdn.net/weixin_28568819/article/details/165919446>
- `[personal-blog | zh-cn | high]` CSDN post on Valorant error 9003 Vanguard startup chain, Secure Boot and TPM 2.0 troubleshooting.  
  <https://blog.csdn.net/weixin_31188927/article/details/165651712>
- `[personal-blog | zh-cn | high]` CSDN Valorant 9003 Windows 11 Secure Boot and Vanguard troubleshooting writeup.  
  <https://blog.csdn.net/weixin_30402231/article/details/166053972>
- `[personal-blog | de | medium]` German shattered.io explainer on Riot Vanguard kernel anti-cheat in 2026.  
  <https://shattered.io/de/vanguard-anti-cheat-2026/>
- `[researcher-blog | en | medium]` Habr comments thread discussing Battlefield V banning Wine/VM accounts.  
  <https://habr.com/en/news/482830/comments/>
- `[researcher-blog | en | medium]` Habr English mirror on Vanguard update bricking PCs via SATA/NVMe DMA block.  
  <https://habr.com/en/news/1038630/>
- `[github-repo | en | medium]` GitHub writeup of a physical-memory exploit manually mapping an unsigned driver past DSE and vgk.  
  <https://github.com/Arty3/Vanguard-Exploit-Analysis>
- `[wiki | en | medium]` Wikipedia article on Riot Vanguard kernel anti-cheat.  
  <https://en.wikipedia.org/wiki/Riot_Vanguard>
- `[forum-thread | ja | medium]` 5ch Valorant Part132 thread on NA top-7 pro banned mid-scrim for private cheat during tryout.  
  <https://fate.5ch.net/test/read.cgi/gamef/1611769115/323-n>
- `[personal-blog | ja | medium]` Zenn blog on Rust/Tauri build failures caused by Riot Vanguard kernel anti-cheat locking build artifacts.  
  <https://zenn.dev/musoukun/articles/0598eb29952c74>
- `[personal-blog | ja | medium]` Hatena blog post on Riot Vanguard kernel anti-cheat locking Rust/Tauri build artifacts.  
  <https://error-daizenn.hatenablog.com/entry/2026/10/06/224040>
- `[forum-thread | ko | medium]` Ruliweb thread claiming Riot Vanguard kernel anti-cheat bricks cheater PCs.  
  <https://bbs.ruliweb.com/family/1476/board/300007/read/2347690>
- `[forum-thread | ko | medium]` Ruliweb thread on Vanguard kernel anti-cheat expanding to Riot fighting game 2XKO.  
  <https://bbs.ruliweb.com/pc/board/1003/read/2306329>
- `[forum-thread | ko | medium]` Dogdrip thread on Vanguard boot-time driver whitelist and signed vboxdrv kernel memory abuse.  
  <https://www.dogdrip.net/gameserial/35489408>
- `[forum-thread | ko | medium]` Korean Dogdrip thread on Vanguard boot-time driver whitelist and signed vboxdrv kernel memory abuse in MapleStory hacking.  
  <https://www.dogdrip.net/260605156>
- `[forum-thread | ru | medium]` YouGame.biz Part 2 guide on Vanguard Spoofer Rev 2 — Valorant HWID bypass without OS reinstall and new-account flow.  
  <https://yougame.biz/threads/369496/>
- `[forum-thread | ru | medium]` YouGame.biz Part 1 guide on Valorant HWID bypass using BIOS mods and MAC change for Vanguard.  
  <https://yougame.biz/threads/52281/>
- `[news-article | ru | medium]` Habr news article on Valorant Vanguard always-on driver versus EAC/BattlEye with Riot response.  
  <https://habr.com/ru/news/498148/>
- `[news-article | ru | medium]` Habr news item on Vanguard anti-cheat update allegedly bricking PCs via DMA firmware blocks.  
  <https://habr.com/ru/news/499690/>
- `[researcher-blog | ru | medium]` Habr article on Valorant Vanguard tray toggle replacing the rename trick for vgk.sys.  
  <https://habr.com/ru/articles/1017654/>
- `[news-article | ru | medium]` Xakep article on UEFI DMA vulnerability in Gigabyte/MSI/Asus/ASRock boards blocked by Vanguard.  
  <https://xakep.ru/2025/12/22/uefi-bug/>
- `[researcher-blog | ru | medium]` MTS FogPlay blog describing Vanguard On-Demand architecture and Windows attestation changes.  
  <https://fogplay.mts.ru/blog/antichit-vanguard-on-demand/>
- `[personal-blog | ru | medium]` Pikabu Nov 2024 article on Riot's $100K Vanguard bounty with DMA cheat undetectability commentary.  
  <https://pikabu.ru/story/riot_games_predlagaet_100000_za_vzlom_antichita_v_lol_i_valorant_12068096>
- `[news-article | ru | medium]` Russian SecurityLab news on LoL Vanguard kernel anti-cheat privacy backlash.  
  <https://www.securitylab.ru/news/571360.php>
- `[personal-blog | ru | medium]` Russian SecurityLab blog on used Ryzen 5800X3D triggering Vanguard hardware ban in Valorant.  
  <https://www.securitylab.ru/blog/personal/SimlpeHacker/363148.php>
- `[news-article | ru | medium]` Russian SecurityLab article on Vanguard Secure Boot / TPM 2.0 VAN 9003/9001 fixes.  
  <https://www.securitylab.ru/news/578590.php>
- `[forum-thread | tr | medium]` Turkish TurkHackTeam thread on Valorant Vanguard bypass via sc stop plus pipe/DNS cache tricks.  
  <https://www.turkhackteam.org/konular/valorant-vanguard-nasil-bypass-edilir.2083182/>
- `[forum-thread | tr | medium]` Turkish TurkHackTeam thread asking how to bypass Valorant Vanguard.  
  <https://www.turkhackteam.org/konular/valorant-vanguard-nasil-bypasslerim.2084833/>
- `[forum-thread | tr | medium]` Turkish THT thread discussing Valorant Vanguard bypass questions and kernel driver approaches.  
  <https://www.turkhackteam.org/konular/valorant-bypas-sorulariniz.2085414/>
- `[forum-thread | zh-cn | medium]` Kanxue reverse-engineering writeup of a VT-backed Valorant kernel cheat clearing kdmapper traces and hooking AXE-BASE.  
  <https://bbs.kanxue.com/thread-272958-1.htm>
- `[personal-blog | zh-cn | medium]` Zhihu piece contrasting Valorant Vanguard with Tencent ACE permission-scope on the CN server.  
  <https://zhuanlan.zhihu.com/p/2069476841719608856>
- `[personal-blog | zh-cn | medium]` Zhihu blog on Valorant CN server contrasting Vanguard vs Tencent ACE permission scopes.  
  <https://zhuanlan.zhihu.com/p/1928440509224943693>
- `[personal-blog | zh-cn | medium]` Zhihu blog on Riot Vanguard kernel-mode driver, CPU hardware access and privacy double-edge.  
  <https://zhuanlan.zhihu.com/p/144074942>
- `[personal-blog | zh-cn | medium]` Zhihu blog discussing Riot Vanguard kernel scan locking Valve Deadlock files causing crashes.  
  <https://zhuanlan.zhihu.com/p/1986461990638593303>
- `[personal-blog | zh-cn | medium]` Zhihu blog about Intel IBOT binary-patching optimization triggering Vanguard anti-cheat, now limited to single-player.  
  <https://zhuanlan.zhihu.com/p/2085505235427054668>
- `[personal-blog | zh-cn | medium]` Zhihu Q&A-style evaluation of Vanguard anti-cheat effectiveness, stability and privacy.  
  <https://zhuanlan.zhihu.com/p/1908538962965959739>
- `[personal-blog | zh-cn | medium]` CSDN blog deep-dive on Riot Vanguard kernel anti-cheat vgk.sys DriverEntry and \Device\vgk_PLZNOHACK IOCTL interface.  
  <https://blog.csdn.net/weixin_42627812/article/details/112189723>
- `[personal-blog | zh-cn | medium]` CSDN blog on Valorant account safety covering Vanguard boot-load, unsigned driver flagging and mouse-macro ban risk.  
  <https://blog.csdn.net/2503_90751938/article/details/146023820>
- `[personal-blog | zh-cn | medium]` CSDN blog troubleshooting Valorant 9003 covering Vanguard startup chain, Secure Boot and TPM 2.0 requirements.  
  <https://blog.csdn.net/master_chenchen/article/details/141033216>
- `[personal-blog | zh-cn | medium]` CSDN blog overview of Riot Vanguard's boot-time vgk.sys trust model citing 7786 account bans.  
  <https://blog.csdn.net/gitblog_00660/article/details/157988079>
- `[personal-blog | zh-cn | medium]` CSDN blog analyzing vgk.sys inline hooks on mouclass.sys mouse input using LBR MSR return-address tricks.  
  <https://blog.csdn.net/gitblog_00052/article/details/153915410>
- `[personal-blog | zh-cn | medium]` CSDN blog citing Reddit analysis of vgk.sys v1.0.0.3 boot behavior that doesn't scan files.  
  <https://blog.csdn.net/gitblog_00738/article/details/156221702>
- `[personal-blog | zh-cn | medium]` Cnblogs post on Mac Steam gaming via Wine, explaining why Vanguard/Ricochet kernel AC breaks under Wine/Proton.  
  <https://www.cnblogs.com/sprinining/p/19030620>
- `[forum-thread | zh-cn | medium]` Baidu Tieba CSGO deep-dive comparing Vanguard Packman with BE/EAC VMP, screenshot behavior and TP.  
  <https://tieba.baidu.com/p/6789062183>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Valorant thread discussing how cheaters find new Vanguard bypasses after each update.  
  <https://tieba.baidu.com/p/9134882485>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Valorant Vanguard enable thread mentioning DMA hardware IO instructions in the driver and TP vs Vanguard on CN server.  
  <https://tieba.baidu.com/p/8214221935>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Valorant bar overview of Riot Vanguard architecture (client+driver+platform, kernel driver, privacy controversy).  
  <https://tieba.baidu.com/p/5833936002>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Valorant thread on whether Vanguard can be stopped from auto-starting at boot (exit works but needs reboot to replay).  
  <https://tieba.baidu.com/p/7696305487>
- `[forum-thread | zh-cn | medium]` Baidu Tieba LoL Taiwan-server thread on Vanguard rollout citing hardware-level bans and mid-match script detection.  
  <https://c.tieba.baidu.com/p/8219236948?pn=2>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Valorant debate on Vanguard disk scanning; Riot Akrem claim no data upload and detection post-launch.  
  <https://tieba.baidu.com/p/9165582282>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Valorant thread on Vanguard features for CN server: fog of war, corner algo, driver defense, Tencent integration.  
  <https://tieba.baidu.com/p/8802999061>
- `[personal-blog | zh-cn | medium]` Bilibili article with Riot Vanguard VAN-error fixes (HVCI/UEFI/TPM) for Valorant.  
  <https://www.bilibili.com/read/cv8939086/>
- `[personal-blog | zh-cn | medium]` Valorant VAN-prefix error troubleshooting article (accelerator nodes, 360 AV interactions).  
  <https://www.bilibili.com/read/cv11072226>
- `[news-article | zh-cn | medium]` Gamersky news on Riot Vanguard firmware-bricking DMA NVMe/SATA cheat hardware via MSI/ASRock/ASUS partnership.  
  <https://www.gamersky.com/news/202605/2144900.shtml>
- `[news-article | zh-cn | medium]` Gamersky news on Vanguard bricking ~41k yuan DMA cheat hardware via IOMMU check in Valorant.  
  <https://www.gamersky.com/news/202605/2144270.shtml>
- `[news-article | zh-cn | medium]` Gamersky news on Vanguard's DMA crackdown via BIOS update collaboration with ASUS/MSI/Gigabyte/ASRock.  
  <https://www.gamersky.com/news/202508/1975825.shtml>
- `[news-article | zh-cn | medium]` Gamersky news on Valorant Vanguard high tick-rate red-screen cheater ban wave writeup.  
  <https://www.gamersky.com/news/202308/1631295.shtml>
- `[forum-thread | zh-tw | medium]` PTT LoL board thread (Traditional Chinese) on Vanguard blocking NIKKE launcher supply-chain malware targeting crypto wallets and credentials.  
  <https://www.pttweb.cc/bbs/LoL/M.1793786817.A.7B3>
- `[github-repo | en | low]` Suspicious 'Vanguard Bypass Pro' GitHub repo matching a malware distribution pattern.  
  <https://github.com/nessietopblogger/bypass-vanguard>
- `[github-repo | en | low]` Suspicious 2026-branded Valorant Vanguard bypass GitHub repo.  
  <https://github.com/pleasantsecto/valorant-vanguard-bypass-2026>
- `[forum-thread | ja | low]` 5ch Valorant Part47 thread on Vanguard black-box false-ban vs real-cheater miss debate.  
  <https://fate.5ch.net/test/read.cgi/gamef/1594181175/>
- `[forum-thread | ja | low]` 5ch Valorant Part116 thread on YT/Twitter cheat sellers and Vanguard detection misses.  
  <https://fate.5ch.net/test/read.cgi/gamef/1606024749/543-n>
- `[forum-thread | ja | low]` 5ch Valorant Part15 thread on Vanguard conflicts with Logitech mouse software and capture card drivers.  
  <https://fate.5ch.net/test/read.cgi/gamef/1591352552/>
- `[forum-thread | ja | low]` 5ch Valorant Part198 thread on Vanguard limits and Act 1 end cheater spike.  
  <https://fate.5ch.net/test/read.cgi/gamef/1620722918/>
- `[forum-thread | ja | low]` 5ch Valorant Part8 thread on Vanguard Ctrl/CapsLock remap conflicts and net cafe reboot complaints.  
  <https://fate.5ch.net/test/read.cgi/gamef/1591061123/>
- `[directory-index | ja | low]` Zenn tag index page listing Riot Games/Vanguard-related posts.  
  <https://zenn.dev/topics/riotgame?order=recent>
- `[forum-thread | ko | low]` FMKorea thread discussing Valorant's Vanguard Ring 0 kernel operation and boot-time load.  
  <https://www.fmkorea.com/3925380941>
- `[forum-thread | ko | low]` Ruliweb thread about Vanguard Error 004 Win11 troubleshooting and OBS conflicts.  
  <https://bbs.ruliweb.com/pc/board/300007/read/2208486>
- `[news-article | ko | low]` Ruliweb news item on Riot Vanguard performing aggressive remediation requiring OS reinstall for cheaters.  
  <https://bbs.ruliweb.com/news/read/136645>
- `[forum-thread | ko | low]` Ruliweb thread on Vanguard frame drops and utility program conflicts during the Valorant beta era.  
  <https://bbs.ruliweb.com/family/4526/board/300143/read/77262411>
- `[news-article | ko | low]` Ruliweb news on Riot statement about Vanguard features intentionally gated during beta.  
  <https://bbs.ruliweb.com/game/85360/read/5>
- `[forum-thread | ko | low]` Ruliweb humor/forum post on using Vanguard as PC security, only active while Valorant runs.  
  <https://bbs.ruliweb.com/news/board/300007/read/2359095>
- `[forum-thread | ko | low]` Ruliweb thread on Vanguard blocking CPU temperature monitoring utilities.  
  <https://bbs.ruliweb.com/family/4526/board/300143/read/77270993>
- `[forum-thread | ko | low]` Clien LoL board thread explaining Vanguard BIOS/Secure Boot/TPM precheck features.  
  <https://www.clien.net/service/board/cm_lol/6014708>
- `[forum-thread | ko | low]` Dogdrip thread on Vanguard LoL screen-capture module controversy.  
  <https://www.dogdrip.net/100360310>
- `[researcher-blog | ru | low]` MTS FogPlay 2XKO early-access review noting Riot kernel Vanguard requirement.  
  <https://fogplay.mts.ru/blog/2xko-na-pk-obzor-rannego-dostupa-i-duo-fajtinga-2v2/>
- `[wiki | ru | low]` Russian SecurityLab glossary page on Riot Games covering Vanguard DMA detection.  
  <https://www.securitylab.ru/glossary/riot_games/>
- `[personal-blog | zh-cn | low]` Zhihu blog: Valorant Vanguard crash/error troubleshooting with hardcore optimization tips.  
  <https://zhuanlan.zhihu.com/p/58252065>
- `[personal-blog | zh-cn | low]` Zhihu blog on Valorant VAN error-code fixes after the 8.15 patch.  
  <https://zhuanlan.zhihu.com/p/90926505>
- `[question-answer-site | zh-cn | low]` Zhihu Q&A on LoL PBE Vanguard VAN57 error and vgc service checks.  
  <https://www.zhihu.com/question/2036175988502045133>
- `[personal-blog | zh-cn | low]` CSDN blog on Valorant crash fixes using sc delete vgc/vgk and Vanguard reinstall.  
  <https://blog.csdn.net/weixin_28881787/article/details/112720680>
- `[forum-thread | zh-cn | low]` Baidu Tieba Riot Vanguard uninstall/reinstall tutorial.  
  <https://tieba.baidu.com/p/8053518610>
- `[forum-thread | zh-cn | low]` Baidu Tieba Valorant thread about Vanguard high CPU usage (80%+) with a CPU-affinity workaround.  
  <https://tieba.baidu.com/p/9254877106>
- `[forum-thread | zh-cn | low]` Baidu Tieba Razer bar thread on Razer Synapse vs Vanguard conflict with Rzcommon.sys flagged on Viper V2 Pro driver.  
  <https://tieba.baidu.com/p/8473794727>

#### Anti-Cheat Expert (ACE / Tencent) Reverse Engineering  _(n=33)_

- `[personal-blog | zh-cn | high]` CSDN reverse-engineering analysis of a market cheat driver covering SSDT hook, CR0, VMX, ACEP, OLLVM.  
  <https://blog.csdn.net/2601_95439106/article/details/160145492>
- `[personal-blog | zh-cn | high]` CSDN analysis of ACE-BASE.sys kernel driver persistence mechanism after anti-cheat shutdown.  
  <https://blog.csdn.net/weixin_29322855/article/details/162048498>
- `[personal-blog | zh-cn | high]` CSDN deep-dive on Tencent ACE anti-cheat kernel driver and ML behavior detection.  
  <https://blog.csdn.net/Jailman/article/details/151363018>
- `[wiki | en | medium]` English Wikipedia page on Tencent Anti-Cheat Expert (ACE).  
  <https://en.wikipedia.org/wiki/Anti-Cheat_Expert>
- `[news-article | ja | medium]` 4Gamer Business writeup announcing Tencent ACE anti-cheat and WeTest auto-debug products.  
  <https://www.4gamer.net/games/050/G105051/20261015021/>
- `[forum-thread | zh-cn | medium]` Kanxue analysis of Tencent ACE Android device-ban mechanism via Widevine deviceUniqueId HWID.  
  <https://bbs.kanxue.com/thread-292813.htm>
- `[forum-thread | zh-cn | medium]` Kanxue article thread asking whether Tencent ACE is the strongest anti-cheat, with VT-driver bypass advice.  
  <https://bbs.kanxue.com/article-19044.htm>
- `[forum-thread | zh-cn | medium]` Kanxue original post on ring3 bypass of trimmed Tencent ACE anti-cheat in an MW-like PC game.  
  <https://bbs.kanxue.com/thread-290786.htm>
- `[forum-thread | zh-cn | medium]` Kanxue article thread on bypassing Tencent ACE anti-cheat (MW-like) with handle/file tricks detected.  
  <https://bbs.kanxue.com/article-19188.htm>
- `[forum-thread | zh-cn | medium]` Kanxue 2026 Tencent Game Security CTF PC preliminary writeup disabling ACE using a leaked signed driver.  
  <https://bbs.kanxue.com/thread-289853.htm>
- `[forum-thread | zh-cn | medium]` Kanxue 2025 Tencent Game Security finals writeup covering the 0x414345 'ACE' magic and driver intercept.  
  <https://bbs.kanxue.com/thread-289769-1.htm>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese writeup of 2026 Tencent game-security PC qualifier covering IRP, ShadowGate, and XOR 0x4B.  
  <https://www.52pojie.cn/thread-2023981-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese writeup of 2024 Tencent qualifier - shellcode traversal, CR0 WP, XSafe2.sys/XHack.dll.  
  <https://www.52pojie.cn/thread-533179-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese writeup of 2025 Tencent PC qualifier covering ACEFirstRound.exe R3 to ACEDriver.sys R0 message callbacks.  
  <https://www.52pojie.cn/thread-1171599-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese writeup of 2025 Tencent finals - VMP packing, BSOD hook, KdDisableDebugger, dual-machine debug.  
  <https://www.52pojie.cn/thread-1130850-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie analysis of Tencent ACE error 13-131223-7 with workaround.  
  <https://www.52pojie.cn/thread-2020132-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie archiver view of a batch script auto-killing Tencent ACE disk-scan every 30 seconds.  
  <https://52pojie.cn/archiver/tid-657224.html>
- `[forum-thread | zh-cn | medium]` 52pojie writeup of 2025 Tencent game-security qualifier — ACEFirstRound.exe RE, base58, TEA key 'ACE6'.  
  <https://www.52pojie.cn/thread-1921629-1-1.html>
- `[forum-thread | zh-cn | medium]` ijingyi 'fighting ACE day 3' thread — VT, R0, injection/callback traps against Tencent ACE.  
  <https://bbs.ijingyi.com/thread-14699199-1-1.html>
- `[personal-blog | zh-cn | medium]` Zhihu blog on Tencent's pre-boot anti-cheat mode catching DMA cheat configurations before game start.  
  <https://zhuanlan.zhihu.com/p/2041519435278800009>
- `[personal-blog | zh-cn | medium]` Zhihu blog on limiting Tencent SGuard64.exe disk scan rate to reduce SSD wear.  
  <https://zhuanlan.zhihu.com/p/2100989600634352874>
- `[researcher-blog | zh-cn | medium]` Zhihu RE walkthrough of Tencent ACE architecture: libtersafe.so, device fingerprint, Frida detection and tersafe/TssSDK strings.  
  <https://zhuanlan.zhihu.com/p/1918633588649342183>
- `[personal-blog | zh-cn | medium]` Zhihu blog on Tencent ACE at GDC 2025 showcasing AI-driven anti-cheat and cognitive intervention framework.  
  <https://zhuanlan.zhihu.com/p/659873746>
- `[personal-blog | zh-cn | medium]` Zhihu blog on Tencent ACE + Qualcomm Snapdragon X partnership for PC game security.  
  <https://zhuanlan.zhihu.com/p/1960387114236621499>
- `[personal-blog | zh-cn | medium]` Zhihu blog on ACE 3.0 2000-machine test reporting 98.7% recognition with 12-24h gap on AI cheats.  
  <https://zhuanlan.zhihu.com/p/626065235>
- `[researcher-blog | zh-cn | medium]` Anquanke comparison of 10 game anti-cheat systems (NetEase Yidun, Tencent ACE, Vanguard, Xigncode3) against DMA cheats.  
  <https://www.anquanke.com/post/id/230168>
- `[forum-thread | zh-cn | medium]` Baidu Tieba thread on bypassing Tencent forced pre-launch anti-cheat via Huorong (火绒) startup interception.  
  <https://tieba.baidu.com/p/8029032291>
- `[video | zh-cn | medium]` Bilibili video on kernel CE bypassing Tencent anti-cheat suite, hiding processes with DBVM debugger.  
  <https://www.bilibili.com/video/BV1henFzQEFb/>
- `[news-article | zh-cn | medium]` 17173 news on Tencent Delta Force CPU virtualization anti-cheat going live on AMD, 866k DMA bans.  
  <https://news.17173.com/content/07312025/130301959.shtml>
- `[news-article | zh-cn | medium]` 17173 news on Delta Force cheaters injecting into ACE-whitelisted Tencent PC Manager process.  
  <https://news.17173.com/content/05302026/181010682.shtml>
- `[news-article | zh-cn | medium]` 17173 news on Delta Force cracking down on ini-file visual-advantage edits with up to 10-year bans.  
  <https://news.17173.com/content/08132025/093308389.shtml>
- `[news-article | zh-cn | medium]` 17173 Chinese news article about Delta Force cheats abusing ACE-whitelisted Tencent PC Manager for injection.  
  <https://news.17173.com/content/09282024/010003848.shtml>
- `[personal-blog | zh-cn | low]` Zhihu blog comparing Android packer brands including Tencent ACE/TP using a 233乐园 sample.  
  <https://zhuanlan.zhihu.com/p/2079097149074191669>

#### TenProtect (TP)  _(n=3)_

- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread sharing global-hook DLL injection source for DNF/CF to bypass TP driver without a driver.  
  <https://www.52pojie.cn/thread-2067943-1-1.html>
- `[forum-thread | zh-cn | medium]` JingYi (125.la) thread with TenProtect usermode bypass tutorial covering kernel callback removal and NtReadVirtualMemory hook on Win7 x64.  
  <https://bbs.125.la/thread-14725528-1-1.html>
- `[forum-thread | zh-cn | medium]` 125.la 2015 Valentine release of anti-TenProtect driver protection tool for VE/OD debugging.  
  <https://bbs.125.la/thread-14699199-1-1.html>

#### FACEIT Anti-Cheat  _(n=8)_

- `[vendor-site | en | high]` Cheat-vendor technical breakdown of FACEIT AC: PML4 scan, BYOVD blacklist, DMA detection, Ring-0 limits.  
  <https://www.faceitcheats.store/faceit-anticheat/>
- `[personal-blog | en | medium]` FileFix writeup on FACEIT_AC.sys kernel driver install path, Secure Boot enforcement, and BSOD conflict signatures.  
  <https://www.filefix.org/faceit-ac-bsod.html>
- `[researcher-blog | ru | medium]` Habr guide on fixing FACEIT Anti-Cheat errors requiring VBS/HVCI, IOMMU and hypervisorlaunchtype auto.  
  <https://habr.com/ru/companies/paybeam/articles/1009386/>
- `[news-article | ru | medium]` Russian kod.ru article on FACEIT anti-cheat issues and matchmaking problems.  
  <https://kod.ru/problemy-s-faceit>
- `[forum-thread | ru | medium]` CS2 Steam forum thread helping with FACEIT anti-cheat error.  
  <https://steamcommunity.com/app/730/discussions/0/595161023680584387/>
- `[forum-thread | en | low]` CS2 Steam discussion thread on FACEIT AC behavior and performance/memory impact.  
  <https://steamcommunity.com/app/730/discussions/0/595138196466042504>
- `[forum-thread | en | low]` Steam discussion on HudSight crosshair overlay being blocked by FACEIT AC — overlay-detection signal.  
  <https://steamcommunity.com/app/1477830/discussions/0/3048356660239036309>
- `[forum-thread | en | low]` CS2 Steam thread with player reports on FACEIT AC behavior, HWID, and bans.  
  <https://steamcommunity.com/app/730/discussions/0/4339861336968663300>

#### Generic Anti-Cheat Research  _(n=276)_

- `[academic-paper | en | high]` Rohan Aggarwal HITB AMS 2023 slide deck on bypassing anti-cheats (EAC/BattlEye/Vanguard) in competitive games.  
  <https://conference.hitb.org/hitbsecconf2023ams/materials/D1T2%20-%20Bypassing%20Anti-Cheats%20&%20Hacking%20Competitive%20Games%20-%20Rohan%20Aggarwal.pdf>
- `[vendor-site | en | high]` Anybrain anti-cheat vendor blog overview of the state of cheating in 2026.  
  <https://blog.anybrain.gg/the-state-of-cheating-in-2026/>
- `[researcher-blog | en | high]` rubyeex personal blog covering Elytra UE5 cheat, WARDOGS, BE/EAC/VGK anti-cheat research.  
  <https://rubyeex.dev/>
- `[github-repo | en | high]` rubyeex GitHub profile, companion repos to rubyeex.dev AC research blog.  
  <https://github.com/rubyeex>
- `[forum-index | en | high]` UnknownCheats Anti-Cheat Bypass subforum index.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/>
- `[forum-index | ru | high]` yougame.biz main anti-cheat bypass subforum covering EAC, BattlEye, FACEIT AC, DMA, and HWID spoofer discussion.  
  <https://yougame.biz/forums/1303/>
- `[news-article | zh-cn | high]` Sohu news on Apex Legends dropping EAC for EA Javelin Anticheat with 26.7M cheat attempts blocked.  
  <https://www.sohu.com/a/1109608166_122004016>
- `[personal-blog | de | medium]` Austrian-German shattered.io blog comparing Vanguard/EAC/BattlEye kernel anti-cheats on privacy.  
  <https://shattered.io/at/anti-cheat-datenschutz-vanguard-eac-battleye-2026/>
- `[personal-blog | de | medium]` German shattered.io writeup on GFAC anti-cheat driver CVEs granting SYSTEM privileges.  
  <https://shattered.io/de/gfac-anti-cheat-cve-sicherheitsluecke-2026/>
- `[personal-blog | de | medium]` German shattered.io comparison of Vanguard, Ricochet, and Javelin anti-cheats.  
  <https://shattered.io/de/vanguard-vs-ricochet-vs-javelin-anti-cheat-2026/>
- `[github-file | en | medium]` Bloodstrike-on-Linux repo markdown guide for bypassing the game's anti-cheat.  
  <https://github.com/esooLsIeicuJehT/bloodstrike_linux/blob/main/ANTICHEAT_BYPASS_GUIDE.md>
- `[github-file | en | medium]` Claude Code SKILL.md playbook for reverse engineering anti-cheat drivers in the dslsdzc/rev-skills repo.  
  <https://github.com/dslsdzc/rev-skills/blob/main/.claude/skills/re-anti-cheat/SKILL.md>
- `[researcher-blog | en | medium]` Habr article (English) part of 'Человек мухлюющий' series on anti-cheat limitations.  
  <https://habr.com/en/articles/1021894/>
- `[news-article | en | medium]` Gigazine EN article on CoD MW2 RICOCHET mass false bans including singleplayer.  
  <https://gigazine.net/gsc_news/en/20221205-call-of-duty-mw2-false-ban>
- `[news-article | en | medium]` Gigazine EN on non-technical anti-cheat mitigations (R6 BattlEye bans, level gating).  
  <https://gigazine.net/gsc_news/en/20240121-non-technical-video-games-cheat-mitigations/>
- `[news-article | en | medium]` Gigazine EN on Vizor abusing RICOCHET hardcoded signature strings via Whisper to ban CoD players.  
  <https://gigazine.net/gsc_news/en/20241108-call-of-duty-hacker-banned/>
- `[news-article | en | medium]` Gigazine EN on CoD RICOCHET Cloaking penalty hiding legit players from cheaters.  
  <https://gigazine.net/gsc_news/en/20220428-call-of-duty-struck-blind-anti-cheat/>
- `[news-article | en | medium]` Gigazine EN on CoD RICOCHET announcement - kernel driver + ML anti-cheat.  
  <https://gigazine.net/gsc_news/en/20211014-call-of-duty-anti-cheat/>
- `[vendor-docs | en | medium]` SaturnSpoofer vendor blog explainer on kernel-level anti-cheat.  
  <https://saturnspoofer.com/blog/kernel-level-anti-cheat>
- `[researcher-blog | en | medium]` Shattered.io 2026 analysis comparing TPM 2.0/Secure Boot/VBS requirements across EAC, BattlEye, and Vanguard.  
  <https://shattered.io/eac-vs-battleye-vs-vanguard-tpm-2026/>
- `[researcher-blog | en | medium]` Maurice Heumann personal landing page and blog index for AC reversing research.  
  <https://momo5502.com/>
- `[researcher-blog | en | medium]` momo5502 blog with deep-dive posts on EAC, BattlEye, and DRM anti-cheat reverse engineering.  
  <https://momo5502.com/blog/>
- `[github-repo | en | medium]` Windows user-mode emulator for running anti-cheat modules outside the OS for research.  
  <https://github.com/momo5502/emulator>
- `[github-repo | en | medium]` Wyvernkernel: KDMapper-loaded driver for anti-cheat bypass and cross-process memory I/O.  
  <https://github.com/SnyakoCode/wyvernkernel>
- `[forum-index | en | medium]` GuidedHacking anti-cheat bypass and antidebug tutorials subforum index with stickied EAC guides.  
  <https://guidedhacking.com/forums/anticheat-bypass-antidebug-tutorials.46/>
- `[researcher-blog | en | medium]` secret.club writeup on kernel-mode anticheat internals and bypass surfaces.  
  <https://secret.club/2020/04/09/kernel_mode_anticheat.html>
- `[academic-paper | en | medium]` arXiv paper 'If It Looks Like a Rootkit' — academic teardown of EAC/BE/Vanguard/FACEIT kernel anti-cheats.  
  <https://arxiv.org/html/2408.00500v1>
- `[wiki | en | medium]` Wikipedia overview of ring-0 anti-cheats (EAC, BattlEye, Vanguard, ACE, nProtect) with risks and controversies.  
  <https://en.wikipedia.org/wiki/Kernel-level_anti-cheat>
- `[academic-paper | en | medium]` Yang 2020 MSc thesis on reverse engineering the obfuscated Warden binary: dynamic loading, scan regions, anti-debug.  
  <https://whileydave.com/publications/Yang20_MSc.pdf>
- `[personal-blog | en | medium]` Historical insider blog explaining Blizzard Warden scan/response protocol and hash-based RC4 rekeying.  
  <http://onwarden.blogspot.com/2007/11/in-plain-english.html>
- `[researcher-blog | en | medium]` HackMag walkthrough locating Blizzard Warden scanner via VirtualAlloc logging and bypassing by hook/patch.  
  <https://hackmag.com/stuff/deceiving-blizzard-warden>
- `[forum-thread | en | medium]` Bot-dev forum thread detailing Blizzard behavioural detection vectors beyond Warden memory scans.  
  <https://www.thebuddyforum.com/threads/how-blizzard-detects-if-you-are-botting-actual-information-here.234178/>
- `[personal-blog | en | medium]` Jordan Whittle blog on locating Warden scanner by signature f3 a4 5f 5e c3 and bypassing via result manipulation.  
  <https://jordanwhittle.com/posts/exploiting-warden/>
- `[github-repo | en | medium]` GitHub repo WardenScanner: WoW 3.3.5a Warden research tool with RC4 derivation, VTable monitor, HWBP tracer.  
  <https://github.com/Likon69/WardenScanner>
- `[personal-blog | en | medium]` Oct 2026 writeup of a C# Warden dumper using HWBPs with decrypted request format and SRP6 to SHA1 RC4 derivation.  
  <https://www.indiekings.com/2026/10/warden-wows-anti-cheat-is-scanner.html>
- `[tor2web-mirror | en | medium]` Tor2web/libreddit onion mirror of r/GamingLeaksAndRumours thread about Warzone Ricochet kernel driver leak.  
  <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/r/GamingLeaksAndRumours/comments/q88iar/the_kernel_driver_for_warzones_new_anticheat/>
- `[github-repo | en | medium]` GitHub repo hosting an anti-cheat removal and awareness guide README.  
  <https://github.com/Sloff11550/Anti-cheat-Guide---Readme>
- `[tor-onion | en | medium]` Dread onion forum frontpage hosting /d/cybersecurity, /d/opsec, /d/malware, /d/hacking subdreads with cheat-reversing activity.  
  <http://dreadytu5e57d2xyx2fdgpvqnaf7zxhwr65k5vozpfbotulgv46lc7id.onion/>
- `[tor-onion | en | medium]` Dread forum's current canonical onion address post-Oct-2026 key rotation, gated by access queue.  
  <http://dreadohblesmagfagqup24vw7catlvmqhhce5itz7wxr4vffgemjzaad.onion/>
- `[news-aggregator | es | medium]` Spanish hada.io mirror of a kernel anti-cheat deep dive covering BattlEye, EAC, Vanguard, FACEIT.  
  <https://es.news.hada.io/topic?id=27539>
- `[forum-thread | ja | medium]` 5ch beginner-cheat thread part3 covering EAC memory reads, DMA, signed-driver paid methods.  
  <https://medaka.5ch.net/test/read.cgi/mmosaloon/1616183842/l50>
- `[forum-thread | ja | medium]` 5ch beginner-cheat thread part3 posts on undetected EAC memory reads and Valorant AI aimbot.  
  <https://fate.5ch.io/test/read.cgi/gamef/1599995854/561-661>
- `[forum-thread | ja | medium]` 5ch BFV thread p90 naming cheat 四天王 SystemCheats/EngineOwning/PerfectAim/BauntiCheats.  
  <https://fate.5ch.io/test/read.cgi/gamef/1641128170/>
- `[personal-blog | ja | medium]` Qiita Unity mobile game security memo covering anti-cheat, CrackProof, il2cpp analysis and VAC notes.  
  <https://qiita.com/s_ryuuki/items/04e136cf08328a835654>
- `[personal-blog | ja | medium]` Zenn mirror of Unity anti-cheat/anti-reverse memo with OWASP MSTG references.  
  <https://zenn.dev/s_ryuuki/articles/e65af482a789cf>
- `[personal-blog | ja | medium]` Zenn blog post with Unity mobile game anti-cheat / anti-reverse engineering memo referencing OWASP MSTG.  
  <https://zenn.dev/sosawa/articles/5184b506f9e927>
- `[news-article | ja | medium]` Techno-Edge news on Apex Legends eSports hack incident and EAC RCE rumor response update.  
  <https://www.techno-edge.net/article/2024/03/24/3031.html>
- `[news-article | ja | medium]` Techno-Edge news: profile of Destroyer2009 hacker behind Apex forced-cheat injection.  
  <https://www.techno-edge.net/article/2024/03/21/3012.html>
- `[news-article | ja | medium]` Techno-Edge interview with hacker on Apex NA eSports forced-cheat attack motive.  
  <https://www.techno-edge.net/article/2024/03/18/2996.html>
- `[news-article | ja | medium]` 4Gamer news on multiple Apex Legends pros hacked mid-match, tournament halted.  
  <https://www.4gamer.net/games/342/G034223/20241022016/>
- `[news-article | ja | medium]` 4Gamer Business article on EA's proprietary kernel-mode EA Anticheat deployment to Battlefield 1.  
  <https://business.4gamer.net/article/2106/21062801/>
- `[news-article | ja | medium]` 4Gamer overview of RTX Spark plus EAC/BattlEye/Vanguard/RICOCHET kernel-mode anti-cheats.  
  <https://www.4gamer.net/games/491/G049103/20210623025/>
- `[news-article | ja | medium]` Denfaminicogamer news on CoD Warzone +30k cheater ban wave (~100k total 2021).  
  <https://news.denfaminicogamer.jp/news/261112k>
- `[forum-thread | ko | medium]` Ruliweb Korean forum thread about the anti-cheat vs cheat arms race covering kernel and DMA cheats.  
  <https://m.ruliweb.com/community/board/300143/read/71531790>
- `[forum-thread | ko | medium]` Inven Apex Legends board thread discussing cheats and anti-cheat patterns in the Korean cheat ecosystem.  
  <https://www.inven.co.kr/board/apexlegends/5404/4133>
- `[forum-thread | ko | medium]` Ruliweb Korean thread discussing Helldivers 2 nProtect kernel anti-cheat bypass skepticism.  
  <https://bbs.ruliweb.com/psp/board/183097/read/9449497>
- `[forum-thread | ko | medium]` Ruliweb thread comparing Doom Eternal Denuvo Anti-Cheat to BattlEye kernel anti-cheat with review-bomb context.  
  <https://bbs.ruliweb.com/family/5214/board/300007/read/2209232>
- `[forum-thread | ko | medium]` Ruliweb thread on CoD RICOCHET anti-cheat mitigations against cheaters.  
  <https://bbs.ruliweb.com/etcs/board/300781/read/60986992>
- `[forum-thread | ko | medium]` Ruliweb thread chronicling anti-cheat vs hack escalation from DLL injection to kernel mode to DMA.  
  <https://bbs.ruliweb.com/community/board/300143/read/71531790>
- `[news-article | ko | medium]` Ruliweb news post on CoD MW4 RICOCHET server-side culling response to wallhacks.  
  <https://bbs.ruliweb.com/news/read/230208>
- `[forum-thread | ko | medium]` Dogdrip Korean forum thread on a kernel driver using EPROCESS hiding, SSDT/IDT hooking for anti-cheat bypass.  
  <https://www.dogdrip.net/212790264>
- `[forum-thread | ko | medium]` Dogdrip thread discussing MapleStory hack reporter ban justification.  
  <https://www.dogdrip.net/dogdrip/474553854?cpage=1>
- `[personal-blog | pt-br | medium]` Portuguese shattered.io 4-way comparison of EAC, BattlEye, Vanguard, and VAC.  
  <https://shattered.io/pt/easy-anti-cheat-vs-battleye-vs-vanguard-vs-vac-2026/>
- `[news-article | ru | medium]` Habr Russian article on kernel anti-cheat trends and BattlEye-style driver analysis.  
  <https://habr.com/ru/post/688172>
- `[forum-index | ru | medium]` yougame.biz tag index for anti-cheat discussion threads.  
  <https://yougame.biz/tags/antichit/>
- `[news-article | ru | medium]` Xakep.ru teardown of Genshin Impact mhypro2.sys anti-cheat driver.  
  <https://xakep.ru/2022/08/26/mhypro2-sys/>
- `[news-article | ru | medium]` Xakep.ru 2024 writeup on bypassing a Unity-based anti-cheat.  
  <https://xakep.ru/2024/05/28/unity-anticheat-bypass/>
- `[news-article | ru | medium]` Xakep.ru article analyzing a CVE in the AGuard anti-cheat driver.  
  <https://xakep.ru/2023/01/27/aguard-cve/>
- `[forum-index | ru | medium]` yougame.biz bypass tag index (archive page 4) listing older anti-cheat bypass threads.  
  <https://yougame.biz/tags/bypass/page-4>
- `[news-article | ru | medium]` Habr comments on why anti-cheat blocks overclocking tools covering EAC Linux kernel driver, ring0 risks, MSR access.  
  <https://habr.com/ru/company/skillfactory/blog/552392/comments/>
- `[news-article | ru | medium]` Habr article on Bottles 61.0 Wine wrapper with Eagle tool flagging EAC/BattlEye/Denuvo/Themida in Windows EXEs.  
  <https://habr.com/ru/articles/988924/>
- `[news-article | ru | medium]` Habr article part 2 on cheating in games covering EAC memory scan, Vanguard hybrid, and VAC.  
  <https://habr.com/ru/companies/serverspace/articles/832858/>
- `[news-article | ru | medium]` Habr Skillfactory article on why anti-cheat blocks overclocking/debugging tools.  
  <https://habr.com/ru/companies/skillfactory/articles/553210/>
- `[researcher-blog | ru | medium]` Xakep article on DIY Android game cheats, memory edits, and anti-cheat bypass.  
  <https://xakep.ru/2025/07/01/android-game-hacking/>
- `[researcher-blog | ru | medium]` Habr article comments on Steam's kernel anti-cheat disclosure policy.  
  <https://habr.com/ru/articles/875130/comments/>
- `[forum-index | ru | medium]` anonymcheats.ru anti-cheat bypass subforum landing page.  
  <https://anonymcheats.ru/forums/obkhod-antichitov.81/>
- `[researcher-blog | ru | medium]` MTS FogPlay troubleshooting guide for Easy Anti-Cheat error 30005 (CreateFile/CreateService).  
  <https://fogplay.mts.ru/blog/oshibka-easy-anti-cheat-30005/>
- `[personal-blog | ru | medium]` Russian DTF blog post and comments on VRChat adding Easy Anti-Cheat with bypass discussion.  
  <https://dtf.ru/u/1922-lies-of-andrei-apanasik/1290835-v-vr-chat-dobavili-easy-anti-cheat-eac>
- `[personal-blog | ru | medium]` Pikabu Aug 2025 writeup on BF6 Secure Boot anti-cheat bypass by disconnecting internet during check.  
  <https://pikabu.ru/story/obkhod_antichita_secure_boot_v_battlefield_6_primitiven__otklyuchenie_interneta_na_vremya_proverki_13058242>
- `[news-article | ru | medium]` Russian coverage of Activision revealing Ricochet kernel anti-cheat driver for Call of Duty.  
  <https://andreyex.ru/igry/activision-raskryvaet-antichit-ricochet-dlya-call-of-duty/>
- `[news-article | ru | medium]` Russian Xakep article on Ricochet CoD ban bug via memory signature griefing.  
  <https://xakep.ru/2024/10/21/ricochet-ban-bug/>
- `[news-article | ru | medium]` Russian SecurityLab news item on Activision patching Ricochet ban bug.  
  <https://www.securitylab.ru/news/547919.php>
- `[news-article | ru | medium]` Russian SecurityLab news on kernel anti-cheats (Vanguard/Javelin/EAC/BE) vs Linux/Proton.  
  <https://www.securitylab.ru/news/578269.php>
- `[news-aggregator | th | medium]` Blognone Thai news topic hub aggregating anti-cheat articles.  
  <https://www.blognone.com/topics/anti-cheat>
- `[news-article | th | medium]` Blognone Thai news article on anti-cheat / EAC Linux topic.  
  <https://www.blognone.com/node/151995>
- `[news-article | th | medium]` Blognone Thai news article on anti-cheat or Fortnite EAC topic.  
  <https://www.blognone.com/node/131942>
- `[news-article | th | medium]` Blognone Thai news article covering anti-cheat / EAC news.  
  <https://www.blognone.com/node/148821>
- `[forum-thread | tr | medium]` TurkHackTeam Turkish forum thread asking how to bypass kernel-level anti-cheats.  
  <https://www.turkhackteam.org/konular/kernel-duzeyde-calisan-anticheatleri-nasil-asabilirim.2087975/>
- `[forum-thread | tr | medium]` TurkHackTeam Turkish forum thread on bypassing anti-cheat systems.  
  <https://www.turkhackteam.org/konular/bypass-anticheat.1832766/>
- `[forum-thread | tr | medium]` Turkish THT thread sharing a Gemini jailbreak prompt listing EAC/BE/Vanguard/VAC bypass capabilities.  
  <https://www.turkhackteam.org/konular/gemini-3-5-flash-lite-jailbreak.2087653/>
- `[forum-thread | tr | medium]` TurkMMO thread on C++ Bypass.dll injection targeting Rascal Anti-Cheat.  
  <https://forum.turkmmo.com/konu/3962056-rascal-ac-bypass/>
- `[forum-index | tr | medium]` TurkMMO tag index aggregating Rascal/Uriel AC bypass threads and HWID ban removal services.  
  <https://forum.turkmmo.com/tags/rascal-bypass/>
- `[forum-thread | tr | medium]` TurkMMO thread on rebuilding Cheat Engine with renamed strings to evade anti-cheat detection.  
  <https://forum.turkmmo.com/konu/3926334-ce-origins-ninjeye-anticheat-problem/>
- `[personal-blog | zh-cn | medium]` CSDN blog post on anti-cheat/driver topic.  
  <https://blog.csdn.net/cumai3211/article/details/109041336>
- `[personal-blog | zh-cn | medium]` cnblogs post comparing anti-cheat vendors or translating COD TAC reversal notes (Chinese).  
  <https://www.cnblogs.com/worktile/articles/18975743>
- `[personal-blog | zh-cn | medium]` cnblogs article on anti-cheat comparison or TAC/EAC reversal translation (Chinese).  
  <https://www.cnblogs.com/DirWang/p/18687062>
- `[vendor-site | zh-cn | medium]` Tencent GWB community article analyzing anti-cheat system / game security (Chinese).  
  <https://gwb.tencent.com/community/detail/127358>
- `[forum-thread | zh-cn | medium]` GameRes forum thread analyzing anti-cheat architecture (Chinese).  
  <https://bbs.gameres.com/thread_821703_1_1.html>
- `[personal-blog | zh-cn | medium]` GameRes article on anti-cheat system analysis (Chinese).  
  <https://www.gameres.com/821703.html>
- `[forum-thread | zh-cn | medium]` Kanxue thread on anti-cheat driver internals (2026).  
  <https://bbs.kanxue.com/thread-293258-1.htm>
- `[forum-thread | zh-cn | medium]` 52pojie thread on mobile anti-cheat kernel memory reasoning.  
  <https://www.52pojie.cn/thread-1981932-1-1.html>
- `[video | zh-cn | medium]` Bilibili tutorial video on Cheat Engine bypassing ACE/BE/EAC detection via driver.  
  <https://www.bilibili.com/video/BV1ef4y1c7Pr/>
- `[video | zh-cn | medium]` Bilibili video walkthrough of CE kernel-driver anti-cheat bypass.  
  <https://www.bilibili.com/video/BV1HV4y1T7Pm/>
- `[video | zh-cn | medium]` Bilibili video tutorial on bypassing anti-cheat with Cheat Engine driver.  
  <https://www.bilibili.com/video/BV1TECWYcES2/>
- `[video | zh-cn | medium]` Bilibili CE bypass driver tutorial video.  
  <https://www.bilibili.com/video/BV1xD421j7gj/>
- `[video | zh-cn | medium]` Bilibili CE anti-cheat bypass driver tutorial.  
  <https://www.bilibili.com/video/BV1RU411f74M/>
- `[video | zh-cn | medium]` Bilibili video on using CE with a kernel driver against anti-cheat.  
  <https://www.bilibili.com/video/BV1YM411a7TP/>
- `[personal-blog | zh-cn | medium]` CSDN blog post on OllyDbg / CE anti-cheat bypass driver.  
  <https://blog.csdn.net/qq_36301061/article/details/156544456>
- `[personal-blog | zh-cn | medium]` CSDN tutorial on CE bypass driver techniques.  
  <https://blog.csdn.net/hzw320/article/details/127804655>
- `[personal-blog | zh-cn | medium]` CSDN blog on OllyDbg/CE anti-cheat bypass driver tutorial.  
  <https://blog.csdn.net/MrXiao95/article/details/144324900>
- `[personal-blog | zh-cn | medium]` CSDN blog post detailing CE bypass driver walkthrough.  
  <https://blog.csdn.net/MMX7088/article/details/144002908>
- `[forum-thread | zh-cn | medium]` Kanxue expose of xxGuard/R0Guard Chinese CS anti-cheat acting as remote-access trojan via FRP tunnel.  
  <https://bbs.kanxue.com/thread-291612.htm>
- `[forum-thread | zh-cn | medium]` Kanxue post on ARM64 hw-breakpoint plus UXN page-fault stealth kernel hook for Android anti-cheat evasion.  
  <https://bbs.kanxue.com/thread-290718-1.htm>
- `[forum-thread | zh-cn | medium]` Kanxue writeup bypassing a new Android packer's Frida detection via tracing.  
  <https://bbs.kanxue.com/thread-289545-1.htm>
- `[forum-thread | zh-cn | medium]` Kanxue writeup using GLM-5.3 and Frida Stalker to bypass a Chinese bank app packer, technique transferable to AC bypass.  
  <https://bbs.kanxue.com/thread-292853.htm>
- `[forum-thread | zh-cn | medium]` Kanxue help thread on game memory integrity checks that ban any INT3 breakpoint, with stealth check discussion.  
  <https://bbs.kanxue.com/thread-284667.htm>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread sharing DrunkenDream driver-based Cheat Engine v1.4.0 claiming to bypass ACE/BE/EAC.  
  <https://www.52pojie.cn/thread-1368539-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread posting source for an AC bypass tool covering GameGuard, X-Trap, Xigncode3, EAC, BattlEye.  
  <https://www.52pojie.cn/thread-1347349-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on modifying EIP during hooks to bypass in-game memory integrity checks.  
  <https://www.52pojie.cn/thread-1821358-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie help-request thread on an injection-hiding cheat; relevant to anti-cheat-side detection.  
  <https://www.52pojie.cn/thread-2097840-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie mobile AppGuard-style anti-cheat analysis — libengine.sox/libstub.sox decrypt and Mono dump.  
  <https://www.52pojie.cn/thread-694249-1-1.html>
- `[forum-thread | zh-cn | medium]` ijingyi writeup on anti-cheat implementation — PE traversal, call/mov patching, TLS-callback anti-debug.  
  <https://bbs.ijingyi.com/thread-14743999-1-1.html>
- `[forum-thread | zh-cn | medium]` ijingyi E-language source for one-click Cheat Engine module detection via DLL enumeration.  
  <https://bbs.ijingyi.com/thread-14863374-1-1.html>
- `[forum-thread | zh-cn | medium]` JingYi thread sharing open-source E-language C/S game anti-cheat system with six kernel scan modules.  
  <https://bbs.ijingyi.com/thread-14846091-1-1.html>
- `[forum-thread | zh-cn | medium]` 125.la thread on bypassing image-find/click bot detection using DD driver pointers.  
  <https://bbs.125.la/thread-14735883-1-1.html>
- `[researcher-blog | zh-cn | medium]` Zhihu article on anti-cheat / cheat-scene technical analysis (follow-up to the DMA detection writeup).  
  <https://zhuanlan.zhihu.com/p/2013358434666440694>
- `[researcher-blog | zh-cn | medium]` Zhihu Zhiwuyouxue article on Ring0 driver-based anti-cheat bypassing Ring3 restrictions and defeating debug bypass.  
  <https://zhuanlan.zhihu.com/p/2052716025804862938>
- `[researcher-blog | zh-cn | medium]` Zhihu analysis of AI-based anti-cheat and rwProcMem Android kernel-driver cheat example.  
  <https://zhuanlan.zhihu.com/p/2060786293886474086>
- `[personal-blog | zh-cn | medium]` Zhihu vendor comparison of BattlEye, PunkBuster, Ricochet and EAC kernel-mode anti-cheat approaches.  
  <https://zhuanlan.zhihu.com/p/1934280699009021005>
- `[personal-blog | zh-cn | medium]` Zhihu article on non-driver FPS cheats plus kernel-driver file/process hiding and countermeasures.  
  <https://zhuanlan.zhihu.com/p/643144544>
- `[personal-blog | zh-cn | medium]` Zhihu comparison of 10 anti-cheat systems including NetEase Yidun, Tencent ACE, BattlEye, Vanguard, EAC and Ricochet with privacy concerns.  
  <https://zhuanlan.zhihu.com/p/137295546>
- `[personal-blog | zh-cn | medium]` Zhihu blog comparing 10 mainstream anti-cheat systems including ACE, BattlEye, Vanguard, EAC, Ricochet with privacy analysis.  
  <https://zhuanlan.zhihu.com/p/2072018644821872785>
- `[personal-blog | zh-cn | medium]` CSDN Unity cheat theory analysis referencing BE/TP/EAC/VAC anti-cheat systems.  
  <https://blog.csdn.net/weixin_42533120/article/details/165919493>
- `[personal-blog | zh-cn | medium]` CSDN Delta Force anti-cheat deep-dive on kernel protection, HVCI conflicts and behavior analysis.  
  <https://blog.csdn.net/weixin_32667955/article/details/166817575>
- `[personal-blog | zh-cn | medium]` Tencent Cloud dev article on a 3-layer anti-cheat detection model across process/memory, behavior and driver.  
  <https://cloud.tencent.com/developer/article/1876281>
- `[personal-blog | zh-cn | medium]` Cnblogs 2025 comparison of 14 game anti-cheat solutions including Ricochet, Vanguard, EA Javelin kernel AC.  
  <https://www.cnblogs.com/DirWang/p/22274393>
- `[personal-blog | zh-cn | medium]` Cnblogs survey on ring-0 anti-cheat stacks (Vanguard/RICOCHET/Javelin/Hyperion) blocking Mac/Wine execution.  
  <https://www.cnblogs.com/worktile/articles/19009557>
- `[researcher-blog | zh-cn | medium]` Anquanke blog explaining CPU mode bits and how Vanguard/EAC/BattlEye/XIGNCODE use Ring-0 hooks.  
  <https://www.anquanke.com/post/id/84699>
- `[researcher-blog | zh-cn | medium]` Anquanke XIGNCODE3 anti-cheat kernel driver (xhunter1/2.sys) LPE vulnerability analysis report.  
  <https://www.anquanke.com/post/id/229718>
- `[researcher-blog | zh-cn | medium]` Anquanke driver RE 101 part 2 on unpacking the VMProtect-protected anti-cheat kernel driver KSophon_x64.sys.  
  <https://www.anquanke.com/post/id/105387>
- `[directory-index | zh-cn | medium]` Anquanke anti-cheat tag index page aggregating posts on game anti-cheat topics.  
  <https://www.anquanke.com/tag/%E5%8F%8D%E5%A4%96%E6%8C%82>
- `[news-article | zh-cn | medium]` FreeBuf 360 weekly security digest issue 281 referencing BattlEye analysis series and anti-cheat origin notes.  
  <https://www.freebuf.com/articles/network/198681.html>
- `[news-article | zh-cn | medium]` FreeBuf article from the anti-cheat tag index on anquanke covering anti-cheat tooling news.  
  <https://www.freebuf.com/news/139515.html>
- `[researcher-blog | zh-cn | medium]` FreeBuf writeup covering ISC2017 vuln-mining PPT on TP/NProtect/HackShield/HProtect/BattlEye kernel-driver fights.  
  <https://www.freebuf.com/articles/network/306188.html>
- `[researcher-blog | zh-cn | medium]` FreeBuf blog on building real-time anti-cheat with NetEase Yidun Flink+QLExpress+Redis stack.  
  <https://www.freebuf.com/articles/network/290869.html>
- `[news-article | zh-cn | medium]` FreeBuf writeup on mobile cheat taxonomy and NetEase Yidun behavioral detection.  
  <https://www.freebuf.com/news/350370.html>
- `[researcher-blog | zh-cn | medium]` FreeBuf NetEase Yidun article on code-integrity, API hook detection, external R/W, and speed-hack detection.  
  <https://www.freebuf.com/geek/243236.html>
- `[researcher-blog | zh-cn | medium]` FreeBuf Yidun kernel-driver article: blocking unknown-process injection and sub-process creation.  
  <https://www.freebuf.com/articles/system/255632.html>
- `[researcher-blog | zh-cn | medium]` Wangan blog: Tencent game security one-stop protection vendor overview (ACE cheat sample lib, anti-DDoS, gold-farmer).  
  <https://www.wangan.com/p/7fy7f852d91ba776>
- `[researcher-blog | zh-cn | medium]` Wangan FPS anti-cheat design article on API-call traceback for detecting manual-map/fileless DLL injection via MEM_PRIVATE scan.  
  <https://www.wangan.com/p/7fygfg3ad99f6d15>
- `[researcher-blog | zh-cn | medium]` Wangan FPS anti-cheat driver-layer article: hypervisor like TP, ObRegisterCallbacks handle stripping.  
  <https://www.wangan.com/p/11v7606a96b0a7a3>
- `[news-article | zh-cn | medium]` SegmentFault news on Genshin mhyprot2.sys anti-cheat driver abused by ransomware to kill AV processes.  
  <https://segmentfault.com/a/1190000016807449>
- `[researcher-blog | zh-cn | medium]` FreeBuf vendor comparison of 9 major game anti-cheat systems including Yidun, BattlEye, Tencent ACE.  
  <https://www.freebuf.com/articles/endpoint/382966.html>
- `[vendor-site | zh-cn | medium]` FreeBuf event page on Tencent WeTest MTP anti-cheat SDK upgrade (speed-hack/modifier detect).  
  <https://www.freebuf.com/fevents/278417.html>
- `[news-article | zh-cn | medium]` FreeBuf news on first PRC AI-cheat bust in Valorant/无畏契约: screen-capture auto-aim, 30M RMB case.  
  <https://www.freebuf.com/news/436514.html>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Apex thread discussing EAC banwave triggered by network accelerator and EAC behavioral profiling.  
  <https://tieba.baidu.com/p/7535863033>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Wardogs beta thread discussing kernel-level anti-cheat privileges, DMA detection and Linux compatibility risks.  
  <https://tieba.baidu.com/p/10992025047>
- `[forum-thread | zh-cn | medium]` Baidu Tieba War Thunder announcement and player reactions when EAC was added to the game.  
  <https://tieba.baidu.com/p/6348314125>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Tarkov writeup on ring0 priority, Vanguard boot-load advantage over BE/EAC and BE regional variants.  
  <https://tieba.baidu.com/p/8221191001>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Helldivers GameGuard update failure workaround via whitelist, admin and folder deletion.  
  <https://tieba.baidu.com/p/8898114196>
- `[forum-thread | zh-cn | medium]` Baidu Tieba BattleBit AC kick workaround via netsh winsock reset and network reconfiguration.  
  <https://tieba.baidu.com/p/8476796569>
- `[forum-thread | zh-cn | medium]` Baidu Tieba thread on self-researched workaround for being kicked by anti-cheat after an update.  
  <https://tieba.baidu.com/p/8672301329>
- `[forum-thread | zh-cn | medium]` Baidu Tieba thread about an anti-cheat update and cheat/workaround discussion.  
  <https://tieba.baidu.com/p/9957229961>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Genshin bar mhyProtect/miHoYo kernel anti-cheat analysis: kernel hooks block DLL injection; driver bypass not hard.  
  <https://tieba.baidu.com/p/8869795694>
- `[forum-thread | zh-cn | medium]` Baidu Tieba thread with FPS cheat taxonomy covering aimbot, wallhack, AI-vision and converter cheats plus detection notes for The Finals.  
  <https://tieba.baidu.com/p/8473446583>
- `[video | zh-cn | medium]` Bilibili video in Chinese cheat-scene discussion cluster about anti-cheat and cheater encounters.  
  <https://www.bilibili.com/video/BV1Nn4VzhEBv/>
- `[video | zh-cn | medium]` Bilibili video on bypassing miHoYo anti-cheat using Cheat Engine with KE64/YDArk driver unloaders.  
  <https://www.bilibili.com/video/BV1Rb421q7Si/>
- `[video | zh-cn | medium]` Bilibili demo of a custom driver-mode Cheat Engine that bypasses anti-cheat protection and detection.  
  <https://www.bilibili.com/video/BV1AX4y1o7bF/>
- `[video | zh-cn | medium]` Bilibili bilingual dub of 'How Hackers Bypass Kernel Anti Cheat' from July 2024.  
  <https://www.bilibili.com/video/BV1sJ4m1G7Jz/>
- `[news-article | zh-cn | medium]` Sohu news on the end of the DMA/AI cheat era across major FPS titles.  
  <https://www.sohu.com/a/1109608346_122004016>
- `[news-article | zh-cn | medium]` NetEase news on Apex PC dropping EAC for EA Javelin anti-cheat.  
  <https://www.163.com/dy/article/JOOO012T0526D8LR.html>
- `[vendor-site | zh-cn | medium]` NetEase Yidun vendor article on Fortnite cheat policy or Delta Force cheat crackdown.  
  <https://dun.163.com/news/p/dad54fb083dd4be99f6f402347e962e3>
- `[news-article | zh-cn | medium]` NetEase article on Yidun AI Anti-Cheat Engine 3.0 and the FPS cheat market.  
  <https://c.m.163.com/news/a/KV5IED6P0511B8LM.html>
- `[news-aggregator | zh-cn | medium]` Sspai daily news post on Microsoft pushing AV and anti-cheat out of kernel with Riot's response.  
  <https://sspai.com/post/93482>
- `[news-aggregator | zh-cn | medium]` Sspai daily news on Steam adding mandatory disclosure of kernel-level anti-cheat.  
  <https://sspai.com/post/93537>
- `[news-aggregator | zh-cn | medium]` Sspai news post on EA dropping Apex Linux support and Riot commenting on Linux kernel cheat freedom.  
  <https://niu.sspai.com/post/70132>
- `[personal-blog | zh-cn | medium]` Sspai weekly gaming column covering COD's RICOCHET kernel driver and server-side ML anti-cheat.  
  <https://niu.sspai.com/post/76849>
- `[news-article | zh-cn | medium]` 17173 news article on CachyOS November 2026 update adding dedicated EAC v2 Linux kernel support.  
  <https://news.17173.com/content/11242026/153403392.shtml>
- `[news-article | zh-cn | medium]` Gamersky news on COD Warzone cheats detecting anti-cheat screenshots and disabling for 1ms to evade.  
  <https://www.gamersky.com/news/202402/1713231.shtml>
- `[news-article | zh-cn | medium]` 17173 news on Escape from Tarkov BSG dev diary covering account theft and TPM 2.0 requirement.  
  <https://news.17173.com/content/04102026/070812549.shtml>
- `[news-article | zh-cn | medium]` 17173 Chinese gaming news article covering anti-cheat / cheat-scene topic (likely EFT dev diary on TPM 2.0 or Delta Force DMA bust).  
  <https://news.17173.com/content/03082023/181538830.shtml>
- `[news-article | zh-cn | medium]` 17173 Chinese news piece covering Delta Force / CrossFire / R6 anti-cheat update news (CF ACE pre-launch mode or QQ Music cheat disguise).  
  <https://news.17173.com/content/05312026/000613514.shtml>
- `[news-article | cs | low]` Czech hrej.cz article on ARC Raiders anti-cheat patch burning cheaters mid-match.  
  <https://hrej.cz/article/arc-raiders-po-patchi-upaluje-cheatery-kteri-se-snazi-obelstit-hru>
- `[news-article | cs | low]` Czech hrej.cz article comparing Call of Duty console versus PC cheating stats.  
  <https://hrej.cz/article/konzolovi-hraci-call-of-duty-podvadeji-mnohem-mene>
- `[forum-thread | cs | low]` Steam community discussion for Insurgency: Sandstorm referencing EasyAntiCheat.  
  <https://steamcommunity.com/app/581320/discussions/0/1742231705656416541/?l=czech>
- `[news-aggregator | de | low]` German hada.io mirror of an NVIDIA RTX Spark post touching on EAC/BattlEye native support.  
  <https://de.news.hada.io/topic?id=30102>
- `[researcher-blog | en | low]` Habr sandbox article (English) related to anti-cheat / cheat scene context.  
  <https://habr.com/en/sandbox/68248>
- `[news-article | en | low]` Gigazine EN opinion piece on CoD RICOCHET Cloaking approach to cheaters.  
  <https://gigazine.net/gsc_news/en/20220423-stop-treating-cheaters-as-enemy/>
- `[news-article | en | low]` Gigazine EN on Destiny 2 adopting BattlEye and anti-cheat as marketing feature.  
  <https://gigazine.net/gsc_news/en/20210826-anti-cheat-games-selling-point/>
- `[researcher-blog | en | low]` Shattered.io post on For Honor dropping Steam Deck/Linux Proton support with Vanguard driver-audit notes.  
  <https://shattered.io/for-honor-drops-linux-steam-deck-support-2026/>
- `[personal-blog | en | low]` Explainer article on kernel-level anti-cheat mechanisms, driver exploits, and hardware cheat vectors.  
  <https://sesamedisk.com/kernel-level-anti-cheat-how-it-works-risks/>
- `[forum-thread | en | low]` Counter-Strike 2 Steam Community discussion touching on anti-cheat topic.  
  <https://steamcommunity.com/app/730/discussions/0/6352962504914780900>
- `[forum-thread | en | low]` Locked Steam Community thread referenced from EAC bypass query.  
  <https://steamcommunity.com/discussions/forum/26/135513549098573640>
- `[forum-thread | en | low]` Blizzard Overwatch forum thread complaining about a 2026 cheater wave.  
  <https://us.forums.blizzard.com/en/overwatch/t/new-cheater-wave/1021911>
- `[wiki | ja | low]` Japanese Hatena keyword hub for the term 'anti-cheat'.  
  <https://d.hatena.ne.jp/keyword/%E3%82%A2%E3%83%B3%E3%83%81%E3%83%81%E3%83%BC%E3%83%88>
- `[personal-blog | ja | low]` Japanese Ameblo personal blog entry in the anti-cheat keyword hub set.  
  <https://ameblo.jp/ika10ika10/entry-12242242973.html>
- `[forum-thread | ja | low]` 5ch BFV p62 early posts on Chinese Lunar New Year cheater flood and EA weak AC complaints.  
  <https://fate.5ch.io/test/read.cgi/gamef/1642308390/250-n>
- `[forum-thread | ja | low]` 2ch SFV Capcom kernel-mode anti-cheat driver (capcom.sys) rootkit scandal thread.  
  <http://krsw.2ch.net/test/read.cgi/ghard/1474761049>
- `[forum-index | ja | low]` 2ch PC Action board index listing Battlefield 3/1/BFV cheat-discussion threads.  
  <https://fate.2ch.net/gamef/subback.html>
- `[forum-thread | ja | low]` 2ch online-game board thread referenced alongside PC Action and cheat-mod boards.  
  <http://lavender.2ch.net/test/read.cgi/ogame3/1501354142>
- `[forum-thread | ja | low]` 2ch thread on Capcom's Street Fighter V capcom.sys kernel-mode anti-cheat driver rootkit scandal.  
  <http://egg.2ch.net/test/read.cgi/applism/1496439202>
- `[personal-blog | ja | low]` Hatena blog Riot Games tag/article index listing Vanguard-related posts.  
  <https://error-daizenn.hatenablog.com/entry/2025/06/12/202025>
- `[personal-blog | ja | low]` Hatena blog HackTheBox writeup on AV evasion for reverse shells on Windows.  
  <https://hiyoko-sauna.hatenablog.com/entry/2024/03/24/043949>
- `[personal-blog | ja | low]` Zenn beginner Android APK malware analysis walkthrough.  
  <https://zenn.dev/the_art_of_nerd/articles/a0b8aa4ada58fe>
- `[news-article | ja | low]` Techno-Edge news on NVIDIA RTX Spark SoC with EAC Arm native support mention.  
  <https://www.techno-edge.net/article/2024/03/20/3010.html>
- `[news-article | ja | low]` Denfaminicogamer news on an anonymous hacker's anti-cheater AI bot killing cheaters in-game.  
  <https://news.denfaminicogamer.jp/news/210318k>
- `[news-aggregator | ja | low]` Denfaminicogamer news tag index listing articles about cheaters.  
  <https://news.denfaminicogamer.jp/tag/%E3%83%81%E3%83%BC%E3%82%BF%E3%83%BC>
- `[forum-thread | ko | low]` DCInside Pathfinder (Apex Legends) minor gallery thread on cheat ecosystem and anti-cheat chatter.  
  <https://gall.dcinside.com/mgallery/board/view/?id=pathfinder&no=121465>
- `[forum-thread | ko | low]` DCInside Dead by Daylight gallery mobile thread about cheaters and anti-cheat patterns.  
  <https://m.dcinside.com/board/dbd/2372817>
- `[forum-thread | ko | low]` Clien thread about iOS KernBypass fakevar tweak for jailbreak detection evasion.  
  <https://www.clien.net/service/board/cm_iphonien/15012308>
- `[forum-thread | ko | low]` Korean Dogdrip write-up on anti-cheat architecture, Xtrap kernel-mode detection, user vs kernel mode.  
  <https://www.dogdrip.net/179105452>
- `[news-article | ko | low]` Ruliweb news post on Genshin hacked account trade and detection tips circulating on FMKorea.  
  <https://bbs.ruliweb.com/news/board/300007/read/2347690>
- `[forum-thread | ko | low]` Dogdrip inventory post of LoL cheats including drop hack, skin hack and Anti-AFK on Clien LoL board.  
  <https://www.dogdrip.net/dogdrip/554648360?amp%3Bpage=1&category=82649613&cpage=1>
- `[forum-thread | ko | low]` Dogdrip thread about R6 Siege cheater caught by anti-cheat with implausible excuses.  
  <https://www.dogdrip.net/466347080>
- `[forum-thread | ko | low]` Dogdrip thread on Tarkov cheater wave, BSG weekly ban numbers and anti-cheat roadmap.  
  <https://www.dogdrip.net/115427953>
- `[forum-thread | ko | low]` Dogdrip post on CN cheater prevalence and anti-cheat successes in Fall Guys, R6 and Valorant.  
  <https://www.dogdrip.net/dogdrip/179745739?cpage=1>
- `[forum-thread | ko | low]` FMKorea best-post thread on PUBG's optional anti-cheat failing after nine months of prep, with false ban discussion.  
  <https://www.fmkorea.com/best/3093742687>
- `[forum-thread | ko | low]` FMKorea best-post thread on Fall Guys EAC adoption with hidden cheater-only troll island matchmaking.  
  <https://www.fmkorea.com/best/5534527197>
- `[forum-thread | ko | low]` Korean Fmkorea humor thread discussing why Chinese players frequently use cheats across games including Fall Guys, R6, and Valorant.  
  <https://fmkorea.com/index.php?cpage=7&document_srl=9404937626&mid=humor>
- `[forum-thread | ko | low]` Korean Fmkorea thread on PUBG's optional anti-cheat failing within 10 minutes and resulting false-ban discussion.  
  <https://www.fmkorea.com/7544035533>
- `[forum-thread | ko | low]` Fmkorea best-post thread on Fall Guys EAC adoption and a hidden cheater-only troll-island matchmaking segregation.  
  <https://www.fmkorea.com/best/10332950510>
- `[forum-thread | ko | low]` Fmkorea best-post thread on Escape from Tarkov hack saturation with Fortnite EAC comparison comments.  
  <https://www.fmkorea.com/best/7909431333>
- `[news-aggregator | ko | low]` Korean GeekNews thread on the Rainbow Six Siege hack incident and kernel anti-cheat vs Linux debate.  
  <https://news.hada.io/topic?id=25396>
- `[news-aggregator | ko | low]` Boannews search-results index for the keyword 치트 (cheat) listing all cheat/anti-cheat articles.  
  <https://www.boannews.com/search/news_total.asp?search=title&find=%C4%A1%C6%AE>
- `[forum-thread | pl | low]` Polish cshacked.pl thread on GTA V Online mod menu with BattlEye handling via launcher -nobattleye option.  
  <https://cshacked.pl/gta-v-online-170-mod-menu-fsl-local-gtao-saves-t185670/?page=4>
- `[forum-thread | pl | low]` Steam community discussion thread (Polish locale) for app 304930 relating to cheats/anti-cheat.  
  <https://steamcommunity.com/app/304930/discussions/0/217691032435363081/?l=polish>
- `[news-article | ru | low]` Habr Russian news item on kernel anti-cheat industry trend.  
  <https://habr.com/ru/news/593709>
- `[news-article | ru | low]` Xakep.ru 2016 article on Street Fighter V anti-cheat rootkit controversy.  
  <https://xakep.ru/2016/09/27/street-fighter-v-anti-cheat/>
- `[news-article | ru | low]` Xakep.ru 2014 article on bypassing a blind anti-cheat system.  
  <https://xakep.ru/2014/07/05/blind-antichit-system/>
- `[forum-thread | ru | low]` yougame thread requesting leak/crack of Alice AntiCheat Minecraft plugin v1.1.8+.  
  <https://yougame.biz/threads/280383/>
- `[forum-thread | ru | low]` yougame thread on Minecraft anti-cheat test server discussion covering AAC 5.2.0, Matrix, Vulcan.  
  <https://yougame.biz/threads/190158/>
- `[news-article | ru | low]` Habr news on BattlEye breaking GTA Online multiplayer on Steam Deck via Proton incompatibility.  
  <https://habr.com/ru/news/844396/>
- `[news-article | ru | low]` Comments section of Habr Skillfactory article on anti-cheat blocking overclocking tools.  
  <https://habr.com/ru/companies/skillfactory/articles/553210/comments/>
- `[forum-index | ru | low]` cheat-master.ru anti-cheats subforum index.  
  <https://cheat-master.ru/forum/126>
- `[researcher-blog | ru | low]` MTS FogPlay blog on Windows Arm RTX Spark gaming and kernel anti-cheat Arm64 compatibility.  
  <https://fogplay.mts.ru/blog/igry-na-windows-arm-rtx-spark/>
- `[researcher-blog | ru | low]` MTS FogPlay early-access games roundup mentioning Riot Vanguard in 2XKO and EAC in Fellowship.  
  <https://fogplay.mts.ru/blog/lucsie-novye-igry-rannego-dostupa-2xko-deathground-fellowship/>
- `[researcher-blog | ru | low]` MTS FogPlay PC game launch troubleshooting guide covering EAC errors.  
  <https://fogplay.mts.ru/blog/igra-ne-zapuskaetsya-na-pk/>
- `[researcher-blog | ru | low]` MTS FogPlay top-7 tactical shooters 2025 listicle mentioning Valorant Vanguard.  
  <https://fogplay.mts.ru/blog/top-7-takticeskih-suterov-na-pk-v-kotorye-stoit-sygrat-v-2025-godu/>
- `[researcher-blog | ru | low]` MTS FogPlay guide on Steam games on Linux via Proton including anti-cheat compatibility.  
  <https://fogplay.mts.ru/blog/igry-steam-na-linux/>
- `[researcher-blog | ru | low]` MTS FogPlay article on checking Steam Deck compatibility including anti-cheat middleware support.  
  <https://fogplay.mts.ru/blog/kak-proverit-sovmestimost-igry-so-steam-deck/>
- `[researcher-blog | ru | low]` MTS FogPlay guide on running Windows games on MacBook noting EAC/BE compat with CrossOver/Parallels/Boot Camp.  
  <https://fogplay.mts.ru/blog/kak-zapustit-windows-igry-na-macbook/>
- `[news-article | ru | low]` Habr Russian news post related to anti-cheat / bypass notification topic.  
  <https://habr.com/ru/news/t/580014>
- `[news-article | ru | low]` Russian DTF news post about EA announcing kernel-level PC anti-cheat debuting in FIFA 23.  
  <https://dtf.ru/games/1354349-ea-obyavila-o-sozdanii-pk-antichita-na-urovne-yadra-vpervye-on-poyavitsya-v-fifa-23>
- `[personal-blog | ru | low]` DTF registry workaround for EA Anticheat conflicting with KriptoPro crypto provider.  
  <https://dtf.ru/games/3114689-esli-u-vas-ne-zapuskayutsya-igry-electronic-arts-ispolzuyushih-antichit-ea-anticheat-i-u-vas-ustanovlen-kriptoprovaider-kriptopro>
- `[forum-index | ru | low]` Pikabu Anti-cheat tag aggregated feed with Riot bounty and Roblox AC protest posts.  
  <https://pikabu.ru/tag/%D0%90%D0%BD%D1%82%D0%B8%D1%87%D0%B8%D1%82/hot>
- `[news-article | ru | low]` Kod.ru article on running SteamOS on PC instead of Windows with anti-cheat compatibility notes.  
  <https://kod.ru/steamos-na-pc-vmesto-windows>
- `[news-article | ru | low]` Russian article on Windows-on-ARM transition and kernel anti-cheat emulator blocking.  
  <https://kod.ru/windows-pc-na-arm-perehod-nvidia-microsoft>
- `[news-article | ru | low]` Russian article on AMD disabling Anti-Lag+ after it triggered false anti-cheat bans.  
  <https://andreyex.ru/igry/amd-otklyuchaet-anti-lag-v-podderzhivaemyh-igrah-v-poslednih-drajverah-graficheskogo-protsessora/>
- `[news-article | tr | low]` DonanimHaber news article on ML-based cross-console aimbot cheat software.  
  <https://www.donanimhaber.com/konsollarda-rahatca-calisan-yeni-bir-hile-yazilimi-ortaya-cikti--135861>
- `[forum-thread | vi | low]` VN-Z Vietnamese thread on Mirillis Action screen recorder noting it works with BattlEye/EAC games like Fortnite.  
  <https://vn-z.vn/threads/mirillis-action-phan-mem-quay-video-man-hinh.5473/>
- `[news-aggregator | vi | low]` GameK Vietnamese news tag hub aggregating 'cheat' coverage.  
  <https://gamek.vn/cheat.htm>
- `[personal-blog | zh-cn | low]` Older CSDN blog post on anti-cheat/driver reversing.  
  <https://blog.csdn.net/kingswb/article/details/51182865>
- `[personal-blog | zh-cn | low]` Older CSDN article on anti-cheat / driver topics (Chinese).  
  <https://blog.csdn.net/mc_cc1/article/details/43410377>
- `[personal-blog | zh-cn | low]` CSDN Wenku document on anti-cheat / driver subject (Chinese).  
  <https://wenku.csdn.net/doc/7moyh01qgg>
- `[question-answer-site | zh-cn | low]` CSDN Q&A thread on EAC/anti-cheat-related question (Chinese).  
  <https://ask.csdn.net/questions/9929866>
- `[personal-blog | zh-cn | low]` Older Zhihu column article on anti-cheat/EAC context (Chinese).  
  <https://zhuanlan.zhihu.com/p/33826775>
- `[search-engine | zh-cn | low]` Bilibili search results for 'CE bypassing detection' tutorials.  
  <https://search.bilibili.com/all?keyword=ce%E8%BF%87%E6%A3%80%E6%B5%8B>
- `[forum-thread | zh-cn | low]` 52pojie Chinese Q&A identifying nProtect GameGuard (GameMon.des) as a Korean anti-cheat driver.  
  <https://www.52pojie.cn/thread-1127358-1-1.html>
- `[forum-thread | zh-cn | low]` 52pojie Chinese Q&A explaining driver-level anti-cheat and MS-signed ring0 drivers.  
  <https://www.52pojie.cn/thread-2093000-1-1.html>
- `[personal-blog | zh-cn | low]` CSDN blog on Python-based in-game anti-cheat and anti-script scaffolding.  
  <https://blog.csdn.net/fengyuruanjian/article/details/145139511>
- `[news-article | zh-cn | low]` SegmentFault cyberspace-adversarial news digest surfacing anti-cheat and driver items.  
  <https://segmentfault.com/a/1190000046879430>
- `[forum-thread | zh-cn | low]` Baidu Tieba Helldivers thread with GameGuard update-failure workaround (whitelist, admin, delete GameGuard folder).  
  <https://tieba.baidu.com/p/5881428815>
- `[forum-thread | zh-cn | low]` Baidu Tieba BattleBit thread documenting an anti-cheat kick workaround via netsh winsock reset and network reconfiguration.  
  <https://tieba.baidu.com/p/6811007937>
- `[forum-thread | zh-cn | low]` Baidu Tieba anti-cheat disable/bypass help thread.  
  <https://tieba.baidu.com/p/6171279649>
- `[forum-thread | zh-cn | low]` Baidu Tieba The Isle test-server anti-cheat announcement noting client-side 小蓝熊 AC bypassed in practice.  
  <https://tieba.baidu.com/p/8465863806>
- `[forum-thread | zh-cn | low]` Baidu Tieba thread about XignCode/xhunter kernel driver residue after uninstall, plus Wellbia removal tool link.  
  <https://tieba.baidu.com/p/5390889391>
- `[forum-thread | zh-cn | low]` Baidu Tieba PUBG 小蓝熊 integrity-check false positives from XBOX controller, Wacom, macro tools, 月影风灵.  
  <https://tieba.baidu.com/p/7874712612>
- `[forum-thread | zh-cn | low]` Baidu Tieba Naraka Bladepoint complaint that kernel isolation must be disabled to run the anti-cheat.  
  <https://tieba.baidu.com/p/8087785663>
- `[personal-blog | zh-cn | low]` Huorong deep-dive on Emotet anti-analysis (CFF obfuscation, API-hash) vs AV software.  
  <https://www.bilibili.com/opus/256616401792031130>
- `[personal-blog | zh-cn | low]` Sspai blog post covering Steam's mandatory disclosure of kernel-level anti-cheat software info fields.  
  <https://sspai.com/post/68071>
- `[news-article | zh-cn | low]` 17173 news article about EA dropping Apex Legends Linux support citing anti-cheat difficulties.  
  <https://news.17173.com/z/aedfh/content/02252022/145907935.shtml>
- `[news-article | zh-cn | low]` 17173 BF2042 zone news on DICE's active-play anti-cheat announcement citing Apex/Squadrons.  
  <https://news.17173.com/z/bf2042/content/11112021/202745544.shtml>
- `[news-article | zh-cn | low]` 17173 news piece on BF2042 EAC instant permanent cross-platform bans policy.  
  <https://news.17173.com/content/03132026/104127100.shtml>
- `[news-article | zh-cn | low]` Gamersky feature piece (page 2) on FPS cheat industry chain, likely the 2sec-17-shot SKS cheat article.  
  <https://www.gamersky.com/zl/201709/955285_2.shtml>
- `[forum-thread | zh-cn | low]` Steam Community discussion thread (Simplified Chinese locale) for Friday the 13th game, anti-cheat related.  
  <https://steamcommunity.com/app/438740/discussions/0/1621724915782779357/?l=schinese>
- `[vendor-site | en | adjacent]` Searchlight Cyber vendor blog indexing hacking forums (XSS/Exploit/BreachForums/Dread).  
  <https://www.slcyber.io/learn/hacking-forums>

#### Valve Anti-Cheat (VAC)  _(n=9)_

- `[researcher-blog | ru | medium]` Habr article on CoD Ricochet false-ban investigation tied to ReFS filesystem.  
  <https://habr.com/ru/articles/929782/>
- `[news-article | ru | medium]` Habr comments on CS2 checking AMD driver version for VAC, discussing PCIe DMA disguised as Wi-Fi.  
  <https://habr.com/ru/news/768708/comments/>
- `[personal-blog | ru | medium]` Pikabu commentary on VAC evasion economics and private CS:GO cheats costing $150-500/month.  
  <https://pikabu.ru/story/pochemu_ne_banyat_chiterov_v_csgo_5720520>
- `[question-answer-site | ru | medium]` Habr Q&A on bypassing VAC with VMProtect/Themida/Enigma protectors.  
  <https://qna.habr.com/q/623013>
- `[news-article | ru | medium]` Russian SecurityLab news on cheaters banning honest CS2 players via anti-cheat trap.  
  <https://www.securitylab.ru/news/578591.php>
- `[researcher-blog | zh-cn | medium]` FreeBuf CS:GO VAC anti-cheat reverse engineering article (no kernel driver, minimal anti-debug, API hooks).  
  <https://www.freebuf.com/articles/others-articles/234548.html>
- `[forum-thread | pl | low]` Polish cshacked.pl 2018 HWID ban discussion for CS:GO and VAC behavior.  
  <https://www.cshacked.pl/hwid-ban-csgo-t131522/>
- `[forum-thread | pl | low]` Polish cshacked.pl thread comparing VAC vs HWID/IP bans with phone number carryover note.  
  <https://www.cshacked.pl/vac-a-ban-na-hwid-ip-t179187/>
- `[forum-thread | th | low]` Thai Pantip discussion comparing Steam VAC with Origin's anti-cheat.  
  <https://pantip.com/topic/40605859>


### FORTNITE

#### Fortnite — Direct Reversing / Cheat Discussion  _(n=188)_

- `[news-article | cs | high]` Czech hrej.cz article on Epic's 2025 Fortnite lawsuit, lifetime bans and DDoS on streamers.  
  <https://hrej.cz/article/cheateri-ve-fortnite-celi-dozivotnimu-banu-a-zalobe-od-epic-games>
- `[news-article | cs | high]` Czech playzone.cz article on Epic's 2025 lawsuit against Sincey Cheats and Vanta Cheats makers.  
  <https://www.playzone.cz/clanky/226186-tak-se-nam-libi-tentokrat-je-epic-kdo-podava-zalobu-na-tvurce-cheatu-do-fortnite>
- `[news-article | cs | high]` Czech playzone.cz article on Fortnite tournament rules citing EAC ML detection, DMA hardware cheats and TPM/Secure Boot.  
  <https://www.playzone.cz/clanky/224998-nekonecny-boj-proti-cheaterum-pokracuje-fortnite-zavedl-nova-pravidla-pro-ucast-v>
- `[news-article | cs | high]` Czech playzone.cz article on Fortnite Galaxy Cup aimbot scandal and UE transition anti-cheat gap.  
  <https://www.playzone.cz/clanky/216512-skandal-ve-fortnite-galaxy-cupu-byl-odhalen-podvodnik-zrejme-nebyl-jediny>
- `[news-article | cs | high]` Czech playzone.cz 2026 article on Fortnite tournaments requiring kernel-level EAC, ML and mandatory PC security.  
  <https://www.playzone.cz/clanky/228520-epic-utahuje-srouby-turnaje-ve-fortnite-budou-nove-jen-pro-pc-s-aktivnim-zabezpecenim>
- `[news-article | cs | high]` Czech playzone.cz article on Epic's controversial Fortnite cheater amnesty wave giving second chances.  
  <https://www.playzone.cz/clanky/225646-epic-games-vypustilo-kontroverzni-vlnu-odpustku-spousta-podvodniku-dostala-druhou>
- `[retail-store | en | high]` Lunarcheats store page selling a Fortnite DMA cheat product.  
  <https://lunarcheats.gg/store/fortnite-dma-cheat>
- `[retail-store | en | high]` CrazyCapy store product page for a Direct Fortnite DMA cheat.  
  <https://crazycapystore.com/product/direct-fortnite-dma/>
- `[retail-store | en | high]` ProCheat vendor page for a Fortnite DMA cheat.  
  <https://procheat.pro/en/fortnite-cheats/fortnite-dma-cheat>
- `[retail-store | en | high]` Madchad store product page for the Blurred Fortnite DMA cheat.  
  <https://madchad.net/product/blurred-fortnite-dma/>
- `[vendor-docs | en | high]` Ivsofte vendor blog guide to Fortnite cheats.  
  <https://ivsofte.biz/en/blog/fortnite-cheats-guide/>
- `[forum-thread | en | high]` HackVsHack thread sharing a free Fortnite DMA external cheat with aimbot/ESP and makcu support.  
  <https://hackvshack.net/threads/fortnite-free-dma-external-cheat-aimbot-makcu-wallhack-esp-for-players-bots-and-loot.14456/>
- `[forum-thread | en | high]` ElitePvPers Fortnite thread discussing whether DMA cheating is still viable.  
  <https://www.elitepvpers.com/forum/fortnite/5316353-fortnite-dma-still-thing-2.html>
- `[forum-index | en | high]` ElitePvPers Fortnite subforum index page.  
  <https://www.elitepvpers.com/forum/fortnite/index2.html>
- `[retail-store | en | high]` ProofCore storefront page selling a Fortnite cheat.  
  <https://proofcore.io/products/fortnite-cheat>
- `[directory-index | en | high]` Cheater.ninja Fortnite category listing cheats and spoofers.  
  <https://cheater.ninja/fortnite>
- `[vendor-site | en | high]` GameModifier blog on 2026 undetected Fortnite aimbot/ESP/wallhack cheats.  
  <https://gamemodifier.com/blog/fortnite-cheats-undetected-aimbot-esp-wallhack-2026>
- `[news-article | en | high]` DailyGamingGuides article walking through Fortnite cheating options.  
  <https://dailygamingguides.com/articles/fortnite-cheat-guide/>
- `[retail-store | en | high]` ForgeCheats Fortnite game category storefront page.  
  <https://forgecheats.com/en/game/fortnite/>
- `[retail-store | en | high]` CheatsFortnite.com storefront homepage selling Fortnite cheats.  
  <https://cheatsfortnite.com/>
- `[github-repo | en | high]` External Fortnite cheat repo dated 2026.  
  <https://github.com/fencehelmsmandock/Fortnite-External-2026>
- `[github-repo | en | high]` Gentoo Linux setup notes for running Fortnite under EAC v2.  
  <https://github.com/firesand/Gentoo-EAC-v2-Fortnite>
- `[news-article | en | high]` The Register article on Fortnite Linux beta via EAC v2 (Dec 2026).  
  <https://www.theregister.com/os-platforms/2026/12/04/good-news-everyone-fortnite-on-linux-is-in-beta/5314701>
- `[news-article | en | high]` 9to5Linux coverage of Fortnite on Linux with EAC via Proton.  
  <https://9to5linux.com/epic-games-brings-fortnite-to-linux-with-easy-anti-cheat-via-proton>
- `[news-article | en | high]` Tom's Hardware article on Fortnite EAC v2 Linux launch excluding Steam Deck.  
  <https://www.tomshardware.com/video-games/pc-gaming/epic-games-brings-fortnite-to-linux-with-eac-v2-but-steam-deck-and-steam-machine-miss-out-the-ball-is-in-valves-court>
- `[news-article | en | high]` Finalboss guide on EAC Linux v2 requirements and Steam Deck status for Fortnite.  
  <https://finalboss.io/fortnite-on-linux-eac-linux-v2-requirements-and-steam-deck-status>
- `[news-article | en | high]` How-to guide for running Fortnite on Linux with EAC v2.  
  <https://talkwithtech.com/how-to-play-fortnite-on-linux/>
- `[retail-store | en | high]` ProCheat product page for Fortnite Covcheg ESP wallhack cheat.  
  <https://procheat.pro/en/fortnite-cheats/fortnite-covcheg-esp>
- `[retail-store | en | high]` Evicted.wtf product page for Fortnite AI aimbot cheat with HWID spoofer bundle.  
  <https://evicted.wtf/product-101-fortnite-cheat-evicted-ai-aimbot>
- `[news-article | en | high]` OMG Ubuntu news post announcing Fortnite Linux beta via Proton and EAC v2.  
  <https://www.omgubuntu.co.uk/2026/12/fortnite-for-linux-is-now-in-beta>
- `[news-article | en | high]` XDA Developers article on EAC Linux v2 launch enabling Fortnite via Proton, Steam Deck excluded.  
  <https://www.xda-developers.com/eac-linux-v2-is-finally-here-as-fortnite-becomes-playable-through-proton-but-not-steamos-yet/>
- `[news-article | en | high]` GamingOnLinux writeup on Fortnite Linux beta and SteamOS kexec limitation.  
  <https://www.gamingonlinux.com/2026/12/fortnite-arrives-on-linux-in-beta-but-not-for-steamos-yet/>
- `[news-article | en | high]` LinuxCompatible coverage of Fortnite Linux beta launch with EAC v2 kernel/userspace split.  
  <https://www.linuxcompatible.org/story/fortnite-on-linux-now-available-in-beta-via-proton-and-eac-v2>
- `[personal-blog | en | high]` LinuxStans how-to blog on Fortnite Linux beta and Steam Deck lockout.  
  <https://linuxstans.com/fortnite-linux-beta/>
- `[personal-blog | en | high]` UnixGaming technical explainer on EAC v2, distro matrix, and Steam Deck status.  
  <https://unixgaming.org/fortnite-eac-linux-v2-steam-deck-2026/>
- `[personal-blog | en | high]` Terapep blog guide on CachyOS linux-cachyos-eac signed kernel and eac-setup for Fortnite.  
  <https://www.terapep.com/blog/cachyos-eac-kernel-fortnite-linux-setup-guide-2026/>
- `[github-repo | en | high]` GitLab repo advertising a 2026 Fortnite cheat drop.  
  <https://gitlab.com/darkprojectss/fortnite-hack-2026>
- `[directory-index | en | high]` GitLab topic listing free Fortnite cheat projects.  
  <https://gitlab.com/explore/projects/topics/fortnite-free>
- `[github-repo | en | high]` GitHub repo publishing Fortnite external cheat source code.  
  <https://github.com/xetzzy/Fortnite-External-Source>
- `[github-repo | en | high]` GitHub repo for a Fortnite external cheat framework with custom kernel driver, page-table R/W, import obfuscation, and UE object parsing.  
  <https://github.com/d0do47/fortnite-external>
- `[wiki | en | high]` DeepWiki breakdown of gmh5225's IOCTL-driver plus DX9/ImGui Fortnite external cheat source.  
  <https://deepwiki.com/gmh5225/fortnite-external-cheat-source-code>
- `[news-article | en | high]` Notebookcheck 2025 news on Epic's lifetime Fortnite ban and mandatory YouTube apology video.  
  <https://www.notebookcheck.net/Epic-Games-cracks-down-hard-on-Fortnite-cheater-with-lifetime-ban-and-public-apology.963394.0.html>
- `[news-article | en | high]` TechRadar piece citing Rainway on malware-laced Fortnite cheats flooding the internet.  
  <https://www.techradar.com/news/players-cheating-in-fortnite-are-flooding-internet-with-malware>
- `[news-article | en | high]` Sportskeeda stat piece citing Surfshark data on 26.8M Fortnite cheat searches.  
  <https://sportskeeda.com/esports/fortnite-players-cheat-online-multiplayer-game-26-822-000-searches-hacks>
- `[researcher-blog | en | high]` Zadeyo 2026 writeup mapping Fortnite cheating communities across subreddits, Discords, vendor hubs, and EAC status bots.  
  <https://zadeyo.com/blog/fortnite-cheating-community-reddit-discord>
- `[forum-index | en | high]` MPGH Fortnite Hacks & Cheats subforum index.  
  <https://www.mpgh.net/forum/931-fortnite-hacks-cheats>
- `[forum-index | en | high]` Elitepvpers Fortnite subforum landing page for cheat buying/selling and discussion.  
  <https://elitepvpers.com/forum/fortnite>
- `[forum-index | en | high]` OwnedCore Fortnite subforum index covering HWID spoofer and cheat threads.  
  <https://www.ownedcore.com/forums/fps/fortnite/>
- `[retail-store | en | high]` Gumroad listing for a paid Fortnite cheat under 'eboyfriends', under-construction stub.  
  <https://eboyfriends.gumroad.com/l/fortnite>
- `[news-article | en | high]` Nov 2026 news article on Epic Games' crackdown on a Fortnite rare-token black market.  
  <https://games.gg/news/epic-games-initiates-fortnite-token-cheating-crackdown/>
- `[wiki | en | high]` Wikipedia article on Fortnite Ballistic, the EAC-protected tactical mode.  
  <https://en.wikipedia.org/wiki/Fortnite_Ballistic>
- `[news-article | es | high]` Spanish Mezha news that Fortnite is now playable on Linux.  
  <https://mezha.net/es/news/mezha-31c068734c1bb25dfe60c985_fortnite-ya-se-puede-jugar-en>
- `[news-article | es | high]` Spanish Notebookcheck article on Fortnite Linux beta excluding Steam Deck.  
  <https://notebookcheck.org/Ya-se-puede-jugar-a-Fortnite-en-Linux-en-fase-beta-pero-no-en-la-Steam-Deck.1465760.0.html>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite streamer thread 63 discussing cheat accusations, ghosting, and weak Epic AC in Asia.  
  <https://pug.5ch.net/test/read.cgi/famicom/1641785981/l50>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite streamer thread 83 with ongoing cheat and streaming discussion.  
  <https://pug.5ch.net/test/read.cgi/famicom/1697614528>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite competitive thread covering pro-player cheater histories and crossover bans from Siege/Apex/Valorant.  
  <https://pug.5ch.net/test/read.cgi/famicom/1717519753>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite streamer thread 62 with cheat accusations.  
  <https://pug.5ch.net/test/read.cgi/famicom/1639831104/>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite streamer thread 76 discussing May 2022 BAN wave aftermath.  
  <https://pug.5ch.net/test/read.cgi/famicom/1678028594/>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite streamer thread 77 continuing cheat/streaming discussion.  
  <https://pug.5ch.net/test/read.cgi/famicom/1681738813>
- `[forum-thread | ja | high]` Japanese 5ch Fortnite streamer thread covering a BAN wave period.  
  <https://pug.5ch.net/test/read.cgi/famicom/1652349727/>
- `[forum-thread | ja | high]` 5ch Fortnite streamer thread 62 discussing cheat accusations against Japanese streamers.  
  <https://pug.5ch.net/test/read.cgi/famicom/1636600646/>
- `[forum-thread | ja | high]` 5ch Fortnite streamer thread (likely #76/77) on May 2022 BAN wave aftermath and cheat disputes.  
  <https://pug.5ch.net/test/read.cgi/famicom/1739878197>
- `[forum-thread | ja | high]` 5ch Fortnite competitive thread 13 covering CRPS partner cheat scandal and Fre jr/Buckle bans.  
  <https://egg.5ch.net/test/read.cgi/game/1593339213/729-n>
- `[personal-blog | ja | high]` Hatena blog on Windows 11 KB5063060 24H2 patch fixing EAC/Fortnite kernel driver conflicts.  
  <https://gaba-fortnite.hatenablog.com/entry/2025/07/16/060215>
- `[personal-blog | ja | high]` Hatena blog Fortnite news post on EAC adding Windows on Arm / Snapdragon X support.  
  <https://gemekousa.hatenablog.com/entry/20250423/1745406000>
- `[news-article | ja | high]` Techno-Edge news: Epic developing EAC Linux v2 without kernel driver for Fortnite Linux pilot.  
  <https://www.techno-edge.net/article/2026/06/01/5130.html>
- `[wiki | ja | high]` Denfaminicogamer Fortnite strategy wiki page aggregating bug reports including EAC-not-working PC bug.  
  <https://wiki.denfaminicogamer.jp/fortnite/%E3%83%90%E3%82%B0%E5%A0%B1%E5%91%8A%E3%81%BE%E3%81%A8%E3%82%81>
- `[forum-thread | ko | high]` Clien Korean forum thread discussing real-time Fortnite cheat banwaves and detection.  
  <https://www.clien.net/service/board/park/13570121>
- `[forum-thread | ko | high]` Inven Korean webzine board thread on the Fortnite cheat ecosystem, EAC patterns and hacker fact-check.  
  <http://www.inven.co.kr/board/webzine/2097/842184>
- `[forum-thread | ko | high]` DCInside Fortnite Royale gallery mobile thread discussing Fortnite hackers and EAC.  
  <https://m.dcinside.com/board/fortniteroyale/52966>
- `[forum-thread | ko | high]` DCInside Fortnite Royale minor gallery thread about Fortnite cheat ecosystem and EAC.  
  <https://gall.dcinside.com/mgallery/board/view/?id=fortniteroyale&no=110669>
- `[news-article | ko | high]` Boannews Korean security news article on Fortnite cheat malware incidents.  
  <https://m.boannews.com/html/detail.html?idx=70999>
- `[news-article | ko | high]` Boannews Korean security news article reporting on Fortnite cheat malware.  
  <https://m.boannews.com/html/detail.html?idx=49514>
- `[news-article | ko | high]` Korean DigitalFocus article on Epic shipping Fortnite Linux beta via EAC v2/Proton with Secure Boot, no Steam Deck.  
  <https://www.digitalfocus.news/news/articleView.html?idxno=25835>
- `[news-article | ko | high]` Korean ZDNet article quoting Tim Sweeney on EAC kernel driver incompatibility with Steam Deck custom kernel.  
  <https://zdnet.co.kr/view/?no=20220208073300>
- `[github-repo | mixed | high]` Fortnite cheat project repository (nigusFN).  
  <https://github.com/YMY1666527646/nigusFN>
- `[forum-index | pl | high]` CSHacked.pl main Fortnite subforum for cheats, spoofers and bypasses.  
  <https://www.cshacked.pl/fortnite-f660/>
- `[forum-thread | pl | high]` Polish CSHacked thread listing Fortnite cheats with EAC/BE bypass state commentary.  
  <https://www.cshacked.pl/lista-cheat%C3%B3w-do-fortnite-i-inne-informacje-t167698/>
- `[forum-thread | pl | high]` Polish 2024 Fortnite cheating guide thread covering DMA, FTW firmware, and prices.  
  <https://www.cshacked.pl/poradnik-fortnite-jak-cheatowa%C4%87-t186693/>
- `[forum-thread | pl | high]` Polish CSHacked thread discussing Fortnite cheats.  
  <https://www.cshacked.pl/fornite-cheaty-t181449/>
- `[forum-index | pl | high]` CSHacked.pl Fortnite discussions subforum covering DMA firmware, spoofers and cheats.  
  <https://www.cshacked.pl/fortnite-dyskusje-problemy-f665/>
- `[forum-index | pl | high]` CSHacked.pl Fortnite guides subforum with how-to-cheat, unban and spoofer tutorials.  
  <https://www.cshacked.pl/fortnite-poradniki-f689/>
- `[forum-thread | pl | high]` 2025 cshacked.pl thread on Proofcore Fortnite cheat undetected status and DMA alternatives.  
  <https://www.cshacked.pl/cheat-fortnite-t188206>
- `[news-article | pt-br | high]` Brazilian Adrenaline news article on Fortnite arriving on Linux with new EAC version.  
  <https://www.adrenaline.com.br/games/fortnite-finalmente-chega-ao-linux-com-nova-versao-do-easy-anti-cheat/>
- `[news-article | pt-br | high]` Diolinux Brazilian news on Fortnite Linux beta via EAC.  
  <https://diolinux.com.br/noticias/fortnite-no-linux-beta.html>
- `[forum-thread | ru | high]` yougame.biz Russian forum thread on Fortnite cheats/spoofers with .sys driver reversal content.  
  <https://yougame.biz/threads/380831/>
- `[forum-thread | ru | high]` yougame.biz Russian forum thread on Fortnite cheats or spoofer driver reversal.  
  <https://yougame.biz/threads/399953/>
- `[forum-index | ru | high]` yougame.biz tag index for Fortnite cheats threads.  
  <https://yougame.biz/tags/chity-fortnajt/>
- `[forum-index | ru | high]` yougame.biz tag index aggregating Fortnite-tagged threads.  
  <https://yougame.biz/tags/fortnite/>
- `[forum-index | ru | high]` yougame.biz subforum 698 index — Fortnite cheats/spoofers section.  
  <https://yougame.biz/forums/698/>
- `[forum-thread | ru | high]` Zelenka/Lolz Russian forum thread in Fortnite cheats subforum.  
  <https://zelenka.guru/threads/2635523/>
- `[news-article | ru | high]` SecurityLab.ru Russian news coverage of EAC v2 Linux support for Fortnite.  
  <https://www.securitylab.ru/news/578866.php>
- `[news-article | ru | high]` AndreyEx Russian article on Fortnite becoming available on Linux via EAC v2.  
  <https://andreyex.ru/programmnoe-obespechenie/fortnite-nakonets-stala-dostupna-na-linux-blagodarya-novoj-versii-easy-anti-cheat-v2/>
- `[news-article | ru | high]` kknights.com Russian article on Bazzite Linux distro update enabling EAC v2 and Fortnite beta.  
  <https://kknights.com/posts/7045-bazzite-vypustila-srochnoe-obnovlenie-dlia-podderzhki-easy-anti-cheat-v2-i-beta-versii-fortnite-na-linux>
- `[news-article | ru | high]` PlayGround.ru Russian news on Fortnite reaching Linux beta with EAC v2 (some devices unsupported).  
  <https://www.playground.ru/fortnite/news/fortnite_nakonets_to_stala_dostupna_na_linux_v_beta_rezhime_no_nekotorye_ustrojstva_ostalis_za_bortom-1895901>
- `[news-article | ru | high]` Notebookcheck Russian article on Fortnite Linux beta via EAC v2, excluding Steam Deck.  
  <https://notebookcheck-ru.com/V-Fortnite-teper-mozhno-igrat-na-Linux-v-beta-versii-no-ne-na-Steam-Deck.1466174.0.html>
- `[news-article | ru | high]` linux.org.ru news post on Fortnite Linux support via EAC v2.  
  <https://www.linux.org.ru/news/games/18434431>
- `[news-article | ru | high]` Russian news article covering Fortnite Linux beta via EasyAntiCheat v2.  
  <https://kod.ru/fortnite-linux-eac-beta>
- `[news-article | ru | high]` Russian Hardwareluxx news article on Epic opening Fortnite to Linux via EAC v2.  
  <https://hardwareluxx.ru/news/software/spiele/61000-proryv-dlya-igr-pod-linux-epic-games-otkryla-dostup-k-fortnite-blagodarya-easy-anti-cheat-v2.html>
- `[forum-thread | ru | high]` cheat-master.ru thread on RING-1 private Fortnite cheat with spoofer.  
  <https://cheat-master.ru/forum/295-770895-1>
- `[forum-thread | ru | high]` cheat-master.ru thread on AHK aim / Fortnite cheat release.  
  <https://cheat-master.ru/forum/232-774867-1>
- `[forum-index | ru | high]` yougame Fortnite tag page aggregating Fortnite-specific cheat and dumping threads.  
  <https://yougame.biz/tags/fortnajt/>
- `[forum-thread | ru | high]` yougame Fortnite 14.60 Alea custom AC thread on KsDumper 17MB truncated dump problem.  
  <https://yougame.biz/threads/269613/>
- `[forum-index | ru | high]` Lolz.live Russian Fortnite subforum with Nov 2026 posts including a teleport cheat question.  
  <https://lolz.live/forums/1000/>
- `[forum-thread | ru | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-794428.  
  <https://cheat-master.ru/forum/20-794428-1>
- `[forum-thread | ru | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-783412.  
  <https://cheat-master.ru/forum/20-783412-1>
- `[forum-thread | ru | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-798130.  
  <http://cheat-master.ru/forum/20-798130-1>
- `[forum-thread | ru | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-789015.  
  <https://cheat-master.ru/forum/20-789015-1>
- `[forum-thread | ru | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-798185.  
  <https://cheat-master.ru/forum/20-798185-1>
- `[forum-thread | ru | high]` anonymcheats.ru article thread on removing EAC Fortnite HWID bans using TMAC v6 MAC spoofing.  
  <https://anonymcheats.ru/threads/snimayem-bany-po-zhelezu-eac-fortnite.732/>
- `[vendor-site | ru | high]` ProCheat Fortnite cheats vendor catalog page listing private Fortnite cheats from 239 rub.  
  <https://procheat.pro/chity-na-fortnite>
- `[news-aggregator | th | high]` Blognone Thai news topic hub aggregating Fortnite-related articles including EAC Linux coverage.  
  <https://www.blognone.com/topics/fortnite>
- `[vendor-site | tr | high]` ForgeCheats Turkish landing page for Fortnite Prime aimbot+ESP cheat at $10.  
  <https://forgecheats.com/tr/game/fortnite/prime/>
- `[vendor-site | tr | high]` ForgeCheats Turkish product page for IGNITE Fortnite cheat at $32 supporting v39+.  
  <https://forgecheats.com/tr/game/fortnite/ignite/>
- `[vendor-site | tr | high]` ForgeCheats Turkish product page for Vengeance Fortnite legit-style aimbot with SpeedHack.  
  <https://forgecheats.com/tr/game/fortnite/vengeance/>
- `[vendor-site | tr | high]` Turkish product page selling Fortnite ESP+aimbot at $35/mo or $150 lifetime.  
  <https://fortniteaimbot.com/tr/fortnite-esp-hack/>
- `[forum-index | tr | high]` TurkMMO fortnite-hile tag archive aggregating Fortnite cheat threads.  
  <https://forum.turkmmo.com/tags/fortnite-hile/>
- `[retail-store | tr | high]` Hera.gg Turkish vendor selling undetected Fortnite cheats with 3/7/30-day tiers.  
  <https://hera.gg/tr/fortnite-hile-satin-al/>
- `[personal-blog | tr | high]` Turkish blog describing Fortnite aimbot/wallhack hotkeys F1/F2/Home.  
  <https://trcep.com/fortnite-aimbot-wallhack-hilesi/>
- `[news-article | tr | high]` NeOldu Turkish article listing Fortnite cheats.  
  <https://www.neoldu.com.tr/fortnite-hileleri-43919h.htm>
- `[forum-thread | tr | high]` TurkMMO thread with Fortnite cheat sales listings for Arcane and Major providers.  
  <https://forum.turkmmo.com/konu/3872258-fortnite-hile-satin-al-buy-cheat/>
- `[forum-index | tr | high]` MemoryHackers fortnite-hile tag archive featuring Sapphire Fortnite aimbot discussions.  
  <https://memoryhackers.org/tags/fortnite-hile/>
- `[retail-store | tr | high]` VModz Turkish vendor Fortnite cheat purchase page.  
  <https://vmodz.net/fortnite-hile-satin-al/>
- `[forum-thread | zh-cn | high]` 52pojie 2018 thread on a historical Fortnite driver / kernel memory approach.  
  <https://www.52pojie.cn/thread-744482-1-1.html>
- `[directory-index | zh-cn | high]` Kaiyuanbang CN GitHub star tracker page for a 2026 Fortnite external cheat repo.  
  <https://kaiyuanbang.cn/zh-cn/repo/fencehelmsmandock-fortnite-external-2026.html>
- `[retail-store | zh-cn | high]` CheatGarden Chinese-language Fortnite cheat product listings.  
  <https://cheatgarden.com/zh/fortnite-cheats>
- `[personal-blog | zh-cn | high]` Zhihu blog covering FNCS Asian champion Sekosama DQ for teaming cheat with $15k prize revoked.  
  <https://zhuanlan.zhihu.com/p/2020072504723517711>
- `[question-answer-site | zh-cn | high]` Zhihu Q&A about Jarvis's perma-ban by Epic for aimbot usage in self-made Fortnite videos.  
  <https://www.zhihu.com/question/402056906>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite LEGO mode AFK XP farming method discussing gray-area automation vs anti-cheat.  
  <https://tieba.baidu.com/p/8958478518>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite thread on Tencent ACE anti-cheat (ACE-BASE.sys) conflict mentioning AC bypass cheats.  
  <https://tieba.baidu.com/p/9145683581>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite player discussion about cheater prevalence and anti-cheat effectiveness.  
  <https://tieba.baidu.com/p/8882553280>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite ban mechanics writeup covering ~35 CNY/wk cheats, 1-2mo delayed bans and BE/ACE cross-game guilt.  
  <https://tieba.baidu.com/p/8721860915>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite 10-year ban appeal thread mentioning wallhack, aimbot and headlock cheat types.  
  <https://tieba.baidu.com/p/7405432020>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite LEGO mode AFK farm technique.  
  <https://tieba.baidu.com/p/9004752103>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite fast AFK XP farming thread.  
  <https://tieba.baidu.com/p/8246352362>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite thread on manual EAC reinstall via EasyAntiCheat_EOS_Setup.exe install prod fn.  
  <https://tieba.baidu.com/p/8470557030>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite bar announcement that Fortnite OG (Chapter 1) returns next month.  
  <https://tieba.baidu.com/p/8416179820>
- `[forum-thread | zh-cn | high]` Baidu Tieba Fortnite bar backend-connect/firewall whitelist troubleshooting for the 'cannot connect to backend' error.  
  <https://tieba.baidu.com/p/10479784011>
- `[video | zh-cn | high]` Bilibili video sharing daily Fortnite cheats (aimbot/wallhack) with cheater IDs.  
  <https://www.bilibili.com/video/BV1KW411z7GQ/>
- `[video | zh-cn | high]` Bilibili 2018 clip of Fortnite CN-server unlimited-respawn cheat gameplay from first-person view.  
  <https://www.bilibili.com/video/BV1Kjtae8Ebq/>
- `[personal-blog | zh-cn | high]` Bilibili article commenting on Fortnite 'official cheats' such as Doctor Doom ability from 2024.  
  <https://www.bilibili.com/read/cv530013/>
- `[video | zh-cn | high]` Bilibili article on Fortnite CN-server approval, cheat handling and international popularity.  
  <https://www.bilibili.com/video/BV1oW411u7nw/>
- `[video | zh-cn | high]` Bilibili 2018 video infiltrating Fortnite cheater groups with reporting call-out.  
  <https://www.bilibili.com/video/BV1hr4y117vw/>
- `[video | zh-cn | high]` Bilibili Fortnite cheater exposure clip where a player gets killed twice by same cheater.  
  <https://www.bilibili.com/video/BV1qE411D7mu/>
- `[video | zh-cn | high]` Bilibili video on Fortnite 'physical cheat' using bad GPU rendering to see through objects.  
  <https://www.bilibili.com/video/BV1Gr4y1F7x6>
- `[personal-blog | zh-cn | high]` Bilibili opus comparing Fortnite and PUBG cheat environments.  
  <https://www.bilibili.com/opus/51122231221800412>
- `[video | zh-cn | high]` Bilibili video exposing aimbot/wallhack gameplay in Fortnite (堡垒之夜).  
  <https://www.bilibili.com/video/BV1cr4y1W7YD/>
- `[news-article | zh-cn | high]` Sohu news about Fortnite Linux testing with Steam Deck users excluded.  
  <https://www.sohu.com/a/1088033457_122598898>
- `[news-article | zh-cn | high]` NetEase news on Epic announcing Fortnite Linux support with EAC rebuilt using eBPF and Secure Boot.  
  <https://m.163.com/dy/article/D0L4H1J70526MV4D.html>
- `[news-article | zh-cn | high]` NetEase news on Fortnite Linux rollout requiring Secure Boot and TPM 2.0.  
  <https://www.163.com/dy/article/KEBKFNMB0526PKTM.html>
- `[news-article | zh-cn | high]` NetEase news on Epic permanently banning a Fortnite cheater and donating prize money to charity.  
  <https://www.163.com/dy/article/JUQOD4850552VAG6.html>
- `[news-article | zh-cn | high]` 17173 news piece on Epic announcing Fortnite Linux support with EAC v2 tested on Fedora/Ubuntu/Bazzite/CachyOS.  
  <https://news.17173.com/content/12032026/133116746.shtml>
- `[news-article | cs | medium]` Older Czech hrej.cz article on Epic coordinating Fortnite cheat bans.  
  <https://hrej.cz/article/epic-banuje-podvodniky-ve-fortnite>
- `[news-aggregator | cs | medium]` playzone.cz Fortnite anti-cheat tag aggregator page.  
  <https://www.playzone.cz/tagy/18269-fortnite-anti-cheat>
- `[news-article | cs | medium]` Czech playzone.cz article on Czech Fortnite scene cheating, TikTok-promoted cheats and Alkan report.  
  <https://www.playzone.cz/clanky/214294-i-na-ceske-scene-jsou-podvodnici-jako-doma-fortnite-komunita-se-bouri>
- `[news-article | cs | medium]` Czech playzone.cz 2022 article on Fortnite adding Byfron/Hyperion anti-cheat alongside EAC and BattlEye.  
  <https://www.playzone.cz/clanky/207790-posledni-aktualizace-byla-nejdulezitejsi-za-posledni-rok-epic-games-podvodnikum>
- `[news-article | cs | medium]` Czech root.cz article on Epic Games Launcher performance on Linux as prep for EAC v2 Fortnite support.  
  <https://www.root.cz/zpravicky/epic-games-launcher-bezi-v-linuxu-a-je-vyrazne-rychlejsi/>
- `[news-article | cs | medium]` Czech root.cz news on Epic's goal of supporting the widest set of Linux distros for Fortnite/EAC.  
  <https://www.root.cz/zpravicky/epic-games-chce-podporovat-co-nejvice-linuxovych-distribuci/>
- `[paste-dump | en | medium]` Scribd upload dumping Fortnite cheat/console commands content.  
  <https://www.scribd.com/document/801061532/Message>
- `[personal-blog | ja | medium]` Hatena blog Fortnite tag/index page with ALGS Apex hack and EAC-related posts.  
  <https://apicodes.hatenablog.com/entry/%E3%83%95%E3%82%A9%E3%83%BC%E3%83%88%E3%83%8A%E3%82%A4%E3%83%88>
- `[personal-blog | ja | medium]` Ameblo post on Fortnite launch crashes caused by EAC conflicts with AVs, MSI Afterburner, Razer, G Hub.  
  <https://ameblo.jp/achi-shanghai/entry-12767694001.html>
- `[personal-blog | ja | medium]` Note.com post on Fortnite PC launch/network-error troubleshooting around EAC error codes.  
  <https://note.com/space201/n/n7366a26ca40c>
- `[forum-thread | ko | medium]` Clien thread discussing hacker complaints driving Korean players off Fortnite.  
  <https://www.clien.net/service/board/park/12842138>
- `[forum-thread | ko | medium]` Clien thread comparing PUBG hack handling to Fortnite's retention.  
  <https://www.clien.net/service/board/park/12820206>
- `[forum-thread | tr | medium]` DonanimHaber main Fortnite thread with cheater sightings and long-range headshot discussion.  
  <https://forum.donanimhaber.com/fortnite-ana-konu--81577762-6>
- `[vendor-docs | tr | medium]` Turkish fortniteaimbot.com blog guide on Fortnite reboot plays strategy.  
  <https://fortniteaimbot.com/tr/blog/fortnite-reboot-plays-guide/>
- `[news-article | vi | medium]` GameK Vietnamese article on a Fortnite Fatal Fields underground bug abuse technique to kill opponents undetected.  
  <https://gamek.vn/fortnite-khong-phai-hack-cheat-day-chinh-la-bug-game-khien-ban-co-the-don-tho-va-tieu-diet-doi-thu-ma-khong-he-bi-phat-hien-20180115093518016.chn>
- `[news-article | zh-cn | medium]` Simplified Chinese news article on Fortnite coming to Linux with EAC, noting Steam Deck support.  
  <https://zh-hans.martincid.com/technology-zh-hans/%E3%80%8A%E5%A0%A1%E5%9E%92%E4%B9%8B%E5%A4%9C%E3%80%8B%E7%99%BB%E9%99%86linux%EF%BC%8Csteam-deck%E4%BB%8D%E8%A2%AB%E6%8E%92%E9%99%A4%E5%9C%A8%E5%A4%96>
- `[forum-thread | zh-cn | medium]` Baidu Tieba Fortnite STW stamina AFK farming question.  
  <https://tieba.baidu.com/p/8195185206>
- `[news-article | cs | low]` Czech hrej.cz Fortnite Chapter 1 nostalgia writeup.  
  <https://hrej.cz/article/pojd-hrat-fortnite-nestavi-se-tam>
- `[forum-thread | cs | low]` Czech reader comments on Epic's Linux distro support plans for Fortnite.  
  <https://www.root.cz/zpravicky/epic-games-chce-podporovat-co-nejvice-linuxovych-distribuci/nazory/>
- `[forum-thread | de | low]` Steam Community thread (Greek UI locale) with a German-language Fortnite discussion.  
  <https://steamcommunity.com/discussions/forum/24/2577696996230544771/?l=greek>
- `[misc | en | low]` Google Sites landing page pushing Fortnite aimbot/wallhack/ESP - malware-bait tier.  
  <https://mobile.sites.google.com/view/aimbot-hack/home/Fortnite-Hacks>
- `[misc | en | low]` Docker Hub image labelled Fortnite - scammy loader-style listing.  
  <https://hub.docker.com/r/jose23244/fortnite>
- `[forum-thread | es | low]` Steam Community thread (Greek UI locale) carrying a Spanish-language Fortnite video post.  
  <https://steamcommunity.com/discussions/forum/29/1483235412207151342/?l=greek>
- `[news-aggregator | ja | low]` Japanese Hatena bookmark entry for an Epic Games Japan SlideShare deck on Fortnite.  
  <https://b.hatena.ne.jp/entry/s/www.slideshare.net/EpicGamesJapan/fortnite-97791917>
- `[wiki | ja | low]` Japanese Hatena keyword hub page for UEFN (Unreal Editor for Fortnite).  
  <https://d.hatena.ne.jp/keyword/UEFN>
- `[wiki | ja | low]` Japanese Hatena keyword hub for Fortnite strategy guides.  
  <https://d.hatena.ne.jp/keyword/Fortnite%E6%94%BB%E7%95%A5>
- `[personal-blog | ja | low]` Japanese Ameblo personal blog post touching Fortnite/anti-cheat topic.  
  <https://ameblo.jp/koushi1983/entry-12375856310.html>
- `[news-article | ja | low]` ITmedia blog testing Arm Windows 11 gaming showing Fortnite blocked by EAC non-optimization on Arm.  
  <https://www.itmedia.co.jp/pcuser/articles/2608/18/news093_3.html>
- `[forum-thread | ko | low]` Clien Korean forum general Fortnite discussion thread.  
  <https://www.clien.net/service/board/park/12989233>
- `[forum-thread | ko | low]` Clien thread comparing Fortnite and PUBG design.  
  <https://www.clien.net/service/board/park/12457267>
- `[forum-thread | th | low]` Thai Pantip thread on using mouse/keyboard on PS4 Fortnite without PS Plus.  
  <https://pantip.com/topic/39712082>
- `[forum-thread | th | low]` Thai Pantip thread on topping up Fortnite via Turkey region on PC.  
  <https://pantip.com/topic/41411448/desktop>
- `[forum-thread | tr | low]` DonanimHaber Xbox Series S main thread touching on Fortnite controller aim-assist nerf.  
  <https://forum.donanimhaber.com/xbox-series-s-ana-konu-yeni-nesil-oyun-konsolu-diamond-elite-platinum-plus--141171527-1410>
- `[news-aggregator | vi | low]` GameK Vietnamese news tag hub aggregating Fortnite coverage.  
  <https://gamek.vn/fortnite.htm>
- `[news-aggregator | vi | low]` GameK Vietnamese news tag hub for Fortnite Battle Royale coverage.  
  <https://gamek.vn/fortnite-battle-royale.htm>
- `[news-article | vi | low]` Vietnamese GameK article on Ninja's darker side, tangent to FaZe Jarvis aimbot ban.  
  <https://gamek.vn/la-streamer-so-mot-the-gioi-nhung-ninja-cung-co-nhung-mang-toi-it-nguoi-biet-toi-nhu-the-nay-day-20200324201843375.chn>

#### Unreal Engine 4 / 5 Reverse Engineering  _(n=6)_

- `[forum-thread | ru | high]` yougame tutorial thread 'Writing an Unreal Engine 5 cheat part 1' noting KsDumper for EAC kernel-protected games.  
  <https://yougame.biz/threads/340743/>
- `[forum-thread | zh-cn | high]` Kanxue top-ranked 2026 tutorial on UE5 DX12 Present vtable hook with ImGui overlay demonstration.  
  <https://bbs.kanxue.com/thread-289663-1.htm>
- `[forum-thread | zh-cn | medium]` Kanxue thread on UE5 / VT / EPT / anti-cheat driver reversing (2026 wave).  
  <https://bbs.kanxue.com/thread-289769.htm>
- `[forum-thread | zh-cn | medium]` Kanxue thread on UE5 reverse engineering with anti-cheat context.  
  <https://bbs.kanxue.com/thread-291977.htm>
- `[forum-thread | zh-cn | medium]` Kanxue Chinese RE forum thread on UE5 / VT / EPT anti-cheat driver internals.  
  <https://bbs.kanxue.com/thread-291764-1.htm>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on SCUM UE4 EAC game SDK and anti-cheat patch via pubgsdk/SCUM-SDK.  
  <https://www.52pojie.cn/thread-1007880-1-1.html>

#### Offset Dumpers / SDK Generators  _(n=4)_

- `[forum-thread | en | high]` HackVsHack thread on an agentic remote offsets dumper for Fortnite via DMA.  
  <https://hackvshack.net/threads/agentic-offsets-dumper-for-game-fortnite-dma-poor-dma-reading-remote-offset-dumper.14460/>
- `[forum-index | ru | high]` yougame offsets tag page including Fortnite 14.60 Alea plus KsDumper partial-dump thread.  
  <https://yougame.biz/tags/offsety/>
- `[forum-index | ru | medium]` yougame.biz dump tag index for memory-dumping and anti-cheat dump-bypass threads.  
  <https://yougame.biz/tags/dump/>
- `[forum-thread | ru | medium]` Zelenka thread on dumping Stalcraft via Scylla + KsDumper on Win11 with driver AC bypass yielding partial results.  
  <https://zelenka.guru/threads/3314660/>

#### SDK Generators  _(n=10)_

- `[github-repo | en | high]` Fortnite-specific SDK dumper/generator fork of Dumper-7 pre-release testing branch.  
  <https://github.com/Ducki67/Cyanide/releases/tag/testing>
- `[github-repo | en | high]` x64 UE Dumper for UE 4.11-5.8 with Cheat Engine bridge and SDK/USMAP export.  
  <https://github.com/bbfox0703/UE5CEDumper>
- `[github-repo | en | high]` UE4/UE5 SDK generator supporting UE 4.20-5.3 including Fortnite shipping binary.  
  <https://github.com/McDaived/UE-Dumper>
- `[github-repo | en | high]` Fortnite-focused automatic UE SDK dumper via DLL injection targeting pre-4.25 builds.  
  <https://github.com/EZFNDEV/UEDumper>
- `[github-repo | en | high]` Injectable DLL SDK generator for UE4/UE5 games auto-discovering GObjects/GNames/ProcessEvent.  
  <https://github.com/TheGeogeo/DumperX>
- `[archive-mirror | en | high]` Release tracker mirror for UE5CEDumper v959 build.  
  <https://newreleases.io/project/github/bbfox0703/UE5CEDumper/release/v959>
- `[github-repo | en | high]` Release history page for bbfox0703 UE5CEDumper with frequent 2026 builds.  
  <https://github.com/bbfox0703/UE5CEDumper/releases>
- `[personal-blog | en | high]` Overview writeup of Encryqed/Dumper-7, the de facto UE4/UE5 SDK generator.  
  <https://hysenlabs.com/projects/encryqed-dumper-7>
- `[github-repo | en | high]` The most prominent UE4/UE5 SDK dumper, actively maintained injected DLL.  
  <https://github.com/Encryqed/Dumper-7>
- `[forum-thread | zh-cn | medium]` 52pojie post sharing SCUM UE4 EAC game SDK plus anti-cheat patches.  
  <https://www.52pojie.cn/thread-1948868-1-1.html>


### SPOOFING

#### HWID Spoofers  _(n=154)_

- `[github-repo | en | high]` GitHub repo named FortniteSpoofer, HWID spoofer targeting Fortnite/EAC, with French README.  
  <https://github.com/MAZlearner/FortniteSpoofer>
- `[github-file | en | high]` EACKernelReversal repo markdown titled EAC Complete Spoofing Guide covering HWID spoofing techniques.  
  <https://github.com/EntityRealm/EACKernelReversal/blob/main/EAC_Complete_Spoofing_Guide.md>
- `[wiki | en | high]` DeepWiki auto-generated docs for gmh5225's EAC/BattlEye HWID spoofer repo covering SMBIOS/disk/MAC spoofing.  
  <https://deepwiki.com/gmh5225/Hwid-Spoofer-EAC-BE>
- `[wiki | en | high]` DeepWiki overview of gmh5225/full-hwid-spoofer-v6 kernel-mode HWID spoofer source.  
  <https://deepwiki.com/gmh5225/full-hwid-spoofer-v6>
- `[github-repo | en | high]` djwayne/monotone-hwid-spoofer GitLab repo with kernel HWID spoofer source code.  
  <https://gitlab.com/djwayne/monotone-hwid-spoofer>
- `[forum-thread | en | high]` EP Fortnite subforum thread discussing HWID spoofers for Fortnite EAC bans.  
  <https://www.elitepvpers.com/forum/fortnite/5080215-hwid-spoofer-fortnite.html>
- `[forum-thread | en | high]` EP Fortnite thread requesting a temporary HWID spoofer recommendation.  
  <https://www.elitepvpers.com/forum/fortnite/5369981-suggest-temp-spoofer.html>
- `[retail-store | en | high]` TraceX HWID spoofer product page targeted at Fortnite.  
  <https://tracexhwidspoofer.com/game/fortnite>
- `[vendor-docs | en | high]` Tateware 2026 blog on best HWID spoofers for EAC-protected games.  
  <https://tateware.com/blog/best-hwid-spoofer-eac-games-2026>
- `[vendor-docs | en | high]` Tateware 2026 blog on best Fortnite HWID spoofers.  
  <https://tateware.com/blog/best-fortnite-spoofer-2026>
- `[vendor-site | en | high]` Tateware vendor blog post on 2026 Fortnite anti-cheat updates affecting HWID spoofers.  
  <https://tateware.com/blog/fortnite-anti-cheat-update-2026>
- `[vendor-site | en | high]` Hera.gg guide on using HWID spoofers for Fortnite EAC bans.  
  <https://hera.gg/hwid-spoofer-fortnite-guide/>
- `[vendor-site | en | high]` SaturnSpoofer product page for Fortnite HWID spoofer.  
  <https://saturnspoofer.com/games/fortnite-spoofer>
- `[vendor-site | en | high]` SaturnSpoofer product page targeting Easy Anti-Cheat HWID bans.  
  <https://saturnspoofer.com/anti-cheats/eac-hwid-spoofer>
- `[vendor-site | en | high]` SaturnSpoofer blog post on their Fortnite HWID spoofer.  
  <https://saturnspoofer.com/blog/fortnite-hwid-spoofer>
- `[news-article | en | high]` GamingForecast article promoting Null spoofer as Fortnite EAC-working spoofer.  
  <https://gamingforecast.co/null-spoofer-best-spoofer-of-fortnite-eac-working-2024/>
- `[directory-index | en | high]` Cheater.fun tag index listing Fortnite spoofer releases.  
  <https://cheater.fun/tags/fortnite%20spoofer/>
- `[news-article | en | high]` CheaterMad post releasing SMUV free Fortnite spoofer/cleaner (2021).  
  <https://cheatermad.com/fortnite-free-spoofer-smuv-cleaner-2021/>
- `[retail-store | en | high]` EShubCheats product page for a temporary Fortnite HWID spoofer.  
  <https://eshubcheats.com/hacks/product/473-fortnite-spoofer-temporary/>
- `[github-repo | en | high]` HWID spoofer repo targeting Fortnite hardware bans.  
  <https://github.com/niceguy7718/fortnite-spoofer>
- `[github-repo | en | high]` GitHub repo ThecaioX/FortniteSpoofer: HWID/serial/MAC randomizer targeting Fortnite and Valorant bans.  
  <https://github.com/ThecaioX/FortniteSpoofer>
- `[retail-store | en | high]` ForgeCheats permanent HWID spoofer page advertising Fortnite tournament kick fix and EAC/BE bypass.  
  <https://forgecheats.com/en/game/hwid-spoofer/permanent/>
- `[github-repo | en | high]` GitHub HWID cycler for Win10/11 claiming Fortnite hardware-ban bypass.  
  <https://github.com/AM-md/FortniteSpoofer>
- `[vendor-site | en | high]` Sync.top HWID spoofer vendor homepage targeting EAC/BE-protected games.  
  <https://sync.top/>
- `[vendor-site | en | high]` ivsofte HWID spoofer vendor listing Fortnite among supported EAC/BE games.  
  <https://ivsofte.biz/en/games/spoofer/>
- `[forum-thread | en | high]` Elitepvpers Fortnite thread discussing combined cheat plus HWID spoofer vendors.  
  <https://www.elitepvpers.com/forum/fortnite/5325993-cheat-spoofer.html>
- `[forum-thread | en | high]` Elitepvpers Fortnite-trading thread for spoofer and cheat bundle sales.  
  <https://www.elitepvpers.com/forum/fortnite-trading/4566271-spoofer-cheat.html>
- `[vendor-site | en | high]` TracexHWIDspoofer vendor explainer on EAC HWID ban mechanics across games in 2026.  
  <https://tracexhwidspoofer.com/anti-cheat/easyanticheat>
- `[retail-store | en | high]` Sellpass storefront for 'Dread' commercial HWID spoofer covering EAC, BattlEye, Vanguard, Ricochet, FiveM.  
  <https://dreadfn.sellpass.io/products/Dread-Temp-Spoofer>
- `[vendor-site | ko | high]` Korean OPMCRO product page for kernel-level HWID spoofer covering EAC Fortnite/Apex/CoD/Rust hardbans.  
  <https://opmcro.com/spoofer/>
- `[vendor-site | ko | high]` Tophel KR vendor site selling HWID spoofer for Vanguard/BattlEye/EAC permanent hardban unban.  
  <https://tophel.xyz/>
- `[forum-thread | pl | high]` Polish CSHacked thread seeking lifetime HWID spoofer for Fortnite.  
  <https://www.cshacked.pl/szukam-lifetime-hwid-spoofera-do-fortnite-t179090/>
- `[forum-thread | pl | high]` Polish cshacked.pl thread with user tutorial on removing HWID bans in BattlEye and EAC-protected games based on personal experience.  
  <https://www.cshacked.pl/jak-zdj%C4%85c-hwid-bana-w-grach-z-be-oraz-eac-moje-w%C5%82asne-do%C5%9Bwiadczenie-t184061/>
- `[forum-thread | pl | high]` Polish cshacked.pl Fortnite HWID ban thread discussing disk swap, format, router reset.  
  <https://www.cshacked.pl/hwid-ban-t183756/>
- `[forum-thread | pl | high]` Polish cshacked.pl Fortnite HWID ban thread covering hardware replacement theories.  
  <https://www.cshacked.pl/hwid-ban-t183156/>
- `[forum-thread | pl | high]` Polish cshacked.pl older Fortnite HWID ban discussion thread.  
  <https://www.cshacked.pl/hwid-ban-t125533/>
- `[forum-index | ru | high]` yougame.biz tag index aggregating threads tagged Fortnite spoofer (HWID bypass).  
  <https://yougame.biz/tags/spoofer-fortnite/>
- `[forum-thread | ru | high]` anonymcheats.ru Russian thread sharing a free HWID spoofer for various games.  
  <https://anonymcheats.ru/threads/besplatnyi-spufer-dlya-raznykh-igr.3/>
- `[retail-store | ru | high]` wizecheats.ru commercial HWID spoofer product page.  
  <https://wizecheats.ru/spoofer-hwid>
- `[forum-thread | ru | high]` yougame.biz vendor thread for Xernel kernel HWID spoofer from $6 supporting EAC/BattlEye/Ricochet/VAC on Fortnite/Rust/EFT/Apex.  
  <https://yougame.biz/threads/393562/>
- `[forum-index | ru | high]` yougame.biz spoofer-eac tag index listing EAC-targeted HWID spoofer threads.  
  <https://yougame.biz/tags/spoofer-eac/>
- `[forum-index | ru | high]` yougame.biz subforum 1292 — HWID spoofer section covering EAC/BE/Ricochet kernel spoofers.  
  <https://yougame.biz/forums/1292/>
- `[forum-thread | ru | high]` BHF thread on bypassing EAC Steam hardware ban persistence after format/reinstall.  
  <https://bhf.io/threads/445111/>
- `[forum-thread | ru | high]` BHF Russian thread on persisting EAC hardware ban after format/reinstall on Steam.  
  <https://bhf.io/threads/478026/>
- `[researcher-blog | ru | high]` Evicted RU article explaining Fortnite HWID ban duration and spoofer usage.  
  <https://evicted.wtf/ru/page-53-ban-po-zhelezu-v-fortnite>
- `[researcher-blog | ru | high]` ForgeCheats RU blog on Fortnite Epic account vs HWID bans and when a spoofer is needed.  
  <https://forgecheats.com/ru/blog/epic-akkaunt-hwid-ban-fortnite/>
- `[retail-store | ru | high]` ForgeCheats product page for UBGG permanent HWID spoofer covering EAC/BE/VGK/Ricochet/ACE/Faceit.  
  <https://forgecheats.com/ru/game/hwid-spoofer/ubgg/>
- `[retail-store | ru | high]` ForgeCheats product page for Tetracyclyne USB-booted EAC/BattlEye spoofer.  
  <https://forgecheats.com/ru/game/hwid-spoofer/tetracyclyne-eac-be-spoofer/>
- `[vendor-docs | tr | high]` ForgeCheats Turkish blog on HWID spoofer errors including RAID0 and van152 Fortnite tournament client fixes.  
  <https://forgecheats.com/tr/blog/oshibki-spufinga-zheleza/>
- `[forum-thread | zh-cn | high]` ijingyi bounty question — hardware ban by EAC, requesting HWID-spoof help across NIC/mobo/HDD/GPU.  
  <https://bbs.ijingyi.com/thread-14876165-1-1.html>
- `[personal-blog | zh-cn | high]` CSDN blog deep-dive on EASY-HWID-SPOOFER kernel-level disk/SMBIOS/NIC/GPU HWID spoofer.  
  <https://blog.csdn.net/gitblog_00295/article/details/159792028>
- `[personal-blog | zh-cn | high]` CSDN blog revealing a kernel-mode HWID spoofer using disk/SMBIOS modification plus socket IPC.  
  <https://blog.csdn.net/gitblog_01070/article/details/161363954>
- `[personal-blog | zh-cn | high]` CSDN guide to a Windows hardware-info modification tool using dispatch and physmem methods.  
  <https://blog.csdn.net/gitblog_00540/article/details/162007840>
- `[personal-blog | zh-cn | high]` CSDN usage guide for EASY-HWID-SPOOFER hardware fingerprint masking.  
  <https://blog.csdn.net/gitblog_00889/article/details/155220467>
- `[personal-blog | zh-cn | high]` CSDN ultimate guide to EASY-HWID-SPOOFER covering GUI and driver layer.  
  <https://blog.csdn.net/gitblog_00601/article/details/160081840>
- `[personal-blog | zh-cn | high]` CSDN deep-dive on EASY-HWID-SPOOFER open-source project use cases and architecture.  
  <https://blog.csdn.net/gitblog_01141/article/details/159945367>
- `[wiki | en | medium]` DeepWiki page for skotschia/hwid_spoofer user-mode HWID spoofing utility.  
  <https://deepwiki.com/skotschia/hwid_spoofer>
- `[directory-index | en | medium]` GitLab topic index of Valorant HWID spoofer projects (Vanguard-targeted).  
  <https://gitlab.com/explore/projects/topics/valorant-hwid-spoofer>
- `[directory-index | en | medium]` GitLab topic index of DayZ-targeted HWID spoofer projects (BattlEye).  
  <https://gitlab.com/explore/projects/topics/dayz-hwid-spoofer>
- `[directory-index | en | medium]` GitLab topic index of Warzone/Ricochet-targeted HWID spoofer projects.  
  <https://gitlab.com/explore/projects/topics/warzone-spoofer>
- `[vendor-docs | en | medium]` CreedV2 blog on 2026 HWID spoofer technical mechanics and identity virtualization.  
  <https://www.creedv2.com/blog/hwid-spoofers-in-2026-technical-mechanics-identity-virtualization>
- `[vendor-docs | en | medium]` CreedV2 blog comparing permanent vs temporary HWID spoofers in 2026.  
  <https://creedv2.com/blog/permanent-vs-temporary-hwid-spoofer-choosing-your-solution-in-2026>
- `[vendor-docs | en | medium]` TraceX blog comparing permanent vs temporary HWID spoofers.  
  <https://tracexhwidspoofer.com/blog/permanent-vs-temporary-spoofer>
- `[vendor-docs | en | medium]` TraceX blog comparing HWID spoofer vs clean Windows install.  
  <https://tracexhwidspoofer.com/blog/hwid-spoofer-vs-clean-install>
- `[vendor-docs | en | medium]` DivineDigital 2026 guide ranking best HWID spoofers.  
  <https://divinedigital.cc/blogs/guides/best-hwid-spoofers-in-2026-a-complete-guide>
- `[vendor-docs | en | medium]` Tateware blog comparing permanent vs temporary HWID spoofers.  
  <https://tateware.com/blog/permanent-vs-temporary-hwid-spoofer>
- `[vendor-site | en | medium]` CheatStore blog comparing permanent vs temporary HWID spoofers for 2026.  
  <https://cheatstore.net/blog/permanent-vs-temporary-hwid-spoofer-best-choice-2026>
- `[vendor-site | en | medium]` ZhexCheats explainer on how HWID spoofers work.  
  <https://zhexcheats.com/en/blog/game-hacking-guides/hwid-spoofer-explained>
- `[vendor-site | en | medium]` ChamsCheats introductory blog on HWID spoofers.  
  <https://chamscheats.com/blogs/what-is-an-hwid-spoofer>
- `[vendor-site | en | medium]` SkyCheats HWID spoofer/changer/cleaner product listing.  
  <https://www.skycheats.com/hwid-spoofer-changer-cleaner/>
- `[personal-blog | en | medium]` Ambani.dev developer page about a HWID spoofer project.  
  <https://ambani.dev/spoofer>
- `[directory-index | en | medium]` CheaterMad bypass category index listing spoofer and anti-cheat bypass releases.  
  <https://cheatermad.com/bypass/>
- `[directory-index | en | medium]` GitLab topic explorer listing projects tagged cs2-hwid-spoofer.  
  <https://gitlab.com/explore/projects/topics/cs2-hwid-spoofer>
- `[github-repo | en | medium]` GitLab repo blackstars/monotone-hwid-spoofer, a custom HWID spoofer for bypassing hardware/IP bans.  
  <https://gitlab.com/blackstars/monotone-hwid-spoofer>
- `[retail-store | en | medium]` ProCheat EN vendor catalog selling HWID spoofers to beat hardware bans.  
  <https://procheat.pro/en/hwid-spoofer>
- `[retail-store | en | medium]` ProCheat Rust permanent HWID spoofer product page targeting EAC fingerprint reset.  
  <https://procheat.pro/en/rust-cheats/rust-spoofer-permanent>
- `[retail-store | en | medium]` Evicted EN guide on checking HWID bans for Rust, Valorant, COD and Tarkov.  
  <https://evicted.wtf/page-36-how-to-check-hwid-ban>
- `[retail-store | en | medium]` Evicted.wtf product page for a private HWID spoofer.  
  <https://evicted.wtf/product-7-spoofer>
- `[retail-store | en | medium]` Evicted.fun product page for a HWID spoofer, sister site to evicted.wtf.  
  <https://evicted.fun/product-24-spoofer>
- `[retail-store | en | medium]` Evicted.fun product page for a Fortnite/Rust HWID spoofer.  
  <https://evicted.fun/product-7-spoofer>
- `[retail-store | en | medium]` ForgeCheats seed-based 1-click 'Reported' HWID spoofer product page.  
  <https://forgecheats.com/en/game/hwid-spoofer/reported/>
- `[retail-store | en | medium]` ForgeCheats EN HWID spoofer category landing page listing spoofer variants.  
  <https://forgecheats.com/en/game/hwid-spoofer/>
- `[vendor-site | en | medium]` ForgeCheats blog post on when HWID spoofers fail against Vanguard and Ricochet in 2026.  
  <https://forgecheats.com/en/blog/kogda-spufer-ne-pomogaet/>
- `[vendor-site | en | medium]` WizeCheats Kron permanent spoofer product page covering EAC/BE/ACE/VGK/FACEIT.  
  <https://wizecheats.ru/en/spoofer-hwid/kron>
- `[vendor-site | en | medium]` WizeCheats Escape From Tarkov Kron spoofer product page.  
  <https://wizecheats.ru/en/chity-escape-from-tarkov/eft-spoofer-kron>
- `[vendor-site | en | medium]` WizeCheats Delta Force Kron spoofer product page.  
  <https://wizecheats.ru/en/chity-delta-force/delta-force-spoofer>
- `[vendor-site | en | medium]` LunarCheats permanent HWID unban spoofer product page.  
  <https://lunarcheats.gg/store/hwid-spoofers/permanent-spoofer>
- `[vendor-site | en | medium]` CamelotCheats permanent HWID spoofer product page.  
  <https://camelotcheats.com/hwid-spoofer/permanent/>
- `[vendor-site | en | medium]` CheatStore HWID spoofer catalog covering permanent, temporary, and TPM variants.  
  <https://cheatstore.net/hwid-spoofer>
- `[vendor-site | en | medium]` PrivateCheatz HWID spoofer catalog page.  
  <https://www.privatecheatz.com/hwid-spoofer/>
- `[vendor-site | en | medium]` OwnHacks permanent HWID spoofer product page priced around $22.  
  <https://ownhacks.com/hwid-spoofer/permanent-spoofer>
- `[vendor-site | en | medium]` SourceForge project page for TraceX HWID spoofer targeting Valorant/Apex/Warzone/Fortnite with trace cleaner.  
  <https://sourceforge.net/projects/hardware-hwid-id-spoofer/>
- `[vendor-site | en | medium]` Safecon affiliate-style 2026 HWID spoofer download guide.  
  <https://safecontechnology.com/hwid-spoofer/>
- `[forum-thread | en | medium]` elitepvpers Dec 2026 thread about HWID ban wave, Revo detection, and CookieBunker/Oxine perm spoofer recommendations.  
  <https://elitepvpers.com/forum/rob-run/5392389-any-spoofer.html>
- `[forum-thread | en | medium]` Dec 2026 elitepvpers Rob Run thread selling Arcane external cheat bundled with temp HWID spoofer.  
  <https://www.elitepvpers.com/forum/rob-run/5392403-safe-cheat-spoofer.html>
- `[directory-index | en | medium]` GitLab topic index listing FiveM ban-bypass projects.  
  <https://gitlab.com/explore/projects/topics/fivem-bypass-ban>
- `[directory-index | en | medium]` GitLab topic index listing FiveM HWID-spoofer projects.  
  <https://gitlab.com/explore/projects/topics/fivem-spoofer>
- `[vendor-site | ko | medium]` Korean OPMCRO vendor homepage selling HWID spoofers, PUBG no-recoil macros, and hardban removal for Vanguard/EAC/BattlEye.  
  <https://opmcro.com/>
- `[vendor-site | ko | medium]` Korean OPMCRO product page for Valorant VAN 5/VAL 152 Vanguard hardware-ban spoofer at 20,000 KRW.  
  <https://opmcro.com/valorant-hardban/>
- `[forum-thread | pl | medium]` Polish cshacked.pl Valorant HWID ban thread covering 120-day ban length and motherboard swap advice.  
  <https://www.cshacked.pl/ban-na-hwid-t182094/>
- `[forum-thread | pl | medium]` Polish cshacked.pl Valorant HWID ban removal guide using machine.cfg delete and Pinkmare's tool.  
  <https://www.cshacked.pl/jak-omin%C4%85%C4%87-hwid-bana-w-valorant-t177079/>
- `[forum-index | ru | medium]` anonymcheats.ru Russian cheat/spoofer forum index.  
  <https://anonymcheats.ru/>
- `[forum-index | ru | medium]` yougame.biz spoofer tag index (page 2) listing HWID spoofer threads including kernel-driver insta-ban discussion.  
  <https://yougame.biz/tags/spufer/page-2>
- `[forum-index | ru | medium]` YouGame.biz tag index aggregating spoofer threads including kernel HWID spoofers targeting EAC/BE/Ricochet/VAC.  
  <https://yougame.biz/tags/spoofer/>
- `[forum-thread | ru | medium]` YouGame.biz Russian thread in the free spoofer subforum discussing carbonspoofer.lol, ubgg mureh driver leak, and KiTPM Kiwataka.  
  <https://yougame.biz/threads/373520/>
- `[forum-thread | ru | medium]` YouGame.biz Russian thread on spoofer tooling for EAC-protected games.  
  <https://yougame.biz/threads/378376/>
- `[forum-thread | ru | medium]` YouGame.biz Russian thread discussing a kernel HWID spoofer targeting ACE/EAC/BE for Arena Breakout, Rust and Fortnite.  
  <https://yougame.biz/threads/373713/>
- `[forum-thread | ru | medium]` YouGame.biz vendor listing for Xernel private kernel spoofer covering EAC, BE, Valve and Ricochet.  
  <https://yougame.biz/threads/376721/>
- `[forum-index | ru | medium]` YouGame.biz HWID tag index aggregating Ultimate Spoofer, FiveM MatrixSpoofer, kernel MAC and MW2 IW4x spoofer threads.  
  <https://yougame.biz/tags/hwid/>
- `[forum-thread | ru | medium]` YouGame.biz thread sharing a free HWID spoofer for Warzone 2 (Intel only) via external download.  
  <https://yougame.biz/threads/340451/>
- `[forum-thread | ru | medium]` YouGame.biz thread releasing a Python Valorant cheat source combining Triggerbot, Instalock and HWID spoofer with GUI.  
  <https://yougame.biz/threads/338980/>
- `[forum-thread | ru | medium]` YouGame.biz free spoofer thread referencing GitHub sr2echa/Monotone-HWID-Spoofer for War Thunder and Rust.  
  <https://yougame.biz/threads/120424/>
- `[forum-thread | ru | medium]` YouGame.biz thread sharing stripped UNIHwid source (github.com/HEJlbCOH/UNIHwid) requiring KDMapper and WDK.  
  <https://yougame.biz/threads/333121/>
- `[forum-thread | ru | medium]` YouGame.biz thread on a free PyLingual-decompiled Python HWID/GUID spoofer using winreg and pystyle.  
  <https://yougame.biz/threads/328804/>
- `[forum-thread | ru | medium]` Cheat-Master.ru thread offering a standalone HWID spoofer for BattlEye/EAC games.  
  <https://cheat-master.ru/forum/50-720001-1>
- `[forum-thread | ru | medium]` Cheat-Master.ru HackLab HWID spoofer thread spoofing SSD/HDD/BIOS/mobo/GPU/net until reboot.  
  <https://cheat-master.ru/forum/232-762804-1>
- `[forum-index | ru | medium]` Russian anonymcheats.ru spoofers subforum landing page listing free and paid HWID spoofers.  
  <https://anonymcheats.ru/forums/spufery.30/>
- `[forum-thread | ru | medium]` Russian anonymcheats.ru request thread for an EAC/BattlEye spoofer with user download links.  
  <https://anonymcheats.ru/threads/eac-be-spufer.2320/>
- `[forum-thread | ru | medium]` Paid Phoenix Spoofer listing on anonymcheats.ru targeting Apex/PUBG/Rust/R6S with BE+EAC support.  
  <https://anonymcheats.ru/threads/kupit-spufer-apex-pubg-rust-r6s-battle-eye-i-eac-spoofer.1506/>
- `[forum-thread | ru | medium]` 2025 Russian spoofer guide on anonymcheats.ru for Rust (EAC) with pricing details.  
  <https://anonymcheats.ru/threads/spufer-dlya-igry-rust.17608/>
- `[forum-thread | ru | medium]` anonymcheats.ru Q&A thread on availability of a working Escape From Tarkov BattlEye spoofer.  
  <https://anonymcheats.ru/threads/yest-li-rabochii-spufer-dlya-escape-from-tarkov.573/>
- `[researcher-blog | ru | medium]` Evicted RU guide on checking HWID bans in EFT, Fortnite and Valorant.  
  <https://evicted.wtf/ru/page-106-kak-proverit-ban-po-zhelezu>
- `[question-answer-site | ru | medium]` Habr Q&A on .NET cheat HWID cracking by emulating license server via hosts/localhost.  
  <https://qna.habr.com/q/376256>
- `[question-answer-site | ru | medium]` Habr Q&A on HWID ban bypass options including spoof, PC rename, Tor, and router tricks.  
  <https://qna.habr.com/q/512765>
- `[researcher-blog | ru | medium]` Habr article comment thread discussing kernel-mode HWID fetch and bypass techniques.  
  <https://habr.com/en/articles/123908/comments>
- `[personal-blog | tr | medium]` Turkish blog guide explaining what an HWID spoofer is and how permanent spoofers work.  
  <https://bulkscript.com/blog/hwid-spoofer-nedir-kalici-spoofer-rehberi>
- `[retail-store | tr | medium]` Turkish HWID spoofer vendor for Valorant/Apex/Fortnite.  
  <https://hwidspoofer.com.tr/>
- `[retail-store | tr | medium]` WoxCheats Silver-tier HWID spoofer product page priced around 800-950 TL monthly.  
  <https://www.woxcheats.com/hwidspoofer2.html>
- `[retail-store | tr | medium]` hwid.com.tr product page selling HWID spoofer that virtualizes hardware identifiers for 1099-1999 TL.  
  <https://hwid.com.tr/urun/hwid-spoofer/>
- `[forum-thread | tr | medium]` MemoryHackers thread where users report HWID spoofer failures on Valorant/Fortnite.  
  <https://memoryhackers.org/konular/hwid-spoofer-nasil-kullanilir.293634/>
- `[forum-index | tr | medium]` Turkish RealityCheats forum spoofer tag index covering HWID spoofers for Valorant/Vanguard/EAC/BattlEye.  
  <https://realitycheats.com/tags/spoofer/>
- `[forum-thread | vi | medium]` Voz Vietnamese thread on Valorant/Vanguard HWID ban recovery, replies recommending PhantomSpoofer for Vanguard/EAC/BE/Ricochet.  
  <https://voz.vn/t/may-nha-bi-ban-hwid-thi-can-thay-linh-kien-gi-a.995725/>
- `[forum-thread | zh-cn | medium]` Kanxue reverse engineering of ClipSp.sys writing HDD model and serial, relevant to HWID spoofers.  
  <https://bbs.kanxue.com/thread-217356.htm>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on an HWID spoofer targeting EAC/BE/TP bans, modifying HDD serial and physical MAC.  
  <https://www.52pojie.cn/thread-806825-1-1.html>
- `[personal-blog | zh-cn | medium]` CSDN blog on mobile soft-mod spoofing of IMEI/MEID/SN/MAC versus hard-mod for device-ID registration risk evasion.  
  <https://blog.csdn.net/weixin_35064596/article/details/112990504>
- `[personal-blog | zh-cn | medium]` CSDN blog on Xposed/Magisk plus 008/iGrimace/Device Faker API hooks returning fake device IDs against trusted-ID detectors.  
  <https://blog.csdn.net/weixin_39549899/article/details/111528337>
- `[personal-blog | zh-cn | medium]` CSDN blog writeup on HWID-activation tool status after some paths were patched.  
  <https://blog.csdn.net/gitblog_00747/article/details/141006901>
- `[personal-blog | zh-cn | medium]` CSDN blog surveying complete Windows HWID modification solutions.  
  <https://blog.csdn.net/zzy1448331580/article/details/105952048>
- `[retail-store | en | low]` Evicted article on Rob Run HWID bans claiming 200k+ bans, bundle covers Fortnite.  
  <https://evicted.wtf/page-89-does-rob-run-hwid-ban>
- `[wiki | en | low]` Wikipedia article on spoofing attacks (IP/MAC/etc.), general background.  
  <https://en.wikipedia.org/wiki/Spoofing_attack>
- `[vendor-site | ko | low]` Secondary KR hardban-related informational page from a macro/spoofer vendor site (punycode domain).  
  <https://www.xn--dl5bw2md5f.net/information/undefined-4>
- `[forum-thread | pl | low]` Polish cshacked.pl thread confirming FiveM HWID ban auto-lifts after 14 days.  
  <https://www.cshacked.pl/fivem-czy-to-jest-hwid-ban-t163905/>
- `[forum-index | pl | low]` Polish cshacked.pl user figo283 profile posts listing, covering HWID bans and cheat topics.  
  <https://www.cshacked.pl/figo283-m82180/zawartosc/?type=forums_topic_post>
- `[forum-thread | pl | low]` Polish cshacked.pl Unturned HWID ban thread noting disk-based ban reapplies on drive reconnect.  
  <https://www.cshacked.pl/unturned-czy-ban-jest-na-hwid-t176420/>
- `[vendor-site | ru | low]` ProCheat vendor product page for an Arena Breakout HWID spoofer.  
  <https://procheat.pro/product/spoofer-arena-brekout>
- `[podcast | tr | low]` Turkish Spotify podcast episode explaining HWID bans and spoofers in 2026.  
  <https://open.spotify.com/episode/6jWIegdZn5A6Fn7aRu3OSZ>
- `[directory-index | en | adjacent]` GitLab topic index listing public projects tagged HWID (spoofers and related tooling).  
  <https://gitlab.com/explore/projects/topics/HWID>
- `[directory-index | en | adjacent]` GitLab topic index listing general spoofer projects.  
  <https://gitlab.com/explore/projects/topics/spoofer>
- `[github-repo | en | adjacent]` GitHub discussion spam thread in Metaplex repo advertising 'Sync' Fortnite HWID spoofer vs EAC.  
  <https://github.com/metaplex-foundation/metaplex/discussions/4903>
- `[personal-blog | zh-cn | adjacent]` Zhihu blog on Microsoft blocking Windows digital activation HWID submission via legacy-upgrade channel.  
  <https://zhuanlan.zhihu.com/p/1974916977001784027>
- `[personal-blog | zh-cn | adjacent]` Zhihu blog explaining HWID activation tools exploiting Win7/8 to 10 upgrade loophole being blocked by MS.  
  <https://zhuanlan.zhihu.com/p/1977472998815597053>
- `[personal-blog | zh-cn | adjacent]` Zhihu blog: Microsoft Activation Scripts MAS technical manual covering gatherosstate.exe HWID generation and GenuineTicket.xml flow.  
  <https://zhuanlan.zhihu.com/p/2036014959386177982>
- `[personal-blog | zh-cn | adjacent]` Zhihu blog on Windows/Office activation principles with gatherosstate HWID algorithm reversed for offline generation.  
  <https://zhuanlan.zhihu.com/p/2094875351163970711>
- `[personal-blog | zh-cn | adjacent]` CSDN blog introducing MAS activator and HWID as a permanent hardware-ID activation option.  
  <https://blog.csdn.net/weixin_39847034/article/details/111528336>

#### SMBIOS Spoofers  _(n=1)_

- `[retail-store | en | medium]` ForgeCheats BC HWID spoofer product doing BIOS AHCI/TPM tweaks for BE/EAC spoofing.  
  <https://forgecheats.com/en/game/hwid-spoofer/bc/>

#### Disk Serial Spoofers  _(n=2)_

- `[vendor-site | en | medium]` WizeCheats TitanX driver-level NVMe/SATA/GPT/MBR spoofer product page.  
  <https://wizecheats.ru/en/spoofer-hwid/titanx-spoofer>
- `[question-answer-site | ru | medium]` Habr Q&A about PD Downforce HDD serial spoofer for Warface/CrossFire on ccboot clubs.  
  <https://qna.habr.com/q/385659>

#### MAC Address Spoofers  _(n=2)_

- `[forum-thread | ru | medium]` YouGame.biz source-code thread by hex_cat on in-place NDIS_MINIPORT_BLOCK patching to defeat EAC/BE OID miniport MAC queries.  
  <https://yougame.biz/threads/398164/>
- `[forum-thread | ru | medium]` Russian yougame thread on router-level MAC change via OpenWrt UCI to evade Vanguard VAN 152/9003 detection.  
  <https://yougame.biz/threads/378170/>

#### TPM Spoofers  _(n=3)_

- `[vendor-site | en | medium]` WizeCheats TPM 2.0 chip serial spoofer product page for Valorant/FACEIT/EAC/ACE.  
  <https://wizecheats.ru/en/spoofer-hwid/tpm-spoofer>
- `[forum-thread | ru | medium]` YouGame.biz thread on bypassing Vanguard TPM 2.0 checks on Win11 via ACPI ID spoofing and a custom driver returning expected responses.  
  <https://yougame.biz/threads/314238/>
- `[forum-thread | ru | medium]` Russian yougame thread on bypassing TPM 2.0 for Vanguard on unsupported Windows 11 via ACPI ID spoofing and a custom driver.  
  <https://yougame.biz/threads/79667/>


### CHEAT-TECHNIQUE

#### Aimbot / ESP / Overlay  _(n=14)_

- `[github-repo | en | high]` GitLab repo johnxgooa/fortnite-hack-cheat-2026 advertising a Fortnite cheat.  
  <https://gitlab.com/johnxgooa/fortnite-hack-cheat-2026>
- `[directory-index | en | high]` GitLab topic index of Fortnite ESP/hack repos.  
  <https://gitlab.com/explore/projects/topics/fortnite+esp+hack>
- `[vendor-site | en | high]` FNCheat feature inventory page listing Fortnite cheat capabilities.  
  <https://fncheat.com/features/>
- `[vendor-site | en | high]` ForgeCheats EN product page for CourierScript Fortnite aimbot/ESP cheat (2026).  
  <https://forgecheats.com/en/game/fortnite/courierscript/>
- `[vendor-site | en | high]` Vendor landing page for a 2026 Fortnite aimbot hack product.  
  <https://fortniteaimbot.com/fortnite-aimbot-hack/>
- `[vendor-site | en | high]` Vendor Fortnite aimbot product page with per-weapon profiles.  
  <https://fortniteaimbot.com/fortnite-aimbot/>
- `[forum-thread | ru | high]` Lolz.live thread on Sunone_aimbot_cpp AI/CV aimbot trained on 50k+ images across Fortnite, CS2, Warface and more.  
  <https://lolz.live/threads/7645778/>
- `[forum-thread | ja | medium]` 5ch BFV p62 posts on aimbot/WH/magic bullet/damage multiplier menus and video-mode stream hiding.  
  <https://fate.5ch.io/test/read.cgi/gamef/1548955622/558-n>
- `[forum-thread | ja | medium]` 5ch BF2042 p89 comparing mild aimbots-as-aim-assist vs BFV blatant cheats.  
  <https://fate.5ch.io/test/read.cgi/gamef/1547027936>
- `[researcher-blog | ko | medium]` Theori Medium part 3 on aimbot principles: yaw/pitch memory writes, visibility checks, and magic-bullet technique.  
  <https://blog.theori.io/game-hacking-3-c8d24ba30856>
- `[forum-thread | ru | medium]` YouGame.biz DragonHack NAIM V3.0 neural-net cheat vendor thread for Rust, Fortnite and Warface recommending KmBox NET.  
  <https://yougame.biz/threads/346736/>
- `[researcher-blog | ru | medium]` Habr article on building aimbot/trigger/no-recoil/no-spread cheats and client-side AC memory checks.  
  <https://habr.com/ru/articles/1098572/>
- `[forum-index | ru | low]` 4cheat.org Apex Legends cheats and guides subforum index.  
  <https://4cheat.org/forums/%D0%A7%D0%B8%D1%82%D1%8B-%D0%B8-%D0%B3%D0%B0%D0%B9%D0%B4%D1%8B-apex-legends.855/>
- `[forum-thread | ru | low]` 4cheat.org Infinity internal Apex Legends cheat thread offering aim/ESP/loot/no-spread.  
  <https://4cheat.org/threads/undetetced-infinity-apex-legends-internal-cheat-%D0%90%D0%B8%D0%BC-%D0%B5%D1%81%D0%BF-%D0%BB%D1%83%D1%82-no-spread.234247/>

#### Wallhack Implementations  _(n=3)_

- `[directory-index | en | high]` GitLab topic page indexing fortnite-wallhack repos.  
  <https://gitlab.com/explore/projects/topics/fortnite-wallhack>
- `[researcher-blog | ko | medium]` Theori Medium part 1 covering DX9/11 Z-buffer hooks, DLL injection, and inline hooking for wallhacks.  
  <https://blog.theori.io/game-hacking-1-881e940ffe00>
- `[researcher-blog | ko | medium]` Theori KR blog part 1 on wallhacks via DX9/11 Z-buffer hooks, DLL injection, and inline hooking.  
  <https://theori.io/ko/blog/game-hacking-1>

#### Triggerbot Implementations  _(n=1)_

- `[forum-thread | ru | medium]` YouGame.biz Python Valorant cheat source thread featuring color aimbot and UUID-replacement HWID spoofer.  
  <https://yougame.biz/threads/341229/>


### DMA

#### DMA Hardware (KMBox, Makcu, LeetDMA, Captain DMA, PCILeech, Screamer, Ferrum)  _(n=64)_

- `[vendor-site | en | high]` DMA-cheats.com Fortnite product page selling DMA-based Fortnite cheats.  
  <https://www.dma-cheats.com/fortnite>
- `[retail-store | en | high]` dma.store storefront selling DMA hardware for cheating.  
  <https://dma.store/>
- `[vendor-site | en | high]` dma.solutions vendor blog guide to Fortnite DMA cheats.  
  <https://dma.solutions/blog/fortnite-dma-cheats-guide>
- `[vendor-site | en | high]` dma.solutions 2026 overview post describing their DMA cheat offerings.  
  <https://dma.solutions/blog/dma-solutions-overview-2026>
- `[retail-store | en | high]` Lunarcheats category page listing DMA cheat products.  
  <https://lunarcheats.gg/dma-cheats>
- `[forum-thread | ru | high]` YouGame.biz vendor thread for Direct — a Read-Only DMA Fortnite cheat with ESP/AIM and Kmbox support on Win10/11.  
  <https://yougame.biz/threads/345221/>
- `[forum-index | ru | high]` YouGame.biz subforum index for Fortnite DMA cheats, KMBox/Makcu, DMA cards and firmware.  
  <https://yougame.biz/forums/1432/>
- `[forum-thread | ru | high]` YouGame.biz vendor thread for FBI private DMA Fortnite cheat with Kmbox/KmboxNET/PicoW support bypassing EAC and BE.  
  <https://yougame.biz/threads/309585/>
- `[forum-thread | ru | high]` YouGame.biz Hardware DMA FAQ thread covering Fortnite, Valorant, CS2, EFT, Rust, Apex, R6 and KmBox B Pro recommendation.  
  <https://yougame.biz/threads/376242/>
- `[forum-thread | zh-cn | high]` Kanxue proposal using two-host DMA debugger writing INT3 via DMA with host-B exception driver relaying registers.  
  <https://bbs.kanxue.com/thread-288855-1.htm>
- `[forum-thread | zh-cn | high]` Kanxue 2026 overview of DMA cheating industrialization and countermeasures.  
  <https://bbs.kanxue.com/thread-293049.htm>
- `[researcher-blog | zh-cn | high]` Zhihu article deep-diving DMA hardware cheat principles, dual-PC+FPGA architecture, and detection via hw blacklist/mapping-block at 99.6% @ 2ms.  
  <https://zhuanlan.zhihu.com/p/2020588019992805466>
- `[researcher-blog | zh-cn | high]` FreeBuf Wuheng Lab writeup: GeekCon2023 BitLocker break with pcileech FPGA background and PCIe DMA cheat context.  
  <https://www.freebuf.com/vuls/335053.html>
- `[vendor-site | zh-cn | high]` NetEase Yidun vendor article on 3-layer DMA hardware cheat detection (physical/kernel/behavior).  
  <https://dun.163.com/news/p/b8a19b50b6bc422fbc2834f2281ea2fd>
- `[vendor-docs | en | medium]` SaturnSpoofer blog article explaining DMA cheats.  
  <https://saturnspoofer.com/blog/dma-cheats>
- `[vendor-docs | en | medium]` Ivsofte vendor blog guide to DMA cheats.  
  <https://ivsofte.biz/en/blog/dma-guide/>
- `[forum-thread | en | medium]` DMAKingdom support forum thread listing DMA cheats and spoofers across games.  
  <https://support.dmakingdom.net/topic/226-dma-cheat-list-~-all-games-spoofers/>
- `[video | en | medium]` YouTube video related to DMA cheating scene.  
  <https://www.youtube.com/watch?v=yQDQMBu8Zxk>
- `[vendor-site | en | medium]` ForgeCheats DMA cards and firmware catalog page.  
  <https://forgecheats.com/en/dma/>
- `[vendor-site | en | medium]` GameBreaker beginner guide to DMA hardware for 2026.  
  <https://gamebreaker.ru/en/blog/dma-oborudovanie-2026-polnyj-gajd-dlya-novichkov>
- `[forum-thread | ko | medium]` Korean Dogdrip thread on modern DMA cheat ecosystem, firmware inspection countermeasures, TLP and serial-number dupe checks.  
  <https://www.dogdrip.net/39185587>
- `[researcher-blog | ru | medium]` Habr article taxonomizing CS2 cheat software into usermode/kernelmode/DMA with 2-PC DMA pipeline.  
  <https://habr.com/ru/articles/1012168/>
- `[researcher-blog | ru | medium]` Habr comments thread on why cheaters still win, discussing $400 DMA kits and streamer radar setups.  
  <https://habr.com/ru/companies/ggsel/articles/970172/comments/>
- `[news-article | ru | medium]` Russian Xakep article on DamageCard DMA attack hardware.  
  <https://xakep.ru/2024/12/04/damagecard/>
- `[forum-thread | vi | medium]` Voz Battlefield 6 thread with technical DMA-cheat chatter about secondary PC and firmware spoofing as wifi/sound card.  
  <https://voz.vn/t/pc-ps-action-multiplayer-battlefield-6.1127062/page-32>
- `[personal-blog | zh-cn | medium]` Zhihu column post deep-diving DMA cheat architecture.  
  <https://zhuanlan.zhihu.com/p/453557622>
- `[personal-blog | zh-cn | medium]` Zhihu long-form article on DMA cheat implementation and EAC considerations.  
  <https://zhuanlan.zhihu.com/p/1908145934229045455>
- `[personal-blog | zh-cn | medium]` Zhihu deep-dive on DMA cheat hardware stack.  
  <https://zhuanlan.zhihu.com/p/468142244>
- `[personal-blog | zh-cn | medium]` Zhihu article on DMA cheat injection and anti-cheat detection.  
  <https://zhuanlan.zhihu.com/p/2067662580009771587>
- `[forum-thread | zh-cn | medium]` Kanxue thread analyzing the current state of DMA cheating in 2026, industrialization and countermeasures.  
  <https://bbs.kanxue.com/thread-150649-1.htm>
- `[personal-blog | zh-cn | medium]` Zhihu blog post on DMA hardware cheat principles and detection techniques (dual-PC+FPGA arch, hardware blacklist/mapping-block detection).  
  <https://zhuanlan.zhihu.com/p/2010523781911835204>
- `[personal-blog | zh-cn | medium]` Zhihu article explaining why DMA cheats bypass CPU/OS read paths and leave no trace on the target machine.  
  <https://zhuanlan.zhihu.com/p/1894838706248070025>
- `[news-article | zh-cn | medium]` Zhihu news post on Delta Force security team and police arresting 12 in a 4M RMB DMA cheat ring.  
  <https://zhuanlan.zhihu.com/p/1987574884507854321>
- `[personal-blog | zh-cn | medium]` Zhihu blog on evolution from DMA cheats to OBS capture-card cheats using AI skeleton models for FPS games.  
  <https://zhuanlan.zhihu.com/p/367904883>
- `[personal-blog | zh-cn | medium]` Zhihu overview of DMA cheats in FPS/MOBA games with shared enemy coordinate sharing across teammates.  
  <https://zhuanlan.zhihu.com/p/481515394>
- `[personal-blog | zh-cn | medium]` Zhihu blog on Vanguard forcing IOMMU to kill SATA/NVMe DMA firmware cheats.  
  <https://zhuanlan.zhihu.com/p/1891078628521006985>
- `[researcher-blog | zh-cn | medium]` FreeBuf Qiangwang Cup pwn writeup on EzQtest DMA write-IO array OOB (QEMU DMA primitive).  
  <https://www.freebuf.com/geek/235229.html>
- `[video | zh-cn | medium]` Bilibili hardcore cheat-principles video walking from cheat codes to aimbot/wallhack to DMA hardware cheating.  
  <https://www.bilibili.com/video/BV1fM4y1g77y/>
- `[video | zh-cn | medium]` DMA cheats explainer covering PCD boards, Kmbox, two-PC setup, and hardware-disguise generations.  
  <https://www.bilibili.com/video/BV1o9XdYZECm/>
- `[video | zh-cn | medium]` 1M+ view explainer by 北帆BF on why DMA cheats are difficult to counter.  
  <https://www.bilibili.com/video/BV18L9uBkE2j/>
- `[personal-blog | zh-cn | medium]` 1.5M-view 柴知道 explainer on how the 'unbannable' DMA cheat was banned.  
  <https://www.bilibili.com/read/cv25975105/>
- `[video | zh-cn | medium]` Perfect World anti-cheat DMA breakthrough: 712 then 5333 DMA cheaters banned.  
  <https://www.bilibili.com/video/BV1snoNBYEzf/>
- `[video | zh-cn | medium]` Video claiming a more 'authoritative' cheating method beyond DMA has appeared.  
  <https://www.bilibili.com/video/BV1Wk7a61EDY/>
- `[video | zh-cn | medium]` Half-year investigation video reconstructing the DMA cheat war and asking if DMA is dead.  
  <https://www.bilibili.com/video/BV12RoLY6Eej/>
- `[video | zh-cn | medium]` Bilibili video on Perfect World anti-cheat DMA breakthrough with 712 then 5333 DMA cheaters banned.  
  <https://www.bilibili.com/video/BV1p8XPYWEGY/>
- `[video | zh-cn | medium]` Bilibili video claiming a cheating method more authoritative than DMA has emerged.  
  <https://www.bilibili.com/video/BV1pG4y1w7W5/>
- `[news-article | zh-cn | medium]` Sohu news article about DMA hardware cheats and the anti-cheat cheat war.  
  <https://www.sohu.com/a/492304394_114760>
- `[news-article | zh-cn | medium]` Sohu news on Tencent vs Delta Force DMA cheat team bust.  
  <https://m.sohu.com/a/989309844_121814834>
- `[news-article | zh-cn | medium]` Sohu news about DMA cheats proliferating in offline internet cafes.  
  <https://www.sohu.com/a/1090383847_122004016>
- `[news-article | zh-cn | medium]` Gamersky news on China's first Delta Force DMA cheat ring bust, 12 arrested, 4M+ yuan case.  
  <https://ol.gamersky.com/news/202504/1911654.shtml>
- `[news-article | zh-cn | medium]` 17173 news explainer on Delta Force PCIe dual-PC DMA cheat ring bust.  
  <https://news.17173.com/content/04142025/143821021.shtml>
- `[news-article | ru | low]` Russian Xakep primer on FireWire DMA RAM forensics.  
  <https://xakep.ru/2013/11/16/forensic-ram-ringerprints/>
- `[forum-thread | zh-cn | low]` Kanxue article on KCTF 2019 finals featuring QEMU e1000 DMA OOB and pci_dma leak exploits.  
  <https://bbs.kanxue.com/article-23521.htm>
- `[forum-thread | zh-cn | low]` Kanxue translated primer on Hacking deeper in the system covering DMA fundamentals, MMIO and controllers.  
  <https://bbs.kanxue.com/thread-279363-1.htm>
- `[personal-blog | zh-cn | low]` Zhihu legal-POV blog arguing DMA physical memory reads do not constitute computer intrusion under Chinese law.  
  <https://zhuanlan.zhihu.com/p/763448314>
- `[personal-blog | zh-cn | adjacent]` CSDN blog explaining DMA working principles — address/data cycles and I/O applications.  
  <https://blog.csdn.net/u010711495/article/details/119075935>
- `[personal-blog | zh-cn | adjacent]` CSDN blog post explaining DMA vs RDMA memory access technologies and their distinctions.  
  <https://blog.csdn.net/weixin_29189987/article/details/166299688>
- `[personal-blog | zh-cn | adjacent]` CSDN blog on Linux DMA driver internals covering bus/physical/virtual address translation.  
  <https://blog.csdn.net/yundanfengqing_nuc/article/details/82992367>
- `[personal-blog | zh-cn | adjacent]` CSDN blog detailing memory DMA and device memory control with PCIe endpoint DMA to DRAM flow.  
  <https://blog.csdn.net/weixin_39094034/article/details/127602672>
- `[personal-blog | zh-cn | adjacent]` CSDN intro blog on DMA covering virtual vs physical addressing tradeoffs.  
  <https://blog.csdn.net/nameAlreadyExist/article/details/149087475>
- `[personal-blog | zh-cn | adjacent]` Cnblogs post on DMA coherency theory and CPU/device memory view practice.  
  <https://www.cnblogs.com/utest2025/p/23804839>
- `[personal-blog | zh-cn | adjacent]` Cnblogs article on DMA and PCIe DMA applications including direct physical memory R/W.  
  <https://www.cnblogs.com/worktile/articles/18975698>
- `[personal-blog | zh-cn | adjacent]` Cnblogs post on RDMA memory addressing basics including bus/DMA addresses and RC/EP R/W.  
  <https://www.cnblogs.com/utest2025/p/23768748>
- `[personal-blog | zh-cn | adjacent]` Cnblogs guide to Linux 5.15.148 DMA API and cache-coherence APIs.  
  <https://www.cnblogs.com/32bin/p/23200570>

#### DMA Firmware / Spoofing  _(n=4)_

- `[forum-thread | en | high]` ElitePvPers Fortnite subforum thread on DMA firmware.  
  <https://www.elitepvpers.com/forum/fortnite/5335291-dma-firmware.html>
- `[retail-store | ru | high]` GameBreaker product page for Bleak private EAC DMA firmware targeting Rust and Fortnite.  
  <https://gamebreaker.ru/cheat/bleak-eac-dma-firmware>
- `[retail-store | ru | medium]` GameBreaker Valorant cheats page listing DMA firmware VGK IOMMU bypass products.  
  <https://gamebreaker.ru/game/valorant>
- `[personal-blog | zh-cn | medium]` Zhihu investigative piece on 60B RMB cheat industry with DMA firmware disguised as GPU/NIC/printer devices.  
  <https://zhuanlan.zhihu.com/p/638803954>

#### KMBox (KB/Mouse Emulation)  _(n=1)_

- `[forum-thread | ru | high]` YouGame.biz thread comparing KMBox NET, B+ Pro, Makcu pass-through and Pico DIY input emulators for DMA cheats.  
  <https://yougame.biz/threads/344297/>

#### PCILeech + MemProcFS  _(n=1)_

- `[news-article | ru | medium]` Russian Xakep writeup on PCILeech $300 DMA device cracking FileVault2.  
  <https://xakep.ru/2016/12/16/pcileech/>


### KERNEL

#### BYOVD (Bring Your Own Vulnerable Driver)  _(n=72)_

- `[github-repo | en | high]` KDU (Kernel Driver Utility): loads unsigned drivers via known-vulnerable signed providers for DSE bypass.  
  <https://github.com/hfiref0x/KDU>
- `[github-repo | en | high]` EfiGuard: UEFI bootkit that disables PatchGuard and DSE at boot time, widely used by AC research community.  
  <https://github.com/Mattiwatti/EfiGuard>
- `[forum-thread | ru | high]` yougame.biz Russian thread on EAC vs DSE bypass explaining why g_CiOptions/CiValidateImageHeader patching is detected via PsLoadedModuleList.  
  <https://yougame.biz/threads/42423/>
- `[personal-blog | zh-cn | high]` CSDN tutorial for a Battleye-VAC-EAC kernel-bypass C/C++ project.  
  <https://blog.csdn.net/weixin_34221654/article/details/162318741>
- `[personal-blog | zh-cn | high]` CSDN recommendation writeup for a BE/VAC/EAC kernel-bypass project.  
  <https://blog.csdn.net/gitblog_00661/article/details/143941614>
- `[personal-blog | zh-cn | high]` CSDN blog on bypassing game anti-cheat engines via signed-driver vulnerabilities (ASUS/ATI/Avast mslo64.sys IOCTLs).  
  <https://blog.csdn.net/zhouguangcai8/article/details/28278091>
- `[news-article | en | medium]` Gigazine EN on ransomware abusing Genshin mhyprot2.sys driver to kill AV (BYOVD).  
  <https://gigazine.net/gsc_news/en/20220826-genshin-impact-anti-cheat-system-disable-antivirus/>
- `[github-repo | en | medium]` _xeroxz GitHub profile with vdm, physmeme, msrexec vulnerable-driver manipulation repos.  
  <https://github.com/_xeroxz>
- `[github-repo | en | medium]` DSEFix: historical tool to disable Driver Signature Enforcement via CI!g_CiOptions overwrite.  
  <https://github.com/hfiref0x/DSEFix>
- `[github-repo | en | medium]` driver-guard repo — scans local kernel drivers against LOLDrivers and detects BYOVD primitives.  
  <https://github.com/njuj/driver-guard>
- `[vendor-site | en | medium]` LOLDrivers entry for a specific vulnerable signed driver (NeacSafe64 or similar AC driver).  
  <https://www.loldrivers.io/drivers/d474d8ad-14d9-4664-addd-86b4a9b7a1a5/>
- `[vendor-site | en | medium]` LOLDrivers entry for a specific vulnerable signed driver used in BYOVD research.  
  <https://www.loldrivers.io/drivers/271ace20-2f68-4695-9579-0d4de8cb4fe6/>
- `[vendor-site | en | medium]` LOLDrivers master catalog of vulnerable signed Windows drivers used for BYOVD.  
  <https://www.loldrivers.io/>
- `[vendor-site | en | medium]` LOLDrivers entry for a specific vulnerable signed driver (likely GameDriverX64 or similar AC driver).  
  <https://www.loldrivers.io/drivers/13d67487-8c65-47bb-a3d3-d799b5f7533b/>
- `[researcher-blog | en | medium]` Blog on BYOVD EDR-killer kill chains inside RaaS kits and HVCI/WDAC/ASR mitigation stack.  
  <https://www.modernsecurity.nl/byovd-edr-killers-asr-wdac-hvci/>
- `[news-article | en | medium]` PrivacyGuides news writeup on decade-old Secure Boot bypass vulnerabilities still exploitable in 2026 via MS-signed UEFI shims.  
  <https://www.privacyguides.org/news/2026/07/16/secure-boot-easily-bypassable-using-decade-old-vulnerabilities/>
- `[news-article | en | medium]` SecurityWeek coverage of ESET's finding on vulnerable MS-signed UEFI shims enabling Secure Boot bypass, relevant to preboot cheat loaders.  
  <https://www.securityweek.com/old-uefi-shims-expose-systems-to-secure-boot-bypass/>
- `[news-article | en | medium]` DarkReading article on forgotten Microsoft-signed bootloaders creating a Secure Boot blind spot exploitable for preboot persistence.  
  <https://www.darkreading.com/cyber-risk/forgotten-bootloaders-expose-secure-boot-blind-spot>
- `[wiki | en | medium]` Wikipedia article on the BlackLotus UEFI bootkit that bypasses Secure Boot via vulnerable signed bootloaders.  
  <https://en.wikipedia.org/wiki/BlackLotus>
- `[researcher-blog | en | medium]` ESET research blog detailing eleven forgotten MS-signed UEFI shims that undermine Secure Boot, usable as cheat loader preboot vectors.  
  <https://www.esetngblog.com/post/forgotten-uefi-shims-undermining-secure-boot>
- `[personal-blog | ja | medium]` Zenn blog on mhyprot2.sys Genshin anti-cheat driver abused by ransomware with PoC references.  
  <https://zenn.dev/k41531/articles/e80544bee1f4e1>
- `[forum-thread | ko | medium]` Korean Dogdrip thread on kernel driver EPROCESS hiding, SSDT/IDT hooking for anti-cheat bypass.  
  <https://www.dogdrip.net/663500888>
- `[researcher-blog | ko | medium]` Hackyboiz one-liner post on AMD atdcm64a.sys arbitrary pointer dereference LPE via MSR/kernel-driver register access.  
  <https://hackyboiz.github.io/2024/11/03/j0ker/2024-11-03/>
- `[researcher-blog | ko | medium]` Hackyboiz Korean translation of Exploiting System Mechanic Driver Part 1 covering WDM driver basics, IRP_MJ_DEVICE_CONTROL, and IOCTL fuzzing.  
  <https://hackyboiz.github.io/2021/04/21/l0ch/exploiting-driver/>
- `[researcher-blog | ko | medium]` Hackyboiz Korean translation of Exploiting System Mechanic Driver Part 2 covering root cause and LPE exploit with kASLR bypass via NtQuerySystemInformation.  
  <https://hackyboiz.github.io/2021/04/28/l0ch/exploiting-driver-part2/>
- `[researcher-blog | ko | medium]` Hackyboiz Windows Driver Part 2 on CVE-2020-12928 AMD Ryzen Master third-party driver exploitation including kernel architecture and IOCTL comms.  
  <https://hackyboiz.github.io/2021/07/14/l0ch/windows-driver-part2/>
- `[researcher-blog | ru | medium]` Habr article on an Nvidia driver writeup relevant to EAC-adjacent kernel techniques.  
  <https://habr.com/ru/amp/publications/1106750/>
- `[news-article | ru | medium]` Xakep article on Microsoft accidentally WHQL-signing Netfilter driver used by Chinese game cheat/location-spoof crews.  
  <https://xakep.ru/2021/06/29/netfilter/>
- `[news-article | ru | medium]` Habr comments thread on vulnerable Gigabyte drivers being used for BYOVD ring0 access.  
  <https://habr.com/ru/news/487642/comments/>
- `[researcher-blog | ru | medium]` Habr article on hackers installing vulnerable Gigabyte drivers for BYOVD ring0 access.  
  <https://habr.com/ru/articles/1112714/>
- `[researcher-blog | ru | medium]` Kaspersky Habr article on Kernel-Bridge C++17 framework for ring0 access via APC/ObPs callbacks and unsigned driver loading.  
  <https://habr.com/ru/companies/kaspersky/articles/693840/>
- `[news-article | ru | medium]` Habr news item on attackers abusing vulnerable signed Gigabyte drivers for ring0 access (BYOVD).  
  <https://habr.com/ru/news/893730/>
- `[news-article | ru | medium]` Habr news on Windows blocking vulnerable drivers (HVCI, BYOVD, mhyprot2.sys in corp attacks).  
  <https://habr.com/ru/news/855130/>
- `[researcher-blog | ru | medium]` Habr ESET article analyzing signed game driver abused as Ring-0 backdoor via DeviceIoControl.  
  <https://habr.com/ru/companies/eset/articles/310950/>
- `[forum-thread | ru | medium]` Steam guide on 2025 Ring0 kernel driver cheats versus EAC/BE/Vanguard/FACEIT.  
  <https://steamcommunity.com/sharedfiles/filedetails/?id=3490104867>
- `[forum-thread | tr | medium]` Turkish TurkHackTeam thread on prerequisites for Ring-0 kernel-level bypass (WDM/KMDF, PatchGuard, IDA/Ghidra/WinDbg).  
  <https://www.turkhackteam.org/konular/ring-0-kernel-level-security-bypass-nasil-yapilir.2075533/>
- `[forum-thread | tr | medium]` Turkish THT thread on writing a Rust kernel driver (via Gemini jailbreak) for Vanguard cheats.  
  <https://www.turkhackteam.org/konular/hile-yardim.2088317/>
- `[video | zh-cn | medium]` Bilibili video tutorial on driver/CE bypass of ACE/BE/EAC/NP anti-cheats (Chinese).  
  <https://www.bilibili.com/video/BV1eQSHYHEDu/>
- `[video | zh-cn | medium]` Bilibili tutorial video on kernel driver anti-cheat bypass (Chinese).  
  <https://www.bilibili.com/video/BV1S2421M7i1/>
- `[video | zh-cn | medium]` Bilibili video on CE/driver bypass of ACE/BE/EAC anti-cheat (Chinese).  
  <https://www.bilibili.com/video/BV1JebTz5E1q/>
- `[video | zh-cn | medium]` Bilibili tutorial on driver bypass of anti-cheat systems (Chinese).  
  <https://www.bilibili.com/video/BV1YL411C79u/>
- `[forum-thread | zh-cn | medium]` Kanxue thread covering anti-cheat kernel driver reversing.  
  <https://bbs.kanxue.com/thread-290076.htm>
- `[forum-thread | zh-cn | medium]` Kanxue thread on anti-cheat kernel driver reverse engineering.  
  <https://bbs.kanxue.com/thread-286409.htm>
- `[forum-thread | zh-cn | medium]` Kanxue Chinese thread discussing anti-cheat kernel driver / VT-EPT techniques.  
  <https://bbs.kanxue.com/thread-289095.htm>
- `[personal-blog | zh-cn | medium]` CSDN blog post on OllyDbg / Cheat Engine bypass driver techniques.  
  <https://blog.csdn.net/xaiobai123/article/details/144327760>
- `[personal-blog | zh-cn | medium]` CSDN blog tutorial on OllyDbg / Cheat Engine anti-detection driver work.  
  <https://blog.csdn.net/w_g3366/article/details/95938668>
- `[personal-blog | zh-cn | medium]` CSDN blog post discussing CE bypass driver techniques.  
  <https://blog.csdn.net/mozibai666/article/details/120231435>
- `[personal-blog | zh-cn | medium]` CSDN blog post on OllyDbg / CE bypass driver tutorials.  
  <https://blog.csdn.net/qq_39425846/article/details/85112169>
- `[forum-thread | zh-cn | medium]` CSDN BBS thread covering OllyDbg / CE bypass driver tutorials.  
  <https://bbs.csdn.net/weixin_26642481/article/details/100216113>
- `[forum-thread | zh-cn | medium]` Kanxue thread on Android ARM64 kernel stealth hooking using hardware breakpoints and UXN page-fault for anti-cheat evasion.  
  <https://bbs.kanxue.com/thread-269402-1.htm>
- `[forum-thread | zh-cn | medium]` Pediy discussion on kernel object hijacking and driver hiding with Win10 BSOD caveats.  
  <https://bbs.pediy.com/thread-212683.htm>
- `[forum-thread | zh-cn | medium]` Kanxue anti-rootkit discussion on kdmapper clearing PiDDBCacheTable, MmUnloadedDrivers and g_KernelHashBucketList.  
  <https://bbs.kanxue.com/thread-290922.htm>
- `[forum-thread | zh-cn | medium]` Kanxue original post on detecting 'traceless' manually mapped drivers via dual-layer map, PiDDBCache and ExpAddTagForBigPages.  
  <https://bbs.kanxue.com/thread-291859-1.htm>
- `[forum-thread | zh-cn | medium]` Kanxue full walkthrough of NPT/EPT-based stealth hook using AMD nested paging.  
  <https://bbs.kanxue.com/thread-290776.htm>
- `[forum-thread | zh-cn | medium]` Kanxue PatchGuard-resistant driver disguise using DriverSection, PsLoadedModuleList and IAT fix.  
  <https://bbs.kanxue.com/thread-291534.htm>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on PatchGuard-resistant driver disguise via DriverSection, PsLoadedModuleList, and IAT fixups.  
  <https://www.52pojie.cn/thread-635163-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread on YDArk anti-rootkit — SSDT/Shadow SSDT, FSD, inline-hook detect/restore.  
  <https://www.52pojie.cn/thread-1210120-1-1.html>
- `[forum-thread | zh-cn | medium]` JingYi thread distributing patched Cheat Engine bundled with DBVM driver bypass and custom icon.  
  <https://bbs.ijingyi.com/thread-14874342-1-1.html>
- `[personal-blog | zh-cn | medium]` CSDN FAQ for a BE/VAC/EAC kernel bypass project covering permissions and anti-cheat detection.  
  <https://blog.csdn.net/weixin_42651748/article/details/166815077>
- `[personal-blog | zh-cn | medium]` Cnblogs breakdown of SilverFox trojan BYOVD attack chain abusing TrueSight.sys IOCTL vulnerability.  
  <https://www.cnblogs.com/DirWang/p/19287481>
- `[researcher-blog | zh-cn | medium]` Anquanke exposé on the Street Fighter 5 Capcom.sys anti-cheat driver backdoor enabling ring-0 arbitrary execution.  
  <https://www.anquanke.com/post/id/90793>
- `[news-article | zh-cn | medium]` Anquanke news on hackers abusing Genshin Impact mhyprot2.sys anti-cheat driver to kill AV during ransomware campaigns.  
  <https://www.anquanke.com/post/id/208941>
- `[researcher-blog | zh-cn | medium]` Wangan blog on kernel and driver file infection techniques (rootkits).  
  <https://www.wangan.com/p/11v78605a02d2315>
- `[video | zh-cn | medium]` Bilibili video explaining fixes for DBVM loading failures in Cheat Engine.  
  <https://www.bilibili.com/video/BV1y7421d7xN/>
- `[github-repo | en | low]` Rust UEFI bootkit proof-of-concept repo, adjacent kernel/boot-time persistence tooling.  
  <https://github.com/wbaby/bootkit-rs>
- `[vendor-site | en | low]` Prophet Security blog on detecting BYOVD attacks from the defender perspective.  
  <https://www.prophetsecurity.ai/blog/byovd-detection>
- `[vendor-docs | en | low]` CERT/CC vulnerability note (VU#616257) likely covering a signed-driver or UEFI shim issue related to BYOVD/Secure Boot.  
  <https://kb.cert.org/vuls/id/616257>
- `[news-article | en | low]` TheHackerNews article on old Microsoft-signed Linux UEFI shims enabling Secure Boot bypass.  
  <https://thehackernews.com/2026/07/11-old-microsoft-signed-linux-uefi.html>
- `[news-article | en | low]` Infosecurity Magazine news on UEFI shim Secure Boot bypass vulnerability.  
  <https://www.infosecurity-magazine.com/news/uefi-shims-secure-boot-bypass/>
- `[news-article | en | low]` TechRadar summary of ESET research showing existing decade-old flaws suffice to bypass UEFI Secure Boot.  
  <https://www.techradar.com/pro/security/no-new-vulnerability-is-needed-to-bypass-uefi-secure-boot-experts-find-attackers-can-exploit-decades-old-flaws-to-gain-access-to-key-systems>
- `[researcher-blog | ru | low]` Habr article comments on Defender flagging WinRing0-based fan-control apps as HackTool.  
  <https://habr.com/ru/articles/550678/comments/>
- `[archive-mirror | en | adjacent]` githacks mirror of _xeroxz's vdm/physmeme/msrexec vulnerable-driver toolkits.  
  <https://githacks.org/_xeroxz>

#### Kernel Driver Development  _(n=35)_

- `[forum-index | ru | high]` yougame.biz kernel tag index — threads on EAC VM analysis, mouclass injection, EOS IOCTL/MBA reverse, vulnerable driver packs.  
  <https://yougame.biz/tags/kernel/>
- `[forum-thread | ru | high]` yougame.biz Russian thread releasing kWalk source — stealth R/W via manual page table walk and MDL remap with zero-offset auto-resolver on Win 21H2+.  
  <https://yougame.biz/threads/379706/>
- `[github-repo | en | medium]` Generic IOCTL kernel driver scaffold used in cheat/spoofer development.  
  <https://github.com/spooferfun/Ioctl-Driver>
- `[researcher-blog | en | medium]` Hackyboiz Windows LPE bug hunting part 1 covering kernel driver attack surface audit with IDA.  
  <https://hackyboiz.github.io/2025/12/28/banda/WHS3-bughunting/en/>
- `[researcher-blog | en | medium]` Hackyboiz Windows LPE bug hunting part 3 English writeup on WDM driver MSR read/write LPE.  
  <https://hackyboiz.github.io/2026/02/01/Libera/whs3-project-part3/En/>
- `[github-repo | en | medium]` Generic Win32 kernel driver for reading/writing process memory used in cheat development.  
  <https://github.com/nkga/cheat-driver>
- `[researcher-blog | ko | medium]` Hackyboiz Windows Driver Part 1 covering WinDbg kernel debugging setup in Korean.  
  <https://hackyboiz.github.io/2021/05/30/l0ch/windows-driver/>
- `[researcher-blog | ko | medium]` Korean hackyboiz Windows LPE bughunting Part 3 covering WDM kernel driver MSR R/W primitive and arbitrary port I/O.  
  <https://hackyboiz.github.io/2026/02/01/Libera/whs3-project-part3/Kr/>
- `[researcher-blog | ko | medium]` Korean hackyboiz Windows LPE bughunting Part 1 on kernel driver attack-surface audit methodology.  
  <https://hackyboiz.github.io/2025/12/28/banda/WHS3-bughunting/ko/>
- `[forum-thread | ru | medium]` yougame.biz Russian Q&A thread on learning kernel driver development to bypass EAC in Rust, referencing UnknownCheats research.  
  <https://yougame.biz/threads/232087/>
- `[forum-index | ru | medium]` yougame tag page aggregating kernel driver releases, BYOVD and signed driver packs.  
  <https://yougame.biz/tags/draivery/>
- `[researcher-blog | ru | medium]` Habr article on Kernel-Bridge framework for Ring0 C++17 kernel dev with APC, ObPs callbacks, unsigned driver loading.  
  <https://habr.com/ru/articles/429198/>
- `[researcher-blog | ru | medium]` Habr article covering Kernel-Bridge framework details for Windows ring0 development.  
  <https://habr.com/ru/articles/527006/>
- `[forum-thread | ru | medium]` Russian anonymcheats.ru Q&A thread on writing DLL injection logic inside a kernel driver.  
  <https://anonymcheats.ru/threads/kak-propisat-v-draivere-inzhekt-dllki.1021/>
- `[forum-thread | zh-cn | medium]` Pediy thread on Linux arm64 kernel hook implementation with file_check_thread integrity-check bypass.  
  <https://bbs.pediy.com/thread-226525.htm>
- `[forum-thread | zh-cn | medium]` Kanxue post on reading/writing physical memory without KeStackAttachProcess, kernel-side DMA-style access.  
  <https://bbs.kanxue.com/thread-276912.htm>
- `[forum-thread | zh-cn | medium]` ijingyi x64 kernel-level forced file delete/protect using IRP on Win7/Win10.  
  <https://bbs.ijingyi.com/thread-14742208-1-1.html>
- `[forum-thread | zh-cn | medium]` JingYi thread on x64 kernel-level forced file delete/protect using IRP on Win7/Win10.  
  <https://bbs.ijingyi.com/thread-13947499-1-11.html>
- `[forum-thread | zh-cn | medium]` 125.la thread Zy_Driver C++ kernel driver examples for memory R/W and keyboard operations.  
  <https://bbs.125.la/thread-13776707-1-1.html>
- `[github-repo | zh-cn | medium]` Gitee mirror of Zy_Driver C++ kernel driver sample doing memory R/W and keyboard operations.  
  <https://gitee.com/yangyitzzg/zy_driver>
- `[researcher-blog | zh-cn | medium]` Zhihu reverse-engineering writeup of PUBG Android ARM64 kernel cheat using manual page-table walk and ioremap_cache to bypass ptrace/procmem.  
  <https://zhuanlan.zhihu.com/p/1952160427959117454>
- `[researcher-blog | zh-cn | medium]` Anquanke methodology post on static reverse engineering of Windows kernel drivers (DriverEntry, IRP handlers) applied to AC drivers.  
  <https://www.anquanke.com/post/id/87062>
- `[researcher-blog | zh-cn | medium]` Wangan game anti-cheat article with kernel code locating PspNotifyEnableMask to disable ImageLoad callbacks.  
  <https://www.wangan.com/p/7fy78y65051cb5be>
- `[researcher-blog | zh-cn | medium]` SegmentFault Xiangyun Cup 2021 Windows R0 CTF writeup Rev_APC on kernel driver process callbacks and kernel APC.  
  <https://segmentfault.com/a/1190000041041159>
- `[personal-blog | ja | low]` Qiita tutorial on writing embedded Linux device drivers part 9 (GPIO kernel module).  
  <https://qiita.com/iwatake2222/items/e92a950a2cf57d1a3ded>
- `[personal-blog | ja | low]` Qiita tutorial on writing embedded Linux device drivers part 1 (build env, kernel module).  
  <https://qiita.com/iwatake2222/items/1fdd2e0faaaa868a2db2>
- `[personal-blog | ja | low]` Qiita beginner device driver primer on insmod, .ko files, and modprobe.  
  <https://qiita.com/ryuichi1208/items/4c250cbe1b4ce9626dc8>
- `[researcher-blog | ko | low]` Hackyboiz Korean post likely covering Windows driver/kernel exploitation topic from May 2021.  
  <https://hackyboiz.github.io/2021/05/28/l0ch/2021-05-28/>
- `[researcher-blog | ru | low]` Xakep 2012 deep dive into HackingTeam Remote Control System x86/x64 kernel drivers (ndisk.sys).  
  <https://xakep.ru/2012/12/12/remote-control-system/>
- `[forum-thread | zh-cn | low]` Pediy notes analyzing kernel reload, page 5.  
  <https://bbs.pediy.com/thread-270049.htm>
- `[forum-thread | zh-cn | low]` Pediy kernel driver development primer on RtlCopyUnicodeString and string compare primitives.  
  <https://bbs.pediy.com/thread-271226.htm>
- `[personal-blog | zh-cn | low]` CSDN blog on rewriting the PCI-1723 driver under RTX real-time system to bypass WDM for hardware pass-through.  
  <https://blog.csdn.net/z20230508/article/details/139004396>
- `[personal-blog | ja | off-topic]` Qiita post on patching an RTL8127 DKMS driver for kernel rebuild stability.  
  <https://qiita.com/daisuke_yanase/items/42039d33968c26dbee4b>
- `[personal-blog | ja | off-topic]` Qiita writeup on using g_hid kernel module to make a Raspberry Pi act as a USB gamepad.  
  <https://qiita.com/toyoshim/items/59c1af01919cb3494512>
- `[personal-blog | ja | off-topic]` Qiita post on kernel-mode NVIDIA driver differences between GeForce RTX and RTX PRO.  
  <https://qiita.com/GeneLab_999/items/623a7b5ea0f3efa7bdb2>

#### Ring0 Driver Mappers  _(n=5)_

- `[github-repo | en | medium]` SinMapper repo, a manual-map driver loader used in kernel cheat development.  
  <https://github.com/armvirus/SinMapper>
- `[github-repo | en | medium]` Mirror of SinMapper under gmh5225's driver collection for kernel-mode mapping.  
  <https://github.com/gmh5225/Driver-SinMapper>
- `[github-repo | en | medium]` Kernel-mode injector repo used for loading unsigned code into Windows kernel.  
  <https://github.com/cybryk/kernelmodeinjector>
- `[forum-thread | ru | medium]` Russian yougame thread releasing a personal kernel manual mapper with relocate/IAT/hidden alloc/static TLS, undetected 1+ year.  
  <https://yougame.biz/threads/372368/>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on an unsigned driver loader with stealth that bypasses AV and anti-cheat detection.  
  <https://www.52pojie.cn/thread-1188710-1-1.html>

#### kdmapper (iqvw64e.sys)  _(n=8)_

- `[forum-thread | zh-cn | high]` ijingyi kdmapper + Intel iqvw64e.sys vulnerable-driver stealth mapping with trace clearing.  
  <https://bbs.ijingyi.com/thread-14855005-1-1.html>
- `[personal-blog | zh-cn | high]` CSDN KDMapper tutorial using Intel iqvw64e.sys to manually map unsigned drivers.  
  <https://blog.csdn.net/gitblog_00809/article/details/160019874>
- `[personal-blog | zh-cn | high]` CSDN KDMapper comprehensive guide covering MmUnloadedDrivers cleanup.  
  <https://blog.csdn.net/SHELLCODE_8BIT/article/details/120474871>
- `[personal-blog | zh-cn | high]` CSDN KDMapper guide with Win10 1607 through Win11 26100 support and PiDDBCacheTable cleanup.  
  <https://blog.csdn.net/weixin_30431445/article/details/166480493>
- `[personal-blog | zh-cn | high]` CSDN KDMapper practical guide covering PE parse, relocations, imports and entry call.  
  <https://blog.csdn.net/2302_79730293/article/details/142495282>
- `[github-repo | en | medium]` Fork of kdmapper, iqvw64e.sys-based unsigned kernel driver mapper.  
  <https://github.com/thecruz/kdmapper>
- `[forum-thread | zh-cn | medium]` JingYi thread sharing kdmapper + Intel iqvw64e.sys vuln driver source for stealth driver mapping and trace clearing.  
  <https://bbs.ijingyi.com/thread-14868119-1-1.html>
- `[video | zh-cn | medium]` Bilibili video on Cheat Engine using kdmapper for unsigned DBK/DBVM driver loading with DeviceIoControl reconstruction.  
  <https://www.bilibili.com/video/BV1V541117E9/>

#### Hypervisor Bypass + VT-x Hooks  _(n=40)_

- `[researcher-blog | en | high]` Secret.club post on using hypervisors for memory introspection and reverse engineering.  
  <https://secret.club/2025/06/02/hypervisors-for-memory-introspection-and-reverse-engineering.html>
- `[github-repo | en | high]` memN0ps GitHub profile README hosting hypervisor and Windows kernel RE projects.  
  <https://github.com/memN0ps/memN0ps>
- `[forum-thread | en | high]` UnknownCheats Anti-Cheat Bypass thread for Hyperhide, a hypervisor-based cheat hider targeting EAC/BE scans.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/430627-hyperhide.html>
- `[github-repo | en | high]` KANKOSHEV/Hyperhide GitHub repo — hypervisor fork used to hide cheats from EAC/BattlEye scans.  
  <https://github.com/KANKOSHEV/Hyperhide>
- `[forum-thread | en | high]` UC thread on MandelBulb UEFI hypervisor cheat framework for anti-cheat bypass.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/577089-mandelbulb.html>
- `[personal-blog | en | medium]` Greavesnet author page aggregating memN0ps hypervisor and kernel RE posts.  
  <https://greavesnet.com/author/https-secret-club-author-memn0ps/>
- `[github-repo | en | medium]` memN0ps GitHub profile, Rust kernel and hypervisor research author of hypervisor-rs and illusion-rs.  
  <https://github.com/memN0ps>
- `[github-repo | en | medium]` Intel VT-x hypervisor in Rust with EPT hooks and VMX root operation for educational research.  
  <https://github.com/memN0ps/hypervisor-rs>
- `[github-repo | en | medium]` UEFI-launched Rust hypervisor using VT-x + EPT for stealth kernel research on Windows 10/11.  
  <https://github.com/memN0ps/illusion-rs>
- `[researcher-blog | en | medium]` memN0ps blog with writeups accompanying hypervisor-rs and illusion-rs Rust VT-x projects.  
  <https://memn0ps.github.io/>
- `[github-repo | en | medium]` Satoshi Tanda GitHub profile with MiniVisor, HyperPlatform, DdiMon and Hello-VT-rp hypervisor research.  
  <https://github.com/tandasat>
- `[github-repo | en | medium]` Educational Intel VT Redirect Protection sample hypervisor demonstrating guest paging redirect.  
  <https://github.com/tandasat/Hello-VT-rp>
- `[github-repo | en | medium]` Widely-cited educational Intel VT-x based hypervisor framework.  
  <https://github.com/tandasat/HyperPlatform>
- `[github-repo | en | medium]` gbhv simple Intel VT-x hypervisor framework by Gbps for Windows research.  
  <https://github.com/Gbps/gbhv>
- `[researcher-blog | en | medium]` momo5502 writeup on detecting split-TLB hypervisor-assisted hooks.  
  <https://momo5502.com/posts/2022-05-02-detecting-hypervisor-assisted-hooking/>
- `[github-repo | en | medium]` EPT-based stealth kernel hook/shadow-page framework reference used by cheat devs.  
  <https://github.com/tandasat/DdiMon>
- `[github-repo | en | medium]` Alex Ionescu's minimal Intel VT-x hypervisor skeleton used as base for cheat HVs.  
  <https://github.com/ionescu007/SimpleVisor>
- `[github-repo | en | medium]` Lightweight C++ Intel VT-x hypervisor with EPT, popular cheat framework base.  
  <https://github.com/wbenny/hvpp>
- `[github-repo | en | medium]` Minimalistic VT-x hypervisor with hiding capabilities, used as cheat bypass base.  
  <https://github.com/DarthTon/HyperBone>
- `[github-repo | en | medium]` Hypervisor-assisted kernel debugger with EPT hooks and stealth tracing.  
  <https://github.com/HyperDbg/HyperDbg>
- `[github-repo | en | medium]` Rust Intel VT-x hypervisor tutorial, precursor to no-doze.  
  <https://github.com/memN0ps/hypervisor-101-in-rust>
- `[github-repo | en | medium]` Windows kernel driver Rust hypervisor base for stealth cheat drivers.  
  <https://github.com/memN0ps/matrix-rs>
- `[github-repo | en | medium]` AMD SVM hypervisor in Rust used for Vanguard/anticheat SVM research.  
  <https://github.com/not-matthias/amd_hypervisor>
- `[github-repo | en | medium]` SVM NPT hook framework, cheat-oriented AMD hypervisor hook primitive.  
  <https://github.com/not-matthias/kernel-hook>
- `[researcher-blog | en | medium]` back.engineering post on hypervisor-based anticheat bypass techniques.  
  <https://back.engineering/17/05/2021/>
- `[github-repo | en | medium]` ajkhoury/HvDbg hypervisor debugger with EPT hooks, referenced in anti-cheat bypass research.  
  <https://github.com/ajkhoury/HvDbg>
- `[researcher-blog | en | medium]` Daax's 7 Days to Virtualization day-1 post — foundational Intel VT-x hypervisor tutorial underlying cheat HVs.  
  <https://revers.engineering/day-1-introduction-to-virtualization/>
- `[github-repo | en | medium]` Maintained Air14 fork of HyperPlatform, commonly used as a base for cheat hypervisors.  
  <https://github.com/Air14/HyperPlatform>
- `[github-repo | en | medium]` jonomango's Intel VT-x hypervisor with EPT and syscall hooks, cheat-research-grade.  
  <https://github.com/jonomango/hv>
- `[github-repo | en | medium]` vmcall's AMD SVM hypervisor base, referenced for Vanguard/VGK SVM bypass work.  
  <https://github.com/vmcall/amd_hypervisor>
- `[researcher-blog | en | medium]` back.engineering (_xeroxz) post on physmeme/hv-rootkit physical memory read primitives for cheats.  
  <https://back.engineering/23/08/2020/>
- `[github-repo | en | medium]` memN0ps/nozomi-rs Rust hypervisor in the no-doze/nozomi EPT cheat HV lineage.  
  <https://github.com/memN0ps/nozomi-rs>
- `[researcher-blog | ru | medium]` Habr user TrueBers' comment history discussing hypervisor-layer cheats/AC, PatchGuard bypass, and DMA rigs.  
  <https://habr.com/ru/users/TrueBers/comments/?mobile=no>
- `[forum-thread | zh-cn | medium]` Kanxue thread on hypervisor/VT-EPT techniques relevant to anti-cheat bypass.  
  <https://bbs.kanxue.com/thread-288886.htm>
- `[forum-thread | zh-cn | medium]` Kanxue thread on VT/EPT hypervisor techniques for anti-cheat research.  
  <https://bbs.kanxue.com/thread-286089.htm>
- `[researcher-blog | zh-cn | medium]` SegmentFault article on QEMU/KVM + Moonlight streaming/VM-based cheating bypass and anti-cheat countermeasures.  
  <https://segmentfault.com/a/1190000044257670>
- `[video | zh-cn | medium]` Bilibili video on Tiger VT (Intel VT-x) hypervisor-based debugger bypassing AEC/ACE/BE/NP anti-cheat protections with x64dbg.  
  <https://www.bilibili.com/video/BV1xtQeYVEed/>
- `[personal-blog | ja | low]` Qiita memo on Type-1/2 hypervisors (Xen, ESXi, Hyper-V, KVM).  
  <https://qiita.com/zundamon_IT/items/9656c9ec035482a010bc>
- `[personal-blog | ja | low]` Qiita hands-on Type-1 AArch64 raspvisor on RPi3 using ARMv8 VE.  
  <https://qiita.com/555hamano/items/15fcee8ef1cc49534cc1>
- `[researcher-blog | ko | low]` Korean Hyper-V 1-day analysis of CVE-2024-38080 via patch diff on Vid!VidExoBrokerIoctlReceive overflow.  
  <https://hackyboiz.github.io/2024/09/01/pwndorei/hyperv-1dayclass_CVE-2024-38080/>


### ECOSYSTEM

#### Cheat Development — General  _(n=74)_

- `[researcher-blog | en | medium]` Rubyeex developer blog covering cheat and reverse engineering topics.  
  <https://www.rubyeex.dev/blog>
- `[forum-thread | en | medium]` Voidex cheats forum thread discussing whether cheating is safe in 2026.  
  <https://voidexcheats.com/forum/is-cheating-safe-2026>
- `[tor-onion | en | medium]` Hacker Steam onion SEO reference page covering gaming hacks, anti-cheat detection and game modification.  
  <http://hackextgzvgz2wqi5kajrxypmgt5dn44nw7sluew3wvliqexidbmncid.onion/>
- `[forum-thread | ja | medium]` 5ch beginner-cheat thread part2 early posts comparing Cheat Engine vs Usamimi for decimal values.  
  <https://medaka.5ch.net/test/read.cgi/mmosaloon/1461661545/94-n>
- `[forum-thread | ko | medium]` DogDrip Korean forum thread in a serialized game-hack development series covering assembly and memory modification.  
  <https://www.dogdrip.net/gameserial/38786815>
- `[forum-thread | ko | medium]` DogDrip Korean forum post in the game-hack development serialization covering asm and memory mod techniques.  
  <https://www.dogdrip.net/index.php?category=35957111&document_srl=45294283&m=1&mid=doc&page=17>
- `[forum-thread | ko | medium]` Ruliweb thread on BF6 cheat tech evolution from DLL injection to kernel driver to DMA, with secure boot discussion.  
  <https://bbs.ruliweb.com/community/board/300143/read/76031122>
- `[forum-index | pl | medium]` CSHacked.pl Narzedzia (tools) subforum listing cheat tools.  
  <https://www.cshacked.pl/narz%C4%99dzia-f566/?page=3>
- `[forum-index | ru | medium]` yougame subforum index for cheat development/releases including Fortnite cheat source and driver threads.  
  <https://yougame.biz/forums/909/>
- `[forum-thread | ru | medium]` BHF multi-page thread (page 2) on cheat development / anti-cheat bypass topic.  
  <https://bhf.io/threads/354832/page-2>
- `[forum-thread | ru | medium]` BHF long-running thread (page 12) in cheat scene / anti-cheat bypass discussion.  
  <https://bhf.io/threads/54525/page-12>
- `[forum-index | ru | medium]` Cheat-Master.ru forum subforum index page 295.  
  <http://cheat-master.ru/forum/295>
- `[forum-thread | ru | medium]` Cheat-Master.ru forum thread 287-756168 in private cheats subforum.  
  <https://cheat-master.ru/forum/287-756168-1>
- `[researcher-blog | ru | medium]` GameBreaker beginner blog explaining external, internal, kernel, DMA cheats and BYOVD.  
  <https://gamebreaker.ru/blog/chity-v-igrah-chto-eto-i-kak-oni-rabotayut>
- `[researcher-blog | ru | medium]` Habr technical teardown of CS2 cheat software internals.  
  <https://habr.com/ru/post/1012168>
- `[forum-index | ru | medium]` Ring-1.io Russian/CIS anti-cheat reversing community portal front page.  
  <https://ring-1.io/>
- `[forum-thread | tr | medium]` TurkHackTeam thread recommending GHA, GuidedHacking, UC, MPGH for learning cheat development.  
  <https://www.turkhackteam.org/konular/oyun-hilesi-nasil-kodlanir.2051170/>
- `[personal-blog | zh-cn | medium]` Zhihu article covering cheat injection fundamentals.  
  <https://zhuanlan.zhihu.com/p/546877394>
- `[forum-thread | zh-cn | medium]` Kanxue reverse-engineering of a moduleless commercial cheat driver sold in cheat-dev community.  
  <https://bbs.kanxue.com/thread-289059.htm>
- `[forum-thread | zh-cn | medium]` Kanxue Legend private-server cheat development writeup with source code.  
  <https://bbs.kanxue.com/thread-285681.htm>
- `[forum-thread | zh-cn | medium]` ijingyi memory monitor + diff tool paired with NinDriver.sys kernel driver.  
  <https://bbs.ijingyi.com/thread-14363637-1-1.html>
- `[forum-thread | zh-cn | medium]` JingYi forum thread with memory monitor + diff tool source and compiled build using NinDriver.sys kernel driver.  
  <https://bbs.ijingyi.com/forum.php?extra=&highlight=%E5%8F%8D%E4%BD%9C%E5%BC%8A&mobile=no&mod=viewthread&page=1&tid=14203116>
- `[forum-thread | zh-cn | medium]` 125.la thread discussing DLL injection into memory-protected games via driver-level techniques.  
  <https://bbs.125.la/thread-14302312-1-1.html>
- `[forum-thread | zh-cn | medium]` 125.la thread releasing free keyboard/mouse driver simulator (winIO/winR0, PS/2) bypassing TP hidusb stack.  
  <https://bbs.125.la/thread-14832842-1-1.html>
- `[forum-thread | zh-cn | medium]` Baidu Tieba CSGO cheat taxonomy post distinguishing internal DLL-injection (RCS auto) vs external (TCP.exe disguise) cheats.  
  <https://tieba.baidu.com/p/8216043696>
- `[video | zh-cn | medium]` Intro video to game cheats referencing PUBG '神仙服' god-tier server cheat scene.  
  <https://www.bilibili.com/video/BV1A4411p7xT/>
- `[video | zh-cn | medium]` Video on a Rainbow Six Siege cheat abusing the anti-cheat notification to draw images.  
  <https://www.bilibili.com/video/BV1wQY76MEuP/>
- `[personal-blog | zh-cn | medium]` Hardcore explainer on kernel-driver cheat counters, fileless/memory-load, and nested VT.  
  <https://www.bilibili.com/read/cv72713>
- `[directory-index | en | low]` Feedspot directory of top 35 game cheating/hacking forums including MPGH, SKYCheats, InfoCheats.  
  <https://forums.feedspot.com/game_cheating_and_hacking_forums/>
- `[forum-thread | en | low]` BleepingComputer gaming forum thread discussing Cheat Engine and general cheating tools.  
  <https://www.bleepingcomputer.com/forums/t/137894/cheating-tools/>
- `[github-repo | en | low]` PS5 jailbreak HEN with cheat engine for JSON/SHN/MC4/ShnExt, pulling HEN-Cheats-Collection and PS-Game-Patch.  
  <https://github.com/aydencharles/onionHEN>
- `[forum-index | ja | low]` 2ch cheats/mods board index listing PUBG/PS4/Monster Strike/Pokemon GO/vitacheat threads.  
  <https://medaka.2ch.net/gameurawaza/subback.html>
- `[news-article | ko | low]` Korean Boannews article (desktop mirror) on Discord-distributed cheat malware infecting non-players.  
  <http://www.boannews.com/media/view.asp?idx=99344&kind=14>
- `[forum-thread | pl | low]` Polish cshacked.pl question thread about YimMenu for GTA V with EAC bypass context.  
  <https://www.cshacked.pl/pytanie-odnosnie-yim-t188962>
- `[forum-index | pl | low]` Index page of Polish cheat forum CSHacked.pl covering czity, bugi, hacki, boty.  
  <https://www.cshacked.pl/index.php>
- `[forum-index | pl | low]` Root page of CSHacked.pl Polish gaming cheat forum.  
  <https://www.cshacked.pl/>
- `[news-article | ru | low]` Xakep.ru 2018 roundup of apps/tools for game hacking.  
  <https://xakep.ru/2018/12/04/apps4hack/>
- `[forum-thread | ru | low]` Russian anonymcheats.ru release thread for the free Instancy tool marked use-at-own-risk.  
  <https://anonymcheats.ru/threads/instancy-free.730/>
- `[forum-index | ru | low]` 4cheaT forum root, Russian cheat development and marketplace index.  
  <https://4cheat.org/>
- `[forum-thread | ru | low]` cheat-master.ru GTA JayKoZa External Mod Menu 2.0.0 thread discussing DMA vs non-DMA cheat writing.  
  <https://cheat-master.ru/forum/179-615472-3>
- `[forum-thread | ru | low]` cheat-master.ru beginner glossary thread on cheat terminology.  
  <https://cheat-master.ru/forum/14-389877-1>
- `[forum-thread | ru | low]` cheat-master.ru SA:MP cheats FAQ thread describing cheat types.  
  <https://cheat-master.ru/forum/14-611586-1>
- `[forum-thread | ru | low]` cheat-master.ru SA:MP cheats and NOPs FAQ thread.  
  <https://cheat-master.ru/forum/50-684070-1>
- `[vendor-site | ru | low]` ProCheat glossary page defining cheat-scene terminology.  
  <https://procheat.pro/slovar>
- `[personal-blog | ru | low]` Pikabu longform on history of game cheating covering PunkBuster and VAC.  
  <https://pikabu.ru/story/chityi_i_chitkodyi_istoriya_chitinga_8560457>
- `[forum-index | ru | low]` Pikabu Cheater/Cheats tag stream on anti-cheat policy psychology.  
  <https://pikabu.ru/tag/%D0%A7%D0%B8%D1%82%D0%B5%D1%80,%D0%A7%D0%B8%D1%82%D1%8B>
- `[forum-index | ru | low]` Pikabu Online-games + Cheats tag aggregating motherboard-level anti-cheat commentary.  
  <https://pikabu.ru/tag/%D0%9E%D0%BD%D0%BB%D0%B0%D0%B9%D0%BD-%D0%B8%D0%B3%D1%80%D1%8B,%D0%A7%D0%B8%D1%82%D1%8B>
- `[forum-index | tr | low]` Turkish MMO/cheat forum root index page.  
  <https://forum.turkmmo.com/>
- `[news-article | zh-cn | low]` Biligame CN news piece on 2026 cheat tool breakdown and GitHub trends.  
  <https://www.biligame.com.cn/gamenews/2026yhjmddsmrjkykgncxgyzmjbdcljqj/>
- `[forum-thread | zh-cn | low]` 52pojie analysis of iOS TouchSprite 2.3.8 cheat (Cydia injection, OC hooks, coordinate spoofing).  
  <https://www.52pojie.cn/thread-1444925-1-1.html>
- `[forum-thread | zh-cn | low]` 52pojie analysis of Android location-spoof cheat injecting system_server via SO-based Java hook.  
  <https://www.52pojie.cn/thread-602933-1-1.html>
- `[forum-thread | zh-cn | low]` 52pojie iOS cheat-assistant reverse — dylib analysis, Tweak.xm, exitWithTip.  
  <https://www.52pojie.cn/thread-1891981-1-1.html>
- `[forum-index | zh-cn | low]` ijingyi user Q&A page listing bounty questions (HWID spoof, hardware ban help).  
  <https://bbs.ijingyi.com/plugin.php?id=we_qa&mod=view&uid=261981&screening=0&page=2&mobile=no>
- `[forum-thread | zh-cn | low]` 125.la thread sharing open-source E-language LAN mass-control / screen-wall tool.  
  <https://bbs.125.la/thread-14830168-1-1.html>
- `[forum-thread | zh-cn | low]` 125.la thread analyzing risk-control systems and reversing Bilibili X-Trace-id algorithm.  
  <https://bbs.125.la/thread-14540958-1-1.html>
- `[archive-mirror | zh-cn | low]` GitCode/CSDN mirror of SangGuo's WeChat multi-open personal dev tool writeup.  
  <https://gitcode.csdn.net/6a295c0410ee7a33f27a8dd4.html>
- `[personal-blog | zh-cn | low]` Chinese-forum directory blog page reviewing JingYi forum history, 125.la to ijingyi.com redirect, and grey-area cheat content.  
  <https://chdh.me/tools/learn/forum-cn/125/>
- `[forum-thread | zh-cn | low]` Baidu Tieba PUBG cheat-prevalence analysis citing Korean MMO lineage and client-side logic as lowering the cheat barrier.  
  <https://tieba.baidu.com/p/8847150227>
- `[video | zh-cn | low]` Bilibili CE tutorial on finding base addresses, heap and stack memory, for beginner cheat-script developers.  
  <https://www.bilibili.com/video/BV1Bb4y1i7M1/>
- `[personal-blog | zh-cn | low]` Bilibili opus article on Cheat Engine basics tutorial.  
  <https://www.bilibili.com/opus/290750839055099181>
- `[video | zh-cn | low]` Bilibili video on cheat principles with CE: base-address updates and signature scanning.  
  <https://www.bilibili.com/video/BV1mVKP6rEWb/>
- `[video | zh-cn | low]` Bilibili video on WorkBuddy MCP bridging Cheat Engine for AI-driven automatic memory analysis.  
  <https://www.bilibili.com/video/BV1T24y1Q7D9/>
- `[personal-blog | zh-cn | low]` Bilibili article tutorial on Cheat Engine code injection from yxfzedu.com cheat/anti-cheat school.  
  <https://www.bilibili.com/read/cv27762255/>
- `[video | zh-cn | low]` Bilibili article/video on Cheat Engine 7.4 overview.  
  <https://www.bilibili.com/video/BV11FWMeEEss/>
- `[video | zh-cn | low]` Bilibili video showcasing a DIY mobile PUBG autoclicker (relay-based 'physical cheat').  
  <https://www.bilibili.com/video/BV1k4411o7de/>
- `[personal-blog | zh-cn | low]` Article on a developer-made fake PUBG cheat designed to trap would-be cheaters.  
  <https://www.bilibili.com/read/cv21560852/>
- `[archive-mirror | en | adjacent]` githacks mirror site that occasionally mirrors back.engineering AC reversing writeups.  
  <https://githacks.org/>
- `[tor-onion | en | adjacent]` XSSF Forum onion landing page behind DDoS verification; XSS.is-style hacking forum lead.  
  <http://xssfnet2env65wnrlixkn4io3gzukirz7w767gdilk64iq6dg33jwsad.onion/>
- `[personal-blog | vi | adjacent]` Vietnamese blog on CreeHack, an Android in-app purchase cheat without root.  
  <https://yeuapk.com/creehack-full-hack-game-khong-can-root-cho-android/>
- `[personal-blog | vi | adjacent]` Vietnamese tutorial on using GameCIH to cheat Android games.  
  <http://yeuapk.com/huong-dan-hack-game-cho-android-voi-gamecih-co-hinh-anh/>
- `[forum-index | zh-cn | adjacent]` JingYi forum attachment subdomain index page.  
  <https://att.ijingyi.com/forum.php>
- `[forum-thread | zh-cn | adjacent]` NodeSeek post requesting help downloading an attachment from JingYi forum.  
  <https://www.nodeseek.com/post-490431-1>
- `[forum-thread | en | off-topic]` BleepingComputer thread on using Cheat Engine to cheat at Flash games.  
  <https://www.bleepingcomputer.com/forums/t/163979/how-to-cheat-at-flash-games/>
- `[forum-thread | pl | off-topic]` Polish cshacked.pl thread for a GTA V Online 1.71 Enhanced mod menu stats editor.  
  <https://www.cshacked.pl/gta-v-online-171-enhanced-mod-menu-stats-editor-t187770/>

#### Cheat Markets / Sellers  _(n=60)_

- `[forum-thread | en | high]` EP Fortnite-trading listing bundling a Fortnite cheat with HWID spoofer and unban service.  
  <https://www.elitepvpers.com/forum/fortnite-trading/4582152-fortnite-cheat-hwid-spoofer-unban-fortnite.html>
- `[vendor-site | en | high]` Vendor landing page selling Fortnite cheats.  
  <https://fortnitecheats.net/>
- `[retail-store | en | high]` Salty Shop reseller product page for Fecurity Fortnite cheat plus accounts.  
  <https://saltyshop.cc/products/fortnite>
- `[vendor-site | en | high]` NexusTools paid Fortnite cheat listing claiming kernel bypass and HWID spoofer.  
  <https://nexustools.net/tool.html?id=fortnite-cheat>
- `[vendor-site | en | high]` Commercial Fortnite ESP+aimbot vendor features page.  
  <https://fortniteaimbot.com/features/>
- `[vendor-site | en | high]` AncientHack vendor homepage marketing premium Fortnite cheats with claimed active EAC bypass.  
  <https://ancienthack.com/en>
- `[vendor-site | en | high]` FNCheat vendor EAC-undetected status checklist page for their Fortnite cheat.  
  <https://fncheat.com/forum/undetected-status/>
- `[vendor-site | en | high]` FNCheat buyer review by patchDayMike of post-EAC-patch rebuild time for the Fortnite cheat.  
  <https://fncheat.com/reviews/fortnite-eac-update-review-patchdaymike/>
- `[vendor-site | en | high]` FNCheat vendor homepage selling Fortnite ESP/aimbot/radar cheat package.  
  <https://fncheat.com/>
- `[forum-index | en | high]` FNCheat vendor forum index for Fortnite cheat customers.  
  <https://fncheat.com/forum/>
- `[vendor-site | en | high]` Vendor Fortnite cheat download landing page for the 2026 package.  
  <https://fortniteaimbot.com/fortnite-cheat-download/>
- `[forum-index | en | high]` CheatGlobal forum tag index listing Fortnite aimbot vendor threads like ngrhook and SEKAHOOK.  
  <https://cheatglobal.com/tags/fortnite-aimbot/>
- `[vendor-site | en | high]` BulkScript multi-game cheat vendor homepage listing Fortnite among 12+ titles.  
  <https://bulkscript.com/>
- `[vendor-site | en | high]` Tateware vendor buying guide on Fortnite cheat market consolidation and HWID spoofer necessity in 2026.  
  <https://tateware.com/blog/buy-fortnite-cheats-safely-2026>
- `[vendor-site | en | high]` Tateware vendor review ranking 2026 Fortnite cheat providers.  
  <https://tateware.com/blog/best-fortnite-cheats-2026.html>
- `[vendor-site | en | high]` Vantage market-analysis blog on Russian/CIS forums as largest cheat-dev hubs post-2024 crackdowns.  
  <https://vantage.sale/blog/why-fortnite-cheats-are-more-popular-than-ever-in-2026>
- `[retail-store | en | high]` CheatSupply clearnet Fortnite cheat marketplace with pricing and crypto/QR payment flow.  
  <https://cheatsupply.com/fortnite-cheats>
- `[vendor-site | en | high]` Tateware ranking of tested undetected Fortnite cheats for 2026.  
  <https://tateware.com/blog/best-fortnite-cheats-2026>
- `[vendor-docs | en | high]` CheatSupply guide covering externals, colorbots and 2026 kernel-cheat pricing floor.  
  <https://cheatsupply.com/guides/best-fortnite-cheats>
- `[vendor-site | mixed | high]` Multilingual vendor product page for a 2026 Fortnite mod menu cheat.  
  <https://fortniteaimbot.com/fortnite-mod-menu/>
- `[forum-index | ru | high]` yougame.biz tag index for 'buy Fortnite cheat' listings — cheat marketplace.  
  <https://yougame.biz/tags/kupit-chit-dlja-fortnite/>
- `[retail-store | en | medium]` ProCheat EN storefront landing page selling private cheats for games.  
  <https://procheat.pro/en>
- `[news-article | en | medium]` The Hacker News Dec 2026 report on 5000+ fake game-cheat lures on Hugging Face and GitHub pushing infostealers via ClickFix.  
  <https://thehackernews.com/2026/12/hackers-flood-hugging-face-and-github.html>
- `[news-article | en | medium]` TechRadar Dec 2026 coverage of the fake game-cheat spam campaign on Hugging Face and GitHub.  
  <https://www.techradar.com/pro/security/attackers-spam-hugging-face-and-github-with-thousands-of-fake-game-cheat-pages-steering-users-toward-malware>
- `[news-article | en | medium]` Technology.org Dec 2 2026 writeup of JFrog-sourced fake cheat infostealer campaign on HF and GitHub.  
  <https://www.technology.org/2026/12/02/fake-game-cheats-hugging-face-github-infostealer-jfrog/>
- `[personal-blog | ja | medium]` Ameblo post on Epic Games lawsuit forcing cheat sellers to publish worldwide apology videos.  
  <https://ameblo.jp/ichigochoco100/entry-12877657260.html>
- `[misc | ja | medium]` Japanese Trustpilot review page for cheat vendor chestercheats.com.  
  <https://jp.trustpilot.com/review/chestercheats.com>
- `[vendor-site | ko | medium]` Korean localization of Buffgod cheat marketplace landing page.  
  <https://buffgod.com/ko>
- `[forum-thread | pl | medium]` Polish cshacked.pl thread discussing the paid GoCheats HumanAim external cheat for CS:GO.  
  <https://www.cshacked.pl/gocheats-humanaim-t116068/>
- `[forum-index | ru | medium]` Zelenka/Lolz Russian forum root — cheat and account marketplace.  
  <https://zelenka.guru/>
- `[forum-index | ru | medium]` YouGame.biz forum root — Russian cheat marketplace index covering Fortnite DMA, KMBox/Makcu and DMA firmware subforums.  
  <https://yougame.biz/>
- `[forum-index | ru | medium]` Lolz.live (Lolzteam) Russian social engineering forum root index.  
  <https://lolz.live/>
- `[forum-index | ru | medium]` Lolz.live main social-engineering forum index containing Fortnite cheats/guides subsections.  
  <https://lolz.live/forums/9/>
- `[forum-index | ru | medium]` Lolz.live Freebies subforum index with Fortnite cheats and guides categories.  
  <https://lolz.live/forums/790>
- `[forum-index | ru | medium]` Lolz.live EFT: Arena subforum discussion/cheats category page.  
  <https://lolz.live/forums/1036/>
- `[forum-thread | ru | medium]` BHF thread on paid cheat installation naming Inuria/Rectvar/Iwebz with HWID/IP ban warnings.  
  <https://bhf.io/threads/524867/>
- `[forum-thread | ru | medium]` Cheat-Master.ru private Rust cheat thread with EAC bypass and built-in HWID spoofer.  
  <https://cheat-master.ru/forum/232-761137-1>
- `[forum-thread | ru | medium]` Cheat-Master.ru Ring1 EFT cheat thread, BattlEye undetected with static HWID spoofer.  
  <https://cheat-master.ru/forum/232-785194-1>
- `[forum-thread | ru | medium]` Cheat-Master.ru private Rust cheat thread with EAC bypass and HWID spoofer features.  
  <https://cheat-master.ru/forum/315-794840-1>
- `[forum-thread | ru | medium]` Cheat-Master.ru RageMP lag switch cheat thread (wallbangs via desync).  
  <https://cheat-master.ru/forum/184-797709-1>
- `[forum-thread | ru | medium]` anonymcheats.ru AYE CHEAT v2345 undetected thread (non-EAC game).  
  <https://anonymcheats.ru/threads/aye-cheat-v2345-no-eac.421/>
- `[retail-store | tr | medium]` Turkish cheat vendor Hilecim selling undetected aimbots for Fortnite/CS2/Rust/BO6.  
  <https://hilecim.com/>
- `[retail-store | tr | medium]` Hilevadisi Turkish cheat store selling Fortnite/Valorant/Rust/CS2 plus HWID spoofer with crypto pay.  
  <https://hilevadisi.com/>
- `[video | zh-cn | medium]` Exposé video on the hardcore PUBG cheat-selling scene.  
  <https://www.bilibili.com/video/BV1Mv411z7wD/>
- `[retail-store | en | low]` Evicted writeup about Rob Run cheats and the Recon feature.  
  <https://evicted.wtf/page-83-rob-run-cheats>
- `[retail-store | en | low]` Evicted article on Rob Run skin changer and skin unlocks.  
  <https://evicted.wtf/page-167-rob-run-skin-changer>
- `[retail-store | en | low]` Evicted writeup on Rob Run eviction mechanics.  
  <https://evicted.wtf/page-95-rob-run-eviction>
- `[wiki | en | low]` Wikipedia article profiling the Nulled cracking forum, adjacent to the underground cheat/crack scene.  
  <https://en.wikipedia.org/wiki/Nulled>
- `[forum-thread | ko | low]` Dogdrip explainer on cheat market economics and profit thresholds versus anti-cheat strength.  
  <https://www.dogdrip.net/422044805>
- `[forum-thread | pl | low]` Polish cshacked.pl archived list of paid CS:GO cheat providers (SourceHack, Iniuria, vermilion, etc.).  
  <https://www.cshacked.pl/lista-p%C5%82atnych-cheat%C3%B3w-do-csgo-t117829/>
- `[forum-thread | pl | low]` Polish cshacked.pl thread with CS cheat recommendations for main accounts and legit-looking stats advice.  
  <https://www.cshacked.pl/najlepsze-cheaty-pod-maina-t167775/>
- `[forum-thread | pl | low]` Polish cshacked.pl user request for a ~50 PLN CS:GO paid cheat.  
  <https://www.cshacked.pl/szukam-dobry-hack-~50-z%C5%82-t66247/>
- `[forum-index | ru | low]` Lolz.live test/category mirror listing Cheats Fortnite plus PUBG/CS2/Valorant/Overwatch/Dota2.  
  <https://lolz.live/forums/test-forum/>
- `[forum-thread | tr | low]` DonanimArsivi thread discussing trust of cheat-global site and EAC NullClient errors.  
  <https://forum.donanimarsivi.com/konu/cheat-global-guvenilir-mi.1100671/>
- `[news-article | zh-cn | low]` 17173 news on Inazuma Eleven trainer promo marketed as bypassing anti-cheat.  
  <https://news.17173.com/content/11122025/205135941.shtml>
- `[vendor-site | en | adjacent]` WizeCheats Arc Raiders Fecurity cheat with built-in spoofer and ESP.  
  <https://wizecheats.ru/en/chity-arc-raiders/fecurity>
- `[vendor-site | en | adjacent]` WizeCheats English storefront index for private game cheats.  
  <https://wizecheats.ru/en>
- `[vendor-site | en | adjacent]` WizeCheats Dark and Darker Arcane cheat plus spoofer bundle page.  
  <https://wizecheats.ru/en/chity-dark-and-darker/arcane>
- `[vendor-site | en | adjacent]` GameBreaker WarDogs cheats product listing.  
  <https://gamebreaker.ru/en/game/wardogs>
- `[tor-onion | ru | adjacent]` Tor onion mirror of Exploit.in, a Russian-language exploit/malware/crack forum with cheat trade and reversing sections.  
  <http://exploitivzcm5dawzhe6c32bbylyggbjvh5dyvsvb5lkuz5ptmunkmqd.onion/>

#### Account Markets  _(n=13)_

- `[forum-index | en | high]` EliteP vpers Fortnite trading subforum index for account and item marketplace threads.  
  <https://www.elitepvpers.com/forum/fortnite-trading/>
- `[news-article | vi | medium]` Vietnamese GameK article on a 14-year-old joining a Fortnite account-cracking crew.  
  <https://gamek.vn/gia-nhap-biet-doi-hack-fortnite-cau-be-14-tuoi-bong-choc-doi-doi-tro-thanh-nguoi-giau-co-20190102122120041.chn>
- `[wiki | en | low]` Wikipedia article on OGUsers account-trading/SIM-swap forum with repeated database dumps.  
  <https://en.wikipedia.org/wiki/OGUsers>
- `[wiki | en | low]` Wikipedia article on the Genesis Market bot-shop seized by the FBI in 2023.  
  <https://en.wikipedia.org/wiki/Genesis_Market>
- `[forum-thread | ru | low]` BHF 2018 vendor thread selling 400+ Fortnite keys.  
  <https://bhf.io/threads/32658/>
- `[forum-index | ru | low]` BHF uplay tag index listing Origin/Uplay/Fortnite combolist bases for credential stuffing.  
  <https://bhf.io/tags/uplay/page-2>
- `[forum-thread | ru | low]` BHF vendor thread selling Xbox Fortnite Eon cosmetic account with 2000 Vbucks.  
  <https://bhf.io/threads/391646/>
- `[forum-index | ru | low]` BHF for-sale forum index where Fortnite VK group and account sales are listed.  
  <https://bhf.io/forums/prodazha-sale/page-1464?order=post_date&direction=asc>
- `[forum-thread | ru | low]` BHF 2017 Fortnite key giveaway thread.  
  <https://bhf.io/threads/423831/>
- `[forum-thread | ru | low]` BHF [P.K] Fortnite Project thread for skin/account checker.  
  <https://bhf.io/threads/482062/>
- `[forum-index | ru | adjacent]` BHF checkers subforum index listing Fortnite B/C OptimOS checker tool.  
  <https://bhf.io/forums/11/page-5>
- `[forum-index | ru | adjacent]` BHF bruteforce software subforum hosting Fortnite Cracker By Crank Proxyless CPM9k+ listing.  
  <https://bhf.io/forums/bruteforce_soft/page-3>
- `[forum-index | ru | adjacent]` BHF checker tag index including 2021 request for Fortnite Checker tool.  
  <https://bhf.io/tags/cheker/>

#### Cheat Sellers (individual)  _(n=12)_

- `[vendor-site | en | high]` Overlayhack vendor page describing EAC/EAAC/Javelin bypass via manual-map driver and hidden system thread.  
  <https://overlayhack.com/eac-eaac-anti-cheat-bypass>
- `[retail-store | en | high]` VindyCheats private Fortnite external vendor marketing page claiming undetected 2026 status.  
  <https://vindycheats.com/fortnite-undetected/>
- `[vendor-site | ru | medium]` ProCheat Arcane developer vendor page selling multi-game cheats including Fortnite.  
  <https://procheat.pro/developer/arcane>
- `[retail-store | ru | medium]` ProCheat vendor page for Crooked Arms developer selling EFT/DayZ/CoD private cheats.  
  <https://procheat.pro/developer/crooked-arms>
- `[forum-thread | pl | low]` Polish cshacked.pl thread with reviews and questions about the GoCheats cheat provider.  
  <https://www.cshacked.pl/gocheats-opinia-i-pytanie-t99966/>
- `[forum-thread | pl | low]` Polish cshacked.pl GoCheats purchase thread with HumanAim pricing in PLN/PSC.  
  <https://www.cshacked.pl/gocheats-opinie-i-sprawa-kupna-t87194/>
- `[forum-thread | pl | low]` Polish cshacked.pl general GoCheats CS discussion thread.  
  <https://www.cshacked.pl/gocheats-t141134/>
- `[forum-thread | ru | low]` WH-SATANO Hunt: Showdown private cheat sales thread on anonymcheats.ru bundling an HWID spoofer.  
  <https://anonymcheats.ru/threads/hunt-showdown-privatnyi-chit-wh-satano-149-r-1-den.709/>
- `[forum-thread | ru | low]` 4cheat.org ANCIENT Apex cheat release thread by mrly_ancient.  
  <https://4cheat.org/threads/ancient-cheat-apex.266308/>
- `[retail-store | ru | low]` GameBreaker catalog page selling Squad cheats.  
  <https://gamebreaker.ru/game/squad>
- `[retail-store | ru | low]` GameBreaker Warface private cheats catalog page.  
  <https://gamebreaker.ru/game/warface>
- `[retail-store | ru | low]` GameBreaker Battlefield 6 cheats catalog page with anti-ban advertising.  
  <https://gamebreaker.ru/game/cheats-battlefield-6>


### REVERSING

#### Game Reverse Engineering — General  _(n=73)_

- `[github-repo | en | high]` Awesome-list repo aggregating game-security and anti-cheat reverse-engineering resources.  
  <https://github.com/gmh5225/awesome-game-security>
- `[video | en | medium]` YouTube channel linked from the RE/underground blog cluster covering reversing content.  
  <https://www.youtube.com/channel/UCRBuhH1Nvyqc2dfyzB0mMAw>
- `[github-repo | en | medium]` Maurice Heumann (momo5502) GitHub profile, AC emulator and boiii Call of Duty client author.  
  <https://github.com/momo5502>
- `[researcher-blog | en | medium]` momo5502 Navaja Negra 2024 talk on Windows user-space emulator for DRM/anti-cheat analysis.  
  <https://momo5502.com/posts/2024-10-04-the-art-of-windows-user-space-emulation/>
- `[researcher-blog | en | medium]` momo5502 blog post auditing AI-agent-generated decompilation of Modern Warfare 2.  
  <https://momo5502.com/posts/2026-08-22-mw2-decompilation-audit/>
- `[researcher-blog | en | medium]` momo5502 writeup reverse engineering integrity checks in Call of Duty Black Ops 3.  
  <https://momo5502.com/posts/2022-11-17-reverse-engineering-integrity-checks-in-black-ops-3/>
- `[researcher-blog | en | medium]` momo5502 blog post on AI-agent assisted game decompilation project.  
  <https://momo5502.com/posts/2026-10-09-game-decompilation/>
- `[forum-thread | en | medium]` OwnedCore thread on WoW/Warden reverse-engineering toolchain: static obf, anti-debug, TLS callbacks, RET-based call detection.  
  <https://www.ownedcore.com/forums/world-of-warcraft/world-of-warcraft-bots-programs/wow-memory-editing/647309-my-assumptions-of-tools-skills-required-reverse-engineer-correct.html>
- `[researcher-blog | ja | medium]` Zenn Japanese technical article covering game reversing or anti-cheat research topic.  
  <https://zenn.dev/nomuraya/articles/52e546432fb98402f368>
- `[researcher-blog | ja | medium]` Qiita Japanese technical article on game reversing or anti-cheat RE.  
  <https://qiita.com/Nekonecode/items/c3e796a38dd8f5fe3125>
- `[researcher-blog | ja | medium]` Qiita Japanese article covering reverse engineering techniques relevant to anti-cheat.  
  <https://qiita.com/lalafell/items/444b0690141c067aa44c>
- `[researcher-blog | ko | medium]` Theori Korean blog post in the game-hacking series covering anti-cheat and kernel exploit techniques including DKOM.  
  <https://theori.io/ko/blog/game-hacking-5>
- `[researcher-blog | ko | medium]` Theori Korean Medium writeup part 4 on speed hacks via API hooks on QueryPerformanceCounter and Cheat Engine usage.  
  <https://blog.theori.io/game-hacking-4-29dcf7655687>
- `[researcher-blog | ko | medium]` Theori KR blog mirror of the speed-hack writeup covering QueryPerformanceCounter API hooking with Cheat Engine.  
  <https://theori.io/ko/blog/game-hacking-4>
- `[researcher-blog | ko | medium]` Theori KR intro-level writeup explaining game cheat principles accessible to beginners.  
  <https://theori.io/ko/blog/game-hacks-cheats-principles>
- `[news-article | ru | medium]` Xakep.ru 2019 primer on game hacking techniques.  
  <https://xakep.ru/2019/04/11/games-hacking/>
- `[news-article | ru | medium]` Xakep.ru 2019 part-2 primer on game hacking techniques.  
  <https://xakep.ru/2019/05/06/games-hacking-2/>
- `[forum-index | ru | medium]` yougame.biz reverse-engineering tag index (page 2) listing threads including EAC UserMode x86 reversal, NMI bypass, EOS.sys init.  
  <https://yougame.biz/tags/reverse-engineering/page-2>
- `[forum-index | ru | medium]` yougame Game RE / IDA Pro subforum — core reversing discussion hub.  
  <https://yougame.biz/threads/265942/>
- `[tor-onion | ru | medium]` XSS.is Russian exploit-dev, malware, cracking and reversing forum onion mirror with cheat/game reversing sections.  
  <http://xssforumv3isucukbxhdhwz67hoa5e2voakcfkuieq4ch257vsburuid.onion/>
- `[forum-thread | zh-cn | medium]` Older Pediy forum thread on game/kernel reverse engineering techniques.  
  <https://bbs.pediy.com/thread-87190-1.htm>
- `[forum-thread | zh-cn | medium]` 52pojie thread on Cheat Engine / ReClass / kernel protection bypass cheat teardown.  
  <https://www.52pojie.cn/thread-1314107-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread on CE/ReClass and kernel protection bypass for cheat teardowns.  
  <https://www.52pojie.cn/thread-823554-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese cracking forum thread on cheat teardown and bypass techniques.  
  <https://www.52pojie.cn/thread-440208-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread on CE/ReClass/kernel protection bypass, cheat teardown.  
  <https://www.52pojie.cn/thread-1646195-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread covering kernel protection bypass and cheat reverse-engineering.  
  <https://www.52pojie.cn/thread-2017304-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread on Cheat Engine / ReClass / kernel bypass cheat teardown.  
  <https://www.52pojie.cn/thread-2007041-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread on cheat/anti-cheat kernel-level teardown.  
  <https://www.52pojie.cn/thread-1842197-1-1.html>
- `[forum-index | zh-cn | medium]` Kanxue subforum index sorted by latest posts covering reverse engineering and anti-cheat.  
  <https://bbs.kanxue.com/forum-4-1.htm?orderby=lastpid&digest=0>
- `[forum-index | zh-cn | medium]` 52pojie subforum listing filtered to game reversing / anti-cheat threads.  
  <https://www.52pojie.cn/forum.php?fid=59&filter=author&mod=forumdisplay&orderby=dateline&typeid=159>
- `[forum-index | zh-cn | medium]` Kanxue software-reverse subforum index listing anti-cheat and driver RE threads.  
  <https://bbs.kanxue.com/forum-4-3-2_0_0_0.htm>
- `[forum-thread | zh-cn | medium]` Kanxue walkthrough of reversing a game-driver protection scheme using ntoskrnl.  
  <https://bbs.kanxue.com/thread-275397.htm>
- `[forum-thread | zh-cn | medium]` Kanxue walkthrough reverse engineering a game driver's protection via ntoskrnl base, KiSystemStartup, and callbacks.  
  <https://bbs.kanxue.com/thread-290352-1.htm>
- `[forum-thread | zh-cn | medium]` 52pojie CSGO AliveNK V617 cheat analysis — result.dll remote-thread injection.  
  <https://www.52pojie.cn/thread-1639292-1-1.html>
- `[forum-index | zh-cn | medium]` ijingyi reverse-engineering/security subforum index, page 9.  
  <https://bbs.ijingyi.com/forum-206-9.html>
- `[forum-index | zh-cn | medium]` 125.la Windows reverse-engineering subforum index (fid=206).  
  <https://bbs.125.la/forum.php?fid=206&mobile=no&mod=forumdisplay&page=1>
- `[researcher-blog | zh-cn | medium]` FreeBuf Chinese writeup on CTF Pwn challenge EzQtest with QEMU DMA OOB write primitive.  
  <https://www.freebuf.com/articles/game/408505.html>
- `[github-repo | en | low]` Unofficial reverse-engineered client for Call of Duty: Black Ops Cold War.  
  <https://github.com/momo5502/boiii>
- `[news-article | en | low]` Adafruit news coverage of momo5502's AI-agent FPS decompilation project.  
  <https://blog.adafruit.com/2026/10/13/500-billion-tokens-later-letting-ai-agents-decompile-a-first-person-shooter/>
- `[twitter | en | low]` Matt Van Horn X thread on Reverse Engineer Anything GitHub project uptake.  
  <https://x.com/mvanhorn/status/2110369313811247497>
- `[wiki | en | low]` Wikipedia general background on reverse engineering; low-value for anti-cheat specifics.  
  <https://en.wikipedia.org/wiki/Reverse_engineering>
- `[personal-blog | ja | low]` Qiita blog introducing reverse engineering via dnSpy .NET decompilation and MSIL metadata.  
  <https://qiita.com/agtech_tomoito/items/1aea2b2d68516f828993>
- `[personal-blog | ja | low]` Qiita Ghidra reversing walkthrough of EICAR x86 test payload.  
  <https://qiita.com/segfo/items/ab26049eb4cb2e382f86>
- `[personal-blog | ja | low]` Qiita binary analysis blog covering Ghidra/IDA/radare2 static analysis and serial-check reversing.  
  <https://qiita.com/CRUD5th/items/89673a0663dbd1f83532>
- `[forum-thread | ko | low]` Korean Dogdrip introductory post on game hacks covering memory manipulation and FPS graphics-hook wallhacks.  
  <https://www.dogdrip.net/651115694>
- `[forum-thread | ko | low]` Ruliweb beginner game hacking intro covering OS/kernel/RE prerequisites for anti-cheat bypass.  
  <https://bbs.ruliweb.com/etcs/board/300780/read/47941658>
- `[researcher-blog | ko | low]` Theori hiring CTF review covering Dream DRM mobile reversing with Frida, JNI, and repackaging.  
  <https://theori.io/ko/blog/theori-offensive-security-researcher-hiring-ctf-review>
- `[researcher-blog | ko | low]` Theori KR author index page for Frontier Squad listing game-hack series and OS X kernel exploit writeups.  
  <https://theori.io/ko/blog/author/frontier-squad-441623>
- `[news-aggregator | ru | low]` Xakep.ru games tag index aggregating game reversing / cheating articles.  
  <https://xakep.ru/tag/igry/>
- `[researcher-blog | ru | low]` Habr post covering Nvidia driver / anti-cheat adjacent reversing material.  
  <https://habr.com/ru/post/437790>
- `[news-article | ru | low]` Xakep article on Dark Souls 3 RCE vulnerability and Blue Sentinel fan anti-cheat patch.  
  <https://xakep.ru/2022/01/24/dark-souls-rce/>
- `[researcher-blog | ru | low]` Xakep 2011 article on Samsung TV firmware/driver reversing via USB and Games menu.  
  <https://xakep.ru/2011/07/04/56127/>
- `[forum-thread | vi | low]` Vietnamese GameVN thread with tutorials on making game trainers and exploits.  
  <http://gamevn.com/threads/hack-game-make-trainer-exploit-trainer-tuts.128213/>
- `[forum-thread | vi | low]` Vietnamese GameVN detailed guide and discussion on Cheat Engine and ArtMoney.  
  <http://gamevn.com/threads/huong-dan-chi-tiet-va-ban-luan-ve-cheat-engine-va-artmoney.594626/>
- `[forum-thread | vi | low]` Vietnamese GameVN thread sharing Cheat Engine 6.1 from June 2011.  
  <https://forum.gamevn.com/threads/cheat-engine-6-1-07-06-2011.825991/>
- `[forum-thread | vi | low]` Vietnamese GameVN Cheat Engine tutorial thread.  
  <http://gamevn.com/threads/huong-dan-cheat-engine-tutorial.772860/>
- `[forum-thread | vi | low]` Voz Vietnamese nostalgia thread reminiscing about hacking old games like Crossfire, Audition, and VLTK.  
  <https://voz.vn/t/thoi-tre-trau-ai-tung-hack-game.467414/page-6>
- `[forum-thread | vi | low]` Voz Vietnamese thread complaining about rampant cheating in Crossfire.  
  <https://voz.vn/t/hack-cf-gio-ba-that.44961/>
- `[forum-thread | vi | low]` GameVN Vietnamese long-running tutorial thread on Cheat Engine and ArtMoney memory editing.  
  <https://forum.gamevn.com/threads/huong-dan-chi-tiet-va-ban-luan-ve-cheat-engine-va-artmoney.594626/page-2>
- `[personal-blog | zh-cn | low]` CSDN OllyDbg reversing tutorial by Eastmount.  
  <https://blog.csdn.net/Eastmount/article/details/113923604>
- `[forum-thread | zh-cn | low]` Pediy intro to Android/Linux kernel reverse engineering using kallsyms and IDA workflow.  
  <https://bbs.pediy.com/thread-266892.htm>
- `[forum-index | zh-cn | low]` Kanxue reverse-engineering subforum digest listing sorted by last post.  
  <https://bbs.kanxue.com/forum-4-6.htm?orderby=lastpid&digest=0>
- `[forum-thread | zh-cn | low]` Kanxue thread on game reversing techniques.  
  <https://bbs.kanxue.com/thread-256866.htm>
- `[forum-index | zh-cn | low]` Kanxue reverse engineering subforum digest listing page 3 sorted by thread id.  
  <https://bbs.kanxue.com/forum-4-3.htm?orderby=tid&digest=1>
- `[forum-thread | zh-cn | low]` Kanxue older vtable-hook demo hooking a browser SSL function pointer for HTTPS MITM.  
  <https://bbs.kanxue.com/thread-270901.htm>
- `[forum-thread | zh-cn | low]` Kanxue post on commonly used ring3 hook techniques including vtable patching theory.  
  <https://bbs.kanxue.com/thread-163693.htm>
- `[forum-thread | zh-cn | low]` Kanxue help thread on hooking an entire vftable, comparing fake-vtable swap versus per-entry JMP patching.  
  <https://bbs.kanxue.com/thread-195371.htm>
- `[forum-thread | zh-cn | low]` Kanxue generic COM interface hook via vtable patching with IMath/IHTMLWindow2 examples.  
  <https://bbs.kanxue.com/thread-281558.htm>
- `[forum-thread | zh-cn | low]` 52pojie Chinese CE tutorial on bypassing illegal-process detection in Taopaoba Shaonian via OpenProcess analysis.  
  <https://www.52pojie.cn/thread-2020363-1-1.html>
- `[forum-thread | vi | off-topic]` GameVN Vietnamese thread on cheating/value hacking PS1 Tearing Saga.  
  <http://gamevn.com/threads/hack-toan-tap-tearing-saga.413671/page-5>
- `[forum-thread | vi | off-topic]` GameVN Vietnamese thread sharing Fire Emblem 8 GameShark cheat codes.  
  <https://forum.gamevn.com/threads/fe8-cheat.62279/page-2>
- `[forum-thread | vi | off-topic]` GameVN Vietnamese request thread for PS1 Houshin Engi cheat codes.  
  <https://forum.gamevn.com/threads/cho-minh-xin-cheat-ps1-aizouban-houshinengi-phong-than.437954/>
- `[forum-thread | vi | off-topic]` GameVN Vietnamese guide for using cheat codes/patches on the PCSX2 PS2 emulator.  
  <https://forum.gamevn.com/threads/huong-dan-su-dung-cheat-code-patch-tren-pcsx2.752766/>

#### Windows Internals Research  _(n=27)_

- `[researcher-blog | en | medium]` Hackyboiz research blog walking through Windows minifilter driver Flt APIs and CVE-2024-30085 WNF kernel pointer leak.  
  <https://hackyboiz.github.io/2025/08/15/banda/Minifilter-Driver/en/>
- `[researcher-blog | en | medium]` Hackyboiz English writeup of HEVD nonpaged pool overflow exploit.  
  <https://hackyboiz.github.io/2026/11/19/minzu/Windows_NonpagedPool_Exploit/EN/>
- `[researcher-blog | en | medium]` Hackyboiz WTF Windows kernel fuzzing part 1 English research post.  
  <https://hackyboiz.github.io/2026/06/23/Libera/wtf-windows-kernel-fuzzing-part1/En/>
- `[researcher-blog | en | medium]` Satoshi Tanda blog with writeups on Intel VT, EPT, SMM and PatchGuard internals.  
  <https://tandasat.github.io/>
- `[github-repo | en | medium]` Chris Gates (Gbps) GitHub profile for low-level Windows and hypervisor research.  
  <https://github.com/Gbps>
- `[github-repo | en | medium]` GitHub profile of hfiref0x, author of UACMe, KDU, WinObjEx64, DSEFix — canonical Windows kernel bypass tooling.  
  <https://github.com/hfiref0x>
- `[github-repo | en | medium]` UACMe repo: collection of 70+ Windows UAC bypass techniques, canonical reference.  
  <https://github.com/hfiref0x/UACME>
- `[github-repo | en | medium]` WinObjEx64: Windows kernel object browser used for anti-cheat driver inspection.  
  <https://github.com/hfiref0x/WinObjEx64>
- `[github-repo | en | medium]` Mattiwatti's GitHub profile: EfiGuard, PatchGuardThoughts, Himemce — Windows kernel/boot/AC research.  
  <https://github.com/Mattiwatti>
- `[researcher-blog | en | medium]` Mattiwatti's blog with writeups on PatchGuard internals and Windows kernel self-protection.  
  <https://mattiwatti.github.io/>
- `[github-repo | en | medium]` PatchGuardThoughts: research notes on Windows PatchGuard context layout and verification routines.  
  <https://github.com/Mattiwatti/PatchGuardThoughts>
- `[researcher-blog | ko | medium]` Hackyboiz 2025 Korean writeup on Windows ALPC (Advanced Local Procedure Call) internals.  
  <https://hackyboiz.github.io/2025/11/29/gongjae/Windows_ALPC/KR/>
- `[researcher-blog | ko | medium]` Korean hackyboiz blog post overviewing Windows kernel mitigation bypasses (kCFG, PreviousMode, SeDebugPrivilege, IoRing).  
  <https://hackyboiz.github.io/2024/12/08/l0ch/bypassing-kernel-mitigation-part1/ko/>
- `[researcher-blog | ko | medium]` Korean hackyboiz writeup on Win11 25H2 nonpaged pool overflow exploitation via HEVD using ExAllocatePool2/3 and segment heap.  
  <https://hackyboiz.github.io/2026/11/19/minzu/Windows_NonpagedPool_Exploit/KR/>
- `[researcher-blog | ko | medium]` Korean walkthrough of WTF snapshot fuzzer applied to afd.sys Windows kernel component.  
  <https://hackyboiz.github.io/2026/06/23/Libera/wtf-windows-kernel-fuzzing-part1/Kr/>
- `[researcher-blog | ko | medium]` Korean writeup chaining mskssrv.sys MDL abuse with CVE-2023-29360 for SYSTEM EoP.  
  <https://hackyboiz.github.io/2026/08/15/banda/Wipeload_step8/KR/>
- `[wiki | en | low]` Wikipedia article on eBPF kernel tech; adjacent context for Linux-side anti-cheat and kernel hooking.  
  <https://en.wikipedia.org/wiki/EBPF>
- `[news-article | ja | low]` Techno-Edge Japanese virtualization primer on WSL2 + HyperKit (hypervisor/host/container types).  
  <https://www.techno-edge.net/article/2026/10/17/5600.html>
- `[question-answer-site | ru | low]` Habr Q&A thread on accessing PC hardware directly bypassing the OS, pointing to ring0 drivers.  
  <https://qna.habr.com/q/855227>
- `[forum-thread | zh-cn | low]` Kanxue Windows kernel RE tutorial on PTE self-mapping and MmIsAddressValidEx.  
  <https://bbs.kanxue.com/thread-291930.htm>
- `[forum-thread | zh-cn | low]` Pediy 10-step KiSystemCall64 syscall path reverse covering GS swap, SMAP, and SSDT dispatch.  
  <https://bbs.pediy.com/thread-218460.htm>
- `[forum-thread | zh-cn | low]` Pediy primer on Windows user-to-kernel IRP and device-object communication.  
  <https://bbs.pediy.com/thread-223667.htm>
- `[forum-thread | zh-cn | low]` Pediy HEVD stack overflow kernel exploit walkthrough.  
  <https://bbs.pediy.com/thread-230300.htm>
- `[personal-blog | zh-cn | adjacent]` CSDN blog explaining an LSA protection bypass attack technique on Windows.  
  <https://blog.csdn.net/youzhangjing_/article/details/132174782>
- `[personal-blog | ja | off-topic]` Qiita article on launching a custom DRM/Vulkan game engine from tty without X11/Wayland.  
  <https://qiita.com/Pctg-x8/items/52c7e018556ec5c867de>
- `[personal-blog | ja | off-topic]` Qiita 2026 survey of custom-kernel OS development projects and Rust kernels.  
  <https://qiita.com/spumoni/items/4af99c6daaee02c5c885>
- `[personal-blog | zh-cn | off-topic]` CSDN blog on dynamically modifying the volume label of mapped network drives in Windows.  
  <https://blog.csdn.net/weixin_43778179/article/details/134146028>

#### Obfuscation + Crypto (VMProtect, Themida)  _(n=7)_

- `[researcher-blog | en | medium]` _xeroxz blog hub covering Themida/VMProtect devirtualization, EQU8 bypass, vulnerable driver and physmem research.  
  <https://back.engineering/>
- `[github-repo | en | medium]` VTIL-Core virtual-machine translation intermediate language used for VMP and Themida devirtualization pipelines.  
  <https://github.com/vtil-project/VTIL-Core>
- `[github-repo | en | medium]` can1357 GitHub profile, co-author of VTIL/NoVmp and back.engineering devirt tooling.  
  <https://github.com/can1357>
- `[personal-blog | ja | low]` Qiita blog post on protecting .NET apps from reverse engineering via Dotfuscator obfuscation.  
  <https://qiita.com/agtech_tomoito/items/9aacc638704168c06baf>
- `[personal-blog | ja | low]` Qiita post on Android app decompile risks, SQLite data leakage and obfuscation.  
  <https://qiita.com/agtech_tomoito/items/bccda9898b47fc2329a6>
- `[researcher-blog | ru | low]` Xakep 2007 article on cracking Sentinel Super PRO dongle protection via DeviceIoControl hook.  
  <https://xakep.ru/2007/02/07/36659/>
- `[personal-blog | ja | off-topic]` Zenn CTF crypto writeup on symmetric-key ciphers (AES/etc.) and well-known attacks.  
  <https://zenn.dev/anko/articles/ctf-crypto-commonkey>

#### VMProtect-Specific Analysis  _(n=4)_

- `[github-repo | en | medium]` can1357's NoVmp static VMProtect 2/3 devirtualizer built on VTIL.  
  <https://github.com/can1357/NoVmp>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese OllyDbg tutorial on bypassing VMProtect VM detection in a CrossFire cheat.  
  <https://www.52pojie.cn/thread-1059352-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie in-depth tutorial on bypassing VMProtect 3.9x VM-detection via VmwareHardenedLoader 7-&gt;8 patch.  
  <https://www.52pojie.cn/thread-641871-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie practical record of bypassing VMProtect 2.06 virtual-machine detection.  
  <https://www.52pojie.cn/thread-2081862-1-1.html>

#### Anti-Debug Techniques  _(n=3)_

- `[forum-thread | zh-cn | medium]` 125.la thread on free iDbg VT-based debugger that hides process/window and bypasses Legend ESP driver protection.  
  <https://bbs.125.la/thread-13823263-1-1.html?goto=lastpost>
- `[researcher-blog | zh-cn | medium]` Anquanke Windows anti-debug tutorial on filtering OpenProcess via ObRegisterCallbacks, a common anti-cheat primitive.  
  <https://www.anquanke.com/post/id/203237>
- `[researcher-blog | zh-cn | medium]` Wangan blog exploring Windows debug internals and anti-attach primitives relevant to anti-cheat.  
  <https://www.wangan.com/p/7fygfg8fd734eea1>

#### Anti-VM Techniques  _(n=10)_

- `[forum-thread | zh-cn | high]` ijingyi thread on VMware de-virtualization to bypass ACE/NP/EAC VM detection.  
  <https://bbs.ijingyi.com/thread-14847633-1-4.html>
- `[personal-blog | zh-cn | high]` Tencent Cloud dev article on anti-cheat VMM detection using MSR writes, DB exceptions and XSETBV in BE and EAC.  
  <https://cloud.tencent.com/developer/article/1768958>
- `[researcher-blog | ru | medium]` Habr comments on hiding VM from anti-cheat via CPU flags, OEM ids, BIOS tweaks and registry edits.  
  <https://habr.com/ru/post/322486/comments>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread sharing a 2026 de-virtualized VM bundle (CPU-V, security center removal, vmcheck defeat).  
  <https://www.52pojie.cn/thread-411742-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on NOP-patching conditional jump and disabling HGFS/restrict_backdoor in vmx to defeat game VM detection.  
  <https://www.52pojie.cn/thread-2107176-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on bypassing VM detection in an encrypted video player (2nd-power player).  
  <https://www.52pojie.cn/thread-639989-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie thread on hardware-izing a VM (registry artifacts, in-instruction NOP patches) to defeat VM detection.  
  <https://www.52pojie.cn/thread-668363-1-1.html>
- `[wiki | zh-cn | medium]` Tencent Cloud dev wiki tag page on RDTSC timing attacks referencing EAC TSC emulation bypass.  
  <https://cloud.tencent.com/developer/information/RDTSC>
- `[forum-thread | zh-cn | low]` 52pojie Chinese simple VM de-virtualization tutorial for VMware 15.5.2 Pro.  
  <https://www.52pojie.cn/thread-820787-1-1.html>
- `[forum-thread | zh-cn | low]` 52pojie Chinese thread asking for VMX edits to bypass Mabinogi Heroes private-server VM detection.  
  <https://www.52pojie.cn/thread-1179183-1-1.html>


### DEFENSE-SIDE

#### Anti-Cheat Telemetry Analysis  _(n=2)_

- `[personal-blog | ja | low]` Qiita post reversing X's internal API with TLS/HTTP2 fingerprinting detection notes.  
  <https://qiita.com/ma7ma7pipipi/items/1dc9c224c40824f805bd>
- `[researcher-blog | en | off-topic]` Jan 2026 research scraping 6M Telegraph posts documenting malware/scam/leak dumps on telegra.ph.  
  <https://blog.fa.nta.sy/posts/2026-01-01-telegraph-malware-scams-leaked-gov-docs/>

#### Cheat Detection Research (academic + defensive)  _(n=18)_

- `[researcher-blog | en | high]` Secret.club researcher blog index covering anti-cheat and game reversing deep-dives.  
  <https://secret.club/>
- `[researcher-blog | en | high]` Back.engineering blog index with posts on anti-cheat internals and game RE.  
  <https://back.engineering/blog/>
- `[academic-paper | en | high]` ACM paper (DOI 10.1145/3733817.3762701) on game cheat detection research.  
  <https://dl.acm.org/doi/10.1145/3733817.3762701>
- `[archive-mirror | en | medium]` Scribd-hosted cheat analysis writeup (reverse engineering a game cheat).  
  <https://www.scribd.com/document/723375533/cheat-analysis>
- `[personal-blog | en | medium]` Gearsme article on AI/behavioral anti-cheat detection trends in 2026.  
  <https://gearsme.com/news/online-gaming-cheating-detection-in-2026/>
- `[forum-thread | zh-cn | medium]` Kanxue writeup using LovelyMem memory forensics in the 2024 game security tech contest preliminaries.  
  <https://bbs.kanxue.com/thread-285340.htm>
- `[forum-thread | zh-cn | medium]` Kanxue thread on LovelyMem memory forensics against the 2024 Tencent Game Security CTF preliminary.  
  <https://bbs.kanxue.com/thread-223638-1.htm>
- `[forum-thread | zh-cn | medium]` 52pojie thread on user-mode detection of kernel-driver RW cheats and bypass attack/defense practice.  
  <https://www.52pojie.cn/thread-791354-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese thread on user-mode detection of kernel-driver RW cheats and bypass attack/defense practice.  
  <https://www.52pojie.cn/thread-1859123-1-1.html>
- `[forum-thread | zh-cn | medium]` 52pojie Chinese analysis of cheano_drv.sys (CSGO leisure-mode AC platform) using ObRegisterCallbacks with proposed bypasses.  
  <https://www.52pojie.cn/thread-2102723-1-1.html>
- `[researcher-blog | zh-cn | medium]` Huorong analysis exposing CS2 R0Guard anti-cheat as a VMProtected backdoor trojan.  
  <https://zhuanlan.zhihu.com/p/1936882303386223578>
- `[researcher-blog | zh-cn | medium]` Anquanke post sharing anti-cheat watermarking techniques from the second Qiangwang Cup CTF offline event.  
  <https://www.anquanke.com/post/id/212986>
- `[researcher-blog | zh-cn | medium]` FreeBuf Chinese teardown of a counterfeit Huorong FPS radar cheat driver using IoCtl 0x222000.  
  <https://www.freebuf.com/articles/game/266710.html>
- `[vendor-site | zh-cn | medium]` NetEase Yidun vendor article on AI visual-cheat detection without memory reads or code injection.  
  <https://dun.163.com/news/p/d0359f57d1224f33929940f2aefed624>
- `[personal-blog | zh-cn | medium]` Sspai blog analyzing whether AI cheats can evade anti-cheat detection.  
  <https://sspai.com/post/100675>
- `[forum-thread | ja | low]` 5ch BFV p56 JP cheater investigation on SISYO-0512 / ARCREA-SV with YouTube clip references.  
  <https://fate.5ch.io/test/read.cgi/gamef/1701093429/l50>
- `[personal-blog | ru | low]` Pikabu story on Riot's anti-cheat team infiltrating cheater forums and mass banning LoL players.  
  <https://pikabu.ru/story/avtoryi_league_of_legends_poglumilis_nad_chiterami_5127478>
- `[forum-thread | zh-cn | low]` Kanxue 2026 piece on AI-assisted reverse-engineering capability boundaries and offense/defense trends.  
  <https://bbs.kanxue.com/thread-293217.htm>

#### EDR-Adjacent Research  _(n=1)_

- `[personal-blog | ja | low]` Qiita hands-on malware analysis walkthrough.  
  <https://qiita.com/gux2hi/items/939f898cf778ab01c539>


### OFFICIAL-DOCS

#### EAC Official Docs  _(n=4)_

- `[vendor-docs | en | high]` Epic Online Services announcement introducing Easy Anti-Cheat Linux v2.  
  <https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2>
- `[wiki | zh-cn | low]` Baidu Baike encyclopedia entry for Easy Anti-Cheat (Chinese).  
  <https://baike.baidu.com/item/Easy%20Anti-Cheat/68412263>
- `[wiki | zh-cn | low]` Biligame Rust wiki page on EAC ban procedures and appeals (Chinese).  
  <https://wiki.biligame.com/rust/EAC%E5%B0%81%E7%A6%81>
- `[wiki | zh-cn | low]` Helldivers 2 Chinese wiki page with end-user Easy Anti-Cheat troubleshooting instructions.  
  <https://helldivers.wiki.gg/zh/wiki/Easy_Anti-Cheat_(EAC)_%E6%95%85%E9%9A%9C%E6%8E%92%E9%99%A4>

#### Epic Games Official Docs  _(n=2)_

- `[news-article | th | medium]` Thai Blognone news about Epic Games Launcher v2 rewritten with AI, Linux version, EAC Fortnite context.  
  <https://www.blognone.com/node/148973>
- `[news-aggregator | th | low]` Thai Blognone tag index for Epic Games coverage including EAC/Fortnite.  
  <https://www.blognone.com/topics/epic-games>

#### FACEIT Official Docs  _(n=1)_

- `[vendor-docs | en | medium]` Official FACEIT support BSOD troubleshooting page confirming FACEIT_AC.sys driver path and conflicts.  
  <https://support.faceit.com/hc/en-us/articles/360014175140-Troubleshooting-blue-screens>


### META

#### Tor Navigation / Hidden Service Indexes  _(n=64)_

- `[onion-index | en | low]` onion.live directory listing for Bizzle hacking/carding/fraud forum with PGP-signed mirror.  
  <https://onion.live/site/bizzle>
- `[wiki | en | low]` Wikipedia article describing The Hidden Wiki .onion directory.  
  <https://en.wikipedia.org/wiki/The_Hidden_Wiki>
- `[onion-index | en | low]` onion.live directory listing for Russian Exploit.in exploit/vuln forum.  
  <https://onion.live/site/exploit-in-forum>
- `[onion-index | en | low]` tor.link directory info page for XSS.is Russian hacking forum, noting defunct v3 onion.  
  <https://tor.link/site/xss-is/info>
- `[onion-index | en | low]` Onionlinkhub directory entry for Exploit.in verified onion address.  
  <https://onionlinkhub.com/links/exploitin/>
- `[onion-index | en | low]` Darknetlive outdated listing page for the Exploit.in v3 onion.  
  <https://darknetlive.com/outdated/exploit>
- `[onion-index | en | low]` dark.fail status page confirming the canonical v3 onion for Exploit.in forum.  
  <https://dark.fail/exploit-in>
- `[onion-index | en | low]` DarkWeb Monitor onion-index listing for the Dread forum.  
  <https://darkweb.thugs.red/site/174-dread>
- `[personal-blog | en | low]` Medium article by azutech giving a practitioner guide to safe legal hidden-service OSINT.  
  <https://azutech.medium.com/dark-web-osint-a-practitioners-guide-to-safe-legal-hidden-service-intelligence-c366a7c40b08>
- `[researcher-blog | en | low]` Researcher writeup on phishing darknet users via vanity-onion squatting to steal Bitcoin.  
  <https://shufflingbytes.com/posts/ripping-off-professional-criminals-by-fermenting-onions-phishing-darknet-users-for-bitcoins/>
- `[news-article | en | low]` SecurityWeek Nov 2024 article on IP-spoofing attack against Tor directory authorities.  
  <https://www.securityweek.com/ip-spoofing-attack-tried-to-disrupt-tor-network/>
- `[news-article | en | low]` SecurityWeek report on a Firefox zero-day exploited against Tor Browser users.  
  <https://www.securityweek.com/recent-firefox-zero-day-exploited-against-tor-browser-users/>
- `[wiki | en | low]` Wikipedia article on Operation Onymous law-enforcement takedown of hidden services.  
  <https://en.wikipedia.org/wiki/Operation_Onymous>
- `[wiki | en | low]` Wikipedia article on the Silk Road darknet marketplace.  
  <https://en.wikipedia.org/wiki/Silk_Road_(marketplace>
- `[wiki | en | low]` Wikipedia overview of the Tor anonymity network, referencing recent 0.4.9.17 release.  
  <https://en.wikipedia.org/wiki/Tor_(network>
- `[onion-index | en | adjacent]` tor.taxi phishing/scam domain list including tor.taxi clone warnings.  
  <https://tor.taxi/avoid>
- `[directory-index | en | adjacent]` AlternativeTo crowd-sourced list of clearnet sites that publish Tor onion mirrors.  
  <https://alternativeto.net/lists/32259/websites-with-onion-available>
- `[paste-dump | en | adjacent]` Scribd-hosted dump of .onion links including CryptBB, SuprBay, Ramble and ransomware forums.  
  <https://www.scribd.com/document/892762524/dark-web-link-dump>
- `[github-repo | en | adjacent]` GitHub OSINT cheat-sheet listing OnionSearch, OnionIndex, OnionLand tools.  
  <https://github.com/NotLoBi/NotLoBi>
- `[github-repo | en | adjacent]` Python darkweb .onion indexer repo.  
  <https://github.com/Dev1lroot/OnionSearch>
- `[github-file | en | adjacent]` Threat-intel cheat-sheet markdown on dark-web tooling including OnionSearch and Tor proxy usage.  
  <https://github.com/sh1katagana1/ThreatIntelCheatSheet/blob/main/Dark%20Web.md>
- `[github-repo | en | adjacent]` Fork of curated list of mainstream sites' onion service addresses.  
  <https://github.com/rampageX/real-world-onion-sites>
- `[github-repo | en | adjacent]` Curated onion list covering GlobaLeaks, OnionShare, Qubes, Tor Project.  
  <https://github.com/Parckwart/onion-sites-that-dont-suck>
- `[github-repo | en | adjacent]` Hackliberty Gitea mirror of real-world-onion-sites curated list.  
  <https://git.hackliberty.org/Git-Mirrors/real-world-onion-sites>
- `[github-repo | en | adjacent]` GitHub pull request on the Onion-Alien/onion-board repo, a Tor onion directory project.  
  <https://github.com/Onion-Alien/onion-board/pull/85>
- `[news-article | en | adjacent]` Yahoo Tech general how-to article on accessing Tor onion sites.  
  <https://tech.yahoo.com/cybersecurity/articles/access-onion-sites-known-tor-230016292.html>
- `[researcher-blog | en | adjacent]` HackTheBox blog explaining the Dread dark-web forum as the Reddit of Tor.  
  <https://www.hackthebox.com/blog/dread-forums-dark-web-reddit>
- `[researcher-blog | en | adjacent]` Deepstrike blog explainer on the Dread Tor forum.  
  <https://deepstrike.io/blog/dread-forum-explained>
- `[vendor-site | en | adjacent]` Ecosystem writeup on Dread forum structure, subdreads and onion operation.  
  <https://www.darkwebinsight.com/ecosystem/dread-forum/>
- `[news-aggregator | en | adjacent]` The Register tag page aggregating Tor-related news coverage.  
  <https://www.theregister.com/Tag/Tor/>
- `[vendor-site | en | adjacent]` Cyble threat-intel roundup listing dark-web search engines (Ahmia, Torch, Haystak, etc.).  
  <https://cyble.com/knowledge-hub/top-10-dark-web-search-engines/>
- `[personal-blog | en | adjacent]` Darkweb101 guide to Ahmia clearnet-to-onion pivot search engine.  
  <https://darkweb101.com/articles/ahmia-search-engine>
- `[personal-blog | en | adjacent]` Tordark guide enumerating onion search engines used for dark-web discovery.  
  <https://tordark.com/guides/dark-web-search-engines>
- `[vendor-site | en | adjacent]` Step-by-step how-to for using Ahmia as a clearnet-to-onion pivot.  
  <https://cybershopcyprus.com/blogs/cyber-security/how-to-use-ahmia-a-step-by-step-guide>
- `[personal-blog | en | adjacent]` Darkwebdecoded comparative guide on Torch vs Ahmia mechanics and index coverage.  
  <https://darkwebdecoded.com/guides/dark-web-search-engines/>
- `[vendor-site | en | adjacent]` Anubizhost 2026 omnibus guide seeding onion-search engine candidates for onion sweeps.  
  <https://anubizhost.com/en/dark-web-search-engines-complete-guide-2026>
- `[directory-index | en | adjacent]` AlternativeTo listing of onion.pet Tor2Web gateway with sibling mirror enumeration.  
  <https://alternativeto.net/software/onion-pet/>
- `[directory-index | en | adjacent]` AlternativeTo listing of onion.dog Tor2Web gateway mirror.  
  <https://alternativeto.net/software/onion-dog>
- `[directory-index | en | adjacent]` AlternativeTo listing of onion.ws Tor2Web gateway, pivot page for related gateways.  
  <https://alternativeto.net/software/tor2web-onion-ws>
- `[directory-index | en | adjacent]` AlternativeTo listing of onion.cab Tor2Web gateway alternatives, useful for enumerating sibling tor2web TLDs.  
  <https://alternativeto.net/software/onion-cab>
- `[directory-index | en | adjacent]` AlternativeTo page 2 of onion.ly Tor2Web gateway alternatives for discovering additional gateway TLDs.  
  <https://alternativeto.net/software/onion-ly/?p=2>
- `[wiki | en | adjacent]` Wikipedia background article on the Tor2Web gateway concept.  
  <https://en.wikipedia.org/wiki/Tor2web>
- `[directory-index | en | adjacent]` AlternativeTo listing of Tor2Web gateway alternatives for pivoting between gateway TLDs.  
  <https://alternativeto.net/software/tor2web>
- `[twitter | en | adjacent]` Official XSS.is tweet announcing a Tor hidden service availability.  
  <https://x.com/xss_is/status/1090556147914944512?lang=en>
- `[wiki | en | adjacent]` Wikipedia article on XSS.is listing a historical v3 onion address (reported defunct).  
  <https://en.wikipedia.org/wiki/XSS.is>
- `[wiki | en | adjacent]` Wikipedia background reference on the .onion pseudo-TLD.  
  <https://en.wikipedia.org/wiki/.onion>
- `[directory-index | en | adjacent]` AlternativeTo about page for onion.life Tor2Web-style proxy service.  
  <https://alternativeto.net/software/onion-life/about>
- `[onion-index | en | off-topic]` tor.taxi PGP-signed onion address listing for the Tor2Door darknet market.  
  <https://tor.taxi/tor2door>
- `[onion-index | en | off-topic]` tor.taxi PGP-signed onion addresses for Dark Matter darknet market.  
  <https://tor.taxi/darkmatter>
- `[onion-index | en | off-topic]` tor.taxi PGP-signed onion addresses for DrugHub darknet market.  
  <https://tor.taxi/drughub>
- `[onion-index | en | off-topic]` tor.taxi chronological journal of darknet market events.  
  <https://tor.taxi/journal>
- `[onion-index | en | off-topic]` onion.live directory listing for Breaking Bad synthesis/chemist forum with PGP-signed mirrors.  
  <https://onion.live/site/breaking-bad-forum>
- `[social-media | en | off-topic]` Nitter mirror of DarkDotFail Twitter account's media tab, darknet market navigation.  
  <https://nitter.dark.fail/DarkDotFail/media>
- `[social-media | en | off-topic]` Nitter mirror of a 2020 DarkDotFail tweet about notable darknet markets tour.  
  <https://nitter.dark.fail/DarkDotFail/status/1299443832228995073>
- `[tor2web-mirror | en | off-topic]` Tor2web.io gateway landing page with notice about Tor Project discouraging tor2web use.  
  <https://tor2web.io/>
- `[wiki | en | off-topic]` Wikipedia article on Dread, a Reddit-style darknet forum.  
  <https://en.wikipedia.org/wiki/Dread_(forum>
- `[tor2web-mirror | en | off-topic]` Onion-mirror Reddit user overview page for Changeling_Wil.  
  <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/u/Changeling_Wil>
- `[tor2web-mirror | en | off-topic]` Clearnet mirror landing for Dread darknet forum.  
  <https://dreadforum.io/>
- `[tor2web-mirror | en | off-topic]` Clearnet mirror landing for Dread darknet forum.  
  <https://forumdread.net/>
- `[social-media | en | off-topic]` Monero.town Lemmy post referencing a real-world onion sites list.  
  <https://monero.town/post/411626>
- `[wiki | en | off-topic]` Wikipedia page describing Facebook's v3 onion service address.  
  <https://en.wikipedia.org/wiki/Facebook_onion_address>
- `[wiki | en | off-topic]` Wikipedia article on TorChat, a defunct Tor hidden-service instant messenger.  
  <https://en.wikipedia.org/wiki/TorChat>
- `[wiki | en | off-topic]` Wikipedia article on OnionShare Tor-based file sharing tool.  
  <https://en.wikipedia.org/wiki/OnionShare>
- `[wiki | en | off-topic]` Wikipedia article on the defunct Tor Carding Forum run by Verto, with v2 deanonymization history.  
  <https://en.wikipedia.org/wiki/Tor_Carding_Forum>

#### Onion Search Engines  _(n=17)_

- `[wiki | en | low]` Wikipedia overview of Ahmia Tor search engine, citing its v3 onion address.  
  <https://en.wikipedia.org/wiki/Ahmia>
- `[tor-onion | en | adjacent]` Ahmia onion search engine v3 hidden service address.  
  <http://juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion/>
- `[vendor-site | en | adjacent]` Ahmia's published CSAM hidden service blacklist page.  
  <https://ahmia.fi/blacklist/>
- `[onion-index | en | adjacent]` Torgate directory entry pointing to the Ahmia Tor search engine.  
  <https://torgate.org/directory/ahmia/>
- `[github-repo | en | adjacent]` Production .onion search engine: distributed crawler with Postgres FTS and public UI/API.  
  <https://github.com/tulovec96/onionsearch>
- `[github-repo | en | adjacent]` Canonical megadose OnionSearch repo scraping URLs across ahmia/darksearch/onionland/phobos/tordex/tor66/haystack.  
  <https://github.com/megadose/OnionSearch>
- `[github-file | en | adjacent]` Source file core.py for megadose OnionSearch engine scrapers.  
  <https://github.com/megadose/OnionSearch/blob/master/onionsearch/core.py>
- `[github-file | en | adjacent]` tldr-pages documentation entry for the onionsearch CLI tool.  
  <https://github.com/tldr-pages/tldr/blob/main/pages/common/onionsearch.md>
- `[tool-documentation | en | adjacent]` SecByte cheat sheet documenting Ahmia onion search usage with curl examples.  
  <https://learn.secbyte.org/tools/ahmia>
- `[personal-blog | en | adjacent]` Vaiyo.io 2026 guide to the Ahmia dark-web search engine with onion link.  
  <https://vaiyo.io/search-engines/ahmia-dark-web-search-engine/>
- `[personal-blog | en | adjacent]` DarkWebDecoded guide on how to safely use the Ahmia search engine.  
  <https://darkwebdecoded.com/guides/how-to-use-ahmia-search-engine/>
- `[personal-blog | en | adjacent]` SearchEngines.net intro writeup on Ahmia as a Tor onion search engine.  
  <https://www.searchengines.net/ahmia/>
- `[personal-blog | en | adjacent]` CyberShopCyprus step-by-step blog on using the Torch dark-web search engine.  
  <https://cybershopcyprus.com/blogs/cyber-security/how-to-use-torch-search-engine-a-step-by-step-guide>
- `[personal-blog | en | adjacent]` GeeksforGeeks writeup on OnionSearch tool that scrapes URLs across onion search engines.  
  <https://www.geeksforgeeks.org/onionsearch-scrapes-urls-on-different-onion-search-engines/>
- `[tool-documentation | en | adjacent]` Context7 documentation mirror of the megadose/OnionSearch tool.  
  <https://context7.com/megadose/onionsearch>
- `[tool-documentation | en | adjacent]` SecByte install/usage cheat sheet for the OnionSearch scraper tool.  
  <https://learn.secbyte.org/tools/onionsearch>
- `[tool-documentation | en | adjacent]` Sploitus listing for Darkus, a PoC onion-website searcher tool with Ahmia blacklist check.  
  <https://sploitus.com/exploit?id=KITPLOIT%3ATOOLS-GITHUB-LUCKSI-DARKUS>

#### Meta Tooling / References  _(n=13)_

- `[wiki | en | medium]` Wikipedia page on Cheat Engine memory editor used for building game trainers.  
  <https://en.wikipedia.org/wiki/Cheat_Engine>
- `[personal-blog | ja | low]` Zenn practitioners' guide on fuzzing tool selection and ASan crash analysis.  
  <https://zenn.dev/mapellion/articles/975fa2f8150ae5>
- `[researcher-blog | ko | low]` Theori KR blog category index page for Web2/system security posts.  
  <https://theori.io/ko/blog/category/web2-security>
- `[researcher-blog | ko | low]` Theori KR blog post recommending security/reversing books including reverse engineering core principles.  
  <https://theori.io/ko/blog/cyber-security-book-recommendations>
- `[researcher-blog | ko | low]` Theori KR post recommending 10 DreamHack wargames across crypto, reversing, pwn, and web categories.  
  <https://theori.io/ko/blog/dreamhack-wargame-recommendation>
- `[github-file | mixed | low]` alphaSeclab awesome-list aggregating reverse engineering tools, papers and tutorials.  
  <https://github.com/alphaSeclab/awesome-reverse-engineering/blob/master/Readme_full.md>
- `[github-repo | zh-cn | low]` r0ysue's OSG translation team repo hosting Chinese translations of mobile/Android security reversing guides.  
  <https://github.com/r0ysue/OSG-TranslationTeam>
- `[directory-index | en | adjacent]` BuiltWith listing of inbound redirects (mostly .ru domains) pointing to telegra.ph pages.  
  <https://builtwith.com/redirects/TELEGRA.PH>
- `[personal-blog | ja | off-topic]` Qiita Windows pentest cheatsheet listing reverse shells and tooling (not anti-cheat related).  
  <https://qiita.com/sanyamarseille/items/c2816b70956884317096>
- `[personal-blog | ja | off-topic]` Qiita OSCP Windows pentest cheatsheet.  
  <https://qiita.com/sanyamarseille/items/af147c1d9159922d7c5b>
- `[personal-blog | ja | off-topic]` Zenn post on SkillSpector static-analysis/YARA/taint gate for vetting external Agent Skills.  
  <https://zenn.dev/53able/articles/909da05b24cd98>
- `[misc | zh-cn | off-topic]` ChinaZ friend-link query result for bbs.ijingyi.com.  
  <https://link.chinaz.com/bbs.ijingyi.com>
- `[misc | zh-cn | off-topic]` Junyi directory site info page for bbs.ijingyi.com.  
  <https://junyi.tryoe.com/siteinfo/297294>


### NEWS

#### Generic News Coverage  _(n=15)_

- `[news-aggregator | cs | low]` hrej.cz Czech news tag page aggregating all cheat-related articles.  
  <https://hrej.cz/news?tag=cheaty>
- `[news-article | en | low]` SecurityWeek piece on CryptoBandits Windows clipper malware abusing Tor for C2.  
  <https://www.securityweek.com/cryptobandits-malware-doubles-as-a-backdoor-abuses-tor/>
- `[news-article | en | low]` SecurityWeek roundup mentioning Tor exit relay hijacking and other security news.  
  <https://www.securityweek.com/in-other-news-tor-exit-relays-hijacked-banks-spot-rogue-ai-agents-self-rebuilding-macos-ransomware/>
- `[wiki | en | low]` Wikipedia page documenting BreachForums seizures and reconstitutions with onion references.  
  <https://en.wikipedia.org/wiki/BreachForums>
- `[forum-thread | ko | low]` Korean Dogdrip news post on PUBG dropping its lawsuit against Epic Games over Fortnite.  
  <https://www.dogdrip.net/37186771>
- `[news-aggregator | tr | low]` DonanimHaber hub page aggregating cheat-related articles on Fortnite/Valorant/CoD.  
  <https://www.donanimhaber.com/oyun-hileleri>
- `[news-aggregator | tr | low]` DonanimHaber Turkish-language index of cheating-related news articles.  
  <https://www.donanimhaber.com/hile>
- `[news-aggregator | en | off-topic]` KrebsOnSecurity tag page aggregating coverage of Incognito darknet market.  
  <https://krebsonsecurity.com/tag/incognito-market/>
- `[news-article | en | off-topic]` KrebsOnSecurity March 2024 article on Incognito darknet market mass-extorting its users.  
  <https://krebsonsecurity.com/2024/03/incognito-darknet-market-mass-extorts-buyers-sellers/>
- `[news-article | en | off-topic]` CSO Online news article about a false claim that KrebsOnSecurity was hacked, tangential to darknet research.  
  <https://csoonline.com/article/2825872/amature-cries-wolf-and-says-krebsonsecurity-was-hacked.html>
- `[news-article | en | off-topic]` ARN news rehash of Krebs denying hacking an MS Exchange server, unrelated to cheats.  
  <https://arnnet.com.au/article/687240/krebs-no-did-hack-your-ms-exchange-server>
- `[wiki | en | off-topic]` Wikipedia article on Darknetlive, a darknet market news site sold to Incognito admin in 2024.  
  <https://en.wikipedia.org/wiki/Darknetlive>
- `[wiki | en | off-topic]` Wikipedia article on the KrebsOnSecurity cybersecurity news publication.  
  <https://en.wikipedia.org/wiki/KrebsonSecurity>
- `[wiki | en | off-topic]` Wikipedia biography of journalist Brian Krebs.  
  <https://en.wikipedia.org/wiki/Brian_Krebs>
- `[wiki | en | off-topic]` Wikipedia article on the BleepingComputer cybersecurity news publication.  
  <https://en.wikipedia.org/wiki/Bleeping_Computer>


### LEGAL

#### Legal Cases  _(n=29)_

- `[news-article | cs | high]` Czech playzone.cz article on Fortnite player hit with ~4M CZK fine and lifetime ban.  
  <https://www.playzone.cz/clanky/226302-hrac-dostal-pokutu-skoro-4-miliony-korun-dozivotni-zakaz-na-fortnite>
- `[news-article | de | high]` German Notebookcheck article reporting Epic Games' lawsuit against two Fortnite cheaters.  
  <https://www.notebookcheck.com/Gaming-Entwickler-Epic-Games-verklagt-zwei-Fortnite-Cheater.258208.0.html>
- `[news-article | ja | high]` PC Watch 2025 news article on Epic suing Sincey Cheats for selling Fortnite wallhack/auto-aim tools since Jan 2023.  
  <https://pc.watch.impress.co.jp/docs/news/2022940.html>
- `[news-article | ko | medium]` Ruliweb news on AimJunkies v Bungie countersuit involving Destiny hack reverse-engineering.  
  <https://bbs.ruliweb.com/news/board/1001/read/2273753>
- `[news-article | tr | medium]` DonanimHaber news article on Epic Games suing a 14-year-old Fortnite cheater (2018).  
  <https://www.donanimhaber.com/Fortniteda-hile-yapan-14-yasindaki-cocuk-yapimci-sirket-tarafindan-mahkemeye-verildi--99410>
- `[news-article | tr | medium]` DonanimHaber news article on Epic suing Golden Modz / Excentric YouTubers for Fortnite cheat sales.  
  <https://www.donanimhaber.com/Epic-Games-hile-satisi-yapan-YouTuber-larin-pesine-dustu--104232>
- `[news-article | tr | medium]` TurkMMO news on $175k fine and lifetime Fortnite ban against a cheater.  
  <https://www.turkmmo.com/fortnite-hile-para-cezasi-h1000144939.html>
- `[wiki | en | low]` Wikipedia Spaces social network article mentioning Konstantin Rak being sued by Epic over Fortnite cheats.  
  <https://en.wikipedia.org/wiki/Spaces_(social_network>
- `[legal-filing | en | low]` CourtListener opinion page for Bungie v. AimJunkies (2:21-cv-00811) cheat-seller lawsuit.  
  <https://www.courtlistener.com/opinion/10239549/bungie-inc-v-aimjunkiescom/>
- `[legal-filing | en | low]` Full CourtListener docket of Bungie v. AimJunkies with all downloadable filings.  
  <https://www.courtlistener.com/docket/59987462/bungie-inc-v-aimjunkiescom/>
- `[legal-filing | en | low]` PDF of AimJunkies answer and counterclaims (Doc 63) in Bungie v. AimJunkies raising hacking/DMCA counterclaims.  
  <https://storage.courtlistener.com/recap/gov.uscourts.wawd.300479/gov.uscourts.wawd.300479.63.0.pdf>
- `[legal-filing | en | low]` Scribd-hosted Doc 310 post-trial motion for new trial in Bungie v. AimJunkies (July 10 2024).  
  <https://www.scribd.com/document/750007158/via-Game-File-Bungie-Inc-v-Aimjunkies-com-Et-Al-2-21-Cv-00811-No-310-W-D-wash-Jul-10-2024>
- `[news-article | en | low]` PC Gamer article on AimJunkies accusing Bungie of hacking in Destiny 2 cheat lawsuit counterclaim.  
  <https://www.pcgamer.com/bungie-accused-of-hacking-by-destiny-2-cheat-maker/>
- `[news-article | en | low]` TorrentFreak (June 2021) on Bungie suing AimJunkies for Destiny 2 cheat copyright infringement.  
  <https://torrentfreak.com/destiny-2-creator-bungie-sues-cheat-seller-aimjunkies-for-copyright-infringement-210616/>
- `[news-article | en | low]` TorrentFreak (Nov 2021) on AimJunkies accusing Bungie of sharp practices in the Destiny 2 cheat suit.  
  <https://torrentfreak.com/cheat-seller-aimjunkies-accuses-destiny-2-creator-bungie-of-sharp-practice-211129/>
- `[news-article | en | low]` TorrentFreak (Sept 2022) on AimJunkies countersuing Bungie for hacking and DMCA violations.  
  <https://torrentfreak.com/aimjunkies-countersues-bungie-for-hacking-and-dmca-violations-220919/>
- `[forum-thread | en | low]` ResetEra forum thread discussing Bungie's landmark jury trial win against Destiny 2 cheat developers.  
  <https://www.resetera.com/threads/bungie-wins-landmark-trial-against-destiny-2-cheat-developers.881874/>
- `[forum-thread | en | low]` nsane Forums mirror of TorrentFreak coverage with discussion of AimJunkies' 'cheating isn't against the law' defense.  
  <https://nsaneforums.com/news/file-sharing-news/aimjunkies-returns-fire-in-destiny-2-copyright-lawsuit-%E2%80%98cheating-isn%E2%80%99t-against-the-law%E2%80%99-r3845/>
- `[wiki | en | low]` Wikipedia article on bnetd open-source Battle.net reimplementation and Blizzard client enforcement lawsuits.  
  <https://en.wikipedia.org/wiki/Bnetd>
- `[wiki | en | low]` Wikipedia article on the 2025-2026 Arena of Valor SEA Games esports cheating scandal and Tokyogurl/Cheerio conviction.  
  <https://en.wikipedia.org/wiki/Arena_of_Valor_SEA_Games_cheating_scandal>
- `[news-article | ko | low]` Clien news post on PUBG dropping its lawsuit against Epic over Fortnite.  
  <https://www.clien.net/service/board/news/12290864>
- `[news-article | ru | low]` Russian news article on proposed fines for cheating in esports in Russia.  
  <https://kod.ru/v-rossii-vvedut-shtrafy-za-chiterstvo>
- `[forum-thread | vi | low]` Voz Vietnamese discussion of the Apple vs Epic Games DMA (EU Digital Markets Act) legal fight.  
  <https://voz.vn/t/apple-lai-gay-chien-voi-epic-games.930013/>
- `[news-article | en | off-topic]` Breached.company news on the July 2025 arrest of the XSS.is cybercrime forum administrator in Ukraine.  
  <https://breached.company/major-cybercrime-forum-takedown-xss-is-administrator-arrested-in-ukraine/>
- `[news-article | en | off-topic]` Heise English-edition coverage of the XSS.is admin arrest and forum seizure.  
  <https://www.heise.de/en/news/Cybercrime-hotspot-XSS-Admin-arrested-forum-confiscated-or-not-10498359.html>
- `[news-article | en | off-topic]` DataBreaches.net article on XSS.is forum post-seizure recovery attempts and redirector domains.  
  <https://databreaches.net/2025/07/24/the-day-after-xss-is-forum-was-seized-it-struggles-to-come-back-online-but-is-it-really-them/>
- `[researcher-blog | en | off-topic]` SOCRadar blog briefing on the XSS.is takedown including clearnet backup xss.as.  
  <https://socradar.io/blog/xss-is-forum-takedown-everything-to-know/>
- `[wiki | en | off-topic]` Wikipedia biography of Silk Road operator Ross Ulbricht.  
  <https://en.wikipedia.org/wiki/Ross_Ulbricht>
- `[forum-thread | vi | off-topic]` VN-Z Vietnamese news thread on Apple terminating Epic Games' developer account.  
  <https://vn-z.vn/threads/tai-khoan-dev-cua-epic-chinh-thuc-bi-apple-huy.25950/>


### OFF-SCOPE

#### Off-Scope (kept for historical record only)  _(n=64)_

- `[wiki | en | low]` Wikipedia page on TheRealDeal 0day/exploit darknet market history.  
  <https://en.wikipedia.org/wiki/TheRealDeal>
- `[wiki | en | low]` Wikipedia general overview of darknet markets.  
  <https://en.wikipedia.org/wiki/Darknet_market>
- `[wiki | en | low]` Wikipedia background article on Discord-origin leak incidents.  
  <https://en.wikipedia.org/wiki/Discord_Leaks>
- `[personal-blog | ja | low]` Japanese Zenn scrap on fuzzing tools and ASan crash analysis for practitioners.  
  <https://zenn.dev/sigma_tom/scraps/ab31835116c04d>
- `[personal-blog | ja | low]` Japanese Zenn article: beginner Android APK malware static-analysis walkthrough.  
  <https://zenn.dev/btc/articles/240403_static_analysis>
- `[personal-blog | ja | low]` Qiita post on SkillSpector static analysis + YARA + taint tracking gate for external Agent Skills.  
  <https://qiita.com/kahirokunn/items/2f2a6ca9381d85a31fd4>
- `[personal-blog | ja | low]` Qiita AES/GCM symmetric-crypto CTF attacks writeup.  
  <https://qiita.com/matsud224/items/7ce824d62152054eec41>
- `[personal-blog | ja | low]` Qiita CVE-MCP usage writeup on CVE-2026-31431 CopyFail Linux kernel LPE.  
  <https://qiita.com/n0mura/items/b57800356eb6c59be7d9>
- `[personal-blog | ja | low]` Qiita static-vs-dynamic module analysis primer.  
  <https://qiita.com/_lvyuu/items/fe5bd33a49c6e8d9ae2a>
- `[personal-blog | ja | low]` Qiita comparison of container tech vs Hyper-V/ESXi/Xen/KVM virtualization.  
  <https://qiita.com/matarillo/items/ca1eecf8f9a3cd76f9ce>
- `[news-article | ja | low]` ITmedia PC User article (context truncated; likely cheater/anti-cheat related news piece).  
  <https://www.itmedia.co.jp/pcuser/articles/2508/14/news100.html>
- `[news-article | ja | low]` ITmedia business article (Snapdragon X2 Elite Surface laptops) adjacent to kernel anti-cheat Arm64 porting discussion.  
  <https://www.itmedia.co.jp/business/articles/1810/05/news095.html>
- `[researcher-blog | ru | low]` Xakep article on using Android as offensive hacker tool with modprobe and Mousejack.  
  <https://xakep.ru/2023/05/30/hacking-smartphone/>
- `[news-article | ru | low]` Xakep article on LAPSUS$ selling Nvidia LHR bypass driver tool.  
  <https://xakep.ru/2022/03/01/nvidia-lhr/>
- `[news-article | cs | off-topic]` Czech hrej.cz Fortnite pricing article, tangential to anti-cheat.  
  <https://hrej.cz/article/fortnite-zdrazuje-za-stejne-penize-dostanete-mene-epic-chce-pomoct-zaplatit-ucty>
- `[vendor-site | el | off-topic]` Greek-localized GTA5-Mods user file listing for Fortnite-themed GTA 5 skins, no cheats.  
  <https://el.gta5-mods.com/users/raviabhishek1/files>
- `[forum-thread | en | off-topic]` VN-Zoom EN mirror thread on NVIDIA driver release for THE FINALS/Fortnite.  
  <https://en.vn-z.vn/threads/rtx-500-celebration-continues-nine-dlss-games-and-new-geforce-game-ready-driver-for-%E2%80%98the-finals%E2%80%99.79/>
- `[forum-thread | en | off-topic]` VN-Zoom EN mirror thread on NVIDIA Reflex and RTX 4070 SUPER driver.  
  <https://en.vn-z.vn/threads/nvidia-reflex-surpasses-100-games-a-new-game-ready-driver-for-geforce-rtx-4070-super-and-new-dlss-games.88/>
- `[wiki | en | off-topic]` Wikipedia article on the VN-Zoom Vietnamese tech forum.  
  <https://en.wikipedia.org/wiki/VN-Zoom>
- `[tor2web-mirror | en | off-topic]` Onion Reddit mirror of r/EscapefromTarkov server-status complaint thread.  
  <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/r/EscapefromTarkov/comments/rk2tg7/are_the_servers_on_fire_currently/>
- `[forum-thread | en | off-topic]` PUBG forums user profile matching 'subdread' keyword, unrelated noise.  
  <https://forums.pubg.com/profile/250363-subdread/>
- `[forum-thread | en | off-topic]` AskTRP forums.red thread about dating 'dread game', unrelated noise match.  
  <https://www.forums.red/p/AskTRP/157088/dread_game_backfired>
- `[forum-thread | en | off-topic]` Chess.com community thread discussing chess cheating in 2026.  
  <https://www.chess.com/forum/view/community/chess-cheaters-in-2026-myth-or-reality>
- `[forum-thread | en | off-topic]` BleepingComputer forum thread titled 'Enter cheat code', unrelated noise match.  
  <https://www.bleepingcomputer.com/forums/t/613727/enter-cheat-code/>
- `[forum-thread | en | off-topic]` BleepingComputer forum thread about .onion ransomware infection, not cheat-related.  
  <https://www.bleepingcomputer.com/forums/t/646727/onion/>
- `[forum-thread | en | off-topic]` BleepingComputer help thread on Cry128/CryptON .onion ransomware infection.  
  <https://www.bleepingcomputer.com/forums/t/646173/emergency-need-help-about-onion-virus/>
- `[forum-thread | en | off-topic]` BleepingComputer thread on cleaning up .onion-extension ransomware files.  
  <https://www.bleepingcomputer.com/forums/t/646212/how-to-remove-all-onion-files-from-pc/>
- `[forum-thread | en | off-topic]` BleepingComputer thread about the Security Onion distro's admin password, unrelated to cheats.  
  <https://www.bleepingcomputer.com/forums/t/755403/security-onion-administrator-password/>
- `[paste-dump | en | off-topic]` Scribd-hosted dump of console commands.  
  <https://www.scribd.com/document/731811321/commands>
- `[github-repo | en | off-topic]` Leaked sources of the Russian Solaris darknet marketplace.  
  <https://github.com/crimza/solaris-marketplace>
- `[news-aggregator | en | off-topic]` Harvard TagTeam feed-item aggregator page referencing dark web / Telegra.ph abuse coverage.  
  <https://tagteam.harvard.edu/hub_feeds/4277/feed_items/17164677/content>
- `[news-article | en | off-topic]` Dexerto article about a DoorDash customer data breach, unrelated to cheat scene.  
  <https://www.dexerto.com/food/doordash-warns-hackers-stole-customer-data-including-delivery-addresses-phone-numbers-3434057/>
- `[wiki | en | off-topic]` Wikipedia page on defunct XMR-only darknet market White House Market.  
  <https://en.wikipedia.org/wiki/White_House_Market>
- `[wiki | en | off-topic]` Wikipedia page on RAMP, a defunct Russian darknet marketplace.  
  <https://en.wikipedia.org/wiki/Russian_Anonymous_Marketplace>
- `[wiki | en | off-topic]` Wikipedia page on defunct darknet market Black Market Reloaded.  
  <https://en.wikipedia.org/wiki/Black_Market_Reloaded>
- `[wiki | en | off-topic]` Wikipedia page on defunct Eckmar DarkMarket darknet marketplace.  
  <https://en.wikipedia.org/wiki/DarkMarket>
- `[wiki | en | off-topic]` Wikipedia page on defunct Evolution darknet marketplace.  
  <https://en.wikipedia.org/wiki/Evolution_(marketplace>
- `[wiki | en | off-topic]` Wikipedia page on The Hub 2014 darknet market review forum.  
  <https://en.wikipedia.org/wiki/The_Hub_(forum>
- `[wiki | en | off-topic]` Wikipedia page on unrelated clearnet CheatCodes.com game-codes site.  
  <https://en.wikipedia.org/wiki/CheatCodes.com>
- `[wiki | en | off-topic]` Wikipedia article on website spoofing; keyword collision, unrelated to game cheats.  
  <https://en.wikipedia.org/wiki/Website_spoofing>
- `[news-article | en | off-topic]` MEXC news article returned as tangential noise for exploit.in/nulled.to queries; not scene-relevant.  
  <https://www.mexc.com/news/142529>
- `[misc | en | off-topic]` ANU LINK mailing-list archive post about Spamhaus Wikileaks mirror malware warning; noise.  
  <https://mailman.anu.edu.au/pipermail/link/2010-December/023072.html>
- `[wiki | en | off-topic]` Wikipedia article on Dread Central horror site; keyword-collision noise.  
  <https://en.wikipedia.org/wiki/Dread_Central>
- `[wiki | en | off-topic]` Wikipedia article on the Dread tabletop RPG; keyword noise.  
  <https://en.wikipedia.org/wiki/Dread_(role-playing_game>
- `[wiki | en | off-topic]` Wikipedia article on Dreadnoughts video game; keyword noise.  
  <https://en.wikipedia.org/wiki/Dreadnoughts_(video_game>
- `[wiki | en | off-topic]` Wikipedia article on Dread Delusion video game; keyword noise.  
  <https://en.wikipedia.org/wiki/Dread_Delusion>
- `[wiki | en | off-topic]` Wikipedia disambiguation page for 'Dread'; noise.  
  <https://en.wikipedia.org/wiki/Dread>
- `[wiki | en | off-topic]` Wikipedia article on Dread Hunger video game; keyword noise.  
  <https://en.wikipedia.org/wiki/Dread_Hunger>
- `[wiki | en | off-topic]` Wikipedia article on spoofing as an anti-piracy measure, unrelated to HWID spoofing.  
  <https://en.wikipedia.org/wiki/Spoofing_(anti-piracy_measure>
- `[forum-thread | es | off-topic]` Spanish Mediavida off-topic thread about Forocoches being hacked.  
  <https://www.mediavida.com/foro/off-topic/han-hackeado-forocoches-han-hackeado-forocoches-728625>
- `[personal-blog | ja | off-topic]` Zenn blog on NVIDIA RTX Spark consumer PC impact in 2026, unrelated to anti-cheat.  
  <https://zenn.dev/kakuremi/articles/nvidia-rtx-spark-consumer-pc-impact-2026>
- `[news-article | ja | off-topic]` ITmedia news article (likely 2018 general tech/business piece) tangentially linked via Arm Windows gaming coverage.  
  <https://www.itmedia.co.jp/news/spv/1808/28/news064.html>
- `[researcher-blog | ko | off-topic]` Theori 2024 corporate rebranding announcement post.  
  <https://theori.io/ko/blog/rebranding-2024>
- `[researcher-blog | ko | off-topic]` Theori culture piece analyzing MBTI results of 22 hackers.  
  <https://theori.io/ko/blog/hacker-mbti>
- `[researcher-blog | ko | off-topic]` Theori white-hat aptitude test guiding readers toward web, system, or reversing tracks.  
  <https://theori.io/ko/blog/hacking-test>
- `[forum-thread | pl | off-topic]` Polish cshacked.pl thread for an RL Tibia CloudBot.  
  <https://www.cshacked.pl/rl-tibia-cloudbot-t166323/>
- `[news-aggregator | ru | off-topic]` Xakep tag index page for 'simulator' articles including hacking simulators.  
  <https://xakep.ru/tag/simulyator/>
- `[news-aggregator | ru | off-topic]` Xakep SCF tag index page covering HTB Driver writeup and PrintNightmare SCF content.  
  <https://xakep.ru/tag/scf/>
- `[forum-thread | tr | off-topic]` DonanimArsivi CreamAPI DLC unlock guide warning against EAC/BattlEye-protected titles.  
  <https://forum.donanimarsivi.com/konu/ucretli-steam-epic-ubisoft-dlcleri-bedavaya-alma-creamapi.487421/>
- `[forum-thread | vi | off-topic]` Vietnamese GameVN thread about MapleStory private server (lậu).  
  <https://forum.gamevn.com/threads/private-ms-server-lau.440710/>
- `[forum-thread | vi | off-topic]` Voz Vietnamese thread on Google Play refund cheating scheme unrelated to anti-cheat research.  
  <https://voz.vn/t/cheat-refund-game-chplay.84623/>
- `[forum-thread | vi | off-topic]` VN-Z Vietnamese thread sharing IObit Driver Booster Pro portable with incidental Fortnite Chapter 5 driver mention.  
  <https://vn-z.vn/threads/iobit-driver-booster-pro-v-11-2-0-46-portable.28979/>
- `[forum-thread | vi | off-topic]` GameVN Vietnamese thread sharing a general Vietnamese Hacker Handbook document.  
  <https://forum.gamevn.com/threads/so-tay-hacker-hay-lem-ne.599922/>
- `[news-aggregator | vi | off-topic]` GameK Vietnamese news tag page aggregating 'account hacking' stories.  
  <https://gamek.vn/hack-tai-khoan.htm>


---

## By Language

Same deduped corpus, grouped by page language. Use this to pick a reading track in your preferred language.

| Language | URLs |
|----------|-----:|
| English (`en`) | 558 |
| Chinese (Simplified) (`zh-cn`) | 526 |
| Russian (`ru`) | 295 |
| Japanese (`ja`) | 113 |
| Korean (`ko`) | 99 |
| Turkish (`tr`) | 53 |
| Polish (`pl`) | 41 |
| Vietnamese (`vi`) | 29 |
| Czech (`cs`) | 23 |
| Thai (`th`) | 22 |
| German (`de`) | 8 |
| Spanish (`es`) | 7 |
| Multi-language (`mixed`) | 3 |
| Portuguese (BR) (`pt-br`) | 3 |
| Chinese (Traditional) (`zh-tw`) | 3 |
| Greek (`el`) | 1 |
| Dutch (`nl`) | 1 |

### English  _(n=558)_

- `[account-market | high]` EliteP vpers Fortnite trading subforum index for account and item marketplace threads.  
  <https://www.elitepvpers.com/forum/fortnite-trading/>
- `[aimbot-esp | high]` GitLab repo johnxgooa/fortnite-hack-cheat-2026 advertising a Fortnite cheat.  
  <https://gitlab.com/johnxgooa/fortnite-hack-cheat-2026>
- `[aimbot-esp | high]` GitLab topic index of Fortnite ESP/hack repos.  
  <https://gitlab.com/explore/projects/topics/fortnite+esp+hack>
- `[aimbot-esp | high]` FNCheat feature inventory page listing Fortnite cheat capabilities.  
  <https://fncheat.com/features/>
- `[aimbot-esp | high]` ForgeCheats EN product page for CourierScript Fortnite aimbot/ESP cheat (2026).  
  <https://forgecheats.com/en/game/fortnite/courierscript/>
- `[aimbot-esp | high]` Vendor landing page for a 2026 Fortnite aimbot hack product.  
  <https://fortniteaimbot.com/fortnite-aimbot-hack/>
- `[aimbot-esp | high]` Vendor Fortnite aimbot product page with per-weapon profiles.  
  <https://fortniteaimbot.com/fortnite-aimbot/>
- `[battleye-reverse | high]` secret.club writeup on how BattlEye detects hypervisors — required reading for HV-based bypass work.  
  <https://secret.club/2020/01/12/battleye-hypervisor-detection.html>
- `[battleye-reverse | high]` secret.club 2019 BattlEye analysis covering BEService-BEClient named pipe and scanner internals.  
  <https://secret.club/2019/02/10/battleye-anticheat.html>
- `[byovd-kernel | high]` KDU (Kernel Driver Utility): loads unsigned drivers via known-vulnerable signed providers for DSE bypass.  
  <https://github.com/hfiref0x/KDU>
- `[byovd-kernel | high]` EfiGuard: UEFI bootkit that disables PatchGuard and DSE at boot time, widely used by AC research community.  
  <https://github.com/Mattiwatti/EfiGuard>
- `[cheat-detection-research | high]` Secret.club researcher blog index covering anti-cheat and game reversing deep-dives.  
  <https://secret.club/>
- `[cheat-detection-research | high]` Back.engineering blog index with posts on anti-cheat internals and game RE.  
  <https://back.engineering/blog/>
- `[cheat-detection-research | high]` ACM paper (DOI 10.1145/3733817.3762701) on game cheat detection research.  
  <https://dl.acm.org/doi/10.1145/3733817.3762701>
- `[cheat-market | high]` EP Fortnite-trading listing bundling a Fortnite cheat with HWID spoofer and unban service.  
  <https://www.elitepvpers.com/forum/fortnite-trading/4582152-fortnite-cheat-hwid-spoofer-unban-fortnite.html>
- `[cheat-market | high]` Vendor landing page selling Fortnite cheats.  
  <https://fortnitecheats.net/>
- `[cheat-market | high]` Salty Shop reseller product page for Fecurity Fortnite cheat plus accounts.  
  <https://saltyshop.cc/products/fortnite>
- `[cheat-market | high]` NexusTools paid Fortnite cheat listing claiming kernel bypass and HWID spoofer.  
  <https://nexustools.net/tool.html?id=fortnite-cheat>
- `[cheat-market | high]` Commercial Fortnite ESP+aimbot vendor features page.  
  <https://fortniteaimbot.com/features/>
- `[cheat-market | high]` AncientHack vendor homepage marketing premium Fortnite cheats with claimed active EAC bypass.  
  <https://ancienthack.com/en>
- `[cheat-market | high]` FNCheat vendor EAC-undetected status checklist page for their Fortnite cheat.  
  <https://fncheat.com/forum/undetected-status/>
- `[cheat-market | high]` FNCheat buyer review by patchDayMike of post-EAC-patch rebuild time for the Fortnite cheat.  
  <https://fncheat.com/reviews/fortnite-eac-update-review-patchdaymike/>
- `[cheat-market | high]` FNCheat vendor homepage selling Fortnite ESP/aimbot/radar cheat package.  
  <https://fncheat.com/>
- `[cheat-market | high]` FNCheat vendor forum index for Fortnite cheat customers.  
  <https://fncheat.com/forum/>
- `[cheat-market | high]` Vendor Fortnite cheat download landing page for the 2026 package.  
  <https://fortniteaimbot.com/fortnite-cheat-download/>
- `[cheat-market | high]` CheatGlobal forum tag index listing Fortnite aimbot vendor threads like ngrhook and SEKAHOOK.  
  <https://cheatglobal.com/tags/fortnite-aimbot/>
- `[cheat-market | high]` BulkScript multi-game cheat vendor homepage listing Fortnite among 12+ titles.  
  <https://bulkscript.com/>
- `[cheat-market | high]` Tateware vendor buying guide on Fortnite cheat market consolidation and HWID spoofer necessity in 2026.  
  <https://tateware.com/blog/buy-fortnite-cheats-safely-2026>
- `[cheat-market | high]` Tateware vendor review ranking 2026 Fortnite cheat providers.  
  <https://tateware.com/blog/best-fortnite-cheats-2026.html>
- `[cheat-market | high]` Vantage market-analysis blog on Russian/CIS forums as largest cheat-dev hubs post-2024 crackdowns.  
  <https://vantage.sale/blog/why-fortnite-cheats-are-more-popular-than-ever-in-2026>
- `[cheat-market | high]` CheatSupply clearnet Fortnite cheat marketplace with pricing and crypto/QR payment flow.  
  <https://cheatsupply.com/fortnite-cheats>
- `[cheat-market | high]` Tateware ranking of tested undetected Fortnite cheats for 2026.  
  <https://tateware.com/blog/best-fortnite-cheats-2026>
- `[cheat-market | high]` CheatSupply guide covering externals, colorbots and 2026 kernel-cheat pricing floor.  
  <https://cheatsupply.com/guides/best-fortnite-cheats>
- `[cheat-seller | high]` Overlayhack vendor page describing EAC/EAAC/Javelin bypass via manual-map driver and hidden system thread.  
  <https://overlayhack.com/eac-eaac-anti-cheat-bypass>
- `[cheat-seller | high]` VindyCheats private Fortnite external vendor marketing page claiming undetected 2026 status.  
  <https://vindycheats.com/fortnite-undetected/>
- `[dma-firmware | high]` ElitePvPers Fortnite subforum thread on DMA firmware.  
  <https://www.elitepvpers.com/forum/fortnite/5335291-dma-firmware.html>
- `[dma-hardware | high]` DMA-cheats.com Fortnite product page selling DMA-based Fortnite cheats.  
  <https://www.dma-cheats.com/fortnite>
- `[dma-hardware | high]` dma.store storefront selling DMA hardware for cheating.  
  <https://dma.store/>
- `[dma-hardware | high]` dma.solutions vendor blog guide to Fortnite DMA cheats.  
  <https://dma.solutions/blog/fortnite-dma-cheats-guide>
- `[dma-hardware | high]` dma.solutions 2026 overview post describing their DMA cheat offerings.  
  <https://dma.solutions/blog/dma-solutions-overview-2026>
- `[dma-hardware | high]` Lunarcheats category page listing DMA cheat products.  
  <https://lunarcheats.gg/dma-cheats>
- `[eac-docs | high]` Epic Online Services announcement introducing Easy Anti-Cheat Linux v2.  
  <https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2>
- `[eac-reverse | high]` GitHub repo jhon2f/fortnite-ac-reversal containing Fortnite EAC reversing notes and PoCs.  
  <https://github.com/jhon2f/fortnite-ac-reversal>
- `[eac-reverse | high]` Analysis index doc in jhon2f/fortnite-ac-reversal mapping EAC reversing chapters.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/analysis/00-index.md>
- `[eac-reverse | high]` Markdown chapter on EAC emulation inside the jhon2f/fortnite-ac-reversal repo.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/13-eac-emulation.md>
- `[eac-reverse | high]` Markdown chapter on Fortnite integrity checks in jhon2f/fortnite-ac-reversal.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/07-fortnite-integrity.md>
- `[eac-reverse | high]` README for EAC emulation stub PoC under jhon2f/fortnite-ac-reversal.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/poc/eac-emu-stub/README.md>
- `[eac-reverse | high]` Fork/mirror repo toreto67/fortnite-ac-reversal with Fortnite EAC reversing material.  
  <https://github.com/toreto67/fortnite-ac-reversal>
- `[eac-reverse | high]` GitHub repo BishopTopG/all-about-eac collecting EasyAntiCheat reversing notes.  
  <https://github.com/BishopTopG/all-about-eac>
- `[eac-reverse | high]` EP trading thread selling an undetected driver bypass for EasyAntiCheat.  
  <https://www.elitepvpers.com/forum/trading/5036984-undetected-driver-bypass-eac.html>
- `[eac-reverse | high]` GameModifier guide on bypassing Easy Anti-Cheat for Fortnite.  
  <https://gamemodifier.com/blog/fortnite-eac-bypass-easy-anticheat-guide>
- `[eac-reverse | high]` Fork of fortnite-ac-reversal documenting workflow/checklist for reversing Fortnite anti-cheat.  
  <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/14-workflow-and-checklist.md>
- `[eac-reverse | high]` NextrixVFX fortnite-ac-reversal GitHub repo documenting Fortnite anti-cheat reverse engineering.  
  <https://github.com/NextrixVFX/fortnite-ac-reversal>
- `[eac-reverse | high]` GitHub repo analyzing EasyAntiCheat and Epic Online Services internals for Fortnite.  
  <https://github.com/tylerkenyon/eac-eos-fortnite-analysis>
- `[eac-reverse | high]` GitHub repo reverse-engineering the EasyAntiCheat kernel driver.  
  <https://github.com/adamvalves/easyanticheat-kernel-driver-re>
- `[eac-reverse | high]` Kernel-mode packet filter/killer targeting EasyAntiCheat network traffic.  
  <https://github.com/gmh5225/EAC-Kernel-Packet-Fucker>
- `[eac-reverse | high]` Public EasyAntiCheat bypass repository.  
  <https://github.com/gamecheats-net/EAC-Bypasser>
- `[eac-reverse | high]` GitHub topic index listing repos tagged bypass-eac.  
  <https://github.com/topics/bypass-eac>
- `[eac-reverse | high]` Blog arguing EAC v2 won't eliminate cheating, with technical analysis.  
  <https://peq42.com/blog/why-eac-v2-wont-fix-game-cheating/>
- `[eac-reverse | high]` GitLab topic explorer listing projects tagged easy-anticheat-bypass.  
  <https://gitlab.com/explore/projects/topics/easy-anticheat-bypass>
- `[eac-reverse | high]` Wikipedia overview of Easy Anti-Cheat kernel driver and Epic's Kamu acquisition.  
  <https://en.wikipedia.org/wiki/Easy_Anti-Cheat>
- `[eac-reverse | high]` Habr article comments section discussing EasyAntiCheat screenshot-on-focus client-server capability.  
  <https://habr.com/en/articles/251199/comments>
- `[eac-reverse | high]` Gigazine EN on Epic offering EAC and voice chat free through EOS for developers.  
  <https://gigazine.net/gsc_news/en/20210623-epic-games-voice-easy-anti-cheats>
- `[eac-reverse | high]` Heise news on Fortnite Linux Proton beta and EAC Linux v2 using TPM/Secure Boot/eBPF without kernel module.  
  <https://www.heise.de/en/news/Fortnite-now-runs-on-Linux-but-not-on-Steam-Deck-or-Steam-Machine-11547689.html>
- `[eac-reverse | high]` TalkEsport article on Fortnite Proton beta, EAC v2 details, and Steam Deck exclusion.  
  <https://www.talkesport.com/news/fortnite/fortnite-linux-proton-beta-easy-anti-cheat-v2/>
- `[eac-reverse | high]` Microsoft Q&A on Win11 kernel-mode hardware-enforced stack protection incompatibility with EasyAntiCheat driver.  
  <https://learn.microsoft.com/en-us/answers/questions/4092994/allow-exception-for-windows-11-kernel-mode-hardwar>
- `[eac-reverse | high]` Public kernel-mode driver bypassing EasyAntiCheat with r/w memory, NOP patching, API hooking, hook-based IPC.  
  <https://github.com/gmh5225/Driver-EAC-Bypass>
- `[eac-reverse | high]` CVEAC-2020 secret.club writeup: patching EAC.sys integrity checks plus ObRegisterCallbacks pre-op PoC.  
  <https://secret.club/2020/04/08/eac_integrity_check_bypass.html>
- `[eac-reverse | high]` UC thread discussing EAC's detection of VMEXIT timing on custom hypervisors.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/513478-eac-detects-every-single-hypervisor-exits.html>
- `[eac-reverse | high]` GuidedHacking thread hosting unpacked EasyAntiCheat.sys dumps, usermode DLL, Rust/Apex strings and tracer log.  
  <https://guidedhacking.com/threads/easy-anti-cheat-eac-driver-dumps-unpacked-modules.12281/>
- `[eac-reverse | high]` GitHub repo hosting leaked EasyAntiCheat.sys driver file, primary clearnet EAC-leak mirror.  
  <https://github.com/gmh5225/EAC-EasyAntiCheat-Src-1>
- `[eac-reverse | high]` EasyAntiCheat emulator repo for bypassing/simulating EAC.  
  <https://github.com/CamxxCore/EasyAntiCheat-Emulator>
- `[eac-reverse | high]` GitHub repo by adrianyy containing EasyAntiCheat driver reversing notes and tooling.  
  <https://github.com/adrianyy/EACReversing>
- `[eac-reverse | high]` September 2021 reversal project of the EasyAntiCheat driver covering HWID, injection, and integrity checks.  
  <https://github.com/ch4ncellor/EAC-Reversal>
- `[eac-reverse | high]` back.engineering writeup on EasyAntiCheat XTEA buffer decryption and unsigned PE section injection exploit.  
  <https://back.engineering/blog/10/08/2021/>
- `[eac-reverse | high]` DeepWiki documentation of the gmh5225 EAC leak repo, mapping 18 IDA-decompiled EasyAntiCheat C sources and vm.asm covering kernel-module detection, hooks, injected process and VM detection.  
  <https://deepwiki.com/gmh5225/eac-easyanticheat-src-1>
- `[faceit-ac | high]` Cheat-vendor technical breakdown of FACEIT AC: PML4 scan, BYOVD blacklist, DMA detection, Ring-0 limits.  
  <https://www.faceitcheats.store/faceit-anticheat/>
- `[fortnite-direct | high]` Lunarcheats store page selling a Fortnite DMA cheat product.  
  <https://lunarcheats.gg/store/fortnite-dma-cheat>
- `[fortnite-direct | high]` CrazyCapy store product page for a Direct Fortnite DMA cheat.  
  <https://crazycapystore.com/product/direct-fortnite-dma/>
- `[fortnite-direct | high]` ProCheat vendor page for a Fortnite DMA cheat.  
  <https://procheat.pro/en/fortnite-cheats/fortnite-dma-cheat>
- `[fortnite-direct | high]` Madchad store product page for the Blurred Fortnite DMA cheat.  
  <https://madchad.net/product/blurred-fortnite-dma/>
- `[fortnite-direct | high]` Ivsofte vendor blog guide to Fortnite cheats.  
  <https://ivsofte.biz/en/blog/fortnite-cheats-guide/>
- `[fortnite-direct | high]` HackVsHack thread sharing a free Fortnite DMA external cheat with aimbot/ESP and makcu support.  
  <https://hackvshack.net/threads/fortnite-free-dma-external-cheat-aimbot-makcu-wallhack-esp-for-players-bots-and-loot.14456/>
- `[fortnite-direct | high]` ElitePvPers Fortnite thread discussing whether DMA cheating is still viable.  
  <https://www.elitepvpers.com/forum/fortnite/5316353-fortnite-dma-still-thing-2.html>
- `[fortnite-direct | high]` ElitePvPers Fortnite subforum index page.  
  <https://www.elitepvpers.com/forum/fortnite/index2.html>
- `[fortnite-direct | high]` ProofCore storefront page selling a Fortnite cheat.  
  <https://proofcore.io/products/fortnite-cheat>
- `[fortnite-direct | high]` Cheater.ninja Fortnite category listing cheats and spoofers.  
  <https://cheater.ninja/fortnite>
- `[fortnite-direct | high]` GameModifier blog on 2026 undetected Fortnite aimbot/ESP/wallhack cheats.  
  <https://gamemodifier.com/blog/fortnite-cheats-undetected-aimbot-esp-wallhack-2026>
- `[fortnite-direct | high]` DailyGamingGuides article walking through Fortnite cheating options.  
  <https://dailygamingguides.com/articles/fortnite-cheat-guide/>
- `[fortnite-direct | high]` ForgeCheats Fortnite game category storefront page.  
  <https://forgecheats.com/en/game/fortnite/>
- `[fortnite-direct | high]` CheatsFortnite.com storefront homepage selling Fortnite cheats.  
  <https://cheatsfortnite.com/>
- `[fortnite-direct | high]` External Fortnite cheat repo dated 2026.  
  <https://github.com/fencehelmsmandock/Fortnite-External-2026>
- `[fortnite-direct | high]` Gentoo Linux setup notes for running Fortnite under EAC v2.  
  <https://github.com/firesand/Gentoo-EAC-v2-Fortnite>
- `[fortnite-direct | high]` The Register article on Fortnite Linux beta via EAC v2 (Dec 2026).  
  <https://www.theregister.com/os-platforms/2026/12/04/good-news-everyone-fortnite-on-linux-is-in-beta/5314701>
- `[fortnite-direct | high]` 9to5Linux coverage of Fortnite on Linux with EAC via Proton.  
  <https://9to5linux.com/epic-games-brings-fortnite-to-linux-with-easy-anti-cheat-via-proton>
- `[fortnite-direct | high]` Tom's Hardware article on Fortnite EAC v2 Linux launch excluding Steam Deck.  
  <https://www.tomshardware.com/video-games/pc-gaming/epic-games-brings-fortnite-to-linux-with-eac-v2-but-steam-deck-and-steam-machine-miss-out-the-ball-is-in-valves-court>
- `[fortnite-direct | high]` Finalboss guide on EAC Linux v2 requirements and Steam Deck status for Fortnite.  
  <https://finalboss.io/fortnite-on-linux-eac-linux-v2-requirements-and-steam-deck-status>
- `[fortnite-direct | high]` How-to guide for running Fortnite on Linux with EAC v2.  
  <https://talkwithtech.com/how-to-play-fortnite-on-linux/>
- `[fortnite-direct | high]` ProCheat product page for Fortnite Covcheg ESP wallhack cheat.  
  <https://procheat.pro/en/fortnite-cheats/fortnite-covcheg-esp>
- `[fortnite-direct | high]` Evicted.wtf product page for Fortnite AI aimbot cheat with HWID spoofer bundle.  
  <https://evicted.wtf/product-101-fortnite-cheat-evicted-ai-aimbot>
- `[fortnite-direct | high]` OMG Ubuntu news post announcing Fortnite Linux beta via Proton and EAC v2.  
  <https://www.omgubuntu.co.uk/2026/12/fortnite-for-linux-is-now-in-beta>
- `[fortnite-direct | high]` XDA Developers article on EAC Linux v2 launch enabling Fortnite via Proton, Steam Deck excluded.  
  <https://www.xda-developers.com/eac-linux-v2-is-finally-here-as-fortnite-becomes-playable-through-proton-but-not-steamos-yet/>
- `[fortnite-direct | high]` GamingOnLinux writeup on Fortnite Linux beta and SteamOS kexec limitation.  
  <https://www.gamingonlinux.com/2026/12/fortnite-arrives-on-linux-in-beta-but-not-for-steamos-yet/>
- `[fortnite-direct | high]` LinuxCompatible coverage of Fortnite Linux beta launch with EAC v2 kernel/userspace split.  
  <https://www.linuxcompatible.org/story/fortnite-on-linux-now-available-in-beta-via-proton-and-eac-v2>
- `[fortnite-direct | high]` LinuxStans how-to blog on Fortnite Linux beta and Steam Deck lockout.  
  <https://linuxstans.com/fortnite-linux-beta/>
- `[fortnite-direct | high]` UnixGaming technical explainer on EAC v2, distro matrix, and Steam Deck status.  
  <https://unixgaming.org/fortnite-eac-linux-v2-steam-deck-2026/>
- `[fortnite-direct | high]` Terapep blog guide on CachyOS linux-cachyos-eac signed kernel and eac-setup for Fortnite.  
  <https://www.terapep.com/blog/cachyos-eac-kernel-fortnite-linux-setup-guide-2026/>
- `[fortnite-direct | high]` GitLab repo advertising a 2026 Fortnite cheat drop.  
  <https://gitlab.com/darkprojectss/fortnite-hack-2026>
- `[fortnite-direct | high]` GitLab topic listing free Fortnite cheat projects.  
  <https://gitlab.com/explore/projects/topics/fortnite-free>
- `[fortnite-direct | high]` GitHub repo publishing Fortnite external cheat source code.  
  <https://github.com/xetzzy/Fortnite-External-Source>
- `[fortnite-direct | high]` GitHub repo for a Fortnite external cheat framework with custom kernel driver, page-table R/W, import obfuscation, and UE object parsing.  
  <https://github.com/d0do47/fortnite-external>
- `[fortnite-direct | high]` DeepWiki breakdown of gmh5225's IOCTL-driver plus DX9/ImGui Fortnite external cheat source.  
  <https://deepwiki.com/gmh5225/fortnite-external-cheat-source-code>
- `[fortnite-direct | high]` Notebookcheck 2025 news on Epic's lifetime Fortnite ban and mandatory YouTube apology video.  
  <https://www.notebookcheck.net/Epic-Games-cracks-down-hard-on-Fortnite-cheater-with-lifetime-ban-and-public-apology.963394.0.html>
- `[fortnite-direct | high]` TechRadar piece citing Rainway on malware-laced Fortnite cheats flooding the internet.  
  <https://www.techradar.com/news/players-cheating-in-fortnite-are-flooding-internet-with-malware>
- `[fortnite-direct | high]` Sportskeeda stat piece citing Surfshark data on 26.8M Fortnite cheat searches.  
  <https://sportskeeda.com/esports/fortnite-players-cheat-online-multiplayer-game-26-822-000-searches-hacks>
- `[fortnite-direct | high]` Zadeyo 2026 writeup mapping Fortnite cheating communities across subreddits, Discords, vendor hubs, and EAC status bots.  
  <https://zadeyo.com/blog/fortnite-cheating-community-reddit-discord>
- `[fortnite-direct | high]` MPGH Fortnite Hacks & Cheats subforum index.  
  <https://www.mpgh.net/forum/931-fortnite-hacks-cheats>
- `[fortnite-direct | high]` Elitepvpers Fortnite subforum landing page for cheat buying/selling and discussion.  
  <https://elitepvpers.com/forum/fortnite>
- `[fortnite-direct | high]` OwnedCore Fortnite subforum index covering HWID spoofer and cheat threads.  
  <https://www.ownedcore.com/forums/fps/fortnite/>
- `[fortnite-direct | high]` Gumroad listing for a paid Fortnite cheat under 'eboyfriends', under-construction stub.  
  <https://eboyfriends.gumroad.com/l/fortnite>
- `[fortnite-direct | high]` Nov 2026 news article on Epic Games' crackdown on a Fortnite rare-token black market.  
  <https://games.gg/news/epic-games-initiates-fortnite-token-cheating-crackdown/>
- `[fortnite-direct | high]` Wikipedia article on Fortnite Ballistic, the EAC-protected tactical mode.  
  <https://en.wikipedia.org/wiki/Fortnite_Ballistic>
- `[game-reversing-general | high]` Awesome-list repo aggregating game-security and anti-cheat reverse-engineering resources.  
  <https://github.com/gmh5225/awesome-game-security>
- `[generic-anticheat | high]` Rohan Aggarwal HITB AMS 2023 slide deck on bypassing anti-cheats (EAC/BattlEye/Vanguard) in competitive games.  
  <https://conference.hitb.org/hitbsecconf2023ams/materials/D1T2%20-%20Bypassing%20Anti-Cheats%20&%20Hacking%20Competitive%20Games%20-%20Rohan%20Aggarwal.pdf>
- `[generic-anticheat | high]` Anybrain anti-cheat vendor blog overview of the state of cheating in 2026.  
  <https://blog.anybrain.gg/the-state-of-cheating-in-2026/>
- `[generic-anticheat | high]` rubyeex personal blog covering Elytra UE5 cheat, WARDOGS, BE/EAC/VGK anti-cheat research.  
  <https://rubyeex.dev/>
- `[generic-anticheat | high]` rubyeex GitHub profile, companion repos to rubyeex.dev AC research blog.  
  <https://github.com/rubyeex>
- `[generic-anticheat | high]` UnknownCheats Anti-Cheat Bypass subforum index.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/>
- `[hwid-spoof | high]` GitHub repo named FortniteSpoofer, HWID spoofer targeting Fortnite/EAC, with French README.  
  <https://github.com/MAZlearner/FortniteSpoofer>
- `[hwid-spoof | high]` EACKernelReversal repo markdown titled EAC Complete Spoofing Guide covering HWID spoofing techniques.  
  <https://github.com/EntityRealm/EACKernelReversal/blob/main/EAC_Complete_Spoofing_Guide.md>
- `[hwid-spoof | high]` DeepWiki auto-generated docs for gmh5225's EAC/BattlEye HWID spoofer repo covering SMBIOS/disk/MAC spoofing.  
  <https://deepwiki.com/gmh5225/Hwid-Spoofer-EAC-BE>
- `[hwid-spoof | high]` DeepWiki overview of gmh5225/full-hwid-spoofer-v6 kernel-mode HWID spoofer source.  
  <https://deepwiki.com/gmh5225/full-hwid-spoofer-v6>
- `[hwid-spoof | high]` djwayne/monotone-hwid-spoofer GitLab repo with kernel HWID spoofer source code.  
  <https://gitlab.com/djwayne/monotone-hwid-spoofer>
- `[hwid-spoof | high]` EP Fortnite subforum thread discussing HWID spoofers for Fortnite EAC bans.  
  <https://www.elitepvpers.com/forum/fortnite/5080215-hwid-spoofer-fortnite.html>
- `[hwid-spoof | high]` EP Fortnite thread requesting a temporary HWID spoofer recommendation.  
  <https://www.elitepvpers.com/forum/fortnite/5369981-suggest-temp-spoofer.html>
- `[hwid-spoof | high]` TraceX HWID spoofer product page targeted at Fortnite.  
  <https://tracexhwidspoofer.com/game/fortnite>
- `[hwid-spoof | high]` Tateware 2026 blog on best HWID spoofers for EAC-protected games.  
  <https://tateware.com/blog/best-hwid-spoofer-eac-games-2026>
- `[hwid-spoof | high]` Tateware 2026 blog on best Fortnite HWID spoofers.  
  <https://tateware.com/blog/best-fortnite-spoofer-2026>
- `[hwid-spoof | high]` Tateware vendor blog post on 2026 Fortnite anti-cheat updates affecting HWID spoofers.  
  <https://tateware.com/blog/fortnite-anti-cheat-update-2026>
- `[hwid-spoof | high]` Hera.gg guide on using HWID spoofers for Fortnite EAC bans.  
  <https://hera.gg/hwid-spoofer-fortnite-guide/>
- `[hwid-spoof | high]` SaturnSpoofer product page for Fortnite HWID spoofer.  
  <https://saturnspoofer.com/games/fortnite-spoofer>
- `[hwid-spoof | high]` SaturnSpoofer product page targeting Easy Anti-Cheat HWID bans.  
  <https://saturnspoofer.com/anti-cheats/eac-hwid-spoofer>
- `[hwid-spoof | high]` SaturnSpoofer blog post on their Fortnite HWID spoofer.  
  <https://saturnspoofer.com/blog/fortnite-hwid-spoofer>
- `[hwid-spoof | high]` GamingForecast article promoting Null spoofer as Fortnite EAC-working spoofer.  
  <https://gamingforecast.co/null-spoofer-best-spoofer-of-fortnite-eac-working-2024/>
- `[hwid-spoof | high]` Cheater.fun tag index listing Fortnite spoofer releases.  
  <https://cheater.fun/tags/fortnite%20spoofer/>
- `[hwid-spoof | high]` CheaterMad post releasing SMUV free Fortnite spoofer/cleaner (2021).  
  <https://cheatermad.com/fortnite-free-spoofer-smuv-cleaner-2021/>
- `[hwid-spoof | high]` EShubCheats product page for a temporary Fortnite HWID spoofer.  
  <https://eshubcheats.com/hacks/product/473-fortnite-spoofer-temporary/>
- `[hwid-spoof | high]` HWID spoofer repo targeting Fortnite hardware bans.  
  <https://github.com/niceguy7718/fortnite-spoofer>
- `[hwid-spoof | high]` GitHub repo ThecaioX/FortniteSpoofer: HWID/serial/MAC randomizer targeting Fortnite and Valorant bans.  
  <https://github.com/ThecaioX/FortniteSpoofer>
- `[hwid-spoof | high]` ForgeCheats permanent HWID spoofer page advertising Fortnite tournament kick fix and EAC/BE bypass.  
  <https://forgecheats.com/en/game/hwid-spoofer/permanent/>
- `[hwid-spoof | high]` GitHub HWID cycler for Win10/11 claiming Fortnite hardware-ban bypass.  
  <https://github.com/AM-md/FortniteSpoofer>
- `[hwid-spoof | high]` Sync.top HWID spoofer vendor homepage targeting EAC/BE-protected games.  
  <https://sync.top/>
- `[hwid-spoof | high]` ivsofte HWID spoofer vendor listing Fortnite among supported EAC/BE games.  
  <https://ivsofte.biz/en/games/spoofer/>
- `[hwid-spoof | high]` Elitepvpers Fortnite thread discussing combined cheat plus HWID spoofer vendors.  
  <https://www.elitepvpers.com/forum/fortnite/5325993-cheat-spoofer.html>
- `[hwid-spoof | high]` Elitepvpers Fortnite-trading thread for spoofer and cheat bundle sales.  
  <https://www.elitepvpers.com/forum/fortnite-trading/4566271-spoofer-cheat.html>
- `[hwid-spoof | high]` TracexHWIDspoofer vendor explainer on EAC HWID ban mechanics across games in 2026.  
  <https://tracexhwidspoofer.com/anti-cheat/easyanticheat>
- `[hwid-spoof | high]` Sellpass storefront for 'Dread' commercial HWID spoofer covering EAC, BattlEye, Vanguard, Ricochet, FiveM.  
  <https://dreadfn.sellpass.io/products/Dread-Temp-Spoofer>
- `[hypervisor-bypass | high]` Secret.club post on using hypervisors for memory introspection and reverse engineering.  
  <https://secret.club/2025/06/02/hypervisors-for-memory-introspection-and-reverse-engineering.html>
- `[hypervisor-bypass | high]` memN0ps GitHub profile README hosting hypervisor and Windows kernel RE projects.  
  <https://github.com/memN0ps/memN0ps>
- `[hypervisor-bypass | high]` UnknownCheats Anti-Cheat Bypass thread for Hyperhide, a hypervisor-based cheat hider targeting EAC/BE scans.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/430627-hyperhide.html>
- `[hypervisor-bypass | high]` KANKOSHEV/Hyperhide GitHub repo — hypervisor fork used to hide cheats from EAC/BattlEye scans.  
  <https://github.com/KANKOSHEV/Hyperhide>
- `[hypervisor-bypass | high]` UC thread on MandelBulb UEFI hypervisor cheat framework for anti-cheat bypass.  
  <https://www.unknowncheats.me/forum/anti-cheat-bypass/577089-mandelbulb.html>
- `[offset-dumper | high]` HackVsHack thread on an agentic remote offsets dumper for Fortnite via DMA.  
  <https://hackvshack.net/threads/agentic-offsets-dumper-for-game-fortnite-dma-poor-dma-reading-remote-offset-dumper.14460/>
- `[sdk-generator | high]` Fortnite-specific SDK dumper/generator fork of Dumper-7 pre-release testing branch.  
  <https://github.com/Ducki67/Cyanide/releases/tag/testing>
- `[sdk-generator | high]` x64 UE Dumper for UE 4.11-5.8 with Cheat Engine bridge and SDK/USMAP export.  
  <https://github.com/bbfox0703/UE5CEDumper>
- `[sdk-generator | high]` UE4/UE5 SDK generator supporting UE 4.20-5.3 including Fortnite shipping binary.  
  <https://github.com/McDaived/UE-Dumper>
- `[sdk-generator | high]` Fortnite-focused automatic UE SDK dumper via DLL injection targeting pre-4.25 builds.  
  <https://github.com/EZFNDEV/UEDumper>
- `[sdk-generator | high]` Injectable DLL SDK generator for UE4/UE5 games auto-discovering GObjects/GNames/ProcessEvent.  
  <https://github.com/TheGeogeo/DumperX>
- `[sdk-generator | high]` Release tracker mirror for UE5CEDumper v959 build.  
  <https://newreleases.io/project/github/bbfox0703/UE5CEDumper/release/v959>
- `[sdk-generator | high]` Release history page for bbfox0703 UE5CEDumper with frequent 2026 builds.  
  <https://github.com/bbfox0703/UE5CEDumper/releases>
- `[sdk-generator | high]` Overview writeup of Encryqed/Dumper-7, the de facto UE4/UE5 SDK generator.  
  <https://hysenlabs.com/projects/encryqed-dumper-7>
- `[sdk-generator | high]` The most prominent UE4/UE5 SDK dumper, actively maintained injected DLL.  
  <https://github.com/Encryqed/Dumper-7>
- `[vanguard-reverse | high]` Chris Gates (Gbps) personal blog with deep writeups on Riot Vanguard and EasyAntiCheat internals plus PatchGuard.  
  <https://gbps.io/>
- `[wallhack | high]` GitLab topic page indexing fortnite-wallhack repos.  
  <https://gitlab.com/explore/projects/topics/fortnite-wallhack>
- `[ace-tencent-reverse | medium]` English Wikipedia page on Tencent Anti-Cheat Expert (ACE).  
  <https://en.wikipedia.org/wiki/Anti-Cheat_Expert>
- `[battleye-reverse | medium]` English Habr post on BattlEye architecture (BEService/BEDaisy/BEClient/BEServer) and memory anomaly detection.  
  <https://habr.com/en/post/483068>
- `[battleye-reverse | medium]` Blog teardown of BEDaisy.sys, ObRegisterCallback usage, and test-signing restrictions in modern kernel anti-cheats.  
  <https://s4dbrd.github.io/posts/how-kernel-anti-cheats-work/>
- `[battleye-reverse | medium]` 2018 blog walkthrough of Windows local kernel-mode debugging as cheat-building for BattlEye.  
  <https://murdebrique.com/2018/04/26/windows-local-kernel-mode-debugging-aka-how-to-build-a-cheat-software/>
- `[battleye-reverse | medium]` SaturnSpoofer vendor blog explainer on what BattlEye is.  
  <https://saturnspoofer.com/blog/what-is-battleye>
- `[battleye-reverse | medium]` Hacker News discussion thread on BattlEye's BEDaisy.sys preemptive kernel component.  
  <https://news.ycombinator.com/item?id=21989459>
- `[battleye-reverse | medium]` X/Twitter thread by axel__tv debating BattlEye subscription tiers and kernel coverage versus Vanguard.  
  <https://x.com/axel__tv/status/1945835028614615487>
- `[battleye-reverse | medium]` GitHub topic index listing C-language repositories tagged BattlEye.  
  <https://github.com/topics/battleye?l=c>
- `[battleye-reverse | medium]` Wikipedia overview article on the BattlEye anti-cheat system.  
  <https://en.wikipedia.org/wiki/BattlEye>
- `[byovd-kernel | medium]` Gigazine EN on ransomware abusing Genshin mhyprot2.sys driver to kill AV (BYOVD).  
  <https://gigazine.net/gsc_news/en/20220826-genshin-impact-anti-cheat-system-disable-antivirus/>
- `[byovd-kernel | medium]` _xeroxz GitHub profile with vdm, physmeme, msrexec vulnerable-driver manipulation repos.  
  <https://github.com/_xeroxz>
- `[byovd-kernel | medium]` DSEFix: historical tool to disable Driver Signature Enforcement via CI!g_CiOptions overwrite.  
  <https://github.com/hfiref0x/DSEFix>
- `[byovd-kernel | medium]` driver-guard repo — scans local kernel drivers against LOLDrivers and detects BYOVD primitives.  
  <https://github.com/njuj/driver-guard>
- `[byovd-kernel | medium]` LOLDrivers entry for a specific vulnerable signed driver (NeacSafe64 or similar AC driver).  
  <https://www.loldrivers.io/drivers/d474d8ad-14d9-4664-addd-86b4a9b7a1a5/>
- `[byovd-kernel | medium]` LOLDrivers entry for a specific vulnerable signed driver used in BYOVD research.  
  <https://www.loldrivers.io/drivers/271ace20-2f68-4695-9579-0d4de8cb4fe6/>
- `[byovd-kernel | medium]` LOLDrivers master catalog of vulnerable signed Windows drivers used for BYOVD.  
  <https://www.loldrivers.io/>
- `[byovd-kernel | medium]` LOLDrivers entry for a specific vulnerable signed driver (likely GameDriverX64 or similar AC driver).  
  <https://www.loldrivers.io/drivers/13d67487-8c65-47bb-a3d3-d799b5f7533b/>
- `[byovd-kernel | medium]` Blog on BYOVD EDR-killer kill chains inside RaaS kits and HVCI/WDAC/ASR mitigation stack.  
  <https://www.modernsecurity.nl/byovd-edr-killers-asr-wdac-hvci/>
- `[byovd-kernel | medium]` PrivacyGuides news writeup on decade-old Secure Boot bypass vulnerabilities still exploitable in 2026 via MS-signed UEFI shims.  
  <https://www.privacyguides.org/news/2026/07/16/secure-boot-easily-bypassable-using-decade-old-vulnerabilities/>
- `[byovd-kernel | medium]` SecurityWeek coverage of ESET's finding on vulnerable MS-signed UEFI shims enabling Secure Boot bypass, relevant to preboot cheat loaders.  
  <https://www.securityweek.com/old-uefi-shims-expose-systems-to-secure-boot-bypass/>
- `[byovd-kernel | medium]` DarkReading article on forgotten Microsoft-signed bootloaders creating a Secure Boot blind spot exploitable for preboot persistence.  
  <https://www.darkreading.com/cyber-risk/forgotten-bootloaders-expose-secure-boot-blind-spot>
- `[byovd-kernel | medium]` Wikipedia article on the BlackLotus UEFI bootkit that bypasses Secure Boot via vulnerable signed bootloaders.  
  <https://en.wikipedia.org/wiki/BlackLotus>
- `[byovd-kernel | medium]` ESET research blog detailing eleven forgotten MS-signed UEFI shims that undermine Secure Boot, usable as cheat loader preboot vectors.  
  <https://www.esetngblog.com/post/forgotten-uefi-shims-undermining-secure-boot>
- `[cheat-detection-research | medium]` Scribd-hosted cheat analysis writeup (reverse engineering a game cheat).  
  <https://www.scribd.com/document/723375533/cheat-analysis>
- `[cheat-detection-research | medium]` Gearsme article on AI/behavioral anti-cheat detection trends in 2026.  
  <https://gearsme.com/news/online-gaming-cheating-detection-in-2026/>
- `[cheat-dev-general | medium]` Rubyeex developer blog covering cheat and reverse engineering topics.  
  <https://www.rubyeex.dev/blog>
- `[cheat-dev-general | medium]` Voidex cheats forum thread discussing whether cheating is safe in 2026.  
  <https://voidexcheats.com/forum/is-cheating-safe-2026>
- `[cheat-dev-general | medium]` Hacker Steam onion SEO reference page covering gaming hacks, anti-cheat detection and game modification.  
  <http://hackextgzvgz2wqi5kajrxypmgt5dn44nw7sluew3wvliqexidbmncid.onion/>
- `[cheat-market | medium]` ProCheat EN storefront landing page selling private cheats for games.  
  <https://procheat.pro/en>
- `[cheat-market | medium]` The Hacker News Dec 2026 report on 5000+ fake game-cheat lures on Hugging Face and GitHub pushing infostealers via ClickFix.  
  <https://thehackernews.com/2026/12/hackers-flood-hugging-face-and-github.html>
- `[cheat-market | medium]` TechRadar Dec 2026 coverage of the fake game-cheat spam campaign on Hugging Face and GitHub.  
  <https://www.techradar.com/pro/security/attackers-spam-hugging-face-and-github-with-thousands-of-fake-game-cheat-pages-steering-users-toward-malware>
- `[cheat-market | medium]` Technology.org Dec 2 2026 writeup of JFrog-sourced fake cheat infostealer campaign on HF and GitHub.  
  <https://www.technology.org/2026/12/02/fake-game-cheats-hugging-face-github-infostealer-jfrog/>
- `[disk-serial-spoof | medium]` WizeCheats TitanX driver-level NVMe/SATA/GPT/MBR spoofer product page.  
  <https://wizecheats.ru/en/spoofer-hwid/titanx-spoofer>
- `[dma-hardware | medium]` SaturnSpoofer blog article explaining DMA cheats.  
  <https://saturnspoofer.com/blog/dma-cheats>
- `[dma-hardware | medium]` Ivsofte vendor blog guide to DMA cheats.  
  <https://ivsofte.biz/en/blog/dma-guide/>
- `[dma-hardware | medium]` DMAKingdom support forum thread listing DMA cheats and spoofers across games.  
  <https://support.dmakingdom.net/topic/226-dma-cheat-list-~-all-games-spoofers/>
- `[dma-hardware | medium]` YouTube video related to DMA cheating scene.  
  <https://www.youtube.com/watch?v=yQDQMBu8Zxk>
- `[dma-hardware | medium]` ForgeCheats DMA cards and firmware catalog page.  
  <https://forgecheats.com/en/dma/>
- `[dma-hardware | medium]` GameBreaker beginner guide to DMA hardware for 2026.  
  <https://gamebreaker.ru/en/blog/dma-oborudovanie-2026-polnyj-gajd-dlya-novichkov>
- `[eac-reverse | medium]` Habr comments on EAC War Thunder false positives and kernel driver shipping.  
  <https://habr.com/en/companies/serverspace/articles/832858/comments/>
- `[eac-reverse | medium]` ProBoards thread on EAC bypass for Bandai Namco anime games, mod vs online discussion.  
  <https://animegamemods.freeforums.net/thread/3162/easy-anticheat-bypass>
- `[eac-reverse | medium]` MPGH thread asking for EasyAntiCheat bypass methods or injectors.  
  <https://www.mpgh.net/forum/showthread.php?t=1385079>
- `[faceit-ac | medium]` FileFix writeup on FACEIT_AC.sys kernel driver install path, Secure Boot enforcement, and BSOD conflict signatures.  
  <https://www.filefix.org/faceit-ac-bsod.html>
- `[faceit-docs | medium]` Official FACEIT support BSOD troubleshooting page confirming FACEIT_AC.sys driver path and conflicts.  
  <https://support.faceit.com/hc/en-us/articles/360014175140-Troubleshooting-blue-screens>
- `[fortnite-direct | medium]` Scribd upload dumping Fortnite cheat/console commands content.  
  <https://www.scribd.com/document/801061532/Message>
- `[game-reversing-general | medium]` YouTube channel linked from the RE/underground blog cluster covering reversing content.  
  <https://www.youtube.com/channel/UCRBuhH1Nvyqc2dfyzB0mMAw>
- `[game-reversing-general | medium]` Maurice Heumann (momo5502) GitHub profile, AC emulator and boiii Call of Duty client author.  
  <https://github.com/momo5502>
- `[game-reversing-general | medium]` momo5502 Navaja Negra 2024 talk on Windows user-space emulator for DRM/anti-cheat analysis.  
  <https://momo5502.com/posts/2024-10-04-the-art-of-windows-user-space-emulation/>
- `[game-reversing-general | medium]` momo5502 blog post auditing AI-agent-generated decompilation of Modern Warfare 2.  
  <https://momo5502.com/posts/2026-08-22-mw2-decompilation-audit/>
- `[game-reversing-general | medium]` momo5502 writeup reverse engineering integrity checks in Call of Duty Black Ops 3.  
  <https://momo5502.com/posts/2022-11-17-reverse-engineering-integrity-checks-in-black-ops-3/>
- `[game-reversing-general | medium]` momo5502 blog post on AI-agent assisted game decompilation project.  
  <https://momo5502.com/posts/2026-10-09-game-decompilation/>
- `[game-reversing-general | medium]` OwnedCore thread on WoW/Warden reverse-engineering toolchain: static obf, anti-debug, TLS callbacks, RET-based call detection.  
  <https://www.ownedcore.com/forums/world-of-warcraft/world-of-warcraft-bots-programs/wow-memory-editing/647309-my-assumptions-of-tools-skills-required-reverse-engineer-correct.html>
- `[generic-anticheat | medium]` Bloodstrike-on-Linux repo markdown guide for bypassing the game's anti-cheat.  
  <https://github.com/esooLsIeicuJehT/bloodstrike_linux/blob/main/ANTICHEAT_BYPASS_GUIDE.md>
- `[generic-anticheat | medium]` Claude Code SKILL.md playbook for reverse engineering anti-cheat drivers in the dslsdzc/rev-skills repo.  
  <https://github.com/dslsdzc/rev-skills/blob/main/.claude/skills/re-anti-cheat/SKILL.md>
- `[generic-anticheat | medium]` Habr article (English) part of 'Человек мухлюющий' series on anti-cheat limitations.  
  <https://habr.com/en/articles/1021894/>
- `[generic-anticheat | medium]` Gigazine EN article on CoD MW2 RICOCHET mass false bans including singleplayer.  
  <https://gigazine.net/gsc_news/en/20221205-call-of-duty-mw2-false-ban>
- `[generic-anticheat | medium]` Gigazine EN on non-technical anti-cheat mitigations (R6 BattlEye bans, level gating).  
  <https://gigazine.net/gsc_news/en/20240121-non-technical-video-games-cheat-mitigations/>
- `[generic-anticheat | medium]` Gigazine EN on Vizor abusing RICOCHET hardcoded signature strings via Whisper to ban CoD players.  
  <https://gigazine.net/gsc_news/en/20241108-call-of-duty-hacker-banned/>
- `[generic-anticheat | medium]` Gigazine EN on CoD RICOCHET Cloaking penalty hiding legit players from cheaters.  
  <https://gigazine.net/gsc_news/en/20220428-call-of-duty-struck-blind-anti-cheat/>
- `[generic-anticheat | medium]` Gigazine EN on CoD RICOCHET announcement - kernel driver + ML anti-cheat.  
  <https://gigazine.net/gsc_news/en/20211014-call-of-duty-anti-cheat/>
- `[generic-anticheat | medium]` SaturnSpoofer vendor blog explainer on kernel-level anti-cheat.  
  <https://saturnspoofer.com/blog/kernel-level-anti-cheat>
- `[generic-anticheat | medium]` Shattered.io 2026 analysis comparing TPM 2.0/Secure Boot/VBS requirements across EAC, BattlEye, and Vanguard.  
  <https://shattered.io/eac-vs-battleye-vs-vanguard-tpm-2026/>
- `[generic-anticheat | medium]` Maurice Heumann personal landing page and blog index for AC reversing research.  
  <https://momo5502.com/>
- `[generic-anticheat | medium]` momo5502 blog with deep-dive posts on EAC, BattlEye, and DRM anti-cheat reverse engineering.  
  <https://momo5502.com/blog/>
- `[generic-anticheat | medium]` Windows user-mode emulator for running anti-cheat modules outside the OS for research.  
  <https://github.com/momo5502/emulator>
- `[generic-anticheat | medium]` Wyvernkernel: KDMapper-loaded driver for anti-cheat bypass and cross-process memory I/O.  
  <https://github.com/SnyakoCode/wyvernkernel>
- `[generic-anticheat | medium]` GuidedHacking anti-cheat bypass and antidebug tutorials subforum index with stickied EAC guides.  
  <https://guidedhacking.com/forums/anticheat-bypass-antidebug-tutorials.46/>
- `[generic-anticheat | medium]` secret.club writeup on kernel-mode anticheat internals and bypass surfaces.  
  <https://secret.club/2020/04/09/kernel_mode_anticheat.html>
- `[generic-anticheat | medium]` arXiv paper 'If It Looks Like a Rootkit' — academic teardown of EAC/BE/Vanguard/FACEIT kernel anti-cheats.  
  <https://arxiv.org/html/2408.00500v1>
- `[generic-anticheat | medium]` Wikipedia overview of ring-0 anti-cheats (EAC, BattlEye, Vanguard, ACE, nProtect) with risks and controversies.  
  <https://en.wikipedia.org/wiki/Kernel-level_anti-cheat>
- `[generic-anticheat | medium]` Yang 2020 MSc thesis on reverse engineering the obfuscated Warden binary: dynamic loading, scan regions, anti-debug.  
  <https://whileydave.com/publications/Yang20_MSc.pdf>
- `[generic-anticheat | medium]` Historical insider blog explaining Blizzard Warden scan/response protocol and hash-based RC4 rekeying.  
  <http://onwarden.blogspot.com/2007/11/in-plain-english.html>
- `[generic-anticheat | medium]` HackMag walkthrough locating Blizzard Warden scanner via VirtualAlloc logging and bypassing by hook/patch.  
  <https://hackmag.com/stuff/deceiving-blizzard-warden>
- `[generic-anticheat | medium]` Bot-dev forum thread detailing Blizzard behavioural detection vectors beyond Warden memory scans.  
  <https://www.thebuddyforum.com/threads/how-blizzard-detects-if-you-are-botting-actual-information-here.234178/>
- `[generic-anticheat | medium]` Jordan Whittle blog on locating Warden scanner by signature f3 a4 5f 5e c3 and bypassing via result manipulation.  
  <https://jordanwhittle.com/posts/exploiting-warden/>
- `[generic-anticheat | medium]` GitHub repo WardenScanner: WoW 3.3.5a Warden research tool with RC4 derivation, VTable monitor, HWBP tracer.  
  <https://github.com/Likon69/WardenScanner>
- `[generic-anticheat | medium]` Oct 2026 writeup of a C# Warden dumper using HWBPs with decrypted request format and SRP6 to SHA1 RC4 derivation.  
  <https://www.indiekings.com/2026/10/warden-wows-anti-cheat-is-scanner.html>
- `[generic-anticheat | medium]` Tor2web/libreddit onion mirror of r/GamingLeaksAndRumours thread about Warzone Ricochet kernel driver leak.  
  <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/r/GamingLeaksAndRumours/comments/q88iar/the_kernel_driver_for_warzones_new_anticheat/>
- `[generic-anticheat | medium]` GitHub repo hosting an anti-cheat removal and awareness guide README.  
  <https://github.com/Sloff11550/Anti-cheat-Guide---Readme>
- `[generic-anticheat | medium]` Dread onion forum frontpage hosting /d/cybersecurity, /d/opsec, /d/malware, /d/hacking subdreads with cheat-reversing activity.  
  <http://dreadytu5e57d2xyx2fdgpvqnaf7zxhwr65k5vozpfbotulgv46lc7id.onion/>
- `[generic-anticheat | medium]` Dread forum's current canonical onion address post-Oct-2026 key rotation, gated by access queue.  
  <http://dreadohblesmagfagqup24vw7catlvmqhhce5itz7wxr4vffgemjzaad.onion/>
- `[hwid-spoof | medium]` DeepWiki page for skotschia/hwid_spoofer user-mode HWID spoofing utility.  
  <https://deepwiki.com/skotschia/hwid_spoofer>
- `[hwid-spoof | medium]` GitLab topic index of Valorant HWID spoofer projects (Vanguard-targeted).  
  <https://gitlab.com/explore/projects/topics/valorant-hwid-spoofer>
- `[hwid-spoof | medium]` GitLab topic index of DayZ-targeted HWID spoofer projects (BattlEye).  
  <https://gitlab.com/explore/projects/topics/dayz-hwid-spoofer>
- `[hwid-spoof | medium]` GitLab topic index of Warzone/Ricochet-targeted HWID spoofer projects.  
  <https://gitlab.com/explore/projects/topics/warzone-spoofer>
- `[hwid-spoof | medium]` CreedV2 blog on 2026 HWID spoofer technical mechanics and identity virtualization.  
  <https://www.creedv2.com/blog/hwid-spoofers-in-2026-technical-mechanics-identity-virtualization>
- `[hwid-spoof | medium]` CreedV2 blog comparing permanent vs temporary HWID spoofers in 2026.  
  <https://creedv2.com/blog/permanent-vs-temporary-hwid-spoofer-choosing-your-solution-in-2026>
- `[hwid-spoof | medium]` TraceX blog comparing permanent vs temporary HWID spoofers.  
  <https://tracexhwidspoofer.com/blog/permanent-vs-temporary-spoofer>
- `[hwid-spoof | medium]` TraceX blog comparing HWID spoofer vs clean Windows install.  
  <https://tracexhwidspoofer.com/blog/hwid-spoofer-vs-clean-install>
- `[hwid-spoof | medium]` DivineDigital 2026 guide ranking best HWID spoofers.  
  <https://divinedigital.cc/blogs/guides/best-hwid-spoofers-in-2026-a-complete-guide>
- `[hwid-spoof | medium]` Tateware blog comparing permanent vs temporary HWID spoofers.  
  <https://tateware.com/blog/permanent-vs-temporary-hwid-spoofer>
- `[hwid-spoof | medium]` CheatStore blog comparing permanent vs temporary HWID spoofers for 2026.  
  <https://cheatstore.net/blog/permanent-vs-temporary-hwid-spoofer-best-choice-2026>
- `[hwid-spoof | medium]` ZhexCheats explainer on how HWID spoofers work.  
  <https://zhexcheats.com/en/blog/game-hacking-guides/hwid-spoofer-explained>
- `[hwid-spoof | medium]` ChamsCheats introductory blog on HWID spoofers.  
  <https://chamscheats.com/blogs/what-is-an-hwid-spoofer>
- `[hwid-spoof | medium]` SkyCheats HWID spoofer/changer/cleaner product listing.  
  <https://www.skycheats.com/hwid-spoofer-changer-cleaner/>
- `[hwid-spoof | medium]` Ambani.dev developer page about a HWID spoofer project.  
  <https://ambani.dev/spoofer>
- `[hwid-spoof | medium]` CheaterMad bypass category index listing spoofer and anti-cheat bypass releases.  
  <https://cheatermad.com/bypass/>
- `[hwid-spoof | medium]` GitLab topic explorer listing projects tagged cs2-hwid-spoofer.  
  <https://gitlab.com/explore/projects/topics/cs2-hwid-spoofer>
- `[hwid-spoof | medium]` GitLab repo blackstars/monotone-hwid-spoofer, a custom HWID spoofer for bypassing hardware/IP bans.  
  <https://gitlab.com/blackstars/monotone-hwid-spoofer>
- `[hwid-spoof | medium]` ProCheat EN vendor catalog selling HWID spoofers to beat hardware bans.  
  <https://procheat.pro/en/hwid-spoofer>
- `[hwid-spoof | medium]` ProCheat Rust permanent HWID spoofer product page targeting EAC fingerprint reset.  
  <https://procheat.pro/en/rust-cheats/rust-spoofer-permanent>
- `[hwid-spoof | medium]` Evicted EN guide on checking HWID bans for Rust, Valorant, COD and Tarkov.  
  <https://evicted.wtf/page-36-how-to-check-hwid-ban>
- `[hwid-spoof | medium]` Evicted.wtf product page for a private HWID spoofer.  
  <https://evicted.wtf/product-7-spoofer>
- `[hwid-spoof | medium]` Evicted.fun product page for a HWID spoofer, sister site to evicted.wtf.  
  <https://evicted.fun/product-24-spoofer>
- `[hwid-spoof | medium]` Evicted.fun product page for a Fortnite/Rust HWID spoofer.  
  <https://evicted.fun/product-7-spoofer>
- `[hwid-spoof | medium]` ForgeCheats seed-based 1-click 'Reported' HWID spoofer product page.  
  <https://forgecheats.com/en/game/hwid-spoofer/reported/>
- `[hwid-spoof | medium]` ForgeCheats EN HWID spoofer category landing page listing spoofer variants.  
  <https://forgecheats.com/en/game/hwid-spoofer/>
- `[hwid-spoof | medium]` ForgeCheats blog post on when HWID spoofers fail against Vanguard and Ricochet in 2026.  
  <https://forgecheats.com/en/blog/kogda-spufer-ne-pomogaet/>
- `[hwid-spoof | medium]` WizeCheats Kron permanent spoofer product page covering EAC/BE/ACE/VGK/FACEIT.  
  <https://wizecheats.ru/en/spoofer-hwid/kron>
- `[hwid-spoof | medium]` WizeCheats Escape From Tarkov Kron spoofer product page.  
  <https://wizecheats.ru/en/chity-escape-from-tarkov/eft-spoofer-kron>
- `[hwid-spoof | medium]` WizeCheats Delta Force Kron spoofer product page.  
  <https://wizecheats.ru/en/chity-delta-force/delta-force-spoofer>
- `[hwid-spoof | medium]` LunarCheats permanent HWID unban spoofer product page.  
  <https://lunarcheats.gg/store/hwid-spoofers/permanent-spoofer>
- `[hwid-spoof | medium]` CamelotCheats permanent HWID spoofer product page.  
  <https://camelotcheats.com/hwid-spoofer/permanent/>
- `[hwid-spoof | medium]` CheatStore HWID spoofer catalog covering permanent, temporary, and TPM variants.  
  <https://cheatstore.net/hwid-spoofer>
- `[hwid-spoof | medium]` PrivateCheatz HWID spoofer catalog page.  
  <https://www.privatecheatz.com/hwid-spoofer/>
- `[hwid-spoof | medium]` OwnHacks permanent HWID spoofer product page priced around $22.  
  <https://ownhacks.com/hwid-spoofer/permanent-spoofer>
- `[hwid-spoof | medium]` SourceForge project page for TraceX HWID spoofer targeting Valorant/Apex/Warzone/Fortnite with trace cleaner.  
  <https://sourceforge.net/projects/hardware-hwid-id-spoofer/>
- `[hwid-spoof | medium]` Safecon affiliate-style 2026 HWID spoofer download guide.  
  <https://safecontechnology.com/hwid-spoofer/>
- `[hwid-spoof | medium]` elitepvpers Dec 2026 thread about HWID ban wave, Revo detection, and CookieBunker/Oxine perm spoofer recommendations.  
  <https://elitepvpers.com/forum/rob-run/5392389-any-spoofer.html>
- `[hwid-spoof | medium]` Dec 2026 elitepvpers Rob Run thread selling Arcane external cheat bundled with temp HWID spoofer.  
  <https://www.elitepvpers.com/forum/rob-run/5392403-safe-cheat-spoofer.html>
- `[hwid-spoof | medium]` GitLab topic index listing FiveM ban-bypass projects.  
  <https://gitlab.com/explore/projects/topics/fivem-bypass-ban>
- `[hwid-spoof | medium]` GitLab topic index listing FiveM HWID-spoofer projects.  
  <https://gitlab.com/explore/projects/topics/fivem-spoofer>
- `[hypervisor-bypass | medium]` Greavesnet author page aggregating memN0ps hypervisor and kernel RE posts.  
  <https://greavesnet.com/author/https-secret-club-author-memn0ps/>
- `[hypervisor-bypass | medium]` memN0ps GitHub profile, Rust kernel and hypervisor research author of hypervisor-rs and illusion-rs.  
  <https://github.com/memN0ps>
- `[hypervisor-bypass | medium]` Intel VT-x hypervisor in Rust with EPT hooks and VMX root operation for educational research.  
  <https://github.com/memN0ps/hypervisor-rs>
- `[hypervisor-bypass | medium]` UEFI-launched Rust hypervisor using VT-x + EPT for stealth kernel research on Windows 10/11.  
  <https://github.com/memN0ps/illusion-rs>
- `[hypervisor-bypass | medium]` memN0ps blog with writeups accompanying hypervisor-rs and illusion-rs Rust VT-x projects.  
  <https://memn0ps.github.io/>
- `[hypervisor-bypass | medium]` Satoshi Tanda GitHub profile with MiniVisor, HyperPlatform, DdiMon and Hello-VT-rp hypervisor research.  
  <https://github.com/tandasat>
- `[hypervisor-bypass | medium]` Educational Intel VT Redirect Protection sample hypervisor demonstrating guest paging redirect.  
  <https://github.com/tandasat/Hello-VT-rp>
- `[hypervisor-bypass | medium]` Widely-cited educational Intel VT-x based hypervisor framework.  
  <https://github.com/tandasat/HyperPlatform>
- `[hypervisor-bypass | medium]` gbhv simple Intel VT-x hypervisor framework by Gbps for Windows research.  
  <https://github.com/Gbps/gbhv>
- `[hypervisor-bypass | medium]` momo5502 writeup on detecting split-TLB hypervisor-assisted hooks.  
  <https://momo5502.com/posts/2022-05-02-detecting-hypervisor-assisted-hooking/>
- `[hypervisor-bypass | medium]` EPT-based stealth kernel hook/shadow-page framework reference used by cheat devs.  
  <https://github.com/tandasat/DdiMon>
- `[hypervisor-bypass | medium]` Alex Ionescu's minimal Intel VT-x hypervisor skeleton used as base for cheat HVs.  
  <https://github.com/ionescu007/SimpleVisor>
- `[hypervisor-bypass | medium]` Lightweight C++ Intel VT-x hypervisor with EPT, popular cheat framework base.  
  <https://github.com/wbenny/hvpp>
- `[hypervisor-bypass | medium]` Minimalistic VT-x hypervisor with hiding capabilities, used as cheat bypass base.  
  <https://github.com/DarthTon/HyperBone>
- `[hypervisor-bypass | medium]` Hypervisor-assisted kernel debugger with EPT hooks and stealth tracing.  
  <https://github.com/HyperDbg/HyperDbg>
- `[hypervisor-bypass | medium]` Rust Intel VT-x hypervisor tutorial, precursor to no-doze.  
  <https://github.com/memN0ps/hypervisor-101-in-rust>
- `[hypervisor-bypass | medium]` Windows kernel driver Rust hypervisor base for stealth cheat drivers.  
  <https://github.com/memN0ps/matrix-rs>
- `[hypervisor-bypass | medium]` AMD SVM hypervisor in Rust used for Vanguard/anticheat SVM research.  
  <https://github.com/not-matthias/amd_hypervisor>
- `[hypervisor-bypass | medium]` SVM NPT hook framework, cheat-oriented AMD hypervisor hook primitive.  
  <https://github.com/not-matthias/kernel-hook>
- `[hypervisor-bypass | medium]` back.engineering post on hypervisor-based anticheat bypass techniques.  
  <https://back.engineering/17/05/2021/>
- `[hypervisor-bypass | medium]` ajkhoury/HvDbg hypervisor debugger with EPT hooks, referenced in anti-cheat bypass research.  
  <https://github.com/ajkhoury/HvDbg>
- `[hypervisor-bypass | medium]` Daax's 7 Days to Virtualization day-1 post — foundational Intel VT-x hypervisor tutorial underlying cheat HVs.  
  <https://revers.engineering/day-1-introduction-to-virtualization/>
- `[hypervisor-bypass | medium]` Maintained Air14 fork of HyperPlatform, commonly used as a base for cheat hypervisors.  
  <https://github.com/Air14/HyperPlatform>
- `[hypervisor-bypass | medium]` jonomango's Intel VT-x hypervisor with EPT and syscall hooks, cheat-research-grade.  
  <https://github.com/jonomango/hv>
- `[hypervisor-bypass | medium]` vmcall's AMD SVM hypervisor base, referenced for Vanguard/VGK SVM bypass work.  
  <https://github.com/vmcall/amd_hypervisor>
- `[hypervisor-bypass | medium]` back.engineering (_xeroxz) post on physmeme/hv-rootkit physical memory read primitives for cheats.  
  <https://back.engineering/23/08/2020/>
- `[hypervisor-bypass | medium]` memN0ps/nozomi-rs Rust hypervisor in the no-doze/nozomi EPT cheat HV lineage.  
  <https://github.com/memN0ps/nozomi-rs>
- `[kdmapper | medium]` Fork of kdmapper, iqvw64e.sys-based unsigned kernel driver mapper.  
  <https://github.com/thecruz/kdmapper>
- `[kernel-driver-dev | medium]` Generic IOCTL kernel driver scaffold used in cheat/spoofer development.  
  <https://github.com/spooferfun/Ioctl-Driver>
- `[kernel-driver-dev | medium]` Hackyboiz Windows LPE bug hunting part 1 covering kernel driver attack surface audit with IDA.  
  <https://hackyboiz.github.io/2025/12/28/banda/WHS3-bughunting/en/>
- `[kernel-driver-dev | medium]` Hackyboiz Windows LPE bug hunting part 3 English writeup on WDM driver MSR read/write LPE.  
  <https://hackyboiz.github.io/2026/02/01/Libera/whs3-project-part3/En/>
- `[kernel-driver-dev | medium]` Generic Win32 kernel driver for reading/writing process memory used in cheat development.  
  <https://github.com/nkga/cheat-driver>
- `[meta-tool-reference | medium]` Wikipedia page on Cheat Engine memory editor used for building game trainers.  
  <https://en.wikipedia.org/wiki/Cheat_Engine>
- `[obfuscation-crypto | medium]` _xeroxz blog hub covering Themida/VMProtect devirtualization, EQU8 bypass, vulnerable driver and physmem research.  
  <https://back.engineering/>
- `[obfuscation-crypto | medium]` VTIL-Core virtual-machine translation intermediate language used for VMP and Themida devirtualization pipelines.  
  <https://github.com/vtil-project/VTIL-Core>
- `[obfuscation-crypto | medium]` can1357 GitHub profile, co-author of VTIL/NoVmp and back.engineering devirt tooling.  
  <https://github.com/can1357>
- `[ring0-mapper | medium]` SinMapper repo, a manual-map driver loader used in kernel cheat development.  
  <https://github.com/armvirus/SinMapper>
- `[ring0-mapper | medium]` Mirror of SinMapper under gmh5225's driver collection for kernel-mode mapping.  
  <https://github.com/gmh5225/Driver-SinMapper>
- `[ring0-mapper | medium]` Kernel-mode injector repo used for loading unsigned code into Windows kernel.  
  <https://github.com/cybryk/kernelmodeinjector>
- `[smbios-spoof | medium]` ForgeCheats BC HWID spoofer product doing BIOS AHCI/TPM tweaks for BE/EAC spoofing.  
  <https://forgecheats.com/en/game/hwid-spoofer/bc/>
- `[tpm-spoof | medium]` WizeCheats TPM 2.0 chip serial spoofer product page for Valorant/FACEIT/EAC/ACE.  
  <https://wizecheats.ru/en/spoofer-hwid/tpm-spoofer>
- `[vanguard-reverse | medium]` Habr comments thread discussing Battlefield V banning Wine/VM accounts.  
  <https://habr.com/en/news/482830/comments/>
- `[vanguard-reverse | medium]` Habr English mirror on Vanguard update bricking PCs via SATA/NVMe DMA block.  
  <https://habr.com/en/news/1038630/>
- `[vanguard-reverse | medium]` GitHub writeup of a physical-memory exploit manually mapping an unsigned driver past DSE and vgk.  
  <https://github.com/Arty3/Vanguard-Exploit-Analysis>
- `[vanguard-reverse | medium]` Wikipedia article on Riot Vanguard kernel anti-cheat.  
  <https://en.wikipedia.org/wiki/Riot_Vanguard>
- `[vmprotect | medium]` can1357's NoVmp static VMProtect 2/3 devirtualizer built on VTIL.  
  <https://github.com/can1357/NoVmp>
- `[windows-internals | medium]` Hackyboiz research blog walking through Windows minifilter driver Flt APIs and CVE-2024-30085 WNF kernel pointer leak.  
  <https://hackyboiz.github.io/2025/08/15/banda/Minifilter-Driver/en/>
- `[windows-internals | medium]` Hackyboiz English writeup of HEVD nonpaged pool overflow exploit.  
  <https://hackyboiz.github.io/2026/11/19/minzu/Windows_NonpagedPool_Exploit/EN/>
- `[windows-internals | medium]` Hackyboiz WTF Windows kernel fuzzing part 1 English research post.  
  <https://hackyboiz.github.io/2026/06/23/Libera/wtf-windows-kernel-fuzzing-part1/En/>
- `[windows-internals | medium]` Satoshi Tanda blog with writeups on Intel VT, EPT, SMM and PatchGuard internals.  
  <https://tandasat.github.io/>
- `[windows-internals | medium]` Chris Gates (Gbps) GitHub profile for low-level Windows and hypervisor research.  
  <https://github.com/Gbps>
- `[windows-internals | medium]` GitHub profile of hfiref0x, author of UACMe, KDU, WinObjEx64, DSEFix — canonical Windows kernel bypass tooling.  
  <https://github.com/hfiref0x>
- `[windows-internals | medium]` UACMe repo: collection of 70+ Windows UAC bypass techniques, canonical reference.  
  <https://github.com/hfiref0x/UACME>
- `[windows-internals | medium]` WinObjEx64: Windows kernel object browser used for anti-cheat driver inspection.  
  <https://github.com/hfiref0x/WinObjEx64>
- `[windows-internals | medium]` Mattiwatti's GitHub profile: EfiGuard, PatchGuardThoughts, Himemce — Windows kernel/boot/AC research.  
  <https://github.com/Mattiwatti>
- `[windows-internals | medium]` Mattiwatti's blog with writeups on PatchGuard internals and Windows kernel self-protection.  
  <https://mattiwatti.github.io/>
- `[windows-internals | medium]` PatchGuardThoughts: research notes on Windows PatchGuard context layout and verification routines.  
  <https://github.com/Mattiwatti/PatchGuardThoughts>
- `[account-market | low]` Wikipedia article on OGUsers account-trading/SIM-swap forum with repeated database dumps.  
  <https://en.wikipedia.org/wiki/OGUsers>
- `[account-market | low]` Wikipedia article on the Genesis Market bot-shop seized by the FBI in 2023.  
  <https://en.wikipedia.org/wiki/Genesis_Market>
- `[battleye-reverse | low]` War Thunder Steam discussion referencing 2022 BattlEye source leak and 2024 claimed leaks.  
  <https://steamcommunity.com/app/236390/discussions/0/604146154959058504/>
- `[battleye-reverse | low]` ARK Survival Evolved Steam thread referencing BattlEye master server compromise during Bohemia source theft.  
  <https://steamcommunity.com/app/346110/discussions/0/133257636765298771>
- `[byovd-kernel | low]` Rust UEFI bootkit proof-of-concept repo, adjacent kernel/boot-time persistence tooling.  
  <https://github.com/wbaby/bootkit-rs>
- `[byovd-kernel | low]` Prophet Security blog on detecting BYOVD attacks from the defender perspective.  
  <https://www.prophetsecurity.ai/blog/byovd-detection>
- `[byovd-kernel | low]` CERT/CC vulnerability note (VU#616257) likely covering a signed-driver or UEFI shim issue related to BYOVD/Secure Boot.  
  <https://kb.cert.org/vuls/id/616257>
- `[byovd-kernel | low]` TheHackerNews article on old Microsoft-signed Linux UEFI shims enabling Secure Boot bypass.  
  <https://thehackernews.com/2026/07/11-old-microsoft-signed-linux-uefi.html>
- `[byovd-kernel | low]` Infosecurity Magazine news on UEFI shim Secure Boot bypass vulnerability.  
  <https://www.infosecurity-magazine.com/news/uefi-shims-secure-boot-bypass/>
- `[byovd-kernel | low]` TechRadar summary of ESET research showing existing decade-old flaws suffice to bypass UEFI Secure Boot.  
  <https://www.techradar.com/pro/security/no-new-vulnerability-is-needed-to-bypass-uefi-secure-boot-experts-find-attackers-can-exploit-decades-old-flaws-to-gain-access-to-key-systems>
- `[cheat-dev-general | low]` Feedspot directory of top 35 game cheating/hacking forums including MPGH, SKYCheats, InfoCheats.  
  <https://forums.feedspot.com/game_cheating_and_hacking_forums/>
- `[cheat-dev-general | low]` BleepingComputer gaming forum thread discussing Cheat Engine and general cheating tools.  
  <https://www.bleepingcomputer.com/forums/t/137894/cheating-tools/>
- `[cheat-dev-general | low]` PS5 jailbreak HEN with cheat engine for JSON/SHN/MC4/ShnExt, pulling HEN-Cheats-Collection and PS-Game-Patch.  
  <https://github.com/aydencharles/onionHEN>
- `[cheat-market | low]` Evicted writeup about Rob Run cheats and the Recon feature.  
  <https://evicted.wtf/page-83-rob-run-cheats>
- `[cheat-market | low]` Evicted article on Rob Run skin changer and skin unlocks.  
  <https://evicted.wtf/page-167-rob-run-skin-changer>
- `[cheat-market | low]` Evicted writeup on Rob Run eviction mechanics.  
  <https://evicted.wtf/page-95-rob-run-eviction>
- `[cheat-market | low]` Wikipedia article profiling the Nulled cracking forum, adjacent to the underground cheat/crack scene.  
  <https://en.wikipedia.org/wiki/Nulled>
- `[eac-reverse | low]` Evicted article on Rob Run using Easy Anti-Cheat and the ban/appeal flow.  
  <https://evicted.wtf/page-120-does-rob-run-have-anti-cheat>
- `[eac-reverse | low]` Steam Community discussion for Smite referencing EAC errors and bypass behavior.  
  <https://steamcommunity.com/app/386360/discussions/0/3110271287032927044>
- `[eac-reverse | low]` Microsoft Q&A thread troubleshooting a page-fault-in-nonpaged-area BSOD caused by EasyAntiCheat.sys.  
  <https://learn.microsoft.com/en-us/answers/questions/3830354/page-fault-in-nonpaged-area-bsod-easyanticheat-sys>
- `[eac-reverse | low]` Microsoft Q&A thread about consistent BSODs involving EasyAntiCheat.sys driver.  
  <https://learn.microsoft.com/en-us/answers/questions/4089302/consistant-bsod-invovling-easyanticheat-sys-need-h>
- `[eac-reverse | low]` Microsoft Q&A thread about KMODE_EXCEPTION_NOT_HANDLED BSOD caused by EasyAntiCheat driver.  
  <https://learn.microsoft.com/en-us/answers/questions/3765545/bsod-kmode-exception-not-handled-easy-anti-sys>
- `[eac-reverse | low]` Microsoft Q&A minidump analysis thread for EasyAntiCheat crashes.  
  <https://learn.microsoft.com/en-us/answers/questions/4004965/help-me-read-minidump-file-**easyanticheat-crashin>
- `[faceit-ac | low]` CS2 Steam discussion thread on FACEIT AC behavior and performance/memory impact.  
  <https://steamcommunity.com/app/730/discussions/0/595138196466042504>
- `[faceit-ac | low]` Steam discussion on HudSight crosshair overlay being blocked by FACEIT AC — overlay-detection signal.  
  <https://steamcommunity.com/app/1477830/discussions/0/3048356660239036309>
- `[faceit-ac | low]` CS2 Steam thread with player reports on FACEIT AC behavior, HWID, and bans.  
  <https://steamcommunity.com/app/730/discussions/0/4339861336968663300>
- `[fortnite-direct | low]` Google Sites landing page pushing Fortnite aimbot/wallhack/ESP - malware-bait tier.  
  <https://mobile.sites.google.com/view/aimbot-hack/home/Fortnite-Hacks>
- `[fortnite-direct | low]` Docker Hub image labelled Fortnite - scammy loader-style listing.  
  <https://hub.docker.com/r/jose23244/fortnite>
- `[game-reversing-general | low]` Unofficial reverse-engineered client for Call of Duty: Black Ops Cold War.  
  <https://github.com/momo5502/boiii>
- `[game-reversing-general | low]` Adafruit news coverage of momo5502's AI-agent FPS decompilation project.  
  <https://blog.adafruit.com/2026/10/13/500-billion-tokens-later-letting-ai-agents-decompile-a-first-person-shooter/>
- `[game-reversing-general | low]` Matt Van Horn X thread on Reverse Engineer Anything GitHub project uptake.  
  <https://x.com/mvanhorn/status/2110369313811247497>
- `[game-reversing-general | low]` Wikipedia general background on reverse engineering; low-value for anti-cheat specifics.  
  <https://en.wikipedia.org/wiki/Reverse_engineering>
- `[generic-anticheat | low]` Habr sandbox article (English) related to anti-cheat / cheat scene context.  
  <https://habr.com/en/sandbox/68248>
- `[generic-anticheat | low]` Gigazine EN opinion piece on CoD RICOCHET Cloaking approach to cheaters.  
  <https://gigazine.net/gsc_news/en/20220423-stop-treating-cheaters-as-enemy/>
- `[generic-anticheat | low]` Gigazine EN on Destiny 2 adopting BattlEye and anti-cheat as marketing feature.  
  <https://gigazine.net/gsc_news/en/20210826-anti-cheat-games-selling-point/>
- `[generic-anticheat | low]` Shattered.io post on For Honor dropping Steam Deck/Linux Proton support with Vanguard driver-audit notes.  
  <https://shattered.io/for-honor-drops-linux-steam-deck-support-2026/>
- `[generic-anticheat | low]` Explainer article on kernel-level anti-cheat mechanisms, driver exploits, and hardware cheat vectors.  
  <https://sesamedisk.com/kernel-level-anti-cheat-how-it-works-risks/>
- `[generic-anticheat | low]` Counter-Strike 2 Steam Community discussion touching on anti-cheat topic.  
  <https://steamcommunity.com/app/730/discussions/0/6352962504914780900>
- `[generic-anticheat | low]` Locked Steam Community thread referenced from EAC bypass query.  
  <https://steamcommunity.com/discussions/forum/26/135513549098573640>
- `[generic-anticheat | low]` Blizzard Overwatch forum thread complaining about a 2026 cheater wave.  
  <https://us.forums.blizzard.com/en/overwatch/t/new-cheater-wave/1021911>
- `[hwid-spoof | low]` Evicted article on Rob Run HWID bans claiming 200k+ bans, bundle covers Fortnite.  
  <https://evicted.wtf/page-89-does-rob-run-hwid-ban>
- `[hwid-spoof | low]` Wikipedia article on spoofing attacks (IP/MAC/etc.), general background.  
  <https://en.wikipedia.org/wiki/Spoofing_attack>
- `[legal-case | low]` Wikipedia Spaces social network article mentioning Konstantin Rak being sued by Epic over Fortnite cheats.  
  <https://en.wikipedia.org/wiki/Spaces_(social_network>
- `[legal-case | low]` CourtListener opinion page for Bungie v. AimJunkies (2:21-cv-00811) cheat-seller lawsuit.  
  <https://www.courtlistener.com/opinion/10239549/bungie-inc-v-aimjunkiescom/>
- `[legal-case | low]` Full CourtListener docket of Bungie v. AimJunkies with all downloadable filings.  
  <https://www.courtlistener.com/docket/59987462/bungie-inc-v-aimjunkiescom/>
- `[legal-case | low]` PDF of AimJunkies answer and counterclaims (Doc 63) in Bungie v. AimJunkies raising hacking/DMCA counterclaims.  
  <https://storage.courtlistener.com/recap/gov.uscourts.wawd.300479/gov.uscourts.wawd.300479.63.0.pdf>
- `[legal-case | low]` Scribd-hosted Doc 310 post-trial motion for new trial in Bungie v. AimJunkies (July 10 2024).  
  <https://www.scribd.com/document/750007158/via-Game-File-Bungie-Inc-v-Aimjunkies-com-Et-Al-2-21-Cv-00811-No-310-W-D-wash-Jul-10-2024>
- `[legal-case | low]` PC Gamer article on AimJunkies accusing Bungie of hacking in Destiny 2 cheat lawsuit counterclaim.  
  <https://www.pcgamer.com/bungie-accused-of-hacking-by-destiny-2-cheat-maker/>
- `[legal-case | low]` TorrentFreak (June 2021) on Bungie suing AimJunkies for Destiny 2 cheat copyright infringement.  
  <https://torrentfreak.com/destiny-2-creator-bungie-sues-cheat-seller-aimjunkies-for-copyright-infringement-210616/>
- `[legal-case | low]` TorrentFreak (Nov 2021) on AimJunkies accusing Bungie of sharp practices in the Destiny 2 cheat suit.  
  <https://torrentfreak.com/cheat-seller-aimjunkies-accuses-destiny-2-creator-bungie-of-sharp-practice-211129/>
- `[legal-case | low]` TorrentFreak (Sept 2022) on AimJunkies countersuing Bungie for hacking and DMCA violations.  
  <https://torrentfreak.com/aimjunkies-countersues-bungie-for-hacking-and-dmca-violations-220919/>
- `[legal-case | low]` ResetEra forum thread discussing Bungie's landmark jury trial win against Destiny 2 cheat developers.  
  <https://www.resetera.com/threads/bungie-wins-landmark-trial-against-destiny-2-cheat-developers.881874/>
- `[legal-case | low]` nsane Forums mirror of TorrentFreak coverage with discussion of AimJunkies' 'cheating isn't against the law' defense.  
  <https://nsaneforums.com/news/file-sharing-news/aimjunkies-returns-fire-in-destiny-2-copyright-lawsuit-%E2%80%98cheating-isn%E2%80%99t-against-the-law%E2%80%99-r3845/>
- `[legal-case | low]` Wikipedia article on bnetd open-source Battle.net reimplementation and Blizzard client enforcement lawsuits.  
  <https://en.wikipedia.org/wiki/Bnetd>
- `[legal-case | low]` Wikipedia article on the 2025-2026 Arena of Valor SEA Games esports cheating scandal and Tokyogurl/Cheerio conviction.  
  <https://en.wikipedia.org/wiki/Arena_of_Valor_SEA_Games_cheating_scandal>
- `[misc-off-scope | low]` Wikipedia page on TheRealDeal 0day/exploit darknet market history.  
  <https://en.wikipedia.org/wiki/TheRealDeal>
- `[misc-off-scope | low]` Wikipedia general overview of darknet markets.  
  <https://en.wikipedia.org/wiki/Darknet_market>
- `[misc-off-scope | low]` Wikipedia background article on Discord-origin leak incidents.  
  <https://en.wikipedia.org/wiki/Discord_Leaks>
- `[news-generic | low]` SecurityWeek piece on CryptoBandits Windows clipper malware abusing Tor for C2.  
  <https://www.securityweek.com/cryptobandits-malware-doubles-as-a-backdoor-abuses-tor/>
- `[news-generic | low]` SecurityWeek roundup mentioning Tor exit relay hijacking and other security news.  
  <https://www.securityweek.com/in-other-news-tor-exit-relays-hijacked-banks-spot-rogue-ai-agents-self-rebuilding-macos-ransomware/>
- `[news-generic | low]` Wikipedia page documenting BreachForums seizures and reconstitutions with onion references.  
  <https://en.wikipedia.org/wiki/BreachForums>
- `[onion-search | low]` Wikipedia overview of Ahmia Tor search engine, citing its v3 onion address.  
  <https://en.wikipedia.org/wiki/Ahmia>
- `[tor-navigation | low]` onion.live directory listing for Bizzle hacking/carding/fraud forum with PGP-signed mirror.  
  <https://onion.live/site/bizzle>
- `[tor-navigation | low]` Wikipedia article describing The Hidden Wiki .onion directory.  
  <https://en.wikipedia.org/wiki/The_Hidden_Wiki>
- `[tor-navigation | low]` onion.live directory listing for Russian Exploit.in exploit/vuln forum.  
  <https://onion.live/site/exploit-in-forum>
- `[tor-navigation | low]` tor.link directory info page for XSS.is Russian hacking forum, noting defunct v3 onion.  
  <https://tor.link/site/xss-is/info>
- `[tor-navigation | low]` Onionlinkhub directory entry for Exploit.in verified onion address.  
  <https://onionlinkhub.com/links/exploitin/>
- `[tor-navigation | low]` Darknetlive outdated listing page for the Exploit.in v3 onion.  
  <https://darknetlive.com/outdated/exploit>
- `[tor-navigation | low]` dark.fail status page confirming the canonical v3 onion for Exploit.in forum.  
  <https://dark.fail/exploit-in>
- `[tor-navigation | low]` DarkWeb Monitor onion-index listing for the Dread forum.  
  <https://darkweb.thugs.red/site/174-dread>
- `[tor-navigation | low]` Medium article by azutech giving a practitioner guide to safe legal hidden-service OSINT.  
  <https://azutech.medium.com/dark-web-osint-a-practitioners-guide-to-safe-legal-hidden-service-intelligence-c366a7c40b08>
- `[tor-navigation | low]` Researcher writeup on phishing darknet users via vanity-onion squatting to steal Bitcoin.  
  <https://shufflingbytes.com/posts/ripping-off-professional-criminals-by-fermenting-onions-phishing-darknet-users-for-bitcoins/>
- `[tor-navigation | low]` SecurityWeek Nov 2024 article on IP-spoofing attack against Tor directory authorities.  
  <https://www.securityweek.com/ip-spoofing-attack-tried-to-disrupt-tor-network/>
- `[tor-navigation | low]` SecurityWeek report on a Firefox zero-day exploited against Tor Browser users.  
  <https://www.securityweek.com/recent-firefox-zero-day-exploited-against-tor-browser-users/>
- `[tor-navigation | low]` Wikipedia article on Operation Onymous law-enforcement takedown of hidden services.  
  <https://en.wikipedia.org/wiki/Operation_Onymous>
- `[tor-navigation | low]` Wikipedia article on the Silk Road darknet marketplace.  
  <https://en.wikipedia.org/wiki/Silk_Road_(marketplace>
- `[tor-navigation | low]` Wikipedia overview of the Tor anonymity network, referencing recent 0.4.9.17 release.  
  <https://en.wikipedia.org/wiki/Tor_(network>
- `[vanguard-reverse | low]` Suspicious 'Vanguard Bypass Pro' GitHub repo matching a malware distribution pattern.  
  <https://github.com/nessietopblogger/bypass-vanguard>
- `[vanguard-reverse | low]` Suspicious 2026-branded Valorant Vanguard bypass GitHub repo.  
  <https://github.com/pleasantsecto/valorant-vanguard-bypass-2026>
- `[windows-internals | low]` Wikipedia article on eBPF kernel tech; adjacent context for Linux-side anti-cheat and kernel hooking.  
  <https://en.wikipedia.org/wiki/EBPF>
- `[byovd-kernel | adjacent]` githacks mirror of _xeroxz's vdm/physmeme/msrexec vulnerable-driver toolkits.  
  <https://githacks.org/_xeroxz>
- `[cheat-dev-general | adjacent]` githacks mirror site that occasionally mirrors back.engineering AC reversing writeups.  
  <https://githacks.org/>
- `[cheat-dev-general | adjacent]` XSSF Forum onion landing page behind DDoS verification; XSS.is-style hacking forum lead.  
  <http://xssfnet2env65wnrlixkn4io3gzukirz7w767gdilk64iq6dg33jwsad.onion/>
- `[cheat-market | adjacent]` WizeCheats Arc Raiders Fecurity cheat with built-in spoofer and ESP.  
  <https://wizecheats.ru/en/chity-arc-raiders/fecurity>
- `[cheat-market | adjacent]` WizeCheats English storefront index for private game cheats.  
  <https://wizecheats.ru/en>
- `[cheat-market | adjacent]` WizeCheats Dark and Darker Arcane cheat plus spoofer bundle page.  
  <https://wizecheats.ru/en/chity-dark-and-darker/arcane>
- `[cheat-market | adjacent]` GameBreaker WarDogs cheats product listing.  
  <https://gamebreaker.ru/en/game/wardogs>
- `[generic-anticheat | adjacent]` Searchlight Cyber vendor blog indexing hacking forums (XSS/Exploit/BreachForums/Dread).  
  <https://www.slcyber.io/learn/hacking-forums>
- `[hwid-spoof | adjacent]` GitLab topic index listing public projects tagged HWID (spoofers and related tooling).  
  <https://gitlab.com/explore/projects/topics/HWID>
- `[hwid-spoof | adjacent]` GitLab topic index listing general spoofer projects.  
  <https://gitlab.com/explore/projects/topics/spoofer>
- `[hwid-spoof | adjacent]` GitHub discussion spam thread in Metaplex repo advertising 'Sync' Fortnite HWID spoofer vs EAC.  
  <https://github.com/metaplex-foundation/metaplex/discussions/4903>
- `[meta-tool-reference | adjacent]` BuiltWith listing of inbound redirects (mostly .ru domains) pointing to telegra.ph pages.  
  <https://builtwith.com/redirects/TELEGRA.PH>
- `[onion-search | adjacent]` Ahmia onion search engine v3 hidden service address.  
  <http://juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion/>
- `[onion-search | adjacent]` Ahmia's published CSAM hidden service blacklist page.  
  <https://ahmia.fi/blacklist/>
- `[onion-search | adjacent]` Torgate directory entry pointing to the Ahmia Tor search engine.  
  <https://torgate.org/directory/ahmia/>
- `[onion-search | adjacent]` Production .onion search engine: distributed crawler with Postgres FTS and public UI/API.  
  <https://github.com/tulovec96/onionsearch>
- `[onion-search | adjacent]` Canonical megadose OnionSearch repo scraping URLs across ahmia/darksearch/onionland/phobos/tordex/tor66/haystack.  
  <https://github.com/megadose/OnionSearch>
- `[onion-search | adjacent]` Source file core.py for megadose OnionSearch engine scrapers.  
  <https://github.com/megadose/OnionSearch/blob/master/onionsearch/core.py>
- `[onion-search | adjacent]` tldr-pages documentation entry for the onionsearch CLI tool.  
  <https://github.com/tldr-pages/tldr/blob/main/pages/common/onionsearch.md>
- `[onion-search | adjacent]` SecByte cheat sheet documenting Ahmia onion search usage with curl examples.  
  <https://learn.secbyte.org/tools/ahmia>
- `[onion-search | adjacent]` Vaiyo.io 2026 guide to the Ahmia dark-web search engine with onion link.  
  <https://vaiyo.io/search-engines/ahmia-dark-web-search-engine/>
- `[onion-search | adjacent]` DarkWebDecoded guide on how to safely use the Ahmia search engine.  
  <https://darkwebdecoded.com/guides/how-to-use-ahmia-search-engine/>
- `[onion-search | adjacent]` SearchEngines.net intro writeup on Ahmia as a Tor onion search engine.  
  <https://www.searchengines.net/ahmia/>
- `[onion-search | adjacent]` CyberShopCyprus step-by-step blog on using the Torch dark-web search engine.  
  <https://cybershopcyprus.com/blogs/cyber-security/how-to-use-torch-search-engine-a-step-by-step-guide>
- `[onion-search | adjacent]` GeeksforGeeks writeup on OnionSearch tool that scrapes URLs across onion search engines.  
  <https://www.geeksforgeeks.org/onionsearch-scrapes-urls-on-different-onion-search-engines/>
- `[onion-search | adjacent]` Context7 documentation mirror of the megadose/OnionSearch tool.  
  <https://context7.com/megadose/onionsearch>
- `[onion-search | adjacent]` SecByte install/usage cheat sheet for the OnionSearch scraper tool.  
  <https://learn.secbyte.org/tools/onionsearch>
- `[onion-search | adjacent]` Sploitus listing for Darkus, a PoC onion-website searcher tool with Ahmia blacklist check.  
  <https://sploitus.com/exploit?id=KITPLOIT%3ATOOLS-GITHUB-LUCKSI-DARKUS>
- `[tor-navigation | adjacent]` tor.taxi phishing/scam domain list including tor.taxi clone warnings.  
  <https://tor.taxi/avoid>
- `[tor-navigation | adjacent]` AlternativeTo crowd-sourced list of clearnet sites that publish Tor onion mirrors.  
  <https://alternativeto.net/lists/32259/websites-with-onion-available>
- `[tor-navigation | adjacent]` Scribd-hosted dump of .onion links including CryptBB, SuprBay, Ramble and ransomware forums.  
  <https://www.scribd.com/document/892762524/dark-web-link-dump>
- `[tor-navigation | adjacent]` GitHub OSINT cheat-sheet listing OnionSearch, OnionIndex, OnionLand tools.  
  <https://github.com/NotLoBi/NotLoBi>
- `[tor-navigation | adjacent]` Python darkweb .onion indexer repo.  
  <https://github.com/Dev1lroot/OnionSearch>
- `[tor-navigation | adjacent]` Threat-intel cheat-sheet markdown on dark-web tooling including OnionSearch and Tor proxy usage.  
  <https://github.com/sh1katagana1/ThreatIntelCheatSheet/blob/main/Dark%20Web.md>
- `[tor-navigation | adjacent]` Fork of curated list of mainstream sites' onion service addresses.  
  <https://github.com/rampageX/real-world-onion-sites>
- `[tor-navigation | adjacent]` Curated onion list covering GlobaLeaks, OnionShare, Qubes, Tor Project.  
  <https://github.com/Parckwart/onion-sites-that-dont-suck>
- `[tor-navigation | adjacent]` Hackliberty Gitea mirror of real-world-onion-sites curated list.  
  <https://git.hackliberty.org/Git-Mirrors/real-world-onion-sites>
- `[tor-navigation | adjacent]` GitHub pull request on the Onion-Alien/onion-board repo, a Tor onion directory project.  
  <https://github.com/Onion-Alien/onion-board/pull/85>
- `[tor-navigation | adjacent]` Yahoo Tech general how-to article on accessing Tor onion sites.  
  <https://tech.yahoo.com/cybersecurity/articles/access-onion-sites-known-tor-230016292.html>
- `[tor-navigation | adjacent]` HackTheBox blog explaining the Dread dark-web forum as the Reddit of Tor.  
  <https://www.hackthebox.com/blog/dread-forums-dark-web-reddit>
- `[tor-navigation | adjacent]` Deepstrike blog explainer on the Dread Tor forum.  
  <https://deepstrike.io/blog/dread-forum-explained>
- `[tor-navigation | adjacent]` Ecosystem writeup on Dread forum structure, subdreads and onion operation.  
  <https://www.darkwebinsight.com/ecosystem/dread-forum/>
- `[tor-navigation | adjacent]` The Register tag page aggregating Tor-related news coverage.  
  <https://www.theregister.com/Tag/Tor/>
- `[tor-navigation | adjacent]` Cyble threat-intel roundup listing dark-web search engines (Ahmia, Torch, Haystak, etc.).  
  <https://cyble.com/knowledge-hub/top-10-dark-web-search-engines/>
- `[tor-navigation | adjacent]` Darkweb101 guide to Ahmia clearnet-to-onion pivot search engine.  
  <https://darkweb101.com/articles/ahmia-search-engine>
- `[tor-navigation | adjacent]` Tordark guide enumerating onion search engines used for dark-web discovery.  
  <https://tordark.com/guides/dark-web-search-engines>
- `[tor-navigation | adjacent]` Step-by-step how-to for using Ahmia as a clearnet-to-onion pivot.  
  <https://cybershopcyprus.com/blogs/cyber-security/how-to-use-ahmia-a-step-by-step-guide>
- `[tor-navigation | adjacent]` Darkwebdecoded comparative guide on Torch vs Ahmia mechanics and index coverage.  
  <https://darkwebdecoded.com/guides/dark-web-search-engines/>
- `[tor-navigation | adjacent]` Anubizhost 2026 omnibus guide seeding onion-search engine candidates for onion sweeps.  
  <https://anubizhost.com/en/dark-web-search-engines-complete-guide-2026>
- `[tor-navigation | adjacent]` AlternativeTo listing of onion.pet Tor2Web gateway with sibling mirror enumeration.  
  <https://alternativeto.net/software/onion-pet/>
- `[tor-navigation | adjacent]` AlternativeTo listing of onion.dog Tor2Web gateway mirror.  
  <https://alternativeto.net/software/onion-dog>
- `[tor-navigation | adjacent]` AlternativeTo listing of onion.ws Tor2Web gateway, pivot page for related gateways.  
  <https://alternativeto.net/software/tor2web-onion-ws>
- `[tor-navigation | adjacent]` AlternativeTo listing of onion.cab Tor2Web gateway alternatives, useful for enumerating sibling tor2web TLDs.  
  <https://alternativeto.net/software/onion-cab>
- `[tor-navigation | adjacent]` AlternativeTo page 2 of onion.ly Tor2Web gateway alternatives for discovering additional gateway TLDs.  
  <https://alternativeto.net/software/onion-ly/?p=2>
- `[tor-navigation | adjacent]` Wikipedia background article on the Tor2Web gateway concept.  
  <https://en.wikipedia.org/wiki/Tor2web>
- `[tor-navigation | adjacent]` AlternativeTo listing of Tor2Web gateway alternatives for pivoting between gateway TLDs.  
  <https://alternativeto.net/software/tor2web>
- `[tor-navigation | adjacent]` Official XSS.is tweet announcing a Tor hidden service availability.  
  <https://x.com/xss_is/status/1090556147914944512?lang=en>
- `[tor-navigation | adjacent]` Wikipedia article on XSS.is listing a historical v3 onion address (reported defunct).  
  <https://en.wikipedia.org/wiki/XSS.is>
- `[tor-navigation | adjacent]` Wikipedia background reference on the .onion pseudo-TLD.  
  <https://en.wikipedia.org/wiki/.onion>
- `[tor-navigation | adjacent]` AlternativeTo about page for onion.life Tor2Web-style proxy service.  
  <https://alternativeto.net/software/onion-life/about>
- `[cheat-dev-general | off-topic]` BleepingComputer thread on using Cheat Engine to cheat at Flash games.  
  <https://www.bleepingcomputer.com/forums/t/163979/how-to-cheat-at-flash-games/>
- `[legal-case | off-topic]` Breached.company news on the July 2025 arrest of the XSS.is cybercrime forum administrator in Ukraine.  
  <https://breached.company/major-cybercrime-forum-takedown-xss-is-administrator-arrested-in-ukraine/>
- `[legal-case | off-topic]` Heise English-edition coverage of the XSS.is admin arrest and forum seizure.  
  <https://www.heise.de/en/news/Cybercrime-hotspot-XSS-Admin-arrested-forum-confiscated-or-not-10498359.html>
- `[legal-case | off-topic]` DataBreaches.net article on XSS.is forum post-seizure recovery attempts and redirector domains.  
  <https://databreaches.net/2025/07/24/the-day-after-xss-is-forum-was-seized-it-struggles-to-come-back-online-but-is-it-really-them/>
- `[legal-case | off-topic]` SOCRadar blog briefing on the XSS.is takedown including clearnet backup xss.as.  
  <https://socradar.io/blog/xss-is-forum-takedown-everything-to-know/>
- `[legal-case | off-topic]` Wikipedia biography of Silk Road operator Ross Ulbricht.  
  <https://en.wikipedia.org/wiki/Ross_Ulbricht>
- `[misc-off-scope | off-topic]` VN-Zoom EN mirror thread on NVIDIA driver release for THE FINALS/Fortnite.  
  <https://en.vn-z.vn/threads/rtx-500-celebration-continues-nine-dlss-games-and-new-geforce-game-ready-driver-for-%E2%80%98the-finals%E2%80%99.79/>
- `[misc-off-scope | off-topic]` VN-Zoom EN mirror thread on NVIDIA Reflex and RTX 4070 SUPER driver.  
  <https://en.vn-z.vn/threads/nvidia-reflex-surpasses-100-games-a-new-game-ready-driver-for-geforce-rtx-4070-super-and-new-dlss-games.88/>
- `[misc-off-scope | off-topic]` Wikipedia article on the VN-Zoom Vietnamese tech forum.  
  <https://en.wikipedia.org/wiki/VN-Zoom>
- `[misc-off-scope | off-topic]` Onion Reddit mirror of r/EscapefromTarkov server-status complaint thread.  
  <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/r/EscapefromTarkov/comments/rk2tg7/are_the_servers_on_fire_currently/>
- `[misc-off-scope | off-topic]` PUBG forums user profile matching 'subdread' keyword, unrelated noise.  
  <https://forums.pubg.com/profile/250363-subdread/>
- `[misc-off-scope | off-topic]` AskTRP forums.red thread about dating 'dread game', unrelated noise match.  
  <https://www.forums.red/p/AskTRP/157088/dread_game_backfired>
- `[misc-off-scope | off-topic]` Chess.com community thread discussing chess cheating in 2026.  
  <https://www.chess.com/forum/view/community/chess-cheaters-in-2026-myth-or-reality>
- `[misc-off-scope | off-topic]` BleepingComputer forum thread titled 'Enter cheat code', unrelated noise match.  
  <https://www.bleepingcomputer.com/forums/t/613727/enter-cheat-code/>
- `[misc-off-scope | off-topic]` BleepingComputer forum thread about .onion ransomware infection, not cheat-related.  
  <https://www.bleepingcomputer.com/forums/t/646727/onion/>
- `[misc-off-scope | off-topic]` BleepingComputer help thread on Cry128/CryptON .onion ransomware infection.  
  <https://www.bleepingcomputer.com/forums/t/646173/emergency-need-help-about-onion-virus/>
- `[misc-off-scope | off-topic]` BleepingComputer thread on cleaning up .onion-extension ransomware files.  
  <https://www.bleepingcomputer.com/forums/t/646212/how-to-remove-all-onion-files-from-pc/>
- `[misc-off-scope | off-topic]` BleepingComputer thread about the Security Onion distro's admin password, unrelated to cheats.  
  <https://www.bleepingcomputer.com/forums/t/755403/security-onion-administrator-password/>
- `[misc-off-scope | off-topic]` Scribd-hosted dump of console commands.  
  <https://www.scribd.com/document/731811321/commands>
- `[misc-off-scope | off-topic]` Leaked sources of the Russian Solaris darknet marketplace.  
  <https://github.com/crimza/solaris-marketplace>
- `[misc-off-scope | off-topic]` Harvard TagTeam feed-item aggregator page referencing dark web / Telegra.ph abuse coverage.  
  <https://tagteam.harvard.edu/hub_feeds/4277/feed_items/17164677/content>
- `[misc-off-scope | off-topic]` Dexerto article about a DoorDash customer data breach, unrelated to cheat scene.  
  <https://www.dexerto.com/food/doordash-warns-hackers-stole-customer-data-including-delivery-addresses-phone-numbers-3434057/>
- `[misc-off-scope | off-topic]` Wikipedia page on defunct XMR-only darknet market White House Market.  
  <https://en.wikipedia.org/wiki/White_House_Market>
- `[misc-off-scope | off-topic]` Wikipedia page on RAMP, a defunct Russian darknet marketplace.  
  <https://en.wikipedia.org/wiki/Russian_Anonymous_Marketplace>
- `[misc-off-scope | off-topic]` Wikipedia page on defunct darknet market Black Market Reloaded.  
  <https://en.wikipedia.org/wiki/Black_Market_Reloaded>
- `[misc-off-scope | off-topic]` Wikipedia page on defunct Eckmar DarkMarket darknet marketplace.  
  <https://en.wikipedia.org/wiki/DarkMarket>
- `[misc-off-scope | off-topic]` Wikipedia page on defunct Evolution darknet marketplace.  
  <https://en.wikipedia.org/wiki/Evolution_(marketplace>
- `[misc-off-scope | off-topic]` Wikipedia page on The Hub 2014 darknet market review forum.  
  <https://en.wikipedia.org/wiki/The_Hub_(forum>
- `[misc-off-scope | off-topic]` Wikipedia page on unrelated clearnet CheatCodes.com game-codes site.  
  <https://en.wikipedia.org/wiki/CheatCodes.com>
- `[misc-off-scope | off-topic]` Wikipedia article on website spoofing; keyword collision, unrelated to game cheats.  
  <https://en.wikipedia.org/wiki/Website_spoofing>
- `[misc-off-scope | off-topic]` MEXC news article returned as tangential noise for exploit.in/nulled.to queries; not scene-relevant.  
  <https://www.mexc.com/news/142529>
- `[misc-off-scope | off-topic]` ANU LINK mailing-list archive post about Spamhaus Wikileaks mirror malware warning; noise.  
  <https://mailman.anu.edu.au/pipermail/link/2010-December/023072.html>
- `[misc-off-scope | off-topic]` Wikipedia article on Dread Central horror site; keyword-collision noise.  
  <https://en.wikipedia.org/wiki/Dread_Central>
- `[misc-off-scope | off-topic]` Wikipedia article on the Dread tabletop RPG; keyword noise.  
  <https://en.wikipedia.org/wiki/Dread_(role-playing_game>
- `[misc-off-scope | off-topic]` Wikipedia article on Dreadnoughts video game; keyword noise.  
  <https://en.wikipedia.org/wiki/Dreadnoughts_(video_game>
- `[misc-off-scope | off-topic]` Wikipedia article on Dread Delusion video game; keyword noise.  
  <https://en.wikipedia.org/wiki/Dread_Delusion>
- `[misc-off-scope | off-topic]` Wikipedia disambiguation page for 'Dread'; noise.  
  <https://en.wikipedia.org/wiki/Dread>
- `[misc-off-scope | off-topic]` Wikipedia article on Dread Hunger video game; keyword noise.  
  <https://en.wikipedia.org/wiki/Dread_Hunger>
- `[misc-off-scope | off-topic]` Wikipedia article on spoofing as an anti-piracy measure, unrelated to HWID spoofing.  
  <https://en.wikipedia.org/wiki/Spoofing_(anti-piracy_measure>
- `[news-generic | off-topic]` KrebsOnSecurity tag page aggregating coverage of Incognito darknet market.  
  <https://krebsonsecurity.com/tag/incognito-market/>
- `[news-generic | off-topic]` KrebsOnSecurity March 2024 article on Incognito darknet market mass-extorting its users.  
  <https://krebsonsecurity.com/2024/03/incognito-darknet-market-mass-extorts-buyers-sellers/>
- `[news-generic | off-topic]` CSO Online news article about a false claim that KrebsOnSecurity was hacked, tangential to darknet research.  
  <https://csoonline.com/article/2825872/amature-cries-wolf-and-says-krebsonsecurity-was-hacked.html>
- `[news-generic | off-topic]` ARN news rehash of Krebs denying hacking an MS Exchange server, unrelated to cheats.  
  <https://arnnet.com.au/article/687240/krebs-no-did-hack-your-ms-exchange-server>
- `[news-generic | off-topic]` Wikipedia article on Darknetlive, a darknet market news site sold to Incognito admin in 2024.  
  <https://en.wikipedia.org/wiki/Darknetlive>
- `[news-generic | off-topic]` Wikipedia article on the KrebsOnSecurity cybersecurity news publication.  
  <https://en.wikipedia.org/wiki/KrebsonSecurity>
- `[news-generic | off-topic]` Wikipedia biography of journalist Brian Krebs.  
  <https://en.wikipedia.org/wiki/Brian_Krebs>
- `[news-generic | off-topic]` Wikipedia article on the BleepingComputer cybersecurity news publication.  
  <https://en.wikipedia.org/wiki/Bleeping_Computer>
- `[telemetry-analysis | off-topic]` Jan 2026 research scraping 6M Telegraph posts documenting malware/scam/leak dumps on telegra.ph.  
  <https://blog.fa.nta.sy/posts/2026-01-01-telegraph-malware-scams-leaked-gov-docs/>
- `[tor-navigation | off-topic]` tor.taxi PGP-signed onion address listing for the Tor2Door darknet market.  
  <https://tor.taxi/tor2door>
- `[tor-navigation | off-topic]` tor.taxi PGP-signed onion addresses for Dark Matter darknet market.  
  <https://tor.taxi/darkmatter>
- `[tor-navigation | off-topic]` tor.taxi PGP-signed onion addresses for DrugHub darknet market.  
  <https://tor.taxi/drughub>
- `[tor-navigation | off-topic]` tor.taxi chronological journal of darknet market events.  
  <https://tor.taxi/journal>
- `[tor-navigation | off-topic]` onion.live directory listing for Breaking Bad synthesis/chemist forum with PGP-signed mirrors.  
  <https://onion.live/site/breaking-bad-forum>
- `[tor-navigation | off-topic]` Nitter mirror of DarkDotFail Twitter account's media tab, darknet market navigation.  
  <https://nitter.dark.fail/DarkDotFail/media>
- `[tor-navigation | off-topic]` Nitter mirror of a 2020 DarkDotFail tweet about notable darknet markets tour.  
  <https://nitter.dark.fail/DarkDotFail/status/1299443832228995073>
- `[tor-navigation | off-topic]` Tor2web.io gateway landing page with notice about Tor Project discouraging tor2web use.  
  <https://tor2web.io/>
- `[tor-navigation | off-topic]` Wikipedia article on Dread, a Reddit-style darknet forum.  
  <https://en.wikipedia.org/wiki/Dread_(forum>
- `[tor-navigation | off-topic]` Onion-mirror Reddit user overview page for Changeling_Wil.  
  <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/u/Changeling_Wil>
- `[tor-navigation | off-topic]` Clearnet mirror landing for Dread darknet forum.  
  <https://dreadforum.io/>
- `[tor-navigation | off-topic]` Clearnet mirror landing for Dread darknet forum.  
  <https://forumdread.net/>
- `[tor-navigation | off-topic]` Monero.town Lemmy post referencing a real-world onion sites list.  
  <https://monero.town/post/411626>
- `[tor-navigation | off-topic]` Wikipedia page describing Facebook's v3 onion service address.  
  <https://en.wikipedia.org/wiki/Facebook_onion_address>
- `[tor-navigation | off-topic]` Wikipedia article on TorChat, a defunct Tor hidden-service instant messenger.  
  <https://en.wikipedia.org/wiki/TorChat>
- `[tor-navigation | off-topic]` Wikipedia article on OnionShare Tor-based file sharing tool.  
  <https://en.wikipedia.org/wiki/OnionShare>
- `[tor-navigation | off-topic]` Wikipedia article on the defunct Tor Carding Forum run by Verto, with v2 deanonymization history.  
  <https://en.wikipedia.org/wiki/Tor_Carding_Forum>

### Chinese (Simplified)  _(n=526)_

- `[ace-tencent-reverse | high]` CSDN reverse-engineering analysis of a market cheat driver covering SSDT hook, CR0, VMX, ACEP, OLLVM.  
  <https://blog.csdn.net/2601_95439106/article/details/160145492>
- `[ace-tencent-reverse | high]` CSDN analysis of ACE-BASE.sys kernel driver persistence mechanism after anti-cheat shutdown.  
  <https://blog.csdn.net/weixin_29322855/article/details/162048498>
- `[ace-tencent-reverse | high]` CSDN deep-dive on Tencent ACE anti-cheat kernel driver and ML behavior detection.  
  <https://blog.csdn.net/Jailman/article/details/151363018>
- `[anti-vm | high]` ijingyi thread on VMware de-virtualization to bypass ACE/NP/EAC VM detection.  
  <https://bbs.ijingyi.com/thread-14847633-1-4.html>
- `[anti-vm | high]` Tencent Cloud dev article on anti-cheat VMM detection using MSR writes, DB exceptions and XSETBV in BE and EAC.  
  <https://cloud.tencent.com/developer/article/1768958>
- `[battleye-reverse | high]` Pediy help thread discussing BattlEye RW blocks, driver load detection, and a callback-unhook plan.  
  <https://bbs.pediy.com/thread-177555-5.htm>
- `[battleye-reverse | high]` Pediy kernel DLL-load intercept writeup referencing BattlEye's STATUS_INSUFFICIENT_RESOURCES trick.  
  <https://bbs.pediy.com/thread-274598.htm>
- `[battleye-reverse | high]` ijingyi thread on BattlEye bypass via csrss.exe handle cloning with ID-collision detection caveat.  
  <https://bbs.ijingyi.com/thread-14799843-1-1.html>
- `[battleye-reverse | high]` CSDN writeup on BlindEye hooking ExAllocatePoolWithTag to bypass BattlEye kernel memory scans.  
  <https://blog.csdn.net/gitblog_00030/article/details/139285148>
- `[battleye-reverse | high]` Anquanke translated BattlEye analysis covering BEService/BEDaisy/BEClient internals and shellcode window enumeration.  
  <https://www.anquanke.com/post/id/279625>
- `[battleye-reverse | high]` Anquanke translated post on BattlEye shellcode updates including Chod's/Satan5 blacklist and xera.ph checks.  
  <https://www.anquanke.com/post/id/281804>
- `[battleye-reverse | high]` Wangan deep BattlEye kernel driver RE: BEDaisy, PCI tree walk for DMA cards, VMProtect unpacking.  
  <https://www.wangan.com/p/7fy78y55a88d6632>
- `[byovd-kernel | high]` CSDN tutorial for a Battleye-VAC-EAC kernel-bypass C/C++ project.  
  <https://blog.csdn.net/weixin_34221654/article/details/162318741>
- `[byovd-kernel | high]` CSDN recommendation writeup for a BE/VAC/EAC kernel-bypass project.  
  <https://blog.csdn.net/gitblog_00661/article/details/143941614>
- `[byovd-kernel | high]` CSDN blog on bypassing game anti-cheat engines via signed-driver vulnerabilities (ASUS/ATI/Avast mslo64.sys IOCTLs).  
  <https://blog.csdn.net/zhouguangcai8/article/details/28278091>
- `[dma-hardware | high]` Kanxue proposal using two-host DMA debugger writing INT3 via DMA with host-B exception driver relaying registers.  
  <https://bbs.kanxue.com/thread-288855-1.htm>
- `[dma-hardware | high]` Kanxue 2026 overview of DMA cheating industrialization and countermeasures.  
  <https://bbs.kanxue.com/thread-293049.htm>
- `[dma-hardware | high]` Zhihu article deep-diving DMA hardware cheat principles, dual-PC+FPGA architecture, and detection via hw blacklist/mapping-block at 99.6% @ 2ms.  
  <https://zhuanlan.zhihu.com/p/2020588019992805466>
- `[dma-hardware | high]` FreeBuf Wuheng Lab writeup: GeekCon2023 BitLocker break with pcileech FPGA background and PCIe DMA cheat context.  
  <https://www.freebuf.com/vuls/335053.html>
- `[dma-hardware | high]` NetEase Yidun vendor article on 3-layer DMA hardware cheat detection (physical/kernel/behavior).  
  <https://dun.163.com/news/p/b8a19b50b6bc422fbc2834f2281ea2fd>
- `[eac-reverse | high]` Zhihu article on VRChat EAC reversing / DMA cheat context.  
  <https://zhuanlan.zhihu.com/p/2084320872245076268>
- `[eac-reverse | high]` Zhihu article on VRChat / EAC DMA-based cheat approach.  
  <https://zhuanlan.zhihu.com/p/2106073795492631992>
- `[eac-reverse | high]` Kanxue conjecture on bypassing EAC CR3 protection via #GP hijack on SwapContext DirectoryTableBase.  
  <https://bbs.kanxue.com/thread-278437-1.htm>
- `[eac-reverse | high]` Kanxue thread proposing a universal EAC fake-CR3 protection bypass via #GP hijack on SwapContext DirectoryTableBase.  
  <https://bbs.kanxue.com/thread-269253-1.htm>
- `[eac-reverse | high]` Kanxue help thread on solving EAC's fake-CR3 defeating DMA reads in Rust with PFN-DB real-CR3 recovery.  
  <https://bbs.kanxue.com/thread-283502.htm>
- `[eac-reverse | high]` Kanxue help thread on EAC fake-CR3 defeating DMA reads in Rust, with PFN-DB real-CR3 recovery suggestion.  
  <https://bbs.kanxue.com/thread-280112.htm>
- `[eac-reverse | high]` 52pojie Chinese thread on a modified Cheat Engine 7.4 (mbtat-engine) to bypass BE/EAC, derived from a UC post.  
  <https://www.52pojie.cn/thread-1187381-1-1.html>
- `[eac-reverse | high]` 52pojie Chinese thread on using Windows Kernel Explorer (WEK) to suspend EAC threads and strip callbacks so CE can attach.  
  <https://www.52pojie.cn/thread-1337471-1-1.html>
- `[eac-reverse | high]` 52pojie Chinese thread patching HANDLE_TABLE GrantedAccess to 0x1FFFFF to bypass BE/EAC/TP/NP ObRegisterCallbacks restrictions.  
  <https://www.52pojie.cn/thread-1913623-1-1.html>
- `[eac-reverse | high]` Zhihu Q&A on Epic suing cheat devs and Kamu/EAC acquisition for Fortnite anti-cheat.  
  <https://www.zhihu.com/question/2043005665489286393>
- `[eac-reverse | high]` CSDN blog on building a DIY EAC anti-debug bypass debugger using ETW hook, ObRegisterCallbacks and syscall hooks.  
  <https://blog.csdn.net/gitblog_00022/article/details/139645624>
- `[eac-reverse | high]` CSDN white-hat wiki intro to EAC kernel anti-cheat architecture and its driver requirement.  
  <https://blog.csdn.net/gitblog_00428/article/details/141547409>
- `[eac-reverse | high]` CSDN mirror of the InfinityHook + ObRegisterCallbacks debugger bypass against EAC.  
  <https://blog.csdn.net/gitblog_00023/article/details/143970135>
- `[eac-reverse | high]` Tencent Cloud dev article on EAC.sys sloppy mapping — section hijack plus APC shellcode delivery to inject unsigned code into a protected process.  
  <https://cloud.tencent.com/developer/article/1756196>
- `[eac-reverse | high]` Baidu Tieba Squad writeup on EAC ban mechanics covering real-time monitoring, delayed bans and global cheater DB correlation.  
  <https://tieba.baidu.com/p/6713771199>
- `[eac-reverse | high]` Baidu Tieba Squad EAC troubleshooting compilation thread.  
  <https://tieba.baidu.com/p/6834241269>
- `[eac-reverse | high]` Baidu Tieba EAC bar thread about the difficulty of precisely detecting cheat tracking/trajectory.  
  <https://tieba.baidu.com/p/5580251874>
- `[eac-reverse | high]` Baidu Tieba RUST ban/error list including EAC-related issues and workarounds.  
  <https://tieba.baidu.com/p/10308770006>
- `[eac-reverse | high]` Baidu Tieba Dark and Darker AC error 26-14 fix via registry key deletion and whitelist bypass.  
  <https://tieba.baidu.com/p/9438290905>
- `[eac-reverse | high]` AV-URL mirror of a C++ Cheat-Engine driver bypass of EAC demo by TM温柔贤惠.  
  <https://www.bilibili.com/video/BV1TuVLzzErE/>
- `[eac-reverse | high]` Sohu news on BattlEye and EAC officially supporting Steam Deck via Linux/Proton.  
  <https://m.sohu.com/a/1083979534_121814834>
- `[eac-reverse | high]` Sohu news that Rocket League will adopt EAC anti-cheat in April 2026.  
  <https://www.sohu.com/a/1083982393_122348420>
- `[eac-reverse | high]` Sohu news on Helldivers 2 switching from GameGuard to EAC anti-cheat.  
  <https://www.sohu.com/a/935602489_121827486>
- `[eac-reverse | high]` NetEase news on troubleshooting EAC driver verification failures and bans in Apex on Win11 24H2.  
  <https://www.163.com/dy/article/JPKS8R460511B8LM.html>
- `[fortnite-direct | high]` 52pojie 2018 thread on a historical Fortnite driver / kernel memory approach.  
  <https://www.52pojie.cn/thread-744482-1-1.html>
- `[fortnite-direct | high]` Kaiyuanbang CN GitHub star tracker page for a 2026 Fortnite external cheat repo.  
  <https://kaiyuanbang.cn/zh-cn/repo/fencehelmsmandock-fortnite-external-2026.html>
- `[fortnite-direct | high]` CheatGarden Chinese-language Fortnite cheat product listings.  
  <https://cheatgarden.com/zh/fortnite-cheats>
- `[fortnite-direct | high]` Zhihu blog covering FNCS Asian champion Sekosama DQ for teaming cheat with $15k prize revoked.  
  <https://zhuanlan.zhihu.com/p/2020072504723517711>
- `[fortnite-direct | high]` Zhihu Q&A about Jarvis's perma-ban by Epic for aimbot usage in self-made Fortnite videos.  
  <https://www.zhihu.com/question/402056906>
- `[fortnite-direct | high]` Baidu Tieba Fortnite LEGO mode AFK XP farming method discussing gray-area automation vs anti-cheat.  
  <https://tieba.baidu.com/p/8958478518>
- `[fortnite-direct | high]` Baidu Tieba Fortnite thread on Tencent ACE anti-cheat (ACE-BASE.sys) conflict mentioning AC bypass cheats.  
  <https://tieba.baidu.com/p/9145683581>
- `[fortnite-direct | high]` Baidu Tieba Fortnite player discussion about cheater prevalence and anti-cheat effectiveness.  
  <https://tieba.baidu.com/p/8882553280>
- `[fortnite-direct | high]` Baidu Tieba Fortnite ban mechanics writeup covering ~35 CNY/wk cheats, 1-2mo delayed bans and BE/ACE cross-game guilt.  
  <https://tieba.baidu.com/p/8721860915>
- `[fortnite-direct | high]` Baidu Tieba Fortnite 10-year ban appeal thread mentioning wallhack, aimbot and headlock cheat types.  
  <https://tieba.baidu.com/p/7405432020>
- `[fortnite-direct | high]` Baidu Tieba Fortnite LEGO mode AFK farm technique.  
  <https://tieba.baidu.com/p/9004752103>
- `[fortnite-direct | high]` Baidu Tieba Fortnite fast AFK XP farming thread.  
  <https://tieba.baidu.com/p/8246352362>
- `[fortnite-direct | high]` Baidu Tieba Fortnite thread on manual EAC reinstall via EasyAntiCheat_EOS_Setup.exe install prod fn.  
  <https://tieba.baidu.com/p/8470557030>
- `[fortnite-direct | high]` Baidu Tieba Fortnite bar announcement that Fortnite OG (Chapter 1) returns next month.  
  <https://tieba.baidu.com/p/8416179820>
- `[fortnite-direct | high]` Baidu Tieba Fortnite bar backend-connect/firewall whitelist troubleshooting for the 'cannot connect to backend' error.  
  <https://tieba.baidu.com/p/10479784011>
- `[fortnite-direct | high]` Bilibili video sharing daily Fortnite cheats (aimbot/wallhack) with cheater IDs.  
  <https://www.bilibili.com/video/BV1KW411z7GQ/>
- `[fortnite-direct | high]` Bilibili 2018 clip of Fortnite CN-server unlimited-respawn cheat gameplay from first-person view.  
  <https://www.bilibili.com/video/BV1Kjtae8Ebq/>
- `[fortnite-direct | high]` Bilibili article commenting on Fortnite 'official cheats' such as Doctor Doom ability from 2024.  
  <https://www.bilibili.com/read/cv530013/>
- `[fortnite-direct | high]` Bilibili article on Fortnite CN-server approval, cheat handling and international popularity.  
  <https://www.bilibili.com/video/BV1oW411u7nw/>
- `[fortnite-direct | high]` Bilibili 2018 video infiltrating Fortnite cheater groups with reporting call-out.  
  <https://www.bilibili.com/video/BV1hr4y117vw/>
- `[fortnite-direct | high]` Bilibili Fortnite cheater exposure clip where a player gets killed twice by same cheater.  
  <https://www.bilibili.com/video/BV1qE411D7mu/>
- `[fortnite-direct | high]` Bilibili video on Fortnite 'physical cheat' using bad GPU rendering to see through objects.  
  <https://www.bilibili.com/video/BV1Gr4y1F7x6>
- `[fortnite-direct | high]` Bilibili opus comparing Fortnite and PUBG cheat environments.  
  <https://www.bilibili.com/opus/51122231221800412>
- `[fortnite-direct | high]` Bilibili video exposing aimbot/wallhack gameplay in Fortnite (堡垒之夜).  
  <https://www.bilibili.com/video/BV1cr4y1W7YD/>
- `[fortnite-direct | high]` Sohu news about Fortnite Linux testing with Steam Deck users excluded.  
  <https://www.sohu.com/a/1088033457_122598898>
- `[fortnite-direct | high]` NetEase news on Epic announcing Fortnite Linux support with EAC rebuilt using eBPF and Secure Boot.  
  <https://m.163.com/dy/article/D0L4H1J70526MV4D.html>
- `[fortnite-direct | high]` NetEase news on Fortnite Linux rollout requiring Secure Boot and TPM 2.0.  
  <https://www.163.com/dy/article/KEBKFNMB0526PKTM.html>
- `[fortnite-direct | high]` NetEase news on Epic permanently banning a Fortnite cheater and donating prize money to charity.  
  <https://www.163.com/dy/article/JUQOD4850552VAG6.html>
- `[fortnite-direct | high]` 17173 news piece on Epic announcing Fortnite Linux support with EAC v2 tested on Fedora/Ubuntu/Bazzite/CachyOS.  
  <https://news.17173.com/content/12032026/133116746.shtml>
- `[generic-anticheat | high]` Sohu news on Apex Legends dropping EAC for EA Javelin Anticheat with 26.7M cheat attempts blocked.  
  <https://www.sohu.com/a/1109608166_122004016>
- `[hwid-spoof | high]` ijingyi bounty question — hardware ban by EAC, requesting HWID-spoof help across NIC/mobo/HDD/GPU.  
  <https://bbs.ijingyi.com/thread-14876165-1-1.html>
- `[hwid-spoof | high]` CSDN blog deep-dive on EASY-HWID-SPOOFER kernel-level disk/SMBIOS/NIC/GPU HWID spoofer.  
  <https://blog.csdn.net/gitblog_00295/article/details/159792028>
- `[hwid-spoof | high]` CSDN blog revealing a kernel-mode HWID spoofer using disk/SMBIOS modification plus socket IPC.  
  <https://blog.csdn.net/gitblog_01070/article/details/161363954>
- `[hwid-spoof | high]` CSDN guide to a Windows hardware-info modification tool using dispatch and physmem methods.  
  <https://blog.csdn.net/gitblog_00540/article/details/162007840>
- `[hwid-spoof | high]` CSDN usage guide for EASY-HWID-SPOOFER hardware fingerprint masking.  
  <https://blog.csdn.net/gitblog_00889/article/details/155220467>
- `[hwid-spoof | high]` CSDN ultimate guide to EASY-HWID-SPOOFER covering GUI and driver layer.  
  <https://blog.csdn.net/gitblog_00601/article/details/160081840>
- `[hwid-spoof | high]` CSDN deep-dive on EASY-HWID-SPOOFER open-source project use cases and architecture.  
  <https://blog.csdn.net/gitblog_01141/article/details/159945367>
- `[kdmapper | high]` ijingyi kdmapper + Intel iqvw64e.sys vulnerable-driver stealth mapping with trace clearing.  
  <https://bbs.ijingyi.com/thread-14855005-1-1.html>
- `[kdmapper | high]` CSDN KDMapper tutorial using Intel iqvw64e.sys to manually map unsigned drivers.  
  <https://blog.csdn.net/gitblog_00809/article/details/160019874>
- `[kdmapper | high]` CSDN KDMapper comprehensive guide covering MmUnloadedDrivers cleanup.  
  <https://blog.csdn.net/SHELLCODE_8BIT/article/details/120474871>
- `[kdmapper | high]` CSDN KDMapper guide with Win10 1607 through Win11 26100 support and PiDDBCacheTable cleanup.  
  <https://blog.csdn.net/weixin_30431445/article/details/166480493>
- `[kdmapper | high]` CSDN KDMapper practical guide covering PE parse, relocations, imports and entry call.  
  <https://blog.csdn.net/2302_79730293/article/details/142495282>
- `[ue4-ue5-reversing | high]` Kanxue top-ranked 2026 tutorial on UE5 DX12 Present vtable hook with ImGui overlay demonstration.  
  <https://bbs.kanxue.com/thread-289663-1.htm>
- `[vanguard-reverse | high]` CSDN Valorant Vanguard ban-risk guide covering input sequences, module hashes and driver signatures.  
  <https://blog.csdn.net/weixin_27199085/article/details/166393705>
- `[vanguard-reverse | high]` CSDN Vanguard anti-cheat deep-dive on vgk.sys DriverEntry and \Device\vgk_PLZNOHACK IOCTL.  
  <https://blog.csdn.net/gitblog_00314/article/details/157377589>
- `[vanguard-reverse | high]` CSDN Valorant account-safety guide on Vanguard boot-load, unsigned driver flag and macro ban risk.  
  <https://blog.csdn.net/weixin_28568819/article/details/165919446>
- `[vanguard-reverse | high]` CSDN post on Valorant error 9003 Vanguard startup chain, Secure Boot and TPM 2.0 troubleshooting.  
  <https://blog.csdn.net/weixin_31188927/article/details/165651712>
- `[vanguard-reverse | high]` CSDN Valorant 9003 Windows 11 Secure Boot and Vanguard troubleshooting writeup.  
  <https://blog.csdn.net/weixin_30402231/article/details/166053972>
- `[ace-tencent-reverse | medium]` Kanxue analysis of Tencent ACE Android device-ban mechanism via Widevine deviceUniqueId HWID.  
  <https://bbs.kanxue.com/thread-292813.htm>
- `[ace-tencent-reverse | medium]` Kanxue article thread asking whether Tencent ACE is the strongest anti-cheat, with VT-driver bypass advice.  
  <https://bbs.kanxue.com/article-19044.htm>
- `[ace-tencent-reverse | medium]` Kanxue original post on ring3 bypass of trimmed Tencent ACE anti-cheat in an MW-like PC game.  
  <https://bbs.kanxue.com/thread-290786.htm>
- `[ace-tencent-reverse | medium]` Kanxue article thread on bypassing Tencent ACE anti-cheat (MW-like) with handle/file tricks detected.  
  <https://bbs.kanxue.com/article-19188.htm>
- `[ace-tencent-reverse | medium]` Kanxue 2026 Tencent Game Security CTF PC preliminary writeup disabling ACE using a leaked signed driver.  
  <https://bbs.kanxue.com/thread-289853.htm>
- `[ace-tencent-reverse | medium]` Kanxue 2025 Tencent Game Security finals writeup covering the 0x414345 'ACE' magic and driver intercept.  
  <https://bbs.kanxue.com/thread-289769-1.htm>
- `[ace-tencent-reverse | medium]` 52pojie Chinese writeup of 2026 Tencent game-security PC qualifier covering IRP, ShadowGate, and XOR 0x4B.  
  <https://www.52pojie.cn/thread-2023981-1-1.html>
- `[ace-tencent-reverse | medium]` 52pojie Chinese writeup of 2024 Tencent qualifier - shellcode traversal, CR0 WP, XSafe2.sys/XHack.dll.  
  <https://www.52pojie.cn/thread-533179-1-1.html>
- `[ace-tencent-reverse | medium]` 52pojie Chinese writeup of 2025 Tencent PC qualifier covering ACEFirstRound.exe R3 to ACEDriver.sys R0 message callbacks.  
  <https://www.52pojie.cn/thread-1171599-1-1.html>
- `[ace-tencent-reverse | medium]` 52pojie Chinese writeup of 2025 Tencent finals - VMP packing, BSOD hook, KdDisableDebugger, dual-machine debug.  
  <https://www.52pojie.cn/thread-1130850-1-1.html>
- `[ace-tencent-reverse | medium]` 52pojie analysis of Tencent ACE error 13-131223-7 with workaround.  
  <https://www.52pojie.cn/thread-2020132-1-1.html>
- `[ace-tencent-reverse | medium]` 52pojie archiver view of a batch script auto-killing Tencent ACE disk-scan every 30 seconds.  
  <https://52pojie.cn/archiver/tid-657224.html>
- `[ace-tencent-reverse | medium]` 52pojie writeup of 2025 Tencent game-security qualifier — ACEFirstRound.exe RE, base58, TEA key 'ACE6'.  
  <https://www.52pojie.cn/thread-1921629-1-1.html>
- `[ace-tencent-reverse | medium]` ijingyi 'fighting ACE day 3' thread — VT, R0, injection/callback traps against Tencent ACE.  
  <https://bbs.ijingyi.com/thread-14699199-1-1.html>
- `[ace-tencent-reverse | medium]` Zhihu blog on Tencent's pre-boot anti-cheat mode catching DMA cheat configurations before game start.  
  <https://zhuanlan.zhihu.com/p/2041519435278800009>
- `[ace-tencent-reverse | medium]` Zhihu blog on limiting Tencent SGuard64.exe disk scan rate to reduce SSD wear.  
  <https://zhuanlan.zhihu.com/p/2100989600634352874>
- `[ace-tencent-reverse | medium]` Zhihu RE walkthrough of Tencent ACE architecture: libtersafe.so, device fingerprint, Frida detection and tersafe/TssSDK strings.  
  <https://zhuanlan.zhihu.com/p/1918633588649342183>
- `[ace-tencent-reverse | medium]` Zhihu blog on Tencent ACE at GDC 2025 showcasing AI-driven anti-cheat and cognitive intervention framework.  
  <https://zhuanlan.zhihu.com/p/659873746>
- `[ace-tencent-reverse | medium]` Zhihu blog on Tencent ACE + Qualcomm Snapdragon X partnership for PC game security.  
  <https://zhuanlan.zhihu.com/p/1960387114236621499>
- `[ace-tencent-reverse | medium]` Zhihu blog on ACE 3.0 2000-machine test reporting 98.7% recognition with 12-24h gap on AI cheats.  
  <https://zhuanlan.zhihu.com/p/626065235>
- `[ace-tencent-reverse | medium]` Anquanke comparison of 10 game anti-cheat systems (NetEase Yidun, Tencent ACE, Vanguard, Xigncode3) against DMA cheats.  
  <https://www.anquanke.com/post/id/230168>
- `[ace-tencent-reverse | medium]` Baidu Tieba thread on bypassing Tencent forced pre-launch anti-cheat via Huorong (火绒) startup interception.  
  <https://tieba.baidu.com/p/8029032291>
- `[ace-tencent-reverse | medium]` Bilibili video on kernel CE bypassing Tencent anti-cheat suite, hiding processes with DBVM debugger.  
  <https://www.bilibili.com/video/BV1henFzQEFb/>
- `[ace-tencent-reverse | medium]` 17173 news on Tencent Delta Force CPU virtualization anti-cheat going live on AMD, 866k DMA bans.  
  <https://news.17173.com/content/07312025/130301959.shtml>
- `[ace-tencent-reverse | medium]` 17173 news on Delta Force cheaters injecting into ACE-whitelisted Tencent PC Manager process.  
  <https://news.17173.com/content/05302026/181010682.shtml>
- `[ace-tencent-reverse | medium]` 17173 news on Delta Force cracking down on ini-file visual-advantage edits with up to 10-year bans.  
  <https://news.17173.com/content/08132025/093308389.shtml>
- `[ace-tencent-reverse | medium]` 17173 Chinese news article about Delta Force cheats abusing ACE-whitelisted Tencent PC Manager for injection.  
  <https://news.17173.com/content/09282024/010003848.shtml>
- `[anti-debug | medium]` 125.la thread on free iDbg VT-based debugger that hides process/window and bypasses Legend ESP driver protection.  
  <https://bbs.125.la/thread-13823263-1-1.html?goto=lastpost>
- `[anti-debug | medium]` Anquanke Windows anti-debug tutorial on filtering OpenProcess via ObRegisterCallbacks, a common anti-cheat primitive.  
  <https://www.anquanke.com/post/id/203237>
- `[anti-debug | medium]` Wangan blog exploring Windows debug internals and anti-attach primitives relevant to anti-cheat.  
  <https://www.wangan.com/p/7fygfg8fd734eea1>
- `[anti-vm | medium]` 52pojie Chinese thread sharing a 2026 de-virtualized VM bundle (CPU-V, security center removal, vmcheck defeat).  
  <https://www.52pojie.cn/thread-411742-1-1.html>
- `[anti-vm | medium]` 52pojie Chinese thread on NOP-patching conditional jump and disabling HGFS/restrict_backdoor in vmx to defeat game VM detection.  
  <https://www.52pojie.cn/thread-2107176-1-1.html>
- `[anti-vm | medium]` 52pojie Chinese thread on bypassing VM detection in an encrypted video player (2nd-power player).  
  <https://www.52pojie.cn/thread-639989-1-1.html>
- `[anti-vm | medium]` 52pojie thread on hardware-izing a VM (registry artifacts, in-instruction NOP patches) to defeat VM detection.  
  <https://www.52pojie.cn/thread-668363-1-1.html>
- `[anti-vm | medium]` Tencent Cloud dev wiki tag page on RDTSC timing attacks referencing EAC TSC emulation bypass.  
  <https://cloud.tencent.com/developer/information/RDTSC>
- `[battleye-reverse | medium]` CSDN NoEye simple BattlEye anti-rootkit bypass project (Visual Studio) writeup.  
  <https://blog.csdn.net/weixin_43796670/article/details/129411064>
- `[battleye-reverse | medium]` CSDN post on BattlEye service install error 4,10000000 from a reverse-engineering perspective.  
  <https://blog.csdn.net/2503_90751938/article/details/154952230>
- `[battleye-reverse | medium]` Anquanke June 21 daily security digest linking to secret.club 2020/06 BattlEye packet encryption breakdown.  
  <https://www.anquanke.com/week/id/230255>
- `[battleye-reverse | medium]` FreeBuf Chinese security-news daily digest referencing BattlEye packet-encryption breakdown and related anti-cheat items.  
  <https://www.freebuf.com/articles/game/279760.html>
- `[battleye-reverse | medium]` Baidu Tieba R6 bar teardown of BattlEye components (BEService/BEDaisy/BEClient/BEServer), shellcode, and EV signing barrier.  
  <https://tieba.baidu.com/p/6942549018>
- `[battleye-reverse | medium]` Baidu Tieba Pentest bar BattlEye reverse-engineering/dump writeup covering memory enumeration detection vectors.  
  <https://tieba.baidu.com/p/7997977411>
- `[battleye-reverse | medium]` Bilibili tutorial troubleshooting BattlEye init/test-signing/HVCI popup issues for PUBG/R6/Tarkov/GTA.  
  <https://www.bilibili.com/video/BV1adCVBeE5M/>
- `[battleye-reverse | medium]` Bilibili tutorial solving Ark BattlEye anti-cheat update issues.  
  <https://www.bilibili.com/video/BV1Bx4y147WH/>
- `[battleye-reverse | medium]` Editorial on Rainbow Six Siege adopting BattlEye in the 2016 Skull Rain season.  
  <https://www.bilibili.com/read/cv34504549/>
- `[battleye-reverse | medium]` Bilibili opus on PUBG SDK dump and cheat injecting into Explorer/YY/Thunder for BattlEye whitelist.  
  <https://www.bilibili.com/opus/1055150727357268007>
- `[battleye-reverse | medium]` Gamersky news on GTA Online adding PUBG-style BattlEye anti-cheat, free cheat vendors shutting down.  
  <https://www.gamersky.com/news/202409/1817736.shtml>
- `[byovd-kernel | medium]` Bilibili video tutorial on driver/CE bypass of ACE/BE/EAC/NP anti-cheats (Chinese).  
  <https://www.bilibili.com/video/BV1eQSHYHEDu/>
- `[byovd-kernel | medium]` Bilibili tutorial video on kernel driver anti-cheat bypass (Chinese).  
  <https://www.bilibili.com/video/BV1S2421M7i1/>
- `[byovd-kernel | medium]` Bilibili video on CE/driver bypass of ACE/BE/EAC anti-cheat (Chinese).  
  <https://www.bilibili.com/video/BV1JebTz5E1q/>
- `[byovd-kernel | medium]` Bilibili tutorial on driver bypass of anti-cheat systems (Chinese).  
  <https://www.bilibili.com/video/BV1YL411C79u/>
- `[byovd-kernel | medium]` Kanxue thread covering anti-cheat kernel driver reversing.  
  <https://bbs.kanxue.com/thread-290076.htm>
- `[byovd-kernel | medium]` Kanxue thread on anti-cheat kernel driver reverse engineering.  
  <https://bbs.kanxue.com/thread-286409.htm>
- `[byovd-kernel | medium]` Kanxue Chinese thread discussing anti-cheat kernel driver / VT-EPT techniques.  
  <https://bbs.kanxue.com/thread-289095.htm>
- `[byovd-kernel | medium]` CSDN blog post on OllyDbg / Cheat Engine bypass driver techniques.  
  <https://blog.csdn.net/xaiobai123/article/details/144327760>
- `[byovd-kernel | medium]` CSDN blog tutorial on OllyDbg / Cheat Engine anti-detection driver work.  
  <https://blog.csdn.net/w_g3366/article/details/95938668>
- `[byovd-kernel | medium]` CSDN blog post discussing CE bypass driver techniques.  
  <https://blog.csdn.net/mozibai666/article/details/120231435>
- `[byovd-kernel | medium]` CSDN blog post on OllyDbg / CE bypass driver tutorials.  
  <https://blog.csdn.net/qq_39425846/article/details/85112169>
- `[byovd-kernel | medium]` CSDN BBS thread covering OllyDbg / CE bypass driver tutorials.  
  <https://bbs.csdn.net/weixin_26642481/article/details/100216113>
- `[byovd-kernel | medium]` Kanxue thread on Android ARM64 kernel stealth hooking using hardware breakpoints and UXN page-fault for anti-cheat evasion.  
  <https://bbs.kanxue.com/thread-269402-1.htm>
- `[byovd-kernel | medium]` Pediy discussion on kernel object hijacking and driver hiding with Win10 BSOD caveats.  
  <https://bbs.pediy.com/thread-212683.htm>
- `[byovd-kernel | medium]` Kanxue anti-rootkit discussion on kdmapper clearing PiDDBCacheTable, MmUnloadedDrivers and g_KernelHashBucketList.  
  <https://bbs.kanxue.com/thread-290922.htm>
- `[byovd-kernel | medium]` Kanxue original post on detecting 'traceless' manually mapped drivers via dual-layer map, PiDDBCache and ExpAddTagForBigPages.  
  <https://bbs.kanxue.com/thread-291859-1.htm>
- `[byovd-kernel | medium]` Kanxue full walkthrough of NPT/EPT-based stealth hook using AMD nested paging.  
  <https://bbs.kanxue.com/thread-290776.htm>
- `[byovd-kernel | medium]` Kanxue PatchGuard-resistant driver disguise using DriverSection, PsLoadedModuleList and IAT fix.  
  <https://bbs.kanxue.com/thread-291534.htm>
- `[byovd-kernel | medium]` 52pojie Chinese thread on PatchGuard-resistant driver disguise via DriverSection, PsLoadedModuleList, and IAT fixups.  
  <https://www.52pojie.cn/thread-635163-1-1.html>
- `[byovd-kernel | medium]` 52pojie thread on YDArk anti-rootkit — SSDT/Shadow SSDT, FSD, inline-hook detect/restore.  
  <https://www.52pojie.cn/thread-1210120-1-1.html>
- `[byovd-kernel | medium]` JingYi thread distributing patched Cheat Engine bundled with DBVM driver bypass and custom icon.  
  <https://bbs.ijingyi.com/thread-14874342-1-1.html>
- `[byovd-kernel | medium]` CSDN FAQ for a BE/VAC/EAC kernel bypass project covering permissions and anti-cheat detection.  
  <https://blog.csdn.net/weixin_42651748/article/details/166815077>
- `[byovd-kernel | medium]` Cnblogs breakdown of SilverFox trojan BYOVD attack chain abusing TrueSight.sys IOCTL vulnerability.  
  <https://www.cnblogs.com/DirWang/p/19287481>
- `[byovd-kernel | medium]` Anquanke exposé on the Street Fighter 5 Capcom.sys anti-cheat driver backdoor enabling ring-0 arbitrary execution.  
  <https://www.anquanke.com/post/id/90793>
- `[byovd-kernel | medium]` Anquanke news on hackers abusing Genshin Impact mhyprot2.sys anti-cheat driver to kill AV during ransomware campaigns.  
  <https://www.anquanke.com/post/id/208941>
- `[byovd-kernel | medium]` Wangan blog on kernel and driver file infection techniques (rootkits).  
  <https://www.wangan.com/p/11v78605a02d2315>
- `[byovd-kernel | medium]` Bilibili video explaining fixes for DBVM loading failures in Cheat Engine.  
  <https://www.bilibili.com/video/BV1y7421d7xN/>
- `[cheat-detection-research | medium]` Kanxue writeup using LovelyMem memory forensics in the 2024 game security tech contest preliminaries.  
  <https://bbs.kanxue.com/thread-285340.htm>
- `[cheat-detection-research | medium]` Kanxue thread on LovelyMem memory forensics against the 2024 Tencent Game Security CTF preliminary.  
  <https://bbs.kanxue.com/thread-223638-1.htm>
- `[cheat-detection-research | medium]` 52pojie thread on user-mode detection of kernel-driver RW cheats and bypass attack/defense practice.  
  <https://www.52pojie.cn/thread-791354-1-1.html>
- `[cheat-detection-research | medium]` 52pojie Chinese thread on user-mode detection of kernel-driver RW cheats and bypass attack/defense practice.  
  <https://www.52pojie.cn/thread-1859123-1-1.html>
- `[cheat-detection-research | medium]` 52pojie Chinese analysis of cheano_drv.sys (CSGO leisure-mode AC platform) using ObRegisterCallbacks with proposed bypasses.  
  <https://www.52pojie.cn/thread-2102723-1-1.html>
- `[cheat-detection-research | medium]` Huorong analysis exposing CS2 R0Guard anti-cheat as a VMProtected backdoor trojan.  
  <https://zhuanlan.zhihu.com/p/1936882303386223578>
- `[cheat-detection-research | medium]` Anquanke post sharing anti-cheat watermarking techniques from the second Qiangwang Cup CTF offline event.  
  <https://www.anquanke.com/post/id/212986>
- `[cheat-detection-research | medium]` FreeBuf Chinese teardown of a counterfeit Huorong FPS radar cheat driver using IoCtl 0x222000.  
  <https://www.freebuf.com/articles/game/266710.html>
- `[cheat-detection-research | medium]` NetEase Yidun vendor article on AI visual-cheat detection without memory reads or code injection.  
  <https://dun.163.com/news/p/d0359f57d1224f33929940f2aefed624>
- `[cheat-detection-research | medium]` Sspai blog analyzing whether AI cheats can evade anti-cheat detection.  
  <https://sspai.com/post/100675>
- `[cheat-dev-general | medium]` Zhihu article covering cheat injection fundamentals.  
  <https://zhuanlan.zhihu.com/p/546877394>
- `[cheat-dev-general | medium]` Kanxue reverse-engineering of a moduleless commercial cheat driver sold in cheat-dev community.  
  <https://bbs.kanxue.com/thread-289059.htm>
- `[cheat-dev-general | medium]` Kanxue Legend private-server cheat development writeup with source code.  
  <https://bbs.kanxue.com/thread-285681.htm>
- `[cheat-dev-general | medium]` ijingyi memory monitor + diff tool paired with NinDriver.sys kernel driver.  
  <https://bbs.ijingyi.com/thread-14363637-1-1.html>
- `[cheat-dev-general | medium]` JingYi forum thread with memory monitor + diff tool source and compiled build using NinDriver.sys kernel driver.  
  <https://bbs.ijingyi.com/forum.php?extra=&highlight=%E5%8F%8D%E4%BD%9C%E5%BC%8A&mobile=no&mod=viewthread&page=1&tid=14203116>
- `[cheat-dev-general | medium]` 125.la thread discussing DLL injection into memory-protected games via driver-level techniques.  
  <https://bbs.125.la/thread-14302312-1-1.html>
- `[cheat-dev-general | medium]` 125.la thread releasing free keyboard/mouse driver simulator (winIO/winR0, PS/2) bypassing TP hidusb stack.  
  <https://bbs.125.la/thread-14832842-1-1.html>
- `[cheat-dev-general | medium]` Baidu Tieba CSGO cheat taxonomy post distinguishing internal DLL-injection (RCS auto) vs external (TCP.exe disguise) cheats.  
  <https://tieba.baidu.com/p/8216043696>
- `[cheat-dev-general | medium]` Intro video to game cheats referencing PUBG '神仙服' god-tier server cheat scene.  
  <https://www.bilibili.com/video/BV1A4411p7xT/>
- `[cheat-dev-general | medium]` Video on a Rainbow Six Siege cheat abusing the anti-cheat notification to draw images.  
  <https://www.bilibili.com/video/BV1wQY76MEuP/>
- `[cheat-dev-general | medium]` Hardcore explainer on kernel-driver cheat counters, fileless/memory-load, and nested VT.  
  <https://www.bilibili.com/read/cv72713>
- `[cheat-market | medium]` Exposé video on the hardcore PUBG cheat-selling scene.  
  <https://www.bilibili.com/video/BV1Mv411z7wD/>
- `[dma-firmware | medium]` Zhihu investigative piece on 60B RMB cheat industry with DMA firmware disguised as GPU/NIC/printer devices.  
  <https://zhuanlan.zhihu.com/p/638803954>
- `[dma-hardware | medium]` Zhihu column post deep-diving DMA cheat architecture.  
  <https://zhuanlan.zhihu.com/p/453557622>
- `[dma-hardware | medium]` Zhihu long-form article on DMA cheat implementation and EAC considerations.  
  <https://zhuanlan.zhihu.com/p/1908145934229045455>
- `[dma-hardware | medium]` Zhihu deep-dive on DMA cheat hardware stack.  
  <https://zhuanlan.zhihu.com/p/468142244>
- `[dma-hardware | medium]` Zhihu article on DMA cheat injection and anti-cheat detection.  
  <https://zhuanlan.zhihu.com/p/2067662580009771587>
- `[dma-hardware | medium]` Kanxue thread analyzing the current state of DMA cheating in 2026, industrialization and countermeasures.  
  <https://bbs.kanxue.com/thread-150649-1.htm>
- `[dma-hardware | medium]` Zhihu blog post on DMA hardware cheat principles and detection techniques (dual-PC+FPGA arch, hardware blacklist/mapping-block detection).  
  <https://zhuanlan.zhihu.com/p/2010523781911835204>
- `[dma-hardware | medium]` Zhihu article explaining why DMA cheats bypass CPU/OS read paths and leave no trace on the target machine.  
  <https://zhuanlan.zhihu.com/p/1894838706248070025>
- `[dma-hardware | medium]` Zhihu news post on Delta Force security team and police arresting 12 in a 4M RMB DMA cheat ring.  
  <https://zhuanlan.zhihu.com/p/1987574884507854321>
- `[dma-hardware | medium]` Zhihu blog on evolution from DMA cheats to OBS capture-card cheats using AI skeleton models for FPS games.  
  <https://zhuanlan.zhihu.com/p/367904883>
- `[dma-hardware | medium]` Zhihu overview of DMA cheats in FPS/MOBA games with shared enemy coordinate sharing across teammates.  
  <https://zhuanlan.zhihu.com/p/481515394>
- `[dma-hardware | medium]` Zhihu blog on Vanguard forcing IOMMU to kill SATA/NVMe DMA firmware cheats.  
  <https://zhuanlan.zhihu.com/p/1891078628521006985>
- `[dma-hardware | medium]` FreeBuf Qiangwang Cup pwn writeup on EzQtest DMA write-IO array OOB (QEMU DMA primitive).  
  <https://www.freebuf.com/geek/235229.html>
- `[dma-hardware | medium]` Bilibili hardcore cheat-principles video walking from cheat codes to aimbot/wallhack to DMA hardware cheating.  
  <https://www.bilibili.com/video/BV1fM4y1g77y/>
- `[dma-hardware | medium]` DMA cheats explainer covering PCD boards, Kmbox, two-PC setup, and hardware-disguise generations.  
  <https://www.bilibili.com/video/BV1o9XdYZECm/>
- `[dma-hardware | medium]` 1M+ view explainer by 北帆BF on why DMA cheats are difficult to counter.  
  <https://www.bilibili.com/video/BV18L9uBkE2j/>
- `[dma-hardware | medium]` 1.5M-view 柴知道 explainer on how the 'unbannable' DMA cheat was banned.  
  <https://www.bilibili.com/read/cv25975105/>
- `[dma-hardware | medium]` Perfect World anti-cheat DMA breakthrough: 712 then 5333 DMA cheaters banned.  
  <https://www.bilibili.com/video/BV1snoNBYEzf/>
- `[dma-hardware | medium]` Video claiming a more 'authoritative' cheating method beyond DMA has appeared.  
  <https://www.bilibili.com/video/BV1Wk7a61EDY/>
- `[dma-hardware | medium]` Half-year investigation video reconstructing the DMA cheat war and asking if DMA is dead.  
  <https://www.bilibili.com/video/BV12RoLY6Eej/>
- `[dma-hardware | medium]` Bilibili video on Perfect World anti-cheat DMA breakthrough with 712 then 5333 DMA cheaters banned.  
  <https://www.bilibili.com/video/BV1p8XPYWEGY/>
- `[dma-hardware | medium]` Bilibili video claiming a cheating method more authoritative than DMA has emerged.  
  <https://www.bilibili.com/video/BV1pG4y1w7W5/>
- `[dma-hardware | medium]` Sohu news article about DMA hardware cheats and the anti-cheat cheat war.  
  <https://www.sohu.com/a/492304394_114760>
- `[dma-hardware | medium]` Sohu news on Tencent vs Delta Force DMA cheat team bust.  
  <https://m.sohu.com/a/989309844_121814834>
- `[dma-hardware | medium]` Sohu news about DMA cheats proliferating in offline internet cafes.  
  <https://www.sohu.com/a/1090383847_122004016>
- `[dma-hardware | medium]` Gamersky news on China's first Delta Force DMA cheat ring bust, 12 arrested, 4M+ yuan case.  
  <https://ol.gamersky.com/news/202504/1911654.shtml>
- `[dma-hardware | medium]` 17173 news explainer on Delta Force PCIe dual-PC DMA cheat ring bust.  
  <https://news.17173.com/content/04142025/143821021.shtml>
- `[eac-reverse | medium]` Kanxue (pediy) Chinese reverse-engineering forum thread on kernel-level reversal relevant to EAC bypass research.  
  <https://bbs.kanxue.com/thread-285580.htm>
- `[eac-reverse | medium]` Pediy/Kanxue Chinese forum thread discussing kernel reversing and anti-cheat bypass techniques.  
  <https://bbs.pediy.com/thread-249824.htm>
- `[eac-reverse | medium]` Jingyi (精易论坛) Chinese thread on Windows reversing and EAC detection evasion.  
  <https://bbs.ijingyi.com/thread-14735883-1-1.html>
- `[eac-reverse | medium]` CSDN blog post on EAC/NP teardown, drivers or bypass techniques.  
  <https://blog.csdn.net/qq_41963135/article/details/124546933>
- `[eac-reverse | medium]` CSDN blog article on EAC/NP teardown, bypass and driver internals.  
  <https://blog.csdn.net/weixin_29325515/article/details/169457043>
- `[eac-reverse | medium]` CSDN blog post discussing anti-cheat teardown and bypass approaches.  
  <https://blog.csdn.net/weixin_39727976/article/details/111528339>
- `[eac-reverse | medium]` CSDN gitblog article covering EAC/NP driver reverse engineering.  
  <https://blog.csdn.net/gitblog_00035/article/details/141840630>
- `[eac-reverse | medium]` CSDN gitblog post about anti-cheat/driver internals and bypass.  
  <https://blog.csdn.net/gitblog_00783/article/details/141006938>
- `[eac-reverse | medium]` CSDN blog article on EAC/NP teardown or driver bypass.  
  <https://blog.csdn.net/m0_68974407/article/details/138706022>
- `[eac-reverse | medium]` CSDN blog article on EAC/NP internals, drivers or bypass.  
  <https://blog.csdn.net/qianyannn/article/details/156543957>
- `[eac-reverse | medium]` CSDN blog post on anti-cheat teardown and cheat development.  
  <https://blog.csdn.net/weixin_56039202/article/details/126980383>
- `[eac-reverse | medium]` CSDN blog post discussing EAC/NP driver/bypass research.  
  <https://blog.csdn.net/2503_90751938/article/details/148771185>
- `[eac-reverse | medium]` CSDN blog post covering anti-cheat driver/kernel reversing.  
  <https://blog.csdn.net/MachinegunJoe777/article/details/122622632>
- `[eac-reverse | medium]` CSDN blog article on EAC/NP teardown or driver bypass by author douluo998.  
  <https://blog.csdn.net/douluo998/article/details/137833177>
- `[eac-reverse | medium]` CSDN blog article by douluo998 on anti-cheat reverse engineering.  
  <https://blog.csdn.net/douluo998/article/details/129472578>
- `[eac-reverse | medium]` CSDN blog post on EasyAntiCheat teardown or bypass techniques (Chinese).  
  <https://blog.csdn.net/2401_84618514/article/details/139139235>
- `[eac-reverse | medium]` CSDN post on EAC/NP reverse engineering or bypass (Chinese).  
  <https://blog.csdn.net/qq_33060405/article/details/139497166>
- `[eac-reverse | medium]` CSDN writeup on EAC teardown/bypass (Chinese).  
  <https://blog.csdn.net/lixinhe_4090/article/details/150271440>
- `[eac-reverse | medium]` CSDN article on EAC/NP reversing or cheat drivers (Chinese).  
  <https://blog.csdn.net/2401_86076994/article/details/140056767>
- `[eac-reverse | medium]` Tencent Cloud developer article on EAC injection / integrity check bypass (Chinese).  
  <https://cloud.tencent.com/developer/article/1876277>
- `[eac-reverse | medium]` Tencent Cloud developer article on EAC injection / bypass techniques (Chinese).  
  <https://cloud.tencent.com/developer/article/1768974>
- `[eac-reverse | medium]` Zhihu column post on EAC driver issues or reversing (Chinese).  
  <https://zhuanlan.zhihu.com/p/693963994>
- `[eac-reverse | medium]` Zhihu column article on EAC driver troubleshooting or cheat context (Chinese).  
  <https://zhuanlan.zhihu.com/p/2001351754537787620>
- `[eac-reverse | medium]` Zhihu post on empty-folder trick to bypass Apex EAC missing-driver.sys check after updates.  
  <https://zhuanlan.zhihu.com/p/1894875368692880003>
- `[eac-reverse | medium]` Zhihu breakdown of EAC plus EA Javelin kernel-level anti-cheat, noting Javelin blocked 33M attempts.  
  <https://zhuanlan.zhihu.com/p/1936875371514556687>
- `[eac-reverse | medium]` 17173 news article on Elden Ring EAC disable method via steam_appid.txt offline mode.  
  <https://news.17173.com/content/10062026/200613204.shtml>
- `[eac-reverse | medium]` 17173 news article on Ace Combat 7/8 campaign EAC bypass via batch file and SteamAppId trick.  
  <https://news.17173.com/content/03252025/064135412.shtml>
- `[eac-reverse | medium]` 17173 news on Korean Sudden Attack Season 2 2025 EAC anti-cheat system launch.  
  <https://news.17173.com/content/10042021/154415723.shtml>
- `[eac-reverse | medium]` 17173 news article on Nakwon Last Paradise EAC launcher troubleshooting FAQ.  
  <https://news.17173.com/content/10312025/030850672.shtml>
- `[eac-reverse | medium]` Gamersky news on Broken Arrow v1.0.11 adding Easy Anti-Cheat alongside self-developed AC.  
  <https://www.gamersky.com/news/202605/2144522.shtml>
- `[fortnite-direct | medium]` Simplified Chinese news article on Fortnite coming to Linux with EAC, noting Steam Deck support.  
  <https://zh-hans.martincid.com/technology-zh-hans/%E3%80%8A%E5%A0%A1%E5%9E%92%E4%B9%8B%E5%A4%9C%E3%80%8B%E7%99%BB%E9%99%86linux%EF%BC%8Csteam-deck%E4%BB%8D%E8%A2%AB%E6%8E%92%E9%99%A4%E5%9C%A8%E5%A4%96>
- `[fortnite-direct | medium]` Baidu Tieba Fortnite STW stamina AFK farming question.  
  <https://tieba.baidu.com/p/8195185206>
- `[game-reversing-general | medium]` Older Pediy forum thread on game/kernel reverse engineering techniques.  
  <https://bbs.pediy.com/thread-87190-1.htm>
- `[game-reversing-general | medium]` 52pojie thread on Cheat Engine / ReClass / kernel protection bypass cheat teardown.  
  <https://www.52pojie.cn/thread-1314107-1-1.html>
- `[game-reversing-general | medium]` 52pojie thread on CE/ReClass and kernel protection bypass for cheat teardowns.  
  <https://www.52pojie.cn/thread-823554-1-1.html>
- `[game-reversing-general | medium]` 52pojie Chinese cracking forum thread on cheat teardown and bypass techniques.  
  <https://www.52pojie.cn/thread-440208-1-1.html>
- `[game-reversing-general | medium]` 52pojie thread on CE/ReClass/kernel protection bypass, cheat teardown.  
  <https://www.52pojie.cn/thread-1646195-1-1.html>
- `[game-reversing-general | medium]` 52pojie thread covering kernel protection bypass and cheat reverse-engineering.  
  <https://www.52pojie.cn/thread-2017304-1-1.html>
- `[game-reversing-general | medium]` 52pojie thread on Cheat Engine / ReClass / kernel bypass cheat teardown.  
  <https://www.52pojie.cn/thread-2007041-1-1.html>
- `[game-reversing-general | medium]` 52pojie thread on cheat/anti-cheat kernel-level teardown.  
  <https://www.52pojie.cn/thread-1842197-1-1.html>
- `[game-reversing-general | medium]` Kanxue subforum index sorted by latest posts covering reverse engineering and anti-cheat.  
  <https://bbs.kanxue.com/forum-4-1.htm?orderby=lastpid&digest=0>
- `[game-reversing-general | medium]` 52pojie subforum listing filtered to game reversing / anti-cheat threads.  
  <https://www.52pojie.cn/forum.php?fid=59&filter=author&mod=forumdisplay&orderby=dateline&typeid=159>
- `[game-reversing-general | medium]` Kanxue software-reverse subforum index listing anti-cheat and driver RE threads.  
  <https://bbs.kanxue.com/forum-4-3-2_0_0_0.htm>
- `[game-reversing-general | medium]` Kanxue walkthrough of reversing a game-driver protection scheme using ntoskrnl.  
  <https://bbs.kanxue.com/thread-275397.htm>
- `[game-reversing-general | medium]` Kanxue walkthrough reverse engineering a game driver's protection via ntoskrnl base, KiSystemStartup, and callbacks.  
  <https://bbs.kanxue.com/thread-290352-1.htm>
- `[game-reversing-general | medium]` 52pojie CSGO AliveNK V617 cheat analysis — result.dll remote-thread injection.  
  <https://www.52pojie.cn/thread-1639292-1-1.html>
- `[game-reversing-general | medium]` ijingyi reverse-engineering/security subforum index, page 9.  
  <https://bbs.ijingyi.com/forum-206-9.html>
- `[game-reversing-general | medium]` 125.la Windows reverse-engineering subforum index (fid=206).  
  <https://bbs.125.la/forum.php?fid=206&mobile=no&mod=forumdisplay&page=1>
- `[game-reversing-general | medium]` FreeBuf Chinese writeup on CTF Pwn challenge EzQtest with QEMU DMA OOB write primitive.  
  <https://www.freebuf.com/articles/game/408505.html>
- `[generic-anticheat | medium]` CSDN blog post on anti-cheat/driver topic.  
  <https://blog.csdn.net/cumai3211/article/details/109041336>
- `[generic-anticheat | medium]` cnblogs post comparing anti-cheat vendors or translating COD TAC reversal notes (Chinese).  
  <https://www.cnblogs.com/worktile/articles/18975743>
- `[generic-anticheat | medium]` cnblogs article on anti-cheat comparison or TAC/EAC reversal translation (Chinese).  
  <https://www.cnblogs.com/DirWang/p/18687062>
- `[generic-anticheat | medium]` Tencent GWB community article analyzing anti-cheat system / game security (Chinese).  
  <https://gwb.tencent.com/community/detail/127358>
- `[generic-anticheat | medium]` GameRes forum thread analyzing anti-cheat architecture (Chinese).  
  <https://bbs.gameres.com/thread_821703_1_1.html>
- `[generic-anticheat | medium]` GameRes article on anti-cheat system analysis (Chinese).  
  <https://www.gameres.com/821703.html>
- `[generic-anticheat | medium]` Kanxue thread on anti-cheat driver internals (2026).  
  <https://bbs.kanxue.com/thread-293258-1.htm>
- `[generic-anticheat | medium]` 52pojie thread on mobile anti-cheat kernel memory reasoning.  
  <https://www.52pojie.cn/thread-1981932-1-1.html>
- `[generic-anticheat | medium]` Bilibili tutorial video on Cheat Engine bypassing ACE/BE/EAC detection via driver.  
  <https://www.bilibili.com/video/BV1ef4y1c7Pr/>
- `[generic-anticheat | medium]` Bilibili video walkthrough of CE kernel-driver anti-cheat bypass.  
  <https://www.bilibili.com/video/BV1HV4y1T7Pm/>
- `[generic-anticheat | medium]` Bilibili video tutorial on bypassing anti-cheat with Cheat Engine driver.  
  <https://www.bilibili.com/video/BV1TECWYcES2/>
- `[generic-anticheat | medium]` Bilibili CE bypass driver tutorial video.  
  <https://www.bilibili.com/video/BV1xD421j7gj/>
- `[generic-anticheat | medium]` Bilibili CE anti-cheat bypass driver tutorial.  
  <https://www.bilibili.com/video/BV1RU411f74M/>
- `[generic-anticheat | medium]` Bilibili video on using CE with a kernel driver against anti-cheat.  
  <https://www.bilibili.com/video/BV1YM411a7TP/>
- `[generic-anticheat | medium]` CSDN blog post on OllyDbg / CE anti-cheat bypass driver.  
  <https://blog.csdn.net/qq_36301061/article/details/156544456>
- `[generic-anticheat | medium]` CSDN tutorial on CE bypass driver techniques.  
  <https://blog.csdn.net/hzw320/article/details/127804655>
- `[generic-anticheat | medium]` CSDN blog on OllyDbg/CE anti-cheat bypass driver tutorial.  
  <https://blog.csdn.net/MrXiao95/article/details/144324900>
- `[generic-anticheat | medium]` CSDN blog post detailing CE bypass driver walkthrough.  
  <https://blog.csdn.net/MMX7088/article/details/144002908>
- `[generic-anticheat | medium]` Kanxue expose of xxGuard/R0Guard Chinese CS anti-cheat acting as remote-access trojan via FRP tunnel.  
  <https://bbs.kanxue.com/thread-291612.htm>
- `[generic-anticheat | medium]` Kanxue post on ARM64 hw-breakpoint plus UXN page-fault stealth kernel hook for Android anti-cheat evasion.  
  <https://bbs.kanxue.com/thread-290718-1.htm>
- `[generic-anticheat | medium]` Kanxue writeup bypassing a new Android packer's Frida detection via tracing.  
  <https://bbs.kanxue.com/thread-289545-1.htm>
- `[generic-anticheat | medium]` Kanxue writeup using GLM-5.3 and Frida Stalker to bypass a Chinese bank app packer, technique transferable to AC bypass.  
  <https://bbs.kanxue.com/thread-292853.htm>
- `[generic-anticheat | medium]` Kanxue help thread on game memory integrity checks that ban any INT3 breakpoint, with stealth check discussion.  
  <https://bbs.kanxue.com/thread-284667.htm>
- `[generic-anticheat | medium]` 52pojie Chinese thread sharing DrunkenDream driver-based Cheat Engine v1.4.0 claiming to bypass ACE/BE/EAC.  
  <https://www.52pojie.cn/thread-1368539-1-1.html>
- `[generic-anticheat | medium]` 52pojie Chinese thread posting source for an AC bypass tool covering GameGuard, X-Trap, Xigncode3, EAC, BattlEye.  
  <https://www.52pojie.cn/thread-1347349-1-1.html>
- `[generic-anticheat | medium]` 52pojie Chinese thread on modifying EIP during hooks to bypass in-game memory integrity checks.  
  <https://www.52pojie.cn/thread-1821358-1-1.html>
- `[generic-anticheat | medium]` 52pojie help-request thread on an injection-hiding cheat; relevant to anti-cheat-side detection.  
  <https://www.52pojie.cn/thread-2097840-1-1.html>
- `[generic-anticheat | medium]` 52pojie mobile AppGuard-style anti-cheat analysis — libengine.sox/libstub.sox decrypt and Mono dump.  
  <https://www.52pojie.cn/thread-694249-1-1.html>
- `[generic-anticheat | medium]` ijingyi writeup on anti-cheat implementation — PE traversal, call/mov patching, TLS-callback anti-debug.  
  <https://bbs.ijingyi.com/thread-14743999-1-1.html>
- `[generic-anticheat | medium]` ijingyi E-language source for one-click Cheat Engine module detection via DLL enumeration.  
  <https://bbs.ijingyi.com/thread-14863374-1-1.html>
- `[generic-anticheat | medium]` JingYi thread sharing open-source E-language C/S game anti-cheat system with six kernel scan modules.  
  <https://bbs.ijingyi.com/thread-14846091-1-1.html>
- `[generic-anticheat | medium]` 125.la thread on bypassing image-find/click bot detection using DD driver pointers.  
  <https://bbs.125.la/thread-14735883-1-1.html>
- `[generic-anticheat | medium]` Zhihu article on anti-cheat / cheat-scene technical analysis (follow-up to the DMA detection writeup).  
  <https://zhuanlan.zhihu.com/p/2013358434666440694>
- `[generic-anticheat | medium]` Zhihu Zhiwuyouxue article on Ring0 driver-based anti-cheat bypassing Ring3 restrictions and defeating debug bypass.  
  <https://zhuanlan.zhihu.com/p/2052716025804862938>
- `[generic-anticheat | medium]` Zhihu analysis of AI-based anti-cheat and rwProcMem Android kernel-driver cheat example.  
  <https://zhuanlan.zhihu.com/p/2060786293886474086>
- `[generic-anticheat | medium]` Zhihu vendor comparison of BattlEye, PunkBuster, Ricochet and EAC kernel-mode anti-cheat approaches.  
  <https://zhuanlan.zhihu.com/p/1934280699009021005>
- `[generic-anticheat | medium]` Zhihu article on non-driver FPS cheats plus kernel-driver file/process hiding and countermeasures.  
  <https://zhuanlan.zhihu.com/p/643144544>
- `[generic-anticheat | medium]` Zhihu comparison of 10 anti-cheat systems including NetEase Yidun, Tencent ACE, BattlEye, Vanguard, EAC and Ricochet with privacy concerns.  
  <https://zhuanlan.zhihu.com/p/137295546>
- `[generic-anticheat | medium]` Zhihu blog comparing 10 mainstream anti-cheat systems including ACE, BattlEye, Vanguard, EAC, Ricochet with privacy analysis.  
  <https://zhuanlan.zhihu.com/p/2072018644821872785>
- `[generic-anticheat | medium]` CSDN Unity cheat theory analysis referencing BE/TP/EAC/VAC anti-cheat systems.  
  <https://blog.csdn.net/weixin_42533120/article/details/165919493>
- `[generic-anticheat | medium]` CSDN Delta Force anti-cheat deep-dive on kernel protection, HVCI conflicts and behavior analysis.  
  <https://blog.csdn.net/weixin_32667955/article/details/166817575>
- `[generic-anticheat | medium]` Tencent Cloud dev article on a 3-layer anti-cheat detection model across process/memory, behavior and driver.  
  <https://cloud.tencent.com/developer/article/1876281>
- `[generic-anticheat | medium]` Cnblogs 2025 comparison of 14 game anti-cheat solutions including Ricochet, Vanguard, EA Javelin kernel AC.  
  <https://www.cnblogs.com/DirWang/p/22274393>
- `[generic-anticheat | medium]` Cnblogs survey on ring-0 anti-cheat stacks (Vanguard/RICOCHET/Javelin/Hyperion) blocking Mac/Wine execution.  
  <https://www.cnblogs.com/worktile/articles/19009557>
- `[generic-anticheat | medium]` Anquanke blog explaining CPU mode bits and how Vanguard/EAC/BattlEye/XIGNCODE use Ring-0 hooks.  
  <https://www.anquanke.com/post/id/84699>
- `[generic-anticheat | medium]` Anquanke XIGNCODE3 anti-cheat kernel driver (xhunter1/2.sys) LPE vulnerability analysis report.  
  <https://www.anquanke.com/post/id/229718>
- `[generic-anticheat | medium]` Anquanke driver RE 101 part 2 on unpacking the VMProtect-protected anti-cheat kernel driver KSophon_x64.sys.  
  <https://www.anquanke.com/post/id/105387>
- `[generic-anticheat | medium]` Anquanke anti-cheat tag index page aggregating posts on game anti-cheat topics.  
  <https://www.anquanke.com/tag/%E5%8F%8D%E5%A4%96%E6%8C%82>
- `[generic-anticheat | medium]` FreeBuf 360 weekly security digest issue 281 referencing BattlEye analysis series and anti-cheat origin notes.  
  <https://www.freebuf.com/articles/network/198681.html>
- `[generic-anticheat | medium]` FreeBuf article from the anti-cheat tag index on anquanke covering anti-cheat tooling news.  
  <https://www.freebuf.com/news/139515.html>
- `[generic-anticheat | medium]` FreeBuf writeup covering ISC2017 vuln-mining PPT on TP/NProtect/HackShield/HProtect/BattlEye kernel-driver fights.  
  <https://www.freebuf.com/articles/network/306188.html>
- `[generic-anticheat | medium]` FreeBuf blog on building real-time anti-cheat with NetEase Yidun Flink+QLExpress+Redis stack.  
  <https://www.freebuf.com/articles/network/290869.html>
- `[generic-anticheat | medium]` FreeBuf writeup on mobile cheat taxonomy and NetEase Yidun behavioral detection.  
  <https://www.freebuf.com/news/350370.html>
- `[generic-anticheat | medium]` FreeBuf NetEase Yidun article on code-integrity, API hook detection, external R/W, and speed-hack detection.  
  <https://www.freebuf.com/geek/243236.html>
- `[generic-anticheat | medium]` FreeBuf Yidun kernel-driver article: blocking unknown-process injection and sub-process creation.  
  <https://www.freebuf.com/articles/system/255632.html>
- `[generic-anticheat | medium]` Wangan blog: Tencent game security one-stop protection vendor overview (ACE cheat sample lib, anti-DDoS, gold-farmer).  
  <https://www.wangan.com/p/7fy7f852d91ba776>
- `[generic-anticheat | medium]` Wangan FPS anti-cheat design article on API-call traceback for detecting manual-map/fileless DLL injection via MEM_PRIVATE scan.  
  <https://www.wangan.com/p/7fygfg3ad99f6d15>
- `[generic-anticheat | medium]` Wangan FPS anti-cheat driver-layer article: hypervisor like TP, ObRegisterCallbacks handle stripping.  
  <https://www.wangan.com/p/11v7606a96b0a7a3>
- `[generic-anticheat | medium]` SegmentFault news on Genshin mhyprot2.sys anti-cheat driver abused by ransomware to kill AV processes.  
  <https://segmentfault.com/a/1190000016807449>
- `[generic-anticheat | medium]` FreeBuf vendor comparison of 9 major game anti-cheat systems including Yidun, BattlEye, Tencent ACE.  
  <https://www.freebuf.com/articles/endpoint/382966.html>
- `[generic-anticheat | medium]` FreeBuf event page on Tencent WeTest MTP anti-cheat SDK upgrade (speed-hack/modifier detect).  
  <https://www.freebuf.com/fevents/278417.html>
- `[generic-anticheat | medium]` FreeBuf news on first PRC AI-cheat bust in Valorant/无畏契约: screen-capture auto-aim, 30M RMB case.  
  <https://www.freebuf.com/news/436514.html>
- `[generic-anticheat | medium]` Baidu Tieba Apex thread discussing EAC banwave triggered by network accelerator and EAC behavioral profiling.  
  <https://tieba.baidu.com/p/7535863033>
- `[generic-anticheat | medium]` Baidu Tieba Wardogs beta thread discussing kernel-level anti-cheat privileges, DMA detection and Linux compatibility risks.  
  <https://tieba.baidu.com/p/10992025047>
- `[generic-anticheat | medium]` Baidu Tieba War Thunder announcement and player reactions when EAC was added to the game.  
  <https://tieba.baidu.com/p/6348314125>
- `[generic-anticheat | medium]` Baidu Tieba Tarkov writeup on ring0 priority, Vanguard boot-load advantage over BE/EAC and BE regional variants.  
  <https://tieba.baidu.com/p/8221191001>
- `[generic-anticheat | medium]` Baidu Tieba Helldivers GameGuard update failure workaround via whitelist, admin and folder deletion.  
  <https://tieba.baidu.com/p/8898114196>
- `[generic-anticheat | medium]` Baidu Tieba BattleBit AC kick workaround via netsh winsock reset and network reconfiguration.  
  <https://tieba.baidu.com/p/8476796569>
- `[generic-anticheat | medium]` Baidu Tieba thread on self-researched workaround for being kicked by anti-cheat after an update.  
  <https://tieba.baidu.com/p/8672301329>
- `[generic-anticheat | medium]` Baidu Tieba thread about an anti-cheat update and cheat/workaround discussion.  
  <https://tieba.baidu.com/p/9957229961>
- `[generic-anticheat | medium]` Baidu Tieba Genshin bar mhyProtect/miHoYo kernel anti-cheat analysis: kernel hooks block DLL injection; driver bypass not hard.  
  <https://tieba.baidu.com/p/8869795694>
- `[generic-anticheat | medium]` Baidu Tieba thread with FPS cheat taxonomy covering aimbot, wallhack, AI-vision and converter cheats plus detection notes for The Finals.  
  <https://tieba.baidu.com/p/8473446583>
- `[generic-anticheat | medium]` Bilibili video in Chinese cheat-scene discussion cluster about anti-cheat and cheater encounters.  
  <https://www.bilibili.com/video/BV1Nn4VzhEBv/>
- `[generic-anticheat | medium]` Bilibili video on bypassing miHoYo anti-cheat using Cheat Engine with KE64/YDArk driver unloaders.  
  <https://www.bilibili.com/video/BV1Rb421q7Si/>
- `[generic-anticheat | medium]` Bilibili demo of a custom driver-mode Cheat Engine that bypasses anti-cheat protection and detection.  
  <https://www.bilibili.com/video/BV1AX4y1o7bF/>
- `[generic-anticheat | medium]` Bilibili bilingual dub of 'How Hackers Bypass Kernel Anti Cheat' from July 2024.  
  <https://www.bilibili.com/video/BV1sJ4m1G7Jz/>
- `[generic-anticheat | medium]` Sohu news on the end of the DMA/AI cheat era across major FPS titles.  
  <https://www.sohu.com/a/1109608346_122004016>
- `[generic-anticheat | medium]` NetEase news on Apex PC dropping EAC for EA Javelin anti-cheat.  
  <https://www.163.com/dy/article/JOOO012T0526D8LR.html>
- `[generic-anticheat | medium]` NetEase Yidun vendor article on Fortnite cheat policy or Delta Force cheat crackdown.  
  <https://dun.163.com/news/p/dad54fb083dd4be99f6f402347e962e3>
- `[generic-anticheat | medium]` NetEase article on Yidun AI Anti-Cheat Engine 3.0 and the FPS cheat market.  
  <https://c.m.163.com/news/a/KV5IED6P0511B8LM.html>
- `[generic-anticheat | medium]` Sspai daily news post on Microsoft pushing AV and anti-cheat out of kernel with Riot's response.  
  <https://sspai.com/post/93482>
- `[generic-anticheat | medium]` Sspai daily news on Steam adding mandatory disclosure of kernel-level anti-cheat.  
  <https://sspai.com/post/93537>
- `[generic-anticheat | medium]` Sspai news post on EA dropping Apex Linux support and Riot commenting on Linux kernel cheat freedom.  
  <https://niu.sspai.com/post/70132>
- `[generic-anticheat | medium]` Sspai weekly gaming column covering COD's RICOCHET kernel driver and server-side ML anti-cheat.  
  <https://niu.sspai.com/post/76849>
- `[generic-anticheat | medium]` 17173 news article on CachyOS November 2026 update adding dedicated EAC v2 Linux kernel support.  
  <https://news.17173.com/content/11242026/153403392.shtml>
- `[generic-anticheat | medium]` Gamersky news on COD Warzone cheats detecting anti-cheat screenshots and disabling for 1ms to evade.  
  <https://www.gamersky.com/news/202402/1713231.shtml>
- `[generic-anticheat | medium]` 17173 news on Escape from Tarkov BSG dev diary covering account theft and TPM 2.0 requirement.  
  <https://news.17173.com/content/04102026/070812549.shtml>
- `[generic-anticheat | medium]` 17173 Chinese gaming news article covering anti-cheat / cheat-scene topic (likely EFT dev diary on TPM 2.0 or Delta Force DMA bust).  
  <https://news.17173.com/content/03082023/181538830.shtml>
- `[generic-anticheat | medium]` 17173 Chinese news piece covering Delta Force / CrossFire / R6 anti-cheat update news (CF ACE pre-launch mode or QQ Music cheat disguise).  
  <https://news.17173.com/content/05312026/000613514.shtml>
- `[hwid-spoof | medium]` Kanxue reverse engineering of ClipSp.sys writing HDD model and serial, relevant to HWID spoofers.  
  <https://bbs.kanxue.com/thread-217356.htm>
- `[hwid-spoof | medium]` 52pojie Chinese thread on an HWID spoofer targeting EAC/BE/TP bans, modifying HDD serial and physical MAC.  
  <https://www.52pojie.cn/thread-806825-1-1.html>
- `[hwid-spoof | medium]` CSDN blog on mobile soft-mod spoofing of IMEI/MEID/SN/MAC versus hard-mod for device-ID registration risk evasion.  
  <https://blog.csdn.net/weixin_35064596/article/details/112990504>
- `[hwid-spoof | medium]` CSDN blog on Xposed/Magisk plus 008/iGrimace/Device Faker API hooks returning fake device IDs against trusted-ID detectors.  
  <https://blog.csdn.net/weixin_39549899/article/details/111528337>
- `[hwid-spoof | medium]` CSDN blog writeup on HWID-activation tool status after some paths were patched.  
  <https://blog.csdn.net/gitblog_00747/article/details/141006901>
- `[hwid-spoof | medium]` CSDN blog surveying complete Windows HWID modification solutions.  
  <https://blog.csdn.net/zzy1448331580/article/details/105952048>
- `[hypervisor-bypass | medium]` Kanxue thread on hypervisor/VT-EPT techniques relevant to anti-cheat bypass.  
  <https://bbs.kanxue.com/thread-288886.htm>
- `[hypervisor-bypass | medium]` Kanxue thread on VT/EPT hypervisor techniques for anti-cheat research.  
  <https://bbs.kanxue.com/thread-286089.htm>
- `[hypervisor-bypass | medium]` SegmentFault article on QEMU/KVM + Moonlight streaming/VM-based cheating bypass and anti-cheat countermeasures.  
  <https://segmentfault.com/a/1190000044257670>
- `[hypervisor-bypass | medium]` Bilibili video on Tiger VT (Intel VT-x) hypervisor-based debugger bypassing AEC/ACE/BE/NP anti-cheat protections with x64dbg.  
  <https://www.bilibili.com/video/BV1xtQeYVEed/>
- `[kdmapper | medium]` JingYi thread sharing kdmapper + Intel iqvw64e.sys vuln driver source for stealth driver mapping and trace clearing.  
  <https://bbs.ijingyi.com/thread-14868119-1-1.html>
- `[kdmapper | medium]` Bilibili video on Cheat Engine using kdmapper for unsigned DBK/DBVM driver loading with DeviceIoControl reconstruction.  
  <https://www.bilibili.com/video/BV1V541117E9/>
- `[kernel-driver-dev | medium]` Pediy thread on Linux arm64 kernel hook implementation with file_check_thread integrity-check bypass.  
  <https://bbs.pediy.com/thread-226525.htm>
- `[kernel-driver-dev | medium]` Kanxue post on reading/writing physical memory without KeStackAttachProcess, kernel-side DMA-style access.  
  <https://bbs.kanxue.com/thread-276912.htm>
- `[kernel-driver-dev | medium]` ijingyi x64 kernel-level forced file delete/protect using IRP on Win7/Win10.  
  <https://bbs.ijingyi.com/thread-14742208-1-1.html>
- `[kernel-driver-dev | medium]` JingYi thread on x64 kernel-level forced file delete/protect using IRP on Win7/Win10.  
  <https://bbs.ijingyi.com/thread-13947499-1-11.html>
- `[kernel-driver-dev | medium]` 125.la thread Zy_Driver C++ kernel driver examples for memory R/W and keyboard operations.  
  <https://bbs.125.la/thread-13776707-1-1.html>
- `[kernel-driver-dev | medium]` Gitee mirror of Zy_Driver C++ kernel driver sample doing memory R/W and keyboard operations.  
  <https://gitee.com/yangyitzzg/zy_driver>
- `[kernel-driver-dev | medium]` Zhihu reverse-engineering writeup of PUBG Android ARM64 kernel cheat using manual page-table walk and ioremap_cache to bypass ptrace/procmem.  
  <https://zhuanlan.zhihu.com/p/1952160427959117454>
- `[kernel-driver-dev | medium]` Anquanke methodology post on static reverse engineering of Windows kernel drivers (DriverEntry, IRP handlers) applied to AC drivers.  
  <https://www.anquanke.com/post/id/87062>
- `[kernel-driver-dev | medium]` Wangan game anti-cheat article with kernel code locating PspNotifyEnableMask to disable ImageLoad callbacks.  
  <https://www.wangan.com/p/7fy78y65051cb5be>
- `[kernel-driver-dev | medium]` SegmentFault Xiangyun Cup 2021 Windows R0 CTF writeup Rev_APC on kernel driver process callbacks and kernel APC.  
  <https://segmentfault.com/a/1190000041041159>
- `[ring0-mapper | medium]` 52pojie Chinese thread on an unsigned driver loader with stealth that bypasses AV and anti-cheat detection.  
  <https://www.52pojie.cn/thread-1188710-1-1.html>
- `[sdk-generator | medium]` 52pojie post sharing SCUM UE4 EAC game SDK plus anti-cheat patches.  
  <https://www.52pojie.cn/thread-1948868-1-1.html>
- `[tenprotect | medium]` 52pojie Chinese thread sharing global-hook DLL injection source for DNF/CF to bypass TP driver without a driver.  
  <https://www.52pojie.cn/thread-2067943-1-1.html>
- `[tenprotect | medium]` JingYi (125.la) thread with TenProtect usermode bypass tutorial covering kernel callback removal and NtReadVirtualMemory hook on Win7 x64.  
  <https://bbs.125.la/thread-14725528-1-1.html>
- `[tenprotect | medium]` 125.la 2015 Valentine release of anti-TenProtect driver protection tool for VE/OD debugging.  
  <https://bbs.125.la/thread-14699199-1-1.html>
- `[ue4-ue5-reversing | medium]` Kanxue thread on UE5 / VT / EPT / anti-cheat driver reversing (2026 wave).  
  <https://bbs.kanxue.com/thread-289769.htm>
- `[ue4-ue5-reversing | medium]` Kanxue thread on UE5 reverse engineering with anti-cheat context.  
  <https://bbs.kanxue.com/thread-291977.htm>
- `[ue4-ue5-reversing | medium]` Kanxue Chinese RE forum thread on UE5 / VT / EPT anti-cheat driver internals.  
  <https://bbs.kanxue.com/thread-291764-1.htm>
- `[ue4-ue5-reversing | medium]` 52pojie Chinese thread on SCUM UE4 EAC game SDK and anti-cheat patch via pubgsdk/SCUM-SDK.  
  <https://www.52pojie.cn/thread-1007880-1-1.html>
- `[vac-anticheat | medium]` FreeBuf CS:GO VAC anti-cheat reverse engineering article (no kernel driver, minimal anti-debug, API hooks).  
  <https://www.freebuf.com/articles/others-articles/234548.html>
- `[vanguard-reverse | medium]` Kanxue reverse-engineering writeup of a VT-backed Valorant kernel cheat clearing kdmapper traces and hooking AXE-BASE.  
  <https://bbs.kanxue.com/thread-272958-1.htm>
- `[vanguard-reverse | medium]` Zhihu piece contrasting Valorant Vanguard with Tencent ACE permission-scope on the CN server.  
  <https://zhuanlan.zhihu.com/p/2069476841719608856>
- `[vanguard-reverse | medium]` Zhihu blog on Valorant CN server contrasting Vanguard vs Tencent ACE permission scopes.  
  <https://zhuanlan.zhihu.com/p/1928440509224943693>
- `[vanguard-reverse | medium]` Zhihu blog on Riot Vanguard kernel-mode driver, CPU hardware access and privacy double-edge.  
  <https://zhuanlan.zhihu.com/p/144074942>
- `[vanguard-reverse | medium]` Zhihu blog discussing Riot Vanguard kernel scan locking Valve Deadlock files causing crashes.  
  <https://zhuanlan.zhihu.com/p/1986461990638593303>
- `[vanguard-reverse | medium]` Zhihu blog about Intel IBOT binary-patching optimization triggering Vanguard anti-cheat, now limited to single-player.  
  <https://zhuanlan.zhihu.com/p/2085505235427054668>
- `[vanguard-reverse | medium]` Zhihu Q&A-style evaluation of Vanguard anti-cheat effectiveness, stability and privacy.  
  <https://zhuanlan.zhihu.com/p/1908538962965959739>
- `[vanguard-reverse | medium]` CSDN blog deep-dive on Riot Vanguard kernel anti-cheat vgk.sys DriverEntry and \Device\vgk_PLZNOHACK IOCTL interface.  
  <https://blog.csdn.net/weixin_42627812/article/details/112189723>
- `[vanguard-reverse | medium]` CSDN blog on Valorant account safety covering Vanguard boot-load, unsigned driver flagging and mouse-macro ban risk.  
  <https://blog.csdn.net/2503_90751938/article/details/146023820>
- `[vanguard-reverse | medium]` CSDN blog troubleshooting Valorant 9003 covering Vanguard startup chain, Secure Boot and TPM 2.0 requirements.  
  <https://blog.csdn.net/master_chenchen/article/details/141033216>
- `[vanguard-reverse | medium]` CSDN blog overview of Riot Vanguard's boot-time vgk.sys trust model citing 7786 account bans.  
  <https://blog.csdn.net/gitblog_00660/article/details/157988079>
- `[vanguard-reverse | medium]` CSDN blog analyzing vgk.sys inline hooks on mouclass.sys mouse input using LBR MSR return-address tricks.  
  <https://blog.csdn.net/gitblog_00052/article/details/153915410>
- `[vanguard-reverse | medium]` CSDN blog citing Reddit analysis of vgk.sys v1.0.0.3 boot behavior that doesn't scan files.  
  <https://blog.csdn.net/gitblog_00738/article/details/156221702>
- `[vanguard-reverse | medium]` Cnblogs post on Mac Steam gaming via Wine, explaining why Vanguard/Ricochet kernel AC breaks under Wine/Proton.  
  <https://www.cnblogs.com/sprinining/p/19030620>
- `[vanguard-reverse | medium]` Baidu Tieba CSGO deep-dive comparing Vanguard Packman with BE/EAC VMP, screenshot behavior and TP.  
  <https://tieba.baidu.com/p/6789062183>
- `[vanguard-reverse | medium]` Baidu Tieba Valorant thread discussing how cheaters find new Vanguard bypasses after each update.  
  <https://tieba.baidu.com/p/9134882485>
- `[vanguard-reverse | medium]` Baidu Tieba Valorant Vanguard enable thread mentioning DMA hardware IO instructions in the driver and TP vs Vanguard on CN server.  
  <https://tieba.baidu.com/p/8214221935>
- `[vanguard-reverse | medium]` Baidu Tieba Valorant bar overview of Riot Vanguard architecture (client+driver+platform, kernel driver, privacy controversy).  
  <https://tieba.baidu.com/p/5833936002>
- `[vanguard-reverse | medium]` Baidu Tieba Valorant thread on whether Vanguard can be stopped from auto-starting at boot (exit works but needs reboot to replay).  
  <https://tieba.baidu.com/p/7696305487>
- `[vanguard-reverse | medium]` Baidu Tieba LoL Taiwan-server thread on Vanguard rollout citing hardware-level bans and mid-match script detection.  
  <https://c.tieba.baidu.com/p/8219236948?pn=2>
- `[vanguard-reverse | medium]` Baidu Tieba Valorant debate on Vanguard disk scanning; Riot Akrem claim no data upload and detection post-launch.  
  <https://tieba.baidu.com/p/9165582282>
- `[vanguard-reverse | medium]` Baidu Tieba Valorant thread on Vanguard features for CN server: fog of war, corner algo, driver defense, Tencent integration.  
  <https://tieba.baidu.com/p/8802999061>
- `[vanguard-reverse | medium]` Bilibili article with Riot Vanguard VAN-error fixes (HVCI/UEFI/TPM) for Valorant.  
  <https://www.bilibili.com/read/cv8939086/>
- `[vanguard-reverse | medium]` Valorant VAN-prefix error troubleshooting article (accelerator nodes, 360 AV interactions).  
  <https://www.bilibili.com/read/cv11072226>
- `[vanguard-reverse | medium]` Gamersky news on Riot Vanguard firmware-bricking DMA NVMe/SATA cheat hardware via MSI/ASRock/ASUS partnership.  
  <https://www.gamersky.com/news/202605/2144900.shtml>
- `[vanguard-reverse | medium]` Gamersky news on Vanguard bricking ~41k yuan DMA cheat hardware via IOMMU check in Valorant.  
  <https://www.gamersky.com/news/202605/2144270.shtml>
- `[vanguard-reverse | medium]` Gamersky news on Vanguard's DMA crackdown via BIOS update collaboration with ASUS/MSI/Gigabyte/ASRock.  
  <https://www.gamersky.com/news/202508/1975825.shtml>
- `[vanguard-reverse | medium]` Gamersky news on Valorant Vanguard high tick-rate red-screen cheater ban wave writeup.  
  <https://www.gamersky.com/news/202308/1631295.shtml>
- `[vmprotect | medium]` 52pojie Chinese OllyDbg tutorial on bypassing VMProtect VM detection in a CrossFire cheat.  
  <https://www.52pojie.cn/thread-1059352-1-1.html>
- `[vmprotect | medium]` 52pojie in-depth tutorial on bypassing VMProtect 3.9x VM-detection via VmwareHardenedLoader 7-&gt;8 patch.  
  <https://www.52pojie.cn/thread-641871-1-1.html>
- `[vmprotect | medium]` 52pojie practical record of bypassing VMProtect 2.06 virtual-machine detection.  
  <https://www.52pojie.cn/thread-2081862-1-1.html>
- `[ace-tencent-reverse | low]` Zhihu blog comparing Android packer brands including Tencent ACE/TP using a 233乐园 sample.  
  <https://zhuanlan.zhihu.com/p/2079097149074191669>
- `[anti-vm | low]` 52pojie Chinese simple VM de-virtualization tutorial for VMware 15.5.2 Pro.  
  <https://www.52pojie.cn/thread-820787-1-1.html>
- `[anti-vm | low]` 52pojie Chinese thread asking for VMX edits to bypass Mabinogi Heroes private-server VM detection.  
  <https://www.52pojie.cn/thread-1179183-1-1.html>
- `[battleye-reverse | low]` Bilibili video workaround for BattlEye Launcher errors (221K views).  
  <https://www.bilibili.com/video/av770004922/>
- `[battleye-reverse | low]` Bilibili article on fixing BattlEye service-not-installed errors in Unturned.  
  <https://www.bilibili.com/read/cv30829541/>
- `[battleye-reverse | low]` Bilibili article explaining PUBG BattlEye 'Corrupted Memory #0' Error 25.  
  <https://www.bilibili.com/read/cv12869341/>
- `[battleye-reverse | low]` Translated Bungie announcement about Destiny 2 adopting BattlEye in update 3.3.0.  
  <https://www.bilibili.com/read/cv68809/>
- `[battleye-reverse | low]` Bilibili video on PUBG BattlEye launcher error fixes and reinstall guide.  
  <https://www.bilibili.com/video/av378491927/>
- `[cheat-detection-research | low]` Kanxue 2026 piece on AI-assisted reverse-engineering capability boundaries and offense/defense trends.  
  <https://bbs.kanxue.com/thread-293217.htm>
- `[cheat-dev-general | low]` Biligame CN news piece on 2026 cheat tool breakdown and GitHub trends.  
  <https://www.biligame.com.cn/gamenews/2026yhjmddsmrjkykgncxgyzmjbdcljqj/>
- `[cheat-dev-general | low]` 52pojie analysis of iOS TouchSprite 2.3.8 cheat (Cydia injection, OC hooks, coordinate spoofing).  
  <https://www.52pojie.cn/thread-1444925-1-1.html>
- `[cheat-dev-general | low]` 52pojie analysis of Android location-spoof cheat injecting system_server via SO-based Java hook.  
  <https://www.52pojie.cn/thread-602933-1-1.html>
- `[cheat-dev-general | low]` 52pojie iOS cheat-assistant reverse — dylib analysis, Tweak.xm, exitWithTip.  
  <https://www.52pojie.cn/thread-1891981-1-1.html>
- `[cheat-dev-general | low]` ijingyi user Q&A page listing bounty questions (HWID spoof, hardware ban help).  
  <https://bbs.ijingyi.com/plugin.php?id=we_qa&mod=view&uid=261981&screening=0&page=2&mobile=no>
- `[cheat-dev-general | low]` 125.la thread sharing open-source E-language LAN mass-control / screen-wall tool.  
  <https://bbs.125.la/thread-14830168-1-1.html>
- `[cheat-dev-general | low]` 125.la thread analyzing risk-control systems and reversing Bilibili X-Trace-id algorithm.  
  <https://bbs.125.la/thread-14540958-1-1.html>
- `[cheat-dev-general | low]` GitCode/CSDN mirror of SangGuo's WeChat multi-open personal dev tool writeup.  
  <https://gitcode.csdn.net/6a295c0410ee7a33f27a8dd4.html>
- `[cheat-dev-general | low]` Chinese-forum directory blog page reviewing JingYi forum history, 125.la to ijingyi.com redirect, and grey-area cheat content.  
  <https://chdh.me/tools/learn/forum-cn/125/>
- `[cheat-dev-general | low]` Baidu Tieba PUBG cheat-prevalence analysis citing Korean MMO lineage and client-side logic as lowering the cheat barrier.  
  <https://tieba.baidu.com/p/8847150227>
- `[cheat-dev-general | low]` Bilibili CE tutorial on finding base addresses, heap and stack memory, for beginner cheat-script developers.  
  <https://www.bilibili.com/video/BV1Bb4y1i7M1/>
- `[cheat-dev-general | low]` Bilibili opus article on Cheat Engine basics tutorial.  
  <https://www.bilibili.com/opus/290750839055099181>
- `[cheat-dev-general | low]` Bilibili video on cheat principles with CE: base-address updates and signature scanning.  
  <https://www.bilibili.com/video/BV1mVKP6rEWb/>
- `[cheat-dev-general | low]` Bilibili video on WorkBuddy MCP bridging Cheat Engine for AI-driven automatic memory analysis.  
  <https://www.bilibili.com/video/BV1T24y1Q7D9/>
- `[cheat-dev-general | low]` Bilibili article tutorial on Cheat Engine code injection from yxfzedu.com cheat/anti-cheat school.  
  <https://www.bilibili.com/read/cv27762255/>
- `[cheat-dev-general | low]` Bilibili article/video on Cheat Engine 7.4 overview.  
  <https://www.bilibili.com/video/BV11FWMeEEss/>
- `[cheat-dev-general | low]` Bilibili video showcasing a DIY mobile PUBG autoclicker (relay-based 'physical cheat').  
  <https://www.bilibili.com/video/BV1k4411o7de/>
- `[cheat-dev-general | low]` Article on a developer-made fake PUBG cheat designed to trap would-be cheaters.  
  <https://www.bilibili.com/read/cv21560852/>
- `[cheat-market | low]` 17173 news on Inazuma Eleven trainer promo marketed as bypassing anti-cheat.  
  <https://news.17173.com/content/11122025/205135941.shtml>
- `[dma-hardware | low]` Kanxue article on KCTF 2019 finals featuring QEMU e1000 DMA OOB and pci_dma leak exploits.  
  <https://bbs.kanxue.com/article-23521.htm>
- `[dma-hardware | low]` Kanxue translated primer on Hacking deeper in the system covering DMA fundamentals, MMIO and controllers.  
  <https://bbs.kanxue.com/thread-279363-1.htm>
- `[dma-hardware | low]` Zhihu legal-POV blog arguing DMA physical memory reads do not constitute computer intrusion under Chinese law.  
  <https://zhuanlan.zhihu.com/p/763448314>
- `[eac-docs | low]` Baidu Baike encyclopedia entry for Easy Anti-Cheat (Chinese).  
  <https://baike.baidu.com/item/Easy%20Anti-Cheat/68412263>
- `[eac-docs | low]` Biligame Rust wiki page on EAC ban procedures and appeals (Chinese).  
  <https://wiki.biligame.com/rust/EAC%E5%B0%81%E7%A6%81>
- `[eac-docs | low]` Helldivers 2 Chinese wiki page with end-user Easy Anti-Cheat troubleshooting instructions.  
  <https://helldivers.wiki.gg/zh/wiki/Easy_Anti-Cheat_(EAC)_%E6%95%85%E9%9A%9C%E6%8E%92%E9%99%A4>
- `[eac-reverse | low]` Zhihu Q&A thread discussing EAC or anti-cheat context (Chinese).  
  <https://www.zhihu.com/question/265380283>
- `[eac-reverse | low]` Zhihu end-user troubleshooting guide for SCUM EasyAntiCheat uninstall/reinstall via EasyAntiCheat_Setup.exe.  
  <https://zhuanlan.zhihu.com/p/2057878543766500653>
- `[eac-reverse | low]` Zhihu end-user troubleshooting for War Thunder EAC service and whitelist startup errors.  
  <https://zhuanlan.zhihu.com/p/472720641>
- `[eac-reverse | low]` Zhihu end-user fix guide for Apex Legends EAC driver-loaded-but-missing-file error via Repair Service.  
  <https://zhuanlan.zhihu.com/p/472893102>
- `[eac-reverse | low]` Zhihu end-user guide for Elden Ring EAC (小蓝熊) crash and white-screen anti-cheat prompt fixes.  
  <https://zhuanlan.zhihu.com/p/2062189056428193411>
- `[eac-reverse | low]` Zhihu end-user guide fixing Elden Ring EAC prompt via easyanticheat_eos_setup.exe repair.  
  <https://zhuanlan.zhihu.com/p/2065096533909959474>
- `[eac-reverse | low]` Zhihu troubleshooting post on Apex EAC vs Microsoft PC Manager ahflt.sys conflict and 5E/ACE platform conflicts.  
  <https://zhuanlan.zhihu.com/p/2060386846107084666>
- `[eac-reverse | low]` Zhihu end-user guide for Apex post-update EAC folder-delete plus Steam file-verify fix.  
  <https://zhuanlan.zhihu.com/p/419135593>
- `[game-reversing-general | low]` CSDN OllyDbg reversing tutorial by Eastmount.  
  <https://blog.csdn.net/Eastmount/article/details/113923604>
- `[game-reversing-general | low]` Pediy intro to Android/Linux kernel reverse engineering using kallsyms and IDA workflow.  
  <https://bbs.pediy.com/thread-266892.htm>
- `[game-reversing-general | low]` Kanxue reverse-engineering subforum digest listing sorted by last post.  
  <https://bbs.kanxue.com/forum-4-6.htm?orderby=lastpid&digest=0>
- `[game-reversing-general | low]` Kanxue thread on game reversing techniques.  
  <https://bbs.kanxue.com/thread-256866.htm>
- `[game-reversing-general | low]` Kanxue reverse engineering subforum digest listing page 3 sorted by thread id.  
  <https://bbs.kanxue.com/forum-4-3.htm?orderby=tid&digest=1>
- `[game-reversing-general | low]` Kanxue older vtable-hook demo hooking a browser SSL function pointer for HTTPS MITM.  
  <https://bbs.kanxue.com/thread-270901.htm>
- `[game-reversing-general | low]` Kanxue post on commonly used ring3 hook techniques including vtable patching theory.  
  <https://bbs.kanxue.com/thread-163693.htm>
- `[game-reversing-general | low]` Kanxue help thread on hooking an entire vftable, comparing fake-vtable swap versus per-entry JMP patching.  
  <https://bbs.kanxue.com/thread-195371.htm>
- `[game-reversing-general | low]` Kanxue generic COM interface hook via vtable patching with IMath/IHTMLWindow2 examples.  
  <https://bbs.kanxue.com/thread-281558.htm>
- `[game-reversing-general | low]` 52pojie Chinese CE tutorial on bypassing illegal-process detection in Taopaoba Shaonian via OpenProcess analysis.  
  <https://www.52pojie.cn/thread-2020363-1-1.html>
- `[generic-anticheat | low]` Older CSDN blog post on anti-cheat/driver reversing.  
  <https://blog.csdn.net/kingswb/article/details/51182865>
- `[generic-anticheat | low]` Older CSDN article on anti-cheat / driver topics (Chinese).  
  <https://blog.csdn.net/mc_cc1/article/details/43410377>
- `[generic-anticheat | low]` CSDN Wenku document on anti-cheat / driver subject (Chinese).  
  <https://wenku.csdn.net/doc/7moyh01qgg>
- `[generic-anticheat | low]` CSDN Q&A thread on EAC/anti-cheat-related question (Chinese).  
  <https://ask.csdn.net/questions/9929866>
- `[generic-anticheat | low]` Older Zhihu column article on anti-cheat/EAC context (Chinese).  
  <https://zhuanlan.zhihu.com/p/33826775>
- `[generic-anticheat | low]` Bilibili search results for 'CE bypassing detection' tutorials.  
  <https://search.bilibili.com/all?keyword=ce%E8%BF%87%E6%A3%80%E6%B5%8B>
- `[generic-anticheat | low]` 52pojie Chinese Q&A identifying nProtect GameGuard (GameMon.des) as a Korean anti-cheat driver.  
  <https://www.52pojie.cn/thread-1127358-1-1.html>
- `[generic-anticheat | low]` 52pojie Chinese Q&A explaining driver-level anti-cheat and MS-signed ring0 drivers.  
  <https://www.52pojie.cn/thread-2093000-1-1.html>
- `[generic-anticheat | low]` CSDN blog on Python-based in-game anti-cheat and anti-script scaffolding.  
  <https://blog.csdn.net/fengyuruanjian/article/details/145139511>
- `[generic-anticheat | low]` SegmentFault cyberspace-adversarial news digest surfacing anti-cheat and driver items.  
  <https://segmentfault.com/a/1190000046879430>
- `[generic-anticheat | low]` Baidu Tieba Helldivers thread with GameGuard update-failure workaround (whitelist, admin, delete GameGuard folder).  
  <https://tieba.baidu.com/p/5881428815>
- `[generic-anticheat | low]` Baidu Tieba BattleBit thread documenting an anti-cheat kick workaround via netsh winsock reset and network reconfiguration.  
  <https://tieba.baidu.com/p/6811007937>
- `[generic-anticheat | low]` Baidu Tieba anti-cheat disable/bypass help thread.  
  <https://tieba.baidu.com/p/6171279649>
- `[generic-anticheat | low]` Baidu Tieba The Isle test-server anti-cheat announcement noting client-side 小蓝熊 AC bypassed in practice.  
  <https://tieba.baidu.com/p/8465863806>
- `[generic-anticheat | low]` Baidu Tieba thread about XignCode/xhunter kernel driver residue after uninstall, plus Wellbia removal tool link.  
  <https://tieba.baidu.com/p/5390889391>
- `[generic-anticheat | low]` Baidu Tieba PUBG 小蓝熊 integrity-check false positives from XBOX controller, Wacom, macro tools, 月影风灵.  
  <https://tieba.baidu.com/p/7874712612>
- `[generic-anticheat | low]` Baidu Tieba Naraka Bladepoint complaint that kernel isolation must be disabled to run the anti-cheat.  
  <https://tieba.baidu.com/p/8087785663>
- `[generic-anticheat | low]` Huorong deep-dive on Emotet anti-analysis (CFF obfuscation, API-hash) vs AV software.  
  <https://www.bilibili.com/opus/256616401792031130>
- `[generic-anticheat | low]` Sspai blog post covering Steam's mandatory disclosure of kernel-level anti-cheat software info fields.  
  <https://sspai.com/post/68071>
- `[generic-anticheat | low]` 17173 news article about EA dropping Apex Legends Linux support citing anti-cheat difficulties.  
  <https://news.17173.com/z/aedfh/content/02252022/145907935.shtml>
- `[generic-anticheat | low]` 17173 BF2042 zone news on DICE's active-play anti-cheat announcement citing Apex/Squadrons.  
  <https://news.17173.com/z/bf2042/content/11112021/202745544.shtml>
- `[generic-anticheat | low]` 17173 news piece on BF2042 EAC instant permanent cross-platform bans policy.  
  <https://news.17173.com/content/03132026/104127100.shtml>
- `[generic-anticheat | low]` Gamersky feature piece (page 2) on FPS cheat industry chain, likely the 2sec-17-shot SKS cheat article.  
  <https://www.gamersky.com/zl/201709/955285_2.shtml>
- `[generic-anticheat | low]` Steam Community discussion thread (Simplified Chinese locale) for Friday the 13th game, anti-cheat related.  
  <https://steamcommunity.com/app/438740/discussions/0/1621724915782779357/?l=schinese>
- `[kernel-driver-dev | low]` Pediy notes analyzing kernel reload, page 5.  
  <https://bbs.pediy.com/thread-270049.htm>
- `[kernel-driver-dev | low]` Pediy kernel driver development primer on RtlCopyUnicodeString and string compare primitives.  
  <https://bbs.pediy.com/thread-271226.htm>
- `[kernel-driver-dev | low]` CSDN blog on rewriting the PCI-1723 driver under RTX real-time system to bypass WDM for hardware pass-through.  
  <https://blog.csdn.net/z20230508/article/details/139004396>
- `[meta-tool-reference | low]` r0ysue's OSG translation team repo hosting Chinese translations of mobile/Android security reversing guides.  
  <https://github.com/r0ysue/OSG-TranslationTeam>
- `[vanguard-reverse | low]` Zhihu blog: Valorant Vanguard crash/error troubleshooting with hardcore optimization tips.  
  <https://zhuanlan.zhihu.com/p/58252065>
- `[vanguard-reverse | low]` Zhihu blog on Valorant VAN error-code fixes after the 8.15 patch.  
  <https://zhuanlan.zhihu.com/p/90926505>
- `[vanguard-reverse | low]` Zhihu Q&A on LoL PBE Vanguard VAN57 error and vgc service checks.  
  <https://www.zhihu.com/question/2036175988502045133>
- `[vanguard-reverse | low]` CSDN blog on Valorant crash fixes using sc delete vgc/vgk and Vanguard reinstall.  
  <https://blog.csdn.net/weixin_28881787/article/details/112720680>
- `[vanguard-reverse | low]` Baidu Tieba Riot Vanguard uninstall/reinstall tutorial.  
  <https://tieba.baidu.com/p/8053518610>
- `[vanguard-reverse | low]` Baidu Tieba Valorant thread about Vanguard high CPU usage (80%+) with a CPU-affinity workaround.  
  <https://tieba.baidu.com/p/9254877106>
- `[vanguard-reverse | low]` Baidu Tieba Razer bar thread on Razer Synapse vs Vanguard conflict with Rzcommon.sys flagged on Viper V2 Pro driver.  
  <https://tieba.baidu.com/p/8473794727>
- `[windows-internals | low]` Kanxue Windows kernel RE tutorial on PTE self-mapping and MmIsAddressValidEx.  
  <https://bbs.kanxue.com/thread-291930.htm>
- `[windows-internals | low]` Pediy 10-step KiSystemCall64 syscall path reverse covering GS swap, SMAP, and SSDT dispatch.  
  <https://bbs.pediy.com/thread-218460.htm>
- `[windows-internals | low]` Pediy primer on Windows user-to-kernel IRP and device-object communication.  
  <https://bbs.pediy.com/thread-223667.htm>
- `[windows-internals | low]` Pediy HEVD stack overflow kernel exploit walkthrough.  
  <https://bbs.pediy.com/thread-230300.htm>
- `[cheat-dev-general | adjacent]` JingYi forum attachment subdomain index page.  
  <https://att.ijingyi.com/forum.php>
- `[cheat-dev-general | adjacent]` NodeSeek post requesting help downloading an attachment from JingYi forum.  
  <https://www.nodeseek.com/post-490431-1>
- `[dma-hardware | adjacent]` CSDN blog explaining DMA working principles — address/data cycles and I/O applications.  
  <https://blog.csdn.net/u010711495/article/details/119075935>
- `[dma-hardware | adjacent]` CSDN blog post explaining DMA vs RDMA memory access technologies and their distinctions.  
  <https://blog.csdn.net/weixin_29189987/article/details/166299688>
- `[dma-hardware | adjacent]` CSDN blog on Linux DMA driver internals covering bus/physical/virtual address translation.  
  <https://blog.csdn.net/yundanfengqing_nuc/article/details/82992367>
- `[dma-hardware | adjacent]` CSDN blog detailing memory DMA and device memory control with PCIe endpoint DMA to DRAM flow.  
  <https://blog.csdn.net/weixin_39094034/article/details/127602672>
- `[dma-hardware | adjacent]` CSDN intro blog on DMA covering virtual vs physical addressing tradeoffs.  
  <https://blog.csdn.net/nameAlreadyExist/article/details/149087475>
- `[dma-hardware | adjacent]` Cnblogs post on DMA coherency theory and CPU/device memory view practice.  
  <https://www.cnblogs.com/utest2025/p/23804839>
- `[dma-hardware | adjacent]` Cnblogs article on DMA and PCIe DMA applications including direct physical memory R/W.  
  <https://www.cnblogs.com/worktile/articles/18975698>
- `[dma-hardware | adjacent]` Cnblogs post on RDMA memory addressing basics including bus/DMA addresses and RC/EP R/W.  
  <https://www.cnblogs.com/utest2025/p/23768748>
- `[dma-hardware | adjacent]` Cnblogs guide to Linux 5.15.148 DMA API and cache-coherence APIs.  
  <https://www.cnblogs.com/32bin/p/23200570>
- `[hwid-spoof | adjacent]` Zhihu blog on Microsoft blocking Windows digital activation HWID submission via legacy-upgrade channel.  
  <https://zhuanlan.zhihu.com/p/1974916977001784027>
- `[hwid-spoof | adjacent]` Zhihu blog explaining HWID activation tools exploiting Win7/8 to 10 upgrade loophole being blocked by MS.  
  <https://zhuanlan.zhihu.com/p/1977472998815597053>
- `[hwid-spoof | adjacent]` Zhihu blog: Microsoft Activation Scripts MAS technical manual covering gatherosstate.exe HWID generation and GenuineTicket.xml flow.  
  <https://zhuanlan.zhihu.com/p/2036014959386177982>
- `[hwid-spoof | adjacent]` Zhihu blog on Windows/Office activation principles with gatherosstate HWID algorithm reversed for offline generation.  
  <https://zhuanlan.zhihu.com/p/2094875351163970711>
- `[hwid-spoof | adjacent]` CSDN blog introducing MAS activator and HWID as a permanent hardware-ID activation option.  
  <https://blog.csdn.net/weixin_39847034/article/details/111528336>
- `[windows-internals | adjacent]` CSDN blog explaining an LSA protection bypass attack technique on Windows.  
  <https://blog.csdn.net/youzhangjing_/article/details/132174782>
- `[meta-tool-reference | off-topic]` ChinaZ friend-link query result for bbs.ijingyi.com.  
  <https://link.chinaz.com/bbs.ijingyi.com>
- `[meta-tool-reference | off-topic]` Junyi directory site info page for bbs.ijingyi.com.  
  <https://junyi.tryoe.com/siteinfo/297294>
- `[windows-internals | off-topic]` CSDN blog on dynamically modifying the volume label of mapped network drives in Windows.  
  <https://blog.csdn.net/weixin_43778179/article/details/134146028>

### Russian  _(n=295)_

- `[aimbot-esp | high]` Lolz.live thread on Sunone_aimbot_cpp AI/CV aimbot trained on 50k+ images across Fortnite, CS2, Warface and more.  
  <https://lolz.live/threads/7645778/>
- `[battleye-reverse | high]` Habr article analyzing BattlEye shellcode internals and kernel anti-cheat trends (Russian).  
  <https://habr.com/ru/post/484420>
- `[battleye-reverse | high]` yougame.biz BattlEye tag index — BEDaisy.sys dump, APC+kernel MM injector, mouclass ring buffer injection threads.  
  <https://yougame.biz/tags/battleye/>
- `[battleye-reverse | high]` Habr reverse-engineering writeup of BattlEye covering BEService/BEServer/BEDaisy/BEClient architecture, shellcode dump, and report types.  
  <https://habr.com/ru/articles/483068/>
- `[battleye-reverse | high]` Habr article on changes in BattlEye and bypass methods: 7-Zip integrity bypass, hypervisor detection in BEClient2, pseudo-C recreation.  
  <https://habr.com/ru/articles/484420/>
- `[battleye-reverse | high]` AnonymCheats Russian cheat forum thread on bypassing BattlEye via emulator and callback emu.  
  <https://anonymcheats.ru/threads/obkhod-be.814/>
- `[battleye-reverse | high]` YouGame.biz tag index aggregating threads on BattlEye bypass techniques.  
  <https://yougame.biz/tags/bypass-battleye/>
- `[byovd-kernel | high]` yougame.biz Russian thread on EAC vs DSE bypass explaining why g_CiOptions/CiValidateImageHeader patching is detected via PsLoadedModuleList.  
  <https://yougame.biz/threads/42423/>
- `[cheat-market | high]` yougame.biz tag index for 'buy Fortnite cheat' listings — cheat marketplace.  
  <https://yougame.biz/tags/kupit-chit-dlja-fortnite/>
- `[dma-firmware | high]` GameBreaker product page for Bleak private EAC DMA firmware targeting Rust and Fortnite.  
  <https://gamebreaker.ru/cheat/bleak-eac-dma-firmware>
- `[dma-hardware | high]` YouGame.biz vendor thread for Direct — a Read-Only DMA Fortnite cheat with ESP/AIM and Kmbox support on Win10/11.  
  <https://yougame.biz/threads/345221/>
- `[dma-hardware | high]` YouGame.biz subforum index for Fortnite DMA cheats, KMBox/Makcu, DMA cards and firmware.  
  <https://yougame.biz/forums/1432/>
- `[dma-hardware | high]` YouGame.biz vendor thread for FBI private DMA Fortnite cheat with Kmbox/KmboxNET/PicoW support bypassing EAC and BE.  
  <https://yougame.biz/threads/309585/>
- `[dma-hardware | high]` YouGame.biz Hardware DMA FAQ thread covering Fortnite, Valorant, CS2, EFT, Rust, Apex, R6 and KmBox B Pro recommendation.  
  <https://yougame.biz/threads/376242/>
- `[eac-reverse | high]` anonymcheats.ru Russian thread on EAC anti-cheat bypass (install/uninstall trick) that works in some games.  
  <https://anonymcheats.ru/threads/obkhod-antichita-eac-rabotayet-no-ne-vezde.217/>
- `[eac-reverse | high]` hells-hack.com Russian tutorial on disabling EAC via Settings.json trick.  
  <https://hells-hack.com/cheat-tutorials-and-guides/12650-tutorial-kak-otkljuchit-antichit-eac-prostoj-sposob.html>
- `[eac-reverse | high]` yougame.biz Russian forum thread on EAC.sys kernel RE / BattlEye / spoofer work.  
  <https://yougame.biz/threads/377436/>
- `[eac-reverse | high]` yougame.biz Russian thread on EAC / BattlEye kernel reverse and spoofers.  
  <https://yougame.biz/threads/350739/>
- `[eac-reverse | high]` yougame.biz Russian thread 'Обходи EAC как бабочка' — older EAC bypass guide using Cheat Engine Stealth Mode plus CE_Bypass.sys kernel R/W driver.  
  <https://yougame.biz/threads/349525/>
- `[eac-reverse | high]` yougame.biz Russian analysis of EAC kernel-mode Win32k screenshot capture detection with EacJumpThunk obfuscation.  
  <https://yougame.biz/threads/377815/>
- `[eac-reverse | high]` yougame.biz Russian thread on EAC-related kernel reverse engineering (EacJumpThunk / EOS sys).  
  <https://yougame.biz/threads/378293/>
- `[eac-reverse | high]` yougame.biz Russian thread on Fortnite/Rust EAC update causing BSOD 0xD1 in EasyAntiCheat_EOS.sys on custom SVM hypervisors.  
  <https://yougame.biz/threads/377199/>
- `[eac-reverse | high]` yougame.biz Russian thread releasing leaked kernel driver source and mapper for Rust external cheat with IOCTL 0x300-0x350 MmCopyMemory RPM.  
  <https://yougame.biz/threads/377164/>
- `[eac-reverse | high]` YouGame.biz Russian thread on EAC bypass using kdmapper + DirectIo64.sys pre-EAC load with renamed NtGdiDdDDINetDispGetNextChunkInfo hook.  
  <https://yougame.biz/threads/277360/>
- `[eac-reverse | high]` YouGame.biz thread on bypassing EAC DSE via Cheat Engine attached to EAC process, patching KERNELBASE WakeConditionVariable.  
  <https://yougame.biz/threads/345563/>
- `[eac-reverse | high]` anonymcheats.ru thread on bypassing EAC on pirated/cracked game builds.  
  <https://anonymcheats.ru/threads/kak-oboiti-eac-na-piratke.1087/>
- `[eac-reverse | high]` yougame.biz thread on bypassing external EAC and BattlEye via Windows address sanitization abuse (kernel pool + TlsGetValue hook).  
  <https://yougame.biz/threads/55252/>
- `[fortnite-direct | high]` yougame.biz Russian forum thread on Fortnite cheats/spoofers with .sys driver reversal content.  
  <https://yougame.biz/threads/380831/>
- `[fortnite-direct | high]` yougame.biz Russian forum thread on Fortnite cheats or spoofer driver reversal.  
  <https://yougame.biz/threads/399953/>
- `[fortnite-direct | high]` yougame.biz tag index for Fortnite cheats threads.  
  <https://yougame.biz/tags/chity-fortnajt/>
- `[fortnite-direct | high]` yougame.biz tag index aggregating Fortnite-tagged threads.  
  <https://yougame.biz/tags/fortnite/>
- `[fortnite-direct | high]` yougame.biz subforum 698 index — Fortnite cheats/spoofers section.  
  <https://yougame.biz/forums/698/>
- `[fortnite-direct | high]` Zelenka/Lolz Russian forum thread in Fortnite cheats subforum.  
  <https://zelenka.guru/threads/2635523/>
- `[fortnite-direct | high]` SecurityLab.ru Russian news coverage of EAC v2 Linux support for Fortnite.  
  <https://www.securitylab.ru/news/578866.php>
- `[fortnite-direct | high]` AndreyEx Russian article on Fortnite becoming available on Linux via EAC v2.  
  <https://andreyex.ru/programmnoe-obespechenie/fortnite-nakonets-stala-dostupna-na-linux-blagodarya-novoj-versii-easy-anti-cheat-v2/>
- `[fortnite-direct | high]` kknights.com Russian article on Bazzite Linux distro update enabling EAC v2 and Fortnite beta.  
  <https://kknights.com/posts/7045-bazzite-vypustila-srochnoe-obnovlenie-dlia-podderzhki-easy-anti-cheat-v2-i-beta-versii-fortnite-na-linux>
- `[fortnite-direct | high]` PlayGround.ru Russian news on Fortnite reaching Linux beta with EAC v2 (some devices unsupported).  
  <https://www.playground.ru/fortnite/news/fortnite_nakonets_to_stala_dostupna_na_linux_v_beta_rezhime_no_nekotorye_ustrojstva_ostalis_za_bortom-1895901>
- `[fortnite-direct | high]` Notebookcheck Russian article on Fortnite Linux beta via EAC v2, excluding Steam Deck.  
  <https://notebookcheck-ru.com/V-Fortnite-teper-mozhno-igrat-na-Linux-v-beta-versii-no-ne-na-Steam-Deck.1466174.0.html>
- `[fortnite-direct | high]` linux.org.ru news post on Fortnite Linux support via EAC v2.  
  <https://www.linux.org.ru/news/games/18434431>
- `[fortnite-direct | high]` Russian news article covering Fortnite Linux beta via EasyAntiCheat v2.  
  <https://kod.ru/fortnite-linux-eac-beta>
- `[fortnite-direct | high]` Russian Hardwareluxx news article on Epic opening Fortnite to Linux via EAC v2.  
  <https://hardwareluxx.ru/news/software/spiele/61000-proryv-dlya-igr-pod-linux-epic-games-otkryla-dostup-k-fortnite-blagodarya-easy-anti-cheat-v2.html>
- `[fortnite-direct | high]` cheat-master.ru thread on RING-1 private Fortnite cheat with spoofer.  
  <https://cheat-master.ru/forum/295-770895-1>
- `[fortnite-direct | high]` cheat-master.ru thread on AHK aim / Fortnite cheat release.  
  <https://cheat-master.ru/forum/232-774867-1>
- `[fortnite-direct | high]` yougame Fortnite tag page aggregating Fortnite-specific cheat and dumping threads.  
  <https://yougame.biz/tags/fortnajt/>
- `[fortnite-direct | high]` yougame Fortnite 14.60 Alea custom AC thread on KsDumper 17MB truncated dump problem.  
  <https://yougame.biz/threads/269613/>
- `[fortnite-direct | high]` Lolz.live Russian Fortnite subforum with Nov 2026 posts including a teleport cheat question.  
  <https://lolz.live/forums/1000/>
- `[fortnite-direct | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-794428.  
  <https://cheat-master.ru/forum/20-794428-1>
- `[fortnite-direct | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-783412.  
  <https://cheat-master.ru/forum/20-783412-1>
- `[fortnite-direct | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-798130.  
  <http://cheat-master.ru/forum/20-798130-1>
- `[fortnite-direct | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-789015.  
  <https://cheat-master.ru/forum/20-789015-1>
- `[fortnite-direct | high]` Cheat-Master.ru Fortnite scripts subforum thread 20-798185.  
  <https://cheat-master.ru/forum/20-798185-1>
- `[fortnite-direct | high]` anonymcheats.ru article thread on removing EAC Fortnite HWID bans using TMAC v6 MAC spoofing.  
  <https://anonymcheats.ru/threads/snimayem-bany-po-zhelezu-eac-fortnite.732/>
- `[fortnite-direct | high]` ProCheat Fortnite cheats vendor catalog page listing private Fortnite cheats from 239 rub.  
  <https://procheat.pro/chity-na-fortnite>
- `[generic-anticheat | high]` yougame.biz main anti-cheat bypass subforum covering EAC, BattlEye, FACEIT AC, DMA, and HWID spoofer discussion.  
  <https://yougame.biz/forums/1303/>
- `[hwid-spoof | high]` yougame.biz tag index aggregating threads tagged Fortnite spoofer (HWID bypass).  
  <https://yougame.biz/tags/spoofer-fortnite/>
- `[hwid-spoof | high]` anonymcheats.ru Russian thread sharing a free HWID spoofer for various games.  
  <https://anonymcheats.ru/threads/besplatnyi-spufer-dlya-raznykh-igr.3/>
- `[hwid-spoof | high]` wizecheats.ru commercial HWID spoofer product page.  
  <https://wizecheats.ru/spoofer-hwid>
- `[hwid-spoof | high]` yougame.biz vendor thread for Xernel kernel HWID spoofer from $6 supporting EAC/BattlEye/Ricochet/VAC on Fortnite/Rust/EFT/Apex.  
  <https://yougame.biz/threads/393562/>
- `[hwid-spoof | high]` yougame.biz spoofer-eac tag index listing EAC-targeted HWID spoofer threads.  
  <https://yougame.biz/tags/spoofer-eac/>
- `[hwid-spoof | high]` yougame.biz subforum 1292 — HWID spoofer section covering EAC/BE/Ricochet kernel spoofers.  
  <https://yougame.biz/forums/1292/>
- `[hwid-spoof | high]` BHF thread on bypassing EAC Steam hardware ban persistence after format/reinstall.  
  <https://bhf.io/threads/445111/>
- `[hwid-spoof | high]` BHF Russian thread on persisting EAC hardware ban after format/reinstall on Steam.  
  <https://bhf.io/threads/478026/>
- `[hwid-spoof | high]` Evicted RU article explaining Fortnite HWID ban duration and spoofer usage.  
  <https://evicted.wtf/ru/page-53-ban-po-zhelezu-v-fortnite>
- `[hwid-spoof | high]` ForgeCheats RU blog on Fortnite Epic account vs HWID bans and when a spoofer is needed.  
  <https://forgecheats.com/ru/blog/epic-akkaunt-hwid-ban-fortnite/>
- `[hwid-spoof | high]` ForgeCheats product page for UBGG permanent HWID spoofer covering EAC/BE/VGK/Ricochet/ACE/Faceit.  
  <https://forgecheats.com/ru/game/hwid-spoofer/ubgg/>
- `[hwid-spoof | high]` ForgeCheats product page for Tetracyclyne USB-booted EAC/BattlEye spoofer.  
  <https://forgecheats.com/ru/game/hwid-spoofer/tetracyclyne-eac-be-spoofer/>
- `[kernel-driver-dev | high]` yougame.biz kernel tag index — threads on EAC VM analysis, mouclass injection, EOS IOCTL/MBA reverse, vulnerable driver packs.  
  <https://yougame.biz/tags/kernel/>
- `[kernel-driver-dev | high]` yougame.biz Russian thread releasing kWalk source — stealth R/W via manual page table walk and MDL remap with zero-offset auto-resolver on Win 21H2+.  
  <https://yougame.biz/threads/379706/>
- `[kmbox | high]` YouGame.biz thread comparing KMBox NET, B+ Pro, Makcu pass-through and Pico DIY input emulators for DMA cheats.  
  <https://yougame.biz/threads/344297/>
- `[offset-dumper | high]` yougame offsets tag page including Fortnite 14.60 Alea plus KsDumper partial-dump thread.  
  <https://yougame.biz/tags/offsety/>
- `[ue4-ue5-reversing | high]` yougame tutorial thread 'Writing an Unreal Engine 5 cheat part 1' noting KsDumper for EAC kernel-protected games.  
  <https://yougame.biz/threads/340743/>
- `[aimbot-esp | medium]` YouGame.biz DragonHack NAIM V3.0 neural-net cheat vendor thread for Rust, Fortnite and Warface recommending KmBox NET.  
  <https://yougame.biz/threads/346736/>
- `[aimbot-esp | medium]` Habr article on building aimbot/trigger/no-recoil/no-spread cheats and client-side AC memory checks.  
  <https://habr.com/ru/articles/1098572/>
- `[anti-vm | medium]` Habr comments on hiding VM from anti-cheat via CPU flags, OEM ids, BIOS tweaks and registry edits.  
  <https://habr.com/ru/post/322486/comments>
- `[battleye-reverse | medium]` Habr Russian-language article on BattlEye shellcode internals and kernel anti-cheat techniques.  
  <https://habr.com/ru/post/553210>
- `[battleye-reverse | medium]` Habr Russian post covering BattlEye kernel anti-cheat internals and reverse engineering.  
  <https://habr.com/ru/post/483068>
- `[battleye-reverse | medium]` Habr Russian article analyzing BattlEye shellcode and kernel anti-cheat internals.  
  <https://habr.com/ru/articles/832300>
- `[battleye-reverse | medium]` Russian yougame thread on a driver-only BattlEye injector using PhysicalMemory alloc/RW and SystemThread to overwrite a one-shot function.  
  <https://yougame.biz/threads/135751/>
- `[battleye-reverse | medium]` Comments on Habr BattlEye reverse article discussing Type-1 hypervisor to hide from BE and VMware ban.  
  <https://habr.com/ru/articles/483068/comments/>
- `[battleye-reverse | medium]` Habr article on reversing BattlEye packet encryption (VMProtect, RSA+AES) with comments on hypervisor hiding.  
  <https://habr.com/ru/articles/1038630/>
- `[battleye-reverse | medium]` Habr Q&A thread related to BattlEye changes and bypass techniques.  
  <https://qna.habr.com/q/1410972>
- `[battleye-reverse | medium]` 4cheat.org older PUBG BattlEye bypass injector thread also claiming VAC/EAC/ESEA support.  
  <https://4cheat.org/threads/%D0%9E%D0%B1%D1%85%D0%BE%D0%B4-batleye-pubg-bypass-batleye-%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%B0%D0%B5%D1%82-%D1%81-chams.204401/>
- `[battleye-reverse | medium]` Pikabu story on Escape from Tarkov BattlEye unban process and VPN/macro/radar pitfalls.  
  <https://pikabu.ru/story/razban_v_tarkove__escape_from_tarkov__tolko_chestnyim_igrokam_8431158>
- `[battleye-reverse | medium]` War Thunder Russian forum thread discussing BattlEye anti-cheat behavior.  
  <https://forum.warthunder.ru/t/antichit-battleye/82851>
- `[battleye-reverse | medium]` Mail.ru Q&A asking how to bypass BattlEye referencing kernel-level approaches and paid subscriptions.  
  <https://otvet.mail.ru/question/269708678>
- `[byovd-kernel | medium]` Habr article on an Nvidia driver writeup relevant to EAC-adjacent kernel techniques.  
  <https://habr.com/ru/amp/publications/1106750/>
- `[byovd-kernel | medium]` Xakep article on Microsoft accidentally WHQL-signing Netfilter driver used by Chinese game cheat/location-spoof crews.  
  <https://xakep.ru/2021/06/29/netfilter/>
- `[byovd-kernel | medium]` Habr comments thread on vulnerable Gigabyte drivers being used for BYOVD ring0 access.  
  <https://habr.com/ru/news/487642/comments/>
- `[byovd-kernel | medium]` Habr article on hackers installing vulnerable Gigabyte drivers for BYOVD ring0 access.  
  <https://habr.com/ru/articles/1112714/>
- `[byovd-kernel | medium]` Kaspersky Habr article on Kernel-Bridge C++17 framework for ring0 access via APC/ObPs callbacks and unsigned driver loading.  
  <https://habr.com/ru/companies/kaspersky/articles/693840/>
- `[byovd-kernel | medium]` Habr news item on attackers abusing vulnerable signed Gigabyte drivers for ring0 access (BYOVD).  
  <https://habr.com/ru/news/893730/>
- `[byovd-kernel | medium]` Habr news on Windows blocking vulnerable drivers (HVCI, BYOVD, mhyprot2.sys in corp attacks).  
  <https://habr.com/ru/news/855130/>
- `[byovd-kernel | medium]` Habr ESET article analyzing signed game driver abused as Ring-0 backdoor via DeviceIoControl.  
  <https://habr.com/ru/companies/eset/articles/310950/>
- `[byovd-kernel | medium]` Steam guide on 2025 Ring0 kernel driver cheats versus EAC/BE/Vanguard/FACEIT.  
  <https://steamcommunity.com/sharedfiles/filedetails/?id=3490104867>
- `[cheat-dev-general | medium]` yougame subforum index for cheat development/releases including Fortnite cheat source and driver threads.  
  <https://yougame.biz/forums/909/>
- `[cheat-dev-general | medium]` BHF multi-page thread (page 2) on cheat development / anti-cheat bypass topic.  
  <https://bhf.io/threads/354832/page-2>
- `[cheat-dev-general | medium]` BHF long-running thread (page 12) in cheat scene / anti-cheat bypass discussion.  
  <https://bhf.io/threads/54525/page-12>
- `[cheat-dev-general | medium]` Cheat-Master.ru forum subforum index page 295.  
  <http://cheat-master.ru/forum/295>
- `[cheat-dev-general | medium]` Cheat-Master.ru forum thread 287-756168 in private cheats subforum.  
  <https://cheat-master.ru/forum/287-756168-1>
- `[cheat-dev-general | medium]` GameBreaker beginner blog explaining external, internal, kernel, DMA cheats and BYOVD.  
  <https://gamebreaker.ru/blog/chity-v-igrah-chto-eto-i-kak-oni-rabotayut>
- `[cheat-dev-general | medium]` Habr technical teardown of CS2 cheat software internals.  
  <https://habr.com/ru/post/1012168>
- `[cheat-dev-general | medium]` Ring-1.io Russian/CIS anti-cheat reversing community portal front page.  
  <https://ring-1.io/>
- `[cheat-market | medium]` Zelenka/Lolz Russian forum root — cheat and account marketplace.  
  <https://zelenka.guru/>
- `[cheat-market | medium]` YouGame.biz forum root — Russian cheat marketplace index covering Fortnite DMA, KMBox/Makcu and DMA firmware subforums.  
  <https://yougame.biz/>
- `[cheat-market | medium]` Lolz.live (Lolzteam) Russian social engineering forum root index.  
  <https://lolz.live/>
- `[cheat-market | medium]` Lolz.live main social-engineering forum index containing Fortnite cheats/guides subsections.  
  <https://lolz.live/forums/9/>
- `[cheat-market | medium]` Lolz.live Freebies subforum index with Fortnite cheats and guides categories.  
  <https://lolz.live/forums/790>
- `[cheat-market | medium]` Lolz.live EFT: Arena subforum discussion/cheats category page.  
  <https://lolz.live/forums/1036/>
- `[cheat-market | medium]` BHF thread on paid cheat installation naming Inuria/Rectvar/Iwebz with HWID/IP ban warnings.  
  <https://bhf.io/threads/524867/>
- `[cheat-market | medium]` Cheat-Master.ru private Rust cheat thread with EAC bypass and built-in HWID spoofer.  
  <https://cheat-master.ru/forum/232-761137-1>
- `[cheat-market | medium]` Cheat-Master.ru Ring1 EFT cheat thread, BattlEye undetected with static HWID spoofer.  
  <https://cheat-master.ru/forum/232-785194-1>
- `[cheat-market | medium]` Cheat-Master.ru private Rust cheat thread with EAC bypass and HWID spoofer features.  
  <https://cheat-master.ru/forum/315-794840-1>
- `[cheat-market | medium]` Cheat-Master.ru RageMP lag switch cheat thread (wallbangs via desync).  
  <https://cheat-master.ru/forum/184-797709-1>
- `[cheat-market | medium]` anonymcheats.ru AYE CHEAT v2345 undetected thread (non-EAC game).  
  <https://anonymcheats.ru/threads/aye-cheat-v2345-no-eac.421/>
- `[cheat-seller | medium]` ProCheat Arcane developer vendor page selling multi-game cheats including Fortnite.  
  <https://procheat.pro/developer/arcane>
- `[cheat-seller | medium]` ProCheat vendor page for Crooked Arms developer selling EFT/DayZ/CoD private cheats.  
  <https://procheat.pro/developer/crooked-arms>
- `[disk-serial-spoof | medium]` Habr Q&A about PD Downforce HDD serial spoofer for Warface/CrossFire on ccboot clubs.  
  <https://qna.habr.com/q/385659>
- `[dma-firmware | medium]` GameBreaker Valorant cheats page listing DMA firmware VGK IOMMU bypass products.  
  <https://gamebreaker.ru/game/valorant>
- `[dma-hardware | medium]` Habr article taxonomizing CS2 cheat software into usermode/kernelmode/DMA with 2-PC DMA pipeline.  
  <https://habr.com/ru/articles/1012168/>
- `[dma-hardware | medium]` Habr comments thread on why cheaters still win, discussing $400 DMA kits and streamer radar setups.  
  <https://habr.com/ru/companies/ggsel/articles/970172/comments/>
- `[dma-hardware | medium]` Russian Xakep article on DamageCard DMA attack hardware.  
  <https://xakep.ru/2024/12/04/damagecard/>
- `[eac-reverse | medium]` Habr Selectel article on CachyOS 261122 with EAC v2 Linux kernel module linux-cachyos-eac, SecureBoot/TPM/IOMMU.  
  <https://habr.com/ru/companies/selectel/articles/1111834/>
- `[eac-reverse | medium]` Habr article on modded NVIDIA driver for Frankenstein cards bypassing NVI2 and WDDM 3.2 while keeping EAC/BE signature checks happy.  
  <https://habr.com/ru/articles/1106750/>
- `[eac-reverse | medium]` Habr news on Epic Games releasing EAC for Linux/macOS via Wine/Proton with Steam Deck support.  
  <https://habr.com/ru/news/580014/>
- `[eac-reverse | medium]` Habr article announcing EAC becoming free as part of Epic Online Services, with criticism over false bans.  
  <https://habr.com/ru/post/564224>
- `[eac-reverse | medium]` Russian anonymcheats.ru thread on bypassing EAC in Rust via Alkad kernel injector.  
  <https://anonymcheats.ru/threads/obkhod-antichita-eac-na-rust-alkad.359/>
- `[eac-reverse | medium]` 4cheat.org COLA Apex cheat thread advertising full EAC and HWID bypass with tiered pricing.  
  <https://4cheat.org/threads/%F0%9F%94%A5cola-new-apex-cheat%F0%9F%94%A5-rage-legit-100-bypass-eac-hwid.266100/>
- `[eac-reverse | medium]` Russian article on EAC and BattlEye adding Proton/Steam Deck support via dev portal.  
  <https://andreyex.ru/linux/perspektivy-steam-deck-povysilis-blagodarya-podderzhke-eac-i-battleye/>
- `[eac-reverse | medium]` Steam Russian-speaking forum thread on EasyAntiCheat error 20006 Fortnite driver rename.  
  <https://steamcommunity.com/discussions/forum/26/4625854060009899730/>
- `[eac-reverse | medium]` Russian blog troubleshooting EAC Rust driver signature testsigning bcdedit workaround.  
  <https://steamshared.ru/drayvery/easyanticheat-ne-mozet-byt-zapushhena-pri-otklyucennoi-obyazatelnoi-proverki-podpisi-draiverov-rust>
- `[eac-reverse | medium]` Russian blog article explaining EasyAntiCheat with driver signature troubleshooting workarounds.  
  <https://list-name.ru/it/easyanticheat.html>
- `[faceit-ac | medium]` Habr guide on fixing FACEIT Anti-Cheat errors requiring VBS/HVCI, IOMMU and hypervisorlaunchtype auto.  
  <https://habr.com/ru/companies/paybeam/articles/1009386/>
- `[faceit-ac | medium]` Russian kod.ru article on FACEIT anti-cheat issues and matchmaking problems.  
  <https://kod.ru/problemy-s-faceit>
- `[faceit-ac | medium]` CS2 Steam forum thread helping with FACEIT anti-cheat error.  
  <https://steamcommunity.com/app/730/discussions/0/595161023680584387/>
- `[game-reversing-general | medium]` Xakep.ru 2019 primer on game hacking techniques.  
  <https://xakep.ru/2019/04/11/games-hacking/>
- `[game-reversing-general | medium]` Xakep.ru 2019 part-2 primer on game hacking techniques.  
  <https://xakep.ru/2019/05/06/games-hacking-2/>
- `[game-reversing-general | medium]` yougame.biz reverse-engineering tag index (page 2) listing threads including EAC UserMode x86 reversal, NMI bypass, EOS.sys init.  
  <https://yougame.biz/tags/reverse-engineering/page-2>
- `[game-reversing-general | medium]` yougame Game RE / IDA Pro subforum — core reversing discussion hub.  
  <https://yougame.biz/threads/265942/>
- `[game-reversing-general | medium]` XSS.is Russian exploit-dev, malware, cracking and reversing forum onion mirror with cheat/game reversing sections.  
  <http://xssforumv3isucukbxhdhwz67hoa5e2voakcfkuieq4ch257vsburuid.onion/>
- `[generic-anticheat | medium]` Habr Russian article on kernel anti-cheat trends and BattlEye-style driver analysis.  
  <https://habr.com/ru/post/688172>
- `[generic-anticheat | medium]` yougame.biz tag index for anti-cheat discussion threads.  
  <https://yougame.biz/tags/antichit/>
- `[generic-anticheat | medium]` Xakep.ru teardown of Genshin Impact mhypro2.sys anti-cheat driver.  
  <https://xakep.ru/2022/08/26/mhypro2-sys/>
- `[generic-anticheat | medium]` Xakep.ru 2024 writeup on bypassing a Unity-based anti-cheat.  
  <https://xakep.ru/2024/05/28/unity-anticheat-bypass/>
- `[generic-anticheat | medium]` Xakep.ru article analyzing a CVE in the AGuard anti-cheat driver.  
  <https://xakep.ru/2023/01/27/aguard-cve/>
- `[generic-anticheat | medium]` yougame.biz bypass tag index (archive page 4) listing older anti-cheat bypass threads.  
  <https://yougame.biz/tags/bypass/page-4>
- `[generic-anticheat | medium]` Habr comments on why anti-cheat blocks overclocking tools covering EAC Linux kernel driver, ring0 risks, MSR access.  
  <https://habr.com/ru/company/skillfactory/blog/552392/comments/>
- `[generic-anticheat | medium]` Habr article on Bottles 61.0 Wine wrapper with Eagle tool flagging EAC/BattlEye/Denuvo/Themida in Windows EXEs.  
  <https://habr.com/ru/articles/988924/>
- `[generic-anticheat | medium]` Habr article part 2 on cheating in games covering EAC memory scan, Vanguard hybrid, and VAC.  
  <https://habr.com/ru/companies/serverspace/articles/832858/>
- `[generic-anticheat | medium]` Habr Skillfactory article on why anti-cheat blocks overclocking/debugging tools.  
  <https://habr.com/ru/companies/skillfactory/articles/553210/>
- `[generic-anticheat | medium]` Xakep article on DIY Android game cheats, memory edits, and anti-cheat bypass.  
  <https://xakep.ru/2025/07/01/android-game-hacking/>
- `[generic-anticheat | medium]` Habr article comments on Steam's kernel anti-cheat disclosure policy.  
  <https://habr.com/ru/articles/875130/comments/>
- `[generic-anticheat | medium]` anonymcheats.ru anti-cheat bypass subforum landing page.  
  <https://anonymcheats.ru/forums/obkhod-antichitov.81/>
- `[generic-anticheat | medium]` MTS FogPlay troubleshooting guide for Easy Anti-Cheat error 30005 (CreateFile/CreateService).  
  <https://fogplay.mts.ru/blog/oshibka-easy-anti-cheat-30005/>
- `[generic-anticheat | medium]` Russian DTF blog post and comments on VRChat adding Easy Anti-Cheat with bypass discussion.  
  <https://dtf.ru/u/1922-lies-of-andrei-apanasik/1290835-v-vr-chat-dobavili-easy-anti-cheat-eac>
- `[generic-anticheat | medium]` Pikabu Aug 2025 writeup on BF6 Secure Boot anti-cheat bypass by disconnecting internet during check.  
  <https://pikabu.ru/story/obkhod_antichita_secure_boot_v_battlefield_6_primitiven__otklyuchenie_interneta_na_vremya_proverki_13058242>
- `[generic-anticheat | medium]` Russian coverage of Activision revealing Ricochet kernel anti-cheat driver for Call of Duty.  
  <https://andreyex.ru/igry/activision-raskryvaet-antichit-ricochet-dlya-call-of-duty/>
- `[generic-anticheat | medium]` Russian Xakep article on Ricochet CoD ban bug via memory signature griefing.  
  <https://xakep.ru/2024/10/21/ricochet-ban-bug/>
- `[generic-anticheat | medium]` Russian SecurityLab news item on Activision patching Ricochet ban bug.  
  <https://www.securitylab.ru/news/547919.php>
- `[generic-anticheat | medium]` Russian SecurityLab news on kernel anti-cheats (Vanguard/Javelin/EAC/BE) vs Linux/Proton.  
  <https://www.securitylab.ru/news/578269.php>
- `[hwid-spoof | medium]` anonymcheats.ru Russian cheat/spoofer forum index.  
  <https://anonymcheats.ru/>
- `[hwid-spoof | medium]` yougame.biz spoofer tag index (page 2) listing HWID spoofer threads including kernel-driver insta-ban discussion.  
  <https://yougame.biz/tags/spufer/page-2>
- `[hwid-spoof | medium]` YouGame.biz tag index aggregating spoofer threads including kernel HWID spoofers targeting EAC/BE/Ricochet/VAC.  
  <https://yougame.biz/tags/spoofer/>
- `[hwid-spoof | medium]` YouGame.biz Russian thread in the free spoofer subforum discussing carbonspoofer.lol, ubgg mureh driver leak, and KiTPM Kiwataka.  
  <https://yougame.biz/threads/373520/>
- `[hwid-spoof | medium]` YouGame.biz Russian thread on spoofer tooling for EAC-protected games.  
  <https://yougame.biz/threads/378376/>
- `[hwid-spoof | medium]` YouGame.biz Russian thread discussing a kernel HWID spoofer targeting ACE/EAC/BE for Arena Breakout, Rust and Fortnite.  
  <https://yougame.biz/threads/373713/>
- `[hwid-spoof | medium]` YouGame.biz vendor listing for Xernel private kernel spoofer covering EAC, BE, Valve and Ricochet.  
  <https://yougame.biz/threads/376721/>
- `[hwid-spoof | medium]` YouGame.biz HWID tag index aggregating Ultimate Spoofer, FiveM MatrixSpoofer, kernel MAC and MW2 IW4x spoofer threads.  
  <https://yougame.biz/tags/hwid/>
- `[hwid-spoof | medium]` YouGame.biz thread sharing a free HWID spoofer for Warzone 2 (Intel only) via external download.  
  <https://yougame.biz/threads/340451/>
- `[hwid-spoof | medium]` YouGame.biz thread releasing a Python Valorant cheat source combining Triggerbot, Instalock and HWID spoofer with GUI.  
  <https://yougame.biz/threads/338980/>
- `[hwid-spoof | medium]` YouGame.biz free spoofer thread referencing GitHub sr2echa/Monotone-HWID-Spoofer for War Thunder and Rust.  
  <https://yougame.biz/threads/120424/>
- `[hwid-spoof | medium]` YouGame.biz thread sharing stripped UNIHwid source (github.com/HEJlbCOH/UNIHwid) requiring KDMapper and WDK.  
  <https://yougame.biz/threads/333121/>
- `[hwid-spoof | medium]` YouGame.biz thread on a free PyLingual-decompiled Python HWID/GUID spoofer using winreg and pystyle.  
  <https://yougame.biz/threads/328804/>
- `[hwid-spoof | medium]` Cheat-Master.ru thread offering a standalone HWID spoofer for BattlEye/EAC games.  
  <https://cheat-master.ru/forum/50-720001-1>
- `[hwid-spoof | medium]` Cheat-Master.ru HackLab HWID spoofer thread spoofing SSD/HDD/BIOS/mobo/GPU/net until reboot.  
  <https://cheat-master.ru/forum/232-762804-1>
- `[hwid-spoof | medium]` Russian anonymcheats.ru spoofers subforum landing page listing free and paid HWID spoofers.  
  <https://anonymcheats.ru/forums/spufery.30/>
- `[hwid-spoof | medium]` Russian anonymcheats.ru request thread for an EAC/BattlEye spoofer with user download links.  
  <https://anonymcheats.ru/threads/eac-be-spufer.2320/>
- `[hwid-spoof | medium]` Paid Phoenix Spoofer listing on anonymcheats.ru targeting Apex/PUBG/Rust/R6S with BE+EAC support.  
  <https://anonymcheats.ru/threads/kupit-spufer-apex-pubg-rust-r6s-battle-eye-i-eac-spoofer.1506/>
- `[hwid-spoof | medium]` 2025 Russian spoofer guide on anonymcheats.ru for Rust (EAC) with pricing details.  
  <https://anonymcheats.ru/threads/spufer-dlya-igry-rust.17608/>
- `[hwid-spoof | medium]` anonymcheats.ru Q&A thread on availability of a working Escape From Tarkov BattlEye spoofer.  
  <https://anonymcheats.ru/threads/yest-li-rabochii-spufer-dlya-escape-from-tarkov.573/>
- `[hwid-spoof | medium]` Evicted RU guide on checking HWID bans in EFT, Fortnite and Valorant.  
  <https://evicted.wtf/ru/page-106-kak-proverit-ban-po-zhelezu>
- `[hwid-spoof | medium]` Habr Q&A on .NET cheat HWID cracking by emulating license server via hosts/localhost.  
  <https://qna.habr.com/q/376256>
- `[hwid-spoof | medium]` Habr Q&A on HWID ban bypass options including spoof, PC rename, Tor, and router tricks.  
  <https://qna.habr.com/q/512765>
- `[hwid-spoof | medium]` Habr article comment thread discussing kernel-mode HWID fetch and bypass techniques.  
  <https://habr.com/en/articles/123908/comments>
- `[hypervisor-bypass | medium]` Habr user TrueBers' comment history discussing hypervisor-layer cheats/AC, PatchGuard bypass, and DMA rigs.  
  <https://habr.com/ru/users/TrueBers/comments/?mobile=no>
- `[kernel-driver-dev | medium]` yougame.biz Russian Q&A thread on learning kernel driver development to bypass EAC in Rust, referencing UnknownCheats research.  
  <https://yougame.biz/threads/232087/>
- `[kernel-driver-dev | medium]` yougame tag page aggregating kernel driver releases, BYOVD and signed driver packs.  
  <https://yougame.biz/tags/draivery/>
- `[kernel-driver-dev | medium]` Habr article on Kernel-Bridge framework for Ring0 C++17 kernel dev with APC, ObPs callbacks, unsigned driver loading.  
  <https://habr.com/ru/articles/429198/>
- `[kernel-driver-dev | medium]` Habr article covering Kernel-Bridge framework details for Windows ring0 development.  
  <https://habr.com/ru/articles/527006/>
- `[kernel-driver-dev | medium]` Russian anonymcheats.ru Q&A thread on writing DLL injection logic inside a kernel driver.  
  <https://anonymcheats.ru/threads/kak-propisat-v-draivere-inzhekt-dllki.1021/>
- `[mac-spoof | medium]` YouGame.biz source-code thread by hex_cat on in-place NDIS_MINIPORT_BLOCK patching to defeat EAC/BE OID miniport MAC queries.  
  <https://yougame.biz/threads/398164/>
- `[mac-spoof | medium]` Russian yougame thread on router-level MAC change via OpenWrt UCI to evade Vanguard VAN 152/9003 detection.  
  <https://yougame.biz/threads/378170/>
- `[offset-dumper | medium]` yougame.biz dump tag index for memory-dumping and anti-cheat dump-bypass threads.  
  <https://yougame.biz/tags/dump/>
- `[offset-dumper | medium]` Zelenka thread on dumping Stalcraft via Scylla + KsDumper on Win11 with driver AC bypass yielding partial results.  
  <https://zelenka.guru/threads/3314660/>
- `[pcileech | medium]` Russian Xakep writeup on PCILeech $300 DMA device cracking FileVault2.  
  <https://xakep.ru/2016/12/16/pcileech/>
- `[ring0-mapper | medium]` Russian yougame thread releasing a personal kernel manual mapper with relocate/IAT/hidden alloc/static TLS, undetected 1+ year.  
  <https://yougame.biz/threads/372368/>
- `[tpm-spoof | medium]` YouGame.biz thread on bypassing Vanguard TPM 2.0 checks on Win11 via ACPI ID spoofing and a custom driver returning expected responses.  
  <https://yougame.biz/threads/314238/>
- `[tpm-spoof | medium]` Russian yougame thread on bypassing TPM 2.0 for Vanguard on unsupported Windows 11 via ACPI ID spoofing and a custom driver.  
  <https://yougame.biz/threads/79667/>
- `[triggerbot | medium]` YouGame.biz Python Valorant cheat source thread featuring color aimbot and UUID-replacement HWID spoofer.  
  <https://yougame.biz/threads/341229/>
- `[vac-anticheat | medium]` Habr article on CoD Ricochet false-ban investigation tied to ReFS filesystem.  
  <https://habr.com/ru/articles/929782/>
- `[vac-anticheat | medium]` Habr comments on CS2 checking AMD driver version for VAC, discussing PCIe DMA disguised as Wi-Fi.  
  <https://habr.com/ru/news/768708/comments/>
- `[vac-anticheat | medium]` Pikabu commentary on VAC evasion economics and private CS:GO cheats costing $150-500/month.  
  <https://pikabu.ru/story/pochemu_ne_banyat_chiterov_v_csgo_5720520>
- `[vac-anticheat | medium]` Habr Q&A on bypassing VAC with VMProtect/Themida/Enigma protectors.  
  <https://qna.habr.com/q/623013>
- `[vac-anticheat | medium]` Russian SecurityLab news on cheaters banning honest CS2 players via anti-cheat trap.  
  <https://www.securitylab.ru/news/578591.php>
- `[vanguard-reverse | medium]` YouGame.biz Part 2 guide on Vanguard Spoofer Rev 2 — Valorant HWID bypass without OS reinstall and new-account flow.  
  <https://yougame.biz/threads/369496/>
- `[vanguard-reverse | medium]` YouGame.biz Part 1 guide on Valorant HWID bypass using BIOS mods and MAC change for Vanguard.  
  <https://yougame.biz/threads/52281/>
- `[vanguard-reverse | medium]` Habr news article on Valorant Vanguard always-on driver versus EAC/BattlEye with Riot response.  
  <https://habr.com/ru/news/498148/>
- `[vanguard-reverse | medium]` Habr news item on Vanguard anti-cheat update allegedly bricking PCs via DMA firmware blocks.  
  <https://habr.com/ru/news/499690/>
- `[vanguard-reverse | medium]` Habr article on Valorant Vanguard tray toggle replacing the rename trick for vgk.sys.  
  <https://habr.com/ru/articles/1017654/>
- `[vanguard-reverse | medium]` Xakep article on UEFI DMA vulnerability in Gigabyte/MSI/Asus/ASRock boards blocked by Vanguard.  
  <https://xakep.ru/2025/12/22/uefi-bug/>
- `[vanguard-reverse | medium]` MTS FogPlay blog describing Vanguard On-Demand architecture and Windows attestation changes.  
  <https://fogplay.mts.ru/blog/antichit-vanguard-on-demand/>
- `[vanguard-reverse | medium]` Pikabu Nov 2024 article on Riot's $100K Vanguard bounty with DMA cheat undetectability commentary.  
  <https://pikabu.ru/story/riot_games_predlagaet_100000_za_vzlom_antichita_v_lol_i_valorant_12068096>
- `[vanguard-reverse | medium]` Russian SecurityLab news on LoL Vanguard kernel anti-cheat privacy backlash.  
  <https://www.securitylab.ru/news/571360.php>
- `[vanguard-reverse | medium]` Russian SecurityLab blog on used Ryzen 5800X3D triggering Vanguard hardware ban in Valorant.  
  <https://www.securitylab.ru/blog/personal/SimlpeHacker/363148.php>
- `[vanguard-reverse | medium]` Russian SecurityLab article on Vanguard Secure Boot / TPM 2.0 VAN 9003/9001 fixes.  
  <https://www.securitylab.ru/news/578590.php>
- `[account-market | low]` BHF 2018 vendor thread selling 400+ Fortnite keys.  
  <https://bhf.io/threads/32658/>
- `[account-market | low]` BHF uplay tag index listing Origin/Uplay/Fortnite combolist bases for credential stuffing.  
  <https://bhf.io/tags/uplay/page-2>
- `[account-market | low]` BHF vendor thread selling Xbox Fortnite Eon cosmetic account with 2000 Vbucks.  
  <https://bhf.io/threads/391646/>
- `[account-market | low]` BHF for-sale forum index where Fortnite VK group and account sales are listed.  
  <https://bhf.io/forums/prodazha-sale/page-1464?order=post_date&direction=asc>
- `[account-market | low]` BHF 2017 Fortnite key giveaway thread.  
  <https://bhf.io/threads/423831/>
- `[account-market | low]` BHF [P.K] Fortnite Project thread for skin/account checker.  
  <https://bhf.io/threads/482062/>
- `[aimbot-esp | low]` 4cheat.org Apex Legends cheats and guides subforum index.  
  <https://4cheat.org/forums/%D0%A7%D0%B8%D1%82%D1%8B-%D0%B8-%D0%B3%D0%B0%D0%B9%D0%B4%D1%8B-apex-legends.855/>
- `[aimbot-esp | low]` 4cheat.org Infinity internal Apex Legends cheat thread offering aim/ESP/loot/no-spread.  
  <https://4cheat.org/threads/undetetced-infinity-apex-legends-internal-cheat-%D0%90%D0%B8%D0%BC-%D0%B5%D1%81%D0%BF-%D0%BB%D1%83%D1%82-no-spread.234247/>
- `[battleye-reverse | low]` Steam Community discussion thread about BattlEye and a PUBG ban.  
  <https://steamcommunity.com/discussions/forum/26/1621726179562529581>
- `[battleye-reverse | low]` Steam Community Russian-language thread discussing a BattlEye issue.  
  <https://steamcommunity.com/discussions/forum/26/558746089593125656/?l=russian>
- `[byovd-kernel | low]` Habr article comments on Defender flagging WinRing0-based fan-control apps as HackTool.  
  <https://habr.com/ru/articles/550678/comments/>
- `[cheat-detection-research | low]` Pikabu story on Riot's anti-cheat team infiltrating cheater forums and mass banning LoL players.  
  <https://pikabu.ru/story/avtoryi_league_of_legends_poglumilis_nad_chiterami_5127478>
- `[cheat-dev-general | low]` Xakep.ru 2018 roundup of apps/tools for game hacking.  
  <https://xakep.ru/2018/12/04/apps4hack/>
- `[cheat-dev-general | low]` Russian anonymcheats.ru release thread for the free Instancy tool marked use-at-own-risk.  
  <https://anonymcheats.ru/threads/instancy-free.730/>
- `[cheat-dev-general | low]` 4cheaT forum root, Russian cheat development and marketplace index.  
  <https://4cheat.org/>
- `[cheat-dev-general | low]` cheat-master.ru GTA JayKoZa External Mod Menu 2.0.0 thread discussing DMA vs non-DMA cheat writing.  
  <https://cheat-master.ru/forum/179-615472-3>
- `[cheat-dev-general | low]` cheat-master.ru beginner glossary thread on cheat terminology.  
  <https://cheat-master.ru/forum/14-389877-1>
- `[cheat-dev-general | low]` cheat-master.ru SA:MP cheats FAQ thread describing cheat types.  
  <https://cheat-master.ru/forum/14-611586-1>
- `[cheat-dev-general | low]` cheat-master.ru SA:MP cheats and NOPs FAQ thread.  
  <https://cheat-master.ru/forum/50-684070-1>
- `[cheat-dev-general | low]` ProCheat glossary page defining cheat-scene terminology.  
  <https://procheat.pro/slovar>
- `[cheat-dev-general | low]` Pikabu longform on history of game cheating covering PunkBuster and VAC.  
  <https://pikabu.ru/story/chityi_i_chitkodyi_istoriya_chitinga_8560457>
- `[cheat-dev-general | low]` Pikabu Cheater/Cheats tag stream on anti-cheat policy psychology.  
  <https://pikabu.ru/tag/%D0%A7%D0%B8%D1%82%D0%B5%D1%80,%D0%A7%D0%B8%D1%82%D1%8B>
- `[cheat-dev-general | low]` Pikabu Online-games + Cheats tag aggregating motherboard-level anti-cheat commentary.  
  <https://pikabu.ru/tag/%D0%9E%D0%BD%D0%BB%D0%B0%D0%B9%D0%BD-%D0%B8%D0%B3%D1%80%D1%8B,%D0%A7%D0%B8%D1%82%D1%8B>
- `[cheat-market | low]` Lolz.live test/category mirror listing Cheats Fortnite plus PUBG/CS2/Valorant/Overwatch/Dota2.  
  <https://lolz.live/forums/test-forum/>
- `[cheat-seller | low]` WH-SATANO Hunt: Showdown private cheat sales thread on anonymcheats.ru bundling an HWID spoofer.  
  <https://anonymcheats.ru/threads/hunt-showdown-privatnyi-chit-wh-satano-149-r-1-den.709/>
- `[cheat-seller | low]` 4cheat.org ANCIENT Apex cheat release thread by mrly_ancient.  
  <https://4cheat.org/threads/ancient-cheat-apex.266308/>
- `[cheat-seller | low]` GameBreaker catalog page selling Squad cheats.  
  <https://gamebreaker.ru/game/squad>
- `[cheat-seller | low]` GameBreaker Warface private cheats catalog page.  
  <https://gamebreaker.ru/game/warface>
- `[cheat-seller | low]` GameBreaker Battlefield 6 cheats catalog page with anti-ban advertising.  
  <https://gamebreaker.ru/game/cheats-battlefield-6>
- `[dma-hardware | low]` Russian Xakep primer on FireWire DMA RAM forensics.  
  <https://xakep.ru/2013/11/16/forensic-ram-ringerprints/>
- `[eac-reverse | low]` anonymcheats.ru Rust tag archive aggregating EAC bypass, spoofer and cheat threads.  
  <https://anonymcheats.ru/tags/rust/>
- `[eac-reverse | low]` DTF Q&A thread about EAC causing microphone conflicts in Hunt Showdown and Hell Let Loose.  
  <https://dtf.ru/ask/1556537-ne-rabotaet-mikrofon-v-nekotoryh-igrah>
- `[eac-reverse | low]` DTF news on Shadow of the Erdtree Steam reviews with EAC criticism in comments.  
  <https://dtf.ru/games/2771967-otzyvy-v-steam-na-dopolnenie-shadow-of-the-erdtree-dlya-elden-ring-vyrosli-do-v-osnovnom-polozhitelnyh>
- `[eac-reverse | low]` DTF guide to fixing Dead by Daylight EAC error 30005 via EOS reinstall.  
  <https://dtf.ru/id3243150/4530089-kak-ispravit-oshibku-net-podklyucheniya-v-dead-by-daylight>
- `[eac-reverse | low]` DTF user blog on Sea of Thieves adding EAC in a March patch with Proton compatibility.  
  <https://dtf.ru/u/135945-soya-jones/2538996-nemnogo-novostei-pro-sot>
- `[eac-reverse | low]` DTF opinion piece criticizing Epic for dropping EAC Linux support after acquiring Kamu.  
  <https://dtf.ru/gameindustry/49185-kak-epic-games-lyubit-pc-gaming-i-pytaetsya-ego-spasti>
- `[eac-reverse | low]` DTF news that Elden Ring on PC will use Easy Anti-Cheat as first FromSoftware title with EAC.  
  <https://dtf.ru/games/1058195-v-elden-ring-na-pk-budet-ispolzovatsya-easy-anti-cheat>
- `[eac-reverse | low]` Paladins Russian Steam forum thread on EAC driver reinstall for launch issues.  
  <https://steamcommunity.com/app/444090/discussions/10/3362406825532630754/>
- `[game-reversing-general | low]` Xakep.ru games tag index aggregating game reversing / cheating articles.  
  <https://xakep.ru/tag/igry/>
- `[game-reversing-general | low]` Habr post covering Nvidia driver / anti-cheat adjacent reversing material.  
  <https://habr.com/ru/post/437790>
- `[game-reversing-general | low]` Xakep article on Dark Souls 3 RCE vulnerability and Blue Sentinel fan anti-cheat patch.  
  <https://xakep.ru/2022/01/24/dark-souls-rce/>
- `[game-reversing-general | low]` Xakep 2011 article on Samsung TV firmware/driver reversing via USB and Games menu.  
  <https://xakep.ru/2011/07/04/56127/>
- `[generic-anticheat | low]` Habr Russian news item on kernel anti-cheat industry trend.  
  <https://habr.com/ru/news/593709>
- `[generic-anticheat | low]` Xakep.ru 2016 article on Street Fighter V anti-cheat rootkit controversy.  
  <https://xakep.ru/2016/09/27/street-fighter-v-anti-cheat/>
- `[generic-anticheat | low]` Xakep.ru 2014 article on bypassing a blind anti-cheat system.  
  <https://xakep.ru/2014/07/05/blind-antichit-system/>
- `[generic-anticheat | low]` yougame thread requesting leak/crack of Alice AntiCheat Minecraft plugin v1.1.8+.  
  <https://yougame.biz/threads/280383/>
- `[generic-anticheat | low]` yougame thread on Minecraft anti-cheat test server discussion covering AAC 5.2.0, Matrix, Vulcan.  
  <https://yougame.biz/threads/190158/>
- `[generic-anticheat | low]` Habr news on BattlEye breaking GTA Online multiplayer on Steam Deck via Proton incompatibility.  
  <https://habr.com/ru/news/844396/>
- `[generic-anticheat | low]` Comments section of Habr Skillfactory article on anti-cheat blocking overclocking tools.  
  <https://habr.com/ru/companies/skillfactory/articles/553210/comments/>
- `[generic-anticheat | low]` cheat-master.ru anti-cheats subforum index.  
  <https://cheat-master.ru/forum/126>
- `[generic-anticheat | low]` MTS FogPlay blog on Windows Arm RTX Spark gaming and kernel anti-cheat Arm64 compatibility.  
  <https://fogplay.mts.ru/blog/igry-na-windows-arm-rtx-spark/>
- `[generic-anticheat | low]` MTS FogPlay early-access games roundup mentioning Riot Vanguard in 2XKO and EAC in Fellowship.  
  <https://fogplay.mts.ru/blog/lucsie-novye-igry-rannego-dostupa-2xko-deathground-fellowship/>
- `[generic-anticheat | low]` MTS FogPlay PC game launch troubleshooting guide covering EAC errors.  
  <https://fogplay.mts.ru/blog/igra-ne-zapuskaetsya-na-pk/>
- `[generic-anticheat | low]` MTS FogPlay top-7 tactical shooters 2025 listicle mentioning Valorant Vanguard.  
  <https://fogplay.mts.ru/blog/top-7-takticeskih-suterov-na-pk-v-kotorye-stoit-sygrat-v-2025-godu/>
- `[generic-anticheat | low]` MTS FogPlay guide on Steam games on Linux via Proton including anti-cheat compatibility.  
  <https://fogplay.mts.ru/blog/igry-steam-na-linux/>
- `[generic-anticheat | low]` MTS FogPlay article on checking Steam Deck compatibility including anti-cheat middleware support.  
  <https://fogplay.mts.ru/blog/kak-proverit-sovmestimost-igry-so-steam-deck/>
- `[generic-anticheat | low]` MTS FogPlay guide on running Windows games on MacBook noting EAC/BE compat with CrossOver/Parallels/Boot Camp.  
  <https://fogplay.mts.ru/blog/kak-zapustit-windows-igry-na-macbook/>
- `[generic-anticheat | low]` Habr Russian news post related to anti-cheat / bypass notification topic.  
  <https://habr.com/ru/news/t/580014>
- `[generic-anticheat | low]` Russian DTF news post about EA announcing kernel-level PC anti-cheat debuting in FIFA 23.  
  <https://dtf.ru/games/1354349-ea-obyavila-o-sozdanii-pk-antichita-na-urovne-yadra-vpervye-on-poyavitsya-v-fifa-23>
- `[generic-anticheat | low]` DTF registry workaround for EA Anticheat conflicting with KriptoPro crypto provider.  
  <https://dtf.ru/games/3114689-esli-u-vas-ne-zapuskayutsya-igry-electronic-arts-ispolzuyushih-antichit-ea-anticheat-i-u-vas-ustanovlen-kriptoprovaider-kriptopro>
- `[generic-anticheat | low]` Pikabu Anti-cheat tag aggregated feed with Riot bounty and Roblox AC protest posts.  
  <https://pikabu.ru/tag/%D0%90%D0%BD%D1%82%D0%B8%D1%87%D0%B8%D1%82/hot>
- `[generic-anticheat | low]` Kod.ru article on running SteamOS on PC instead of Windows with anti-cheat compatibility notes.  
  <https://kod.ru/steamos-na-pc-vmesto-windows>
- `[generic-anticheat | low]` Russian article on Windows-on-ARM transition and kernel anti-cheat emulator blocking.  
  <https://kod.ru/windows-pc-na-arm-perehod-nvidia-microsoft>
- `[generic-anticheat | low]` Russian article on AMD disabling Anti-Lag+ after it triggered false anti-cheat bans.  
  <https://andreyex.ru/igry/amd-otklyuchaet-anti-lag-v-podderzhivaemyh-igrah-v-poslednih-drajverah-graficheskogo-protsessora/>
- `[hwid-spoof | low]` ProCheat vendor product page for an Arena Breakout HWID spoofer.  
  <https://procheat.pro/product/spoofer-arena-brekout>
- `[kernel-driver-dev | low]` Xakep 2012 deep dive into HackingTeam Remote Control System x86/x64 kernel drivers (ndisk.sys).  
  <https://xakep.ru/2012/12/12/remote-control-system/>
- `[legal-case | low]` Russian news article on proposed fines for cheating in esports in Russia.  
  <https://kod.ru/v-rossii-vvedut-shtrafy-za-chiterstvo>
- `[misc-off-scope | low]` Xakep article on using Android as offensive hacker tool with modprobe and Mousejack.  
  <https://xakep.ru/2023/05/30/hacking-smartphone/>
- `[misc-off-scope | low]` Xakep article on LAPSUS$ selling Nvidia LHR bypass driver tool.  
  <https://xakep.ru/2022/03/01/nvidia-lhr/>
- `[obfuscation-crypto | low]` Xakep 2007 article on cracking Sentinel Super PRO dongle protection via DeviceIoControl hook.  
  <https://xakep.ru/2007/02/07/36659/>
- `[vanguard-reverse | low]` MTS FogPlay 2XKO early-access review noting Riot kernel Vanguard requirement.  
  <https://fogplay.mts.ru/blog/2xko-na-pk-obzor-rannego-dostupa-i-duo-fajtinga-2v2/>
- `[vanguard-reverse | low]` Russian SecurityLab glossary page on Riot Games covering Vanguard DMA detection.  
  <https://www.securitylab.ru/glossary/riot_games/>
- `[windows-internals | low]` Habr Q&A thread on accessing PC hardware directly bypassing the OS, pointing to ring0 drivers.  
  <https://qna.habr.com/q/855227>
- `[account-market | adjacent]` BHF checkers subforum index listing Fortnite B/C OptimOS checker tool.  
  <https://bhf.io/forums/11/page-5>
- `[account-market | adjacent]` BHF bruteforce software subforum hosting Fortnite Cracker By Crank Proxyless CPM9k+ listing.  
  <https://bhf.io/forums/bruteforce_soft/page-3>
- `[account-market | adjacent]` BHF checker tag index including 2021 request for Fortnite Checker tool.  
  <https://bhf.io/tags/cheker/>
- `[cheat-market | adjacent]` Tor onion mirror of Exploit.in, a Russian-language exploit/malware/crack forum with cheat trade and reversing sections.  
  <http://exploitivzcm5dawzhe6c32bbylyggbjvh5dyvsvb5lkuz5ptmunkmqd.onion/>
- `[eac-reverse | adjacent]` Russian DLL mirror download page for EasyAntiCheat.dll.  
  <https://www.dll.ru/files/easyanticheat-dll>
- `[eac-reverse | adjacent]` Russian dll-files.com mirror page for easyanticheat_x64.dll download.  
  <https://ru.dll-files.com/easyanticheat_x64.dll.html>
- `[misc-off-scope | off-topic]` Xakep tag index page for 'simulator' articles including hacking simulators.  
  <https://xakep.ru/tag/simulyator/>
- `[misc-off-scope | off-topic]` Xakep SCF tag index page covering HTB Driver writeup and PrintNightmare SCF content.  
  <https://xakep.ru/tag/scf/>

### Japanese  _(n=113)_

- `[eac-reverse | high]` Hatena blog on NVIDIA RTX Spark and kernel-level anti-cheat (EAC, BattlEye) compat on Windows on Arm.  
  <https://gaba-fortnite.hatenablog.com/entry/2025/08/18/060212>
- `[eac-reverse | high]` Hatena blog on Easy Anti-Cheat blocking the CmUpx.sys driver in Fortnite/VRChat/Rust.  
  <https://error-daizenn.hatenablog.com/entry/2025/11/15/131636>
- `[eac-reverse | high]` 4Gamer/Denfami news: EAC becomes free for devs via EOS after Kamu acquisition background.  
  <https://news.denfaminicogamer.jp/news/200907i>
- `[fortnite-direct | high]` Japanese 5ch Fortnite streamer thread 63 discussing cheat accusations, ghosting, and weak Epic AC in Asia.  
  <https://pug.5ch.net/test/read.cgi/famicom/1641785981/l50>
- `[fortnite-direct | high]` Japanese 5ch Fortnite streamer thread 83 with ongoing cheat and streaming discussion.  
  <https://pug.5ch.net/test/read.cgi/famicom/1697614528>
- `[fortnite-direct | high]` Japanese 5ch Fortnite competitive thread covering pro-player cheater histories and crossover bans from Siege/Apex/Valorant.  
  <https://pug.5ch.net/test/read.cgi/famicom/1717519753>
- `[fortnite-direct | high]` Japanese 5ch Fortnite streamer thread 62 with cheat accusations.  
  <https://pug.5ch.net/test/read.cgi/famicom/1639831104/>
- `[fortnite-direct | high]` Japanese 5ch Fortnite streamer thread 76 discussing May 2022 BAN wave aftermath.  
  <https://pug.5ch.net/test/read.cgi/famicom/1678028594/>
- `[fortnite-direct | high]` Japanese 5ch Fortnite streamer thread 77 continuing cheat/streaming discussion.  
  <https://pug.5ch.net/test/read.cgi/famicom/1681738813>
- `[fortnite-direct | high]` Japanese 5ch Fortnite streamer thread covering a BAN wave period.  
  <https://pug.5ch.net/test/read.cgi/famicom/1652349727/>
- `[fortnite-direct | high]` 5ch Fortnite streamer thread 62 discussing cheat accusations against Japanese streamers.  
  <https://pug.5ch.net/test/read.cgi/famicom/1636600646/>
- `[fortnite-direct | high]` 5ch Fortnite streamer thread (likely #76/77) on May 2022 BAN wave aftermath and cheat disputes.  
  <https://pug.5ch.net/test/read.cgi/famicom/1739878197>
- `[fortnite-direct | high]` 5ch Fortnite competitive thread 13 covering CRPS partner cheat scandal and Fre jr/Buckle bans.  
  <https://egg.5ch.net/test/read.cgi/game/1593339213/729-n>
- `[fortnite-direct | high]` Hatena blog on Windows 11 KB5063060 24H2 patch fixing EAC/Fortnite kernel driver conflicts.  
  <https://gaba-fortnite.hatenablog.com/entry/2025/07/16/060215>
- `[fortnite-direct | high]` Hatena blog Fortnite news post on EAC adding Windows on Arm / Snapdragon X support.  
  <https://gemekousa.hatenablog.com/entry/20250423/1745406000>
- `[fortnite-direct | high]` Techno-Edge news: Epic developing EAC Linux v2 without kernel driver for Fortnite Linux pilot.  
  <https://www.techno-edge.net/article/2026/06/01/5130.html>
- `[fortnite-direct | high]` Denfaminicogamer Fortnite strategy wiki page aggregating bug reports including EAC-not-working PC bug.  
  <https://wiki.denfaminicogamer.jp/fortnite/%E3%83%90%E3%82%B0%E5%A0%B1%E5%91%8A%E3%81%BE%E3%81%A8%E3%82%81>
- `[legal-case | high]` PC Watch 2025 news article on Epic suing Sincey Cheats for selling Fortnite wallhack/auto-aim tools since Jan 2023.  
  <https://pc.watch.impress.co.jp/docs/news/2022940.html>
- `[ace-tencent-reverse | medium]` 4Gamer Business writeup announcing Tencent ACE anti-cheat and WeTest auto-debug products.  
  <https://www.4gamer.net/games/050/G105051/20261015021/>
- `[aimbot-esp | medium]` 5ch BFV p62 posts on aimbot/WH/magic bullet/damage multiplier menus and video-mode stream hiding.  
  <https://fate.5ch.io/test/read.cgi/gamef/1548955622/558-n>
- `[aimbot-esp | medium]` 5ch BF2042 p89 comparing mild aimbots-as-aim-assist vs BFV blatant cheats.  
  <https://fate.5ch.io/test/read.cgi/gamef/1547027936>
- `[byovd-kernel | medium]` Zenn blog on mhyprot2.sys Genshin anti-cheat driver abused by ransomware with PoC references.  
  <https://zenn.dev/k41531/articles/e80544bee1f4e1>
- `[cheat-dev-general | medium]` 5ch beginner-cheat thread part2 early posts comparing Cheat Engine vs Usamimi for decimal values.  
  <https://medaka.5ch.net/test/read.cgi/mmosaloon/1461661545/94-n>
- `[cheat-market | medium]` Ameblo post on Epic Games lawsuit forcing cheat sellers to publish worldwide apology videos.  
  <https://ameblo.jp/ichigochoco100/entry-12877657260.html>
- `[cheat-market | medium]` Japanese Trustpilot review page for cheat vendor chestercheats.com.  
  <https://jp.trustpilot.com/review/chestercheats.com>
- `[eac-reverse | medium]` 5ch SAOAL thread discussing EAC uninstall via EASYANTICHEAT SETUP and launcher rename trick.  
  <https://egg.5ch.net/test/read.cgi/game/1645746012/>
- `[eac-reverse | medium]` 5ch Elden Ring thread discussing EAC conflicts with mouse/GPU drivers and resident utilities.  
  <https://fate.5ch.io/test/read.cgi/gamef/1549497162/268-n>
- `[eac-reverse | medium]` Microsoft Q&A Win11 ARM EAC driver incompatibility breaking Apex/Fortnite launch.  
  <https://learn.microsoft.com/ja-jp/answers/questions/3991069/easy-anti-cheat>
- `[eac-reverse | medium]` note.com blog on Win11 24H2 incompatible-driver issue with EasyAntiCheat.exe for Fortnite.  
  <https://note.com/lush_clover5338/n/n138d3eface21>
- `[eac-reverse | medium]` Ameblo guide on reinstalling Easy Anti-Cheat for Fortnite/Apex launch failures.  
  <https://ameblo.jp/koushi1983/entry-12821175318.html>
- `[eac-reverse | medium]` ITmedia PC USER article announcing Epic's EasyAntiCheat finalized Arm64 Windows support ahead of Fortnite Arm release.  
  <https://www.itmedia.co.jp/pcuser/amp/2304/14/news179.html>
- `[fortnite-direct | medium]` Hatena blog Fortnite tag/index page with ALGS Apex hack and EAC-related posts.  
  <https://apicodes.hatenablog.com/entry/%E3%83%95%E3%82%A9%E3%83%BC%E3%83%88%E3%83%8A%E3%82%A4%E3%83%88>
- `[fortnite-direct | medium]` Ameblo post on Fortnite launch crashes caused by EAC conflicts with AVs, MSI Afterburner, Razer, G Hub.  
  <https://ameblo.jp/achi-shanghai/entry-12767694001.html>
- `[fortnite-direct | medium]` Note.com post on Fortnite PC launch/network-error troubleshooting around EAC error codes.  
  <https://note.com/space201/n/n7366a26ca40c>
- `[game-reversing-general | medium]` Zenn Japanese technical article covering game reversing or anti-cheat research topic.  
  <https://zenn.dev/nomuraya/articles/52e546432fb98402f368>
- `[game-reversing-general | medium]` Qiita Japanese technical article on game reversing or anti-cheat RE.  
  <https://qiita.com/Nekonecode/items/c3e796a38dd8f5fe3125>
- `[game-reversing-general | medium]` Qiita Japanese article covering reverse engineering techniques relevant to anti-cheat.  
  <https://qiita.com/lalafell/items/444b0690141c067aa44c>
- `[generic-anticheat | medium]` 5ch beginner-cheat thread part3 covering EAC memory reads, DMA, signed-driver paid methods.  
  <https://medaka.5ch.net/test/read.cgi/mmosaloon/1616183842/l50>
- `[generic-anticheat | medium]` 5ch beginner-cheat thread part3 posts on undetected EAC memory reads and Valorant AI aimbot.  
  <https://fate.5ch.io/test/read.cgi/gamef/1599995854/561-661>
- `[generic-anticheat | medium]` 5ch BFV thread p90 naming cheat 四天王 SystemCheats/EngineOwning/PerfectAim/BauntiCheats.  
  <https://fate.5ch.io/test/read.cgi/gamef/1641128170/>
- `[generic-anticheat | medium]` Qiita Unity mobile game security memo covering anti-cheat, CrackProof, il2cpp analysis and VAC notes.  
  <https://qiita.com/s_ryuuki/items/04e136cf08328a835654>
- `[generic-anticheat | medium]` Zenn mirror of Unity anti-cheat/anti-reverse memo with OWASP MSTG references.  
  <https://zenn.dev/s_ryuuki/articles/e65af482a789cf>
- `[generic-anticheat | medium]` Zenn blog post with Unity mobile game anti-cheat / anti-reverse engineering memo referencing OWASP MSTG.  
  <https://zenn.dev/sosawa/articles/5184b506f9e927>
- `[generic-anticheat | medium]` Techno-Edge news on Apex Legends eSports hack incident and EAC RCE rumor response update.  
  <https://www.techno-edge.net/article/2024/03/24/3031.html>
- `[generic-anticheat | medium]` Techno-Edge news: profile of Destroyer2009 hacker behind Apex forced-cheat injection.  
  <https://www.techno-edge.net/article/2024/03/21/3012.html>
- `[generic-anticheat | medium]` Techno-Edge interview with hacker on Apex NA eSports forced-cheat attack motive.  
  <https://www.techno-edge.net/article/2024/03/18/2996.html>
- `[generic-anticheat | medium]` 4Gamer news on multiple Apex Legends pros hacked mid-match, tournament halted.  
  <https://www.4gamer.net/games/342/G034223/20241022016/>
- `[generic-anticheat | medium]` 4Gamer Business article on EA's proprietary kernel-mode EA Anticheat deployment to Battlefield 1.  
  <https://business.4gamer.net/article/2106/21062801/>
- `[generic-anticheat | medium]` 4Gamer overview of RTX Spark plus EAC/BattlEye/Vanguard/RICOCHET kernel-mode anti-cheats.  
  <https://www.4gamer.net/games/491/G049103/20210623025/>
- `[generic-anticheat | medium]` Denfaminicogamer news on CoD Warzone +30k cheater ban wave (~100k total 2021).  
  <https://news.denfaminicogamer.jp/news/261112k>
- `[vanguard-reverse | medium]` 5ch Valorant Part132 thread on NA top-7 pro banned mid-scrim for private cheat during tryout.  
  <https://fate.5ch.net/test/read.cgi/gamef/1611769115/323-n>
- `[vanguard-reverse | medium]` Zenn blog on Rust/Tauri build failures caused by Riot Vanguard kernel anti-cheat locking build artifacts.  
  <https://zenn.dev/musoukun/articles/0598eb29952c74>
- `[vanguard-reverse | medium]` Hatena blog post on Riot Vanguard kernel anti-cheat locking Rust/Tauri build artifacts.  
  <https://error-daizenn.hatenablog.com/entry/2026/10/06/224040>
- `[cheat-detection-research | low]` 5ch BFV p56 JP cheater investigation on SISYO-0512 / ARCREA-SV with YouTube clip references.  
  <https://fate.5ch.io/test/read.cgi/gamef/1701093429/l50>
- `[cheat-dev-general | low]` 2ch cheats/mods board index listing PUBG/PS4/Monster Strike/Pokemon GO/vitacheat threads.  
  <https://medaka.2ch.net/gameurawaza/subback.html>
- `[edr-research | low]` Qiita hands-on malware analysis walkthrough.  
  <https://qiita.com/gux2hi/items/939f898cf778ab01c539>
- `[fortnite-direct | low]` Japanese Hatena bookmark entry for an Epic Games Japan SlideShare deck on Fortnite.  
  <https://b.hatena.ne.jp/entry/s/www.slideshare.net/EpicGamesJapan/fortnite-97791917>
- `[fortnite-direct | low]` Japanese Hatena keyword hub page for UEFN (Unreal Editor for Fortnite).  
  <https://d.hatena.ne.jp/keyword/UEFN>
- `[fortnite-direct | low]` Japanese Hatena keyword hub for Fortnite strategy guides.  
  <https://d.hatena.ne.jp/keyword/Fortnite%E6%94%BB%E7%95%A5>
- `[fortnite-direct | low]` Japanese Ameblo personal blog post touching Fortnite/anti-cheat topic.  
  <https://ameblo.jp/koushi1983/entry-12375856310.html>
- `[fortnite-direct | low]` ITmedia blog testing Arm Windows 11 gaming showing Fortnite blocked by EAC non-optimization on Arm.  
  <https://www.itmedia.co.jp/pcuser/articles/2608/18/news093_3.html>
- `[game-reversing-general | low]` Qiita blog introducing reverse engineering via dnSpy .NET decompilation and MSIL metadata.  
  <https://qiita.com/agtech_tomoito/items/1aea2b2d68516f828993>
- `[game-reversing-general | low]` Qiita Ghidra reversing walkthrough of EICAR x86 test payload.  
  <https://qiita.com/segfo/items/ab26049eb4cb2e382f86>
- `[game-reversing-general | low]` Qiita binary analysis blog covering Ghidra/IDA/radare2 static analysis and serial-check reversing.  
  <https://qiita.com/CRUD5th/items/89673a0663dbd1f83532>
- `[generic-anticheat | low]` Japanese Hatena keyword hub for the term 'anti-cheat'.  
  <https://d.hatena.ne.jp/keyword/%E3%82%A2%E3%83%B3%E3%83%81%E3%83%81%E3%83%BC%E3%83%88>
- `[generic-anticheat | low]` Japanese Ameblo personal blog entry in the anti-cheat keyword hub set.  
  <https://ameblo.jp/ika10ika10/entry-12242242973.html>
- `[generic-anticheat | low]` 5ch BFV p62 early posts on Chinese Lunar New Year cheater flood and EA weak AC complaints.  
  <https://fate.5ch.io/test/read.cgi/gamef/1642308390/250-n>
- `[generic-anticheat | low]` 2ch SFV Capcom kernel-mode anti-cheat driver (capcom.sys) rootkit scandal thread.  
  <http://krsw.2ch.net/test/read.cgi/ghard/1474761049>
- `[generic-anticheat | low]` 2ch PC Action board index listing Battlefield 3/1/BFV cheat-discussion threads.  
  <https://fate.2ch.net/gamef/subback.html>
- `[generic-anticheat | low]` 2ch online-game board thread referenced alongside PC Action and cheat-mod boards.  
  <http://lavender.2ch.net/test/read.cgi/ogame3/1501354142>
- `[generic-anticheat | low]` 2ch thread on Capcom's Street Fighter V capcom.sys kernel-mode anti-cheat driver rootkit scandal.  
  <http://egg.2ch.net/test/read.cgi/applism/1496439202>
- `[generic-anticheat | low]` Hatena blog Riot Games tag/article index listing Vanguard-related posts.  
  <https://error-daizenn.hatenablog.com/entry/2025/06/12/202025>
- `[generic-anticheat | low]` Hatena blog HackTheBox writeup on AV evasion for reverse shells on Windows.  
  <https://hiyoko-sauna.hatenablog.com/entry/2024/03/24/043949>
- `[generic-anticheat | low]` Zenn beginner Android APK malware analysis walkthrough.  
  <https://zenn.dev/the_art_of_nerd/articles/a0b8aa4ada58fe>
- `[generic-anticheat | low]` Techno-Edge news on NVIDIA RTX Spark SoC with EAC Arm native support mention.  
  <https://www.techno-edge.net/article/2024/03/20/3010.html>
- `[generic-anticheat | low]` Denfaminicogamer news on an anonymous hacker's anti-cheater AI bot killing cheaters in-game.  
  <https://news.denfaminicogamer.jp/news/210318k>
- `[generic-anticheat | low]` Denfaminicogamer news tag index listing articles about cheaters.  
  <https://news.denfaminicogamer.jp/tag/%E3%83%81%E3%83%BC%E3%82%BF%E3%83%BC>
- `[hypervisor-bypass | low]` Qiita memo on Type-1/2 hypervisors (Xen, ESXi, Hyper-V, KVM).  
  <https://qiita.com/zundamon_IT/items/9656c9ec035482a010bc>
- `[hypervisor-bypass | low]` Qiita hands-on Type-1 AArch64 raspvisor on RPi3 using ARMv8 VE.  
  <https://qiita.com/555hamano/items/15fcee8ef1cc49534cc1>
- `[kernel-driver-dev | low]` Qiita tutorial on writing embedded Linux device drivers part 9 (GPIO kernel module).  
  <https://qiita.com/iwatake2222/items/e92a950a2cf57d1a3ded>
- `[kernel-driver-dev | low]` Qiita tutorial on writing embedded Linux device drivers part 1 (build env, kernel module).  
  <https://qiita.com/iwatake2222/items/1fdd2e0faaaa868a2db2>
- `[kernel-driver-dev | low]` Qiita beginner device driver primer on insmod, .ko files, and modprobe.  
  <https://qiita.com/ryuichi1208/items/4c250cbe1b4ce9626dc8>
- `[meta-tool-reference | low]` Zenn practitioners' guide on fuzzing tool selection and ASan crash analysis.  
  <https://zenn.dev/mapellion/articles/975fa2f8150ae5>
- `[misc-off-scope | low]` Japanese Zenn scrap on fuzzing tools and ASan crash analysis for practitioners.  
  <https://zenn.dev/sigma_tom/scraps/ab31835116c04d>
- `[misc-off-scope | low]` Japanese Zenn article: beginner Android APK malware static-analysis walkthrough.  
  <https://zenn.dev/btc/articles/240403_static_analysis>
- `[misc-off-scope | low]` Qiita post on SkillSpector static analysis + YARA + taint tracking gate for external Agent Skills.  
  <https://qiita.com/kahirokunn/items/2f2a6ca9381d85a31fd4>
- `[misc-off-scope | low]` Qiita AES/GCM symmetric-crypto CTF attacks writeup.  
  <https://qiita.com/matsud224/items/7ce824d62152054eec41>
- `[misc-off-scope | low]` Qiita CVE-MCP usage writeup on CVE-2026-31431 CopyFail Linux kernel LPE.  
  <https://qiita.com/n0mura/items/b57800356eb6c59be7d9>
- `[misc-off-scope | low]` Qiita static-vs-dynamic module analysis primer.  
  <https://qiita.com/_lvyuu/items/fe5bd33a49c6e8d9ae2a>
- `[misc-off-scope | low]` Qiita comparison of container tech vs Hyper-V/ESXi/Xen/KVM virtualization.  
  <https://qiita.com/matarillo/items/ca1eecf8f9a3cd76f9ce>
- `[misc-off-scope | low]` ITmedia PC User article (context truncated; likely cheater/anti-cheat related news piece).  
  <https://www.itmedia.co.jp/pcuser/articles/2508/14/news100.html>
- `[misc-off-scope | low]` ITmedia business article (Snapdragon X2 Elite Surface laptops) adjacent to kernel anti-cheat Arm64 porting discussion.  
  <https://www.itmedia.co.jp/business/articles/1810/05/news095.html>
- `[obfuscation-crypto | low]` Qiita blog post on protecting .NET apps from reverse engineering via Dotfuscator obfuscation.  
  <https://qiita.com/agtech_tomoito/items/9aacc638704168c06baf>
- `[obfuscation-crypto | low]` Qiita post on Android app decompile risks, SQLite data leakage and obfuscation.  
  <https://qiita.com/agtech_tomoito/items/bccda9898b47fc2329a6>
- `[telemetry-analysis | low]` Qiita post reversing X's internal API with TLS/HTTP2 fingerprinting detection notes.  
  <https://qiita.com/ma7ma7pipipi/items/1dc9c224c40824f805bd>
- `[vanguard-reverse | low]` 5ch Valorant Part47 thread on Vanguard black-box false-ban vs real-cheater miss debate.  
  <https://fate.5ch.net/test/read.cgi/gamef/1594181175/>
- `[vanguard-reverse | low]` 5ch Valorant Part116 thread on YT/Twitter cheat sellers and Vanguard detection misses.  
  <https://fate.5ch.net/test/read.cgi/gamef/1606024749/543-n>
- `[vanguard-reverse | low]` 5ch Valorant Part15 thread on Vanguard conflicts with Logitech mouse software and capture card drivers.  
  <https://fate.5ch.net/test/read.cgi/gamef/1591352552/>
- `[vanguard-reverse | low]` 5ch Valorant Part198 thread on Vanguard limits and Act 1 end cheater spike.  
  <https://fate.5ch.net/test/read.cgi/gamef/1620722918/>
- `[vanguard-reverse | low]` 5ch Valorant Part8 thread on Vanguard Ctrl/CapsLock remap conflicts and net cafe reboot complaints.  
  <https://fate.5ch.net/test/read.cgi/gamef/1591061123/>
- `[vanguard-reverse | low]` Zenn tag index page listing Riot Games/Vanguard-related posts.  
  <https://zenn.dev/topics/riotgame?order=recent>
- `[windows-internals | low]` Techno-Edge Japanese virtualization primer on WSL2 + HyperKit (hypervisor/host/container types).  
  <https://www.techno-edge.net/article/2026/10/17/5600.html>
- `[kernel-driver-dev | off-topic]` Qiita post on patching an RTL8127 DKMS driver for kernel rebuild stability.  
  <https://qiita.com/daisuke_yanase/items/42039d33968c26dbee4b>
- `[kernel-driver-dev | off-topic]` Qiita writeup on using g_hid kernel module to make a Raspberry Pi act as a USB gamepad.  
  <https://qiita.com/toyoshim/items/59c1af01919cb3494512>
- `[kernel-driver-dev | off-topic]` Qiita post on kernel-mode NVIDIA driver differences between GeForce RTX and RTX PRO.  
  <https://qiita.com/GeneLab_999/items/623a7b5ea0f3efa7bdb2>
- `[meta-tool-reference | off-topic]` Qiita Windows pentest cheatsheet listing reverse shells and tooling (not anti-cheat related).  
  <https://qiita.com/sanyamarseille/items/c2816b70956884317096>
- `[meta-tool-reference | off-topic]` Qiita OSCP Windows pentest cheatsheet.  
  <https://qiita.com/sanyamarseille/items/af147c1d9159922d7c5b>
- `[meta-tool-reference | off-topic]` Zenn post on SkillSpector static-analysis/YARA/taint gate for vetting external Agent Skills.  
  <https://zenn.dev/53able/articles/909da05b24cd98>
- `[misc-off-scope | off-topic]` Zenn blog on NVIDIA RTX Spark consumer PC impact in 2026, unrelated to anti-cheat.  
  <https://zenn.dev/kakuremi/articles/nvidia-rtx-spark-consumer-pc-impact-2026>
- `[misc-off-scope | off-topic]` ITmedia news article (likely 2018 general tech/business piece) tangentially linked via Arm Windows gaming coverage.  
  <https://www.itmedia.co.jp/news/spv/1808/28/news064.html>
- `[obfuscation-crypto | off-topic]` Zenn CTF crypto writeup on symmetric-key ciphers (AES/etc.) and well-known attacks.  
  <https://zenn.dev/anko/articles/ctf-crypto-commonkey>
- `[windows-internals | off-topic]` Qiita article on launching a custom DRM/Vulkan game engine from tty without X11/Wayland.  
  <https://qiita.com/Pctg-x8/items/52c7e018556ec5c867de>
- `[windows-internals | off-topic]` Qiita 2026 survey of custom-kernel OS development projects and Rust kernels.  
  <https://qiita.com/spumoni/items/4af99c6daaee02c5c885>

### Korean  _(n=99)_

- `[fortnite-direct | high]` Clien Korean forum thread discussing real-time Fortnite cheat banwaves and detection.  
  <https://www.clien.net/service/board/park/13570121>
- `[fortnite-direct | high]` Inven Korean webzine board thread on the Fortnite cheat ecosystem, EAC patterns and hacker fact-check.  
  <http://www.inven.co.kr/board/webzine/2097/842184>
- `[fortnite-direct | high]` DCInside Fortnite Royale gallery mobile thread discussing Fortnite hackers and EAC.  
  <https://m.dcinside.com/board/fortniteroyale/52966>
- `[fortnite-direct | high]` DCInside Fortnite Royale minor gallery thread about Fortnite cheat ecosystem and EAC.  
  <https://gall.dcinside.com/mgallery/board/view/?id=fortniteroyale&no=110669>
- `[fortnite-direct | high]` Boannews Korean security news article on Fortnite cheat malware incidents.  
  <https://m.boannews.com/html/detail.html?idx=70999>
- `[fortnite-direct | high]` Boannews Korean security news article reporting on Fortnite cheat malware.  
  <https://m.boannews.com/html/detail.html?idx=49514>
- `[fortnite-direct | high]` Korean DigitalFocus article on Epic shipping Fortnite Linux beta via EAC v2/Proton with Secure Boot, no Steam Deck.  
  <https://www.digitalfocus.news/news/articleView.html?idxno=25835>
- `[fortnite-direct | high]` Korean ZDNet article quoting Tim Sweeney on EAC kernel driver incompatibility with Steam Deck custom kernel.  
  <https://zdnet.co.kr/view/?no=20220208073300>
- `[hwid-spoof | high]` Korean OPMCRO product page for kernel-level HWID spoofer covering EAC Fortnite/Apex/CoD/Rust hardbans.  
  <https://opmcro.com/spoofer/>
- `[hwid-spoof | high]` Tophel KR vendor site selling HWID spoofer for Vanguard/BattlEye/EAC permanent hardban unban.  
  <https://tophel.xyz/>
- `[aimbot-esp | medium]` Theori Medium part 3 on aimbot principles: yaw/pitch memory writes, visibility checks, and magic-bullet technique.  
  <https://blog.theori.io/game-hacking-3-c8d24ba30856>
- `[byovd-kernel | medium]` Korean Dogdrip thread on kernel driver EPROCESS hiding, SSDT/IDT hooking for anti-cheat bypass.  
  <https://www.dogdrip.net/663500888>
- `[byovd-kernel | medium]` Hackyboiz one-liner post on AMD atdcm64a.sys arbitrary pointer dereference LPE via MSR/kernel-driver register access.  
  <https://hackyboiz.github.io/2024/11/03/j0ker/2024-11-03/>
- `[byovd-kernel | medium]` Hackyboiz Korean translation of Exploiting System Mechanic Driver Part 1 covering WDM driver basics, IRP_MJ_DEVICE_CONTROL, and IOCTL fuzzing.  
  <https://hackyboiz.github.io/2021/04/21/l0ch/exploiting-driver/>
- `[byovd-kernel | medium]` Hackyboiz Korean translation of Exploiting System Mechanic Driver Part 2 covering root cause and LPE exploit with kASLR bypass via NtQuerySystemInformation.  
  <https://hackyboiz.github.io/2021/04/28/l0ch/exploiting-driver-part2/>
- `[byovd-kernel | medium]` Hackyboiz Windows Driver Part 2 on CVE-2020-12928 AMD Ryzen Master third-party driver exploitation including kernel architecture and IOCTL comms.  
  <https://hackyboiz.github.io/2021/07/14/l0ch/windows-driver-part2/>
- `[cheat-dev-general | medium]` DogDrip Korean forum thread in a serialized game-hack development series covering assembly and memory modification.  
  <https://www.dogdrip.net/gameserial/38786815>
- `[cheat-dev-general | medium]` DogDrip Korean forum post in the game-hack development serialization covering asm and memory mod techniques.  
  <https://www.dogdrip.net/index.php?category=35957111&document_srl=45294283&m=1&mid=doc&page=17>
- `[cheat-dev-general | medium]` Ruliweb thread on BF6 cheat tech evolution from DLL injection to kernel driver to DMA, with secure boot discussion.  
  <https://bbs.ruliweb.com/community/board/300143/read/76031122>
- `[cheat-market | medium]` Korean localization of Buffgod cheat marketplace landing page.  
  <https://buffgod.com/ko>
- `[dma-hardware | medium]` Korean Dogdrip thread on modern DMA cheat ecosystem, firmware inspection countermeasures, TLP and serial-number dupe checks.  
  <https://www.dogdrip.net/39185587>
- `[eac-reverse | medium]` Ruliweb Korean thread about Fall Guys post-EAC adoption impact on cheater Discord communities.  
  <https://bbs.ruliweb.com/community/board/300143/read/48824520>
- `[fortnite-direct | medium]` Clien thread discussing hacker complaints driving Korean players off Fortnite.  
  <https://www.clien.net/service/board/park/12842138>
- `[fortnite-direct | medium]` Clien thread comparing PUBG hack handling to Fortnite's retention.  
  <https://www.clien.net/service/board/park/12820206>
- `[game-reversing-general | medium]` Theori Korean blog post in the game-hacking series covering anti-cheat and kernel exploit techniques including DKOM.  
  <https://theori.io/ko/blog/game-hacking-5>
- `[game-reversing-general | medium]` Theori Korean Medium writeup part 4 on speed hacks via API hooks on QueryPerformanceCounter and Cheat Engine usage.  
  <https://blog.theori.io/game-hacking-4-29dcf7655687>
- `[game-reversing-general | medium]` Theori KR blog mirror of the speed-hack writeup covering QueryPerformanceCounter API hooking with Cheat Engine.  
  <https://theori.io/ko/blog/game-hacking-4>
- `[game-reversing-general | medium]` Theori KR intro-level writeup explaining game cheat principles accessible to beginners.  
  <https://theori.io/ko/blog/game-hacks-cheats-principles>
- `[generic-anticheat | medium]` Ruliweb Korean forum thread about the anti-cheat vs cheat arms race covering kernel and DMA cheats.  
  <https://m.ruliweb.com/community/board/300143/read/71531790>
- `[generic-anticheat | medium]` Inven Apex Legends board thread discussing cheats and anti-cheat patterns in the Korean cheat ecosystem.  
  <https://www.inven.co.kr/board/apexlegends/5404/4133>
- `[generic-anticheat | medium]` Ruliweb Korean thread discussing Helldivers 2 nProtect kernel anti-cheat bypass skepticism.  
  <https://bbs.ruliweb.com/psp/board/183097/read/9449497>
- `[generic-anticheat | medium]` Ruliweb thread comparing Doom Eternal Denuvo Anti-Cheat to BattlEye kernel anti-cheat with review-bomb context.  
  <https://bbs.ruliweb.com/family/5214/board/300007/read/2209232>
- `[generic-anticheat | medium]` Ruliweb thread on CoD RICOCHET anti-cheat mitigations against cheaters.  
  <https://bbs.ruliweb.com/etcs/board/300781/read/60986992>
- `[generic-anticheat | medium]` Ruliweb thread chronicling anti-cheat vs hack escalation from DLL injection to kernel mode to DMA.  
  <https://bbs.ruliweb.com/community/board/300143/read/71531790>
- `[generic-anticheat | medium]` Ruliweb news post on CoD MW4 RICOCHET server-side culling response to wallhacks.  
  <https://bbs.ruliweb.com/news/read/230208>
- `[generic-anticheat | medium]` Dogdrip Korean forum thread on a kernel driver using EPROCESS hiding, SSDT/IDT hooking for anti-cheat bypass.  
  <https://www.dogdrip.net/212790264>
- `[generic-anticheat | medium]` Dogdrip thread discussing MapleStory hack reporter ban justification.  
  <https://www.dogdrip.net/dogdrip/474553854?cpage=1>
- `[hwid-spoof | medium]` Korean OPMCRO vendor homepage selling HWID spoofers, PUBG no-recoil macros, and hardban removal for Vanguard/EAC/BattlEye.  
  <https://opmcro.com/>
- `[hwid-spoof | medium]` Korean OPMCRO product page for Valorant VAN 5/VAL 152 Vanguard hardware-ban spoofer at 20,000 KRW.  
  <https://opmcro.com/valorant-hardban/>
- `[kernel-driver-dev | medium]` Hackyboiz Windows Driver Part 1 covering WinDbg kernel debugging setup in Korean.  
  <https://hackyboiz.github.io/2021/05/30/l0ch/windows-driver/>
- `[kernel-driver-dev | medium]` Korean hackyboiz Windows LPE bughunting Part 3 covering WDM kernel driver MSR R/W primitive and arbitrary port I/O.  
  <https://hackyboiz.github.io/2026/02/01/Libera/whs3-project-part3/Kr/>
- `[kernel-driver-dev | medium]` Korean hackyboiz Windows LPE bughunting Part 1 on kernel driver attack-surface audit methodology.  
  <https://hackyboiz.github.io/2025/12/28/banda/WHS3-bughunting/ko/>
- `[legal-case | medium]` Ruliweb news on AimJunkies v Bungie countersuit involving Destiny hack reverse-engineering.  
  <https://bbs.ruliweb.com/news/board/1001/read/2273753>
- `[vanguard-reverse | medium]` Ruliweb thread claiming Riot Vanguard kernel anti-cheat bricks cheater PCs.  
  <https://bbs.ruliweb.com/family/1476/board/300007/read/2347690>
- `[vanguard-reverse | medium]` Ruliweb thread on Vanguard kernel anti-cheat expanding to Riot fighting game 2XKO.  
  <https://bbs.ruliweb.com/pc/board/1003/read/2306329>
- `[vanguard-reverse | medium]` Dogdrip thread on Vanguard boot-time driver whitelist and signed vboxdrv kernel memory abuse.  
  <https://www.dogdrip.net/gameserial/35489408>
- `[vanguard-reverse | medium]` Korean Dogdrip thread on Vanguard boot-time driver whitelist and signed vboxdrv kernel memory abuse in MapleStory hacking.  
  <https://www.dogdrip.net/260605156>
- `[wallhack | medium]` Theori Medium part 1 covering DX9/11 Z-buffer hooks, DLL injection, and inline hooking for wallhacks.  
  <https://blog.theori.io/game-hacking-1-881e940ffe00>
- `[wallhack | medium]` Theori KR blog part 1 on wallhacks via DX9/11 Z-buffer hooks, DLL injection, and inline hooking.  
  <https://theori.io/ko/blog/game-hacking-1>
- `[windows-internals | medium]` Hackyboiz 2025 Korean writeup on Windows ALPC (Advanced Local Procedure Call) internals.  
  <https://hackyboiz.github.io/2025/11/29/gongjae/Windows_ALPC/KR/>
- `[windows-internals | medium]` Korean hackyboiz blog post overviewing Windows kernel mitigation bypasses (kCFG, PreviousMode, SeDebugPrivilege, IoRing).  
  <https://hackyboiz.github.io/2024/12/08/l0ch/bypassing-kernel-mitigation-part1/ko/>
- `[windows-internals | medium]` Korean hackyboiz writeup on Win11 25H2 nonpaged pool overflow exploitation via HEVD using ExAllocatePool2/3 and segment heap.  
  <https://hackyboiz.github.io/2026/11/19/minzu/Windows_NonpagedPool_Exploit/KR/>
- `[windows-internals | medium]` Korean walkthrough of WTF snapshot fuzzer applied to afd.sys Windows kernel component.  
  <https://hackyboiz.github.io/2026/06/23/Libera/wtf-windows-kernel-fuzzing-part1/Kr/>
- `[windows-internals | medium]` Korean writeup chaining mskssrv.sys MDL abuse with CVE-2023-29360 for SYSTEM EoP.  
  <https://hackyboiz.github.io/2026/08/15/banda/Wipeload_step8/KR/>
- `[cheat-dev-general | low]` Korean Boannews article (desktop mirror) on Discord-distributed cheat malware infecting non-players.  
  <http://www.boannews.com/media/view.asp?idx=99344&kind=14>
- `[cheat-market | low]` Dogdrip explainer on cheat market economics and profit thresholds versus anti-cheat strength.  
  <https://www.dogdrip.net/422044805>
- `[fortnite-direct | low]` Clien Korean forum general Fortnite discussion thread.  
  <https://www.clien.net/service/board/park/12989233>
- `[fortnite-direct | low]` Clien thread comparing Fortnite and PUBG design.  
  <https://www.clien.net/service/board/park/12457267>
- `[game-reversing-general | low]` Korean Dogdrip introductory post on game hacks covering memory manipulation and FPS graphics-hook wallhacks.  
  <https://www.dogdrip.net/651115694>
- `[game-reversing-general | low]` Ruliweb beginner game hacking intro covering OS/kernel/RE prerequisites for anti-cheat bypass.  
  <https://bbs.ruliweb.com/etcs/board/300780/read/47941658>
- `[game-reversing-general | low]` Theori hiring CTF review covering Dream DRM mobile reversing with Frida, JNI, and repackaging.  
  <https://theori.io/ko/blog/theori-offensive-security-researcher-hiring-ctf-review>
- `[game-reversing-general | low]` Theori KR author index page for Frontier Squad listing game-hack series and OS X kernel exploit writeups.  
  <https://theori.io/ko/blog/author/frontier-squad-441623>
- `[generic-anticheat | low]` DCInside Pathfinder (Apex Legends) minor gallery thread on cheat ecosystem and anti-cheat chatter.  
  <https://gall.dcinside.com/mgallery/board/view/?id=pathfinder&no=121465>
- `[generic-anticheat | low]` DCInside Dead by Daylight gallery mobile thread about cheaters and anti-cheat patterns.  
  <https://m.dcinside.com/board/dbd/2372817>
- `[generic-anticheat | low]` Clien thread about iOS KernBypass fakevar tweak for jailbreak detection evasion.  
  <https://www.clien.net/service/board/cm_iphonien/15012308>
- `[generic-anticheat | low]` Korean Dogdrip write-up on anti-cheat architecture, Xtrap kernel-mode detection, user vs kernel mode.  
  <https://www.dogdrip.net/179105452>
- `[generic-anticheat | low]` Ruliweb news post on Genshin hacked account trade and detection tips circulating on FMKorea.  
  <https://bbs.ruliweb.com/news/board/300007/read/2347690>
- `[generic-anticheat | low]` Dogdrip inventory post of LoL cheats including drop hack, skin hack and Anti-AFK on Clien LoL board.  
  <https://www.dogdrip.net/dogdrip/554648360?amp%3Bpage=1&category=82649613&cpage=1>
- `[generic-anticheat | low]` Dogdrip thread about R6 Siege cheater caught by anti-cheat with implausible excuses.  
  <https://www.dogdrip.net/466347080>
- `[generic-anticheat | low]` Dogdrip thread on Tarkov cheater wave, BSG weekly ban numbers and anti-cheat roadmap.  
  <https://www.dogdrip.net/115427953>
- `[generic-anticheat | low]` Dogdrip post on CN cheater prevalence and anti-cheat successes in Fall Guys, R6 and Valorant.  
  <https://www.dogdrip.net/dogdrip/179745739?cpage=1>
- `[generic-anticheat | low]` FMKorea best-post thread on PUBG's optional anti-cheat failing after nine months of prep, with false ban discussion.  
  <https://www.fmkorea.com/best/3093742687>
- `[generic-anticheat | low]` FMKorea best-post thread on Fall Guys EAC adoption with hidden cheater-only troll island matchmaking.  
  <https://www.fmkorea.com/best/5534527197>
- `[generic-anticheat | low]` Korean Fmkorea humor thread discussing why Chinese players frequently use cheats across games including Fall Guys, R6, and Valorant.  
  <https://fmkorea.com/index.php?cpage=7&document_srl=9404937626&mid=humor>
- `[generic-anticheat | low]` Korean Fmkorea thread on PUBG's optional anti-cheat failing within 10 minutes and resulting false-ban discussion.  
  <https://www.fmkorea.com/7544035533>
- `[generic-anticheat | low]` Fmkorea best-post thread on Fall Guys EAC adoption and a hidden cheater-only troll-island matchmaking segregation.  
  <https://www.fmkorea.com/best/10332950510>
- `[generic-anticheat | low]` Fmkorea best-post thread on Escape from Tarkov hack saturation with Fortnite EAC comparison comments.  
  <https://www.fmkorea.com/best/7909431333>
- `[generic-anticheat | low]` Korean GeekNews thread on the Rainbow Six Siege hack incident and kernel anti-cheat vs Linux debate.  
  <https://news.hada.io/topic?id=25396>
- `[generic-anticheat | low]` Boannews search-results index for the keyword 치트 (cheat) listing all cheat/anti-cheat articles.  
  <https://www.boannews.com/search/news_total.asp?search=title&find=%C4%A1%C6%AE>
- `[hwid-spoof | low]` Secondary KR hardban-related informational page from a macro/spoofer vendor site (punycode domain).  
  <https://www.xn--dl5bw2md5f.net/information/undefined-4>
- `[hypervisor-bypass | low]` Korean Hyper-V 1-day analysis of CVE-2024-38080 via patch diff on Vid!VidExoBrokerIoctlReceive overflow.  
  <https://hackyboiz.github.io/2024/09/01/pwndorei/hyperv-1dayclass_CVE-2024-38080/>
- `[kernel-driver-dev | low]` Hackyboiz Korean post likely covering Windows driver/kernel exploitation topic from May 2021.  
  <https://hackyboiz.github.io/2021/05/28/l0ch/2021-05-28/>
- `[legal-case | low]` Clien news post on PUBG dropping its lawsuit against Epic over Fortnite.  
  <https://www.clien.net/service/board/news/12290864>
- `[meta-tool-reference | low]` Theori KR blog category index page for Web2/system security posts.  
  <https://theori.io/ko/blog/category/web2-security>
- `[meta-tool-reference | low]` Theori KR blog post recommending security/reversing books including reverse engineering core principles.  
  <https://theori.io/ko/blog/cyber-security-book-recommendations>
- `[meta-tool-reference | low]` Theori KR post recommending 10 DreamHack wargames across crypto, reversing, pwn, and web categories.  
  <https://theori.io/ko/blog/dreamhack-wargame-recommendation>
- `[news-generic | low]` Korean Dogdrip news post on PUBG dropping its lawsuit against Epic Games over Fortnite.  
  <https://www.dogdrip.net/37186771>
- `[vanguard-reverse | low]` FMKorea thread discussing Valorant's Vanguard Ring 0 kernel operation and boot-time load.  
  <https://www.fmkorea.com/3925380941>
- `[vanguard-reverse | low]` Ruliweb thread about Vanguard Error 004 Win11 troubleshooting and OBS conflicts.  
  <https://bbs.ruliweb.com/pc/board/300007/read/2208486>
- `[vanguard-reverse | low]` Ruliweb news item on Riot Vanguard performing aggressive remediation requiring OS reinstall for cheaters.  
  <https://bbs.ruliweb.com/news/read/136645>
- `[vanguard-reverse | low]` Ruliweb thread on Vanguard frame drops and utility program conflicts during the Valorant beta era.  
  <https://bbs.ruliweb.com/family/4526/board/300143/read/77262411>
- `[vanguard-reverse | low]` Ruliweb news on Riot statement about Vanguard features intentionally gated during beta.  
  <https://bbs.ruliweb.com/game/85360/read/5>
- `[vanguard-reverse | low]` Ruliweb humor/forum post on using Vanguard as PC security, only active while Valorant runs.  
  <https://bbs.ruliweb.com/news/board/300007/read/2359095>
- `[vanguard-reverse | low]` Ruliweb thread on Vanguard blocking CPU temperature monitoring utilities.  
  <https://bbs.ruliweb.com/family/4526/board/300143/read/77270993>
- `[vanguard-reverse | low]` Clien LoL board thread explaining Vanguard BIOS/Secure Boot/TPM precheck features.  
  <https://www.clien.net/service/board/cm_lol/6014708>
- `[vanguard-reverse | low]` Dogdrip thread on Vanguard LoL screen-capture module controversy.  
  <https://www.dogdrip.net/100360310>
- `[misc-off-scope | off-topic]` Theori 2024 corporate rebranding announcement post.  
  <https://theori.io/ko/blog/rebranding-2024>
- `[misc-off-scope | off-topic]` Theori culture piece analyzing MBTI results of 22 hackers.  
  <https://theori.io/ko/blog/hacker-mbti>
- `[misc-off-scope | off-topic]` Theori white-hat aptitude test guiding readers toward web, system, or reversing tracks.  
  <https://theori.io/ko/blog/hacking-test>

### Turkish  _(n=53)_

- `[eac-reverse | high]` TurkHackTeam Turkish forum thread asking how to bypass Easy Anti-Cheat.  
  <https://www.turkhackteam.org/konular/easy-anti-cheat-bypass-nasil-yapabilirim.2085542/>
- `[eac-reverse | high]` TurkMMO Turkish forum thread sharing Easy Anti-Cheat bypass discussion and source files.  
  <https://forum.turkmmo.com/konu/3833485-easy-anti-cheat-bypass-ve-kaynak-dosyalari/>
- `[eac-reverse | high]` Turkish TurkHackTeam thread on Rust EAC bypass via Ring0 callbacks, driver IRP dispatch, and malicious .sys.  
  <https://www.turkhackteam.org/konular/eac-bypass-nasil-yapabilirim.2085542/>
- `[fortnite-direct | high]` ForgeCheats Turkish landing page for Fortnite Prime aimbot+ESP cheat at $10.  
  <https://forgecheats.com/tr/game/fortnite/prime/>
- `[fortnite-direct | high]` ForgeCheats Turkish product page for IGNITE Fortnite cheat at $32 supporting v39+.  
  <https://forgecheats.com/tr/game/fortnite/ignite/>
- `[fortnite-direct | high]` ForgeCheats Turkish product page for Vengeance Fortnite legit-style aimbot with SpeedHack.  
  <https://forgecheats.com/tr/game/fortnite/vengeance/>
- `[fortnite-direct | high]` Turkish product page selling Fortnite ESP+aimbot at $35/mo or $150 lifetime.  
  <https://fortniteaimbot.com/tr/fortnite-esp-hack/>
- `[fortnite-direct | high]` TurkMMO fortnite-hile tag archive aggregating Fortnite cheat threads.  
  <https://forum.turkmmo.com/tags/fortnite-hile/>
- `[fortnite-direct | high]` Hera.gg Turkish vendor selling undetected Fortnite cheats with 3/7/30-day tiers.  
  <https://hera.gg/tr/fortnite-hile-satin-al/>
- `[fortnite-direct | high]` Turkish blog describing Fortnite aimbot/wallhack hotkeys F1/F2/Home.  
  <https://trcep.com/fortnite-aimbot-wallhack-hilesi/>
- `[fortnite-direct | high]` NeOldu Turkish article listing Fortnite cheats.  
  <https://www.neoldu.com.tr/fortnite-hileleri-43919h.htm>
- `[fortnite-direct | high]` TurkMMO thread with Fortnite cheat sales listings for Arcane and Major providers.  
  <https://forum.turkmmo.com/konu/3872258-fortnite-hile-satin-al-buy-cheat/>
- `[fortnite-direct | high]` MemoryHackers fortnite-hile tag archive featuring Sapphire Fortnite aimbot discussions.  
  <https://memoryhackers.org/tags/fortnite-hile/>
- `[fortnite-direct | high]` VModz Turkish vendor Fortnite cheat purchase page.  
  <https://vmodz.net/fortnite-hile-satin-al/>
- `[hwid-spoof | high]` ForgeCheats Turkish blog on HWID spoofer errors including RAID0 and van152 Fortnite tournament client fixes.  
  <https://forgecheats.com/tr/blog/oshibki-spufinga-zheleza/>
- `[byovd-kernel | medium]` Turkish TurkHackTeam thread on prerequisites for Ring-0 kernel-level bypass (WDM/KMDF, PatchGuard, IDA/Ghidra/WinDbg).  
  <https://www.turkhackteam.org/konular/ring-0-kernel-level-security-bypass-nasil-yapilir.2075533/>
- `[byovd-kernel | medium]` Turkish THT thread on writing a Rust kernel driver (via Gemini jailbreak) for Vanguard cheats.  
  <https://www.turkhackteam.org/konular/hile-yardim.2088317/>
- `[cheat-dev-general | medium]` TurkHackTeam thread recommending GHA, GuidedHacking, UC, MPGH for learning cheat development.  
  <https://www.turkhackteam.org/konular/oyun-hilesi-nasil-kodlanir.2051170/>
- `[cheat-market | medium]` Turkish cheat vendor Hilecim selling undetected aimbots for Fortnite/CS2/Rust/BO6.  
  <https://hilecim.com/>
- `[cheat-market | medium]` Hilevadisi Turkish cheat store selling Fortnite/Valorant/Rust/CS2 plus HWID spoofer with crypto pay.  
  <https://hilevadisi.com/>
- `[eac-reverse | medium]` TurkMMO thread describing start_protected_game.exe trick to launch Elden Ring without EAC for trainers.  
  <https://forum.turkmmo.com/konu/3880348-elden-ring-hile-trainer/>
- `[fortnite-direct | medium]` DonanimHaber main Fortnite thread with cheater sightings and long-range headshot discussion.  
  <https://forum.donanimhaber.com/fortnite-ana-konu--81577762-6>
- `[fortnite-direct | medium]` Turkish fortniteaimbot.com blog guide on Fortnite reboot plays strategy.  
  <https://fortniteaimbot.com/tr/blog/fortnite-reboot-plays-guide/>
- `[generic-anticheat | medium]` TurkHackTeam Turkish forum thread asking how to bypass kernel-level anti-cheats.  
  <https://www.turkhackteam.org/konular/kernel-duzeyde-calisan-anticheatleri-nasil-asabilirim.2087975/>
- `[generic-anticheat | medium]` TurkHackTeam Turkish forum thread on bypassing anti-cheat systems.  
  <https://www.turkhackteam.org/konular/bypass-anticheat.1832766/>
- `[generic-anticheat | medium]` Turkish THT thread sharing a Gemini jailbreak prompt listing EAC/BE/Vanguard/VAC bypass capabilities.  
  <https://www.turkhackteam.org/konular/gemini-3-5-flash-lite-jailbreak.2087653/>
- `[generic-anticheat | medium]` TurkMMO thread on C++ Bypass.dll injection targeting Rascal Anti-Cheat.  
  <https://forum.turkmmo.com/konu/3962056-rascal-ac-bypass/>
- `[generic-anticheat | medium]` TurkMMO tag index aggregating Rascal/Uriel AC bypass threads and HWID ban removal services.  
  <https://forum.turkmmo.com/tags/rascal-bypass/>
- `[generic-anticheat | medium]` TurkMMO thread on rebuilding Cheat Engine with renamed strings to evade anti-cheat detection.  
  <https://forum.turkmmo.com/konu/3926334-ce-origins-ninjeye-anticheat-problem/>
- `[hwid-spoof | medium]` Turkish blog guide explaining what an HWID spoofer is and how permanent spoofers work.  
  <https://bulkscript.com/blog/hwid-spoofer-nedir-kalici-spoofer-rehberi>
- `[hwid-spoof | medium]` Turkish HWID spoofer vendor for Valorant/Apex/Fortnite.  
  <https://hwidspoofer.com.tr/>
- `[hwid-spoof | medium]` WoxCheats Silver-tier HWID spoofer product page priced around 800-950 TL monthly.  
  <https://www.woxcheats.com/hwidspoofer2.html>
- `[hwid-spoof | medium]` hwid.com.tr product page selling HWID spoofer that virtualizes hardware identifiers for 1099-1999 TL.  
  <https://hwid.com.tr/urun/hwid-spoofer/>
- `[hwid-spoof | medium]` MemoryHackers thread where users report HWID spoofer failures on Valorant/Fortnite.  
  <https://memoryhackers.org/konular/hwid-spoofer-nasil-kullanilir.293634/>
- `[hwid-spoof | medium]` Turkish RealityCheats forum spoofer tag index covering HWID spoofers for Valorant/Vanguard/EAC/BattlEye.  
  <https://realitycheats.com/tags/spoofer/>
- `[legal-case | medium]` DonanimHaber news article on Epic Games suing a 14-year-old Fortnite cheater (2018).  
  <https://www.donanimhaber.com/Fortniteda-hile-yapan-14-yasindaki-cocuk-yapimci-sirket-tarafindan-mahkemeye-verildi--99410>
- `[legal-case | medium]` DonanimHaber news article on Epic suing Golden Modz / Excentric YouTubers for Fortnite cheat sales.  
  <https://www.donanimhaber.com/Epic-Games-hile-satisi-yapan-YouTuber-larin-pesine-dustu--104232>
- `[legal-case | medium]` TurkMMO news on $175k fine and lifetime Fortnite ban against a cheater.  
  <https://www.turkmmo.com/fortnite-hile-para-cezasi-h1000144939.html>
- `[vanguard-reverse | medium]` Turkish TurkHackTeam thread on Valorant Vanguard bypass via sc stop plus pipe/DNS cache tricks.  
  <https://www.turkhackteam.org/konular/valorant-vanguard-nasil-bypass-edilir.2083182/>
- `[vanguard-reverse | medium]` Turkish TurkHackTeam thread asking how to bypass Valorant Vanguard.  
  <https://www.turkhackteam.org/konular/valorant-vanguard-nasil-bypasslerim.2084833/>
- `[vanguard-reverse | medium]` Turkish THT thread discussing Valorant Vanguard bypass questions and kernel driver approaches.  
  <https://www.turkhackteam.org/konular/valorant-bypas-sorulariniz.2085414/>
- `[cheat-dev-general | low]` Turkish MMO/cheat forum root index page.  
  <https://forum.turkmmo.com/>
- `[cheat-market | low]` DonanimArsivi thread discussing trust of cheat-global site and EAC NullClient errors.  
  <https://forum.donanimarsivi.com/konu/cheat-global-guvenilir-mi.1100671/>
- `[eac-reverse | low]` Turkish Donanım Arşivi forum thread asking what Easy Anti-Cheat is.  
  <https://forum.donanimarsivi.com/konu/easy-anti-cheat-ne-demek.522159/>
- `[eac-reverse | low]` TurkMMO thread on launching 7 Days to Die without EAC via Steam option and 7dLauncher.exe tweak for trainer use.  
  <https://forum.turkmmo.com/konu/3957717-7-days-to-die-trainer-sinirsiz-can-aclik-su-aninda-insa-ve-yaratici-mod-hileleri/>
- `[eac-reverse | low]` DonanimArsivi thread on Elden Ring Turkish patch that disables EAC during installation.  
  <https://forum.donanimarsivi.com/konu/elden-ring-turkce-yama.581599/>
- `[eac-reverse | low]` DonanimArsivi thread on using Cheat Engine with Elden Ring under EAC.  
  <https://forum.donanimarsivi.com/konu/elden-ring-cheat-enginede-tik-nasil-atilir.815169/>
- `[fortnite-direct | low]` DonanimHaber Xbox Series S main thread touching on Fortnite controller aim-assist nerf.  
  <https://forum.donanimhaber.com/xbox-series-s-ana-konu-yeni-nesil-oyun-konsolu-diamond-elite-platinum-plus--141171527-1410>
- `[generic-anticheat | low]` DonanimHaber news article on ML-based cross-console aimbot cheat software.  
  <https://www.donanimhaber.com/konsollarda-rahatca-calisan-yeni-bir-hile-yazilimi-ortaya-cikti--135861>
- `[hwid-spoof | low]` Turkish Spotify podcast episode explaining HWID bans and spoofers in 2026.  
  <https://open.spotify.com/episode/6jWIegdZn5A6Fn7aRu3OSZ>
- `[news-generic | low]` DonanimHaber hub page aggregating cheat-related articles on Fortnite/Valorant/CoD.  
  <https://www.donanimhaber.com/oyun-hileleri>
- `[news-generic | low]` DonanimHaber Turkish-language index of cheating-related news articles.  
  <https://www.donanimhaber.com/hile>
- `[misc-off-scope | off-topic]` DonanimArsivi CreamAPI DLC unlock guide warning against EAC/BattlEye-protected titles.  
  <https://forum.donanimarsivi.com/konu/ucretli-steam-epic-ubisoft-dlcleri-bedavaya-alma-creamapi.487421/>

### Polish  _(n=41)_

- `[battleye-reverse | high]` Polish cshacked.pl 2017 Fortnite FortHookV2 BattlEye bypass tutorial using NoEye injector by Schnocker.  
  <https://www.cshacked.pl/forthookv2-obej%C5%9Bcie-battleye-14102017-t111576/>
- `[battleye-reverse | high]` Polish cshacked.pl 2017 BattlEye bypass guide using Process Hacker to stop BEDaisy and inject with Extreme Injector.  
  <https://www.cshacked.pl/jak-obej%C5%9B%C4%87-battleeye-12102017-t111485/>
- `[eac-reverse | high]` CSHacked thread sharing Hosachi's EAC Forcer tool that forces Fortnite to launch with EAC only, disabling BattlEye.  
  <https://www.cshacked.pl/hosachis-eac-forcer-fortnite-t175453/>
- `[eac-reverse | high]` CSHacked thread for Hosachi's Cleaner removing EAC/BE traces after ban on Fortnite and other EAC games.  
  <https://www.cshacked.pl/hosachis-cleaner-fortnite-oraz-inne-gry-z-eac-t175177/>
- `[eac-reverse | high]` Polish cshacked.pl PoC thread on running HumanAim on EAC-protected games with ObRegisterCallbacks discussion.  
  <https://www.cshacked.pl/humanaim-on-eac-poc-t95553/?page=2>
- `[fortnite-direct | high]` CSHacked.pl main Fortnite subforum for cheats, spoofers and bypasses.  
  <https://www.cshacked.pl/fortnite-f660/>
- `[fortnite-direct | high]` Polish CSHacked thread listing Fortnite cheats with EAC/BE bypass state commentary.  
  <https://www.cshacked.pl/lista-cheat%C3%B3w-do-fortnite-i-inne-informacje-t167698/>
- `[fortnite-direct | high]` Polish 2024 Fortnite cheating guide thread covering DMA, FTW firmware, and prices.  
  <https://www.cshacked.pl/poradnik-fortnite-jak-cheatowa%C4%87-t186693/>
- `[fortnite-direct | high]` Polish CSHacked thread discussing Fortnite cheats.  
  <https://www.cshacked.pl/fornite-cheaty-t181449/>
- `[fortnite-direct | high]` CSHacked.pl Fortnite discussions subforum covering DMA firmware, spoofers and cheats.  
  <https://www.cshacked.pl/fortnite-dyskusje-problemy-f665/>
- `[fortnite-direct | high]` CSHacked.pl Fortnite guides subforum with how-to-cheat, unban and spoofer tutorials.  
  <https://www.cshacked.pl/fortnite-poradniki-f689/>
- `[fortnite-direct | high]` 2025 cshacked.pl thread on Proofcore Fortnite cheat undetected status and DMA alternatives.  
  <https://www.cshacked.pl/cheat-fortnite-t188206>
- `[hwid-spoof | high]` Polish CSHacked thread seeking lifetime HWID spoofer for Fortnite.  
  <https://www.cshacked.pl/szukam-lifetime-hwid-spoofera-do-fortnite-t179090/>
- `[hwid-spoof | high]` Polish cshacked.pl thread with user tutorial on removing HWID bans in BattlEye and EAC-protected games based on personal experience.  
  <https://www.cshacked.pl/jak-zdj%C4%85c-hwid-bana-w-grach-z-be-oraz-eac-moje-w%C5%82asne-do%C5%9Bwiadczenie-t184061/>
- `[hwid-spoof | high]` Polish cshacked.pl Fortnite HWID ban thread discussing disk swap, format, router reset.  
  <https://www.cshacked.pl/hwid-ban-t183756/>
- `[hwid-spoof | high]` Polish cshacked.pl Fortnite HWID ban thread covering hardware replacement theories.  
  <https://www.cshacked.pl/hwid-ban-t183156/>
- `[hwid-spoof | high]` Polish cshacked.pl older Fortnite HWID ban discussion thread.  
  <https://www.cshacked.pl/hwid-ban-t125533/>
- `[battleye-reverse | medium]` Polish cshacked.pl fix thread for BattlEye 'test-signing mode not supported' error via bcdedit TESTSIGNING OFF.  
  <https://www.cshacked.pl/b%C5%82%C4%85d-failed-to-initialize-battleye-service-windows-test-signing-mode-not-supported-t119558/>
- `[battleye-reverse | medium]` Polish cshacked.pl thread asking about free BattlEye bypasses with community reply stating none shared.  
  <https://www.cshacked.pl/czy-s%C4%85-jakie%C5%9B-darmowe-bypassy-do-battleeye-t162557/>
- `[cheat-dev-general | medium]` CSHacked.pl Narzedzia (tools) subforum listing cheat tools.  
  <https://www.cshacked.pl/narz%C4%99dzia-f566/?page=3>
- `[cheat-market | medium]` Polish cshacked.pl thread discussing the paid GoCheats HumanAim external cheat for CS:GO.  
  <https://www.cshacked.pl/gocheats-humanaim-t116068/>
- `[hwid-spoof | medium]` Polish cshacked.pl Valorant HWID ban thread covering 120-day ban length and motherboard swap advice.  
  <https://www.cshacked.pl/ban-na-hwid-t182094/>
- `[hwid-spoof | medium]` Polish cshacked.pl Valorant HWID ban removal guide using machine.cfg delete and Pinkmare's tool.  
  <https://www.cshacked.pl/jak-omin%C4%85%C4%87-hwid-bana-w-valorant-t177079/>
- `[cheat-dev-general | low]` Polish cshacked.pl question thread about YimMenu for GTA V with EAC bypass context.  
  <https://www.cshacked.pl/pytanie-odnosnie-yim-t188962>
- `[cheat-dev-general | low]` Index page of Polish cheat forum CSHacked.pl covering czity, bugi, hacki, boty.  
  <https://www.cshacked.pl/index.php>
- `[cheat-dev-general | low]` Root page of CSHacked.pl Polish gaming cheat forum.  
  <https://www.cshacked.pl/>
- `[cheat-market | low]` Polish cshacked.pl archived list of paid CS:GO cheat providers (SourceHack, Iniuria, vermilion, etc.).  
  <https://www.cshacked.pl/lista-p%C5%82atnych-cheat%C3%B3w-do-csgo-t117829/>
- `[cheat-market | low]` Polish cshacked.pl thread with CS cheat recommendations for main accounts and legit-looking stats advice.  
  <https://www.cshacked.pl/najlepsze-cheaty-pod-maina-t167775/>
- `[cheat-market | low]` Polish cshacked.pl user request for a ~50 PLN CS:GO paid cheat.  
  <https://www.cshacked.pl/szukam-dobry-hack-~50-z%C5%82-t66247/>
- `[cheat-seller | low]` Polish cshacked.pl thread with reviews and questions about the GoCheats cheat provider.  
  <https://www.cshacked.pl/gocheats-opinia-i-pytanie-t99966/>
- `[cheat-seller | low]` Polish cshacked.pl GoCheats purchase thread with HumanAim pricing in PLN/PSC.  
  <https://www.cshacked.pl/gocheats-opinie-i-sprawa-kupna-t87194/>
- `[cheat-seller | low]` Polish cshacked.pl general GoCheats CS discussion thread.  
  <https://www.cshacked.pl/gocheats-t141134/>
- `[generic-anticheat | low]` Polish cshacked.pl thread on GTA V Online mod menu with BattlEye handling via launcher -nobattleye option.  
  <https://cshacked.pl/gta-v-online-170-mod-menu-fsl-local-gtao-saves-t185670/?page=4>
- `[generic-anticheat | low]` Steam community discussion thread (Polish locale) for app 304930 relating to cheats/anti-cheat.  
  <https://steamcommunity.com/app/304930/discussions/0/217691032435363081/?l=polish>
- `[hwid-spoof | low]` Polish cshacked.pl thread confirming FiveM HWID ban auto-lifts after 14 days.  
  <https://www.cshacked.pl/fivem-czy-to-jest-hwid-ban-t163905/>
- `[hwid-spoof | low]` Polish cshacked.pl user figo283 profile posts listing, covering HWID bans and cheat topics.  
  <https://www.cshacked.pl/figo283-m82180/zawartosc/?type=forums_topic_post>
- `[hwid-spoof | low]` Polish cshacked.pl Unturned HWID ban thread noting disk-based ban reapplies on drive reconnect.  
  <https://www.cshacked.pl/unturned-czy-ban-jest-na-hwid-t176420/>
- `[vac-anticheat | low]` Polish cshacked.pl 2018 HWID ban discussion for CS:GO and VAC behavior.  
  <https://www.cshacked.pl/hwid-ban-csgo-t131522/>
- `[vac-anticheat | low]` Polish cshacked.pl thread comparing VAC vs HWID/IP bans with phone number carryover note.  
  <https://www.cshacked.pl/vac-a-ban-na-hwid-ip-t179187/>
- `[cheat-dev-general | off-topic]` Polish cshacked.pl thread for a GTA V Online 1.71 Enhanced mod menu stats editor.  
  <https://www.cshacked.pl/gta-v-online-171-enhanced-mod-menu-stats-editor-t187770/>
- `[misc-off-scope | off-topic]` Polish cshacked.pl thread for an RL Tibia CloudBot.  
  <https://www.cshacked.pl/rl-tibia-cloudbot-t166323/>

### Vietnamese  _(n=29)_

- `[account-market | medium]` Vietnamese GameK article on a 14-year-old joining a Fortnite account-cracking crew.  
  <https://gamek.vn/gia-nhap-biet-doi-hack-fortnite-cau-be-14-tuoi-bong-choc-doi-doi-tro-thanh-nguoi-giau-co-20190102122120041.chn>
- `[dma-hardware | medium]` Voz Battlefield 6 thread with technical DMA-cheat chatter about secondary PC and firmware spoofing as wifi/sound card.  
  <https://voz.vn/t/pc-ps-action-multiplayer-battlefield-6.1127062/page-32>
- `[fortnite-direct | medium]` GameK Vietnamese article on a Fortnite Fatal Fields underground bug abuse technique to kill opponents undetected.  
  <https://gamek.vn/fortnite-khong-phai-hack-cheat-day-chinh-la-bug-game-khien-ban-co-the-don-tho-va-tieu-diet-doi-thu-ma-khong-he-bi-phat-hien-20180115093518016.chn>
- `[hwid-spoof | medium]` Voz Vietnamese thread on Valorant/Vanguard HWID ban recovery, replies recommending PhantomSpoofer for Vanguard/EAC/BE/Ricochet.  
  <https://voz.vn/t/may-nha-bi-ban-hwid-thi-can-thay-linh-kien-gi-a.995725/>
- `[fortnite-direct | low]` GameK Vietnamese news tag hub aggregating Fortnite coverage.  
  <https://gamek.vn/fortnite.htm>
- `[fortnite-direct | low]` GameK Vietnamese news tag hub for Fortnite Battle Royale coverage.  
  <https://gamek.vn/fortnite-battle-royale.htm>
- `[fortnite-direct | low]` Vietnamese GameK article on Ninja's darker side, tangent to FaZe Jarvis aimbot ban.  
  <https://gamek.vn/la-streamer-so-mot-the-gioi-nhung-ninja-cung-co-nhung-mang-toi-it-nguoi-biet-toi-nhu-the-nay-day-20200324201843375.chn>
- `[game-reversing-general | low]` Vietnamese GameVN thread with tutorials on making game trainers and exploits.  
  <http://gamevn.com/threads/hack-game-make-trainer-exploit-trainer-tuts.128213/>
- `[game-reversing-general | low]` Vietnamese GameVN detailed guide and discussion on Cheat Engine and ArtMoney.  
  <http://gamevn.com/threads/huong-dan-chi-tiet-va-ban-luan-ve-cheat-engine-va-artmoney.594626/>
- `[game-reversing-general | low]` Vietnamese GameVN thread sharing Cheat Engine 6.1 from June 2011.  
  <https://forum.gamevn.com/threads/cheat-engine-6-1-07-06-2011.825991/>
- `[game-reversing-general | low]` Vietnamese GameVN Cheat Engine tutorial thread.  
  <http://gamevn.com/threads/huong-dan-cheat-engine-tutorial.772860/>
- `[game-reversing-general | low]` Voz Vietnamese nostalgia thread reminiscing about hacking old games like Crossfire, Audition, and VLTK.  
  <https://voz.vn/t/thoi-tre-trau-ai-tung-hack-game.467414/page-6>
- `[game-reversing-general | low]` Voz Vietnamese thread complaining about rampant cheating in Crossfire.  
  <https://voz.vn/t/hack-cf-gio-ba-that.44961/>
- `[game-reversing-general | low]` GameVN Vietnamese long-running tutorial thread on Cheat Engine and ArtMoney memory editing.  
  <https://forum.gamevn.com/threads/huong-dan-chi-tiet-va-ban-luan-ve-cheat-engine-va-artmoney.594626/page-2>
- `[generic-anticheat | low]` VN-Z Vietnamese thread on Mirillis Action screen recorder noting it works with BattlEye/EAC games like Fortnite.  
  <https://vn-z.vn/threads/mirillis-action-phan-mem-quay-video-man-hinh.5473/>
- `[generic-anticheat | low]` GameK Vietnamese news tag hub aggregating 'cheat' coverage.  
  <https://gamek.vn/cheat.htm>
- `[legal-case | low]` Voz Vietnamese discussion of the Apple vs Epic Games DMA (EU Digital Markets Act) legal fight.  
  <https://voz.vn/t/apple-lai-gay-chien-voi-epic-games.930013/>
- `[cheat-dev-general | adjacent]` Vietnamese blog on CreeHack, an Android in-app purchase cheat without root.  
  <https://yeuapk.com/creehack-full-hack-game-khong-can-root-cho-android/>
- `[cheat-dev-general | adjacent]` Vietnamese tutorial on using GameCIH to cheat Android games.  
  <http://yeuapk.com/huong-dan-hack-game-cho-android-voi-gamecih-co-hinh-anh/>
- `[game-reversing-general | off-topic]` GameVN Vietnamese thread on cheating/value hacking PS1 Tearing Saga.  
  <http://gamevn.com/threads/hack-toan-tap-tearing-saga.413671/page-5>
- `[game-reversing-general | off-topic]` GameVN Vietnamese thread sharing Fire Emblem 8 GameShark cheat codes.  
  <https://forum.gamevn.com/threads/fe8-cheat.62279/page-2>
- `[game-reversing-general | off-topic]` GameVN Vietnamese request thread for PS1 Houshin Engi cheat codes.  
  <https://forum.gamevn.com/threads/cho-minh-xin-cheat-ps1-aizouban-houshinengi-phong-than.437954/>
- `[game-reversing-general | off-topic]` GameVN Vietnamese guide for using cheat codes/patches on the PCSX2 PS2 emulator.  
  <https://forum.gamevn.com/threads/huong-dan-su-dung-cheat-code-patch-tren-pcsx2.752766/>
- `[legal-case | off-topic]` VN-Z Vietnamese news thread on Apple terminating Epic Games' developer account.  
  <https://vn-z.vn/threads/tai-khoan-dev-cua-epic-chinh-thuc-bi-apple-huy.25950/>
- `[misc-off-scope | off-topic]` Vietnamese GameVN thread about MapleStory private server (lậu).  
  <https://forum.gamevn.com/threads/private-ms-server-lau.440710/>
- `[misc-off-scope | off-topic]` Voz Vietnamese thread on Google Play refund cheating scheme unrelated to anti-cheat research.  
  <https://voz.vn/t/cheat-refund-game-chplay.84623/>
- `[misc-off-scope | off-topic]` VN-Z Vietnamese thread sharing IObit Driver Booster Pro portable with incidental Fortnite Chapter 5 driver mention.  
  <https://vn-z.vn/threads/iobit-driver-booster-pro-v-11-2-0-46-portable.28979/>
- `[misc-off-scope | off-topic]` GameVN Vietnamese thread sharing a general Vietnamese Hacker Handbook document.  
  <https://forum.gamevn.com/threads/so-tay-hacker-hay-lem-ne.599922/>
- `[misc-off-scope | off-topic]` GameK Vietnamese news tag page aggregating 'account hacking' stories.  
  <https://gamek.vn/hack-tai-khoan.htm>

### Czech  _(n=23)_

- `[eac-reverse | high]` Czech root.cz news article covering Epic's Fortnite Linux beta with EAC v2 using systemd, eBPF, and UEFI Secure Boot.  
  <https://www.root.cz/zpravicky/epic-games-prinasi-fortnite-na-linux-beta-verze-s-eac-v2-vyuziva-systemd/>
- `[fortnite-direct | high]` Czech hrej.cz article on Epic's 2025 Fortnite lawsuit, lifetime bans and DDoS on streamers.  
  <https://hrej.cz/article/cheateri-ve-fortnite-celi-dozivotnimu-banu-a-zalobe-od-epic-games>
- `[fortnite-direct | high]` Czech playzone.cz article on Epic's 2025 lawsuit against Sincey Cheats and Vanta Cheats makers.  
  <https://www.playzone.cz/clanky/226186-tak-se-nam-libi-tentokrat-je-epic-kdo-podava-zalobu-na-tvurce-cheatu-do-fortnite>
- `[fortnite-direct | high]` Czech playzone.cz article on Fortnite tournament rules citing EAC ML detection, DMA hardware cheats and TPM/Secure Boot.  
  <https://www.playzone.cz/clanky/224998-nekonecny-boj-proti-cheaterum-pokracuje-fortnite-zavedl-nova-pravidla-pro-ucast-v>
- `[fortnite-direct | high]` Czech playzone.cz article on Fortnite Galaxy Cup aimbot scandal and UE transition anti-cheat gap.  
  <https://www.playzone.cz/clanky/216512-skandal-ve-fortnite-galaxy-cupu-byl-odhalen-podvodnik-zrejme-nebyl-jediny>
- `[fortnite-direct | high]` Czech playzone.cz 2026 article on Fortnite tournaments requiring kernel-level EAC, ML and mandatory PC security.  
  <https://www.playzone.cz/clanky/228520-epic-utahuje-srouby-turnaje-ve-fortnite-budou-nove-jen-pro-pc-s-aktivnim-zabezpecenim>
- `[fortnite-direct | high]` Czech playzone.cz article on Epic's controversial Fortnite cheater amnesty wave giving second chances.  
  <https://www.playzone.cz/clanky/225646-epic-games-vypustilo-kontroverzni-vlnu-odpustku-spousta-podvodniku-dostala-druhou>
- `[legal-case | high]` Czech playzone.cz article on Fortnite player hit with ~4M CZK fine and lifetime ban.  
  <https://www.playzone.cz/clanky/226302-hrac-dostal-pokutu-skoro-4-miliony-korun-dozivotni-zakaz-na-fortnite>
- `[eac-reverse | medium]` Czech root.cz reader comment thread debating EAC v1 userspace vs v2 kernel integration on Linux Fortnite.  
  <https://www.root.cz/zpravicky/epic-games-prinasi-fortnite-na-linux-beta-verze-s-eac-v2-vyuziva-systemd/nazory/>
- `[fortnite-direct | medium]` Older Czech hrej.cz article on Epic coordinating Fortnite cheat bans.  
  <https://hrej.cz/article/epic-banuje-podvodniky-ve-fortnite>
- `[fortnite-direct | medium]` playzone.cz Fortnite anti-cheat tag aggregator page.  
  <https://www.playzone.cz/tagy/18269-fortnite-anti-cheat>
- `[fortnite-direct | medium]` Czech playzone.cz article on Czech Fortnite scene cheating, TikTok-promoted cheats and Alkan report.  
  <https://www.playzone.cz/clanky/214294-i-na-ceske-scene-jsou-podvodnici-jako-doma-fortnite-komunita-se-bouri>
- `[fortnite-direct | medium]` Czech playzone.cz 2022 article on Fortnite adding Byfron/Hyperion anti-cheat alongside EAC and BattlEye.  
  <https://www.playzone.cz/clanky/207790-posledni-aktualizace-byla-nejdulezitejsi-za-posledni-rok-epic-games-podvodnikum>
- `[fortnite-direct | medium]` Czech root.cz article on Epic Games Launcher performance on Linux as prep for EAC v2 Fortnite support.  
  <https://www.root.cz/zpravicky/epic-games-launcher-bezi-v-linuxu-a-je-vyrazne-rychlejsi/>
- `[fortnite-direct | medium]` Czech root.cz news on Epic's goal of supporting the widest set of Linux distros for Fortnite/EAC.  
  <https://www.root.cz/zpravicky/epic-games-chce-podporovat-co-nejvice-linuxovych-distribuci/>
- `[eac-reverse | low]` Czech hrej.cz article on DICE/EA anti-cheat stance referencing EAC on Apex Legends.  
  <https://hrej.cz/article/dice-chce-mit-pozitivni-hrace-cheatery-bude-nekompromisne-banovat>
- `[fortnite-direct | low]` Czech hrej.cz Fortnite Chapter 1 nostalgia writeup.  
  <https://hrej.cz/article/pojd-hrat-fortnite-nestavi-se-tam>
- `[fortnite-direct | low]` Czech reader comments on Epic's Linux distro support plans for Fortnite.  
  <https://www.root.cz/zpravicky/epic-games-chce-podporovat-co-nejvice-linuxovych-distribuci/nazory/>
- `[generic-anticheat | low]` Czech hrej.cz article on ARC Raiders anti-cheat patch burning cheaters mid-match.  
  <https://hrej.cz/article/arc-raiders-po-patchi-upaluje-cheatery-kteri-se-snazi-obelstit-hru>
- `[generic-anticheat | low]` Czech hrej.cz article comparing Call of Duty console versus PC cheating stats.  
  <https://hrej.cz/article/konzolovi-hraci-call-of-duty-podvadeji-mnohem-mene>
- `[generic-anticheat | low]` Steam community discussion for Insurgency: Sandstorm referencing EasyAntiCheat.  
  <https://steamcommunity.com/app/581320/discussions/0/1742231705656416541/?l=czech>
- `[news-generic | low]` hrej.cz Czech news tag page aggregating all cheat-related articles.  
  <https://hrej.cz/news?tag=cheaty>
- `[misc-off-scope | off-topic]` Czech hrej.cz Fortnite pricing article, tangential to anti-cheat.  
  <https://hrej.cz/article/fortnite-zdrazuje-za-stejne-penize-dostanete-mene-epic-chce-pomoct-zaplatit-ucty>

### Thai  _(n=22)_

- `[fortnite-direct | high]` Blognone Thai news topic hub aggregating Fortnite-related articles including EAC Linux coverage.  
  <https://www.blognone.com/topics/fortnite>
- `[eac-reverse | medium]` Thai Pantip thread about accidentally deleting EasyAntiCheat and reinstalling Fortnite.  
  <https://pantip.com/topic/37302560>
- `[eac-reverse | medium]` Thai Pantip Fortnite/EAC-related troubleshooting thread.  
  <https://pantip.com/topic/41849185>
- `[eac-reverse | medium]` Thai Pantip Fortnite/EAC-related troubleshooting thread.  
  <https://pantip.com/topic/41876746>
- `[eac-reverse | medium]` Thai Pantip thread on EAC stuck at waiting-game stage.  
  <https://pantip.com/topic/38722145/desktop>
- `[eac-reverse | medium]` Thai Pantip thread on EAC launcher not opening Dead by Daylight.  
  <https://pantip.com/topic/39965686>
- `[eac-reverse | medium]` Thai Pantip thread on EAC 'untrusted system file' error for igdumdim32.dll/SafeIPS64.dll.  
  <https://pantip.com/topic/38540256/desktop>
- `[eac-reverse | medium]` Thai Pantip thread on Apex Legends EAC infinite loading.  
  <https://pantip.com/topic/36137881>
- `[eac-reverse | medium]` Thai Pantip thread on Apex Legends EAC failing with driver-signature-disabled error.  
  <https://pantip.com/topic/39373155>
- `[eac-reverse | medium]` Thai Blognone news article covering EasyAntiCheat / Epic Games topics.  
  <https://www.blognone.com/node/151923>
- `[eac-reverse | medium]` Thai Blognone coverage of Qualcomm Snapdragon Control Panel and WoA supporting EAC/BE/Denuvo/ACE/Hyperion.  
  <https://www.blognone.com/node/147778>
- `[eac-reverse | medium]` Thai Blognone news on EAC support for Switch 2 and Windows on Arm.  
  <https://www.blognone.com/node/124942>
- `[eac-reverse | medium]` Steam Community discussion thread (Thai locale) about EasyAntiCheat.  
  <https://steamcommunity.com/discussions/forum/9/1693795812305434558/?l=thai>
- `[epic-docs | medium]` Thai Blognone news about Epic Games Launcher v2 rewritten with AI, Linux version, EAC Fortnite context.  
  <https://www.blognone.com/node/148973>
- `[generic-anticheat | medium]` Blognone Thai news topic hub aggregating anti-cheat articles.  
  <https://www.blognone.com/topics/anti-cheat>
- `[generic-anticheat | medium]` Blognone Thai news article on anti-cheat / EAC Linux topic.  
  <https://www.blognone.com/node/151995>
- `[generic-anticheat | medium]` Blognone Thai news article on anti-cheat or Fortnite EAC topic.  
  <https://www.blognone.com/node/131942>
- `[generic-anticheat | medium]` Blognone Thai news article covering anti-cheat / EAC news.  
  <https://www.blognone.com/node/148821>
- `[epic-docs | low]` Thai Blognone tag index for Epic Games coverage including EAC/Fortnite.  
  <https://www.blognone.com/topics/epic-games>
- `[fortnite-direct | low]` Thai Pantip thread on using mouse/keyboard on PS4 Fortnite without PS Plus.  
  <https://pantip.com/topic/39712082>
- `[fortnite-direct | low]` Thai Pantip thread on topping up Fortnite via Turkey region on PC.  
  <https://pantip.com/topic/41411448/desktop>
- `[vac-anticheat | low]` Thai Pantip discussion comparing Steam VAC with Origin's anti-cheat.  
  <https://pantip.com/topic/40605859>

### German  _(n=8)_

- `[eac-reverse | high]` Golem.de German news article on Epic shipping Easy Anti-Cheat Linux implementation for Fortnite.  
  <https://www.golem.de/news/fortnite-spielbar-epic-games-bringt-easy-anti-cheat-auf-linux-zum-laufen-2612-215957.html>
- `[legal-case | high]` German Notebookcheck article reporting Epic Games' lawsuit against two Fortnite cheaters.  
  <https://www.notebookcheck.com/Gaming-Entwickler-Epic-Games-verklagt-zwei-Fortnite-Cheater.258208.0.html>
- `[generic-anticheat | medium]` Austrian-German shattered.io blog comparing Vanguard/EAC/BattlEye kernel anti-cheats on privacy.  
  <https://shattered.io/at/anti-cheat-datenschutz-vanguard-eac-battleye-2026/>
- `[generic-anticheat | medium]` German shattered.io writeup on GFAC anti-cheat driver CVEs granting SYSTEM privileges.  
  <https://shattered.io/de/gfac-anti-cheat-cve-sicherheitsluecke-2026/>
- `[generic-anticheat | medium]` German shattered.io comparison of Vanguard, Ricochet, and Javelin anti-cheats.  
  <https://shattered.io/de/vanguard-vs-ricochet-vs-javelin-anti-cheat-2026/>
- `[vanguard-reverse | medium]` German shattered.io explainer on Riot Vanguard kernel anti-cheat in 2026.  
  <https://shattered.io/de/vanguard-anti-cheat-2026/>
- `[fortnite-direct | low]` Steam Community thread (Greek UI locale) with a German-language Fortnite discussion.  
  <https://steamcommunity.com/discussions/forum/24/2577696996230544771/?l=greek>
- `[generic-anticheat | low]` German hada.io mirror of an NVIDIA RTX Spark post touching on EAC/BattlEye native support.  
  <https://de.news.hada.io/topic?id=30102>

### Spanish  _(n=7)_

- `[fortnite-direct | high]` Spanish Mezha news that Fortnite is now playable on Linux.  
  <https://mezha.net/es/news/mezha-31c068734c1bb25dfe60c985_fortnite-ya-se-puede-jugar-en>
- `[fortnite-direct | high]` Spanish Notebookcheck article on Fortnite Linux beta excluding Steam Deck.  
  <https://notebookcheck.org/Ya-se-puede-jugar-a-Fortnite-en-Linux-en-fase-beta-pero-no-en-la-Steam-Deck.1465760.0.html>
- `[generic-anticheat | medium]` Spanish hada.io mirror of a kernel anti-cheat deep dive covering BattlEye, EAC, Vanguard, FACEIT.  
  <https://es.news.hada.io/topic?id=27539>
- `[eac-reverse | low]` Spanish Steam Community thread on Easy Anti-Cheat in Apex Legends.  
  <https://steamcommunity.com/discussions/forum/29/4361250968409819306/?l=spanish>
- `[eac-reverse | low]` LATAM Spanish Steam Community locked thread near an EAC topic.  
  <https://steamcommunity.com/discussions/forum/1/3802778829223908693/?l=latam>
- `[fortnite-direct | low]` Steam Community thread (Greek UI locale) carrying a Spanish-language Fortnite video post.  
  <https://steamcommunity.com/discussions/forum/29/1483235412207151342/?l=greek>
- `[misc-off-scope | off-topic]` Spanish Mediavida off-topic thread about Forocoches being hacked.  
  <https://www.mediavida.com/foro/off-topic/han-hackeado-forocoches-han-hackeado-forocoches-728625>

### Multi-language  _(n=3)_

- `[cheat-market | high]` Multilingual vendor product page for a 2026 Fortnite mod menu cheat.  
  <https://fortniteaimbot.com/fortnite-mod-menu/>
- `[fortnite-direct | high]` Fortnite cheat project repository (nigusFN).  
  <https://github.com/YMY1666527646/nigusFN>
- `[meta-tool-reference | low]` alphaSeclab awesome-list aggregating reverse engineering tools, papers and tutorials.  
  <https://github.com/alphaSeclab/awesome-reverse-engineering/blob/master/Readme_full.md>

### Portuguese (BR)  _(n=3)_

- `[fortnite-direct | high]` Brazilian Adrenaline news article on Fortnite arriving on Linux with new EAC version.  
  <https://www.adrenaline.com.br/games/fortnite-finalmente-chega-ao-linux-com-nova-versao-do-easy-anti-cheat/>
- `[fortnite-direct | high]` Diolinux Brazilian news on Fortnite Linux beta via EAC.  
  <https://diolinux.com.br/noticias/fortnite-no-linux-beta.html>
- `[generic-anticheat | medium]` Portuguese shattered.io 4-way comparison of EAC, BattlEye, Vanguard, and VAC.  
  <https://shattered.io/pt/easy-anti-cheat-vs-battleye-vs-vanguard-vs-vac-2026/>

### Chinese (Traditional)  _(n=3)_

- `[vanguard-reverse | medium]` PTT LoL board thread (Traditional Chinese) on Vanguard blocking NIKKE launcher supply-chain malware targeting crypto wallets and credentials.  
  <https://www.pttweb.cc/bbs/LoL/M.1793786817.A.7B3>
- `[battleye-reverse | low]` Bilibili Traditional Chinese mirror of ARK BattlEye anti-cheat troubleshooting tutorial video.  
  <https://www.bilibili.com/zh-Hant/video/BV1Bx4y147WH/>
- `[eac-reverse | low]` Steam Community discussion thread (Traditional Chinese locale) on EAC/anti-cheat issues.  
  <https://steamcommunity.com/discussions/forum/1/4511004055390560637/?l=tchinese>

### Greek  _(n=1)_

- `[misc-off-scope | off-topic]` Greek-localized GTA5-Mods user file listing for Fortnite-themed GTA 5 skins, no cheats.  
  <https://el.gta5-mods.com/users/raviabhishek1/files>

### Dutch  _(n=1)_

- `[battleye-reverse | low]` Dutch-language Steam Help and Tips discussion referencing BattlEye.  
  <https://steamcommunity.com/discussions/forum/1/4343239957171009414/?l=dutch>

---

## By Source Type

| Source Type | URLs |
|-------------|-----:|
| `forum-thread` | 519 |
| `personal-blog` | 258 |
| `news-article` | 238 |
| `researcher-blog` | 161 |
| `github-repo` | 101 |
| `vendor-site` | 88 |
| `forum-index` | 81 |
| `wiki` | 68 |
| `retail-store` | 51 |
| `video` | 49 |
| `directory-index` | 30 |
| `news-aggregator` | 27 |
| `question-answer-site` | 19 |
| `vendor-docs` | 19 |
| `onion-index` | 14 |
| `github-file` | 12 |
| `misc` | 8 |
| `tor-onion` | 7 |
| `tor2web-mirror` | 6 |
| `archive-mirror` | 5 |
| `tool-documentation` | 5 |
| `academic-paper` | 4 |
| `legal-filing` | 4 |
| `paste-dump` | 3 |
| `twitter` | 3 |
| `social-media` | 3 |
| `search-engine` | 1 |
| `podcast` | 1 |

---

## Complete URL Catalog

Flat alphabetical index of every unique URL for grep/CTRL-F.

| # | URL | Topic | Lang | Rel | Summary |
|---|-----|-------|------|-----|---------|
| 1 | <http://cheat-master.ru/forum/20-798130-1> | `fortnite-direct` | `ru` | `high` | Cheat-Master.ru Fortnite scripts subforum thread 20-798130. |
| 2 | <http://cheat-master.ru/forum/295> | `cheat-dev-general` | `ru` | `medium` | Cheat-Master.ru forum subforum index page 295. |
| 3 | <http://dreadohblesmagfagqup24vw7catlvmqhhce5itz7wxr4vffgemjzaad.onion/> | `generic-anticheat` | `en` | `medium` | Dread forum's current canonical onion address post-Oct-2026 key rotation, gated by access queue. |
| 4 | <http://dreadytu5e57d2xyx2fdgpvqnaf7zxhwr65k5vozpfbotulgv46lc7id.onion/> | `generic-anticheat` | `en` | `medium` | Dread onion forum frontpage hosting /d/cybersecurity, /d/opsec, /d/malware, /d/hacking subdreads with cheat-reversing activity. |
| 5 | <http://egg.2ch.net/test/read.cgi/applism/1496439202> | `generic-anticheat` | `ja` | `low` | 2ch thread on Capcom's Street Fighter V capcom.sys kernel-mode anti-cheat driver rootkit scandal. |
| 6 | <http://exploitivzcm5dawzhe6c32bbylyggbjvh5dyvsvb5lkuz5ptmunkmqd.onion/> | `cheat-market` | `ru` | `adjacent` | Tor onion mirror of Exploit.in, a Russian-language exploit/malware/crack forum with cheat trade and reversing sections. |
| 7 | <http://gamevn.com/threads/hack-game-make-trainer-exploit-trainer-tuts.128213/> | `game-reversing-general` | `vi` | `low` | Vietnamese GameVN thread with tutorials on making game trainers and exploits. |
| 8 | <http://gamevn.com/threads/hack-toan-tap-tearing-saga.413671/page-5> | `game-reversing-general` | `vi` | `off-topic` | GameVN Vietnamese thread on cheating/value hacking PS1 Tearing Saga. |
| 9 | <http://gamevn.com/threads/huong-dan-cheat-engine-tutorial.772860/> | `game-reversing-general` | `vi` | `low` | Vietnamese GameVN Cheat Engine tutorial thread. |
| 10 | <http://gamevn.com/threads/huong-dan-chi-tiet-va-ban-luan-ve-cheat-engine-va-artmoney.594626/> | `game-reversing-general` | `vi` | `low` | Vietnamese GameVN detailed guide and discussion on Cheat Engine and ArtMoney. |
| 11 | <http://hackextgzvgz2wqi5kajrxypmgt5dn44nw7sluew3wvliqexidbmncid.onion/> | `cheat-dev-general` | `en` | `medium` | Hacker Steam onion SEO reference page covering gaming hacks, anti-cheat detection and game modification. |
| 12 | <http://juhanurmihxlp77nkq76byazcldy2hlmovfu2epvl5ankdibsot4csyd.onion/> | `onion-search` | `en` | `adjacent` | Ahmia onion search engine v3 hidden service address. |
| 13 | <http://krsw.2ch.net/test/read.cgi/ghard/1474761049> | `generic-anticheat` | `ja` | `low` | 2ch SFV Capcom kernel-mode anti-cheat driver (capcom.sys) rootkit scandal thread. |
| 14 | <http://lavender.2ch.net/test/read.cgi/ogame3/1501354142> | `generic-anticheat` | `ja` | `low` | 2ch online-game board thread referenced alongside PC Action and cheat-mod boards. |
| 15 | <http://onwarden.blogspot.com/2007/11/in-plain-english.html> | `generic-anticheat` | `en` | `medium` | Historical insider blog explaining Blizzard Warden scan/response protocol and hash-based RC4 rekeying. |
| 16 | <http://www.boannews.com/media/view.asp?idx=99344&kind=14> | `cheat-dev-general` | `ko` | `low` | Korean Boannews article (desktop mirror) on Discord-distributed cheat malware infecting non-players. |
| 17 | <http://www.inven.co.kr/board/webzine/2097/842184> | `fortnite-direct` | `ko` | `high` | Inven Korean webzine board thread on the Fortnite cheat ecosystem, EAC patterns and hacker fact-check. |
| 18 | <http://xssfnet2env65wnrlixkn4io3gzukirz7w767gdilk64iq6dg33jwsad.onion/> | `cheat-dev-general` | `en` | `adjacent` | XSSF Forum onion landing page behind DDoS verification; XSS.is-style hacking forum lead. |
| 19 | <http://xssforumv3isucukbxhdhwz67hoa5e2voakcfkuieq4ch257vsburuid.onion/> | `game-reversing-general` | `ru` | `medium` | XSS.is Russian exploit-dev, malware, cracking and reversing forum onion mirror with cheat/game reversing sections. |
| 20 | <http://yeuapk.com/huong-dan-hack-game-cho-android-voi-gamecih-co-hinh-anh/> | `cheat-dev-general` | `vi` | `adjacent` | Vietnamese tutorial on using GameCIH to cheat Android games. |
| 21 | <https://4cheat.org/> | `cheat-dev-general` | `ru` | `low` | 4cheaT forum root, Russian cheat development and marketplace index. |
| 22 | <https://4cheat.org/forums/%D0%A7%D0%B8%D1%82%D1%8B-%D0%B8-%D0%B3%D0%B0%D0%B9%D0%B4%D1%8B-apex-legends.855/> | `aimbot-esp` | `ru` | `low` | 4cheat.org Apex Legends cheats and guides subforum index. |
| 23 | <https://4cheat.org/threads/%D0%9E%D0%B1%D1%85%D0%BE%D0%B4-batleye-pubg-bypass-batleye-%D1%80%D0%B0%D0%B1%D0%BE%D1%82%D0%B0%D0%B5%D1%82-%D1%81-chams.204401/> | `battleye-reverse` | `ru` | `medium` | 4cheat.org older PUBG BattlEye bypass injector thread also claiming VAC/EAC/ESEA support. |
| 24 | <https://4cheat.org/threads/%F0%9F%94%A5cola-new-apex-cheat%F0%9F%94%A5-rage-legit-100-bypass-eac-hwid.266100/> | `eac-reverse` | `ru` | `medium` | 4cheat.org COLA Apex cheat thread advertising full EAC and HWID bypass with tiered pricing. |
| 25 | <https://4cheat.org/threads/ancient-cheat-apex.266308/> | `cheat-seller` | `ru` | `low` | 4cheat.org ANCIENT Apex cheat release thread by mrly_ancient. |
| 26 | <https://4cheat.org/threads/undetetced-infinity-apex-legends-internal-cheat-%D0%90%D0%B8%D0%BC-%D0%B5%D1%81%D0%BF-%D0%BB%D1%83%D1%82-no-spread.234247/> | `aimbot-esp` | `ru` | `low` | 4cheat.org Infinity internal Apex Legends cheat thread offering aim/ESP/loot/no-spread. |
| 27 | <https://52pojie.cn/archiver/tid-657224.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie archiver view of a batch script auto-killing Tencent ACE disk-scan every 30 seconds. |
| 28 | <https://9to5linux.com/epic-games-brings-fortnite-to-linux-with-easy-anti-cheat-via-proton> | `fortnite-direct` | `en` | `high` | 9to5Linux coverage of Fortnite on Linux with EAC via Proton. |
| 29 | <https://ahmia.fi/blacklist/> | `onion-search` | `en` | `adjacent` | Ahmia's published CSAM hidden service blacklist page. |
| 30 | <https://alternativeto.net/lists/32259/websites-with-onion-available> | `tor-navigation` | `en` | `adjacent` | AlternativeTo crowd-sourced list of clearnet sites that publish Tor onion mirrors. |
| 31 | <https://alternativeto.net/software/onion-cab> | `tor-navigation` | `en` | `adjacent` | AlternativeTo listing of onion.cab Tor2Web gateway alternatives, useful for enumerating sibling tor2web TLDs. |
| 32 | <https://alternativeto.net/software/onion-dog> | `tor-navigation` | `en` | `adjacent` | AlternativeTo listing of onion.dog Tor2Web gateway mirror. |
| 33 | <https://alternativeto.net/software/onion-life/about> | `tor-navigation` | `en` | `adjacent` | AlternativeTo about page for onion.life Tor2Web-style proxy service. |
| 34 | <https://alternativeto.net/software/onion-ly/?p=2> | `tor-navigation` | `en` | `adjacent` | AlternativeTo page 2 of onion.ly Tor2Web gateway alternatives for discovering additional gateway TLDs. |
| 35 | <https://alternativeto.net/software/onion-pet/> | `tor-navigation` | `en` | `adjacent` | AlternativeTo listing of onion.pet Tor2Web gateway with sibling mirror enumeration. |
| 36 | <https://alternativeto.net/software/tor2web> | `tor-navigation` | `en` | `adjacent` | AlternativeTo listing of Tor2Web gateway alternatives for pivoting between gateway TLDs. |
| 37 | <https://alternativeto.net/software/tor2web-onion-ws> | `tor-navigation` | `en` | `adjacent` | AlternativeTo listing of onion.ws Tor2Web gateway, pivot page for related gateways. |
| 38 | <https://ambani.dev/spoofer> | `hwid-spoof` | `en` | `medium` | Ambani.dev developer page about a HWID spoofer project. |
| 39 | <https://ameblo.jp/achi-shanghai/entry-12767694001.html> | `fortnite-direct` | `ja` | `medium` | Ameblo post on Fortnite launch crashes caused by EAC conflicts with AVs, MSI Afterburner, Razer, G Hub. |
| 40 | <https://ameblo.jp/ichigochoco100/entry-12877657260.html> | `cheat-market` | `ja` | `medium` | Ameblo post on Epic Games lawsuit forcing cheat sellers to publish worldwide apology videos. |
| 41 | <https://ameblo.jp/ika10ika10/entry-12242242973.html> | `generic-anticheat` | `ja` | `low` | Japanese Ameblo personal blog entry in the anti-cheat keyword hub set. |
| 42 | <https://ameblo.jp/koushi1983/entry-12375856310.html> | `fortnite-direct` | `ja` | `low` | Japanese Ameblo personal blog post touching Fortnite/anti-cheat topic. |
| 43 | <https://ameblo.jp/koushi1983/entry-12821175318.html> | `eac-reverse` | `ja` | `medium` | Ameblo guide on reinstalling Easy Anti-Cheat for Fortnite/Apex launch failures. |
| 44 | <https://ancienthack.com/en> | `cheat-market` | `en` | `high` | AncientHack vendor homepage marketing premium Fortnite cheats with claimed active EAC bypass. |
| 45 | <https://andreyex.ru/igry/activision-raskryvaet-antichit-ricochet-dlya-call-of-duty/> | `generic-anticheat` | `ru` | `medium` | Russian coverage of Activision revealing Ricochet kernel anti-cheat driver for Call of Duty. |
| 46 | <https://andreyex.ru/igry/amd-otklyuchaet-anti-lag-v-podderzhivaemyh-igrah-v-poslednih-drajverah-graficheskogo-protsessora/> | `generic-anticheat` | `ru` | `low` | Russian article on AMD disabling Anti-Lag+ after it triggered false anti-cheat bans. |
| 47 | <https://andreyex.ru/linux/perspektivy-steam-deck-povysilis-blagodarya-podderzhke-eac-i-battleye/> | `eac-reverse` | `ru` | `medium` | Russian article on EAC and BattlEye adding Proton/Steam Deck support via dev portal. |
| 48 | <https://andreyex.ru/programmnoe-obespechenie/fortnite-nakonets-stala-dostupna-na-linux-blagodarya-novoj-versii-easy-anti-cheat-v2/> | `fortnite-direct` | `ru` | `high` | AndreyEx Russian article on Fortnite becoming available on Linux via EAC v2. |
| 49 | <https://animegamemods.freeforums.net/thread/3162/easy-anticheat-bypass> | `eac-reverse` | `en` | `medium` | ProBoards thread on EAC bypass for Bandai Namco anime games, mod vs online discussion. |
| 50 | <https://anonymcheats.ru/> | `hwid-spoof` | `ru` | `medium` | anonymcheats.ru Russian cheat/spoofer forum index. |
| 51 | <https://anonymcheats.ru/forums/obkhod-antichitov.81/> | `generic-anticheat` | `ru` | `medium` | anonymcheats.ru anti-cheat bypass subforum landing page. |
| 52 | <https://anonymcheats.ru/forums/spufery.30/> | `hwid-spoof` | `ru` | `medium` | Russian anonymcheats.ru spoofers subforum landing page listing free and paid HWID spoofers. |
| 53 | <https://anonymcheats.ru/tags/rust/> | `eac-reverse` | `ru` | `low` | anonymcheats.ru Rust tag archive aggregating EAC bypass, spoofer and cheat threads. |
| 54 | <https://anonymcheats.ru/threads/aye-cheat-v2345-no-eac.421/> | `cheat-market` | `ru` | `medium` | anonymcheats.ru AYE CHEAT v2345 undetected thread (non-EAC game). |
| 55 | <https://anonymcheats.ru/threads/besplatnyi-spufer-dlya-raznykh-igr.3/> | `hwid-spoof` | `ru` | `high` | anonymcheats.ru Russian thread sharing a free HWID spoofer for various games. |
| 56 | <https://anonymcheats.ru/threads/eac-be-spufer.2320/> | `hwid-spoof` | `ru` | `medium` | Russian anonymcheats.ru request thread for an EAC/BattlEye spoofer with user download links. |
| 57 | <https://anonymcheats.ru/threads/hunt-showdown-privatnyi-chit-wh-satano-149-r-1-den.709/> | `cheat-seller` | `ru` | `low` | WH-SATANO Hunt: Showdown private cheat sales thread on anonymcheats.ru bundling an HWID spoofer. |
| 58 | <https://anonymcheats.ru/threads/instancy-free.730/> | `cheat-dev-general` | `ru` | `low` | Russian anonymcheats.ru release thread for the free Instancy tool marked use-at-own-risk. |
| 59 | <https://anonymcheats.ru/threads/kak-oboiti-eac-na-piratke.1087/> | `eac-reverse` | `ru` | `high` | anonymcheats.ru thread on bypassing EAC on pirated/cracked game builds. |
| 60 | <https://anonymcheats.ru/threads/kak-propisat-v-draivere-inzhekt-dllki.1021/> | `kernel-driver-dev` | `ru` | `medium` | Russian anonymcheats.ru Q&A thread on writing DLL injection logic inside a kernel driver. |
| 61 | <https://anonymcheats.ru/threads/kupit-spufer-apex-pubg-rust-r6s-battle-eye-i-eac-spoofer.1506/> | `hwid-spoof` | `ru` | `medium` | Paid Phoenix Spoofer listing on anonymcheats.ru targeting Apex/PUBG/Rust/R6S with BE+EAC support. |
| 62 | <https://anonymcheats.ru/threads/obkhod-antichita-eac-na-rust-alkad.359/> | `eac-reverse` | `ru` | `medium` | Russian anonymcheats.ru thread on bypassing EAC in Rust via Alkad kernel injector. |
| 63 | <https://anonymcheats.ru/threads/obkhod-antichita-eac-rabotayet-no-ne-vezde.217/> | `eac-reverse` | `ru` | `high` | anonymcheats.ru Russian thread on EAC anti-cheat bypass (install/uninstall trick) that works in some games. |
| 64 | <https://anonymcheats.ru/threads/obkhod-be.814/> | `battleye-reverse` | `ru` | `high` | AnonymCheats Russian cheat forum thread on bypassing BattlEye via emulator and callback emu. |
| 65 | <https://anonymcheats.ru/threads/snimayem-bany-po-zhelezu-eac-fortnite.732/> | `fortnite-direct` | `ru` | `high` | anonymcheats.ru article thread on removing EAC Fortnite HWID bans using TMAC v6 MAC spoofing. |
| 66 | <https://anonymcheats.ru/threads/spufer-dlya-igry-rust.17608/> | `hwid-spoof` | `ru` | `medium` | 2025 Russian spoofer guide on anonymcheats.ru for Rust (EAC) with pricing details. |
| 67 | <https://anonymcheats.ru/threads/yest-li-rabochii-spufer-dlya-escape-from-tarkov.573/> | `hwid-spoof` | `ru` | `medium` | anonymcheats.ru Q&A thread on availability of a working Escape From Tarkov BattlEye spoofer. |
| 68 | <https://anubizhost.com/en/dark-web-search-engines-complete-guide-2026> | `tor-navigation` | `en` | `adjacent` | Anubizhost 2026 omnibus guide seeding onion-search engine candidates for onion sweeps. |
| 69 | <https://apicodes.hatenablog.com/entry/%E3%83%95%E3%82%A9%E3%83%BC%E3%83%88%E3%83%8A%E3%82%A4%E3%83%88> | `fortnite-direct` | `ja` | `medium` | Hatena blog Fortnite tag/index page with ALGS Apex hack and EAC-related posts. |
| 70 | <https://arnnet.com.au/article/687240/krebs-no-did-hack-your-ms-exchange-server> | `news-generic` | `en` | `off-topic` | ARN news rehash of Krebs denying hacking an MS Exchange server, unrelated to cheats. |
| 71 | <https://arxiv.org/html/2408.00500v1> | `generic-anticheat` | `en` | `medium` | arXiv paper 'If It Looks Like a Rootkit' — academic teardown of EAC/BE/Vanguard/FACEIT kernel anti-cheats. |
| 72 | <https://ask.csdn.net/questions/9929866> | `generic-anticheat` | `zh-cn` | `low` | CSDN Q&A thread on EAC/anti-cheat-related question (Chinese). |
| 73 | <https://att.ijingyi.com/forum.php> | `cheat-dev-general` | `zh-cn` | `adjacent` | JingYi forum attachment subdomain index page. |
| 74 | <https://azutech.medium.com/dark-web-osint-a-practitioners-guide-to-safe-legal-hidden-service-intelligence-c366a7c40b08> | `tor-navigation` | `en` | `low` | Medium article by azutech giving a practitioner guide to safe legal hidden-service OSINT. |
| 75 | <https://b.hatena.ne.jp/entry/s/www.slideshare.net/EpicGamesJapan/fortnite-97791917> | `fortnite-direct` | `ja` | `low` | Japanese Hatena bookmark entry for an Epic Games Japan SlideShare deck on Fortnite. |
| 76 | <https://back.engineering/> | `obfuscation-crypto` | `en` | `medium` | _xeroxz blog hub covering Themida/VMProtect devirtualization, EQU8 bypass, vulnerable driver and physmem research. |
| 77 | <https://back.engineering/17/05/2021/> | `hypervisor-bypass` | `en` | `medium` | back.engineering post on hypervisor-based anticheat bypass techniques. |
| 78 | <https://back.engineering/23/08/2020/> | `hypervisor-bypass` | `en` | `medium` | back.engineering (_xeroxz) post on physmeme/hv-rootkit physical memory read primitives for cheats. |
| 79 | <https://back.engineering/blog/> | `cheat-detection-research` | `en` | `high` | Back.engineering blog index with posts on anti-cheat internals and game RE. |
| 80 | <https://back.engineering/blog/10/08/2021/> | `eac-reverse` | `en` | `high` | back.engineering writeup on EasyAntiCheat XTEA buffer decryption and unsigned PE section injection exploit. |
| 81 | <https://baike.baidu.com/item/Easy%20Anti-Cheat/68412263> | `eac-docs` | `zh-cn` | `low` | Baidu Baike encyclopedia entry for Easy Anti-Cheat (Chinese). |
| 82 | <https://bbs.125.la/forum.php?fid=206&mobile=no&mod=forumdisplay&page=1> | `game-reversing-general` | `zh-cn` | `medium` | 125.la Windows reverse-engineering subforum index (fid=206). |
| 83 | <https://bbs.125.la/thread-13776707-1-1.html> | `kernel-driver-dev` | `zh-cn` | `medium` | 125.la thread Zy_Driver C++ kernel driver examples for memory R/W and keyboard operations. |
| 84 | <https://bbs.125.la/thread-13823263-1-1.html?goto=lastpost> | `anti-debug` | `zh-cn` | `medium` | 125.la thread on free iDbg VT-based debugger that hides process/window and bypasses Legend ESP driver protection. |
| 85 | <https://bbs.125.la/thread-14302312-1-1.html> | `cheat-dev-general` | `zh-cn` | `medium` | 125.la thread discussing DLL injection into memory-protected games via driver-level techniques. |
| 86 | <https://bbs.125.la/thread-14540958-1-1.html> | `cheat-dev-general` | `zh-cn` | `low` | 125.la thread analyzing risk-control systems and reversing Bilibili X-Trace-id algorithm. |
| 87 | <https://bbs.125.la/thread-14699199-1-1.html> | `tenprotect` | `zh-cn` | `medium` | 125.la 2015 Valentine release of anti-TenProtect driver protection tool for VE/OD debugging. |
| 88 | <https://bbs.125.la/thread-14725528-1-1.html> | `tenprotect` | `zh-cn` | `medium` | JingYi (125.la) thread with TenProtect usermode bypass tutorial covering kernel callback removal and NtReadVirtualMemory hook on Win7 x64. |
| 89 | <https://bbs.125.la/thread-14735883-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 125.la thread on bypassing image-find/click bot detection using DD driver pointers. |
| 90 | <https://bbs.125.la/thread-14830168-1-1.html> | `cheat-dev-general` | `zh-cn` | `low` | 125.la thread sharing open-source E-language LAN mass-control / screen-wall tool. |
| 91 | <https://bbs.125.la/thread-14832842-1-1.html> | `cheat-dev-general` | `zh-cn` | `medium` | 125.la thread releasing free keyboard/mouse driver simulator (winIO/winR0, PS/2) bypassing TP hidusb stack. |
| 92 | <https://bbs.csdn.net/weixin_26642481/article/details/100216113> | `byovd-kernel` | `zh-cn` | `medium` | CSDN BBS thread covering OllyDbg / CE bypass driver tutorials. |
| 93 | <https://bbs.gameres.com/thread_821703_1_1.html> | `generic-anticheat` | `zh-cn` | `medium` | GameRes forum thread analyzing anti-cheat architecture (Chinese). |
| 94 | <https://bbs.ijingyi.com/forum-206-9.html> | `game-reversing-general` | `zh-cn` | `medium` | ijingyi reverse-engineering/security subforum index, page 9. |
| 95 | <https://bbs.ijingyi.com/forum.php?extra=&highlight=%E5%8F%8D%E4%BD%9C%E5%BC%8A&mobile=no&mod=viewthread&page=1&tid=14203116> | `cheat-dev-general` | `zh-cn` | `medium` | JingYi forum thread with memory monitor + diff tool source and compiled build using NinDriver.sys kernel driver. |
| 96 | <https://bbs.ijingyi.com/plugin.php?id=we_qa&mod=view&uid=261981&screening=0&page=2&mobile=no> | `cheat-dev-general` | `zh-cn` | `low` | ijingyi user Q&A page listing bounty questions (HWID spoof, hardware ban help). |
| 97 | <https://bbs.ijingyi.com/thread-13947499-1-11.html> | `kernel-driver-dev` | `zh-cn` | `medium` | JingYi thread on x64 kernel-level forced file delete/protect using IRP on Win7/Win10. |
| 98 | <https://bbs.ijingyi.com/thread-14363637-1-1.html> | `cheat-dev-general` | `zh-cn` | `medium` | ijingyi memory monitor + diff tool paired with NinDriver.sys kernel driver. |
| 99 | <https://bbs.ijingyi.com/thread-14699199-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | ijingyi 'fighting ACE day 3' thread — VT, R0, injection/callback traps against Tencent ACE. |
| 100 | <https://bbs.ijingyi.com/thread-14735883-1-1.html> | `eac-reverse` | `zh-cn` | `medium` | Jingyi (精易论坛) Chinese thread on Windows reversing and EAC detection evasion. |
| 101 | <https://bbs.ijingyi.com/thread-14742208-1-1.html> | `kernel-driver-dev` | `zh-cn` | `medium` | ijingyi x64 kernel-level forced file delete/protect using IRP on Win7/Win10. |
| 102 | <https://bbs.ijingyi.com/thread-14743999-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | ijingyi writeup on anti-cheat implementation — PE traversal, call/mov patching, TLS-callback anti-debug. |
| 103 | <https://bbs.ijingyi.com/thread-14799843-1-1.html> | `battleye-reverse` | `zh-cn` | `high` | ijingyi thread on BattlEye bypass via csrss.exe handle cloning with ID-collision detection caveat. |
| 104 | <https://bbs.ijingyi.com/thread-14846091-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | JingYi thread sharing open-source E-language C/S game anti-cheat system with six kernel scan modules. |
| 105 | <https://bbs.ijingyi.com/thread-14847633-1-4.html> | `anti-vm` | `zh-cn` | `high` | ijingyi thread on VMware de-virtualization to bypass ACE/NP/EAC VM detection. |
| 106 | <https://bbs.ijingyi.com/thread-14855005-1-1.html> | `kdmapper` | `zh-cn` | `high` | ijingyi kdmapper + Intel iqvw64e.sys vulnerable-driver stealth mapping with trace clearing. |
| 107 | <https://bbs.ijingyi.com/thread-14863374-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | ijingyi E-language source for one-click Cheat Engine module detection via DLL enumeration. |
| 108 | <https://bbs.ijingyi.com/thread-14868119-1-1.html> | `kdmapper` | `zh-cn` | `medium` | JingYi thread sharing kdmapper + Intel iqvw64e.sys vuln driver source for stealth driver mapping and trace clearing. |
| 109 | <https://bbs.ijingyi.com/thread-14874342-1-1.html> | `byovd-kernel` | `zh-cn` | `medium` | JingYi thread distributing patched Cheat Engine bundled with DBVM driver bypass and custom icon. |
| 110 | <https://bbs.ijingyi.com/thread-14876165-1-1.html> | `hwid-spoof` | `zh-cn` | `high` | ijingyi bounty question — hardware ban by EAC, requesting HWID-spoof help across NIC/mobo/HDD/GPU. |
| 111 | <https://bbs.kanxue.com/article-19044.htm> | `ace-tencent-reverse` | `zh-cn` | `medium` | Kanxue article thread asking whether Tencent ACE is the strongest anti-cheat, with VT-driver bypass advice. |
| 112 | <https://bbs.kanxue.com/article-19188.htm> | `ace-tencent-reverse` | `zh-cn` | `medium` | Kanxue article thread on bypassing Tencent ACE anti-cheat (MW-like) with handle/file tricks detected. |
| 113 | <https://bbs.kanxue.com/article-23521.htm> | `dma-hardware` | `zh-cn` | `low` | Kanxue article on KCTF 2019 finals featuring QEMU e1000 DMA OOB and pci_dma leak exploits. |
| 114 | <https://bbs.kanxue.com/forum-4-3-2_0_0_0.htm> | `game-reversing-general` | `zh-cn` | `medium` | Kanxue software-reverse subforum index listing anti-cheat and driver RE threads. |
| 115 | <https://bbs.kanxue.com/forum-4-3.htm?orderby=tid&digest=1> | `game-reversing-general` | `zh-cn` | `low` | Kanxue reverse engineering subforum digest listing page 3 sorted by thread id. |
| 116 | <https://bbs.kanxue.com/forum-4-6.htm?orderby=lastpid&digest=0> | `game-reversing-general` | `zh-cn` | `low` | Kanxue reverse-engineering subforum digest listing sorted by last post. |
| 117 | <https://bbs.kanxue.com/forum-4-1.htm?orderby=lastpid&digest=0> | `game-reversing-general` | `zh-cn` | `medium` | Kanxue subforum index sorted by latest posts covering reverse engineering and anti-cheat. |
| 118 | <https://bbs.kanxue.com/thread-150649-1.htm> | `dma-hardware` | `zh-cn` | `medium` | Kanxue thread analyzing the current state of DMA cheating in 2026, industrialization and countermeasures. |
| 119 | <https://bbs.kanxue.com/thread-163693.htm> | `game-reversing-general` | `zh-cn` | `low` | Kanxue post on commonly used ring3 hook techniques including vtable patching theory. |
| 120 | <https://bbs.kanxue.com/thread-195371.htm> | `game-reversing-general` | `zh-cn` | `low` | Kanxue help thread on hooking an entire vftable, comparing fake-vtable swap versus per-entry JMP patching. |
| 121 | <https://bbs.kanxue.com/thread-217356.htm> | `hwid-spoof` | `zh-cn` | `medium` | Kanxue reverse engineering of ClipSp.sys writing HDD model and serial, relevant to HWID spoofers. |
| 122 | <https://bbs.kanxue.com/thread-223638-1.htm> | `cheat-detection-research` | `zh-cn` | `medium` | Kanxue thread on LovelyMem memory forensics against the 2024 Tencent Game Security CTF preliminary. |
| 123 | <https://bbs.kanxue.com/thread-256866.htm> | `game-reversing-general` | `zh-cn` | `low` | Kanxue thread on game reversing techniques. |
| 124 | <https://bbs.kanxue.com/thread-269253-1.htm> | `eac-reverse` | `zh-cn` | `high` | Kanxue thread proposing a universal EAC fake-CR3 protection bypass via #GP hijack on SwapContext DirectoryTableBase. |
| 125 | <https://bbs.kanxue.com/thread-269402-1.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue thread on Android ARM64 kernel stealth hooking using hardware breakpoints and UXN page-fault for anti-cheat evasion. |
| 126 | <https://bbs.kanxue.com/thread-270901.htm> | `game-reversing-general` | `zh-cn` | `low` | Kanxue older vtable-hook demo hooking a browser SSL function pointer for HTTPS MITM. |
| 127 | <https://bbs.kanxue.com/thread-272958-1.htm> | `vanguard-reverse` | `zh-cn` | `medium` | Kanxue reverse-engineering writeup of a VT-backed Valorant kernel cheat clearing kdmapper traces and hooking AXE-BASE. |
| 128 | <https://bbs.kanxue.com/thread-275397.htm> | `game-reversing-general` | `zh-cn` | `medium` | Kanxue walkthrough of reversing a game-driver protection scheme using ntoskrnl. |
| 129 | <https://bbs.kanxue.com/thread-276912.htm> | `kernel-driver-dev` | `zh-cn` | `medium` | Kanxue post on reading/writing physical memory without KeStackAttachProcess, kernel-side DMA-style access. |
| 130 | <https://bbs.kanxue.com/thread-278437-1.htm> | `eac-reverse` | `zh-cn` | `high` | Kanxue conjecture on bypassing EAC CR3 protection via #GP hijack on SwapContext DirectoryTableBase. |
| 131 | <https://bbs.kanxue.com/thread-279363-1.htm> | `dma-hardware` | `zh-cn` | `low` | Kanxue translated primer on Hacking deeper in the system covering DMA fundamentals, MMIO and controllers. |
| 132 | <https://bbs.kanxue.com/thread-280112.htm> | `eac-reverse` | `zh-cn` | `high` | Kanxue help thread on EAC fake-CR3 defeating DMA reads in Rust, with PFN-DB real-CR3 recovery suggestion. |
| 133 | <https://bbs.kanxue.com/thread-281558.htm> | `game-reversing-general` | `zh-cn` | `low` | Kanxue generic COM interface hook via vtable patching with IMath/IHTMLWindow2 examples. |
| 134 | <https://bbs.kanxue.com/thread-283502.htm> | `eac-reverse` | `zh-cn` | `high` | Kanxue help thread on solving EAC's fake-CR3 defeating DMA reads in Rust with PFN-DB real-CR3 recovery. |
| 135 | <https://bbs.kanxue.com/thread-284667.htm> | `generic-anticheat` | `zh-cn` | `medium` | Kanxue help thread on game memory integrity checks that ban any INT3 breakpoint, with stealth check discussion. |
| 136 | <https://bbs.kanxue.com/thread-285340.htm> | `cheat-detection-research` | `zh-cn` | `medium` | Kanxue writeup using LovelyMem memory forensics in the 2024 game security tech contest preliminaries. |
| 137 | <https://bbs.kanxue.com/thread-285580.htm> | `eac-reverse` | `zh-cn` | `medium` | Kanxue (pediy) Chinese reverse-engineering forum thread on kernel-level reversal relevant to EAC bypass research. |
| 138 | <https://bbs.kanxue.com/thread-285681.htm> | `cheat-dev-general` | `zh-cn` | `medium` | Kanxue Legend private-server cheat development writeup with source code. |
| 139 | <https://bbs.kanxue.com/thread-286089.htm> | `hypervisor-bypass` | `zh-cn` | `medium` | Kanxue thread on VT/EPT hypervisor techniques for anti-cheat research. |
| 140 | <https://bbs.kanxue.com/thread-286409.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue thread on anti-cheat kernel driver reverse engineering. |
| 141 | <https://bbs.kanxue.com/thread-288855-1.htm> | `dma-hardware` | `zh-cn` | `high` | Kanxue proposal using two-host DMA debugger writing INT3 via DMA with host-B exception driver relaying registers. |
| 142 | <https://bbs.kanxue.com/thread-288886.htm> | `hypervisor-bypass` | `zh-cn` | `medium` | Kanxue thread on hypervisor/VT-EPT techniques relevant to anti-cheat bypass. |
| 143 | <https://bbs.kanxue.com/thread-289059.htm> | `cheat-dev-general` | `zh-cn` | `medium` | Kanxue reverse-engineering of a moduleless commercial cheat driver sold in cheat-dev community. |
| 144 | <https://bbs.kanxue.com/thread-289095.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue Chinese thread discussing anti-cheat kernel driver / VT-EPT techniques. |
| 145 | <https://bbs.kanxue.com/thread-289545-1.htm> | `generic-anticheat` | `zh-cn` | `medium` | Kanxue writeup bypassing a new Android packer's Frida detection via tracing. |
| 146 | <https://bbs.kanxue.com/thread-289663-1.htm> | `ue4-ue5-reversing` | `zh-cn` | `high` | Kanxue top-ranked 2026 tutorial on UE5 DX12 Present vtable hook with ImGui overlay demonstration. |
| 147 | <https://bbs.kanxue.com/thread-289769-1.htm> | `ace-tencent-reverse` | `zh-cn` | `medium` | Kanxue 2025 Tencent Game Security finals writeup covering the 0x414345 'ACE' magic and driver intercept. |
| 148 | <https://bbs.kanxue.com/thread-289769.htm> | `ue4-ue5-reversing` | `zh-cn` | `medium` | Kanxue thread on UE5 / VT / EPT / anti-cheat driver reversing (2026 wave). |
| 149 | <https://bbs.kanxue.com/thread-289853.htm> | `ace-tencent-reverse` | `zh-cn` | `medium` | Kanxue 2026 Tencent Game Security CTF PC preliminary writeup disabling ACE using a leaked signed driver. |
| 150 | <https://bbs.kanxue.com/thread-290076.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue thread covering anti-cheat kernel driver reversing. |
| 151 | <https://bbs.kanxue.com/thread-290352-1.htm> | `game-reversing-general` | `zh-cn` | `medium` | Kanxue walkthrough reverse engineering a game driver's protection via ntoskrnl base, KiSystemStartup, and callbacks. |
| 152 | <https://bbs.kanxue.com/thread-290718-1.htm> | `generic-anticheat` | `zh-cn` | `medium` | Kanxue post on ARM64 hw-breakpoint plus UXN page-fault stealth kernel hook for Android anti-cheat evasion. |
| 153 | <https://bbs.kanxue.com/thread-290776.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue full walkthrough of NPT/EPT-based stealth hook using AMD nested paging. |
| 154 | <https://bbs.kanxue.com/thread-290786.htm> | `ace-tencent-reverse` | `zh-cn` | `medium` | Kanxue original post on ring3 bypass of trimmed Tencent ACE anti-cheat in an MW-like PC game. |
| 155 | <https://bbs.kanxue.com/thread-290922.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue anti-rootkit discussion on kdmapper clearing PiDDBCacheTable, MmUnloadedDrivers and g_KernelHashBucketList. |
| 156 | <https://bbs.kanxue.com/thread-291534.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue PatchGuard-resistant driver disguise using DriverSection, PsLoadedModuleList and IAT fix. |
| 157 | <https://bbs.kanxue.com/thread-291612.htm> | `generic-anticheat` | `zh-cn` | `medium` | Kanxue expose of xxGuard/R0Guard Chinese CS anti-cheat acting as remote-access trojan via FRP tunnel. |
| 158 | <https://bbs.kanxue.com/thread-291764-1.htm> | `ue4-ue5-reversing` | `zh-cn` | `medium` | Kanxue Chinese RE forum thread on UE5 / VT / EPT anti-cheat driver internals. |
| 159 | <https://bbs.kanxue.com/thread-291859-1.htm> | `byovd-kernel` | `zh-cn` | `medium` | Kanxue original post on detecting 'traceless' manually mapped drivers via dual-layer map, PiDDBCache and ExpAddTagForBigPages. |
| 160 | <https://bbs.kanxue.com/thread-291930.htm> | `windows-internals` | `zh-cn` | `low` | Kanxue Windows kernel RE tutorial on PTE self-mapping and MmIsAddressValidEx. |
| 161 | <https://bbs.kanxue.com/thread-291977.htm> | `ue4-ue5-reversing` | `zh-cn` | `medium` | Kanxue thread on UE5 reverse engineering with anti-cheat context. |
| 162 | <https://bbs.kanxue.com/thread-292813.htm> | `ace-tencent-reverse` | `zh-cn` | `medium` | Kanxue analysis of Tencent ACE Android device-ban mechanism via Widevine deviceUniqueId HWID. |
| 163 | <https://bbs.kanxue.com/thread-292853.htm> | `generic-anticheat` | `zh-cn` | `medium` | Kanxue writeup using GLM-5.3 and Frida Stalker to bypass a Chinese bank app packer, technique transferable to AC bypass. |
| 164 | <https://bbs.kanxue.com/thread-293049.htm> | `dma-hardware` | `zh-cn` | `high` | Kanxue 2026 overview of DMA cheating industrialization and countermeasures. |
| 165 | <https://bbs.kanxue.com/thread-293217.htm> | `cheat-detection-research` | `zh-cn` | `low` | Kanxue 2026 piece on AI-assisted reverse-engineering capability boundaries and offense/defense trends. |
| 166 | <https://bbs.kanxue.com/thread-293258-1.htm> | `generic-anticheat` | `zh-cn` | `medium` | Kanxue thread on anti-cheat driver internals (2026). |
| 167 | <https://bbs.pediy.com/thread-177555-5.htm> | `battleye-reverse` | `zh-cn` | `high` | Pediy help thread discussing BattlEye RW blocks, driver load detection, and a callback-unhook plan. |
| 168 | <https://bbs.pediy.com/thread-212683.htm> | `byovd-kernel` | `zh-cn` | `medium` | Pediy discussion on kernel object hijacking and driver hiding with Win10 BSOD caveats. |
| 169 | <https://bbs.pediy.com/thread-218460.htm> | `windows-internals` | `zh-cn` | `low` | Pediy 10-step KiSystemCall64 syscall path reverse covering GS swap, SMAP, and SSDT dispatch. |
| 170 | <https://bbs.pediy.com/thread-223667.htm> | `windows-internals` | `zh-cn` | `low` | Pediy primer on Windows user-to-kernel IRP and device-object communication. |
| 171 | <https://bbs.pediy.com/thread-226525.htm> | `kernel-driver-dev` | `zh-cn` | `medium` | Pediy thread on Linux arm64 kernel hook implementation with file_check_thread integrity-check bypass. |
| 172 | <https://bbs.pediy.com/thread-230300.htm> | `windows-internals` | `zh-cn` | `low` | Pediy HEVD stack overflow kernel exploit walkthrough. |
| 173 | <https://bbs.pediy.com/thread-249824.htm> | `eac-reverse` | `zh-cn` | `medium` | Pediy/Kanxue Chinese forum thread discussing kernel reversing and anti-cheat bypass techniques. |
| 174 | <https://bbs.pediy.com/thread-266892.htm> | `game-reversing-general` | `zh-cn` | `low` | Pediy intro to Android/Linux kernel reverse engineering using kallsyms and IDA workflow. |
| 175 | <https://bbs.pediy.com/thread-270049.htm> | `kernel-driver-dev` | `zh-cn` | `low` | Pediy notes analyzing kernel reload, page 5. |
| 176 | <https://bbs.pediy.com/thread-271226.htm> | `kernel-driver-dev` | `zh-cn` | `low` | Pediy kernel driver development primer on RtlCopyUnicodeString and string compare primitives. |
| 177 | <https://bbs.pediy.com/thread-274598.htm> | `battleye-reverse` | `zh-cn` | `high` | Pediy kernel DLL-load intercept writeup referencing BattlEye's STATUS_INSUFFICIENT_RESOURCES trick. |
| 178 | <https://bbs.pediy.com/thread-87190-1.htm> | `game-reversing-general` | `zh-cn` | `medium` | Older Pediy forum thread on game/kernel reverse engineering techniques. |
| 179 | <https://bbs.ruliweb.com/community/board/300143/read/48824520> | `eac-reverse` | `ko` | `medium` | Ruliweb Korean thread about Fall Guys post-EAC adoption impact on cheater Discord communities. |
| 180 | <https://bbs.ruliweb.com/community/board/300143/read/71531790> | `generic-anticheat` | `ko` | `medium` | Ruliweb thread chronicling anti-cheat vs hack escalation from DLL injection to kernel mode to DMA. |
| 181 | <https://bbs.ruliweb.com/community/board/300143/read/76031122> | `cheat-dev-general` | `ko` | `medium` | Ruliweb thread on BF6 cheat tech evolution from DLL injection to kernel driver to DMA, with secure boot discussion. |
| 182 | <https://bbs.ruliweb.com/etcs/board/300780/read/47941658> | `game-reversing-general` | `ko` | `low` | Ruliweb beginner game hacking intro covering OS/kernel/RE prerequisites for anti-cheat bypass. |
| 183 | <https://bbs.ruliweb.com/etcs/board/300781/read/60986992> | `generic-anticheat` | `ko` | `medium` | Ruliweb thread on CoD RICOCHET anti-cheat mitigations against cheaters. |
| 184 | <https://bbs.ruliweb.com/family/1476/board/300007/read/2347690> | `vanguard-reverse` | `ko` | `medium` | Ruliweb thread claiming Riot Vanguard kernel anti-cheat bricks cheater PCs. |
| 185 | <https://bbs.ruliweb.com/family/4526/board/300143/read/77262411> | `vanguard-reverse` | `ko` | `low` | Ruliweb thread on Vanguard frame drops and utility program conflicts during the Valorant beta era. |
| 186 | <https://bbs.ruliweb.com/family/4526/board/300143/read/77270993> | `vanguard-reverse` | `ko` | `low` | Ruliweb thread on Vanguard blocking CPU temperature monitoring utilities. |
| 187 | <https://bbs.ruliweb.com/family/5214/board/300007/read/2209232> | `generic-anticheat` | `ko` | `medium` | Ruliweb thread comparing Doom Eternal Denuvo Anti-Cheat to BattlEye kernel anti-cheat with review-bomb context. |
| 188 | <https://bbs.ruliweb.com/game/85360/read/5> | `vanguard-reverse` | `ko` | `low` | Ruliweb news on Riot statement about Vanguard features intentionally gated during beta. |
| 189 | <https://bbs.ruliweb.com/news/board/1001/read/2273753> | `legal-case` | `ko` | `medium` | Ruliweb news on AimJunkies v Bungie countersuit involving Destiny hack reverse-engineering. |
| 190 | <https://bbs.ruliweb.com/news/board/300007/read/2347690> | `generic-anticheat` | `ko` | `low` | Ruliweb news post on Genshin hacked account trade and detection tips circulating on FMKorea. |
| 191 | <https://bbs.ruliweb.com/news/board/300007/read/2359095> | `vanguard-reverse` | `ko` | `low` | Ruliweb humor/forum post on using Vanguard as PC security, only active while Valorant runs. |
| 192 | <https://bbs.ruliweb.com/news/read/136645> | `vanguard-reverse` | `ko` | `low` | Ruliweb news item on Riot Vanguard performing aggressive remediation requiring OS reinstall for cheaters. |
| 193 | <https://bbs.ruliweb.com/news/read/230208> | `generic-anticheat` | `ko` | `medium` | Ruliweb news post on CoD MW4 RICOCHET server-side culling response to wallhacks. |
| 194 | <https://bbs.ruliweb.com/pc/board/1003/read/2306329> | `vanguard-reverse` | `ko` | `medium` | Ruliweb thread on Vanguard kernel anti-cheat expanding to Riot fighting game 2XKO. |
| 195 | <https://bbs.ruliweb.com/pc/board/300007/read/2208486> | `vanguard-reverse` | `ko` | `low` | Ruliweb thread about Vanguard Error 004 Win11 troubleshooting and OBS conflicts. |
| 196 | <https://bbs.ruliweb.com/psp/board/183097/read/9449497> | `generic-anticheat` | `ko` | `medium` | Ruliweb Korean thread discussing Helldivers 2 nProtect kernel anti-cheat bypass skepticism. |
| 197 | <https://bhf.io/forums/11/page-5> | `account-market` | `ru` | `adjacent` | BHF checkers subforum index listing Fortnite B/C OptimOS checker tool. |
| 198 | <https://bhf.io/forums/bruteforce_soft/page-3> | `account-market` | `ru` | `adjacent` | BHF bruteforce software subforum hosting Fortnite Cracker By Crank Proxyless CPM9k+ listing. |
| 199 | <https://bhf.io/forums/prodazha-sale/page-1464?order=post_date&direction=asc> | `account-market` | `ru` | `low` | BHF for-sale forum index where Fortnite VK group and account sales are listed. |
| 200 | <https://bhf.io/tags/cheker/> | `account-market` | `ru` | `adjacent` | BHF checker tag index including 2021 request for Fortnite Checker tool. |
| 201 | <https://bhf.io/tags/uplay/page-2> | `account-market` | `ru` | `low` | BHF uplay tag index listing Origin/Uplay/Fortnite combolist bases for credential stuffing. |
| 202 | <https://bhf.io/threads/32658/> | `account-market` | `ru` | `low` | BHF 2018 vendor thread selling 400+ Fortnite keys. |
| 203 | <https://bhf.io/threads/354832/page-2> | `cheat-dev-general` | `ru` | `medium` | BHF multi-page thread (page 2) on cheat development / anti-cheat bypass topic. |
| 204 | <https://bhf.io/threads/391646/> | `account-market` | `ru` | `low` | BHF vendor thread selling Xbox Fortnite Eon cosmetic account with 2000 Vbucks. |
| 205 | <https://bhf.io/threads/423831/> | `account-market` | `ru` | `low` | BHF 2017 Fortnite key giveaway thread. |
| 206 | <https://bhf.io/threads/445111/> | `hwid-spoof` | `ru` | `high` | BHF thread on bypassing EAC Steam hardware ban persistence after format/reinstall. |
| 207 | <https://bhf.io/threads/478026/> | `hwid-spoof` | `ru` | `high` | BHF Russian thread on persisting EAC hardware ban after format/reinstall on Steam. |
| 208 | <https://bhf.io/threads/482062/> | `account-market` | `ru` | `low` | BHF [P.K] Fortnite Project thread for skin/account checker. |
| 209 | <https://bhf.io/threads/524867/> | `cheat-market` | `ru` | `medium` | BHF thread on paid cheat installation naming Inuria/Rectvar/Iwebz with HWID/IP ban warnings. |
| 210 | <https://bhf.io/threads/54525/page-12> | `cheat-dev-general` | `ru` | `medium` | BHF long-running thread (page 12) in cheat scene / anti-cheat bypass discussion. |
| 211 | <https://blog.adafruit.com/2026/10/13/500-billion-tokens-later-letting-ai-agents-decompile-a-first-person-shooter/> | `game-reversing-general` | `en` | `low` | Adafruit news coverage of momo5502's AI-agent FPS decompilation project. |
| 212 | <https://blog.anybrain.gg/the-state-of-cheating-in-2026/> | `generic-anticheat` | `en` | `high` | Anybrain anti-cheat vendor blog overview of the state of cheating in 2026. |
| 213 | <https://blog.csdn.net/2302_79730293/article/details/142495282> | `kdmapper` | `zh-cn` | `high` | CSDN KDMapper practical guide covering PE parse, relocations, imports and entry call. |
| 214 | <https://blog.csdn.net/2401_84618514/article/details/139139235> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog post on EasyAntiCheat teardown or bypass techniques (Chinese). |
| 215 | <https://blog.csdn.net/2401_86076994/article/details/140056767> | `eac-reverse` | `zh-cn` | `medium` | CSDN article on EAC/NP reversing or cheat drivers (Chinese). |
| 216 | <https://blog.csdn.net/2503_90751938/article/details/146023820> | `vanguard-reverse` | `zh-cn` | `medium` | CSDN blog on Valorant account safety covering Vanguard boot-load, unsigned driver flagging and mouse-macro ban risk. |
| 217 | <https://blog.csdn.net/2503_90751938/article/details/148771185> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog post discussing EAC/NP driver/bypass research. |
| 218 | <https://blog.csdn.net/2503_90751938/article/details/154952230> | `battleye-reverse` | `zh-cn` | `medium` | CSDN post on BattlEye service install error 4,10000000 from a reverse-engineering perspective. |
| 219 | <https://blog.csdn.net/2601_95439106/article/details/160145492> | `ace-tencent-reverse` | `zh-cn` | `high` | CSDN reverse-engineering analysis of a market cheat driver covering SSDT hook, CR0, VMX, ACEP, OLLVM. |
| 220 | <https://blog.csdn.net/Eastmount/article/details/113923604> | `game-reversing-general` | `zh-cn` | `low` | CSDN OllyDbg reversing tutorial by Eastmount. |
| 221 | <https://blog.csdn.net/Jailman/article/details/151363018> | `ace-tencent-reverse` | `zh-cn` | `high` | CSDN deep-dive on Tencent ACE anti-cheat kernel driver and ML behavior detection. |
| 222 | <https://blog.csdn.net/MMX7088/article/details/144002908> | `generic-anticheat` | `zh-cn` | `medium` | CSDN blog post detailing CE bypass driver walkthrough. |
| 223 | <https://blog.csdn.net/MachinegunJoe777/article/details/122622632> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog post covering anti-cheat driver/kernel reversing. |
| 224 | <https://blog.csdn.net/MrXiao95/article/details/144324900> | `generic-anticheat` | `zh-cn` | `medium` | CSDN blog on OllyDbg/CE anti-cheat bypass driver tutorial. |
| 225 | <https://blog.csdn.net/SHELLCODE_8BIT/article/details/120474871> | `kdmapper` | `zh-cn` | `high` | CSDN KDMapper comprehensive guide covering MmUnloadedDrivers cleanup. |
| 226 | <https://blog.csdn.net/cumai3211/article/details/109041336> | `generic-anticheat` | `zh-cn` | `medium` | CSDN blog post on anti-cheat/driver topic. |
| 227 | <https://blog.csdn.net/douluo998/article/details/129472578> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog article by douluo998 on anti-cheat reverse engineering. |
| 228 | <https://blog.csdn.net/douluo998/article/details/137833177> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog article on EAC/NP teardown or driver bypass by author douluo998. |
| 229 | <https://blog.csdn.net/fengyuruanjian/article/details/145139511> | `generic-anticheat` | `zh-cn` | `low` | CSDN blog on Python-based in-game anti-cheat and anti-script scaffolding. |
| 230 | <https://blog.csdn.net/gitblog_00022/article/details/139645624> | `eac-reverse` | `zh-cn` | `high` | CSDN blog on building a DIY EAC anti-debug bypass debugger using ETW hook, ObRegisterCallbacks and syscall hooks. |
| 231 | <https://blog.csdn.net/gitblog_00023/article/details/143970135> | `eac-reverse` | `zh-cn` | `high` | CSDN mirror of the InfinityHook + ObRegisterCallbacks debugger bypass against EAC. |
| 232 | <https://blog.csdn.net/gitblog_00030/article/details/139285148> | `battleye-reverse` | `zh-cn` | `high` | CSDN writeup on BlindEye hooking ExAllocatePoolWithTag to bypass BattlEye kernel memory scans. |
| 233 | <https://blog.csdn.net/gitblog_00035/article/details/141840630> | `eac-reverse` | `zh-cn` | `medium` | CSDN gitblog article covering EAC/NP driver reverse engineering. |
| 234 | <https://blog.csdn.net/gitblog_00052/article/details/153915410> | `vanguard-reverse` | `zh-cn` | `medium` | CSDN blog analyzing vgk.sys inline hooks on mouclass.sys mouse input using LBR MSR return-address tricks. |
| 235 | <https://blog.csdn.net/gitblog_00295/article/details/159792028> | `hwid-spoof` | `zh-cn` | `high` | CSDN blog deep-dive on EASY-HWID-SPOOFER kernel-level disk/SMBIOS/NIC/GPU HWID spoofer. |
| 236 | <https://blog.csdn.net/gitblog_00314/article/details/157377589> | `vanguard-reverse` | `zh-cn` | `high` | CSDN Vanguard anti-cheat deep-dive on vgk.sys DriverEntry and \Device\vgk_PLZNOHACK IOCTL. |
| 237 | <https://blog.csdn.net/gitblog_00428/article/details/141547409> | `eac-reverse` | `zh-cn` | `high` | CSDN white-hat wiki intro to EAC kernel anti-cheat architecture and its driver requirement. |
| 238 | <https://blog.csdn.net/gitblog_00540/article/details/162007840> | `hwid-spoof` | `zh-cn` | `high` | CSDN guide to a Windows hardware-info modification tool using dispatch and physmem methods. |
| 239 | <https://blog.csdn.net/gitblog_00601/article/details/160081840> | `hwid-spoof` | `zh-cn` | `high` | CSDN ultimate guide to EASY-HWID-SPOOFER covering GUI and driver layer. |
| 240 | <https://blog.csdn.net/gitblog_00660/article/details/157988079> | `vanguard-reverse` | `zh-cn` | `medium` | CSDN blog overview of Riot Vanguard's boot-time vgk.sys trust model citing 7786 account bans. |
| 241 | <https://blog.csdn.net/gitblog_00661/article/details/143941614> | `byovd-kernel` | `zh-cn` | `high` | CSDN recommendation writeup for a BE/VAC/EAC kernel-bypass project. |
| 242 | <https://blog.csdn.net/gitblog_00738/article/details/156221702> | `vanguard-reverse` | `zh-cn` | `medium` | CSDN blog citing Reddit analysis of vgk.sys v1.0.0.3 boot behavior that doesn't scan files. |
| 243 | <https://blog.csdn.net/gitblog_00747/article/details/141006901> | `hwid-spoof` | `zh-cn` | `medium` | CSDN blog writeup on HWID-activation tool status after some paths were patched. |
| 244 | <https://blog.csdn.net/gitblog_00783/article/details/141006938> | `eac-reverse` | `zh-cn` | `medium` | CSDN gitblog post about anti-cheat/driver internals and bypass. |
| 245 | <https://blog.csdn.net/gitblog_00809/article/details/160019874> | `kdmapper` | `zh-cn` | `high` | CSDN KDMapper tutorial using Intel iqvw64e.sys to manually map unsigned drivers. |
| 246 | <https://blog.csdn.net/gitblog_00889/article/details/155220467> | `hwid-spoof` | `zh-cn` | `high` | CSDN usage guide for EASY-HWID-SPOOFER hardware fingerprint masking. |
| 247 | <https://blog.csdn.net/gitblog_01070/article/details/161363954> | `hwid-spoof` | `zh-cn` | `high` | CSDN blog revealing a kernel-mode HWID spoofer using disk/SMBIOS modification plus socket IPC. |
| 248 | <https://blog.csdn.net/gitblog_01141/article/details/159945367> | `hwid-spoof` | `zh-cn` | `high` | CSDN deep-dive on EASY-HWID-SPOOFER open-source project use cases and architecture. |
| 249 | <https://blog.csdn.net/hzw320/article/details/127804655> | `generic-anticheat` | `zh-cn` | `medium` | CSDN tutorial on CE bypass driver techniques. |
| 250 | <https://blog.csdn.net/kingswb/article/details/51182865> | `generic-anticheat` | `zh-cn` | `low` | Older CSDN blog post on anti-cheat/driver reversing. |
| 251 | <https://blog.csdn.net/lixinhe_4090/article/details/150271440> | `eac-reverse` | `zh-cn` | `medium` | CSDN writeup on EAC teardown/bypass (Chinese). |
| 252 | <https://blog.csdn.net/m0_68974407/article/details/138706022> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog article on EAC/NP teardown or driver bypass. |
| 253 | <https://blog.csdn.net/master_chenchen/article/details/141033216> | `vanguard-reverse` | `zh-cn` | `medium` | CSDN blog troubleshooting Valorant 9003 covering Vanguard startup chain, Secure Boot and TPM 2.0 requirements. |
| 254 | <https://blog.csdn.net/mc_cc1/article/details/43410377> | `generic-anticheat` | `zh-cn` | `low` | Older CSDN article on anti-cheat / driver topics (Chinese). |
| 255 | <https://blog.csdn.net/mozibai666/article/details/120231435> | `byovd-kernel` | `zh-cn` | `medium` | CSDN blog post discussing CE bypass driver techniques. |
| 256 | <https://blog.csdn.net/nameAlreadyExist/article/details/149087475> | `dma-hardware` | `zh-cn` | `adjacent` | CSDN intro blog on DMA covering virtual vs physical addressing tradeoffs. |
| 257 | <https://blog.csdn.net/qianyannn/article/details/156543957> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog article on EAC/NP internals, drivers or bypass. |
| 258 | <https://blog.csdn.net/qq_33060405/article/details/139497166> | `eac-reverse` | `zh-cn` | `medium` | CSDN post on EAC/NP reverse engineering or bypass (Chinese). |
| 259 | <https://blog.csdn.net/qq_36301061/article/details/156544456> | `generic-anticheat` | `zh-cn` | `medium` | CSDN blog post on OllyDbg / CE anti-cheat bypass driver. |
| 260 | <https://blog.csdn.net/qq_39425846/article/details/85112169> | `byovd-kernel` | `zh-cn` | `medium` | CSDN blog post on OllyDbg / CE bypass driver tutorials. |
| 261 | <https://blog.csdn.net/qq_41963135/article/details/124546933> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog post on EAC/NP teardown, drivers or bypass techniques. |
| 262 | <https://blog.csdn.net/u010711495/article/details/119075935> | `dma-hardware` | `zh-cn` | `adjacent` | CSDN blog explaining DMA working principles — address/data cycles and I/O applications. |
| 263 | <https://blog.csdn.net/w_g3366/article/details/95938668> | `byovd-kernel` | `zh-cn` | `medium` | CSDN blog tutorial on OllyDbg / Cheat Engine anti-detection driver work. |
| 264 | <https://blog.csdn.net/weixin_27199085/article/details/166393705> | `vanguard-reverse` | `zh-cn` | `high` | CSDN Valorant Vanguard ban-risk guide covering input sequences, module hashes and driver signatures. |
| 265 | <https://blog.csdn.net/weixin_28568819/article/details/165919446> | `vanguard-reverse` | `zh-cn` | `high` | CSDN Valorant account-safety guide on Vanguard boot-load, unsigned driver flag and macro ban risk. |
| 266 | <https://blog.csdn.net/weixin_28881787/article/details/112720680> | `vanguard-reverse` | `zh-cn` | `low` | CSDN blog on Valorant crash fixes using sc delete vgc/vgk and Vanguard reinstall. |
| 267 | <https://blog.csdn.net/weixin_29189987/article/details/166299688> | `dma-hardware` | `zh-cn` | `adjacent` | CSDN blog post explaining DMA vs RDMA memory access technologies and their distinctions. |
| 268 | <https://blog.csdn.net/weixin_29322855/article/details/162048498> | `ace-tencent-reverse` | `zh-cn` | `high` | CSDN analysis of ACE-BASE.sys kernel driver persistence mechanism after anti-cheat shutdown. |
| 269 | <https://blog.csdn.net/weixin_29325515/article/details/169457043> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog article on EAC/NP teardown, bypass and driver internals. |
| 270 | <https://blog.csdn.net/weixin_30402231/article/details/166053972> | `vanguard-reverse` | `zh-cn` | `high` | CSDN Valorant 9003 Windows 11 Secure Boot and Vanguard troubleshooting writeup. |
| 271 | <https://blog.csdn.net/weixin_30431445/article/details/166480493> | `kdmapper` | `zh-cn` | `high` | CSDN KDMapper guide with Win10 1607 through Win11 26100 support and PiDDBCacheTable cleanup. |
| 272 | <https://blog.csdn.net/weixin_31188927/article/details/165651712> | `vanguard-reverse` | `zh-cn` | `high` | CSDN post on Valorant error 9003 Vanguard startup chain, Secure Boot and TPM 2.0 troubleshooting. |
| 273 | <https://blog.csdn.net/weixin_32667955/article/details/166817575> | `generic-anticheat` | `zh-cn` | `medium` | CSDN Delta Force anti-cheat deep-dive on kernel protection, HVCI conflicts and behavior analysis. |
| 274 | <https://blog.csdn.net/weixin_34221654/article/details/162318741> | `byovd-kernel` | `zh-cn` | `high` | CSDN tutorial for a Battleye-VAC-EAC kernel-bypass C/C++ project. |
| 275 | <https://blog.csdn.net/weixin_35064596/article/details/112990504> | `hwid-spoof` | `zh-cn` | `medium` | CSDN blog on mobile soft-mod spoofing of IMEI/MEID/SN/MAC versus hard-mod for device-ID registration risk evasion. |
| 276 | <https://blog.csdn.net/weixin_39094034/article/details/127602672> | `dma-hardware` | `zh-cn` | `adjacent` | CSDN blog detailing memory DMA and device memory control with PCIe endpoint DMA to DRAM flow. |
| 277 | <https://blog.csdn.net/weixin_39549899/article/details/111528337> | `hwid-spoof` | `zh-cn` | `medium` | CSDN blog on Xposed/Magisk plus 008/iGrimace/Device Faker API hooks returning fake device IDs against trusted-ID detectors. |
| 278 | <https://blog.csdn.net/weixin_39727976/article/details/111528339> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog post discussing anti-cheat teardown and bypass approaches. |
| 279 | <https://blog.csdn.net/weixin_39847034/article/details/111528336> | `hwid-spoof` | `zh-cn` | `adjacent` | CSDN blog introducing MAS activator and HWID as a permanent hardware-ID activation option. |
| 280 | <https://blog.csdn.net/weixin_42533120/article/details/165919493> | `generic-anticheat` | `zh-cn` | `medium` | CSDN Unity cheat theory analysis referencing BE/TP/EAC/VAC anti-cheat systems. |
| 281 | <https://blog.csdn.net/weixin_42627812/article/details/112189723> | `vanguard-reverse` | `zh-cn` | `medium` | CSDN blog deep-dive on Riot Vanguard kernel anti-cheat vgk.sys DriverEntry and \Device\vgk_PLZNOHACK IOCTL interface. |
| 282 | <https://blog.csdn.net/weixin_42651748/article/details/166815077> | `byovd-kernel` | `zh-cn` | `medium` | CSDN FAQ for a BE/VAC/EAC kernel bypass project covering permissions and anti-cheat detection. |
| 283 | <https://blog.csdn.net/weixin_43778179/article/details/134146028> | `windows-internals` | `zh-cn` | `off-topic` | CSDN blog on dynamically modifying the volume label of mapped network drives in Windows. |
| 284 | <https://blog.csdn.net/weixin_43796670/article/details/129411064> | `battleye-reverse` | `zh-cn` | `medium` | CSDN NoEye simple BattlEye anti-rootkit bypass project (Visual Studio) writeup. |
| 285 | <https://blog.csdn.net/weixin_56039202/article/details/126980383> | `eac-reverse` | `zh-cn` | `medium` | CSDN blog post on anti-cheat teardown and cheat development. |
| 286 | <https://blog.csdn.net/xaiobai123/article/details/144327760> | `byovd-kernel` | `zh-cn` | `medium` | CSDN blog post on OllyDbg / Cheat Engine bypass driver techniques. |
| 287 | <https://blog.csdn.net/youzhangjing_/article/details/132174782> | `windows-internals` | `zh-cn` | `adjacent` | CSDN blog explaining an LSA protection bypass attack technique on Windows. |
| 288 | <https://blog.csdn.net/yundanfengqing_nuc/article/details/82992367> | `dma-hardware` | `zh-cn` | `adjacent` | CSDN blog on Linux DMA driver internals covering bus/physical/virtual address translation. |
| 289 | <https://blog.csdn.net/z20230508/article/details/139004396> | `kernel-driver-dev` | `zh-cn` | `low` | CSDN blog on rewriting the PCI-1723 driver under RTX real-time system to bypass WDM for hardware pass-through. |
| 290 | <https://blog.csdn.net/zhouguangcai8/article/details/28278091> | `byovd-kernel` | `zh-cn` | `high` | CSDN blog on bypassing game anti-cheat engines via signed-driver vulnerabilities (ASUS/ATI/Avast mslo64.sys IOCTLs). |
| 291 | <https://blog.csdn.net/zzy1448331580/article/details/105952048> | `hwid-spoof` | `zh-cn` | `medium` | CSDN blog surveying complete Windows HWID modification solutions. |
| 292 | <https://blog.fa.nta.sy/posts/2026-01-01-telegraph-malware-scams-leaked-gov-docs/> | `telemetry-analysis` | `en` | `off-topic` | Jan 2026 research scraping 6M Telegraph posts documenting malware/scam/leak dumps on telegra.ph. |
| 293 | <https://blog.theori.io/game-hacking-1-881e940ffe00> | `wallhack` | `ko` | `medium` | Theori Medium part 1 covering DX9/11 Z-buffer hooks, DLL injection, and inline hooking for wallhacks. |
| 294 | <https://blog.theori.io/game-hacking-3-c8d24ba30856> | `aimbot-esp` | `ko` | `medium` | Theori Medium part 3 on aimbot principles: yaw/pitch memory writes, visibility checks, and magic-bullet technique. |
| 295 | <https://blog.theori.io/game-hacking-4-29dcf7655687> | `game-reversing-general` | `ko` | `medium` | Theori Korean Medium writeup part 4 on speed hacks via API hooks on QueryPerformanceCounter and Cheat Engine usage. |
| 296 | <https://breached.company/major-cybercrime-forum-takedown-xss-is-administrator-arrested-in-ukraine/> | `legal-case` | `en` | `off-topic` | Breached.company news on the July 2025 arrest of the XSS.is cybercrime forum administrator in Ukraine. |
| 297 | <https://buffgod.com/ko> | `cheat-market` | `ko` | `medium` | Korean localization of Buffgod cheat marketplace landing page. |
| 298 | <https://builtwith.com/redirects/TELEGRA.PH> | `meta-tool-reference` | `en` | `adjacent` | BuiltWith listing of inbound redirects (mostly .ru domains) pointing to telegra.ph pages. |
| 299 | <https://bulkscript.com/> | `cheat-market` | `en` | `high` | BulkScript multi-game cheat vendor homepage listing Fortnite among 12+ titles. |
| 300 | <https://bulkscript.com/blog/hwid-spoofer-nedir-kalici-spoofer-rehberi> | `hwid-spoof` | `tr` | `medium` | Turkish blog guide explaining what an HWID spoofer is and how permanent spoofers work. |
| 301 | <https://business.4gamer.net/article/2106/21062801/> | `generic-anticheat` | `ja` | `medium` | 4Gamer Business article on EA's proprietary kernel-mode EA Anticheat deployment to Battlefield 1. |
| 302 | <https://c.tieba.baidu.com/p/8219236948?pn=2> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba LoL Taiwan-server thread on Vanguard rollout citing hardware-level bans and mid-match script detection. |
| 303 | <https://camelotcheats.com/hwid-spoofer/permanent/> | `hwid-spoof` | `en` | `medium` | CamelotCheats permanent HWID spoofer product page. |
| 304 | <https://chamscheats.com/blogs/what-is-an-hwid-spoofer> | `hwid-spoof` | `en` | `medium` | ChamsCheats introductory blog on HWID spoofers. |
| 305 | <https://chdh.me/tools/learn/forum-cn/125/> | `cheat-dev-general` | `zh-cn` | `low` | Chinese-forum directory blog page reviewing JingYi forum history, 125.la to ijingyi.com redirect, and grey-area cheat content. |
| 306 | <https://cheat-master.ru/forum/126> | `generic-anticheat` | `ru` | `low` | cheat-master.ru anti-cheats subforum index. |
| 307 | <https://cheat-master.ru/forum/14-389877-1> | `cheat-dev-general` | `ru` | `low` | cheat-master.ru beginner glossary thread on cheat terminology. |
| 308 | <https://cheat-master.ru/forum/14-611586-1> | `cheat-dev-general` | `ru` | `low` | cheat-master.ru SA:MP cheats FAQ thread describing cheat types. |
| 309 | <https://cheat-master.ru/forum/179-615472-3> | `cheat-dev-general` | `ru` | `low` | cheat-master.ru GTA JayKoZa External Mod Menu 2.0.0 thread discussing DMA vs non-DMA cheat writing. |
| 310 | <https://cheat-master.ru/forum/184-797709-1> | `cheat-market` | `ru` | `medium` | Cheat-Master.ru RageMP lag switch cheat thread (wallbangs via desync). |
| 311 | <https://cheat-master.ru/forum/20-783412-1> | `fortnite-direct` | `ru` | `high` | Cheat-Master.ru Fortnite scripts subforum thread 20-783412. |
| 312 | <https://cheat-master.ru/forum/20-789015-1> | `fortnite-direct` | `ru` | `high` | Cheat-Master.ru Fortnite scripts subforum thread 20-789015. |
| 313 | <https://cheat-master.ru/forum/20-794428-1> | `fortnite-direct` | `ru` | `high` | Cheat-Master.ru Fortnite scripts subforum thread 20-794428. |
| 314 | <https://cheat-master.ru/forum/20-798185-1> | `fortnite-direct` | `ru` | `high` | Cheat-Master.ru Fortnite scripts subforum thread 20-798185. |
| 315 | <https://cheat-master.ru/forum/232-761137-1> | `cheat-market` | `ru` | `medium` | Cheat-Master.ru private Rust cheat thread with EAC bypass and built-in HWID spoofer. |
| 316 | <https://cheat-master.ru/forum/232-762804-1> | `hwid-spoof` | `ru` | `medium` | Cheat-Master.ru HackLab HWID spoofer thread spoofing SSD/HDD/BIOS/mobo/GPU/net until reboot. |
| 317 | <https://cheat-master.ru/forum/232-774867-1> | `fortnite-direct` | `ru` | `high` | cheat-master.ru thread on AHK aim / Fortnite cheat release. |
| 318 | <https://cheat-master.ru/forum/232-785194-1> | `cheat-market` | `ru` | `medium` | Cheat-Master.ru Ring1 EFT cheat thread, BattlEye undetected with static HWID spoofer. |
| 319 | <https://cheat-master.ru/forum/287-756168-1> | `cheat-dev-general` | `ru` | `medium` | Cheat-Master.ru forum thread 287-756168 in private cheats subforum. |
| 320 | <https://cheat-master.ru/forum/295-770895-1> | `fortnite-direct` | `ru` | `high` | cheat-master.ru thread on RING-1 private Fortnite cheat with spoofer. |
| 321 | <https://cheat-master.ru/forum/315-794840-1> | `cheat-market` | `ru` | `medium` | Cheat-Master.ru private Rust cheat thread with EAC bypass and HWID spoofer features. |
| 322 | <https://cheat-master.ru/forum/50-684070-1> | `cheat-dev-general` | `ru` | `low` | cheat-master.ru SA:MP cheats and NOPs FAQ thread. |
| 323 | <https://cheat-master.ru/forum/50-720001-1> | `hwid-spoof` | `ru` | `medium` | Cheat-Master.ru thread offering a standalone HWID spoofer for BattlEye/EAC games. |
| 324 | <https://cheater.fun/tags/fortnite%20spoofer/> | `hwid-spoof` | `en` | `high` | Cheater.fun tag index listing Fortnite spoofer releases. |
| 325 | <https://cheater.ninja/fortnite> | `fortnite-direct` | `en` | `high` | Cheater.ninja Fortnite category listing cheats and spoofers. |
| 326 | <https://cheatermad.com/bypass/> | `hwid-spoof` | `en` | `medium` | CheaterMad bypass category index listing spoofer and anti-cheat bypass releases. |
| 327 | <https://cheatermad.com/fortnite-free-spoofer-smuv-cleaner-2021/> | `hwid-spoof` | `en` | `high` | CheaterMad post releasing SMUV free Fortnite spoofer/cleaner (2021). |
| 328 | <https://cheatgarden.com/zh/fortnite-cheats> | `fortnite-direct` | `zh-cn` | `high` | CheatGarden Chinese-language Fortnite cheat product listings. |
| 329 | <https://cheatglobal.com/tags/fortnite-aimbot/> | `cheat-market` | `en` | `high` | CheatGlobal forum tag index listing Fortnite aimbot vendor threads like ngrhook and SEKAHOOK. |
| 330 | <https://cheatsfortnite.com/> | `fortnite-direct` | `en` | `high` | CheatsFortnite.com storefront homepage selling Fortnite cheats. |
| 331 | <https://cheatstore.net/blog/permanent-vs-temporary-hwid-spoofer-best-choice-2026> | `hwid-spoof` | `en` | `medium` | CheatStore blog comparing permanent vs temporary HWID spoofers for 2026. |
| 332 | <https://cheatstore.net/hwid-spoofer> | `hwid-spoof` | `en` | `medium` | CheatStore HWID spoofer catalog covering permanent, temporary, and TPM variants. |
| 333 | <https://cheatsupply.com/fortnite-cheats> | `cheat-market` | `en` | `high` | CheatSupply clearnet Fortnite cheat marketplace with pricing and crypto/QR payment flow. |
| 334 | <https://cheatsupply.com/guides/best-fortnite-cheats> | `cheat-market` | `en` | `high` | CheatSupply guide covering externals, colorbots and 2026 kernel-cheat pricing floor. |
| 335 | <https://cloud.tencent.com/developer/article/1756196> | `eac-reverse` | `zh-cn` | `high` | Tencent Cloud dev article on EAC.sys sloppy mapping — section hijack plus APC shellcode delivery to inject unsigned code into a protected process. |
| 336 | <https://cloud.tencent.com/developer/article/1768958> | `anti-vm` | `zh-cn` | `high` | Tencent Cloud dev article on anti-cheat VMM detection using MSR writes, DB exceptions and XSETBV in BE and EAC. |
| 337 | <https://cloud.tencent.com/developer/article/1768974> | `eac-reverse` | `zh-cn` | `medium` | Tencent Cloud developer article on EAC injection / bypass techniques (Chinese). |
| 338 | <https://cloud.tencent.com/developer/article/1876277> | `eac-reverse` | `zh-cn` | `medium` | Tencent Cloud developer article on EAC injection / integrity check bypass (Chinese). |
| 339 | <https://cloud.tencent.com/developer/article/1876281> | `generic-anticheat` | `zh-cn` | `medium` | Tencent Cloud dev article on a 3-layer anti-cheat detection model across process/memory, behavior and driver. |
| 340 | <https://cloud.tencent.com/developer/information/RDTSC> | `anti-vm` | `zh-cn` | `medium` | Tencent Cloud dev wiki tag page on RDTSC timing attacks referencing EAC TSC emulation bypass. |
| 341 | <https://conference.hitb.org/hitbsecconf2023ams/materials/D1T2%20-%20Bypassing%20Anti-Cheats%20&%20Hacking%20Competitive%20Games%20-%20Rohan%20Aggarwal.pdf> | `generic-anticheat` | `en` | `high` | Rohan Aggarwal HITB AMS 2023 slide deck on bypassing anti-cheats (EAC/BattlEye/Vanguard) in competitive games. |
| 342 | <https://context7.com/megadose/onionsearch> | `onion-search` | `en` | `adjacent` | Context7 documentation mirror of the megadose/OnionSearch tool. |
| 343 | <https://crazycapystore.com/product/direct-fortnite-dma/> | `fortnite-direct` | `en` | `high` | CrazyCapy store product page for a Direct Fortnite DMA cheat. |
| 344 | <https://creedv2.com/blog/permanent-vs-temporary-hwid-spoofer-choosing-your-solution-in-2026> | `hwid-spoof` | `en` | `medium` | CreedV2 blog comparing permanent vs temporary HWID spoofers in 2026. |
| 345 | <https://cshacked.pl/gta-v-online-170-mod-menu-fsl-local-gtao-saves-t185670/?page=4> | `generic-anticheat` | `pl` | `low` | Polish cshacked.pl thread on GTA V Online mod menu with BattlEye handling via launcher -nobattleye option. |
| 346 | <https://csoonline.com/article/2825872/amature-cries-wolf-and-says-krebsonsecurity-was-hacked.html> | `news-generic` | `en` | `off-topic` | CSO Online news article about a false claim that KrebsOnSecurity was hacked, tangential to darknet research. |
| 347 | <https://cybershopcyprus.com/blogs/cyber-security/how-to-use-ahmia-a-step-by-step-guide> | `tor-navigation` | `en` | `adjacent` | Step-by-step how-to for using Ahmia as a clearnet-to-onion pivot. |
| 348 | <https://cybershopcyprus.com/blogs/cyber-security/how-to-use-torch-search-engine-a-step-by-step-guide> | `onion-search` | `en` | `adjacent` | CyberShopCyprus step-by-step blog on using the Torch dark-web search engine. |
| 349 | <https://cyble.com/knowledge-hub/top-10-dark-web-search-engines/> | `tor-navigation` | `en` | `adjacent` | Cyble threat-intel roundup listing dark-web search engines (Ahmia, Torch, Haystak, etc.). |
| 350 | <https://d.hatena.ne.jp/keyword/%E3%82%A2%E3%83%B3%E3%83%81%E3%83%81%E3%83%BC%E3%83%88> | `generic-anticheat` | `ja` | `low` | Japanese Hatena keyword hub for the term 'anti-cheat'. |
| 351 | <https://d.hatena.ne.jp/keyword/Fortnite%E6%94%BB%E7%95%A5> | `fortnite-direct` | `ja` | `low` | Japanese Hatena keyword hub for Fortnite strategy guides. |
| 352 | <https://d.hatena.ne.jp/keyword/UEFN> | `fortnite-direct` | `ja` | `low` | Japanese Hatena keyword hub page for UEFN (Unreal Editor for Fortnite). |
| 353 | <https://dailygamingguides.com/articles/fortnite-cheat-guide/> | `fortnite-direct` | `en` | `high` | DailyGamingGuides article walking through Fortnite cheating options. |
| 354 | <https://dark.fail/exploit-in> | `tor-navigation` | `en` | `low` | dark.fail status page confirming the canonical v3 onion for Exploit.in forum. |
| 355 | <https://darknetlive.com/outdated/exploit> | `tor-navigation` | `en` | `low` | Darknetlive outdated listing page for the Exploit.in v3 onion. |
| 356 | <https://darkweb.thugs.red/site/174-dread> | `tor-navigation` | `en` | `low` | DarkWeb Monitor onion-index listing for the Dread forum. |
| 357 | <https://darkweb101.com/articles/ahmia-search-engine> | `tor-navigation` | `en` | `adjacent` | Darkweb101 guide to Ahmia clearnet-to-onion pivot search engine. |
| 358 | <https://darkwebdecoded.com/guides/dark-web-search-engines/> | `tor-navigation` | `en` | `adjacent` | Darkwebdecoded comparative guide on Torch vs Ahmia mechanics and index coverage. |
| 359 | <https://darkwebdecoded.com/guides/how-to-use-ahmia-search-engine/> | `onion-search` | `en` | `adjacent` | DarkWebDecoded guide on how to safely use the Ahmia search engine. |
| 360 | <https://databreaches.net/2025/07/24/the-day-after-xss-is-forum-was-seized-it-struggles-to-come-back-online-but-is-it-really-them/> | `legal-case` | `en` | `off-topic` | DataBreaches.net article on XSS.is forum post-seizure recovery attempts and redirector domains. |
| 361 | <https://de.news.hada.io/topic?id=30102> | `generic-anticheat` | `de` | `low` | German hada.io mirror of an NVIDIA RTX Spark post touching on EAC/BattlEye native support. |
| 362 | <https://deepstrike.io/blog/dread-forum-explained> | `tor-navigation` | `en` | `adjacent` | Deepstrike blog explainer on the Dread Tor forum. |
| 363 | <https://deepwiki.com/gmh5225/Hwid-Spoofer-EAC-BE> | `hwid-spoof` | `en` | `high` | DeepWiki auto-generated docs for gmh5225's EAC/BattlEye HWID spoofer repo covering SMBIOS/disk/MAC spoofing. |
| 364 | <https://deepwiki.com/gmh5225/eac-easyanticheat-src-1> | `eac-reverse` | `en` | `high` | DeepWiki documentation of the gmh5225 EAC leak repo, mapping 18 IDA-decompiled EasyAntiCheat C sources and vm.asm covering kernel-module detection, hooks, injected process and VM detection. |
| 365 | <https://deepwiki.com/gmh5225/fortnite-external-cheat-source-code> | `fortnite-direct` | `en` | `high` | DeepWiki breakdown of gmh5225's IOCTL-driver plus DX9/ImGui Fortnite external cheat source. |
| 366 | <https://deepwiki.com/gmh5225/full-hwid-spoofer-v6> | `hwid-spoof` | `en` | `high` | DeepWiki overview of gmh5225/full-hwid-spoofer-v6 kernel-mode HWID spoofer source. |
| 367 | <https://deepwiki.com/skotschia/hwid_spoofer> | `hwid-spoof` | `en` | `medium` | DeepWiki page for skotschia/hwid_spoofer user-mode HWID spoofing utility. |
| 368 | <https://diolinux.com.br/noticias/fortnite-no-linux-beta.html> | `fortnite-direct` | `pt-br` | `high` | Diolinux Brazilian news on Fortnite Linux beta via EAC. |
| 369 | <https://divinedigital.cc/blogs/guides/best-hwid-spoofers-in-2026-a-complete-guide> | `hwid-spoof` | `en` | `medium` | DivineDigital 2026 guide ranking best HWID spoofers. |
| 370 | <https://dl.acm.org/doi/10.1145/3733817.3762701> | `cheat-detection-research` | `en` | `high` | ACM paper (DOI 10.1145/3733817.3762701) on game cheat detection research. |
| 371 | <https://dma.solutions/blog/dma-solutions-overview-2026> | `dma-hardware` | `en` | `high` | dma.solutions 2026 overview post describing their DMA cheat offerings. |
| 372 | <https://dma.solutions/blog/fortnite-dma-cheats-guide> | `dma-hardware` | `en` | `high` | dma.solutions vendor blog guide to Fortnite DMA cheats. |
| 373 | <https://dma.store/> | `dma-hardware` | `en` | `high` | dma.store storefront selling DMA hardware for cheating. |
| 374 | <https://dreadfn.sellpass.io/products/Dread-Temp-Spoofer> | `hwid-spoof` | `en` | `high` | Sellpass storefront for 'Dread' commercial HWID spoofer covering EAC, BattlEye, Vanguard, Ricochet, FiveM. |
| 375 | <https://dreadforum.io/> | `tor-navigation` | `en` | `off-topic` | Clearnet mirror landing for Dread darknet forum. |
| 376 | <https://dtf.ru/ask/1556537-ne-rabotaet-mikrofon-v-nekotoryh-igrah> | `eac-reverse` | `ru` | `low` | DTF Q&A thread about EAC causing microphone conflicts in Hunt Showdown and Hell Let Loose. |
| 377 | <https://dtf.ru/gameindustry/49185-kak-epic-games-lyubit-pc-gaming-i-pytaetsya-ego-spasti> | `eac-reverse` | `ru` | `low` | DTF opinion piece criticizing Epic for dropping EAC Linux support after acquiring Kamu. |
| 378 | <https://dtf.ru/games/1058195-v-elden-ring-na-pk-budet-ispolzovatsya-easy-anti-cheat> | `eac-reverse` | `ru` | `low` | DTF news that Elden Ring on PC will use Easy Anti-Cheat as first FromSoftware title with EAC. |
| 379 | <https://dtf.ru/games/1354349-ea-obyavila-o-sozdanii-pk-antichita-na-urovne-yadra-vpervye-on-poyavitsya-v-fifa-23> | `generic-anticheat` | `ru` | `low` | Russian DTF news post about EA announcing kernel-level PC anti-cheat debuting in FIFA 23. |
| 380 | <https://dtf.ru/games/2771967-otzyvy-v-steam-na-dopolnenie-shadow-of-the-erdtree-dlya-elden-ring-vyrosli-do-v-osnovnom-polozhitelnyh> | `eac-reverse` | `ru` | `low` | DTF news on Shadow of the Erdtree Steam reviews with EAC criticism in comments. |
| 381 | <https://dtf.ru/games/3114689-esli-u-vas-ne-zapuskayutsya-igry-electronic-arts-ispolzuyushih-antichit-ea-anticheat-i-u-vas-ustanovlen-kriptoprovaider-kriptopro> | `generic-anticheat` | `ru` | `low` | DTF registry workaround for EA Anticheat conflicting with KriptoPro crypto provider. |
| 382 | <https://dtf.ru/id3243150/4530089-kak-ispravit-oshibku-net-podklyucheniya-v-dead-by-daylight> | `eac-reverse` | `ru` | `low` | DTF guide to fixing Dead by Daylight EAC error 30005 via EOS reinstall. |
| 383 | <https://dtf.ru/u/135945-soya-jones/2538996-nemnogo-novostei-pro-sot> | `eac-reverse` | `ru` | `low` | DTF user blog on Sea of Thieves adding EAC in a March patch with Proton compatibility. |
| 384 | <https://dtf.ru/u/1922-lies-of-andrei-apanasik/1290835-v-vr-chat-dobavili-easy-anti-cheat-eac> | `generic-anticheat` | `ru` | `medium` | Russian DTF blog post and comments on VRChat adding Easy Anti-Cheat with bypass discussion. |
| 385 | <https://dun.163.com/news/p/b8a19b50b6bc422fbc2834f2281ea2fd> | `dma-hardware` | `zh-cn` | `high` | NetEase Yidun vendor article on 3-layer DMA hardware cheat detection (physical/kernel/behavior). |
| 386 | <https://dun.163.com/news/p/d0359f57d1224f33929940f2aefed624> | `cheat-detection-research` | `zh-cn` | `medium` | NetEase Yidun vendor article on AI visual-cheat detection without memory reads or code injection. |
| 387 | <https://dun.163.com/news/p/dad54fb083dd4be99f6f402347e962e3> | `generic-anticheat` | `zh-cn` | `medium` | NetEase Yidun vendor article on Fortnite cheat policy or Delta Force cheat crackdown. |
| 388 | <https://eboyfriends.gumroad.com/l/fortnite> | `fortnite-direct` | `en` | `high` | Gumroad listing for a paid Fortnite cheat under 'eboyfriends', under-construction stub. |
| 389 | <https://egg.5ch.net/test/read.cgi/game/1593339213/729-n> | `fortnite-direct` | `ja` | `high` | 5ch Fortnite competitive thread 13 covering CRPS partner cheat scandal and Fre jr/Buckle bans. |
| 390 | <https://egg.5ch.net/test/read.cgi/game/1645746012/> | `eac-reverse` | `ja` | `medium` | 5ch SAOAL thread discussing EAC uninstall via EASYANTICHEAT SETUP and launcher rename trick. |
| 391 | <https://el.gta5-mods.com/users/raviabhishek1/files> | `misc-off-scope` | `el` | `off-topic` | Greek-localized GTA5-Mods user file listing for Fortnite-themed GTA 5 skins, no cheats. |
| 392 | <https://elitepvpers.com/forum/fortnite> | `fortnite-direct` | `en` | `high` | Elitepvpers Fortnite subforum landing page for cheat buying/selling and discussion. |
| 393 | <https://elitepvpers.com/forum/rob-run/5392389-any-spoofer.html> | `hwid-spoof` | `en` | `medium` | elitepvpers Dec 2026 thread about HWID ban wave, Revo detection, and CookieBunker/Oxine perm spoofer recommendations. |
| 394 | <https://en.vn-z.vn/threads/nvidia-reflex-surpasses-100-games-a-new-game-ready-driver-for-geforce-rtx-4070-super-and-new-dlss-games.88/> | `misc-off-scope` | `en` | `off-topic` | VN-Zoom EN mirror thread on NVIDIA Reflex and RTX 4070 SUPER driver. |
| 395 | <https://en.vn-z.vn/threads/rtx-500-celebration-continues-nine-dlss-games-and-new-geforce-game-ready-driver-for-%E2%80%98the-finals%E2%80%99.79/> | `misc-off-scope` | `en` | `off-topic` | VN-Zoom EN mirror thread on NVIDIA driver release for THE FINALS/Fortnite. |
| 396 | <https://en.wikipedia.org/wiki/.onion> | `tor-navigation` | `en` | `adjacent` | Wikipedia background reference on the .onion pseudo-TLD. |
| 397 | <https://en.wikipedia.org/wiki/Ahmia> | `onion-search` | `en` | `low` | Wikipedia overview of Ahmia Tor search engine, citing its v3 onion address. |
| 398 | <https://en.wikipedia.org/wiki/Anti-Cheat_Expert> | `ace-tencent-reverse` | `en` | `medium` | English Wikipedia page on Tencent Anti-Cheat Expert (ACE). |
| 399 | <https://en.wikipedia.org/wiki/Arena_of_Valor_SEA_Games_cheating_scandal> | `legal-case` | `en` | `low` | Wikipedia article on the 2025-2026 Arena of Valor SEA Games esports cheating scandal and Tokyogurl/Cheerio conviction. |
| 400 | <https://en.wikipedia.org/wiki/BattlEye> | `battleye-reverse` | `en` | `medium` | Wikipedia overview article on the BattlEye anti-cheat system. |
| 401 | <https://en.wikipedia.org/wiki/BlackLotus> | `byovd-kernel` | `en` | `medium` | Wikipedia article on the BlackLotus UEFI bootkit that bypasses Secure Boot via vulnerable signed bootloaders. |
| 402 | <https://en.wikipedia.org/wiki/Black_Market_Reloaded> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on defunct darknet market Black Market Reloaded. |
| 403 | <https://en.wikipedia.org/wiki/Bleeping_Computer> | `news-generic` | `en` | `off-topic` | Wikipedia article on the BleepingComputer cybersecurity news publication. |
| 404 | <https://en.wikipedia.org/wiki/Bnetd> | `legal-case` | `en` | `low` | Wikipedia article on bnetd open-source Battle.net reimplementation and Blizzard client enforcement lawsuits. |
| 405 | <https://en.wikipedia.org/wiki/BreachForums> | `news-generic` | `en` | `low` | Wikipedia page documenting BreachForums seizures and reconstitutions with onion references. |
| 406 | <https://en.wikipedia.org/wiki/Brian_Krebs> | `news-generic` | `en` | `off-topic` | Wikipedia biography of journalist Brian Krebs. |
| 407 | <https://en.wikipedia.org/wiki/CheatCodes.com> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on unrelated clearnet CheatCodes.com game-codes site. |
| 408 | <https://en.wikipedia.org/wiki/Cheat_Engine> | `meta-tool-reference` | `en` | `medium` | Wikipedia page on Cheat Engine memory editor used for building game trainers. |
| 409 | <https://en.wikipedia.org/wiki/DarkMarket> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on defunct Eckmar DarkMarket darknet marketplace. |
| 410 | <https://en.wikipedia.org/wiki/Darknet_market> | `misc-off-scope` | `en` | `low` | Wikipedia general overview of darknet markets. |
| 411 | <https://en.wikipedia.org/wiki/Darknetlive> | `news-generic` | `en` | `off-topic` | Wikipedia article on Darknetlive, a darknet market news site sold to Incognito admin in 2024. |
| 412 | <https://en.wikipedia.org/wiki/Discord_Leaks> | `misc-off-scope` | `en` | `low` | Wikipedia background article on Discord-origin leak incidents. |
| 413 | <https://en.wikipedia.org/wiki/Dread> | `misc-off-scope` | `en` | `off-topic` | Wikipedia disambiguation page for 'Dread'; noise. |
| 414 | <https://en.wikipedia.org/wiki/Dread_(forum> | `tor-navigation` | `en` | `off-topic` | Wikipedia article on Dread, a Reddit-style darknet forum. |
| 415 | <https://en.wikipedia.org/wiki/Dread_(role-playing_game> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on the Dread tabletop RPG; keyword noise. |
| 416 | <https://en.wikipedia.org/wiki/Dread_Central> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on Dread Central horror site; keyword-collision noise. |
| 417 | <https://en.wikipedia.org/wiki/Dread_Delusion> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on Dread Delusion video game; keyword noise. |
| 418 | <https://en.wikipedia.org/wiki/Dread_Hunger> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on Dread Hunger video game; keyword noise. |
| 419 | <https://en.wikipedia.org/wiki/Dreadnoughts_(video_game> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on Dreadnoughts video game; keyword noise. |
| 420 | <https://en.wikipedia.org/wiki/EBPF> | `windows-internals` | `en` | `low` | Wikipedia article on eBPF kernel tech; adjacent context for Linux-side anti-cheat and kernel hooking. |
| 421 | <https://en.wikipedia.org/wiki/Easy_Anti-Cheat> | `eac-reverse` | `en` | `high` | Wikipedia overview of Easy Anti-Cheat kernel driver and Epic's Kamu acquisition. |
| 422 | <https://en.wikipedia.org/wiki/Evolution_(marketplace> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on defunct Evolution darknet marketplace. |
| 423 | <https://en.wikipedia.org/wiki/Facebook_onion_address> | `tor-navigation` | `en` | `off-topic` | Wikipedia page describing Facebook's v3 onion service address. |
| 424 | <https://en.wikipedia.org/wiki/Fortnite_Ballistic> | `fortnite-direct` | `en` | `high` | Wikipedia article on Fortnite Ballistic, the EAC-protected tactical mode. |
| 425 | <https://en.wikipedia.org/wiki/Genesis_Market> | `account-market` | `en` | `low` | Wikipedia article on the Genesis Market bot-shop seized by the FBI in 2023. |
| 426 | <https://en.wikipedia.org/wiki/Kernel-level_anti-cheat> | `generic-anticheat` | `en` | `medium` | Wikipedia overview of ring-0 anti-cheats (EAC, BattlEye, Vanguard, ACE, nProtect) with risks and controversies. |
| 427 | <https://en.wikipedia.org/wiki/KrebsonSecurity> | `news-generic` | `en` | `off-topic` | Wikipedia article on the KrebsOnSecurity cybersecurity news publication. |
| 428 | <https://en.wikipedia.org/wiki/Nulled> | `cheat-market` | `en` | `low` | Wikipedia article profiling the Nulled cracking forum, adjacent to the underground cheat/crack scene. |
| 429 | <https://en.wikipedia.org/wiki/OGUsers> | `account-market` | `en` | `low` | Wikipedia article on OGUsers account-trading/SIM-swap forum with repeated database dumps. |
| 430 | <https://en.wikipedia.org/wiki/OnionShare> | `tor-navigation` | `en` | `off-topic` | Wikipedia article on OnionShare Tor-based file sharing tool. |
| 431 | <https://en.wikipedia.org/wiki/Operation_Onymous> | `tor-navigation` | `en` | `low` | Wikipedia article on Operation Onymous law-enforcement takedown of hidden services. |
| 432 | <https://en.wikipedia.org/wiki/Reverse_engineering> | `game-reversing-general` | `en` | `low` | Wikipedia general background on reverse engineering; low-value for anti-cheat specifics. |
| 433 | <https://en.wikipedia.org/wiki/Riot_Vanguard> | `vanguard-reverse` | `en` | `medium` | Wikipedia article on Riot Vanguard kernel anti-cheat. |
| 434 | <https://en.wikipedia.org/wiki/Ross_Ulbricht> | `legal-case` | `en` | `off-topic` | Wikipedia biography of Silk Road operator Ross Ulbricht. |
| 435 | <https://en.wikipedia.org/wiki/Russian_Anonymous_Marketplace> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on RAMP, a defunct Russian darknet marketplace. |
| 436 | <https://en.wikipedia.org/wiki/Silk_Road_(marketplace> | `tor-navigation` | `en` | `low` | Wikipedia article on the Silk Road darknet marketplace. |
| 437 | <https://en.wikipedia.org/wiki/Spaces_(social_network> | `legal-case` | `en` | `low` | Wikipedia Spaces social network article mentioning Konstantin Rak being sued by Epic over Fortnite cheats. |
| 438 | <https://en.wikipedia.org/wiki/Spoofing_(anti-piracy_measure> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on spoofing as an anti-piracy measure, unrelated to HWID spoofing. |
| 439 | <https://en.wikipedia.org/wiki/Spoofing_attack> | `hwid-spoof` | `en` | `low` | Wikipedia article on spoofing attacks (IP/MAC/etc.), general background. |
| 440 | <https://en.wikipedia.org/wiki/TheRealDeal> | `misc-off-scope` | `en` | `low` | Wikipedia page on TheRealDeal 0day/exploit darknet market history. |
| 441 | <https://en.wikipedia.org/wiki/The_Hidden_Wiki> | `tor-navigation` | `en` | `low` | Wikipedia article describing The Hidden Wiki .onion directory. |
| 442 | <https://en.wikipedia.org/wiki/The_Hub_(forum> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on The Hub 2014 darknet market review forum. |
| 443 | <https://en.wikipedia.org/wiki/Tor2web> | `tor-navigation` | `en` | `adjacent` | Wikipedia background article on the Tor2Web gateway concept. |
| 444 | <https://en.wikipedia.org/wiki/TorChat> | `tor-navigation` | `en` | `off-topic` | Wikipedia article on TorChat, a defunct Tor hidden-service instant messenger. |
| 445 | <https://en.wikipedia.org/wiki/Tor_(network> | `tor-navigation` | `en` | `low` | Wikipedia overview of the Tor anonymity network, referencing recent 0.4.9.17 release. |
| 446 | <https://en.wikipedia.org/wiki/Tor_Carding_Forum> | `tor-navigation` | `en` | `off-topic` | Wikipedia article on the defunct Tor Carding Forum run by Verto, with v2 deanonymization history. |
| 447 | <https://en.wikipedia.org/wiki/VN-Zoom> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on the VN-Zoom Vietnamese tech forum. |
| 448 | <https://en.wikipedia.org/wiki/Website_spoofing> | `misc-off-scope` | `en` | `off-topic` | Wikipedia article on website spoofing; keyword collision, unrelated to game cheats. |
| 449 | <https://en.wikipedia.org/wiki/White_House_Market> | `misc-off-scope` | `en` | `off-topic` | Wikipedia page on defunct XMR-only darknet market White House Market. |
| 450 | <https://en.wikipedia.org/wiki/XSS.is> | `tor-navigation` | `en` | `adjacent` | Wikipedia article on XSS.is listing a historical v3 onion address (reported defunct). |
| 451 | <https://error-daizenn.hatenablog.com/entry/2025/06/12/202025> | `generic-anticheat` | `ja` | `low` | Hatena blog Riot Games tag/article index listing Vanguard-related posts. |
| 452 | <https://error-daizenn.hatenablog.com/entry/2025/11/15/131636> | `eac-reverse` | `ja` | `high` | Hatena blog on Easy Anti-Cheat blocking the CmUpx.sys driver in Fortnite/VRChat/Rust. |
| 453 | <https://error-daizenn.hatenablog.com/entry/2026/10/06/224040> | `vanguard-reverse` | `ja` | `medium` | Hatena blog post on Riot Vanguard kernel anti-cheat locking Rust/Tauri build artifacts. |
| 454 | <https://es.news.hada.io/topic?id=27539> | `generic-anticheat` | `es` | `medium` | Spanish hada.io mirror of a kernel anti-cheat deep dive covering BattlEye, EAC, Vanguard, FACEIT. |
| 455 | <https://eshubcheats.com/hacks/product/473-fortnite-spoofer-temporary/> | `hwid-spoof` | `en` | `high` | EShubCheats product page for a temporary Fortnite HWID spoofer. |
| 456 | <https://evicted.fun/product-24-spoofer> | `hwid-spoof` | `en` | `medium` | Evicted.fun product page for a HWID spoofer, sister site to evicted.wtf. |
| 457 | <https://evicted.fun/product-7-spoofer> | `hwid-spoof` | `en` | `medium` | Evicted.fun product page for a Fortnite/Rust HWID spoofer. |
| 458 | <https://evicted.wtf/page-120-does-rob-run-have-anti-cheat> | `eac-reverse` | `en` | `low` | Evicted article on Rob Run using Easy Anti-Cheat and the ban/appeal flow. |
| 459 | <https://evicted.wtf/page-167-rob-run-skin-changer> | `cheat-market` | `en` | `low` | Evicted article on Rob Run skin changer and skin unlocks. |
| 460 | <https://evicted.wtf/page-36-how-to-check-hwid-ban> | `hwid-spoof` | `en` | `medium` | Evicted EN guide on checking HWID bans for Rust, Valorant, COD and Tarkov. |
| 461 | <https://evicted.wtf/page-83-rob-run-cheats> | `cheat-market` | `en` | `low` | Evicted writeup about Rob Run cheats and the Recon feature. |
| 462 | <https://evicted.wtf/page-89-does-rob-run-hwid-ban> | `hwid-spoof` | `en` | `low` | Evicted article on Rob Run HWID bans claiming 200k+ bans, bundle covers Fortnite. |
| 463 | <https://evicted.wtf/page-95-rob-run-eviction> | `cheat-market` | `en` | `low` | Evicted writeup on Rob Run eviction mechanics. |
| 464 | <https://evicted.wtf/product-101-fortnite-cheat-evicted-ai-aimbot> | `fortnite-direct` | `en` | `high` | Evicted.wtf product page for Fortnite AI aimbot cheat with HWID spoofer bundle. |
| 465 | <https://evicted.wtf/product-7-spoofer> | `hwid-spoof` | `en` | `medium` | Evicted.wtf product page for a private HWID spoofer. |
| 466 | <https://evicted.wtf/ru/page-106-kak-proverit-ban-po-zhelezu> | `hwid-spoof` | `ru` | `medium` | Evicted RU guide on checking HWID bans in EFT, Fortnite and Valorant. |
| 467 | <https://evicted.wtf/ru/page-53-ban-po-zhelezu-v-fortnite> | `hwid-spoof` | `ru` | `high` | Evicted RU article explaining Fortnite HWID ban duration and spoofer usage. |
| 468 | <https://fate.2ch.net/gamef/subback.html> | `generic-anticheat` | `ja` | `low` | 2ch PC Action board index listing Battlefield 3/1/BFV cheat-discussion threads. |
| 469 | <https://fate.5ch.io/test/read.cgi/gamef/1547027936> | `aimbot-esp` | `ja` | `medium` | 5ch BF2042 p89 comparing mild aimbots-as-aim-assist vs BFV blatant cheats. |
| 470 | <https://fate.5ch.io/test/read.cgi/gamef/1548955622/558-n> | `aimbot-esp` | `ja` | `medium` | 5ch BFV p62 posts on aimbot/WH/magic bullet/damage multiplier menus and video-mode stream hiding. |
| 471 | <https://fate.5ch.io/test/read.cgi/gamef/1549497162/268-n> | `eac-reverse` | `ja` | `medium` | 5ch Elden Ring thread discussing EAC conflicts with mouse/GPU drivers and resident utilities. |
| 472 | <https://fate.5ch.io/test/read.cgi/gamef/1599995854/561-661> | `generic-anticheat` | `ja` | `medium` | 5ch beginner-cheat thread part3 posts on undetected EAC memory reads and Valorant AI aimbot. |
| 473 | <https://fate.5ch.io/test/read.cgi/gamef/1641128170/> | `generic-anticheat` | `ja` | `medium` | 5ch BFV thread p90 naming cheat 四天王 SystemCheats/EngineOwning/PerfectAim/BauntiCheats. |
| 474 | <https://fate.5ch.io/test/read.cgi/gamef/1642308390/250-n> | `generic-anticheat` | `ja` | `low` | 5ch BFV p62 early posts on Chinese Lunar New Year cheater flood and EA weak AC complaints. |
| 475 | <https://fate.5ch.io/test/read.cgi/gamef/1701093429/l50> | `cheat-detection-research` | `ja` | `low` | 5ch BFV p56 JP cheater investigation on SISYO-0512 / ARCREA-SV with YouTube clip references. |
| 476 | <https://fate.5ch.net/test/read.cgi/gamef/1591061123/> | `vanguard-reverse` | `ja` | `low` | 5ch Valorant Part8 thread on Vanguard Ctrl/CapsLock remap conflicts and net cafe reboot complaints. |
| 477 | <https://fate.5ch.net/test/read.cgi/gamef/1591352552/> | `vanguard-reverse` | `ja` | `low` | 5ch Valorant Part15 thread on Vanguard conflicts with Logitech mouse software and capture card drivers. |
| 478 | <https://fate.5ch.net/test/read.cgi/gamef/1594181175/> | `vanguard-reverse` | `ja` | `low` | 5ch Valorant Part47 thread on Vanguard black-box false-ban vs real-cheater miss debate. |
| 479 | <https://fate.5ch.net/test/read.cgi/gamef/1606024749/543-n> | `vanguard-reverse` | `ja` | `low` | 5ch Valorant Part116 thread on YT/Twitter cheat sellers and Vanguard detection misses. |
| 480 | <https://fate.5ch.net/test/read.cgi/gamef/1611769115/323-n> | `vanguard-reverse` | `ja` | `medium` | 5ch Valorant Part132 thread on NA top-7 pro banned mid-scrim for private cheat during tryout. |
| 481 | <https://fate.5ch.net/test/read.cgi/gamef/1620722918/> | `vanguard-reverse` | `ja` | `low` | 5ch Valorant Part198 thread on Vanguard limits and Act 1 end cheater spike. |
| 482 | <https://finalboss.io/fortnite-on-linux-eac-linux-v2-requirements-and-steam-deck-status> | `fortnite-direct` | `en` | `high` | Finalboss guide on EAC Linux v2 requirements and Steam Deck status for Fortnite. |
| 483 | <https://fmkorea.com/index.php?cpage=7&document_srl=9404937626&mid=humor> | `generic-anticheat` | `ko` | `low` | Korean Fmkorea humor thread discussing why Chinese players frequently use cheats across games including Fall Guys, R6, and Valorant. |
| 484 | <https://fncheat.com/> | `cheat-market` | `en` | `high` | FNCheat vendor homepage selling Fortnite ESP/aimbot/radar cheat package. |
| 485 | <https://fncheat.com/features/> | `aimbot-esp` | `en` | `high` | FNCheat feature inventory page listing Fortnite cheat capabilities. |
| 486 | <https://fncheat.com/forum/> | `cheat-market` | `en` | `high` | FNCheat vendor forum index for Fortnite cheat customers. |
| 487 | <https://fncheat.com/forum/undetected-status/> | `cheat-market` | `en` | `high` | FNCheat vendor EAC-undetected status checklist page for their Fortnite cheat. |
| 488 | <https://fncheat.com/reviews/fortnite-eac-update-review-patchdaymike/> | `cheat-market` | `en` | `high` | FNCheat buyer review by patchDayMike of post-EAC-patch rebuild time for the Fortnite cheat. |
| 489 | <https://fogplay.mts.ru/blog/2xko-na-pk-obzor-rannego-dostupa-i-duo-fajtinga-2v2/> | `vanguard-reverse` | `ru` | `low` | MTS FogPlay 2XKO early-access review noting Riot kernel Vanguard requirement. |
| 490 | <https://fogplay.mts.ru/blog/antichit-vanguard-on-demand/> | `vanguard-reverse` | `ru` | `medium` | MTS FogPlay blog describing Vanguard On-Demand architecture and Windows attestation changes. |
| 491 | <https://fogplay.mts.ru/blog/igra-ne-zapuskaetsya-na-pk/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay PC game launch troubleshooting guide covering EAC errors. |
| 492 | <https://fogplay.mts.ru/blog/igry-na-windows-arm-rtx-spark/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay blog on Windows Arm RTX Spark gaming and kernel anti-cheat Arm64 compatibility. |
| 493 | <https://fogplay.mts.ru/blog/igry-steam-na-linux/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay guide on Steam games on Linux via Proton including anti-cheat compatibility. |
| 494 | <https://fogplay.mts.ru/blog/kak-proverit-sovmestimost-igry-so-steam-deck/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay article on checking Steam Deck compatibility including anti-cheat middleware support. |
| 495 | <https://fogplay.mts.ru/blog/kak-zapustit-windows-igry-na-macbook/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay guide on running Windows games on MacBook noting EAC/BE compat with CrossOver/Parallels/Boot Camp. |
| 496 | <https://fogplay.mts.ru/blog/lucsie-novye-igry-rannego-dostupa-2xko-deathground-fellowship/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay early-access games roundup mentioning Riot Vanguard in 2XKO and EAC in Fellowship. |
| 497 | <https://fogplay.mts.ru/blog/oshibka-easy-anti-cheat-30005/> | `generic-anticheat` | `ru` | `medium` | MTS FogPlay troubleshooting guide for Easy Anti-Cheat error 30005 (CreateFile/CreateService). |
| 498 | <https://fogplay.mts.ru/blog/top-7-takticeskih-suterov-na-pk-v-kotorye-stoit-sygrat-v-2025-godu/> | `generic-anticheat` | `ru` | `low` | MTS FogPlay top-7 tactical shooters 2025 listicle mentioning Valorant Vanguard. |
| 499 | <https://forgecheats.com/en/blog/kogda-spufer-ne-pomogaet/> | `hwid-spoof` | `en` | `medium` | ForgeCheats blog post on when HWID spoofers fail against Vanguard and Ricochet in 2026. |
| 500 | <https://forgecheats.com/en/dma/> | `dma-hardware` | `en` | `medium` | ForgeCheats DMA cards and firmware catalog page. |
| 501 | <https://forgecheats.com/en/game/fortnite/> | `fortnite-direct` | `en` | `high` | ForgeCheats Fortnite game category storefront page. |
| 502 | <https://forgecheats.com/en/game/fortnite/courierscript/> | `aimbot-esp` | `en` | `high` | ForgeCheats EN product page for CourierScript Fortnite aimbot/ESP cheat (2026). |
| 503 | <https://forgecheats.com/en/game/hwid-spoofer/> | `hwid-spoof` | `en` | `medium` | ForgeCheats EN HWID spoofer category landing page listing spoofer variants. |
| 504 | <https://forgecheats.com/en/game/hwid-spoofer/bc/> | `smbios-spoof` | `en` | `medium` | ForgeCheats BC HWID spoofer product doing BIOS AHCI/TPM tweaks for BE/EAC spoofing. |
| 505 | <https://forgecheats.com/en/game/hwid-spoofer/permanent/> | `hwid-spoof` | `en` | `high` | ForgeCheats permanent HWID spoofer page advertising Fortnite tournament kick fix and EAC/BE bypass. |
| 506 | <https://forgecheats.com/en/game/hwid-spoofer/reported/> | `hwid-spoof` | `en` | `medium` | ForgeCheats seed-based 1-click 'Reported' HWID spoofer product page. |
| 507 | <https://forgecheats.com/ru/blog/epic-akkaunt-hwid-ban-fortnite/> | `hwid-spoof` | `ru` | `high` | ForgeCheats RU blog on Fortnite Epic account vs HWID bans and when a spoofer is needed. |
| 508 | <https://forgecheats.com/ru/game/hwid-spoofer/tetracyclyne-eac-be-spoofer/> | `hwid-spoof` | `ru` | `high` | ForgeCheats product page for Tetracyclyne USB-booted EAC/BattlEye spoofer. |
| 509 | <https://forgecheats.com/ru/game/hwid-spoofer/ubgg/> | `hwid-spoof` | `ru` | `high` | ForgeCheats product page for UBGG permanent HWID spoofer covering EAC/BE/VGK/Ricochet/ACE/Faceit. |
| 510 | <https://forgecheats.com/tr/blog/oshibki-spufinga-zheleza/> | `hwid-spoof` | `tr` | `high` | ForgeCheats Turkish blog on HWID spoofer errors including RAID0 and van152 Fortnite tournament client fixes. |
| 511 | <https://forgecheats.com/tr/game/fortnite/ignite/> | `fortnite-direct` | `tr` | `high` | ForgeCheats Turkish product page for IGNITE Fortnite cheat at $32 supporting v39+. |
| 512 | <https://forgecheats.com/tr/game/fortnite/prime/> | `fortnite-direct` | `tr` | `high` | ForgeCheats Turkish landing page for Fortnite Prime aimbot+ESP cheat at $10. |
| 513 | <https://forgecheats.com/tr/game/fortnite/vengeance/> | `fortnite-direct` | `tr` | `high` | ForgeCheats Turkish product page for Vengeance Fortnite legit-style aimbot with SpeedHack. |
| 514 | <https://fortniteaimbot.com/features/> | `cheat-market` | `en` | `high` | Commercial Fortnite ESP+aimbot vendor features page. |
| 515 | <https://fortniteaimbot.com/fortnite-aimbot/> | `aimbot-esp` | `en` | `high` | Vendor Fortnite aimbot product page with per-weapon profiles. |
| 516 | <https://fortniteaimbot.com/fortnite-aimbot-hack/> | `aimbot-esp` | `en` | `high` | Vendor landing page for a 2026 Fortnite aimbot hack product. |
| 517 | <https://fortniteaimbot.com/fortnite-cheat-download/> | `cheat-market` | `en` | `high` | Vendor Fortnite cheat download landing page for the 2026 package. |
| 518 | <https://fortniteaimbot.com/fortnite-mod-menu/> | `cheat-market` | `mixed` | `high` | Multilingual vendor product page for a 2026 Fortnite mod menu cheat. |
| 519 | <https://fortniteaimbot.com/tr/blog/fortnite-reboot-plays-guide/> | `fortnite-direct` | `tr` | `medium` | Turkish fortniteaimbot.com blog guide on Fortnite reboot plays strategy. |
| 520 | <https://fortniteaimbot.com/tr/fortnite-esp-hack/> | `fortnite-direct` | `tr` | `high` | Turkish product page selling Fortnite ESP+aimbot at $35/mo or $150 lifetime. |
| 521 | <https://fortnitecheats.net/> | `cheat-market` | `en` | `high` | Vendor landing page selling Fortnite cheats. |
| 522 | <https://forum.donanimarsivi.com/konu/cheat-global-guvenilir-mi.1100671/> | `cheat-market` | `tr` | `low` | DonanimArsivi thread discussing trust of cheat-global site and EAC NullClient errors. |
| 523 | <https://forum.donanimarsivi.com/konu/easy-anti-cheat-ne-demek.522159/> | `eac-reverse` | `tr` | `low` | Turkish Donanım Arşivi forum thread asking what Easy Anti-Cheat is. |
| 524 | <https://forum.donanimarsivi.com/konu/elden-ring-cheat-enginede-tik-nasil-atilir.815169/> | `eac-reverse` | `tr` | `low` | DonanimArsivi thread on using Cheat Engine with Elden Ring under EAC. |
| 525 | <https://forum.donanimarsivi.com/konu/elden-ring-turkce-yama.581599/> | `eac-reverse` | `tr` | `low` | DonanimArsivi thread on Elden Ring Turkish patch that disables EAC during installation. |
| 526 | <https://forum.donanimarsivi.com/konu/ucretli-steam-epic-ubisoft-dlcleri-bedavaya-alma-creamapi.487421/> | `misc-off-scope` | `tr` | `off-topic` | DonanimArsivi CreamAPI DLC unlock guide warning against EAC/BattlEye-protected titles. |
| 527 | <https://forum.donanimhaber.com/fortnite-ana-konu--81577762-6> | `fortnite-direct` | `tr` | `medium` | DonanimHaber main Fortnite thread with cheater sightings and long-range headshot discussion. |
| 528 | <https://forum.donanimhaber.com/xbox-series-s-ana-konu-yeni-nesil-oyun-konsolu-diamond-elite-platinum-plus--141171527-1410> | `fortnite-direct` | `tr` | `low` | DonanimHaber Xbox Series S main thread touching on Fortnite controller aim-assist nerf. |
| 529 | <https://forum.gamevn.com/threads/cheat-engine-6-1-07-06-2011.825991/> | `game-reversing-general` | `vi` | `low` | Vietnamese GameVN thread sharing Cheat Engine 6.1 from June 2011. |
| 530 | <https://forum.gamevn.com/threads/cho-minh-xin-cheat-ps1-aizouban-houshinengi-phong-than.437954/> | `game-reversing-general` | `vi` | `off-topic` | GameVN Vietnamese request thread for PS1 Houshin Engi cheat codes. |
| 531 | <https://forum.gamevn.com/threads/fe8-cheat.62279/page-2> | `game-reversing-general` | `vi` | `off-topic` | GameVN Vietnamese thread sharing Fire Emblem 8 GameShark cheat codes. |
| 532 | <https://forum.gamevn.com/threads/huong-dan-chi-tiet-va-ban-luan-ve-cheat-engine-va-artmoney.594626/page-2> | `game-reversing-general` | `vi` | `low` | GameVN Vietnamese long-running tutorial thread on Cheat Engine and ArtMoney memory editing. |
| 533 | <https://forum.gamevn.com/threads/huong-dan-su-dung-cheat-code-patch-tren-pcsx2.752766/> | `game-reversing-general` | `vi` | `off-topic` | GameVN Vietnamese guide for using cheat codes/patches on the PCSX2 PS2 emulator. |
| 534 | <https://forum.gamevn.com/threads/private-ms-server-lau.440710/> | `misc-off-scope` | `vi` | `off-topic` | Vietnamese GameVN thread about MapleStory private server (lậu). |
| 535 | <https://forum.gamevn.com/threads/so-tay-hacker-hay-lem-ne.599922/> | `misc-off-scope` | `vi` | `off-topic` | GameVN Vietnamese thread sharing a general Vietnamese Hacker Handbook document. |
| 536 | <https://forum.turkmmo.com/> | `cheat-dev-general` | `tr` | `low` | Turkish MMO/cheat forum root index page. |
| 537 | <https://forum.turkmmo.com/konu/3833485-easy-anti-cheat-bypass-ve-kaynak-dosyalari/> | `eac-reverse` | `tr` | `high` | TurkMMO Turkish forum thread sharing Easy Anti-Cheat bypass discussion and source files. |
| 538 | <https://forum.turkmmo.com/konu/3872258-fortnite-hile-satin-al-buy-cheat/> | `fortnite-direct` | `tr` | `high` | TurkMMO thread with Fortnite cheat sales listings for Arcane and Major providers. |
| 539 | <https://forum.turkmmo.com/konu/3880348-elden-ring-hile-trainer/> | `eac-reverse` | `tr` | `medium` | TurkMMO thread describing start_protected_game.exe trick to launch Elden Ring without EAC for trainers. |
| 540 | <https://forum.turkmmo.com/konu/3926334-ce-origins-ninjeye-anticheat-problem/> | `generic-anticheat` | `tr` | `medium` | TurkMMO thread on rebuilding Cheat Engine with renamed strings to evade anti-cheat detection. |
| 541 | <https://forum.turkmmo.com/konu/3957717-7-days-to-die-trainer-sinirsiz-can-aclik-su-aninda-insa-ve-yaratici-mod-hileleri/> | `eac-reverse` | `tr` | `low` | TurkMMO thread on launching 7 Days to Die without EAC via Steam option and 7dLauncher.exe tweak for trainer use. |
| 542 | <https://forum.turkmmo.com/konu/3962056-rascal-ac-bypass/> | `generic-anticheat` | `tr` | `medium` | TurkMMO thread on C++ Bypass.dll injection targeting Rascal Anti-Cheat. |
| 543 | <https://forum.turkmmo.com/tags/fortnite-hile/> | `fortnite-direct` | `tr` | `high` | TurkMMO fortnite-hile tag archive aggregating Fortnite cheat threads. |
| 544 | <https://forum.turkmmo.com/tags/rascal-bypass/> | `generic-anticheat` | `tr` | `medium` | TurkMMO tag index aggregating Rascal/Uriel AC bypass threads and HWID ban removal services. |
| 545 | <https://forum.warthunder.ru/t/antichit-battleye/82851> | `battleye-reverse` | `ru` | `medium` | War Thunder Russian forum thread discussing BattlEye anti-cheat behavior. |
| 546 | <https://forumdread.net/> | `tor-navigation` | `en` | `off-topic` | Clearnet mirror landing for Dread darknet forum. |
| 547 | <https://forums.feedspot.com/game_cheating_and_hacking_forums/> | `cheat-dev-general` | `en` | `low` | Feedspot directory of top 35 game cheating/hacking forums including MPGH, SKYCheats, InfoCheats. |
| 548 | <https://forums.pubg.com/profile/250363-subdread/> | `misc-off-scope` | `en` | `off-topic` | PUBG forums user profile matching 'subdread' keyword, unrelated noise. |
| 549 | <https://gaba-fortnite.hatenablog.com/entry/2025/07/16/060215> | `fortnite-direct` | `ja` | `high` | Hatena blog on Windows 11 KB5063060 24H2 patch fixing EAC/Fortnite kernel driver conflicts. |
| 550 | <https://gaba-fortnite.hatenablog.com/entry/2025/08/18/060212> | `eac-reverse` | `ja` | `high` | Hatena blog on NVIDIA RTX Spark and kernel-level anti-cheat (EAC, BattlEye) compat on Windows on Arm. |
| 551 | <https://gall.dcinside.com/mgallery/board/view/?id=fortniteroyale&no=110669> | `fortnite-direct` | `ko` | `high` | DCInside Fortnite Royale minor gallery thread about Fortnite cheat ecosystem and EAC. |
| 552 | <https://gall.dcinside.com/mgallery/board/view/?id=pathfinder&no=121465> | `generic-anticheat` | `ko` | `low` | DCInside Pathfinder (Apex Legends) minor gallery thread on cheat ecosystem and anti-cheat chatter. |
| 553 | <https://gamebreaker.ru/blog/chity-v-igrah-chto-eto-i-kak-oni-rabotayut> | `cheat-dev-general` | `ru` | `medium` | GameBreaker beginner blog explaining external, internal, kernel, DMA cheats and BYOVD. |
| 554 | <https://gamebreaker.ru/cheat/bleak-eac-dma-firmware> | `dma-firmware` | `ru` | `high` | GameBreaker product page for Bleak private EAC DMA firmware targeting Rust and Fortnite. |
| 555 | <https://gamebreaker.ru/en/blog/dma-oborudovanie-2026-polnyj-gajd-dlya-novichkov> | `dma-hardware` | `en` | `medium` | GameBreaker beginner guide to DMA hardware for 2026. |
| 556 | <https://gamebreaker.ru/en/game/wardogs> | `cheat-market` | `en` | `adjacent` | GameBreaker WarDogs cheats product listing. |
| 557 | <https://gamebreaker.ru/game/cheats-battlefield-6> | `cheat-seller` | `ru` | `low` | GameBreaker Battlefield 6 cheats catalog page with anti-ban advertising. |
| 558 | <https://gamebreaker.ru/game/squad> | `cheat-seller` | `ru` | `low` | GameBreaker catalog page selling Squad cheats. |
| 559 | <https://gamebreaker.ru/game/valorant> | `dma-firmware` | `ru` | `medium` | GameBreaker Valorant cheats page listing DMA firmware VGK IOMMU bypass products. |
| 560 | <https://gamebreaker.ru/game/warface> | `cheat-seller` | `ru` | `low` | GameBreaker Warface private cheats catalog page. |
| 561 | <https://gamek.vn/cheat.htm> | `generic-anticheat` | `vi` | `low` | GameK Vietnamese news tag hub aggregating 'cheat' coverage. |
| 562 | <https://gamek.vn/fortnite-battle-royale.htm> | `fortnite-direct` | `vi` | `low` | GameK Vietnamese news tag hub for Fortnite Battle Royale coverage. |
| 563 | <https://gamek.vn/fortnite-khong-phai-hack-cheat-day-chinh-la-bug-game-khien-ban-co-the-don-tho-va-tieu-diet-doi-thu-ma-khong-he-bi-phat-hien-20180115093518016.chn> | `fortnite-direct` | `vi` | `medium` | GameK Vietnamese article on a Fortnite Fatal Fields underground bug abuse technique to kill opponents undetected. |
| 564 | <https://gamek.vn/fortnite.htm> | `fortnite-direct` | `vi` | `low` | GameK Vietnamese news tag hub aggregating Fortnite coverage. |
| 565 | <https://gamek.vn/gia-nhap-biet-doi-hack-fortnite-cau-be-14-tuoi-bong-choc-doi-doi-tro-thanh-nguoi-giau-co-20190102122120041.chn> | `account-market` | `vi` | `medium` | Vietnamese GameK article on a 14-year-old joining a Fortnite account-cracking crew. |
| 566 | <https://gamek.vn/hack-tai-khoan.htm> | `misc-off-scope` | `vi` | `off-topic` | GameK Vietnamese news tag page aggregating 'account hacking' stories. |
| 567 | <https://gamek.vn/la-streamer-so-mot-the-gioi-nhung-ninja-cung-co-nhung-mang-toi-it-nguoi-biet-toi-nhu-the-nay-day-20200324201843375.chn> | `fortnite-direct` | `vi` | `low` | Vietnamese GameK article on Ninja's darker side, tangent to FaZe Jarvis aimbot ban. |
| 568 | <https://gamemodifier.com/blog/fortnite-cheats-undetected-aimbot-esp-wallhack-2026> | `fortnite-direct` | `en` | `high` | GameModifier blog on 2026 undetected Fortnite aimbot/ESP/wallhack cheats. |
| 569 | <https://gamemodifier.com/blog/fortnite-eac-bypass-easy-anticheat-guide> | `eac-reverse` | `en` | `high` | GameModifier guide on bypassing Easy Anti-Cheat for Fortnite. |
| 570 | <https://games.gg/news/epic-games-initiates-fortnite-token-cheating-crackdown/> | `fortnite-direct` | `en` | `high` | Nov 2026 news article on Epic Games' crackdown on a Fortnite rare-token black market. |
| 571 | <https://gamingforecast.co/null-spoofer-best-spoofer-of-fortnite-eac-working-2024/> | `hwid-spoof` | `en` | `high` | GamingForecast article promoting Null spoofer as Fortnite EAC-working spoofer. |
| 572 | <https://gbps.io/> | `vanguard-reverse` | `en` | `high` | Chris Gates (Gbps) personal blog with deep writeups on Riot Vanguard and EasyAntiCheat internals plus PatchGuard. |
| 573 | <https://gearsme.com/news/online-gaming-cheating-detection-in-2026/> | `cheat-detection-research` | `en` | `medium` | Gearsme article on AI/behavioral anti-cheat detection trends in 2026. |
| 574 | <https://gemekousa.hatenablog.com/entry/20250423/1745406000> | `fortnite-direct` | `ja` | `high` | Hatena blog Fortnite news post on EAC adding Windows on Arm / Snapdragon X support. |
| 575 | <https://gigazine.net/gsc_news/en/20210623-epic-games-voice-easy-anti-cheats> | `eac-reverse` | `en` | `high` | Gigazine EN on Epic offering EAC and voice chat free through EOS for developers. |
| 576 | <https://gigazine.net/gsc_news/en/20210826-anti-cheat-games-selling-point/> | `generic-anticheat` | `en` | `low` | Gigazine EN on Destiny 2 adopting BattlEye and anti-cheat as marketing feature. |
| 577 | <https://gigazine.net/gsc_news/en/20211014-call-of-duty-anti-cheat/> | `generic-anticheat` | `en` | `medium` | Gigazine EN on CoD RICOCHET announcement - kernel driver + ML anti-cheat. |
| 578 | <https://gigazine.net/gsc_news/en/20220423-stop-treating-cheaters-as-enemy/> | `generic-anticheat` | `en` | `low` | Gigazine EN opinion piece on CoD RICOCHET Cloaking approach to cheaters. |
| 579 | <https://gigazine.net/gsc_news/en/20220428-call-of-duty-struck-blind-anti-cheat/> | `generic-anticheat` | `en` | `medium` | Gigazine EN on CoD RICOCHET Cloaking penalty hiding legit players from cheaters. |
| 580 | <https://gigazine.net/gsc_news/en/20220826-genshin-impact-anti-cheat-system-disable-antivirus/> | `byovd-kernel` | `en` | `medium` | Gigazine EN on ransomware abusing Genshin mhyprot2.sys driver to kill AV (BYOVD). |
| 581 | <https://gigazine.net/gsc_news/en/20221205-call-of-duty-mw2-false-ban> | `generic-anticheat` | `en` | `medium` | Gigazine EN article on CoD MW2 RICOCHET mass false bans including singleplayer. |
| 582 | <https://gigazine.net/gsc_news/en/20240121-non-technical-video-games-cheat-mitigations/> | `generic-anticheat` | `en` | `medium` | Gigazine EN on non-technical anti-cheat mitigations (R6 BattlEye bans, level gating). |
| 583 | <https://gigazine.net/gsc_news/en/20241108-call-of-duty-hacker-banned/> | `generic-anticheat` | `en` | `medium` | Gigazine EN on Vizor abusing RICOCHET hardcoded signature strings via Whisper to ban CoD players. |
| 584 | <https://git.hackliberty.org/Git-Mirrors/real-world-onion-sites> | `tor-navigation` | `en` | `adjacent` | Hackliberty Gitea mirror of real-world-onion-sites curated list. |
| 585 | <https://gitcode.csdn.net/6a295c0410ee7a33f27a8dd4.html> | `cheat-dev-general` | `zh-cn` | `low` | GitCode/CSDN mirror of SangGuo's WeChat multi-open personal dev tool writeup. |
| 586 | <https://gitee.com/yangyitzzg/zy_driver> | `kernel-driver-dev` | `zh-cn` | `medium` | Gitee mirror of Zy_Driver C++ kernel driver sample doing memory R/W and keyboard operations. |
| 587 | <https://githacks.org/> | `cheat-dev-general` | `en` | `adjacent` | githacks mirror site that occasionally mirrors back.engineering AC reversing writeups. |
| 588 | <https://githacks.org/_xeroxz> | `byovd-kernel` | `en` | `adjacent` | githacks mirror of _xeroxz's vdm/physmeme/msrexec vulnerable-driver toolkits. |
| 589 | <https://github.com/AM-md/FortniteSpoofer> | `hwid-spoof` | `en` | `high` | GitHub HWID cycler for Win10/11 claiming Fortnite hardware-ban bypass. |
| 590 | <https://github.com/Air14/HyperPlatform> | `hypervisor-bypass` | `en` | `medium` | Maintained Air14 fork of HyperPlatform, commonly used as a base for cheat hypervisors. |
| 591 | <https://github.com/Arty3/Vanguard-Exploit-Analysis> | `vanguard-reverse` | `en` | `medium` | GitHub writeup of a physical-memory exploit manually mapping an unsigned driver past DSE and vgk. |
| 592 | <https://github.com/BishopTopG/all-about-eac> | `eac-reverse` | `en` | `high` | GitHub repo BishopTopG/all-about-eac collecting EasyAntiCheat reversing notes. |
| 593 | <https://github.com/CamxxCore/EasyAntiCheat-Emulator> | `eac-reverse` | `en` | `high` | EasyAntiCheat emulator repo for bypassing/simulating EAC. |
| 594 | <https://github.com/DarthTon/HyperBone> | `hypervisor-bypass` | `en` | `medium` | Minimalistic VT-x hypervisor with hiding capabilities, used as cheat bypass base. |
| 595 | <https://github.com/Dev1lroot/OnionSearch> | `tor-navigation` | `en` | `adjacent` | Python darkweb .onion indexer repo. |
| 596 | <https://github.com/Ducki67/Cyanide/releases/tag/testing> | `sdk-generator` | `en` | `high` | Fortnite-specific SDK dumper/generator fork of Dumper-7 pre-release testing branch. |
| 597 | <https://github.com/EZFNDEV/UEDumper> | `sdk-generator` | `en` | `high` | Fortnite-focused automatic UE SDK dumper via DLL injection targeting pre-4.25 builds. |
| 598 | <https://github.com/Encryqed/Dumper-7> | `sdk-generator` | `en` | `high` | The most prominent UE4/UE5 SDK dumper, actively maintained injected DLL. |
| 599 | <https://github.com/EntityRealm/EACKernelReversal/blob/main/EAC_Complete_Spoofing_Guide.md> | `hwid-spoof` | `en` | `high` | EACKernelReversal repo markdown titled EAC Complete Spoofing Guide covering HWID spoofing techniques. |
| 600 | <https://github.com/Gbps> | `windows-internals` | `en` | `medium` | Chris Gates (Gbps) GitHub profile for low-level Windows and hypervisor research. |
| 601 | <https://github.com/Gbps/gbhv> | `hypervisor-bypass` | `en` | `medium` | gbhv simple Intel VT-x hypervisor framework by Gbps for Windows research. |
| 602 | <https://github.com/HyperDbg/HyperDbg> | `hypervisor-bypass` | `en` | `medium` | Hypervisor-assisted kernel debugger with EPT hooks and stealth tracing. |
| 603 | <https://github.com/KANKOSHEV/Hyperhide> | `hypervisor-bypass` | `en` | `high` | KANKOSHEV/Hyperhide GitHub repo — hypervisor fork used to hide cheats from EAC/BattlEye scans. |
| 604 | <https://github.com/Likon69/WardenScanner> | `generic-anticheat` | `en` | `medium` | GitHub repo WardenScanner: WoW 3.3.5a Warden research tool with RC4 derivation, VTable monitor, HWBP tracer. |
| 605 | <https://github.com/MAZlearner/FortniteSpoofer> | `hwid-spoof` | `en` | `high` | GitHub repo named FortniteSpoofer, HWID spoofer targeting Fortnite/EAC, with French README. |
| 606 | <https://github.com/Mattiwatti> | `windows-internals` | `en` | `medium` | Mattiwatti's GitHub profile: EfiGuard, PatchGuardThoughts, Himemce — Windows kernel/boot/AC research. |
| 607 | <https://github.com/Mattiwatti/EfiGuard> | `byovd-kernel` | `en` | `high` | EfiGuard: UEFI bootkit that disables PatchGuard and DSE at boot time, widely used by AC research community. |
| 608 | <https://github.com/Mattiwatti/PatchGuardThoughts> | `windows-internals` | `en` | `medium` | PatchGuardThoughts: research notes on Windows PatchGuard context layout and verification routines. |
| 609 | <https://github.com/McDaived/UE-Dumper> | `sdk-generator` | `en` | `high` | UE4/UE5 SDK generator supporting UE 4.20-5.3 including Fortnite shipping binary. |
| 610 | <https://github.com/NextrixVFX/fortnite-ac-reversal> | `eac-reverse` | `en` | `high` | NextrixVFX fortnite-ac-reversal GitHub repo documenting Fortnite anti-cheat reverse engineering. |
| 611 | <https://github.com/NotLoBi/NotLoBi> | `tor-navigation` | `en` | `adjacent` | GitHub OSINT cheat-sheet listing OnionSearch, OnionIndex, OnionLand tools. |
| 612 | <https://github.com/Onion-Alien/onion-board/pull/85> | `tor-navigation` | `en` | `adjacent` | GitHub pull request on the Onion-Alien/onion-board repo, a Tor onion directory project. |
| 613 | <https://github.com/Parckwart/onion-sites-that-dont-suck> | `tor-navigation` | `en` | `adjacent` | Curated onion list covering GlobaLeaks, OnionShare, Qubes, Tor Project. |
| 614 | <https://github.com/Sloff11550/Anti-cheat-Guide---Readme> | `generic-anticheat` | `en` | `medium` | GitHub repo hosting an anti-cheat removal and awareness guide README. |
| 615 | <https://github.com/SnyakoCode/wyvernkernel> | `generic-anticheat` | `en` | `medium` | Wyvernkernel: KDMapper-loaded driver for anti-cheat bypass and cross-process memory I/O. |
| 616 | <https://github.com/TheGeogeo/DumperX> | `sdk-generator` | `en` | `high` | Injectable DLL SDK generator for UE4/UE5 games auto-discovering GObjects/GNames/ProcessEvent. |
| 617 | <https://github.com/ThecaioX/FortniteSpoofer> | `hwid-spoof` | `en` | `high` | GitHub repo ThecaioX/FortniteSpoofer: HWID/serial/MAC randomizer targeting Fortnite and Valorant bans. |
| 618 | <https://github.com/YMY1666527646/nigusFN> | `fortnite-direct` | `mixed` | `high` | Fortnite cheat project repository (nigusFN). |
| 619 | <https://github.com/_xeroxz> | `byovd-kernel` | `en` | `medium` | _xeroxz GitHub profile with vdm, physmeme, msrexec vulnerable-driver manipulation repos. |
| 620 | <https://github.com/adamvalves/easyanticheat-kernel-driver-re> | `eac-reverse` | `en` | `high` | GitHub repo reverse-engineering the EasyAntiCheat kernel driver. |
| 621 | <https://github.com/adrianyy/EACReversing> | `eac-reverse` | `en` | `high` | GitHub repo by adrianyy containing EasyAntiCheat driver reversing notes and tooling. |
| 622 | <https://github.com/ajkhoury/HvDbg> | `hypervisor-bypass` | `en` | `medium` | ajkhoury/HvDbg hypervisor debugger with EPT hooks, referenced in anti-cheat bypass research. |
| 623 | <https://github.com/alphaSeclab/awesome-reverse-engineering/blob/master/Readme_full.md> | `meta-tool-reference` | `mixed` | `low` | alphaSeclab awesome-list aggregating reverse engineering tools, papers and tutorials. |
| 624 | <https://github.com/armvirus/SinMapper> | `ring0-mapper` | `en` | `medium` | SinMapper repo, a manual-map driver loader used in kernel cheat development. |
| 625 | <https://github.com/aydencharles/onionHEN> | `cheat-dev-general` | `en` | `low` | PS5 jailbreak HEN with cheat engine for JSON/SHN/MC4/ShnExt, pulling HEN-Cheats-Collection and PS-Game-Patch. |
| 626 | <https://github.com/bbfox0703/UE5CEDumper> | `sdk-generator` | `en` | `high` | x64 UE Dumper for UE 4.11-5.8 with Cheat Engine bridge and SDK/USMAP export. |
| 627 | <https://github.com/bbfox0703/UE5CEDumper/releases> | `sdk-generator` | `en` | `high` | Release history page for bbfox0703 UE5CEDumper with frequent 2026 builds. |
| 628 | <https://github.com/can1357> | `obfuscation-crypto` | `en` | `medium` | can1357 GitHub profile, co-author of VTIL/NoVmp and back.engineering devirt tooling. |
| 629 | <https://github.com/can1357/NoVmp> | `vmprotect` | `en` | `medium` | can1357's NoVmp static VMProtect 2/3 devirtualizer built on VTIL. |
| 630 | <https://github.com/ch4ncellor/EAC-Reversal> | `eac-reverse` | `en` | `high` | September 2021 reversal project of the EasyAntiCheat driver covering HWID, injection, and integrity checks. |
| 631 | <https://github.com/crimza/solaris-marketplace> | `misc-off-scope` | `en` | `off-topic` | Leaked sources of the Russian Solaris darknet marketplace. |
| 632 | <https://github.com/cybryk/kernelmodeinjector> | `ring0-mapper` | `en` | `medium` | Kernel-mode injector repo used for loading unsigned code into Windows kernel. |
| 633 | <https://github.com/d0do47/fortnite-external> | `fortnite-direct` | `en` | `high` | GitHub repo for a Fortnite external cheat framework with custom kernel driver, page-table R/W, import obfuscation, and UE object parsing. |
| 634 | <https://github.com/dslsdzc/rev-skills/blob/main/.claude/skills/re-anti-cheat/SKILL.md> | `generic-anticheat` | `en` | `medium` | Claude Code SKILL.md playbook for reverse engineering anti-cheat drivers in the dslsdzc/rev-skills repo. |
| 635 | <https://github.com/esooLsIeicuJehT/bloodstrike_linux/blob/main/ANTICHEAT_BYPASS_GUIDE.md> | `generic-anticheat` | `en` | `medium` | Bloodstrike-on-Linux repo markdown guide for bypassing the game's anti-cheat. |
| 636 | <https://github.com/fencehelmsmandock/Fortnite-External-2026> | `fortnite-direct` | `en` | `high` | External Fortnite cheat repo dated 2026. |
| 637 | <https://github.com/firesand/Gentoo-EAC-v2-Fortnite> | `fortnite-direct` | `en` | `high` | Gentoo Linux setup notes for running Fortnite under EAC v2. |
| 638 | <https://github.com/gamecheats-net/EAC-Bypasser> | `eac-reverse` | `en` | `high` | Public EasyAntiCheat bypass repository. |
| 639 | <https://github.com/gmh5225/Driver-EAC-Bypass> | `eac-reverse` | `en` | `high` | Public kernel-mode driver bypassing EasyAntiCheat with r/w memory, NOP patching, API hooking, hook-based IPC. |
| 640 | <https://github.com/gmh5225/Driver-SinMapper> | `ring0-mapper` | `en` | `medium` | Mirror of SinMapper under gmh5225's driver collection for kernel-mode mapping. |
| 641 | <https://github.com/gmh5225/EAC-EasyAntiCheat-Src-1> | `eac-reverse` | `en` | `high` | GitHub repo hosting leaked EasyAntiCheat.sys driver file, primary clearnet EAC-leak mirror. |
| 642 | <https://github.com/gmh5225/EAC-Kernel-Packet-Fucker> | `eac-reverse` | `en` | `high` | Kernel-mode packet filter/killer targeting EasyAntiCheat network traffic. |
| 643 | <https://github.com/gmh5225/awesome-game-security> | `game-reversing-general` | `en` | `high` | Awesome-list repo aggregating game-security and anti-cheat reverse-engineering resources. |
| 644 | <https://github.com/hfiref0x> | `windows-internals` | `en` | `medium` | GitHub profile of hfiref0x, author of UACMe, KDU, WinObjEx64, DSEFix — canonical Windows kernel bypass tooling. |
| 645 | <https://github.com/hfiref0x/DSEFix> | `byovd-kernel` | `en` | `medium` | DSEFix: historical tool to disable Driver Signature Enforcement via CI!g_CiOptions overwrite. |
| 646 | <https://github.com/hfiref0x/KDU> | `byovd-kernel` | `en` | `high` | KDU (Kernel Driver Utility): loads unsigned drivers via known-vulnerable signed providers for DSE bypass. |
| 647 | <https://github.com/hfiref0x/UACME> | `windows-internals` | `en` | `medium` | UACMe repo: collection of 70+ Windows UAC bypass techniques, canonical reference. |
| 648 | <https://github.com/hfiref0x/WinObjEx64> | `windows-internals` | `en` | `medium` | WinObjEx64: Windows kernel object browser used for anti-cheat driver inspection. |
| 649 | <https://github.com/ionescu007/SimpleVisor> | `hypervisor-bypass` | `en` | `medium` | Alex Ionescu's minimal Intel VT-x hypervisor skeleton used as base for cheat HVs. |
| 650 | <https://github.com/jhon2f/fortnite-ac-reversal> | `eac-reverse` | `en` | `high` | GitHub repo jhon2f/fortnite-ac-reversal containing Fortnite EAC reversing notes and PoCs. |
| 651 | <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/07-fortnite-integrity.md> | `eac-reverse` | `en` | `high` | Markdown chapter on Fortnite integrity checks in jhon2f/fortnite-ac-reversal. |
| 652 | <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/13-eac-emulation.md> | `eac-reverse` | `en` | `high` | Markdown chapter on EAC emulation inside the jhon2f/fortnite-ac-reversal repo. |
| 653 | <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/14-workflow-and-checklist.md> | `eac-reverse` | `en` | `high` | Fork of fortnite-ac-reversal documenting workflow/checklist for reversing Fortnite anti-cheat. |
| 654 | <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/docs/analysis/00-index.md> | `eac-reverse` | `en` | `high` | Analysis index doc in jhon2f/fortnite-ac-reversal mapping EAC reversing chapters. |
| 655 | <https://github.com/jhon2f/fortnite-ac-reversal/blob/main/poc/eac-emu-stub/README.md> | `eac-reverse` | `en` | `high` | README for EAC emulation stub PoC under jhon2f/fortnite-ac-reversal. |
| 656 | <https://github.com/jonomango/hv> | `hypervisor-bypass` | `en` | `medium` | jonomango's Intel VT-x hypervisor with EPT and syscall hooks, cheat-research-grade. |
| 657 | <https://github.com/megadose/OnionSearch> | `onion-search` | `en` | `adjacent` | Canonical megadose OnionSearch repo scraping URLs across ahmia/darksearch/onionland/phobos/tordex/tor66/haystack. |
| 658 | <https://github.com/megadose/OnionSearch/blob/master/onionsearch/core.py> | `onion-search` | `en` | `adjacent` | Source file core.py for megadose OnionSearch engine scrapers. |
| 659 | <https://github.com/memN0ps> | `hypervisor-bypass` | `en` | `medium` | memN0ps GitHub profile, Rust kernel and hypervisor research author of hypervisor-rs and illusion-rs. |
| 660 | <https://github.com/memN0ps/hypervisor-101-in-rust> | `hypervisor-bypass` | `en` | `medium` | Rust Intel VT-x hypervisor tutorial, precursor to no-doze. |
| 661 | <https://github.com/memN0ps/hypervisor-rs> | `hypervisor-bypass` | `en` | `medium` | Intel VT-x hypervisor in Rust with EPT hooks and VMX root operation for educational research. |
| 662 | <https://github.com/memN0ps/illusion-rs> | `hypervisor-bypass` | `en` | `medium` | UEFI-launched Rust hypervisor using VT-x + EPT for stealth kernel research on Windows 10/11. |
| 663 | <https://github.com/memN0ps/matrix-rs> | `hypervisor-bypass` | `en` | `medium` | Windows kernel driver Rust hypervisor base for stealth cheat drivers. |
| 664 | <https://github.com/memN0ps/memN0ps> | `hypervisor-bypass` | `en` | `high` | memN0ps GitHub profile README hosting hypervisor and Windows kernel RE projects. |
| 665 | <https://github.com/memN0ps/nozomi-rs> | `hypervisor-bypass` | `en` | `medium` | memN0ps/nozomi-rs Rust hypervisor in the no-doze/nozomi EPT cheat HV lineage. |
| 666 | <https://github.com/metaplex-foundation/metaplex/discussions/4903> | `hwid-spoof` | `en` | `adjacent` | GitHub discussion spam thread in Metaplex repo advertising 'Sync' Fortnite HWID spoofer vs EAC. |
| 667 | <https://github.com/momo5502> | `game-reversing-general` | `en` | `medium` | Maurice Heumann (momo5502) GitHub profile, AC emulator and boiii Call of Duty client author. |
| 668 | <https://github.com/momo5502/boiii> | `game-reversing-general` | `en` | `low` | Unofficial reverse-engineered client for Call of Duty: Black Ops Cold War. |
| 669 | <https://github.com/momo5502/emulator> | `generic-anticheat` | `en` | `medium` | Windows user-mode emulator for running anti-cheat modules outside the OS for research. |
| 670 | <https://github.com/nessietopblogger/bypass-vanguard> | `vanguard-reverse` | `en` | `low` | Suspicious 'Vanguard Bypass Pro' GitHub repo matching a malware distribution pattern. |
| 671 | <https://github.com/niceguy7718/fortnite-spoofer> | `hwid-spoof` | `en` | `high` | HWID spoofer repo targeting Fortnite hardware bans. |
| 672 | <https://github.com/njuj/driver-guard> | `byovd-kernel` | `en` | `medium` | driver-guard repo — scans local kernel drivers against LOLDrivers and detects BYOVD primitives. |
| 673 | <https://github.com/nkga/cheat-driver> | `kernel-driver-dev` | `en` | `medium` | Generic Win32 kernel driver for reading/writing process memory used in cheat development. |
| 674 | <https://github.com/not-matthias/amd_hypervisor> | `hypervisor-bypass` | `en` | `medium` | AMD SVM hypervisor in Rust used for Vanguard/anticheat SVM research. |
| 675 | <https://github.com/not-matthias/kernel-hook> | `hypervisor-bypass` | `en` | `medium` | SVM NPT hook framework, cheat-oriented AMD hypervisor hook primitive. |
| 676 | <https://github.com/pleasantsecto/valorant-vanguard-bypass-2026> | `vanguard-reverse` | `en` | `low` | Suspicious 2026-branded Valorant Vanguard bypass GitHub repo. |
| 677 | <https://github.com/r0ysue/OSG-TranslationTeam> | `meta-tool-reference` | `zh-cn` | `low` | r0ysue's OSG translation team repo hosting Chinese translations of mobile/Android security reversing guides. |
| 678 | <https://github.com/rampageX/real-world-onion-sites> | `tor-navigation` | `en` | `adjacent` | Fork of curated list of mainstream sites' onion service addresses. |
| 679 | <https://github.com/rubyeex> | `generic-anticheat` | `en` | `high` | rubyeex GitHub profile, companion repos to rubyeex.dev AC research blog. |
| 680 | <https://github.com/sh1katagana1/ThreatIntelCheatSheet/blob/main/Dark%20Web.md> | `tor-navigation` | `en` | `adjacent` | Threat-intel cheat-sheet markdown on dark-web tooling including OnionSearch and Tor proxy usage. |
| 681 | <https://github.com/spooferfun/Ioctl-Driver> | `kernel-driver-dev` | `en` | `medium` | Generic IOCTL kernel driver scaffold used in cheat/spoofer development. |
| 682 | <https://github.com/tandasat> | `hypervisor-bypass` | `en` | `medium` | Satoshi Tanda GitHub profile with MiniVisor, HyperPlatform, DdiMon and Hello-VT-rp hypervisor research. |
| 683 | <https://github.com/tandasat/DdiMon> | `hypervisor-bypass` | `en` | `medium` | EPT-based stealth kernel hook/shadow-page framework reference used by cheat devs. |
| 684 | <https://github.com/tandasat/Hello-VT-rp> | `hypervisor-bypass` | `en` | `medium` | Educational Intel VT Redirect Protection sample hypervisor demonstrating guest paging redirect. |
| 685 | <https://github.com/tandasat/HyperPlatform> | `hypervisor-bypass` | `en` | `medium` | Widely-cited educational Intel VT-x based hypervisor framework. |
| 686 | <https://github.com/thecruz/kdmapper> | `kdmapper` | `en` | `medium` | Fork of kdmapper, iqvw64e.sys-based unsigned kernel driver mapper. |
| 687 | <https://github.com/tldr-pages/tldr/blob/main/pages/common/onionsearch.md> | `onion-search` | `en` | `adjacent` | tldr-pages documentation entry for the onionsearch CLI tool. |
| 688 | <https://github.com/topics/battleye?l=c> | `battleye-reverse` | `en` | `medium` | GitHub topic index listing C-language repositories tagged BattlEye. |
| 689 | <https://github.com/topics/bypass-eac> | `eac-reverse` | `en` | `high` | GitHub topic index listing repos tagged bypass-eac. |
| 690 | <https://github.com/toreto67/fortnite-ac-reversal> | `eac-reverse` | `en` | `high` | Fork/mirror repo toreto67/fortnite-ac-reversal with Fortnite EAC reversing material. |
| 691 | <https://github.com/tulovec96/onionsearch> | `onion-search` | `en` | `adjacent` | Production .onion search engine: distributed crawler with Postgres FTS and public UI/API. |
| 692 | <https://github.com/tylerkenyon/eac-eos-fortnite-analysis> | `eac-reverse` | `en` | `high` | GitHub repo analyzing EasyAntiCheat and Epic Online Services internals for Fortnite. |
| 693 | <https://github.com/vmcall/amd_hypervisor> | `hypervisor-bypass` | `en` | `medium` | vmcall's AMD SVM hypervisor base, referenced for Vanguard/VGK SVM bypass work. |
| 694 | <https://github.com/vtil-project/VTIL-Core> | `obfuscation-crypto` | `en` | `medium` | VTIL-Core virtual-machine translation intermediate language used for VMP and Themida devirtualization pipelines. |
| 695 | <https://github.com/wbaby/bootkit-rs> | `byovd-kernel` | `en` | `low` | Rust UEFI bootkit proof-of-concept repo, adjacent kernel/boot-time persistence tooling. |
| 696 | <https://github.com/wbenny/hvpp> | `hypervisor-bypass` | `en` | `medium` | Lightweight C++ Intel VT-x hypervisor with EPT, popular cheat framework base. |
| 697 | <https://github.com/xetzzy/Fortnite-External-Source> | `fortnite-direct` | `en` | `high` | GitHub repo publishing Fortnite external cheat source code. |
| 698 | <https://gitlab.com/blackstars/monotone-hwid-spoofer> | `hwid-spoof` | `en` | `medium` | GitLab repo blackstars/monotone-hwid-spoofer, a custom HWID spoofer for bypassing hardware/IP bans. |
| 699 | <https://gitlab.com/darkprojectss/fortnite-hack-2026> | `fortnite-direct` | `en` | `high` | GitLab repo advertising a 2026 Fortnite cheat drop. |
| 700 | <https://gitlab.com/djwayne/monotone-hwid-spoofer> | `hwid-spoof` | `en` | `high` | djwayne/monotone-hwid-spoofer GitLab repo with kernel HWID spoofer source code. |
| 701 | <https://gitlab.com/explore/projects/topics/HWID> | `hwid-spoof` | `en` | `adjacent` | GitLab topic index listing public projects tagged HWID (spoofers and related tooling). |
| 702 | <https://gitlab.com/explore/projects/topics/cs2-hwid-spoofer> | `hwid-spoof` | `en` | `medium` | GitLab topic explorer listing projects tagged cs2-hwid-spoofer. |
| 703 | <https://gitlab.com/explore/projects/topics/dayz-hwid-spoofer> | `hwid-spoof` | `en` | `medium` | GitLab topic index of DayZ-targeted HWID spoofer projects (BattlEye). |
| 704 | <https://gitlab.com/explore/projects/topics/easy-anticheat-bypass> | `eac-reverse` | `en` | `high` | GitLab topic explorer listing projects tagged easy-anticheat-bypass. |
| 705 | <https://gitlab.com/explore/projects/topics/fivem-bypass-ban> | `hwid-spoof` | `en` | `medium` | GitLab topic index listing FiveM ban-bypass projects. |
| 706 | <https://gitlab.com/explore/projects/topics/fivem-spoofer> | `hwid-spoof` | `en` | `medium` | GitLab topic index listing FiveM HWID-spoofer projects. |
| 707 | <https://gitlab.com/explore/projects/topics/fortnite+esp+hack> | `aimbot-esp` | `en` | `high` | GitLab topic index of Fortnite ESP/hack repos. |
| 708 | <https://gitlab.com/explore/projects/topics/fortnite-free> | `fortnite-direct` | `en` | `high` | GitLab topic listing free Fortnite cheat projects. |
| 709 | <https://gitlab.com/explore/projects/topics/fortnite-wallhack> | `wallhack` | `en` | `high` | GitLab topic page indexing fortnite-wallhack repos. |
| 710 | <https://gitlab.com/explore/projects/topics/spoofer> | `hwid-spoof` | `en` | `adjacent` | GitLab topic index listing general spoofer projects. |
| 711 | <https://gitlab.com/explore/projects/topics/valorant-hwid-spoofer> | `hwid-spoof` | `en` | `medium` | GitLab topic index of Valorant HWID spoofer projects (Vanguard-targeted). |
| 712 | <https://gitlab.com/explore/projects/topics/warzone-spoofer> | `hwid-spoof` | `en` | `medium` | GitLab topic index of Warzone/Ricochet-targeted HWID spoofer projects. |
| 713 | <https://gitlab.com/johnxgooa/fortnite-hack-cheat-2026> | `aimbot-esp` | `en` | `high` | GitLab repo johnxgooa/fortnite-hack-cheat-2026 advertising a Fortnite cheat. |
| 714 | <https://greavesnet.com/author/https-secret-club-author-memn0ps/> | `hypervisor-bypass` | `en` | `medium` | Greavesnet author page aggregating memN0ps hypervisor and kernel RE posts. |
| 715 | <https://guidedhacking.com/forums/anticheat-bypass-antidebug-tutorials.46/> | `generic-anticheat` | `en` | `medium` | GuidedHacking anti-cheat bypass and antidebug tutorials subforum index with stickied EAC guides. |
| 716 | <https://guidedhacking.com/threads/easy-anti-cheat-eac-driver-dumps-unpacked-modules.12281/> | `eac-reverse` | `en` | `high` | GuidedHacking thread hosting unpacked EasyAntiCheat.sys dumps, usermode DLL, Rust/Apex strings and tracer log. |
| 717 | <https://gwb.tencent.com/community/detail/127358> | `generic-anticheat` | `zh-cn` | `medium` | Tencent GWB community article analyzing anti-cheat system / game security (Chinese). |
| 718 | <https://habr.com/en/articles/1021894/> | `generic-anticheat` | `en` | `medium` | Habr article (English) part of 'Человек мухлюющий' series on anti-cheat limitations. |
| 719 | <https://habr.com/en/articles/123908/comments> | `hwid-spoof` | `ru` | `medium` | Habr article comment thread discussing kernel-mode HWID fetch and bypass techniques. |
| 720 | <https://habr.com/en/articles/251199/comments> | `eac-reverse` | `en` | `high` | Habr article comments section discussing EasyAntiCheat screenshot-on-focus client-server capability. |
| 721 | <https://habr.com/en/companies/serverspace/articles/832858/comments/> | `eac-reverse` | `en` | `medium` | Habr comments on EAC War Thunder false positives and kernel driver shipping. |
| 722 | <https://habr.com/en/news/1038630/> | `vanguard-reverse` | `en` | `medium` | Habr English mirror on Vanguard update bricking PCs via SATA/NVMe DMA block. |
| 723 | <https://habr.com/en/news/482830/comments/> | `vanguard-reverse` | `en` | `medium` | Habr comments thread discussing Battlefield V banning Wine/VM accounts. |
| 724 | <https://habr.com/en/post/483068> | `battleye-reverse` | `en` | `medium` | English Habr post on BattlEye architecture (BEService/BEDaisy/BEClient/BEServer) and memory anomaly detection. |
| 725 | <https://habr.com/en/sandbox/68248> | `generic-anticheat` | `en` | `low` | Habr sandbox article (English) related to anti-cheat / cheat scene context. |
| 726 | <https://habr.com/ru/articles/1012168/> | `dma-hardware` | `ru` | `medium` | Habr article taxonomizing CS2 cheat software into usermode/kernelmode/DMA with 2-PC DMA pipeline. |
| 727 | <https://habr.com/ru/articles/1017654/> | `vanguard-reverse` | `ru` | `medium` | Habr article on Valorant Vanguard tray toggle replacing the rename trick for vgk.sys. |
| 728 | <https://habr.com/ru/articles/1038630/> | `battleye-reverse` | `ru` | `medium` | Habr article on reversing BattlEye packet encryption (VMProtect, RSA+AES) with comments on hypervisor hiding. |
| 729 | <https://habr.com/ru/articles/1098572/> | `aimbot-esp` | `ru` | `medium` | Habr article on building aimbot/trigger/no-recoil/no-spread cheats and client-side AC memory checks. |
| 730 | <https://habr.com/ru/articles/1106750/> | `eac-reverse` | `ru` | `medium` | Habr article on modded NVIDIA driver for Frankenstein cards bypassing NVI2 and WDDM 3.2 while keeping EAC/BE signature checks happy. |
| 731 | <https://habr.com/ru/articles/1112714/> | `byovd-kernel` | `ru` | `medium` | Habr article on hackers installing vulnerable Gigabyte drivers for BYOVD ring0 access. |
| 732 | <https://habr.com/ru/articles/429198/> | `kernel-driver-dev` | `ru` | `medium` | Habr article on Kernel-Bridge framework for Ring0 C++17 kernel dev with APC, ObPs callbacks, unsigned driver loading. |
| 733 | <https://habr.com/ru/articles/483068/> | `battleye-reverse` | `ru` | `high` | Habr reverse-engineering writeup of BattlEye covering BEService/BEServer/BEDaisy/BEClient architecture, shellcode dump, and report types. |
| 734 | <https://habr.com/ru/articles/483068/comments/> | `battleye-reverse` | `ru` | `medium` | Comments on Habr BattlEye reverse article discussing Type-1 hypervisor to hide from BE and VMware ban. |
| 735 | <https://habr.com/ru/articles/484420/> | `battleye-reverse` | `ru` | `high` | Habr article on changes in BattlEye and bypass methods: 7-Zip integrity bypass, hypervisor detection in BEClient2, pseudo-C recreation. |
| 736 | <https://habr.com/ru/articles/527006/> | `kernel-driver-dev` | `ru` | `medium` | Habr article covering Kernel-Bridge framework details for Windows ring0 development. |
| 737 | <https://habr.com/ru/articles/550678/comments/> | `byovd-kernel` | `ru` | `low` | Habr article comments on Defender flagging WinRing0-based fan-control apps as HackTool. |
| 738 | <https://habr.com/ru/articles/832300> | `battleye-reverse` | `ru` | `medium` | Habr Russian article analyzing BattlEye shellcode and kernel anti-cheat internals. |
| 739 | <https://habr.com/ru/articles/875130/comments/> | `generic-anticheat` | `ru` | `medium` | Habr article comments on Steam's kernel anti-cheat disclosure policy. |
| 740 | <https://habr.com/ru/articles/929782/> | `vac-anticheat` | `ru` | `medium` | Habr article on CoD Ricochet false-ban investigation tied to ReFS filesystem. |
| 741 | <https://habr.com/ru/articles/988924/> | `generic-anticheat` | `ru` | `medium` | Habr article on Bottles 61.0 Wine wrapper with Eagle tool flagging EAC/BattlEye/Denuvo/Themida in Windows EXEs. |
| 742 | <https://habr.com/ru/companies/eset/articles/310950/> | `byovd-kernel` | `ru` | `medium` | Habr ESET article analyzing signed game driver abused as Ring-0 backdoor via DeviceIoControl. |
| 743 | <https://habr.com/ru/companies/ggsel/articles/970172/comments/> | `dma-hardware` | `ru` | `medium` | Habr comments thread on why cheaters still win, discussing $400 DMA kits and streamer radar setups. |
| 744 | <https://habr.com/ru/companies/kaspersky/articles/693840/> | `byovd-kernel` | `ru` | `medium` | Kaspersky Habr article on Kernel-Bridge C++17 framework for ring0 access via APC/ObPs callbacks and unsigned driver loading. |
| 745 | <https://habr.com/ru/companies/paybeam/articles/1009386/> | `faceit-ac` | `ru` | `medium` | Habr guide on fixing FACEIT Anti-Cheat errors requiring VBS/HVCI, IOMMU and hypervisorlaunchtype auto. |
| 746 | <https://habr.com/ru/companies/selectel/articles/1111834/> | `eac-reverse` | `ru` | `medium` | Habr Selectel article on CachyOS 261122 with EAC v2 Linux kernel module linux-cachyos-eac, SecureBoot/TPM/IOMMU. |
| 747 | <https://habr.com/ru/companies/serverspace/articles/832858/> | `generic-anticheat` | `ru` | `medium` | Habr article part 2 on cheating in games covering EAC memory scan, Vanguard hybrid, and VAC. |
| 748 | <https://habr.com/ru/companies/skillfactory/articles/553210/> | `generic-anticheat` | `ru` | `medium` | Habr Skillfactory article on why anti-cheat blocks overclocking/debugging tools. |
| 749 | <https://habr.com/ru/companies/skillfactory/articles/553210/comments/> | `generic-anticheat` | `ru` | `low` | Comments section of Habr Skillfactory article on anti-cheat blocking overclocking tools. |
| 750 | <https://habr.com/ru/company/skillfactory/blog/552392/comments/> | `generic-anticheat` | `ru` | `medium` | Habr comments on why anti-cheat blocks overclocking tools covering EAC Linux kernel driver, ring0 risks, MSR access. |
| 751 | <https://habr.com/ru/news/487642/comments/> | `byovd-kernel` | `ru` | `medium` | Habr comments thread on vulnerable Gigabyte drivers being used for BYOVD ring0 access. |
| 752 | <https://habr.com/ru/news/498148/> | `vanguard-reverse` | `ru` | `medium` | Habr news article on Valorant Vanguard always-on driver versus EAC/BattlEye with Riot response. |
| 753 | <https://habr.com/ru/news/499690/> | `vanguard-reverse` | `ru` | `medium` | Habr news item on Vanguard anti-cheat update allegedly bricking PCs via DMA firmware blocks. |
| 754 | <https://habr.com/ru/news/580014/> | `eac-reverse` | `ru` | `medium` | Habr news on Epic Games releasing EAC for Linux/macOS via Wine/Proton with Steam Deck support. |
| 755 | <https://habr.com/ru/news/593709> | `generic-anticheat` | `ru` | `low` | Habr Russian news item on kernel anti-cheat industry trend. |
| 756 | <https://habr.com/ru/news/768708/comments/> | `vac-anticheat` | `ru` | `medium` | Habr comments on CS2 checking AMD driver version for VAC, discussing PCIe DMA disguised as Wi-Fi. |
| 757 | <https://habr.com/ru/news/844396/> | `generic-anticheat` | `ru` | `low` | Habr news on BattlEye breaking GTA Online multiplayer on Steam Deck via Proton incompatibility. |
| 758 | <https://habr.com/ru/news/855130/> | `byovd-kernel` | `ru` | `medium` | Habr news on Windows blocking vulnerable drivers (HVCI, BYOVD, mhyprot2.sys in corp attacks). |
| 759 | <https://habr.com/ru/news/893730/> | `byovd-kernel` | `ru` | `medium` | Habr news item on attackers abusing vulnerable signed Gigabyte drivers for ring0 access (BYOVD). |
| 760 | <https://habr.com/ru/news/t/580014> | `generic-anticheat` | `ru` | `low` | Habr Russian news post related to anti-cheat / bypass notification topic. |
| 761 | <https://habr.com/ru/post/1012168> | `cheat-dev-general` | `ru` | `medium` | Habr technical teardown of CS2 cheat software internals. |
| 762 | <https://habr.com/ru/post/322486/comments> | `anti-vm` | `ru` | `medium` | Habr comments on hiding VM from anti-cheat via CPU flags, OEM ids, BIOS tweaks and registry edits. |
| 763 | <https://habr.com/ru/post/437790> | `game-reversing-general` | `ru` | `low` | Habr post covering Nvidia driver / anti-cheat adjacent reversing material. |
| 764 | <https://habr.com/ru/post/483068> | `battleye-reverse` | `ru` | `medium` | Habr Russian post covering BattlEye kernel anti-cheat internals and reverse engineering. |
| 765 | <https://habr.com/ru/post/484420> | `battleye-reverse` | `ru` | `high` | Habr article analyzing BattlEye shellcode internals and kernel anti-cheat trends (Russian). |
| 766 | <https://habr.com/ru/post/553210> | `battleye-reverse` | `ru` | `medium` | Habr Russian-language article on BattlEye shellcode internals and kernel anti-cheat techniques. |
| 767 | <https://habr.com/ru/post/564224> | `eac-reverse` | `ru` | `medium` | Habr article announcing EAC becoming free as part of Epic Online Services, with criticism over false bans. |
| 768 | <https://habr.com/ru/post/688172> | `generic-anticheat` | `ru` | `medium` | Habr Russian article on kernel anti-cheat trends and BattlEye-style driver analysis. |
| 769 | <https://habr.com/ru/amp/publications/1106750/> | `byovd-kernel` | `ru` | `medium` | Habr article on an Nvidia driver writeup relevant to EAC-adjacent kernel techniques. |
| 770 | <https://habr.com/ru/users/TrueBers/comments/?mobile=no> | `hypervisor-bypass` | `ru` | `medium` | Habr user TrueBers' comment history discussing hypervisor-layer cheats/AC, PatchGuard bypass, and DMA rigs. |
| 771 | <https://hackmag.com/stuff/deceiving-blizzard-warden> | `generic-anticheat` | `en` | `medium` | HackMag walkthrough locating Blizzard Warden scanner via VirtualAlloc logging and bypassing by hook/patch. |
| 772 | <https://hackvshack.net/threads/agentic-offsets-dumper-for-game-fortnite-dma-poor-dma-reading-remote-offset-dumper.14460/> | `offset-dumper` | `en` | `high` | HackVsHack thread on an agentic remote offsets dumper for Fortnite via DMA. |
| 773 | <https://hackvshack.net/threads/fortnite-free-dma-external-cheat-aimbot-makcu-wallhack-esp-for-players-bots-and-loot.14456/> | `fortnite-direct` | `en` | `high` | HackVsHack thread sharing a free Fortnite DMA external cheat with aimbot/ESP and makcu support. |
| 774 | <https://hackyboiz.github.io/2021/04/21/l0ch/exploiting-driver/> | `byovd-kernel` | `ko` | `medium` | Hackyboiz Korean translation of Exploiting System Mechanic Driver Part 1 covering WDM driver basics, IRP_MJ_DEVICE_CONTROL, and IOCTL fuzzing. |
| 775 | <https://hackyboiz.github.io/2021/04/28/l0ch/exploiting-driver-part2/> | `byovd-kernel` | `ko` | `medium` | Hackyboiz Korean translation of Exploiting System Mechanic Driver Part 2 covering root cause and LPE exploit with kASLR bypass via NtQuerySystemInformation. |
| 776 | <https://hackyboiz.github.io/2021/05/28/l0ch/2021-05-28/> | `kernel-driver-dev` | `ko` | `low` | Hackyboiz Korean post likely covering Windows driver/kernel exploitation topic from May 2021. |
| 777 | <https://hackyboiz.github.io/2021/05/30/l0ch/windows-driver/> | `kernel-driver-dev` | `ko` | `medium` | Hackyboiz Windows Driver Part 1 covering WinDbg kernel debugging setup in Korean. |
| 778 | <https://hackyboiz.github.io/2021/07/14/l0ch/windows-driver-part2/> | `byovd-kernel` | `ko` | `medium` | Hackyboiz Windows Driver Part 2 on CVE-2020-12928 AMD Ryzen Master third-party driver exploitation including kernel architecture and IOCTL comms. |
| 779 | <https://hackyboiz.github.io/2024/09/01/pwndorei/hyperv-1dayclass_CVE-2024-38080/> | `hypervisor-bypass` | `ko` | `low` | Korean Hyper-V 1-day analysis of CVE-2024-38080 via patch diff on Vid!VidExoBrokerIoctlReceive overflow. |
| 780 | <https://hackyboiz.github.io/2024/11/03/j0ker/2024-11-03/> | `byovd-kernel` | `ko` | `medium` | Hackyboiz one-liner post on AMD atdcm64a.sys arbitrary pointer dereference LPE via MSR/kernel-driver register access. |
| 781 | <https://hackyboiz.github.io/2024/12/08/l0ch/bypassing-kernel-mitigation-part1/ko/> | `windows-internals` | `ko` | `medium` | Korean hackyboiz blog post overviewing Windows kernel mitigation bypasses (kCFG, PreviousMode, SeDebugPrivilege, IoRing). |
| 782 | <https://hackyboiz.github.io/2025/08/15/banda/Minifilter-Driver/en/> | `windows-internals` | `en` | `medium` | Hackyboiz research blog walking through Windows minifilter driver Flt APIs and CVE-2024-30085 WNF kernel pointer leak. |
| 783 | <https://hackyboiz.github.io/2025/11/29/gongjae/Windows_ALPC/KR/> | `windows-internals` | `ko` | `medium` | Hackyboiz 2025 Korean writeup on Windows ALPC (Advanced Local Procedure Call) internals. |
| 784 | <https://hackyboiz.github.io/2025/12/28/banda/WHS3-bughunting/en/> | `kernel-driver-dev` | `en` | `medium` | Hackyboiz Windows LPE bug hunting part 1 covering kernel driver attack surface audit with IDA. |
| 785 | <https://hackyboiz.github.io/2025/12/28/banda/WHS3-bughunting/ko/> | `kernel-driver-dev` | `ko` | `medium` | Korean hackyboiz Windows LPE bughunting Part 1 on kernel driver attack-surface audit methodology. |
| 786 | <https://hackyboiz.github.io/2026/02/01/Libera/whs3-project-part3/En/> | `kernel-driver-dev` | `en` | `medium` | Hackyboiz Windows LPE bug hunting part 3 English writeup on WDM driver MSR read/write LPE. |
| 787 | <https://hackyboiz.github.io/2026/02/01/Libera/whs3-project-part3/Kr/> | `kernel-driver-dev` | `ko` | `medium` | Korean hackyboiz Windows LPE bughunting Part 3 covering WDM kernel driver MSR R/W primitive and arbitrary port I/O. |
| 788 | <https://hackyboiz.github.io/2026/06/23/Libera/wtf-windows-kernel-fuzzing-part1/En/> | `windows-internals` | `en` | `medium` | Hackyboiz WTF Windows kernel fuzzing part 1 English research post. |
| 789 | <https://hackyboiz.github.io/2026/06/23/Libera/wtf-windows-kernel-fuzzing-part1/Kr/> | `windows-internals` | `ko` | `medium` | Korean walkthrough of WTF snapshot fuzzer applied to afd.sys Windows kernel component. |
| 790 | <https://hackyboiz.github.io/2026/08/15/banda/Wipeload_step8/KR/> | `windows-internals` | `ko` | `medium` | Korean writeup chaining mskssrv.sys MDL abuse with CVE-2023-29360 for SYSTEM EoP. |
| 791 | <https://hackyboiz.github.io/2026/11/19/minzu/Windows_NonpagedPool_Exploit/EN/> | `windows-internals` | `en` | `medium` | Hackyboiz English writeup of HEVD nonpaged pool overflow exploit. |
| 792 | <https://hackyboiz.github.io/2026/11/19/minzu/Windows_NonpagedPool_Exploit/KR/> | `windows-internals` | `ko` | `medium` | Korean hackyboiz writeup on Win11 25H2 nonpaged pool overflow exploitation via HEVD using ExAllocatePool2/3 and segment heap. |
| 793 | <https://hardwareluxx.ru/news/software/spiele/61000-proryv-dlya-igr-pod-linux-epic-games-otkryla-dostup-k-fortnite-blagodarya-easy-anti-cheat-v2.html> | `fortnite-direct` | `ru` | `high` | Russian Hardwareluxx news article on Epic opening Fortnite to Linux via EAC v2. |
| 794 | <https://helldivers.wiki.gg/zh/wiki/Easy_Anti-Cheat_(EAC)_%E6%95%85%E9%9A%9C%E6%8E%92%E9%99%A4> | `eac-docs` | `zh-cn` | `low` | Helldivers 2 Chinese wiki page with end-user Easy Anti-Cheat troubleshooting instructions. |
| 795 | <https://hells-hack.com/cheat-tutorials-and-guides/12650-tutorial-kak-otkljuchit-antichit-eac-prostoj-sposob.html> | `eac-reverse` | `ru` | `high` | hells-hack.com Russian tutorial on disabling EAC via Settings.json trick. |
| 796 | <https://hera.gg/hwid-spoofer-fortnite-guide/> | `hwid-spoof` | `en` | `high` | Hera.gg guide on using HWID spoofers for Fortnite EAC bans. |
| 797 | <https://hera.gg/tr/fortnite-hile-satin-al/> | `fortnite-direct` | `tr` | `high` | Hera.gg Turkish vendor selling undetected Fortnite cheats with 3/7/30-day tiers. |
| 798 | <https://hilecim.com/> | `cheat-market` | `tr` | `medium` | Turkish cheat vendor Hilecim selling undetected aimbots for Fortnite/CS2/Rust/BO6. |
| 799 | <https://hilevadisi.com/> | `cheat-market` | `tr` | `medium` | Hilevadisi Turkish cheat store selling Fortnite/Valorant/Rust/CS2 plus HWID spoofer with crypto pay. |
| 800 | <https://hiyoko-sauna.hatenablog.com/entry/2024/03/24/043949> | `generic-anticheat` | `ja` | `low` | Hatena blog HackTheBox writeup on AV evasion for reverse shells on Windows. |
| 801 | <https://hrej.cz/article/arc-raiders-po-patchi-upaluje-cheatery-kteri-se-snazi-obelstit-hru> | `generic-anticheat` | `cs` | `low` | Czech hrej.cz article on ARC Raiders anti-cheat patch burning cheaters mid-match. |
| 802 | <https://hrej.cz/article/cheateri-ve-fortnite-celi-dozivotnimu-banu-a-zalobe-od-epic-games> | `fortnite-direct` | `cs` | `high` | Czech hrej.cz article on Epic's 2025 Fortnite lawsuit, lifetime bans and DDoS on streamers. |
| 803 | <https://hrej.cz/article/dice-chce-mit-pozitivni-hrace-cheatery-bude-nekompromisne-banovat> | `eac-reverse` | `cs` | `low` | Czech hrej.cz article on DICE/EA anti-cheat stance referencing EAC on Apex Legends. |
| 804 | <https://hrej.cz/article/epic-banuje-podvodniky-ve-fortnite> | `fortnite-direct` | `cs` | `medium` | Older Czech hrej.cz article on Epic coordinating Fortnite cheat bans. |
| 805 | <https://hrej.cz/article/fortnite-zdrazuje-za-stejne-penize-dostanete-mene-epic-chce-pomoct-zaplatit-ucty> | `misc-off-scope` | `cs` | `off-topic` | Czech hrej.cz Fortnite pricing article, tangential to anti-cheat. |
| 806 | <https://hrej.cz/article/konzolovi-hraci-call-of-duty-podvadeji-mnohem-mene> | `generic-anticheat` | `cs` | `low` | Czech hrej.cz article comparing Call of Duty console versus PC cheating stats. |
| 807 | <https://hrej.cz/article/pojd-hrat-fortnite-nestavi-se-tam> | `fortnite-direct` | `cs` | `low` | Czech hrej.cz Fortnite Chapter 1 nostalgia writeup. |
| 808 | <https://hrej.cz/news?tag=cheaty> | `news-generic` | `cs` | `low` | hrej.cz Czech news tag page aggregating all cheat-related articles. |
| 809 | <https://hub.docker.com/r/jose23244/fortnite> | `fortnite-direct` | `en` | `low` | Docker Hub image labelled Fortnite - scammy loader-style listing. |
| 810 | <https://hwid.com.tr/urun/hwid-spoofer/> | `hwid-spoof` | `tr` | `medium` | hwid.com.tr product page selling HWID spoofer that virtualizes hardware identifiers for 1099-1999 TL. |
| 811 | <https://hwidspoofer.com.tr/> | `hwid-spoof` | `tr` | `medium` | Turkish HWID spoofer vendor for Valorant/Apex/Fortnite. |
| 812 | <https://hysenlabs.com/projects/encryqed-dumper-7> | `sdk-generator` | `en` | `high` | Overview writeup of Encryqed/Dumper-7, the de facto UE4/UE5 SDK generator. |
| 813 | <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/r/EscapefromTarkov/comments/rk2tg7/are_the_servers_on_fire_currently/> | `misc-off-scope` | `en` | `off-topic` | Onion Reddit mirror of r/EscapefromTarkov server-status complaint thread. |
| 814 | <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/r/GamingLeaksAndRumours/comments/q88iar/the_kernel_driver_for_warzones_new_anticheat/> | `generic-anticheat` | `en` | `medium` | Tor2web/libreddit onion mirror of r/GamingLeaksAndRumours thread about Warzone Ricochet kernel driver leak. |
| 815 | <https://ibarajztopxnuhabfu7fg6gbudynxofbnmvis3ltj6lfx47b6fhrd5qd.onion.ly/u/Changeling_Wil> | `tor-navigation` | `en` | `off-topic` | Onion-mirror Reddit user overview page for Changeling_Wil. |
| 816 | <https://ivsofte.biz/en/blog/dma-guide/> | `dma-hardware` | `en` | `medium` | Ivsofte vendor blog guide to DMA cheats. |
| 817 | <https://ivsofte.biz/en/blog/fortnite-cheats-guide/> | `fortnite-direct` | `en` | `high` | Ivsofte vendor blog guide to Fortnite cheats. |
| 818 | <https://ivsofte.biz/en/games/spoofer/> | `hwid-spoof` | `en` | `high` | ivsofte HWID spoofer vendor listing Fortnite among supported EAC/BE games. |
| 819 | <https://jordanwhittle.com/posts/exploiting-warden/> | `generic-anticheat` | `en` | `medium` | Jordan Whittle blog on locating Warden scanner by signature f3 a4 5f 5e c3 and bypassing via result manipulation. |
| 820 | <https://jp.trustpilot.com/review/chestercheats.com> | `cheat-market` | `ja` | `medium` | Japanese Trustpilot review page for cheat vendor chestercheats.com. |
| 821 | <https://junyi.tryoe.com/siteinfo/297294> | `meta-tool-reference` | `zh-cn` | `off-topic` | Junyi directory site info page for bbs.ijingyi.com. |
| 822 | <https://kaiyuanbang.cn/zh-cn/repo/fencehelmsmandock-fortnite-external-2026.html> | `fortnite-direct` | `zh-cn` | `high` | Kaiyuanbang CN GitHub star tracker page for a 2026 Fortnite external cheat repo. |
| 823 | <https://kb.cert.org/vuls/id/616257> | `byovd-kernel` | `en` | `low` | CERT/CC vulnerability note (VU#616257) likely covering a signed-driver or UEFI shim issue related to BYOVD/Secure Boot. |
| 824 | <https://kknights.com/posts/7045-bazzite-vypustila-srochnoe-obnovlenie-dlia-podderzhki-easy-anti-cheat-v2-i-beta-versii-fortnite-na-linux> | `fortnite-direct` | `ru` | `high` | kknights.com Russian article on Bazzite Linux distro update enabling EAC v2 and Fortnite beta. |
| 825 | <https://kod.ru/fortnite-linux-eac-beta> | `fortnite-direct` | `ru` | `high` | Russian news article covering Fortnite Linux beta via EasyAntiCheat v2. |
| 826 | <https://kod.ru/problemy-s-faceit> | `faceit-ac` | `ru` | `medium` | Russian kod.ru article on FACEIT anti-cheat issues and matchmaking problems. |
| 827 | <https://kod.ru/steamos-na-pc-vmesto-windows> | `generic-anticheat` | `ru` | `low` | Kod.ru article on running SteamOS on PC instead of Windows with anti-cheat compatibility notes. |
| 828 | <https://kod.ru/v-rossii-vvedut-shtrafy-za-chiterstvo> | `legal-case` | `ru` | `low` | Russian news article on proposed fines for cheating in esports in Russia. |
| 829 | <https://kod.ru/windows-pc-na-arm-perehod-nvidia-microsoft> | `generic-anticheat` | `ru` | `low` | Russian article on Windows-on-ARM transition and kernel anti-cheat emulator blocking. |
| 830 | <https://krebsonsecurity.com/2024/03/incognito-darknet-market-mass-extorts-buyers-sellers/> | `news-generic` | `en` | `off-topic` | KrebsOnSecurity March 2024 article on Incognito darknet market mass-extorting its users. |
| 831 | <https://krebsonsecurity.com/tag/incognito-market/> | `news-generic` | `en` | `off-topic` | KrebsOnSecurity tag page aggregating coverage of Incognito darknet market. |
| 832 | <https://learn.microsoft.com/en-us/answers/questions/3765545/bsod-kmode-exception-not-handled-easy-anti-sys> | `eac-reverse` | `en` | `low` | Microsoft Q&A thread about KMODE_EXCEPTION_NOT_HANDLED BSOD caused by EasyAntiCheat driver. |
| 833 | <https://learn.microsoft.com/en-us/answers/questions/3830354/page-fault-in-nonpaged-area-bsod-easyanticheat-sys> | `eac-reverse` | `en` | `low` | Microsoft Q&A thread troubleshooting a page-fault-in-nonpaged-area BSOD caused by EasyAntiCheat.sys. |
| 834 | <https://learn.microsoft.com/en-us/answers/questions/4004965/help-me-read-minidump-file-**easyanticheat-crashin> | `eac-reverse` | `en` | `low` | Microsoft Q&A minidump analysis thread for EasyAntiCheat crashes. |
| 835 | <https://learn.microsoft.com/en-us/answers/questions/4089302/consistant-bsod-invovling-easyanticheat-sys-need-h> | `eac-reverse` | `en` | `low` | Microsoft Q&A thread about consistent BSODs involving EasyAntiCheat.sys driver. |
| 836 | <https://learn.microsoft.com/en-us/answers/questions/4092994/allow-exception-for-windows-11-kernel-mode-hardwar> | `eac-reverse` | `en` | `high` | Microsoft Q&A on Win11 kernel-mode hardware-enforced stack protection incompatibility with EasyAntiCheat driver. |
| 837 | <https://learn.microsoft.com/ja-jp/answers/questions/3991069/easy-anti-cheat> | `eac-reverse` | `ja` | `medium` | Microsoft Q&A Win11 ARM EAC driver incompatibility breaking Apex/Fortnite launch. |
| 838 | <https://learn.secbyte.org/tools/ahmia> | `onion-search` | `en` | `adjacent` | SecByte cheat sheet documenting Ahmia onion search usage with curl examples. |
| 839 | <https://learn.secbyte.org/tools/onionsearch> | `onion-search` | `en` | `adjacent` | SecByte install/usage cheat sheet for the OnionSearch scraper tool. |
| 840 | <https://link.chinaz.com/bbs.ijingyi.com> | `meta-tool-reference` | `zh-cn` | `off-topic` | ChinaZ friend-link query result for bbs.ijingyi.com. |
| 841 | <https://linuxstans.com/fortnite-linux-beta/> | `fortnite-direct` | `en` | `high` | LinuxStans how-to blog on Fortnite Linux beta and Steam Deck lockout. |
| 842 | <https://list-name.ru/it/easyanticheat.html> | `eac-reverse` | `ru` | `medium` | Russian blog article explaining EasyAntiCheat with driver signature troubleshooting workarounds. |
| 843 | <https://lolz.live/> | `cheat-market` | `ru` | `medium` | Lolz.live (Lolzteam) Russian social engineering forum root index. |
| 844 | <https://lolz.live/forums/1000/> | `fortnite-direct` | `ru` | `high` | Lolz.live Russian Fortnite subforum with Nov 2026 posts including a teleport cheat question. |
| 845 | <https://lolz.live/forums/1036/> | `cheat-market` | `ru` | `medium` | Lolz.live EFT: Arena subforum discussion/cheats category page. |
| 846 | <https://lolz.live/forums/790> | `cheat-market` | `ru` | `medium` | Lolz.live Freebies subforum index with Fortnite cheats and guides categories. |
| 847 | <https://lolz.live/forums/9/> | `cheat-market` | `ru` | `medium` | Lolz.live main social-engineering forum index containing Fortnite cheats/guides subsections. |
| 848 | <https://lolz.live/forums/test-forum/> | `cheat-market` | `ru` | `low` | Lolz.live test/category mirror listing Cheats Fortnite plus PUBG/CS2/Valorant/Overwatch/Dota2. |
| 849 | <https://lolz.live/threads/7645778/> | `aimbot-esp` | `ru` | `high` | Lolz.live thread on Sunone_aimbot_cpp AI/CV aimbot trained on 50k+ images across Fortnite, CS2, Warface and more. |
| 850 | <https://lunarcheats.gg/dma-cheats> | `dma-hardware` | `en` | `high` | Lunarcheats category page listing DMA cheat products. |
| 851 | <https://lunarcheats.gg/store/fortnite-dma-cheat> | `fortnite-direct` | `en` | `high` | Lunarcheats store page selling a Fortnite DMA cheat product. |
| 852 | <https://lunarcheats.gg/store/hwid-spoofers/permanent-spoofer> | `hwid-spoof` | `en` | `medium` | LunarCheats permanent HWID unban spoofer product page. |
| 853 | <https://m.boannews.com/html/detail.html?idx=49514> | `fortnite-direct` | `ko` | `high` | Boannews Korean security news article reporting on Fortnite cheat malware. |
| 854 | <https://m.boannews.com/html/detail.html?idx=70999> | `fortnite-direct` | `ko` | `high` | Boannews Korean security news article on Fortnite cheat malware incidents. |
| 855 | <https://m.dcinside.com/board/dbd/2372817> | `generic-anticheat` | `ko` | `low` | DCInside Dead by Daylight gallery mobile thread about cheaters and anti-cheat patterns. |
| 856 | <https://m.dcinside.com/board/fortniteroyale/52966> | `fortnite-direct` | `ko` | `high` | DCInside Fortnite Royale gallery mobile thread discussing Fortnite hackers and EAC. |
| 857 | <https://m.ruliweb.com/community/board/300143/read/71531790> | `generic-anticheat` | `ko` | `medium` | Ruliweb Korean forum thread about the anti-cheat vs cheat arms race covering kernel and DMA cheats. |
| 858 | <https://madchad.net/product/blurred-fortnite-dma/> | `fortnite-direct` | `en` | `high` | Madchad store product page for the Blurred Fortnite DMA cheat. |
| 859 | <https://mailman.anu.edu.au/pipermail/link/2010-December/023072.html> | `misc-off-scope` | `en` | `off-topic` | ANU LINK mailing-list archive post about Spamhaus Wikileaks mirror malware warning; noise. |
| 860 | <https://mattiwatti.github.io/> | `windows-internals` | `en` | `medium` | Mattiwatti's blog with writeups on PatchGuard internals and Windows kernel self-protection. |
| 861 | <https://medaka.2ch.net/gameurawaza/subback.html> | `cheat-dev-general` | `ja` | `low` | 2ch cheats/mods board index listing PUBG/PS4/Monster Strike/Pokemon GO/vitacheat threads. |
| 862 | <https://medaka.5ch.net/test/read.cgi/mmosaloon/1461661545/94-n> | `cheat-dev-general` | `ja` | `medium` | 5ch beginner-cheat thread part2 early posts comparing Cheat Engine vs Usamimi for decimal values. |
| 863 | <https://medaka.5ch.net/test/read.cgi/mmosaloon/1616183842/l50> | `generic-anticheat` | `ja` | `medium` | 5ch beginner-cheat thread part3 covering EAC memory reads, DMA, signed-driver paid methods. |
| 864 | <https://memn0ps.github.io/> | `hypervisor-bypass` | `en` | `medium` | memN0ps blog with writeups accompanying hypervisor-rs and illusion-rs Rust VT-x projects. |
| 865 | <https://memoryhackers.org/konular/hwid-spoofer-nasil-kullanilir.293634/> | `hwid-spoof` | `tr` | `medium` | MemoryHackers thread where users report HWID spoofer failures on Valorant/Fortnite. |
| 866 | <https://memoryhackers.org/tags/fortnite-hile/> | `fortnite-direct` | `tr` | `high` | MemoryHackers fortnite-hile tag archive featuring Sapphire Fortnite aimbot discussions. |
| 867 | <https://mezha.net/es/news/mezha-31c068734c1bb25dfe60c985_fortnite-ya-se-puede-jugar-en> | `fortnite-direct` | `es` | `high` | Spanish Mezha news that Fortnite is now playable on Linux. |
| 868 | <https://mobile.sites.google.com/view/aimbot-hack/home/Fortnite-Hacks> | `fortnite-direct` | `en` | `low` | Google Sites landing page pushing Fortnite aimbot/wallhack/ESP - malware-bait tier. |
| 869 | <https://momo5502.com/> | `generic-anticheat` | `en` | `medium` | Maurice Heumann personal landing page and blog index for AC reversing research. |
| 870 | <https://momo5502.com/blog/> | `generic-anticheat` | `en` | `medium` | momo5502 blog with deep-dive posts on EAC, BattlEye, and DRM anti-cheat reverse engineering. |
| 871 | <https://momo5502.com/posts/2022-05-02-detecting-hypervisor-assisted-hooking/> | `hypervisor-bypass` | `en` | `medium` | momo5502 writeup on detecting split-TLB hypervisor-assisted hooks. |
| 872 | <https://momo5502.com/posts/2022-11-17-reverse-engineering-integrity-checks-in-black-ops-3/> | `game-reversing-general` | `en` | `medium` | momo5502 writeup reverse engineering integrity checks in Call of Duty Black Ops 3. |
| 873 | <https://momo5502.com/posts/2024-10-04-the-art-of-windows-user-space-emulation/> | `game-reversing-general` | `en` | `medium` | momo5502 Navaja Negra 2024 talk on Windows user-space emulator for DRM/anti-cheat analysis. |
| 874 | <https://momo5502.com/posts/2026-08-22-mw2-decompilation-audit/> | `game-reversing-general` | `en` | `medium` | momo5502 blog post auditing AI-agent-generated decompilation of Modern Warfare 2. |
| 875 | <https://momo5502.com/posts/2026-10-09-game-decompilation/> | `game-reversing-general` | `en` | `medium` | momo5502 blog post on AI-agent assisted game decompilation project. |
| 876 | <https://monero.town/post/411626> | `tor-navigation` | `en` | `off-topic` | Monero.town Lemmy post referencing a real-world onion sites list. |
| 877 | <https://murdebrique.com/2018/04/26/windows-local-kernel-mode-debugging-aka-how-to-build-a-cheat-software/> | `battleye-reverse` | `en` | `medium` | 2018 blog walkthrough of Windows local kernel-mode debugging as cheat-building for BattlEye. |
| 878 | <https://newreleases.io/project/github/bbfox0703/UE5CEDumper/release/v959> | `sdk-generator` | `en` | `high` | Release tracker mirror for UE5CEDumper v959 build. |
| 879 | <https://news.17173.com/content/03082023/181538830.shtml> | `generic-anticheat` | `zh-cn` | `medium` | 17173 Chinese gaming news article covering anti-cheat / cheat-scene topic (likely EFT dev diary on TPM 2.0 or Delta Force DMA bust). |
| 880 | <https://news.17173.com/content/03132026/104127100.shtml> | `generic-anticheat` | `zh-cn` | `low` | 17173 news piece on BF2042 EAC instant permanent cross-platform bans policy. |
| 881 | <https://news.17173.com/content/03252025/064135412.shtml> | `eac-reverse` | `zh-cn` | `medium` | 17173 news article on Ace Combat 7/8 campaign EAC bypass via batch file and SteamAppId trick. |
| 882 | <https://news.17173.com/content/04102026/070812549.shtml> | `generic-anticheat` | `zh-cn` | `medium` | 17173 news on Escape from Tarkov BSG dev diary covering account theft and TPM 2.0 requirement. |
| 883 | <https://news.17173.com/content/04142025/143821021.shtml> | `dma-hardware` | `zh-cn` | `medium` | 17173 news explainer on Delta Force PCIe dual-PC DMA cheat ring bust. |
| 884 | <https://news.17173.com/content/05302026/181010682.shtml> | `ace-tencent-reverse` | `zh-cn` | `medium` | 17173 news on Delta Force cheaters injecting into ACE-whitelisted Tencent PC Manager process. |
| 885 | <https://news.17173.com/content/05312026/000613514.shtml> | `generic-anticheat` | `zh-cn` | `medium` | 17173 Chinese news piece covering Delta Force / CrossFire / R6 anti-cheat update news (CF ACE pre-launch mode or QQ Music cheat disguise). |
| 886 | <https://news.17173.com/content/07312025/130301959.shtml> | `ace-tencent-reverse` | `zh-cn` | `medium` | 17173 news on Tencent Delta Force CPU virtualization anti-cheat going live on AMD, 866k DMA bans. |
| 887 | <https://news.17173.com/content/08132025/093308389.shtml> | `ace-tencent-reverse` | `zh-cn` | `medium` | 17173 news on Delta Force cracking down on ini-file visual-advantage edits with up to 10-year bans. |
| 888 | <https://news.17173.com/content/09282024/010003848.shtml> | `ace-tencent-reverse` | `zh-cn` | `medium` | 17173 Chinese news article about Delta Force cheats abusing ACE-whitelisted Tencent PC Manager for injection. |
| 889 | <https://news.17173.com/content/10042021/154415723.shtml> | `eac-reverse` | `zh-cn` | `medium` | 17173 news on Korean Sudden Attack Season 2 2025 EAC anti-cheat system launch. |
| 890 | <https://news.17173.com/content/10062026/200613204.shtml> | `eac-reverse` | `zh-cn` | `medium` | 17173 news article on Elden Ring EAC disable method via steam_appid.txt offline mode. |
| 891 | <https://news.17173.com/content/10312025/030850672.shtml> | `eac-reverse` | `zh-cn` | `medium` | 17173 news article on Nakwon Last Paradise EAC launcher troubleshooting FAQ. |
| 892 | <https://news.17173.com/content/11122025/205135941.shtml> | `cheat-market` | `zh-cn` | `low` | 17173 news on Inazuma Eleven trainer promo marketed as bypassing anti-cheat. |
| 893 | <https://news.17173.com/content/11242026/153403392.shtml> | `generic-anticheat` | `zh-cn` | `medium` | 17173 news article on CachyOS November 2026 update adding dedicated EAC v2 Linux kernel support. |
| 894 | <https://news.17173.com/content/12032026/133116746.shtml> | `fortnite-direct` | `zh-cn` | `high` | 17173 news piece on Epic announcing Fortnite Linux support with EAC v2 tested on Fedora/Ubuntu/Bazzite/CachyOS. |
| 895 | <https://news.17173.com/z/aedfh/content/02252022/145907935.shtml> | `generic-anticheat` | `zh-cn` | `low` | 17173 news article about EA dropping Apex Legends Linux support citing anti-cheat difficulties. |
| 896 | <https://news.17173.com/z/bf2042/content/11112021/202745544.shtml> | `generic-anticheat` | `zh-cn` | `low` | 17173 BF2042 zone news on DICE's active-play anti-cheat announcement citing Apex/Squadrons. |
| 897 | <https://news.denfaminicogamer.jp/news/200907i> | `eac-reverse` | `ja` | `high` | 4Gamer/Denfami news: EAC becomes free for devs via EOS after Kamu acquisition background. |
| 898 | <https://news.denfaminicogamer.jp/news/210318k> | `generic-anticheat` | `ja` | `low` | Denfaminicogamer news on an anonymous hacker's anti-cheater AI bot killing cheaters in-game. |
| 899 | <https://news.denfaminicogamer.jp/news/261112k> | `generic-anticheat` | `ja` | `medium` | Denfaminicogamer news on CoD Warzone +30k cheater ban wave (~100k total 2021). |
| 900 | <https://news.denfaminicogamer.jp/tag/%E3%83%81%E3%83%BC%E3%82%BF%E3%83%BC> | `generic-anticheat` | `ja` | `low` | Denfaminicogamer news tag index listing articles about cheaters. |
| 901 | <https://news.hada.io/topic?id=25396> | `generic-anticheat` | `ko` | `low` | Korean GeekNews thread on the Rainbow Six Siege hack incident and kernel anti-cheat vs Linux debate. |
| 902 | <https://news.ycombinator.com/item?id=21989459> | `battleye-reverse` | `en` | `medium` | Hacker News discussion thread on BattlEye's BEDaisy.sys preemptive kernel component. |
| 903 | <https://nexustools.net/tool.html?id=fortnite-cheat> | `cheat-market` | `en` | `high` | NexusTools paid Fortnite cheat listing claiming kernel bypass and HWID spoofer. |
| 904 | <https://nitter.dark.fail/DarkDotFail/media> | `tor-navigation` | `en` | `off-topic` | Nitter mirror of DarkDotFail Twitter account's media tab, darknet market navigation. |
| 905 | <https://nitter.dark.fail/DarkDotFail/status/1299443832228995073> | `tor-navigation` | `en` | `off-topic` | Nitter mirror of a 2020 DarkDotFail tweet about notable darknet markets tour. |
| 906 | <https://niu.sspai.com/post/70132> | `generic-anticheat` | `zh-cn` | `medium` | Sspai news post on EA dropping Apex Linux support and Riot commenting on Linux kernel cheat freedom. |
| 907 | <https://niu.sspai.com/post/76849> | `generic-anticheat` | `zh-cn` | `medium` | Sspai weekly gaming column covering COD's RICOCHET kernel driver and server-side ML anti-cheat. |
| 908 | <https://note.com/lush_clover5338/n/n138d3eface21> | `eac-reverse` | `ja` | `medium` | note.com blog on Win11 24H2 incompatible-driver issue with EasyAntiCheat.exe for Fortnite. |
| 909 | <https://note.com/space201/n/n7366a26ca40c> | `fortnite-direct` | `ja` | `medium` | Note.com post on Fortnite PC launch/network-error troubleshooting around EAC error codes. |
| 910 | <https://notebookcheck-ru.com/V-Fortnite-teper-mozhno-igrat-na-Linux-v-beta-versii-no-ne-na-Steam-Deck.1466174.0.html> | `fortnite-direct` | `ru` | `high` | Notebookcheck Russian article on Fortnite Linux beta via EAC v2, excluding Steam Deck. |
| 911 | <https://notebookcheck.org/Ya-se-puede-jugar-a-Fortnite-en-Linux-en-fase-beta-pero-no-en-la-Steam-Deck.1465760.0.html> | `fortnite-direct` | `es` | `high` | Spanish Notebookcheck article on Fortnite Linux beta excluding Steam Deck. |
| 912 | <https://nsaneforums.com/news/file-sharing-news/aimjunkies-returns-fire-in-destiny-2-copyright-lawsuit-%E2%80%98cheating-isn%E2%80%99t-against-the-law%E2%80%99-r3845/> | `legal-case` | `en` | `low` | nsane Forums mirror of TorrentFreak coverage with discussion of AimJunkies' 'cheating isn't against the law' defense. |
| 913 | <https://ol.gamersky.com/news/202504/1911654.shtml> | `dma-hardware` | `zh-cn` | `medium` | Gamersky news on China's first Delta Force DMA cheat ring bust, 12 arrested, 4M+ yuan case. |
| 914 | <https://onion.live/site/bizzle> | `tor-navigation` | `en` | `low` | onion.live directory listing for Bizzle hacking/carding/fraud forum with PGP-signed mirror. |
| 915 | <https://onion.live/site/breaking-bad-forum> | `tor-navigation` | `en` | `off-topic` | onion.live directory listing for Breaking Bad synthesis/chemist forum with PGP-signed mirrors. |
| 916 | <https://onion.live/site/exploit-in-forum> | `tor-navigation` | `en` | `low` | onion.live directory listing for Russian Exploit.in exploit/vuln forum. |
| 917 | <https://onionlinkhub.com/links/exploitin/> | `tor-navigation` | `en` | `low` | Onionlinkhub directory entry for Exploit.in verified onion address. |
| 918 | <https://onlineservices.epicgames.com/news/introducing-easy-anti-cheat-linux-v2> | `eac-docs` | `en` | `high` | Epic Online Services announcement introducing Easy Anti-Cheat Linux v2. |
| 919 | <https://open.spotify.com/episode/6jWIegdZn5A6Fn7aRu3OSZ> | `hwid-spoof` | `tr` | `low` | Turkish Spotify podcast episode explaining HWID bans and spoofers in 2026. |
| 920 | <https://opmcro.com/> | `hwid-spoof` | `ko` | `medium` | Korean OPMCRO vendor homepage selling HWID spoofers, PUBG no-recoil macros, and hardban removal for Vanguard/EAC/BattlEye. |
| 921 | <https://opmcro.com/spoofer/> | `hwid-spoof` | `ko` | `high` | Korean OPMCRO product page for kernel-level HWID spoofer covering EAC Fortnite/Apex/CoD/Rust hardbans. |
| 922 | <https://opmcro.com/valorant-hardban/> | `hwid-spoof` | `ko` | `medium` | Korean OPMCRO product page for Valorant VAN 5/VAL 152 Vanguard hardware-ban spoofer at 20,000 KRW. |
| 923 | <https://otvet.mail.ru/question/269708678> | `battleye-reverse` | `ru` | `medium` | Mail.ru Q&A asking how to bypass BattlEye referencing kernel-level approaches and paid subscriptions. |
| 924 | <https://overlayhack.com/eac-eaac-anti-cheat-bypass> | `cheat-seller` | `en` | `high` | Overlayhack vendor page describing EAC/EAAC/Javelin bypass via manual-map driver and hidden system thread. |
| 925 | <https://ownhacks.com/hwid-spoofer/permanent-spoofer> | `hwid-spoof` | `en` | `medium` | OwnHacks permanent HWID spoofer product page priced around $22. |
| 926 | <https://pantip.com/topic/36137881> | `eac-reverse` | `th` | `medium` | Thai Pantip thread on Apex Legends EAC infinite loading. |
| 927 | <https://pantip.com/topic/37302560> | `eac-reverse` | `th` | `medium` | Thai Pantip thread about accidentally deleting EasyAntiCheat and reinstalling Fortnite. |
| 928 | <https://pantip.com/topic/38540256/desktop> | `eac-reverse` | `th` | `medium` | Thai Pantip thread on EAC 'untrusted system file' error for igdumdim32.dll/SafeIPS64.dll. |
| 929 | <https://pantip.com/topic/38722145/desktop> | `eac-reverse` | `th` | `medium` | Thai Pantip thread on EAC stuck at waiting-game stage. |
| 930 | <https://pantip.com/topic/39373155> | `eac-reverse` | `th` | `medium` | Thai Pantip thread on Apex Legends EAC failing with driver-signature-disabled error. |
| 931 | <https://pantip.com/topic/39712082> | `fortnite-direct` | `th` | `low` | Thai Pantip thread on using mouse/keyboard on PS4 Fortnite without PS Plus. |
| 932 | <https://pantip.com/topic/39965686> | `eac-reverse` | `th` | `medium` | Thai Pantip thread on EAC launcher not opening Dead by Daylight. |
| 933 | <https://pantip.com/topic/40605859> | `vac-anticheat` | `th` | `low` | Thai Pantip discussion comparing Steam VAC with Origin's anti-cheat. |
| 934 | <https://pantip.com/topic/41411448/desktop> | `fortnite-direct` | `th` | `low` | Thai Pantip thread on topping up Fortnite via Turkey region on PC. |
| 935 | <https://pantip.com/topic/41849185> | `eac-reverse` | `th` | `medium` | Thai Pantip Fortnite/EAC-related troubleshooting thread. |
| 936 | <https://pantip.com/topic/41876746> | `eac-reverse` | `th` | `medium` | Thai Pantip Fortnite/EAC-related troubleshooting thread. |
| 937 | <https://pc.watch.impress.co.jp/docs/news/2022940.html> | `legal-case` | `ja` | `high` | PC Watch 2025 news article on Epic suing Sincey Cheats for selling Fortnite wallhack/auto-aim tools since Jan 2023. |
| 938 | <https://peq42.com/blog/why-eac-v2-wont-fix-game-cheating/> | `eac-reverse` | `en` | `high` | Blog arguing EAC v2 won't eliminate cheating, with technical analysis. |
| 939 | <https://pikabu.ru/story/avtoryi_league_of_legends_poglumilis_nad_chiterami_5127478> | `cheat-detection-research` | `ru` | `low` | Pikabu story on Riot's anti-cheat team infiltrating cheater forums and mass banning LoL players. |
| 940 | <https://pikabu.ru/story/chityi_i_chitkodyi_istoriya_chitinga_8560457> | `cheat-dev-general` | `ru` | `low` | Pikabu longform on history of game cheating covering PunkBuster and VAC. |
| 941 | <https://pikabu.ru/story/obkhod_antichita_secure_boot_v_battlefield_6_primitiven__otklyuchenie_interneta_na_vremya_proverki_13058242> | `generic-anticheat` | `ru` | `medium` | Pikabu Aug 2025 writeup on BF6 Secure Boot anti-cheat bypass by disconnecting internet during check. |
| 942 | <https://pikabu.ru/story/pochemu_ne_banyat_chiterov_v_csgo_5720520> | `vac-anticheat` | `ru` | `medium` | Pikabu commentary on VAC evasion economics and private CS:GO cheats costing $150-500/month. |
| 943 | <https://pikabu.ru/story/razban_v_tarkove__escape_from_tarkov__tolko_chestnyim_igrokam_8431158> | `battleye-reverse` | `ru` | `medium` | Pikabu story on Escape from Tarkov BattlEye unban process and VPN/macro/radar pitfalls. |
| 944 | <https://pikabu.ru/story/riot_games_predlagaet_100000_za_vzlom_antichita_v_lol_i_valorant_12068096> | `vanguard-reverse` | `ru` | `medium` | Pikabu Nov 2024 article on Riot's $100K Vanguard bounty with DMA cheat undetectability commentary. |
| 945 | <https://pikabu.ru/tag/%D0%90%D0%BD%D1%82%D0%B8%D1%87%D0%B8%D1%82/hot> | `generic-anticheat` | `ru` | `low` | Pikabu Anti-cheat tag aggregated feed with Riot bounty and Roblox AC protest posts. |
| 946 | <https://pikabu.ru/tag/%D0%9E%D0%BD%D0%BB%D0%B0%D0%B9%D0%BD-%D0%B8%D0%B3%D1%80%D1%8B,%D0%A7%D0%B8%D1%82%D1%8B> | `cheat-dev-general` | `ru` | `low` | Pikabu Online-games + Cheats tag aggregating motherboard-level anti-cheat commentary. |
| 947 | <https://pikabu.ru/tag/%D0%A7%D0%B8%D1%82%D0%B5%D1%80,%D0%A7%D0%B8%D1%82%D1%8B> | `cheat-dev-general` | `ru` | `low` | Pikabu Cheater/Cheats tag stream on anti-cheat policy psychology. |
| 948 | <https://procheat.pro/chity-na-fortnite> | `fortnite-direct` | `ru` | `high` | ProCheat Fortnite cheats vendor catalog page listing private Fortnite cheats from 239 rub. |
| 949 | <https://procheat.pro/developer/arcane> | `cheat-seller` | `ru` | `medium` | ProCheat Arcane developer vendor page selling multi-game cheats including Fortnite. |
| 950 | <https://procheat.pro/developer/crooked-arms> | `cheat-seller` | `ru` | `medium` | ProCheat vendor page for Crooked Arms developer selling EFT/DayZ/CoD private cheats. |
| 951 | <https://procheat.pro/en> | `cheat-market` | `en` | `medium` | ProCheat EN storefront landing page selling private cheats for games. |
| 952 | <https://procheat.pro/en/fortnite-cheats/fortnite-covcheg-esp> | `fortnite-direct` | `en` | `high` | ProCheat product page for Fortnite Covcheg ESP wallhack cheat. |
| 953 | <https://procheat.pro/en/fortnite-cheats/fortnite-dma-cheat> | `fortnite-direct` | `en` | `high` | ProCheat vendor page for a Fortnite DMA cheat. |
| 954 | <https://procheat.pro/en/hwid-spoofer> | `hwid-spoof` | `en` | `medium` | ProCheat EN vendor catalog selling HWID spoofers to beat hardware bans. |
| 955 | <https://procheat.pro/en/rust-cheats/rust-spoofer-permanent> | `hwid-spoof` | `en` | `medium` | ProCheat Rust permanent HWID spoofer product page targeting EAC fingerprint reset. |
| 956 | <https://procheat.pro/product/spoofer-arena-brekout> | `hwid-spoof` | `ru` | `low` | ProCheat vendor product page for an Arena Breakout HWID spoofer. |
| 957 | <https://procheat.pro/slovar> | `cheat-dev-general` | `ru` | `low` | ProCheat glossary page defining cheat-scene terminology. |
| 958 | <https://proofcore.io/products/fortnite-cheat> | `fortnite-direct` | `en` | `high` | ProofCore storefront page selling a Fortnite cheat. |
| 959 | <https://pug.5ch.net/test/read.cgi/famicom/1636600646/> | `fortnite-direct` | `ja` | `high` | 5ch Fortnite streamer thread 62 discussing cheat accusations against Japanese streamers. |
| 960 | <https://pug.5ch.net/test/read.cgi/famicom/1639831104/> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite streamer thread 62 with cheat accusations. |
| 961 | <https://pug.5ch.net/test/read.cgi/famicom/1641785981/l50> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite streamer thread 63 discussing cheat accusations, ghosting, and weak Epic AC in Asia. |
| 962 | <https://pug.5ch.net/test/read.cgi/famicom/1652349727/> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite streamer thread covering a BAN wave period. |
| 963 | <https://pug.5ch.net/test/read.cgi/famicom/1678028594/> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite streamer thread 76 discussing May 2022 BAN wave aftermath. |
| 964 | <https://pug.5ch.net/test/read.cgi/famicom/1681738813> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite streamer thread 77 continuing cheat/streaming discussion. |
| 965 | <https://pug.5ch.net/test/read.cgi/famicom/1697614528> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite streamer thread 83 with ongoing cheat and streaming discussion. |
| 966 | <https://pug.5ch.net/test/read.cgi/famicom/1717519753> | `fortnite-direct` | `ja` | `high` | Japanese 5ch Fortnite competitive thread covering pro-player cheater histories and crossover bans from Siege/Apex/Valorant. |
| 967 | <https://pug.5ch.net/test/read.cgi/famicom/1739878197> | `fortnite-direct` | `ja` | `high` | 5ch Fortnite streamer thread (likely #76/77) on May 2022 BAN wave aftermath and cheat disputes. |
| 968 | <https://qiita.com/555hamano/items/15fcee8ef1cc49534cc1> | `hypervisor-bypass` | `ja` | `low` | Qiita hands-on Type-1 AArch64 raspvisor on RPi3 using ARMv8 VE. |
| 969 | <https://qiita.com/CRUD5th/items/89673a0663dbd1f83532> | `game-reversing-general` | `ja` | `low` | Qiita binary analysis blog covering Ghidra/IDA/radare2 static analysis and serial-check reversing. |
| 970 | <https://qiita.com/GeneLab_999/items/623a7b5ea0f3efa7bdb2> | `kernel-driver-dev` | `ja` | `off-topic` | Qiita post on kernel-mode NVIDIA driver differences between GeForce RTX and RTX PRO. |
| 971 | <https://qiita.com/Nekonecode/items/c3e796a38dd8f5fe3125> | `game-reversing-general` | `ja` | `medium` | Qiita Japanese technical article on game reversing or anti-cheat RE. |
| 972 | <https://qiita.com/Pctg-x8/items/52c7e018556ec5c867de> | `windows-internals` | `ja` | `off-topic` | Qiita article on launching a custom DRM/Vulkan game engine from tty without X11/Wayland. |
| 973 | <https://qiita.com/_lvyuu/items/fe5bd33a49c6e8d9ae2a> | `misc-off-scope` | `ja` | `low` | Qiita static-vs-dynamic module analysis primer. |
| 974 | <https://qiita.com/agtech_tomoito/items/1aea2b2d68516f828993> | `game-reversing-general` | `ja` | `low` | Qiita blog introducing reverse engineering via dnSpy .NET decompilation and MSIL metadata. |
| 975 | <https://qiita.com/agtech_tomoito/items/9aacc638704168c06baf> | `obfuscation-crypto` | `ja` | `low` | Qiita blog post on protecting .NET apps from reverse engineering via Dotfuscator obfuscation. |
| 976 | <https://qiita.com/agtech_tomoito/items/bccda9898b47fc2329a6> | `obfuscation-crypto` | `ja` | `low` | Qiita post on Android app decompile risks, SQLite data leakage and obfuscation. |
| 977 | <https://qiita.com/daisuke_yanase/items/42039d33968c26dbee4b> | `kernel-driver-dev` | `ja` | `off-topic` | Qiita post on patching an RTL8127 DKMS driver for kernel rebuild stability. |
| 978 | <https://qiita.com/gux2hi/items/939f898cf778ab01c539> | `edr-research` | `ja` | `low` | Qiita hands-on malware analysis walkthrough. |
| 979 | <https://qiita.com/iwatake2222/items/1fdd2e0faaaa868a2db2> | `kernel-driver-dev` | `ja` | `low` | Qiita tutorial on writing embedded Linux device drivers part 1 (build env, kernel module). |
| 980 | <https://qiita.com/iwatake2222/items/e92a950a2cf57d1a3ded> | `kernel-driver-dev` | `ja` | `low` | Qiita tutorial on writing embedded Linux device drivers part 9 (GPIO kernel module). |
| 981 | <https://qiita.com/kahirokunn/items/2f2a6ca9381d85a31fd4> | `misc-off-scope` | `ja` | `low` | Qiita post on SkillSpector static analysis + YARA + taint tracking gate for external Agent Skills. |
| 982 | <https://qiita.com/lalafell/items/444b0690141c067aa44c> | `game-reversing-general` | `ja` | `medium` | Qiita Japanese article covering reverse engineering techniques relevant to anti-cheat. |
| 983 | <https://qiita.com/ma7ma7pipipi/items/1dc9c224c40824f805bd> | `telemetry-analysis` | `ja` | `low` | Qiita post reversing X's internal API with TLS/HTTP2 fingerprinting detection notes. |
| 984 | <https://qiita.com/matarillo/items/ca1eecf8f9a3cd76f9ce> | `misc-off-scope` | `ja` | `low` | Qiita comparison of container tech vs Hyper-V/ESXi/Xen/KVM virtualization. |
| 985 | <https://qiita.com/matsud224/items/7ce824d62152054eec41> | `misc-off-scope` | `ja` | `low` | Qiita AES/GCM symmetric-crypto CTF attacks writeup. |
| 986 | <https://qiita.com/n0mura/items/b57800356eb6c59be7d9> | `misc-off-scope` | `ja` | `low` | Qiita CVE-MCP usage writeup on CVE-2026-31431 CopyFail Linux kernel LPE. |
| 987 | <https://qiita.com/ryuichi1208/items/4c250cbe1b4ce9626dc8> | `kernel-driver-dev` | `ja` | `low` | Qiita beginner device driver primer on insmod, .ko files, and modprobe. |
| 988 | <https://qiita.com/s_ryuuki/items/04e136cf08328a835654> | `generic-anticheat` | `ja` | `medium` | Qiita Unity mobile game security memo covering anti-cheat, CrackProof, il2cpp analysis and VAC notes. |
| 989 | <https://qiita.com/sanyamarseille/items/af147c1d9159922d7c5b> | `meta-tool-reference` | `ja` | `off-topic` | Qiita OSCP Windows pentest cheatsheet. |
| 990 | <https://qiita.com/sanyamarseille/items/c2816b70956884317096> | `meta-tool-reference` | `ja` | `off-topic` | Qiita Windows pentest cheatsheet listing reverse shells and tooling (not anti-cheat related). |
| 991 | <https://qiita.com/segfo/items/ab26049eb4cb2e382f86> | `game-reversing-general` | `ja` | `low` | Qiita Ghidra reversing walkthrough of EICAR x86 test payload. |
| 992 | <https://qiita.com/spumoni/items/4af99c6daaee02c5c885> | `windows-internals` | `ja` | `off-topic` | Qiita 2026 survey of custom-kernel OS development projects and Rust kernels. |
| 993 | <https://qiita.com/toyoshim/items/59c1af01919cb3494512> | `kernel-driver-dev` | `ja` | `off-topic` | Qiita writeup on using g_hid kernel module to make a Raspberry Pi act as a USB gamepad. |
| 994 | <https://qiita.com/zundamon_IT/items/9656c9ec035482a010bc> | `hypervisor-bypass` | `ja` | `low` | Qiita memo on Type-1/2 hypervisors (Xen, ESXi, Hyper-V, KVM). |
| 995 | <https://qna.habr.com/q/1410972> | `battleye-reverse` | `ru` | `medium` | Habr Q&A thread related to BattlEye changes and bypass techniques. |
| 996 | <https://qna.habr.com/q/376256> | `hwid-spoof` | `ru` | `medium` | Habr Q&A on .NET cheat HWID cracking by emulating license server via hosts/localhost. |
| 997 | <https://qna.habr.com/q/385659> | `disk-serial-spoof` | `ru` | `medium` | Habr Q&A about PD Downforce HDD serial spoofer for Warface/CrossFire on ccboot clubs. |
| 998 | <https://qna.habr.com/q/512765> | `hwid-spoof` | `ru` | `medium` | Habr Q&A on HWID ban bypass options including spoof, PC rename, Tor, and router tricks. |
| 999 | <https://qna.habr.com/q/623013> | `vac-anticheat` | `ru` | `medium` | Habr Q&A on bypassing VAC with VMProtect/Themida/Enigma protectors. |
| 1000 | <https://qna.habr.com/q/855227> | `windows-internals` | `ru` | `low` | Habr Q&A thread on accessing PC hardware directly bypassing the OS, pointing to ring0 drivers. |
| 1001 | <https://realitycheats.com/tags/spoofer/> | `hwid-spoof` | `tr` | `medium` | Turkish RealityCheats forum spoofer tag index covering HWID spoofers for Valorant/Vanguard/EAC/BattlEye. |
| 1002 | <https://revers.engineering/day-1-introduction-to-virtualization/> | `hypervisor-bypass` | `en` | `medium` | Daax's 7 Days to Virtualization day-1 post — foundational Intel VT-x hypervisor tutorial underlying cheat HVs. |
| 1003 | <https://ring-1.io/> | `cheat-dev-general` | `ru` | `medium` | Ring-1.io Russian/CIS anti-cheat reversing community portal front page. |
| 1004 | <https://ru.dll-files.com/easyanticheat_x64.dll.html> | `eac-reverse` | `ru` | `adjacent` | Russian dll-files.com mirror page for easyanticheat_x64.dll download. |
| 1005 | <https://rubyeex.dev/> | `generic-anticheat` | `en` | `high` | rubyeex personal blog covering Elytra UE5 cheat, WARDOGS, BE/EAC/VGK anti-cheat research. |
| 1006 | <https://s4dbrd.github.io/posts/how-kernel-anti-cheats-work/> | `battleye-reverse` | `en` | `medium` | Blog teardown of BEDaisy.sys, ObRegisterCallback usage, and test-signing restrictions in modern kernel anti-cheats. |
| 1007 | <https://safecontechnology.com/hwid-spoofer/> | `hwid-spoof` | `en` | `medium` | Safecon affiliate-style 2026 HWID spoofer download guide. |
| 1008 | <https://saltyshop.cc/products/fortnite> | `cheat-market` | `en` | `high` | Salty Shop reseller product page for Fecurity Fortnite cheat plus accounts. |
| 1009 | <https://saturnspoofer.com/anti-cheats/eac-hwid-spoofer> | `hwid-spoof` | `en` | `high` | SaturnSpoofer product page targeting Easy Anti-Cheat HWID bans. |
| 1010 | <https://saturnspoofer.com/blog/dma-cheats> | `dma-hardware` | `en` | `medium` | SaturnSpoofer blog article explaining DMA cheats. |
| 1011 | <https://saturnspoofer.com/blog/fortnite-hwid-spoofer> | `hwid-spoof` | `en` | `high` | SaturnSpoofer blog post on their Fortnite HWID spoofer. |
| 1012 | <https://saturnspoofer.com/blog/kernel-level-anti-cheat> | `generic-anticheat` | `en` | `medium` | SaturnSpoofer vendor blog explainer on kernel-level anti-cheat. |
| 1013 | <https://saturnspoofer.com/blog/what-is-battleye> | `battleye-reverse` | `en` | `medium` | SaturnSpoofer vendor blog explainer on what BattlEye is. |
| 1014 | <https://saturnspoofer.com/games/fortnite-spoofer> | `hwid-spoof` | `en` | `high` | SaturnSpoofer product page for Fortnite HWID spoofer. |
| 1015 | <https://search.bilibili.com/all?keyword=ce%E8%BF%87%E6%A3%80%E6%B5%8B> | `generic-anticheat` | `zh-cn` | `low` | Bilibili search results for 'CE bypassing detection' tutorials. |
| 1016 | <https://secret.club/> | `cheat-detection-research` | `en` | `high` | Secret.club researcher blog index covering anti-cheat and game reversing deep-dives. |
| 1017 | <https://secret.club/2019/02/10/battleye-anticheat.html> | `battleye-reverse` | `en` | `high` | secret.club 2019 BattlEye analysis covering BEService-BEClient named pipe and scanner internals. |
| 1018 | <https://secret.club/2020/01/12/battleye-hypervisor-detection.html> | `battleye-reverse` | `en` | `high` | secret.club writeup on how BattlEye detects hypervisors — required reading for HV-based bypass work. |
| 1019 | <https://secret.club/2020/04/08/eac_integrity_check_bypass.html> | `eac-reverse` | `en` | `high` | CVEAC-2020 secret.club writeup: patching EAC.sys integrity checks plus ObRegisterCallbacks pre-op PoC. |
| 1020 | <https://secret.club/2020/04/09/kernel_mode_anticheat.html> | `generic-anticheat` | `en` | `medium` | secret.club writeup on kernel-mode anticheat internals and bypass surfaces. |
| 1021 | <https://secret.club/2025/06/02/hypervisors-for-memory-introspection-and-reverse-engineering.html> | `hypervisor-bypass` | `en` | `high` | Secret.club post on using hypervisors for memory introspection and reverse engineering. |
| 1022 | <https://segmentfault.com/a/1190000016807449> | `generic-anticheat` | `zh-cn` | `medium` | SegmentFault news on Genshin mhyprot2.sys anti-cheat driver abused by ransomware to kill AV processes. |
| 1023 | <https://segmentfault.com/a/1190000041041159> | `kernel-driver-dev` | `zh-cn` | `medium` | SegmentFault Xiangyun Cup 2021 Windows R0 CTF writeup Rev_APC on kernel driver process callbacks and kernel APC. |
| 1024 | <https://segmentfault.com/a/1190000044257670> | `hypervisor-bypass` | `zh-cn` | `medium` | SegmentFault article on QEMU/KVM + Moonlight streaming/VM-based cheating bypass and anti-cheat countermeasures. |
| 1025 | <https://segmentfault.com/a/1190000046879430> | `generic-anticheat` | `zh-cn` | `low` | SegmentFault cyberspace-adversarial news digest surfacing anti-cheat and driver items. |
| 1026 | <https://sesamedisk.com/kernel-level-anti-cheat-how-it-works-risks/> | `generic-anticheat` | `en` | `low` | Explainer article on kernel-level anti-cheat mechanisms, driver exploits, and hardware cheat vectors. |
| 1027 | <https://shattered.io/at/anti-cheat-datenschutz-vanguard-eac-battleye-2026/> | `generic-anticheat` | `de` | `medium` | Austrian-German shattered.io blog comparing Vanguard/EAC/BattlEye kernel anti-cheats on privacy. |
| 1028 | <https://shattered.io/de/gfac-anti-cheat-cve-sicherheitsluecke-2026/> | `generic-anticheat` | `de` | `medium` | German shattered.io writeup on GFAC anti-cheat driver CVEs granting SYSTEM privileges. |
| 1029 | <https://shattered.io/de/vanguard-anti-cheat-2026/> | `vanguard-reverse` | `de` | `medium` | German shattered.io explainer on Riot Vanguard kernel anti-cheat in 2026. |
| 1030 | <https://shattered.io/de/vanguard-vs-ricochet-vs-javelin-anti-cheat-2026/> | `generic-anticheat` | `de` | `medium` | German shattered.io comparison of Vanguard, Ricochet, and Javelin anti-cheats. |
| 1031 | <https://shattered.io/eac-vs-battleye-vs-vanguard-tpm-2026/> | `generic-anticheat` | `en` | `medium` | Shattered.io 2026 analysis comparing TPM 2.0/Secure Boot/VBS requirements across EAC, BattlEye, and Vanguard. |
| 1032 | <https://shattered.io/for-honor-drops-linux-steam-deck-support-2026/> | `generic-anticheat` | `en` | `low` | Shattered.io post on For Honor dropping Steam Deck/Linux Proton support with Vanguard driver-audit notes. |
| 1033 | <https://shattered.io/pt/easy-anti-cheat-vs-battleye-vs-vanguard-vs-vac-2026/> | `generic-anticheat` | `pt-br` | `medium` | Portuguese shattered.io 4-way comparison of EAC, BattlEye, Vanguard, and VAC. |
| 1034 | <https://shufflingbytes.com/posts/ripping-off-professional-criminals-by-fermenting-onions-phishing-darknet-users-for-bitcoins/> | `tor-navigation` | `en` | `low` | Researcher writeup on phishing darknet users via vanity-onion squatting to steal Bitcoin. |
| 1035 | <https://socradar.io/blog/xss-is-forum-takedown-everything-to-know/> | `legal-case` | `en` | `off-topic` | SOCRadar blog briefing on the XSS.is takedown including clearnet backup xss.as. |
| 1036 | <https://sourceforge.net/projects/hardware-hwid-id-spoofer/> | `hwid-spoof` | `en` | `medium` | SourceForge project page for TraceX HWID spoofer targeting Valorant/Apex/Warzone/Fortnite with trace cleaner. |
| 1037 | <https://sploitus.com/exploit?id=KITPLOIT%3ATOOLS-GITHUB-LUCKSI-DARKUS> | `onion-search` | `en` | `adjacent` | Sploitus listing for Darkus, a PoC onion-website searcher tool with Ahmia blacklist check. |
| 1038 | <https://sportskeeda.com/esports/fortnite-players-cheat-online-multiplayer-game-26-822-000-searches-hacks> | `fortnite-direct` | `en` | `high` | Sportskeeda stat piece citing Surfshark data on 26.8M Fortnite cheat searches. |
| 1039 | <https://sspai.com/post/100675> | `cheat-detection-research` | `zh-cn` | `medium` | Sspai blog analyzing whether AI cheats can evade anti-cheat detection. |
| 1040 | <https://sspai.com/post/68071> | `generic-anticheat` | `zh-cn` | `low` | Sspai blog post covering Steam's mandatory disclosure of kernel-level anti-cheat software info fields. |
| 1041 | <https://sspai.com/post/93482> | `generic-anticheat` | `zh-cn` | `medium` | Sspai daily news post on Microsoft pushing AV and anti-cheat out of kernel with Riot's response. |
| 1042 | <https://sspai.com/post/93537> | `generic-anticheat` | `zh-cn` | `medium` | Sspai daily news on Steam adding mandatory disclosure of kernel-level anti-cheat. |
| 1043 | <https://steamcommunity.com/app/1477830/discussions/0/3048356660239036309> | `faceit-ac` | `en` | `low` | Steam discussion on HudSight crosshair overlay being blocked by FACEIT AC — overlay-detection signal. |
| 1044 | <https://steamcommunity.com/app/236390/discussions/0/604146154959058504/> | `battleye-reverse` | `en` | `low` | War Thunder Steam discussion referencing 2022 BattlEye source leak and 2024 claimed leaks. |
| 1045 | <https://steamcommunity.com/app/304930/discussions/0/217691032435363081/?l=polish> | `generic-anticheat` | `pl` | `low` | Steam community discussion thread (Polish locale) for app 304930 relating to cheats/anti-cheat. |
| 1046 | <https://steamcommunity.com/app/346110/discussions/0/133257636765298771> | `battleye-reverse` | `en` | `low` | ARK Survival Evolved Steam thread referencing BattlEye master server compromise during Bohemia source theft. |
| 1047 | <https://steamcommunity.com/app/386360/discussions/0/3110271287032927044> | `eac-reverse` | `en` | `low` | Steam Community discussion for Smite referencing EAC errors and bypass behavior. |
| 1048 | <https://steamcommunity.com/app/438740/discussions/0/1621724915782779357/?l=schinese> | `generic-anticheat` | `zh-cn` | `low` | Steam Community discussion thread (Simplified Chinese locale) for Friday the 13th game, anti-cheat related. |
| 1049 | <https://steamcommunity.com/app/444090/discussions/10/3362406825532630754/> | `eac-reverse` | `ru` | `low` | Paladins Russian Steam forum thread on EAC driver reinstall for launch issues. |
| 1050 | <https://steamcommunity.com/app/581320/discussions/0/1742231705656416541/?l=czech> | `generic-anticheat` | `cs` | `low` | Steam community discussion for Insurgency: Sandstorm referencing EasyAntiCheat. |
| 1051 | <https://steamcommunity.com/app/730/discussions/0/4339861336968663300> | `faceit-ac` | `en` | `low` | CS2 Steam thread with player reports on FACEIT AC behavior, HWID, and bans. |
| 1052 | <https://steamcommunity.com/app/730/discussions/0/595138196466042504> | `faceit-ac` | `en` | `low` | CS2 Steam discussion thread on FACEIT AC behavior and performance/memory impact. |
| 1053 | <https://steamcommunity.com/app/730/discussions/0/595161023680584387/> | `faceit-ac` | `ru` | `medium` | CS2 Steam forum thread helping with FACEIT anti-cheat error. |
| 1054 | <https://steamcommunity.com/app/730/discussions/0/6352962504914780900> | `generic-anticheat` | `en` | `low` | Counter-Strike 2 Steam Community discussion touching on anti-cheat topic. |
| 1055 | <https://steamcommunity.com/discussions/forum/1/3802778829223908693/?l=latam> | `eac-reverse` | `es` | `low` | LATAM Spanish Steam Community locked thread near an EAC topic. |
| 1056 | <https://steamcommunity.com/discussions/forum/1/4343239957171009414/?l=dutch> | `battleye-reverse` | `nl` | `low` | Dutch-language Steam Help and Tips discussion referencing BattlEye. |
| 1057 | <https://steamcommunity.com/discussions/forum/1/4511004055390560637/?l=tchinese> | `eac-reverse` | `zh-tw` | `low` | Steam Community discussion thread (Traditional Chinese locale) on EAC/anti-cheat issues. |
| 1058 | <https://steamcommunity.com/discussions/forum/24/2577696996230544771/?l=greek> | `fortnite-direct` | `de` | `low` | Steam Community thread (Greek UI locale) with a German-language Fortnite discussion. |
| 1059 | <https://steamcommunity.com/discussions/forum/26/135513549098573640> | `generic-anticheat` | `en` | `low` | Locked Steam Community thread referenced from EAC bypass query. |
| 1060 | <https://steamcommunity.com/discussions/forum/26/1621726179562529581> | `battleye-reverse` | `ru` | `low` | Steam Community discussion thread about BattlEye and a PUBG ban. |
| 1061 | <https://steamcommunity.com/discussions/forum/26/4625854060009899730/> | `eac-reverse` | `ru` | `medium` | Steam Russian-speaking forum thread on EasyAntiCheat error 20006 Fortnite driver rename. |
| 1062 | <https://steamcommunity.com/discussions/forum/26/558746089593125656/?l=russian> | `battleye-reverse` | `ru` | `low` | Steam Community Russian-language thread discussing a BattlEye issue. |
| 1063 | <https://steamcommunity.com/discussions/forum/29/1483235412207151342/?l=greek> | `fortnite-direct` | `es` | `low` | Steam Community thread (Greek UI locale) carrying a Spanish-language Fortnite video post. |
| 1064 | <https://steamcommunity.com/discussions/forum/29/4361250968409819306/?l=spanish> | `eac-reverse` | `es` | `low` | Spanish Steam Community thread on Easy Anti-Cheat in Apex Legends. |
| 1065 | <https://steamcommunity.com/discussions/forum/9/1693795812305434558/?l=thai> | `eac-reverse` | `th` | `medium` | Steam Community discussion thread (Thai locale) about EasyAntiCheat. |
| 1066 | <https://steamcommunity.com/sharedfiles/filedetails/?id=3490104867> | `byovd-kernel` | `ru` | `medium` | Steam guide on 2025 Ring0 kernel driver cheats versus EAC/BE/Vanguard/FACEIT. |
| 1067 | <https://steamshared.ru/drayvery/easyanticheat-ne-mozet-byt-zapushhena-pri-otklyucennoi-obyazatelnoi-proverki-podpisi-draiverov-rust> | `eac-reverse` | `ru` | `medium` | Russian blog troubleshooting EAC Rust driver signature testsigning bcdedit workaround. |
| 1068 | <https://storage.courtlistener.com/recap/gov.uscourts.wawd.300479/gov.uscourts.wawd.300479.63.0.pdf> | `legal-case` | `en` | `low` | PDF of AimJunkies answer and counterclaims (Doc 63) in Bungie v. AimJunkies raising hacking/DMCA counterclaims. |
| 1069 | <https://support.dmakingdom.net/topic/226-dma-cheat-list-~-all-games-spoofers/> | `dma-hardware` | `en` | `medium` | DMAKingdom support forum thread listing DMA cheats and spoofers across games. |
| 1070 | <https://support.faceit.com/hc/en-us/articles/360014175140-Troubleshooting-blue-screens> | `faceit-docs` | `en` | `medium` | Official FACEIT support BSOD troubleshooting page confirming FACEIT_AC.sys driver path and conflicts. |
| 1071 | <https://sync.top/> | `hwid-spoof` | `en` | `high` | Sync.top HWID spoofer vendor homepage targeting EAC/BE-protected games. |
| 1072 | <https://tagteam.harvard.edu/hub_feeds/4277/feed_items/17164677/content> | `misc-off-scope` | `en` | `off-topic` | Harvard TagTeam feed-item aggregator page referencing dark web / Telegra.ph abuse coverage. |
| 1073 | <https://talkwithtech.com/how-to-play-fortnite-on-linux/> | `fortnite-direct` | `en` | `high` | How-to guide for running Fortnite on Linux with EAC v2. |
| 1074 | <https://tandasat.github.io/> | `windows-internals` | `en` | `medium` | Satoshi Tanda blog with writeups on Intel VT, EPT, SMM and PatchGuard internals. |
| 1075 | <https://tateware.com/blog/best-fortnite-cheats-2026> | `cheat-market` | `en` | `high` | Tateware ranking of tested undetected Fortnite cheats for 2026. |
| 1076 | <https://tateware.com/blog/best-fortnite-cheats-2026.html> | `cheat-market` | `en` | `high` | Tateware vendor review ranking 2026 Fortnite cheat providers. |
| 1077 | <https://tateware.com/blog/best-fortnite-spoofer-2026> | `hwid-spoof` | `en` | `high` | Tateware 2026 blog on best Fortnite HWID spoofers. |
| 1078 | <https://tateware.com/blog/best-hwid-spoofer-eac-games-2026> | `hwid-spoof` | `en` | `high` | Tateware 2026 blog on best HWID spoofers for EAC-protected games. |
| 1079 | <https://tateware.com/blog/buy-fortnite-cheats-safely-2026> | `cheat-market` | `en` | `high` | Tateware vendor buying guide on Fortnite cheat market consolidation and HWID spoofer necessity in 2026. |
| 1080 | <https://tateware.com/blog/fortnite-anti-cheat-update-2026> | `hwid-spoof` | `en` | `high` | Tateware vendor blog post on 2026 Fortnite anti-cheat updates affecting HWID spoofers. |
| 1081 | <https://tateware.com/blog/permanent-vs-temporary-hwid-spoofer> | `hwid-spoof` | `en` | `medium` | Tateware blog comparing permanent vs temporary HWID spoofers. |
| 1082 | <https://tech.yahoo.com/cybersecurity/articles/access-onion-sites-known-tor-230016292.html> | `tor-navigation` | `en` | `adjacent` | Yahoo Tech general how-to article on accessing Tor onion sites. |
| 1083 | <https://thehackernews.com/2026/07/11-old-microsoft-signed-linux-uefi.html> | `byovd-kernel` | `en` | `low` | TheHackerNews article on old Microsoft-signed Linux UEFI shims enabling Secure Boot bypass. |
| 1084 | <https://thehackernews.com/2026/12/hackers-flood-hugging-face-and-github.html> | `cheat-market` | `en` | `medium` | The Hacker News Dec 2026 report on 5000+ fake game-cheat lures on Hugging Face and GitHub pushing infostealers via ClickFix. |
| 1085 | <https://theori.io/ko/blog/author/frontier-squad-441623> | `game-reversing-general` | `ko` | `low` | Theori KR author index page for Frontier Squad listing game-hack series and OS X kernel exploit writeups. |
| 1086 | <https://theori.io/ko/blog/category/web2-security> | `meta-tool-reference` | `ko` | `low` | Theori KR blog category index page for Web2/system security posts. |
| 1087 | <https://theori.io/ko/blog/cyber-security-book-recommendations> | `meta-tool-reference` | `ko` | `low` | Theori KR blog post recommending security/reversing books including reverse engineering core principles. |
| 1088 | <https://theori.io/ko/blog/dreamhack-wargame-recommendation> | `meta-tool-reference` | `ko` | `low` | Theori KR post recommending 10 DreamHack wargames across crypto, reversing, pwn, and web categories. |
| 1089 | <https://theori.io/ko/blog/game-hacking-1> | `wallhack` | `ko` | `medium` | Theori KR blog part 1 on wallhacks via DX9/11 Z-buffer hooks, DLL injection, and inline hooking. |
| 1090 | <https://theori.io/ko/blog/game-hacking-4> | `game-reversing-general` | `ko` | `medium` | Theori KR blog mirror of the speed-hack writeup covering QueryPerformanceCounter API hooking with Cheat Engine. |
| 1091 | <https://theori.io/ko/blog/game-hacking-5> | `game-reversing-general` | `ko` | `medium` | Theori Korean blog post in the game-hacking series covering anti-cheat and kernel exploit techniques including DKOM. |
| 1092 | <https://theori.io/ko/blog/game-hacks-cheats-principles> | `game-reversing-general` | `ko` | `medium` | Theori KR intro-level writeup explaining game cheat principles accessible to beginners. |
| 1093 | <https://theori.io/ko/blog/hacker-mbti> | `misc-off-scope` | `ko` | `off-topic` | Theori culture piece analyzing MBTI results of 22 hackers. |
| 1094 | <https://theori.io/ko/blog/hacking-test> | `misc-off-scope` | `ko` | `off-topic` | Theori white-hat aptitude test guiding readers toward web, system, or reversing tracks. |
| 1095 | <https://theori.io/ko/blog/rebranding-2024> | `misc-off-scope` | `ko` | `off-topic` | Theori 2024 corporate rebranding announcement post. |
| 1096 | <https://theori.io/ko/blog/theori-offensive-security-researcher-hiring-ctf-review> | `game-reversing-general` | `ko` | `low` | Theori hiring CTF review covering Dream DRM mobile reversing with Frida, JNI, and repackaging. |
| 1097 | <https://tieba.baidu.com/p/10308770006> | `eac-reverse` | `zh-cn` | `high` | Baidu Tieba RUST ban/error list including EAC-related issues and workarounds. |
| 1098 | <https://tieba.baidu.com/p/10479784011> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite bar backend-connect/firewall whitelist troubleshooting for the 'cannot connect to backend' error. |
| 1099 | <https://tieba.baidu.com/p/10992025047> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba Wardogs beta thread discussing kernel-level anti-cheat privileges, DMA detection and Linux compatibility risks. |
| 1100 | <https://tieba.baidu.com/p/5390889391> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba thread about XignCode/xhunter kernel driver residue after uninstall, plus Wellbia removal tool link. |
| 1101 | <https://tieba.baidu.com/p/5580251874> | `eac-reverse` | `zh-cn` | `high` | Baidu Tieba EAC bar thread about the difficulty of precisely detecting cheat tracking/trajectory. |
| 1102 | <https://tieba.baidu.com/p/5833936002> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba Valorant bar overview of Riot Vanguard architecture (client+driver+platform, kernel driver, privacy controversy). |
| 1103 | <https://tieba.baidu.com/p/5881428815> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba Helldivers thread with GameGuard update-failure workaround (whitelist, admin, delete GameGuard folder). |
| 1104 | <https://tieba.baidu.com/p/6171279649> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba anti-cheat disable/bypass help thread. |
| 1105 | <https://tieba.baidu.com/p/6348314125> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba War Thunder announcement and player reactions when EAC was added to the game. |
| 1106 | <https://tieba.baidu.com/p/6713771199> | `eac-reverse` | `zh-cn` | `high` | Baidu Tieba Squad writeup on EAC ban mechanics covering real-time monitoring, delayed bans and global cheater DB correlation. |
| 1107 | <https://tieba.baidu.com/p/6789062183> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba CSGO deep-dive comparing Vanguard Packman with BE/EAC VMP, screenshot behavior and TP. |
| 1108 | <https://tieba.baidu.com/p/6811007937> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba BattleBit thread documenting an anti-cheat kick workaround via netsh winsock reset and network reconfiguration. |
| 1109 | <https://tieba.baidu.com/p/6834241269> | `eac-reverse` | `zh-cn` | `high` | Baidu Tieba Squad EAC troubleshooting compilation thread. |
| 1110 | <https://tieba.baidu.com/p/6942549018> | `battleye-reverse` | `zh-cn` | `medium` | Baidu Tieba R6 bar teardown of BattlEye components (BEService/BEDaisy/BEClient/BEServer), shellcode, and EV signing barrier. |
| 1111 | <https://tieba.baidu.com/p/7405432020> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite 10-year ban appeal thread mentioning wallhack, aimbot and headlock cheat types. |
| 1112 | <https://tieba.baidu.com/p/7535863033> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba Apex thread discussing EAC banwave triggered by network accelerator and EAC behavioral profiling. |
| 1113 | <https://tieba.baidu.com/p/7696305487> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba Valorant thread on whether Vanguard can be stopped from auto-starting at boot (exit works but needs reboot to replay). |
| 1114 | <https://tieba.baidu.com/p/7874712612> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba PUBG 小蓝熊 integrity-check false positives from XBOX controller, Wacom, macro tools, 月影风灵. |
| 1115 | <https://tieba.baidu.com/p/7997977411> | `battleye-reverse` | `zh-cn` | `medium` | Baidu Tieba Pentest bar BattlEye reverse-engineering/dump writeup covering memory enumeration detection vectors. |
| 1116 | <https://tieba.baidu.com/p/8029032291> | `ace-tencent-reverse` | `zh-cn` | `medium` | Baidu Tieba thread on bypassing Tencent forced pre-launch anti-cheat via Huorong (火绒) startup interception. |
| 1117 | <https://tieba.baidu.com/p/8053518610> | `vanguard-reverse` | `zh-cn` | `low` | Baidu Tieba Riot Vanguard uninstall/reinstall tutorial. |
| 1118 | <https://tieba.baidu.com/p/8087785663> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba Naraka Bladepoint complaint that kernel isolation must be disabled to run the anti-cheat. |
| 1119 | <https://tieba.baidu.com/p/8195185206> | `fortnite-direct` | `zh-cn` | `medium` | Baidu Tieba Fortnite STW stamina AFK farming question. |
| 1120 | <https://tieba.baidu.com/p/8214221935> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba Valorant Vanguard enable thread mentioning DMA hardware IO instructions in the driver and TP vs Vanguard on CN server. |
| 1121 | <https://tieba.baidu.com/p/8216043696> | `cheat-dev-general` | `zh-cn` | `medium` | Baidu Tieba CSGO cheat taxonomy post distinguishing internal DLL-injection (RCS auto) vs external (TCP.exe disguise) cheats. |
| 1122 | <https://tieba.baidu.com/p/8221191001> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba Tarkov writeup on ring0 priority, Vanguard boot-load advantage over BE/EAC and BE regional variants. |
| 1123 | <https://tieba.baidu.com/p/8246352362> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite fast AFK XP farming thread. |
| 1124 | <https://tieba.baidu.com/p/8416179820> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite bar announcement that Fortnite OG (Chapter 1) returns next month. |
| 1125 | <https://tieba.baidu.com/p/8465863806> | `generic-anticheat` | `zh-cn` | `low` | Baidu Tieba The Isle test-server anti-cheat announcement noting client-side 小蓝熊 AC bypassed in practice. |
| 1126 | <https://tieba.baidu.com/p/8470557030> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite thread on manual EAC reinstall via EasyAntiCheat_EOS_Setup.exe install prod fn. |
| 1127 | <https://tieba.baidu.com/p/8473446583> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba thread with FPS cheat taxonomy covering aimbot, wallhack, AI-vision and converter cheats plus detection notes for The Finals. |
| 1128 | <https://tieba.baidu.com/p/8473794727> | `vanguard-reverse` | `zh-cn` | `low` | Baidu Tieba Razer bar thread on Razer Synapse vs Vanguard conflict with Rzcommon.sys flagged on Viper V2 Pro driver. |
| 1129 | <https://tieba.baidu.com/p/8476796569> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba BattleBit AC kick workaround via netsh winsock reset and network reconfiguration. |
| 1130 | <https://tieba.baidu.com/p/8672301329> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba thread on self-researched workaround for being kicked by anti-cheat after an update. |
| 1131 | <https://tieba.baidu.com/p/8721860915> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite ban mechanics writeup covering ~35 CNY/wk cheats, 1-2mo delayed bans and BE/ACE cross-game guilt. |
| 1132 | <https://tieba.baidu.com/p/8802999061> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba Valorant thread on Vanguard features for CN server: fog of war, corner algo, driver defense, Tencent integration. |
| 1133 | <https://tieba.baidu.com/p/8847150227> | `cheat-dev-general` | `zh-cn` | `low` | Baidu Tieba PUBG cheat-prevalence analysis citing Korean MMO lineage and client-side logic as lowering the cheat barrier. |
| 1134 | <https://tieba.baidu.com/p/8869795694> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba Genshin bar mhyProtect/miHoYo kernel anti-cheat analysis: kernel hooks block DLL injection; driver bypass not hard. |
| 1135 | <https://tieba.baidu.com/p/8882553280> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite player discussion about cheater prevalence and anti-cheat effectiveness. |
| 1136 | <https://tieba.baidu.com/p/8898114196> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba Helldivers GameGuard update failure workaround via whitelist, admin and folder deletion. |
| 1137 | <https://tieba.baidu.com/p/8958478518> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite LEGO mode AFK XP farming method discussing gray-area automation vs anti-cheat. |
| 1138 | <https://tieba.baidu.com/p/9004752103> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite LEGO mode AFK farm technique. |
| 1139 | <https://tieba.baidu.com/p/9134882485> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba Valorant thread discussing how cheaters find new Vanguard bypasses after each update. |
| 1140 | <https://tieba.baidu.com/p/9145683581> | `fortnite-direct` | `zh-cn` | `high` | Baidu Tieba Fortnite thread on Tencent ACE anti-cheat (ACE-BASE.sys) conflict mentioning AC bypass cheats. |
| 1141 | <https://tieba.baidu.com/p/9165582282> | `vanguard-reverse` | `zh-cn` | `medium` | Baidu Tieba Valorant debate on Vanguard disk scanning; Riot Akrem claim no data upload and detection post-launch. |
| 1142 | <https://tieba.baidu.com/p/9254877106> | `vanguard-reverse` | `zh-cn` | `low` | Baidu Tieba Valorant thread about Vanguard high CPU usage (80%+) with a CPU-affinity workaround. |
| 1143 | <https://tieba.baidu.com/p/9438290905> | `eac-reverse` | `zh-cn` | `high` | Baidu Tieba Dark and Darker AC error 26-14 fix via registry key deletion and whitelist bypass. |
| 1144 | <https://tieba.baidu.com/p/9957229961> | `generic-anticheat` | `zh-cn` | `medium` | Baidu Tieba thread about an anti-cheat update and cheat/workaround discussion. |
| 1145 | <https://tophel.xyz/> | `hwid-spoof` | `ko` | `high` | Tophel KR vendor site selling HWID spoofer for Vanguard/BattlEye/EAC permanent hardban unban. |
| 1146 | <https://tor.link/site/xss-is/info> | `tor-navigation` | `en` | `low` | tor.link directory info page for XSS.is Russian hacking forum, noting defunct v3 onion. |
| 1147 | <https://tor.taxi/avoid> | `tor-navigation` | `en` | `adjacent` | tor.taxi phishing/scam domain list including tor.taxi clone warnings. |
| 1148 | <https://tor.taxi/darkmatter> | `tor-navigation` | `en` | `off-topic` | tor.taxi PGP-signed onion addresses for Dark Matter darknet market. |
| 1149 | <https://tor.taxi/drughub> | `tor-navigation` | `en` | `off-topic` | tor.taxi PGP-signed onion addresses for DrugHub darknet market. |
| 1150 | <https://tor.taxi/journal> | `tor-navigation` | `en` | `off-topic` | tor.taxi chronological journal of darknet market events. |
| 1151 | <https://tor.taxi/tor2door> | `tor-navigation` | `en` | `off-topic` | tor.taxi PGP-signed onion address listing for the Tor2Door darknet market. |
| 1152 | <https://tor2web.io/> | `tor-navigation` | `en` | `off-topic` | Tor2web.io gateway landing page with notice about Tor Project discouraging tor2web use. |
| 1153 | <https://tordark.com/guides/dark-web-search-engines> | `tor-navigation` | `en` | `adjacent` | Tordark guide enumerating onion search engines used for dark-web discovery. |
| 1154 | <https://torgate.org/directory/ahmia/> | `onion-search` | `en` | `adjacent` | Torgate directory entry pointing to the Ahmia Tor search engine. |
| 1155 | <https://torrentfreak.com/aimjunkies-countersues-bungie-for-hacking-and-dmca-violations-220919/> | `legal-case` | `en` | `low` | TorrentFreak (Sept 2022) on AimJunkies countersuing Bungie for hacking and DMCA violations. |
| 1156 | <https://torrentfreak.com/cheat-seller-aimjunkies-accuses-destiny-2-creator-bungie-of-sharp-practice-211129/> | `legal-case` | `en` | `low` | TorrentFreak (Nov 2021) on AimJunkies accusing Bungie of sharp practices in the Destiny 2 cheat suit. |
| 1157 | <https://torrentfreak.com/destiny-2-creator-bungie-sues-cheat-seller-aimjunkies-for-copyright-infringement-210616/> | `legal-case` | `en` | `low` | TorrentFreak (June 2021) on Bungie suing AimJunkies for Destiny 2 cheat copyright infringement. |
| 1158 | <https://tracexhwidspoofer.com/anti-cheat/easyanticheat> | `hwid-spoof` | `en` | `high` | TracexHWIDspoofer vendor explainer on EAC HWID ban mechanics across games in 2026. |
| 1159 | <https://tracexhwidspoofer.com/blog/hwid-spoofer-vs-clean-install> | `hwid-spoof` | `en` | `medium` | TraceX blog comparing HWID spoofer vs clean Windows install. |
| 1160 | <https://tracexhwidspoofer.com/blog/permanent-vs-temporary-spoofer> | `hwid-spoof` | `en` | `medium` | TraceX blog comparing permanent vs temporary HWID spoofers. |
| 1161 | <https://tracexhwidspoofer.com/game/fortnite> | `hwid-spoof` | `en` | `high` | TraceX HWID spoofer product page targeted at Fortnite. |
| 1162 | <https://trcep.com/fortnite-aimbot-wallhack-hilesi/> | `fortnite-direct` | `tr` | `high` | Turkish blog describing Fortnite aimbot/wallhack hotkeys F1/F2/Home. |
| 1163 | <https://unixgaming.org/fortnite-eac-linux-v2-steam-deck-2026/> | `fortnite-direct` | `en` | `high` | UnixGaming technical explainer on EAC v2, distro matrix, and Steam Deck status. |
| 1164 | <https://us.forums.blizzard.com/en/overwatch/t/new-cheater-wave/1021911> | `generic-anticheat` | `en` | `low` | Blizzard Overwatch forum thread complaining about a 2026 cheater wave. |
| 1165 | <https://vaiyo.io/search-engines/ahmia-dark-web-search-engine/> | `onion-search` | `en` | `adjacent` | Vaiyo.io 2026 guide to the Ahmia dark-web search engine with onion link. |
| 1166 | <https://vantage.sale/blog/why-fortnite-cheats-are-more-popular-than-ever-in-2026> | `cheat-market` | `en` | `high` | Vantage market-analysis blog on Russian/CIS forums as largest cheat-dev hubs post-2024 crackdowns. |
| 1167 | <https://vindycheats.com/fortnite-undetected/> | `cheat-seller` | `en` | `high` | VindyCheats private Fortnite external vendor marketing page claiming undetected 2026 status. |
| 1168 | <https://vmodz.net/fortnite-hile-satin-al/> | `fortnite-direct` | `tr` | `high` | VModz Turkish vendor Fortnite cheat purchase page. |
| 1169 | <https://vn-z.vn/threads/iobit-driver-booster-pro-v-11-2-0-46-portable.28979/> | `misc-off-scope` | `vi` | `off-topic` | VN-Z Vietnamese thread sharing IObit Driver Booster Pro portable with incidental Fortnite Chapter 5 driver mention. |
| 1170 | <https://vn-z.vn/threads/mirillis-action-phan-mem-quay-video-man-hinh.5473/> | `generic-anticheat` | `vi` | `low` | VN-Z Vietnamese thread on Mirillis Action screen recorder noting it works with BattlEye/EAC games like Fortnite. |
| 1171 | <https://vn-z.vn/threads/tai-khoan-dev-cua-epic-chinh-thuc-bi-apple-huy.25950/> | `legal-case` | `vi` | `off-topic` | VN-Z Vietnamese news thread on Apple terminating Epic Games' developer account. |
| 1172 | <https://voidexcheats.com/forum/is-cheating-safe-2026> | `cheat-dev-general` | `en` | `medium` | Voidex cheats forum thread discussing whether cheating is safe in 2026. |
| 1173 | <https://voz.vn/t/apple-lai-gay-chien-voi-epic-games.930013/> | `legal-case` | `vi` | `low` | Voz Vietnamese discussion of the Apple vs Epic Games DMA (EU Digital Markets Act) legal fight. |
| 1174 | <https://voz.vn/t/cheat-refund-game-chplay.84623/> | `misc-off-scope` | `vi` | `off-topic` | Voz Vietnamese thread on Google Play refund cheating scheme unrelated to anti-cheat research. |
| 1175 | <https://voz.vn/t/hack-cf-gio-ba-that.44961/> | `game-reversing-general` | `vi` | `low` | Voz Vietnamese thread complaining about rampant cheating in Crossfire. |
| 1176 | <https://voz.vn/t/may-nha-bi-ban-hwid-thi-can-thay-linh-kien-gi-a.995725/> | `hwid-spoof` | `vi` | `medium` | Voz Vietnamese thread on Valorant/Vanguard HWID ban recovery, replies recommending PhantomSpoofer for Vanguard/EAC/BE/Ricochet. |
| 1177 | <https://voz.vn/t/pc-ps-action-multiplayer-battlefield-6.1127062/page-32> | `dma-hardware` | `vi` | `medium` | Voz Battlefield 6 thread with technical DMA-cheat chatter about secondary PC and firmware spoofing as wifi/sound card. |
| 1178 | <https://voz.vn/t/thoi-tre-trau-ai-tung-hack-game.467414/page-6> | `game-reversing-general` | `vi` | `low` | Voz Vietnamese nostalgia thread reminiscing about hacking old games like Crossfire, Audition, and VLTK. |
| 1179 | <https://wenku.csdn.net/doc/7moyh01qgg> | `generic-anticheat` | `zh-cn` | `low` | CSDN Wenku document on anti-cheat / driver subject (Chinese). |
| 1180 | <https://whileydave.com/publications/Yang20_MSc.pdf> | `generic-anticheat` | `en` | `medium` | Yang 2020 MSc thesis on reverse engineering the obfuscated Warden binary: dynamic loading, scan regions, anti-debug. |
| 1181 | <https://wiki.biligame.com/rust/EAC%E5%B0%81%E7%A6%81> | `eac-docs` | `zh-cn` | `low` | Biligame Rust wiki page on EAC ban procedures and appeals (Chinese). |
| 1182 | <https://wiki.denfaminicogamer.jp/fortnite/%E3%83%90%E3%82%B0%E5%A0%B1%E5%91%8A%E3%81%BE%E3%81%A8%E3%82%81> | `fortnite-direct` | `ja` | `high` | Denfaminicogamer Fortnite strategy wiki page aggregating bug reports including EAC-not-working PC bug. |
| 1183 | <https://wizecheats.ru/en> | `cheat-market` | `en` | `adjacent` | WizeCheats English storefront index for private game cheats. |
| 1184 | <https://wizecheats.ru/en/chity-arc-raiders/fecurity> | `cheat-market` | `en` | `adjacent` | WizeCheats Arc Raiders Fecurity cheat with built-in spoofer and ESP. |
| 1185 | <https://wizecheats.ru/en/chity-dark-and-darker/arcane> | `cheat-market` | `en` | `adjacent` | WizeCheats Dark and Darker Arcane cheat plus spoofer bundle page. |
| 1186 | <https://wizecheats.ru/en/chity-delta-force/delta-force-spoofer> | `hwid-spoof` | `en` | `medium` | WizeCheats Delta Force Kron spoofer product page. |
| 1187 | <https://wizecheats.ru/en/chity-escape-from-tarkov/eft-spoofer-kron> | `hwid-spoof` | `en` | `medium` | WizeCheats Escape From Tarkov Kron spoofer product page. |
| 1188 | <https://wizecheats.ru/en/spoofer-hwid/kron> | `hwid-spoof` | `en` | `medium` | WizeCheats Kron permanent spoofer product page covering EAC/BE/ACE/VGK/FACEIT. |
| 1189 | <https://wizecheats.ru/en/spoofer-hwid/titanx-spoofer> | `disk-serial-spoof` | `en` | `medium` | WizeCheats TitanX driver-level NVMe/SATA/GPT/MBR spoofer product page. |
| 1190 | <https://wizecheats.ru/en/spoofer-hwid/tpm-spoofer> | `tpm-spoof` | `en` | `medium` | WizeCheats TPM 2.0 chip serial spoofer product page for Valorant/FACEIT/EAC/ACE. |
| 1191 | <https://wizecheats.ru/spoofer-hwid> | `hwid-spoof` | `ru` | `high` | wizecheats.ru commercial HWID spoofer product page. |
| 1192 | <https://m.163.com/dy/article/D0L4H1J70526MV4D.html> | `fortnite-direct` | `zh-cn` | `high` | NetEase news on Epic announcing Fortnite Linux support with EAC rebuilt using eBPF and Secure Boot. |
| 1193 | <https://www.163.com/dy/article/JOOO012T0526D8LR.html> | `generic-anticheat` | `zh-cn` | `medium` | NetEase news on Apex PC dropping EAC for EA Javelin anti-cheat. |
| 1194 | <https://www.163.com/dy/article/JPKS8R460511B8LM.html> | `eac-reverse` | `zh-cn` | `high` | NetEase news on troubleshooting EAC driver verification failures and bans in Apex on Win11 24H2. |
| 1195 | <https://www.163.com/dy/article/JUQOD4850552VAG6.html> | `fortnite-direct` | `zh-cn` | `high` | NetEase news on Epic permanently banning a Fortnite cheater and donating prize money to charity. |
| 1196 | <https://www.163.com/dy/article/KEBKFNMB0526PKTM.html> | `fortnite-direct` | `zh-cn` | `high` | NetEase news on Fortnite Linux rollout requiring Secure Boot and TPM 2.0. |
| 1197 | <https://c.m.163.com/news/a/KV5IED6P0511B8LM.html> | `generic-anticheat` | `zh-cn` | `medium` | NetEase article on Yidun AI Anti-Cheat Engine 3.0 and the FPS cheat market. |
| 1198 | <https://www.4gamer.net/games/050/G105051/20261015021/> | `ace-tencent-reverse` | `ja` | `medium` | 4Gamer Business writeup announcing Tencent ACE anti-cheat and WeTest auto-debug products. |
| 1199 | <https://www.4gamer.net/games/342/G034223/20241022016/> | `generic-anticheat` | `ja` | `medium` | 4Gamer news on multiple Apex Legends pros hacked mid-match, tournament halted. |
| 1200 | <https://www.4gamer.net/games/491/G049103/20210623025/> | `generic-anticheat` | `ja` | `medium` | 4Gamer overview of RTX Spark plus EAC/BattlEye/Vanguard/RICOCHET kernel-mode anti-cheats. |
| 1201 | <https://www.52pojie.cn/forum.php?fid=59&filter=author&mod=forumdisplay&orderby=dateline&typeid=159> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie subforum listing filtered to game reversing / anti-cheat threads. |
| 1202 | <https://www.52pojie.cn/thread-1007880-1-1.html> | `ue4-ue5-reversing` | `zh-cn` | `medium` | 52pojie Chinese thread on SCUM UE4 EAC game SDK and anti-cheat patch via pubgsdk/SCUM-SDK. |
| 1203 | <https://www.52pojie.cn/thread-1059352-1-1.html> | `vmprotect` | `zh-cn` | `medium` | 52pojie Chinese OllyDbg tutorial on bypassing VMProtect VM detection in a CrossFire cheat. |
| 1204 | <https://www.52pojie.cn/thread-1127358-1-1.html> | `generic-anticheat` | `zh-cn` | `low` | 52pojie Chinese Q&A identifying nProtect GameGuard (GameMon.des) as a Korean anti-cheat driver. |
| 1205 | <https://www.52pojie.cn/thread-1130850-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie Chinese writeup of 2025 Tencent finals - VMP packing, BSOD hook, KdDisableDebugger, dual-machine debug. |
| 1206 | <https://www.52pojie.cn/thread-1171599-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie Chinese writeup of 2025 Tencent PC qualifier covering ACEFirstRound.exe R3 to ACEDriver.sys R0 message callbacks. |
| 1207 | <https://www.52pojie.cn/thread-1179183-1-1.html> | `anti-vm` | `zh-cn` | `low` | 52pojie Chinese thread asking for VMX edits to bypass Mabinogi Heroes private-server VM detection. |
| 1208 | <https://www.52pojie.cn/thread-1187381-1-1.html> | `eac-reverse` | `zh-cn` | `high` | 52pojie Chinese thread on a modified Cheat Engine 7.4 (mbtat-engine) to bypass BE/EAC, derived from a UC post. |
| 1209 | <https://www.52pojie.cn/thread-1188710-1-1.html> | `ring0-mapper` | `zh-cn` | `medium` | 52pojie Chinese thread on an unsigned driver loader with stealth that bypasses AV and anti-cheat detection. |
| 1210 | <https://www.52pojie.cn/thread-1210120-1-1.html> | `byovd-kernel` | `zh-cn` | `medium` | 52pojie thread on YDArk anti-rootkit — SSDT/Shadow SSDT, FSD, inline-hook detect/restore. |
| 1211 | <https://www.52pojie.cn/thread-1314107-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie thread on Cheat Engine / ReClass / kernel protection bypass cheat teardown. |
| 1212 | <https://www.52pojie.cn/thread-1337471-1-1.html> | `eac-reverse` | `zh-cn` | `high` | 52pojie Chinese thread on using Windows Kernel Explorer (WEK) to suspend EAC threads and strip callbacks so CE can attach. |
| 1213 | <https://www.52pojie.cn/thread-1347349-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 52pojie Chinese thread posting source for an AC bypass tool covering GameGuard, X-Trap, Xigncode3, EAC, BattlEye. |
| 1214 | <https://www.52pojie.cn/thread-1368539-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 52pojie Chinese thread sharing DrunkenDream driver-based Cheat Engine v1.4.0 claiming to bypass ACE/BE/EAC. |
| 1215 | <https://www.52pojie.cn/thread-1444925-1-1.html> | `cheat-dev-general` | `zh-cn` | `low` | 52pojie analysis of iOS TouchSprite 2.3.8 cheat (Cydia injection, OC hooks, coordinate spoofing). |
| 1216 | <https://www.52pojie.cn/thread-1639292-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie CSGO AliveNK V617 cheat analysis — result.dll remote-thread injection. |
| 1217 | <https://www.52pojie.cn/thread-1646195-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie thread on CE/ReClass/kernel protection bypass, cheat teardown. |
| 1218 | <https://www.52pojie.cn/thread-1821358-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 52pojie Chinese thread on modifying EIP during hooks to bypass in-game memory integrity checks. |
| 1219 | <https://www.52pojie.cn/thread-1842197-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie thread on cheat/anti-cheat kernel-level teardown. |
| 1220 | <https://www.52pojie.cn/thread-1859123-1-1.html> | `cheat-detection-research` | `zh-cn` | `medium` | 52pojie Chinese thread on user-mode detection of kernel-driver RW cheats and bypass attack/defense practice. |
| 1221 | <https://www.52pojie.cn/thread-1891981-1-1.html> | `cheat-dev-general` | `zh-cn` | `low` | 52pojie iOS cheat-assistant reverse — dylib analysis, Tweak.xm, exitWithTip. |
| 1222 | <https://www.52pojie.cn/thread-1913623-1-1.html> | `eac-reverse` | `zh-cn` | `high` | 52pojie Chinese thread patching HANDLE_TABLE GrantedAccess to 0x1FFFFF to bypass BE/EAC/TP/NP ObRegisterCallbacks restrictions. |
| 1223 | <https://www.52pojie.cn/thread-1921629-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie writeup of 2025 Tencent game-security qualifier — ACEFirstRound.exe RE, base58, TEA key 'ACE6'. |
| 1224 | <https://www.52pojie.cn/thread-1948868-1-1.html> | `sdk-generator` | `zh-cn` | `medium` | 52pojie post sharing SCUM UE4 EAC game SDK plus anti-cheat patches. |
| 1225 | <https://www.52pojie.cn/thread-1981932-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 52pojie thread on mobile anti-cheat kernel memory reasoning. |
| 1226 | <https://www.52pojie.cn/thread-2007041-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie thread on Cheat Engine / ReClass / kernel bypass cheat teardown. |
| 1227 | <https://www.52pojie.cn/thread-2017304-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie thread covering kernel protection bypass and cheat reverse-engineering. |
| 1228 | <https://www.52pojie.cn/thread-2020132-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie analysis of Tencent ACE error 13-131223-7 with workaround. |
| 1229 | <https://www.52pojie.cn/thread-2020363-1-1.html> | `game-reversing-general` | `zh-cn` | `low` | 52pojie Chinese CE tutorial on bypassing illegal-process detection in Taopaoba Shaonian via OpenProcess analysis. |
| 1230 | <https://www.52pojie.cn/thread-2023981-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie Chinese writeup of 2026 Tencent game-security PC qualifier covering IRP, ShadowGate, and XOR 0x4B. |
| 1231 | <https://www.52pojie.cn/thread-2067943-1-1.html> | `tenprotect` | `zh-cn` | `medium` | 52pojie Chinese thread sharing global-hook DLL injection source for DNF/CF to bypass TP driver without a driver. |
| 1232 | <https://www.52pojie.cn/thread-2081862-1-1.html> | `vmprotect` | `zh-cn` | `medium` | 52pojie practical record of bypassing VMProtect 2.06 virtual-machine detection. |
| 1233 | <https://www.52pojie.cn/thread-2093000-1-1.html> | `generic-anticheat` | `zh-cn` | `low` | 52pojie Chinese Q&A explaining driver-level anti-cheat and MS-signed ring0 drivers. |
| 1234 | <https://www.52pojie.cn/thread-2097840-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 52pojie help-request thread on an injection-hiding cheat; relevant to anti-cheat-side detection. |
| 1235 | <https://www.52pojie.cn/thread-2102723-1-1.html> | `cheat-detection-research` | `zh-cn` | `medium` | 52pojie Chinese analysis of cheano_drv.sys (CSGO leisure-mode AC platform) using ObRegisterCallbacks with proposed bypasses. |
| 1236 | <https://www.52pojie.cn/thread-2107176-1-1.html> | `anti-vm` | `zh-cn` | `medium` | 52pojie Chinese thread on NOP-patching conditional jump and disabling HGFS/restrict_backdoor in vmx to defeat game VM detection. |
| 1237 | <https://www.52pojie.cn/thread-411742-1-1.html> | `anti-vm` | `zh-cn` | `medium` | 52pojie Chinese thread sharing a 2026 de-virtualized VM bundle (CPU-V, security center removal, vmcheck defeat). |
| 1238 | <https://www.52pojie.cn/thread-440208-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie Chinese cracking forum thread on cheat teardown and bypass techniques. |
| 1239 | <https://www.52pojie.cn/thread-533179-1-1.html> | `ace-tencent-reverse` | `zh-cn` | `medium` | 52pojie Chinese writeup of 2024 Tencent qualifier - shellcode traversal, CR0 WP, XSafe2.sys/XHack.dll. |
| 1240 | <https://www.52pojie.cn/thread-602933-1-1.html> | `cheat-dev-general` | `zh-cn` | `low` | 52pojie analysis of Android location-spoof cheat injecting system_server via SO-based Java hook. |
| 1241 | <https://www.52pojie.cn/thread-635163-1-1.html> | `byovd-kernel` | `zh-cn` | `medium` | 52pojie Chinese thread on PatchGuard-resistant driver disguise via DriverSection, PsLoadedModuleList, and IAT fixups. |
| 1242 | <https://www.52pojie.cn/thread-639989-1-1.html> | `anti-vm` | `zh-cn` | `medium` | 52pojie Chinese thread on bypassing VM detection in an encrypted video player (2nd-power player). |
| 1243 | <https://www.52pojie.cn/thread-641871-1-1.html> | `vmprotect` | `zh-cn` | `medium` | 52pojie in-depth tutorial on bypassing VMProtect 3.9x VM-detection via VmwareHardenedLoader 7-&gt;8 patch. |
| 1244 | <https://www.52pojie.cn/thread-668363-1-1.html> | `anti-vm` | `zh-cn` | `medium` | 52pojie thread on hardware-izing a VM (registry artifacts, in-instruction NOP patches) to defeat VM detection. |
| 1245 | <https://www.52pojie.cn/thread-694249-1-1.html> | `generic-anticheat` | `zh-cn` | `medium` | 52pojie mobile AppGuard-style anti-cheat analysis — libengine.sox/libstub.sox decrypt and Mono dump. |
| 1246 | <https://www.52pojie.cn/thread-744482-1-1.html> | `fortnite-direct` | `zh-cn` | `high` | 52pojie 2018 thread on a historical Fortnite driver / kernel memory approach. |
| 1247 | <https://www.52pojie.cn/thread-791354-1-1.html> | `cheat-detection-research` | `zh-cn` | `medium` | 52pojie thread on user-mode detection of kernel-driver RW cheats and bypass attack/defense practice. |
| 1248 | <https://www.52pojie.cn/thread-806825-1-1.html> | `hwid-spoof` | `zh-cn` | `medium` | 52pojie Chinese thread on an HWID spoofer targeting EAC/BE/TP bans, modifying HDD serial and physical MAC. |
| 1249 | <https://www.52pojie.cn/thread-820787-1-1.html> | `anti-vm` | `zh-cn` | `low` | 52pojie Chinese simple VM de-virtualization tutorial for VMware 15.5.2 Pro. |
| 1250 | <https://www.52pojie.cn/thread-823554-1-1.html> | `game-reversing-general` | `zh-cn` | `medium` | 52pojie thread on CE/ReClass and kernel protection bypass for cheat teardowns. |
| 1251 | <https://www.adrenaline.com.br/games/fortnite-finalmente-chega-ao-linux-com-nova-versao-do-easy-anti-cheat/> | `fortnite-direct` | `pt-br` | `high` | Brazilian Adrenaline news article on Fortnite arriving on Linux with new EAC version. |
| 1252 | <https://www.anquanke.com/post/id/105387> | `generic-anticheat` | `zh-cn` | `medium` | Anquanke driver RE 101 part 2 on unpacking the VMProtect-protected anti-cheat kernel driver KSophon_x64.sys. |
| 1253 | <https://www.anquanke.com/post/id/203237> | `anti-debug` | `zh-cn` | `medium` | Anquanke Windows anti-debug tutorial on filtering OpenProcess via ObRegisterCallbacks, a common anti-cheat primitive. |
| 1254 | <https://www.anquanke.com/post/id/208941> | `byovd-kernel` | `zh-cn` | `medium` | Anquanke news on hackers abusing Genshin Impact mhyprot2.sys anti-cheat driver to kill AV during ransomware campaigns. |
| 1255 | <https://www.anquanke.com/post/id/212986> | `cheat-detection-research` | `zh-cn` | `medium` | Anquanke post sharing anti-cheat watermarking techniques from the second Qiangwang Cup CTF offline event. |
| 1256 | <https://www.anquanke.com/post/id/229718> | `generic-anticheat` | `zh-cn` | `medium` | Anquanke XIGNCODE3 anti-cheat kernel driver (xhunter1/2.sys) LPE vulnerability analysis report. |
| 1257 | <https://www.anquanke.com/post/id/230168> | `ace-tencent-reverse` | `zh-cn` | `medium` | Anquanke comparison of 10 game anti-cheat systems (NetEase Yidun, Tencent ACE, Vanguard, Xigncode3) against DMA cheats. |
| 1258 | <https://www.anquanke.com/post/id/279625> | `battleye-reverse` | `zh-cn` | `high` | Anquanke translated BattlEye analysis covering BEService/BEDaisy/BEClient internals and shellcode window enumeration. |
| 1259 | <https://www.anquanke.com/post/id/281804> | `battleye-reverse` | `zh-cn` | `high` | Anquanke translated post on BattlEye shellcode updates including Chod's/Satan5 blacklist and xera.ph checks. |
| 1260 | <https://www.anquanke.com/post/id/84699> | `generic-anticheat` | `zh-cn` | `medium` | Anquanke blog explaining CPU mode bits and how Vanguard/EAC/BattlEye/XIGNCODE use Ring-0 hooks. |
| 1261 | <https://www.anquanke.com/post/id/87062> | `kernel-driver-dev` | `zh-cn` | `medium` | Anquanke methodology post on static reverse engineering of Windows kernel drivers (DriverEntry, IRP handlers) applied to AC drivers. |
| 1262 | <https://www.anquanke.com/post/id/90793> | `byovd-kernel` | `zh-cn` | `medium` | Anquanke exposé on the Street Fighter 5 Capcom.sys anti-cheat driver backdoor enabling ring-0 arbitrary execution. |
| 1263 | <https://www.anquanke.com/tag/%E5%8F%8D%E5%A4%96%E6%8C%82> | `generic-anticheat` | `zh-cn` | `medium` | Anquanke anti-cheat tag index page aggregating posts on game anti-cheat topics. |
| 1264 | <https://www.anquanke.com/week/id/230255> | `battleye-reverse` | `zh-cn` | `medium` | Anquanke June 21 daily security digest linking to secret.club 2020/06 BattlEye packet encryption breakdown. |
| 1265 | <https://www.bilibili.com/opus/1055150727357268007> | `battleye-reverse` | `zh-cn` | `medium` | Bilibili opus on PUBG SDK dump and cheat injecting into Explorer/YY/Thunder for BattlEye whitelist. |
| 1266 | <https://www.bilibili.com/opus/256616401792031130> | `generic-anticheat` | `zh-cn` | `low` | Huorong deep-dive on Emotet anti-analysis (CFF obfuscation, API-hash) vs AV software. |
| 1267 | <https://www.bilibili.com/opus/290750839055099181> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili opus article on Cheat Engine basics tutorial. |
| 1268 | <https://www.bilibili.com/opus/51122231221800412> | `fortnite-direct` | `zh-cn` | `high` | Bilibili opus comparing Fortnite and PUBG cheat environments. |
| 1269 | <https://www.bilibili.com/read/cv11072226> | `vanguard-reverse` | `zh-cn` | `medium` | Valorant VAN-prefix error troubleshooting article (accelerator nodes, 360 AV interactions). |
| 1270 | <https://www.bilibili.com/read/cv12869341/> | `battleye-reverse` | `zh-cn` | `low` | Bilibili article explaining PUBG BattlEye 'Corrupted Memory #0' Error 25. |
| 1271 | <https://www.bilibili.com/read/cv21560852/> | `cheat-dev-general` | `zh-cn` | `low` | Article on a developer-made fake PUBG cheat designed to trap would-be cheaters. |
| 1272 | <https://www.bilibili.com/read/cv25975105/> | `dma-hardware` | `zh-cn` | `medium` | 1.5M-view 柴知道 explainer on how the 'unbannable' DMA cheat was banned. |
| 1273 | <https://www.bilibili.com/read/cv27762255/> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili article tutorial on Cheat Engine code injection from yxfzedu.com cheat/anti-cheat school. |
| 1274 | <https://www.bilibili.com/read/cv30829541/> | `battleye-reverse` | `zh-cn` | `low` | Bilibili article on fixing BattlEye service-not-installed errors in Unturned. |
| 1275 | <https://www.bilibili.com/read/cv34504549/> | `battleye-reverse` | `zh-cn` | `medium` | Editorial on Rainbow Six Siege adopting BattlEye in the 2016 Skull Rain season. |
| 1276 | <https://www.bilibili.com/read/cv530013/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili article commenting on Fortnite 'official cheats' such as Doctor Doom ability from 2024. |
| 1277 | <https://www.bilibili.com/read/cv68809/> | `battleye-reverse` | `zh-cn` | `low` | Translated Bungie announcement about Destiny 2 adopting BattlEye in update 3.3.0. |
| 1278 | <https://www.bilibili.com/read/cv72713> | `cheat-dev-general` | `zh-cn` | `medium` | Hardcore explainer on kernel-driver cheat counters, fileless/memory-load, and nested VT. |
| 1279 | <https://www.bilibili.com/read/cv8939086/> | `vanguard-reverse` | `zh-cn` | `medium` | Bilibili article with Riot Vanguard VAN-error fixes (HVCI/UEFI/TPM) for Valorant. |
| 1280 | <https://www.bilibili.com/video/BV11FWMeEEss/> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili article/video on Cheat Engine 7.4 overview. |
| 1281 | <https://www.bilibili.com/video/BV12RoLY6Eej/> | `dma-hardware` | `zh-cn` | `medium` | Half-year investigation video reconstructing the DMA cheat war and asking if DMA is dead. |
| 1282 | <https://www.bilibili.com/video/BV18L9uBkE2j/> | `dma-hardware` | `zh-cn` | `medium` | 1M+ view explainer by 北帆BF on why DMA cheats are difficult to counter. |
| 1283 | <https://www.bilibili.com/video/BV1A4411p7xT/> | `cheat-dev-general` | `zh-cn` | `medium` | Intro video to game cheats referencing PUBG '神仙服' god-tier server cheat scene. |
| 1284 | <https://www.bilibili.com/video/BV1AX4y1o7bF/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili demo of a custom driver-mode Cheat Engine that bypasses anti-cheat protection and detection. |
| 1285 | <https://www.bilibili.com/video/BV1Bb4y1i7M1/> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili CE tutorial on finding base addresses, heap and stack memory, for beginner cheat-script developers. |
| 1286 | <https://www.bilibili.com/video/BV1Bx4y147WH/> | `battleye-reverse` | `zh-cn` | `medium` | Bilibili tutorial solving Ark BattlEye anti-cheat update issues. |
| 1287 | <https://www.bilibili.com/video/BV1Gr4y1F7x6> | `fortnite-direct` | `zh-cn` | `high` | Bilibili video on Fortnite 'physical cheat' using bad GPU rendering to see through objects. |
| 1288 | <https://www.bilibili.com/video/BV1HV4y1T7Pm/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili video walkthrough of CE kernel-driver anti-cheat bypass. |
| 1289 | <https://www.bilibili.com/video/BV1JebTz5E1q/> | `byovd-kernel` | `zh-cn` | `medium` | Bilibili video on CE/driver bypass of ACE/BE/EAC anti-cheat (Chinese). |
| 1290 | <https://www.bilibili.com/video/BV1KW411z7GQ/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili video sharing daily Fortnite cheats (aimbot/wallhack) with cheater IDs. |
| 1291 | <https://www.bilibili.com/video/BV1Kjtae8Ebq/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili 2018 clip of Fortnite CN-server unlimited-respawn cheat gameplay from first-person view. |
| 1292 | <https://www.bilibili.com/video/BV1Mv411z7wD/> | `cheat-market` | `zh-cn` | `medium` | Exposé video on the hardcore PUBG cheat-selling scene. |
| 1293 | <https://www.bilibili.com/video/BV1Nn4VzhEBv/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili video in Chinese cheat-scene discussion cluster about anti-cheat and cheater encounters. |
| 1294 | <https://www.bilibili.com/video/BV1RU411f74M/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili CE anti-cheat bypass driver tutorial. |
| 1295 | <https://www.bilibili.com/video/BV1Rb421q7Si/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili video on bypassing miHoYo anti-cheat using Cheat Engine with KE64/YDArk driver unloaders. |
| 1296 | <https://www.bilibili.com/video/BV1S2421M7i1/> | `byovd-kernel` | `zh-cn` | `medium` | Bilibili tutorial video on kernel driver anti-cheat bypass (Chinese). |
| 1297 | <https://www.bilibili.com/video/BV1T24y1Q7D9/> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili video on WorkBuddy MCP bridging Cheat Engine for AI-driven automatic memory analysis. |
| 1298 | <https://www.bilibili.com/video/BV1TECWYcES2/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili video tutorial on bypassing anti-cheat with Cheat Engine driver. |
| 1299 | <https://www.bilibili.com/video/BV1TuVLzzErE/> | `eac-reverse` | `zh-cn` | `high` | AV-URL mirror of a C++ Cheat-Engine driver bypass of EAC demo by TM温柔贤惠. |
| 1300 | <https://www.bilibili.com/video/BV1V541117E9/> | `kdmapper` | `zh-cn` | `medium` | Bilibili video on Cheat Engine using kdmapper for unsigned DBK/DBVM driver loading with DeviceIoControl reconstruction. |
| 1301 | <https://www.bilibili.com/video/BV1Wk7a61EDY/> | `dma-hardware` | `zh-cn` | `medium` | Video claiming a more 'authoritative' cheating method beyond DMA has appeared. |
| 1302 | <https://www.bilibili.com/video/BV1YL411C79u/> | `byovd-kernel` | `zh-cn` | `medium` | Bilibili tutorial on driver bypass of anti-cheat systems (Chinese). |
| 1303 | <https://www.bilibili.com/video/BV1YM411a7TP/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili video on using CE with a kernel driver against anti-cheat. |
| 1304 | <https://www.bilibili.com/video/BV1adCVBeE5M/> | `battleye-reverse` | `zh-cn` | `medium` | Bilibili tutorial troubleshooting BattlEye init/test-signing/HVCI popup issues for PUBG/R6/Tarkov/GTA. |
| 1305 | <https://www.bilibili.com/video/BV1cr4y1W7YD/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili video exposing aimbot/wallhack gameplay in Fortnite (堡垒之夜). |
| 1306 | <https://www.bilibili.com/video/BV1eQSHYHEDu/> | `byovd-kernel` | `zh-cn` | `medium` | Bilibili video tutorial on driver/CE bypass of ACE/BE/EAC/NP anti-cheats (Chinese). |
| 1307 | <https://www.bilibili.com/video/BV1ef4y1c7Pr/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili tutorial video on Cheat Engine bypassing ACE/BE/EAC detection via driver. |
| 1308 | <https://www.bilibili.com/video/BV1fM4y1g77y/> | `dma-hardware` | `zh-cn` | `medium` | Bilibili hardcore cheat-principles video walking from cheat codes to aimbot/wallhack to DMA hardware cheating. |
| 1309 | <https://www.bilibili.com/video/BV1henFzQEFb/> | `ace-tencent-reverse` | `zh-cn` | `medium` | Bilibili video on kernel CE bypassing Tencent anti-cheat suite, hiding processes with DBVM debugger. |
| 1310 | <https://www.bilibili.com/video/BV1hr4y117vw/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili 2018 video infiltrating Fortnite cheater groups with reporting call-out. |
| 1311 | <https://www.bilibili.com/video/BV1k4411o7de/> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili video showcasing a DIY mobile PUBG autoclicker (relay-based 'physical cheat'). |
| 1312 | <https://www.bilibili.com/video/BV1mVKP6rEWb/> | `cheat-dev-general` | `zh-cn` | `low` | Bilibili video on cheat principles with CE: base-address updates and signature scanning. |
| 1313 | <https://www.bilibili.com/video/BV1o9XdYZECm/> | `dma-hardware` | `zh-cn` | `medium` | DMA cheats explainer covering PCD boards, Kmbox, two-PC setup, and hardware-disguise generations. |
| 1314 | <https://www.bilibili.com/video/BV1oW411u7nw/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili article on Fortnite CN-server approval, cheat handling and international popularity. |
| 1315 | <https://www.bilibili.com/video/BV1p8XPYWEGY/> | `dma-hardware` | `zh-cn` | `medium` | Bilibili video on Perfect World anti-cheat DMA breakthrough with 712 then 5333 DMA cheaters banned. |
| 1316 | <https://www.bilibili.com/video/BV1pG4y1w7W5/> | `dma-hardware` | `zh-cn` | `medium` | Bilibili video claiming a cheating method more authoritative than DMA has emerged. |
| 1317 | <https://www.bilibili.com/video/BV1qE411D7mu/> | `fortnite-direct` | `zh-cn` | `high` | Bilibili Fortnite cheater exposure clip where a player gets killed twice by same cheater. |
| 1318 | <https://www.bilibili.com/video/BV1sJ4m1G7Jz/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili bilingual dub of 'How Hackers Bypass Kernel Anti Cheat' from July 2024. |
| 1319 | <https://www.bilibili.com/video/BV1snoNBYEzf/> | `dma-hardware` | `zh-cn` | `medium` | Perfect World anti-cheat DMA breakthrough: 712 then 5333 DMA cheaters banned. |
| 1320 | <https://www.bilibili.com/video/BV1wQY76MEuP/> | `cheat-dev-general` | `zh-cn` | `medium` | Video on a Rainbow Six Siege cheat abusing the anti-cheat notification to draw images. |
| 1321 | <https://www.bilibili.com/video/BV1xD421j7gj/> | `generic-anticheat` | `zh-cn` | `medium` | Bilibili CE bypass driver tutorial video. |
| 1322 | <https://www.bilibili.com/video/BV1xtQeYVEed/> | `hypervisor-bypass` | `zh-cn` | `medium` | Bilibili video on Tiger VT (Intel VT-x) hypervisor-based debugger bypassing AEC/ACE/BE/NP anti-cheat protections with x64dbg. |
| 1323 | <https://www.bilibili.com/video/BV1y7421d7xN/> | `byovd-kernel` | `zh-cn` | `medium` | Bilibili video explaining fixes for DBVM loading failures in Cheat Engine. |
| 1324 | <https://www.bilibili.com/video/av378491927/> | `battleye-reverse` | `zh-cn` | `low` | Bilibili video on PUBG BattlEye launcher error fixes and reinstall guide. |
| 1325 | <https://www.bilibili.com/video/av770004922/> | `battleye-reverse` | `zh-cn` | `low` | Bilibili video workaround for BattlEye Launcher errors (221K views). |
| 1326 | <https://www.bilibili.com/zh-Hant/video/BV1Bx4y147WH/> | `battleye-reverse` | `zh-tw` | `low` | Bilibili Traditional Chinese mirror of ARK BattlEye anti-cheat troubleshooting tutorial video. |
| 1327 | <https://www.biligame.com.cn/gamenews/2026yhjmddsmrjkykgncxgyzmjbdcljqj/> | `cheat-dev-general` | `zh-cn` | `low` | Biligame CN news piece on 2026 cheat tool breakdown and GitHub trends. |
| 1328 | <https://www.bleepingcomputer.com/forums/t/137894/cheating-tools/> | `cheat-dev-general` | `en` | `low` | BleepingComputer gaming forum thread discussing Cheat Engine and general cheating tools. |
| 1329 | <https://www.bleepingcomputer.com/forums/t/163979/how-to-cheat-at-flash-games/> | `cheat-dev-general` | `en` | `off-topic` | BleepingComputer thread on using Cheat Engine to cheat at Flash games. |
| 1330 | <https://www.bleepingcomputer.com/forums/t/613727/enter-cheat-code/> | `misc-off-scope` | `en` | `off-topic` | BleepingComputer forum thread titled 'Enter cheat code', unrelated noise match. |
| 1331 | <https://www.bleepingcomputer.com/forums/t/646173/emergency-need-help-about-onion-virus/> | `misc-off-scope` | `en` | `off-topic` | BleepingComputer help thread on Cry128/CryptON .onion ransomware infection. |
| 1332 | <https://www.bleepingcomputer.com/forums/t/646212/how-to-remove-all-onion-files-from-pc/> | `misc-off-scope` | `en` | `off-topic` | BleepingComputer thread on cleaning up .onion-extension ransomware files. |
| 1333 | <https://www.bleepingcomputer.com/forums/t/646727/onion/> | `misc-off-scope` | `en` | `off-topic` | BleepingComputer forum thread about .onion ransomware infection, not cheat-related. |
| 1334 | <https://www.bleepingcomputer.com/forums/t/755403/security-onion-administrator-password/> | `misc-off-scope` | `en` | `off-topic` | BleepingComputer thread about the Security Onion distro's admin password, unrelated to cheats. |
| 1335 | <https://www.blognone.com/node/124942> | `eac-reverse` | `th` | `medium` | Thai Blognone news on EAC support for Switch 2 and Windows on Arm. |
| 1336 | <https://www.blognone.com/node/131942> | `generic-anticheat` | `th` | `medium` | Blognone Thai news article on anti-cheat or Fortnite EAC topic. |
| 1337 | <https://www.blognone.com/node/147778> | `eac-reverse` | `th` | `medium` | Thai Blognone coverage of Qualcomm Snapdragon Control Panel and WoA supporting EAC/BE/Denuvo/ACE/Hyperion. |
| 1338 | <https://www.blognone.com/node/148821> | `generic-anticheat` | `th` | `medium` | Blognone Thai news article covering anti-cheat / EAC news. |
| 1339 | <https://www.blognone.com/node/148973> | `epic-docs` | `th` | `medium` | Thai Blognone news about Epic Games Launcher v2 rewritten with AI, Linux version, EAC Fortnite context. |
| 1340 | <https://www.blognone.com/node/151923> | `eac-reverse` | `th` | `medium` | Thai Blognone news article covering EasyAntiCheat / Epic Games topics. |
| 1341 | <https://www.blognone.com/node/151995> | `generic-anticheat` | `th` | `medium` | Blognone Thai news article on anti-cheat / EAC Linux topic. |
| 1342 | <https://www.blognone.com/topics/anti-cheat> | `generic-anticheat` | `th` | `medium` | Blognone Thai news topic hub aggregating anti-cheat articles. |
| 1343 | <https://www.blognone.com/topics/epic-games> | `epic-docs` | `th` | `low` | Thai Blognone tag index for Epic Games coverage including EAC/Fortnite. |
| 1344 | <https://www.blognone.com/topics/fortnite> | `fortnite-direct` | `th` | `high` | Blognone Thai news topic hub aggregating Fortnite-related articles including EAC Linux coverage. |
| 1345 | <https://www.boannews.com/search/news_total.asp?search=title&find=%C4%A1%C6%AE> | `generic-anticheat` | `ko` | `low` | Boannews search-results index for the keyword 치트 (cheat) listing all cheat/anti-cheat articles. |
| 1346 | <https://www.chess.com/forum/view/community/chess-cheaters-in-2026-myth-or-reality> | `misc-off-scope` | `en` | `off-topic` | Chess.com community thread discussing chess cheating in 2026. |
| 1347 | <https://www.clien.net/service/board/cm_iphonien/15012308> | `generic-anticheat` | `ko` | `low` | Clien thread about iOS KernBypass fakevar tweak for jailbreak detection evasion. |
| 1348 | <https://www.clien.net/service/board/cm_lol/6014708> | `vanguard-reverse` | `ko` | `low` | Clien LoL board thread explaining Vanguard BIOS/Secure Boot/TPM precheck features. |
| 1349 | <https://www.clien.net/service/board/news/12290864> | `legal-case` | `ko` | `low` | Clien news post on PUBG dropping its lawsuit against Epic over Fortnite. |
| 1350 | <https://www.clien.net/service/board/park/12457267> | `fortnite-direct` | `ko` | `low` | Clien thread comparing Fortnite and PUBG design. |
| 1351 | <https://www.clien.net/service/board/park/12820206> | `fortnite-direct` | `ko` | `medium` | Clien thread comparing PUBG hack handling to Fortnite's retention. |
| 1352 | <https://www.clien.net/service/board/park/12842138> | `fortnite-direct` | `ko` | `medium` | Clien thread discussing hacker complaints driving Korean players off Fortnite. |
| 1353 | <https://www.clien.net/service/board/park/12989233> | `fortnite-direct` | `ko` | `low` | Clien Korean forum general Fortnite discussion thread. |
| 1354 | <https://www.clien.net/service/board/park/13570121> | `fortnite-direct` | `ko` | `high` | Clien Korean forum thread discussing real-time Fortnite cheat banwaves and detection. |
| 1355 | <https://www.cnblogs.com/32bin/p/23200570> | `dma-hardware` | `zh-cn` | `adjacent` | Cnblogs guide to Linux 5.15.148 DMA API and cache-coherence APIs. |
| 1356 | <https://www.cnblogs.com/DirWang/p/18687062> | `generic-anticheat` | `zh-cn` | `medium` | cnblogs article on anti-cheat comparison or TAC/EAC reversal translation (Chinese). |
| 1357 | <https://www.cnblogs.com/DirWang/p/19287481> | `byovd-kernel` | `zh-cn` | `medium` | Cnblogs breakdown of SilverFox trojan BYOVD attack chain abusing TrueSight.sys IOCTL vulnerability. |
| 1358 | <https://www.cnblogs.com/DirWang/p/22274393> | `generic-anticheat` | `zh-cn` | `medium` | Cnblogs 2025 comparison of 14 game anti-cheat solutions including Ricochet, Vanguard, EA Javelin kernel AC. |
| 1359 | <https://www.cnblogs.com/sprinining/p/19030620> | `vanguard-reverse` | `zh-cn` | `medium` | Cnblogs post on Mac Steam gaming via Wine, explaining why Vanguard/Ricochet kernel AC breaks under Wine/Proton. |
| 1360 | <https://www.cnblogs.com/utest2025/p/23768748> | `dma-hardware` | `zh-cn` | `adjacent` | Cnblogs post on RDMA memory addressing basics including bus/DMA addresses and RC/EP R/W. |
| 1361 | <https://www.cnblogs.com/utest2025/p/23804839> | `dma-hardware` | `zh-cn` | `adjacent` | Cnblogs post on DMA coherency theory and CPU/device memory view practice. |
| 1362 | <https://www.cnblogs.com/worktile/articles/18975698> | `dma-hardware` | `zh-cn` | `adjacent` | Cnblogs article on DMA and PCIe DMA applications including direct physical memory R/W. |
| 1363 | <https://www.cnblogs.com/worktile/articles/18975743> | `generic-anticheat` | `zh-cn` | `medium` | cnblogs post comparing anti-cheat vendors or translating COD TAC reversal notes (Chinese). |
| 1364 | <https://www.cnblogs.com/worktile/articles/19009557> | `generic-anticheat` | `zh-cn` | `medium` | Cnblogs survey on ring-0 anti-cheat stacks (Vanguard/RICOCHET/Javelin/Hyperion) blocking Mac/Wine execution. |
| 1365 | <https://www.courtlistener.com/docket/59987462/bungie-inc-v-aimjunkiescom/> | `legal-case` | `en` | `low` | Full CourtListener docket of Bungie v. AimJunkies with all downloadable filings. |
| 1366 | <https://www.courtlistener.com/opinion/10239549/bungie-inc-v-aimjunkiescom/> | `legal-case` | `en` | `low` | CourtListener opinion page for Bungie v. AimJunkies (2:21-cv-00811) cheat-seller lawsuit. |
| 1367 | <https://www.creedv2.com/blog/hwid-spoofers-in-2026-technical-mechanics-identity-virtualization> | `hwid-spoof` | `en` | `medium` | CreedV2 blog on 2026 HWID spoofer technical mechanics and identity virtualization. |
| 1368 | <https://www.cshacked.pl/> | `cheat-dev-general` | `pl` | `low` | Root page of CSHacked.pl Polish gaming cheat forum. |
| 1369 | <https://www.cshacked.pl/ban-na-hwid-t182094/> | `hwid-spoof` | `pl` | `medium` | Polish cshacked.pl Valorant HWID ban thread covering 120-day ban length and motherboard swap advice. |
| 1370 | <https://www.cshacked.pl/b%C5%82%C4%85d-failed-to-initialize-battleye-service-windows-test-signing-mode-not-supported-t119558/> | `battleye-reverse` | `pl` | `medium` | Polish cshacked.pl fix thread for BattlEye 'test-signing mode not supported' error via bcdedit TESTSIGNING OFF. |
| 1371 | <https://www.cshacked.pl/cheat-fortnite-t188206> | `fortnite-direct` | `pl` | `high` | 2025 cshacked.pl thread on Proofcore Fortnite cheat undetected status and DMA alternatives. |
| 1372 | <https://www.cshacked.pl/czy-s%C4%85-jakie%C5%9B-darmowe-bypassy-do-battleeye-t162557/> | `battleye-reverse` | `pl` | `medium` | Polish cshacked.pl thread asking about free BattlEye bypasses with community reply stating none shared. |
| 1373 | <https://www.cshacked.pl/figo283-m82180/zawartosc/?type=forums_topic_post> | `hwid-spoof` | `pl` | `low` | Polish cshacked.pl user figo283 profile posts listing, covering HWID bans and cheat topics. |
| 1374 | <https://www.cshacked.pl/fivem-czy-to-jest-hwid-ban-t163905/> | `hwid-spoof` | `pl` | `low` | Polish cshacked.pl thread confirming FiveM HWID ban auto-lifts after 14 days. |
| 1375 | <https://www.cshacked.pl/fornite-cheaty-t181449/> | `fortnite-direct` | `pl` | `high` | Polish CSHacked thread discussing Fortnite cheats. |
| 1376 | <https://www.cshacked.pl/forthookv2-obej%C5%9Bcie-battleye-14102017-t111576/> | `battleye-reverse` | `pl` | `high` | Polish cshacked.pl 2017 Fortnite FortHookV2 BattlEye bypass tutorial using NoEye injector by Schnocker. |
| 1377 | <https://www.cshacked.pl/fortnite-dyskusje-problemy-f665/> | `fortnite-direct` | `pl` | `high` | CSHacked.pl Fortnite discussions subforum covering DMA firmware, spoofers and cheats. |
| 1378 | <https://www.cshacked.pl/fortnite-f660/> | `fortnite-direct` | `pl` | `high` | CSHacked.pl main Fortnite subforum for cheats, spoofers and bypasses. |
| 1379 | <https://www.cshacked.pl/fortnite-poradniki-f689/> | `fortnite-direct` | `pl` | `high` | CSHacked.pl Fortnite guides subforum with how-to-cheat, unban and spoofer tutorials. |
| 1380 | <https://www.cshacked.pl/gocheats-humanaim-t116068/> | `cheat-market` | `pl` | `medium` | Polish cshacked.pl thread discussing the paid GoCheats HumanAim external cheat for CS:GO. |
| 1381 | <https://www.cshacked.pl/gocheats-opinia-i-pytanie-t99966/> | `cheat-seller` | `pl` | `low` | Polish cshacked.pl thread with reviews and questions about the GoCheats cheat provider. |
| 1382 | <https://www.cshacked.pl/gocheats-opinie-i-sprawa-kupna-t87194/> | `cheat-seller` | `pl` | `low` | Polish cshacked.pl GoCheats purchase thread with HumanAim pricing in PLN/PSC. |
| 1383 | <https://www.cshacked.pl/gocheats-t141134/> | `cheat-seller` | `pl` | `low` | Polish cshacked.pl general GoCheats CS discussion thread. |
| 1384 | <https://www.cshacked.pl/gta-v-online-171-enhanced-mod-menu-stats-editor-t187770/> | `cheat-dev-general` | `pl` | `off-topic` | Polish cshacked.pl thread for a GTA V Online 1.71 Enhanced mod menu stats editor. |
| 1385 | <https://www.cshacked.pl/hosachis-cleaner-fortnite-oraz-inne-gry-z-eac-t175177/> | `eac-reverse` | `pl` | `high` | CSHacked thread for Hosachi's Cleaner removing EAC/BE traces after ban on Fortnite and other EAC games. |
| 1386 | <https://www.cshacked.pl/hosachis-eac-forcer-fortnite-t175453/> | `eac-reverse` | `pl` | `high` | CSHacked thread sharing Hosachi's EAC Forcer tool that forces Fortnite to launch with EAC only, disabling BattlEye. |
| 1387 | <https://www.cshacked.pl/humanaim-on-eac-poc-t95553/?page=2> | `eac-reverse` | `pl` | `high` | Polish cshacked.pl PoC thread on running HumanAim on EAC-protected games with ObRegisterCallbacks discussion. |
| 1388 | <https://www.cshacked.pl/hwid-ban-csgo-t131522/> | `vac-anticheat` | `pl` | `low` | Polish cshacked.pl 2018 HWID ban discussion for CS:GO and VAC behavior. |
| 1389 | <https://www.cshacked.pl/hwid-ban-t125533/> | `hwid-spoof` | `pl` | `high` | Polish cshacked.pl older Fortnite HWID ban discussion thread. |
| 1390 | <https://www.cshacked.pl/hwid-ban-t183156/> | `hwid-spoof` | `pl` | `high` | Polish cshacked.pl Fortnite HWID ban thread covering hardware replacement theories. |
| 1391 | <https://www.cshacked.pl/hwid-ban-t183756/> | `hwid-spoof` | `pl` | `high` | Polish cshacked.pl Fortnite HWID ban thread discussing disk swap, format, router reset. |
| 1392 | <https://www.cshacked.pl/index.php> | `cheat-dev-general` | `pl` | `low` | Index page of Polish cheat forum CSHacked.pl covering czity, bugi, hacki, boty. |
| 1393 | <https://www.cshacked.pl/jak-obej%C5%9B%C4%87-battleeye-12102017-t111485/> | `battleye-reverse` | `pl` | `high` | Polish cshacked.pl 2017 BattlEye bypass guide using Process Hacker to stop BEDaisy and inject with Extreme Injector. |
| 1394 | <https://www.cshacked.pl/jak-omin%C4%85%C4%87-hwid-bana-w-valorant-t177079/> | `hwid-spoof` | `pl` | `medium` | Polish cshacked.pl Valorant HWID ban removal guide using machine.cfg delete and Pinkmare's tool. |
| 1395 | <https://www.cshacked.pl/jak-zdj%C4%85c-hwid-bana-w-grach-z-be-oraz-eac-moje-w%C5%82asne-do%C5%9Bwiadczenie-t184061/> | `hwid-spoof` | `pl` | `high` | Polish cshacked.pl thread with user tutorial on removing HWID bans in BattlEye and EAC-protected games based on personal experience. |
| 1396 | <https://www.cshacked.pl/lista-cheat%C3%B3w-do-fortnite-i-inne-informacje-t167698/> | `fortnite-direct` | `pl` | `high` | Polish CSHacked thread listing Fortnite cheats with EAC/BE bypass state commentary. |
| 1397 | <https://www.cshacked.pl/lista-p%C5%82atnych-cheat%C3%B3w-do-csgo-t117829/> | `cheat-market` | `pl` | `low` | Polish cshacked.pl archived list of paid CS:GO cheat providers (SourceHack, Iniuria, vermilion, etc.). |
| 1398 | <https://www.cshacked.pl/najlepsze-cheaty-pod-maina-t167775/> | `cheat-market` | `pl` | `low` | Polish cshacked.pl thread with CS cheat recommendations for main accounts and legit-looking stats advice. |
| 1399 | <https://www.cshacked.pl/narz%C4%99dzia-f566/?page=3> | `cheat-dev-general` | `pl` | `medium` | CSHacked.pl Narzedzia (tools) subforum listing cheat tools. |
| 1400 | <https://www.cshacked.pl/poradnik-fortnite-jak-cheatowa%C4%87-t186693/> | `fortnite-direct` | `pl` | `high` | Polish 2024 Fortnite cheating guide thread covering DMA, FTW firmware, and prices. |
| 1401 | <https://www.cshacked.pl/pytanie-odnosnie-yim-t188962> | `cheat-dev-general` | `pl` | `low` | Polish cshacked.pl question thread about YimMenu for GTA V with EAC bypass context. |
| 1402 | <https://www.cshacked.pl/rl-tibia-cloudbot-t166323/> | `misc-off-scope` | `pl` | `off-topic` | Polish cshacked.pl thread for an RL Tibia CloudBot. |
| 1403 | <https://www.cshacked.pl/szukam-dobry-hack-~50-z%C5%82-t66247/> | `cheat-market` | `pl` | `low` | Polish cshacked.pl user request for a ~50 PLN CS:GO paid cheat. |
| 1404 | <https://www.cshacked.pl/szukam-lifetime-hwid-spoofera-do-fortnite-t179090/> | `hwid-spoof` | `pl` | `high` | Polish CSHacked thread seeking lifetime HWID spoofer for Fortnite. |
| 1405 | <https://www.cshacked.pl/unturned-czy-ban-jest-na-hwid-t176420/> | `hwid-spoof` | `pl` | `low` | Polish cshacked.pl Unturned HWID ban thread noting disk-based ban reapplies on drive reconnect. |
| 1406 | <https://www.cshacked.pl/vac-a-ban-na-hwid-ip-t179187/> | `vac-anticheat` | `pl` | `low` | Polish cshacked.pl thread comparing VAC vs HWID/IP bans with phone number carryover note. |
| 1407 | <https://www.darkreading.com/cyber-risk/forgotten-bootloaders-expose-secure-boot-blind-spot> | `byovd-kernel` | `en` | `medium` | DarkReading article on forgotten Microsoft-signed bootloaders creating a Secure Boot blind spot exploitable for preboot persistence. |
| 1408 | <https://www.darkwebinsight.com/ecosystem/dread-forum/> | `tor-navigation` | `en` | `adjacent` | Ecosystem writeup on Dread forum structure, subdreads and onion operation. |
| 1409 | <https://www.dexerto.com/food/doordash-warns-hackers-stole-customer-data-including-delivery-addresses-phone-numbers-3434057/> | `misc-off-scope` | `en` | `off-topic` | Dexerto article about a DoorDash customer data breach, unrelated to cheat scene. |
| 1410 | <https://www.digitalfocus.news/news/articleView.html?idxno=25835> | `fortnite-direct` | `ko` | `high` | Korean DigitalFocus article on Epic shipping Fortnite Linux beta via EAC v2/Proton with Secure Boot, no Steam Deck. |
| 1411 | <https://www.dll.ru/files/easyanticheat-dll> | `eac-reverse` | `ru` | `adjacent` | Russian DLL mirror download page for EasyAntiCheat.dll. |
| 1412 | <https://www.dma-cheats.com/fortnite> | `dma-hardware` | `en` | `high` | DMA-cheats.com Fortnite product page selling DMA-based Fortnite cheats. |
| 1413 | <https://www.dogdrip.net/100360310> | `vanguard-reverse` | `ko` | `low` | Dogdrip thread on Vanguard LoL screen-capture module controversy. |
| 1414 | <https://www.dogdrip.net/115427953> | `generic-anticheat` | `ko` | `low` | Dogdrip thread on Tarkov cheater wave, BSG weekly ban numbers and anti-cheat roadmap. |
| 1415 | <https://www.dogdrip.net/179105452> | `generic-anticheat` | `ko` | `low` | Korean Dogdrip write-up on anti-cheat architecture, Xtrap kernel-mode detection, user vs kernel mode. |
| 1416 | <https://www.dogdrip.net/212790264> | `generic-anticheat` | `ko` | `medium` | Dogdrip Korean forum thread on a kernel driver using EPROCESS hiding, SSDT/IDT hooking for anti-cheat bypass. |
| 1417 | <https://www.dogdrip.net/260605156> | `vanguard-reverse` | `ko` | `medium` | Korean Dogdrip thread on Vanguard boot-time driver whitelist and signed vboxdrv kernel memory abuse in MapleStory hacking. |
| 1418 | <https://www.dogdrip.net/37186771> | `news-generic` | `ko` | `low` | Korean Dogdrip news post on PUBG dropping its lawsuit against Epic Games over Fortnite. |
| 1419 | <https://www.dogdrip.net/39185587> | `dma-hardware` | `ko` | `medium` | Korean Dogdrip thread on modern DMA cheat ecosystem, firmware inspection countermeasures, TLP and serial-number dupe checks. |
| 1420 | <https://www.dogdrip.net/422044805> | `cheat-market` | `ko` | `low` | Dogdrip explainer on cheat market economics and profit thresholds versus anti-cheat strength. |
| 1421 | <https://www.dogdrip.net/466347080> | `generic-anticheat` | `ko` | `low` | Dogdrip thread about R6 Siege cheater caught by anti-cheat with implausible excuses. |
| 1422 | <https://www.dogdrip.net/651115694> | `game-reversing-general` | `ko` | `low` | Korean Dogdrip introductory post on game hacks covering memory manipulation and FPS graphics-hook wallhacks. |
| 1423 | <https://www.dogdrip.net/663500888> | `byovd-kernel` | `ko` | `medium` | Korean Dogdrip thread on kernel driver EPROCESS hiding, SSDT/IDT hooking for anti-cheat bypass. |
| 1424 | <https://www.dogdrip.net/dogdrip/179745739?cpage=1> | `generic-anticheat` | `ko` | `low` | Dogdrip post on CN cheater prevalence and anti-cheat successes in Fall Guys, R6 and Valorant. |
| 1425 | <https://www.dogdrip.net/dogdrip/474553854?cpage=1> | `generic-anticheat` | `ko` | `medium` | Dogdrip thread discussing MapleStory hack reporter ban justification. |
| 1426 | <https://www.dogdrip.net/dogdrip/554648360?amp%3Bpage=1&category=82649613&cpage=1> | `generic-anticheat` | `ko` | `low` | Dogdrip inventory post of LoL cheats including drop hack, skin hack and Anti-AFK on Clien LoL board. |
| 1427 | <https://www.dogdrip.net/gameserial/35489408> | `vanguard-reverse` | `ko` | `medium` | Dogdrip thread on Vanguard boot-time driver whitelist and signed vboxdrv kernel memory abuse. |
| 1428 | <https://www.dogdrip.net/gameserial/38786815> | `cheat-dev-general` | `ko` | `medium` | DogDrip Korean forum thread in a serialized game-hack development series covering assembly and memory modification. |
| 1429 | <https://www.dogdrip.net/index.php?category=35957111&document_srl=45294283&m=1&mid=doc&page=17> | `cheat-dev-general` | `ko` | `medium` | DogDrip Korean forum post in the game-hack development serialization covering asm and memory mod techniques. |
| 1430 | <https://www.donanimhaber.com/Epic-Games-hile-satisi-yapan-YouTuber-larin-pesine-dustu--104232> | `legal-case` | `tr` | `medium` | DonanimHaber news article on Epic suing Golden Modz / Excentric YouTubers for Fortnite cheat sales. |
| 1431 | <https://www.donanimhaber.com/Fortniteda-hile-yapan-14-yasindaki-cocuk-yapimci-sirket-tarafindan-mahkemeye-verildi--99410> | `legal-case` | `tr` | `medium` | DonanimHaber news article on Epic Games suing a 14-year-old Fortnite cheater (2018). |
| 1432 | <https://www.donanimhaber.com/hile> | `news-generic` | `tr` | `low` | DonanimHaber Turkish-language index of cheating-related news articles. |
| 1433 | <https://www.donanimhaber.com/konsollarda-rahatca-calisan-yeni-bir-hile-yazilimi-ortaya-cikti--135861> | `generic-anticheat` | `tr` | `low` | DonanimHaber news article on ML-based cross-console aimbot cheat software. |
| 1434 | <https://www.donanimhaber.com/oyun-hileleri> | `news-generic` | `tr` | `low` | DonanimHaber hub page aggregating cheat-related articles on Fortnite/Valorant/CoD. |
| 1435 | <https://www.elitepvpers.com/forum/fortnite/index2.html> | `fortnite-direct` | `en` | `high` | ElitePvPers Fortnite subforum index page. |
| 1436 | <https://www.elitepvpers.com/forum/fortnite-trading/> | `account-market` | `en` | `high` | EliteP vpers Fortnite trading subforum index for account and item marketplace threads. |
| 1437 | <https://www.elitepvpers.com/forum/fortnite-trading/4566271-spoofer-cheat.html> | `hwid-spoof` | `en` | `high` | Elitepvpers Fortnite-trading thread for spoofer and cheat bundle sales. |
| 1438 | <https://www.elitepvpers.com/forum/fortnite-trading/4582152-fortnite-cheat-hwid-spoofer-unban-fortnite.html> | `cheat-market` | `en` | `high` | EP Fortnite-trading listing bundling a Fortnite cheat with HWID spoofer and unban service. |
| 1439 | <https://www.elitepvpers.com/forum/fortnite/5080215-hwid-spoofer-fortnite.html> | `hwid-spoof` | `en` | `high` | EP Fortnite subforum thread discussing HWID spoofers for Fortnite EAC bans. |
| 1440 | <https://www.elitepvpers.com/forum/fortnite/5316353-fortnite-dma-still-thing-2.html> | `fortnite-direct` | `en` | `high` | ElitePvPers Fortnite thread discussing whether DMA cheating is still viable. |
| 1441 | <https://www.elitepvpers.com/forum/fortnite/5325993-cheat-spoofer.html> | `hwid-spoof` | `en` | `high` | Elitepvpers Fortnite thread discussing combined cheat plus HWID spoofer vendors. |
| 1442 | <https://www.elitepvpers.com/forum/fortnite/5335291-dma-firmware.html> | `dma-firmware` | `en` | `high` | ElitePvPers Fortnite subforum thread on DMA firmware. |
| 1443 | <https://www.elitepvpers.com/forum/fortnite/5369981-suggest-temp-spoofer.html> | `hwid-spoof` | `en` | `high` | EP Fortnite thread requesting a temporary HWID spoofer recommendation. |
| 1444 | <https://www.elitepvpers.com/forum/rob-run/5392403-safe-cheat-spoofer.html> | `hwid-spoof` | `en` | `medium` | Dec 2026 elitepvpers Rob Run thread selling Arcane external cheat bundled with temp HWID spoofer. |
| 1445 | <https://www.elitepvpers.com/forum/trading/5036984-undetected-driver-bypass-eac.html> | `eac-reverse` | `en` | `high` | EP trading thread selling an undetected driver bypass for EasyAntiCheat. |
| 1446 | <https://www.esetngblog.com/post/forgotten-uefi-shims-undermining-secure-boot> | `byovd-kernel` | `en` | `medium` | ESET research blog detailing eleven forgotten MS-signed UEFI shims that undermine Secure Boot, usable as cheat loader preboot vectors. |
| 1447 | <https://www.faceitcheats.store/faceit-anticheat/> | `faceit-ac` | `en` | `high` | Cheat-vendor technical breakdown of FACEIT AC: PML4 scan, BYOVD blacklist, DMA detection, Ring-0 limits. |
| 1448 | <https://www.filefix.org/faceit-ac-bsod.html> | `faceit-ac` | `en` | `medium` | FileFix writeup on FACEIT_AC.sys kernel driver install path, Secure Boot enforcement, and BSOD conflict signatures. |
| 1449 | <https://www.fmkorea.com/3925380941> | `vanguard-reverse` | `ko` | `low` | FMKorea thread discussing Valorant's Vanguard Ring 0 kernel operation and boot-time load. |
| 1450 | <https://www.fmkorea.com/7544035533> | `generic-anticheat` | `ko` | `low` | Korean Fmkorea thread on PUBG's optional anti-cheat failing within 10 minutes and resulting false-ban discussion. |
| 1451 | <https://www.fmkorea.com/best/10332950510> | `generic-anticheat` | `ko` | `low` | Fmkorea best-post thread on Fall Guys EAC adoption and a hidden cheater-only troll-island matchmaking segregation. |
| 1452 | <https://www.fmkorea.com/best/3093742687> | `generic-anticheat` | `ko` | `low` | FMKorea best-post thread on PUBG's optional anti-cheat failing after nine months of prep, with false ban discussion. |
| 1453 | <https://www.fmkorea.com/best/5534527197> | `generic-anticheat` | `ko` | `low` | FMKorea best-post thread on Fall Guys EAC adoption with hidden cheater-only troll island matchmaking. |
| 1454 | <https://www.fmkorea.com/best/7909431333> | `generic-anticheat` | `ko` | `low` | Fmkorea best-post thread on Escape from Tarkov hack saturation with Fortnite EAC comparison comments. |
| 1455 | <https://www.forums.red/p/AskTRP/157088/dread_game_backfired> | `misc-off-scope` | `en` | `off-topic` | AskTRP forums.red thread about dating 'dread game', unrelated noise match. |
| 1456 | <https://www.freebuf.com/articles/endpoint/382966.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf vendor comparison of 9 major game anti-cheat systems including Yidun, BattlEye, Tencent ACE. |
| 1457 | <https://www.freebuf.com/articles/game/266710.html> | `cheat-detection-research` | `zh-cn` | `medium` | FreeBuf Chinese teardown of a counterfeit Huorong FPS radar cheat driver using IoCtl 0x222000. |
| 1458 | <https://www.freebuf.com/articles/game/279760.html> | `battleye-reverse` | `zh-cn` | `medium` | FreeBuf Chinese security-news daily digest referencing BattlEye packet-encryption breakdown and related anti-cheat items. |
| 1459 | <https://www.freebuf.com/articles/game/408505.html> | `game-reversing-general` | `zh-cn` | `medium` | FreeBuf Chinese writeup on CTF Pwn challenge EzQtest with QEMU DMA OOB write primitive. |
| 1460 | <https://www.freebuf.com/articles/network/198681.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf 360 weekly security digest issue 281 referencing BattlEye analysis series and anti-cheat origin notes. |
| 1461 | <https://www.freebuf.com/articles/network/290869.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf blog on building real-time anti-cheat with NetEase Yidun Flink+QLExpress+Redis stack. |
| 1462 | <https://www.freebuf.com/articles/network/306188.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf writeup covering ISC2017 vuln-mining PPT on TP/NProtect/HackShield/HProtect/BattlEye kernel-driver fights. |
| 1463 | <https://www.freebuf.com/articles/others-articles/234548.html> | `vac-anticheat` | `zh-cn` | `medium` | FreeBuf CS:GO VAC anti-cheat reverse engineering article (no kernel driver, minimal anti-debug, API hooks). |
| 1464 | <https://www.freebuf.com/articles/system/255632.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf Yidun kernel-driver article: blocking unknown-process injection and sub-process creation. |
| 1465 | <https://www.freebuf.com/fevents/278417.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf event page on Tencent WeTest MTP anti-cheat SDK upgrade (speed-hack/modifier detect). |
| 1466 | <https://www.freebuf.com/geek/235229.html> | `dma-hardware` | `zh-cn` | `medium` | FreeBuf Qiangwang Cup pwn writeup on EzQtest DMA write-IO array OOB (QEMU DMA primitive). |
| 1467 | <https://www.freebuf.com/geek/243236.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf NetEase Yidun article on code-integrity, API hook detection, external R/W, and speed-hack detection. |
| 1468 | <https://www.freebuf.com/news/139515.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf article from the anti-cheat tag index on anquanke covering anti-cheat tooling news. |
| 1469 | <https://www.freebuf.com/news/350370.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf writeup on mobile cheat taxonomy and NetEase Yidun behavioral detection. |
| 1470 | <https://www.freebuf.com/news/436514.html> | `generic-anticheat` | `zh-cn` | `medium` | FreeBuf news on first PRC AI-cheat bust in Valorant/无畏契约: screen-capture auto-aim, 30M RMB case. |
| 1471 | <https://www.freebuf.com/vuls/335053.html> | `dma-hardware` | `zh-cn` | `high` | FreeBuf Wuheng Lab writeup: GeekCon2023 BitLocker break with pcileech FPGA background and PCIe DMA cheat context. |
| 1472 | <https://www.gameres.com/821703.html> | `generic-anticheat` | `zh-cn` | `medium` | GameRes article on anti-cheat system analysis (Chinese). |
| 1473 | <https://www.gamersky.com/news/202308/1631295.shtml> | `vanguard-reverse` | `zh-cn` | `medium` | Gamersky news on Valorant Vanguard high tick-rate red-screen cheater ban wave writeup. |
| 1474 | <https://www.gamersky.com/news/202402/1713231.shtml> | `generic-anticheat` | `zh-cn` | `medium` | Gamersky news on COD Warzone cheats detecting anti-cheat screenshots and disabling for 1ms to evade. |
| 1475 | <https://www.gamersky.com/news/202409/1817736.shtml> | `battleye-reverse` | `zh-cn` | `medium` | Gamersky news on GTA Online adding PUBG-style BattlEye anti-cheat, free cheat vendors shutting down. |
| 1476 | <https://www.gamersky.com/news/202508/1975825.shtml> | `vanguard-reverse` | `zh-cn` | `medium` | Gamersky news on Vanguard's DMA crackdown via BIOS update collaboration with ASUS/MSI/Gigabyte/ASRock. |
| 1477 | <https://www.gamersky.com/news/202605/2144270.shtml> | `vanguard-reverse` | `zh-cn` | `medium` | Gamersky news on Vanguard bricking ~41k yuan DMA cheat hardware via IOMMU check in Valorant. |
| 1478 | <https://www.gamersky.com/news/202605/2144522.shtml> | `eac-reverse` | `zh-cn` | `medium` | Gamersky news on Broken Arrow v1.0.11 adding Easy Anti-Cheat alongside self-developed AC. |
| 1479 | <https://www.gamersky.com/news/202605/2144900.shtml> | `vanguard-reverse` | `zh-cn` | `medium` | Gamersky news on Riot Vanguard firmware-bricking DMA NVMe/SATA cheat hardware via MSI/ASRock/ASUS partnership. |
| 1480 | <https://www.gamersky.com/zl/201709/955285_2.shtml> | `generic-anticheat` | `zh-cn` | `low` | Gamersky feature piece (page 2) on FPS cheat industry chain, likely the 2sec-17-shot SKS cheat article. |
| 1481 | <https://www.gamingonlinux.com/2026/12/fortnite-arrives-on-linux-in-beta-but-not-for-steamos-yet/> | `fortnite-direct` | `en` | `high` | GamingOnLinux writeup on Fortnite Linux beta and SteamOS kexec limitation. |
| 1482 | <https://www.geeksforgeeks.org/onionsearch-scrapes-urls-on-different-onion-search-engines/> | `onion-search` | `en` | `adjacent` | GeeksforGeeks writeup on OnionSearch tool that scrapes URLs across onion search engines. |
| 1483 | <https://www.golem.de/news/fortnite-spielbar-epic-games-bringt-easy-anti-cheat-auf-linux-zum-laufen-2612-215957.html> | `eac-reverse` | `de` | `high` | Golem.de German news article on Epic shipping Easy Anti-Cheat Linux implementation for Fortnite. |
| 1484 | <https://www.hackthebox.com/blog/dread-forums-dark-web-reddit> | `tor-navigation` | `en` | `adjacent` | HackTheBox blog explaining the Dread dark-web forum as the Reddit of Tor. |
| 1485 | <https://www.heise.de/en/news/Cybercrime-hotspot-XSS-Admin-arrested-forum-confiscated-or-not-10498359.html> | `legal-case` | `en` | `off-topic` | Heise English-edition coverage of the XSS.is admin arrest and forum seizure. |
| 1486 | <https://www.heise.de/en/news/Fortnite-now-runs-on-Linux-but-not-on-Steam-Deck-or-Steam-Machine-11547689.html> | `eac-reverse` | `en` | `high` | Heise news on Fortnite Linux Proton beta and EAC Linux v2 using TPM/Secure Boot/eBPF without kernel module. |
| 1487 | <https://www.indiekings.com/2026/10/warden-wows-anti-cheat-is-scanner.html> | `generic-anticheat` | `en` | `medium` | Oct 2026 writeup of a C# Warden dumper using HWBPs with decrypted request format and SRP6 to SHA1 RC4 derivation. |
| 1488 | <https://www.infosecurity-magazine.com/news/uefi-shims-secure-boot-bypass/> | `byovd-kernel` | `en` | `low` | Infosecurity Magazine news on UEFI shim Secure Boot bypass vulnerability. |
| 1489 | <https://www.inven.co.kr/board/apexlegends/5404/4133> | `generic-anticheat` | `ko` | `medium` | Inven Apex Legends board thread discussing cheats and anti-cheat patterns in the Korean cheat ecosystem. |
| 1490 | <https://www.itmedia.co.jp/business/articles/1810/05/news095.html> | `misc-off-scope` | `ja` | `low` | ITmedia business article (Snapdragon X2 Elite Surface laptops) adjacent to kernel anti-cheat Arm64 porting discussion. |
| 1491 | <https://www.itmedia.co.jp/news/spv/1808/28/news064.html> | `misc-off-scope` | `ja` | `off-topic` | ITmedia news article (likely 2018 general tech/business piece) tangentially linked via Arm Windows gaming coverage. |
| 1492 | <https://www.itmedia.co.jp/pcuser/amp/2304/14/news179.html> | `eac-reverse` | `ja` | `medium` | ITmedia PC USER article announcing Epic's EasyAntiCheat finalized Arm64 Windows support ahead of Fortnite Arm release. |
| 1493 | <https://www.itmedia.co.jp/pcuser/articles/2508/14/news100.html> | `misc-off-scope` | `ja` | `low` | ITmedia PC User article (context truncated; likely cheater/anti-cheat related news piece). |
| 1494 | <https://www.itmedia.co.jp/pcuser/articles/2608/18/news093_3.html> | `fortnite-direct` | `ja` | `low` | ITmedia blog testing Arm Windows 11 gaming showing Fortnite blocked by EAC non-optimization on Arm. |
| 1495 | <https://www.linux.org.ru/news/games/18434431> | `fortnite-direct` | `ru` | `high` | linux.org.ru news post on Fortnite Linux support via EAC v2. |
| 1496 | <https://www.linuxcompatible.org/story/fortnite-on-linux-now-available-in-beta-via-proton-and-eac-v2> | `fortnite-direct` | `en` | `high` | LinuxCompatible coverage of Fortnite Linux beta launch with EAC v2 kernel/userspace split. |
| 1497 | <https://www.loldrivers.io/> | `byovd-kernel` | `en` | `medium` | LOLDrivers master catalog of vulnerable signed Windows drivers used for BYOVD. |
| 1498 | <https://www.loldrivers.io/drivers/13d67487-8c65-47bb-a3d3-d799b5f7533b/> | `byovd-kernel` | `en` | `medium` | LOLDrivers entry for a specific vulnerable signed driver (likely GameDriverX64 or similar AC driver). |
| 1499 | <https://www.loldrivers.io/drivers/271ace20-2f68-4695-9579-0d4de8cb4fe6/> | `byovd-kernel` | `en` | `medium` | LOLDrivers entry for a specific vulnerable signed driver used in BYOVD research. |
| 1500 | <https://www.loldrivers.io/drivers/d474d8ad-14d9-4664-addd-86b4a9b7a1a5/> | `byovd-kernel` | `en` | `medium` | LOLDrivers entry for a specific vulnerable signed driver (NeacSafe64 or similar AC driver). |
| 1501 | <https://www.mediavida.com/foro/off-topic/han-hackeado-forocoches-han-hackeado-forocoches-728625> | `misc-off-scope` | `es` | `off-topic` | Spanish Mediavida off-topic thread about Forocoches being hacked. |
| 1502 | <https://www.mexc.com/news/142529> | `misc-off-scope` | `en` | `off-topic` | MEXC news article returned as tangential noise for exploit.in/nulled.to queries; not scene-relevant. |
| 1503 | <https://www.modernsecurity.nl/byovd-edr-killers-asr-wdac-hvci/> | `byovd-kernel` | `en` | `medium` | Blog on BYOVD EDR-killer kill chains inside RaaS kits and HVCI/WDAC/ASR mitigation stack. |
| 1504 | <https://www.mpgh.net/forum/931-fortnite-hacks-cheats> | `fortnite-direct` | `en` | `high` | MPGH Fortnite Hacks & Cheats subforum index. |
| 1505 | <https://www.mpgh.net/forum/showthread.php?t=1385079> | `eac-reverse` | `en` | `medium` | MPGH thread asking for EasyAntiCheat bypass methods or injectors. |
| 1506 | <https://www.neoldu.com.tr/fortnite-hileleri-43919h.htm> | `fortnite-direct` | `tr` | `high` | NeOldu Turkish article listing Fortnite cheats. |
| 1507 | <https://www.nodeseek.com/post-490431-1> | `cheat-dev-general` | `zh-cn` | `adjacent` | NodeSeek post requesting help downloading an attachment from JingYi forum. |
| 1508 | <https://www.notebookcheck.com/Gaming-Entwickler-Epic-Games-verklagt-zwei-Fortnite-Cheater.258208.0.html> | `legal-case` | `de` | `high` | German Notebookcheck article reporting Epic Games' lawsuit against two Fortnite cheaters. |
| 1509 | <https://www.notebookcheck.net/Epic-Games-cracks-down-hard-on-Fortnite-cheater-with-lifetime-ban-and-public-apology.963394.0.html> | `fortnite-direct` | `en` | `high` | Notebookcheck 2025 news on Epic's lifetime Fortnite ban and mandatory YouTube apology video. |
| 1510 | <https://www.omgubuntu.co.uk/2026/12/fortnite-for-linux-is-now-in-beta> | `fortnite-direct` | `en` | `high` | OMG Ubuntu news post announcing Fortnite Linux beta via Proton and EAC v2. |
| 1511 | <https://www.ownedcore.com/forums/fps/fortnite/> | `fortnite-direct` | `en` | `high` | OwnedCore Fortnite subforum index covering HWID spoofer and cheat threads. |
| 1512 | <https://www.ownedcore.com/forums/world-of-warcraft/world-of-warcraft-bots-programs/wow-memory-editing/647309-my-assumptions-of-tools-skills-required-reverse-engineer-correct.html> | `game-reversing-general` | `en` | `medium` | OwnedCore thread on WoW/Warden reverse-engineering toolchain: static obf, anti-debug, TLS callbacks, RET-based call detection. |
| 1513 | <https://www.pcgamer.com/bungie-accused-of-hacking-by-destiny-2-cheat-maker/> | `legal-case` | `en` | `low` | PC Gamer article on AimJunkies accusing Bungie of hacking in Destiny 2 cheat lawsuit counterclaim. |
| 1514 | <https://www.playground.ru/fortnite/news/fortnite_nakonets_to_stala_dostupna_na_linux_v_beta_rezhime_no_nekotorye_ustrojstva_ostalis_za_bortom-1895901> | `fortnite-direct` | `ru` | `high` | PlayGround.ru Russian news on Fortnite reaching Linux beta with EAC v2 (some devices unsupported). |
| 1515 | <https://www.playzone.cz/clanky/207790-posledni-aktualizace-byla-nejdulezitejsi-za-posledni-rok-epic-games-podvodnikum> | `fortnite-direct` | `cs` | `medium` | Czech playzone.cz 2022 article on Fortnite adding Byfron/Hyperion anti-cheat alongside EAC and BattlEye. |
| 1516 | <https://www.playzone.cz/clanky/214294-i-na-ceske-scene-jsou-podvodnici-jako-doma-fortnite-komunita-se-bouri> | `fortnite-direct` | `cs` | `medium` | Czech playzone.cz article on Czech Fortnite scene cheating, TikTok-promoted cheats and Alkan report. |
| 1517 | <https://www.playzone.cz/clanky/216512-skandal-ve-fortnite-galaxy-cupu-byl-odhalen-podvodnik-zrejme-nebyl-jediny> | `fortnite-direct` | `cs` | `high` | Czech playzone.cz article on Fortnite Galaxy Cup aimbot scandal and UE transition anti-cheat gap. |
| 1518 | <https://www.playzone.cz/clanky/224998-nekonecny-boj-proti-cheaterum-pokracuje-fortnite-zavedl-nova-pravidla-pro-ucast-v> | `fortnite-direct` | `cs` | `high` | Czech playzone.cz article on Fortnite tournament rules citing EAC ML detection, DMA hardware cheats and TPM/Secure Boot. |
| 1519 | <https://www.playzone.cz/clanky/225646-epic-games-vypustilo-kontroverzni-vlnu-odpustku-spousta-podvodniku-dostala-druhou> | `fortnite-direct` | `cs` | `high` | Czech playzone.cz article on Epic's controversial Fortnite cheater amnesty wave giving second chances. |
| 1520 | <https://www.playzone.cz/clanky/226186-tak-se-nam-libi-tentokrat-je-epic-kdo-podava-zalobu-na-tvurce-cheatu-do-fortnite> | `fortnite-direct` | `cs` | `high` | Czech playzone.cz article on Epic's 2025 lawsuit against Sincey Cheats and Vanta Cheats makers. |
| 1521 | <https://www.playzone.cz/clanky/226302-hrac-dostal-pokutu-skoro-4-miliony-korun-dozivotni-zakaz-na-fortnite> | `legal-case` | `cs` | `high` | Czech playzone.cz article on Fortnite player hit with ~4M CZK fine and lifetime ban. |
| 1522 | <https://www.playzone.cz/clanky/228520-epic-utahuje-srouby-turnaje-ve-fortnite-budou-nove-jen-pro-pc-s-aktivnim-zabezpecenim> | `fortnite-direct` | `cs` | `high` | Czech playzone.cz 2026 article on Fortnite tournaments requiring kernel-level EAC, ML and mandatory PC security. |
| 1523 | <https://www.playzone.cz/tagy/18269-fortnite-anti-cheat> | `fortnite-direct` | `cs` | `medium` | playzone.cz Fortnite anti-cheat tag aggregator page. |
| 1524 | <https://www.privacyguides.org/news/2026/07/16/secure-boot-easily-bypassable-using-decade-old-vulnerabilities/> | `byovd-kernel` | `en` | `medium` | PrivacyGuides news writeup on decade-old Secure Boot bypass vulnerabilities still exploitable in 2026 via MS-signed UEFI shims. |
| 1525 | <https://www.privatecheatz.com/hwid-spoofer/> | `hwid-spoof` | `en` | `medium` | PrivateCheatz HWID spoofer catalog page. |
| 1526 | <https://www.prophetsecurity.ai/blog/byovd-detection> | `byovd-kernel` | `en` | `low` | Prophet Security blog on detecting BYOVD attacks from the defender perspective. |
| 1527 | <https://www.pttweb.cc/bbs/LoL/M.1793786817.A.7B3> | `vanguard-reverse` | `zh-tw` | `medium` | PTT LoL board thread (Traditional Chinese) on Vanguard blocking NIKKE launcher supply-chain malware targeting crypto wallets and credentials. |
| 1528 | <https://www.resetera.com/threads/bungie-wins-landmark-trial-against-destiny-2-cheat-developers.881874/> | `legal-case` | `en` | `low` | ResetEra forum thread discussing Bungie's landmark jury trial win against Destiny 2 cheat developers. |
| 1529 | <https://www.root.cz/zpravicky/epic-games-chce-podporovat-co-nejvice-linuxovych-distribuci/> | `fortnite-direct` | `cs` | `medium` | Czech root.cz news on Epic's goal of supporting the widest set of Linux distros for Fortnite/EAC. |
| 1530 | <https://www.root.cz/zpravicky/epic-games-chce-podporovat-co-nejvice-linuxovych-distribuci/nazory/> | `fortnite-direct` | `cs` | `low` | Czech reader comments on Epic's Linux distro support plans for Fortnite. |
| 1531 | <https://www.root.cz/zpravicky/epic-games-launcher-bezi-v-linuxu-a-je-vyrazne-rychlejsi/> | `fortnite-direct` | `cs` | `medium` | Czech root.cz article on Epic Games Launcher performance on Linux as prep for EAC v2 Fortnite support. |
| 1532 | <https://www.root.cz/zpravicky/epic-games-prinasi-fortnite-na-linux-beta-verze-s-eac-v2-vyuziva-systemd/> | `eac-reverse` | `cs` | `high` | Czech root.cz news article covering Epic's Fortnite Linux beta with EAC v2 using systemd, eBPF, and UEFI Secure Boot. |
| 1533 | <https://www.root.cz/zpravicky/epic-games-prinasi-fortnite-na-linux-beta-verze-s-eac-v2-vyuziva-systemd/nazory/> | `eac-reverse` | `cs` | `medium` | Czech root.cz reader comment thread debating EAC v1 userspace vs v2 kernel integration on Linux Fortnite. |
| 1534 | <https://www.rubyeex.dev/blog> | `cheat-dev-general` | `en` | `medium` | Rubyeex developer blog covering cheat and reverse engineering topics. |
| 1535 | <https://www.scribd.com/document/723375533/cheat-analysis> | `cheat-detection-research` | `en` | `medium` | Scribd-hosted cheat analysis writeup (reverse engineering a game cheat). |
| 1536 | <https://www.scribd.com/document/731811321/commands> | `misc-off-scope` | `en` | `off-topic` | Scribd-hosted dump of console commands. |
| 1537 | <https://www.scribd.com/document/750007158/via-Game-File-Bungie-Inc-v-Aimjunkies-com-Et-Al-2-21-Cv-00811-No-310-W-D-wash-Jul-10-2024> | `legal-case` | `en` | `low` | Scribd-hosted Doc 310 post-trial motion for new trial in Bungie v. AimJunkies (July 10 2024). |
| 1538 | <https://www.scribd.com/document/801061532/Message> | `fortnite-direct` | `en` | `medium` | Scribd upload dumping Fortnite cheat/console commands content. |
| 1539 | <https://www.scribd.com/document/892762524/dark-web-link-dump> | `tor-navigation` | `en` | `adjacent` | Scribd-hosted dump of .onion links including CryptBB, SuprBay, Ramble and ransomware forums. |
| 1540 | <https://www.searchengines.net/ahmia/> | `onion-search` | `en` | `adjacent` | SearchEngines.net intro writeup on Ahmia as a Tor onion search engine. |
| 1541 | <https://www.securitylab.ru/blog/personal/SimlpeHacker/363148.php> | `vanguard-reverse` | `ru` | `medium` | Russian SecurityLab blog on used Ryzen 5800X3D triggering Vanguard hardware ban in Valorant. |
| 1542 | <https://www.securitylab.ru/glossary/riot_games/> | `vanguard-reverse` | `ru` | `low` | Russian SecurityLab glossary page on Riot Games covering Vanguard DMA detection. |
| 1543 | <https://www.securitylab.ru/news/547919.php> | `generic-anticheat` | `ru` | `medium` | Russian SecurityLab news item on Activision patching Ricochet ban bug. |
| 1544 | <https://www.securitylab.ru/news/571360.php> | `vanguard-reverse` | `ru` | `medium` | Russian SecurityLab news on LoL Vanguard kernel anti-cheat privacy backlash. |
| 1545 | <https://www.securitylab.ru/news/578269.php> | `generic-anticheat` | `ru` | `medium` | Russian SecurityLab news on kernel anti-cheats (Vanguard/Javelin/EAC/BE) vs Linux/Proton. |
| 1546 | <https://www.securitylab.ru/news/578590.php> | `vanguard-reverse` | `ru` | `medium` | Russian SecurityLab article on Vanguard Secure Boot / TPM 2.0 VAN 9003/9001 fixes. |
| 1547 | <https://www.securitylab.ru/news/578591.php> | `vac-anticheat` | `ru` | `medium` | Russian SecurityLab news on cheaters banning honest CS2 players via anti-cheat trap. |
| 1548 | <https://www.securitylab.ru/news/578866.php> | `fortnite-direct` | `ru` | `high` | SecurityLab.ru Russian news coverage of EAC v2 Linux support for Fortnite. |
| 1549 | <https://www.securityweek.com/cryptobandits-malware-doubles-as-a-backdoor-abuses-tor/> | `news-generic` | `en` | `low` | SecurityWeek piece on CryptoBandits Windows clipper malware abusing Tor for C2. |
| 1550 | <https://www.securityweek.com/in-other-news-tor-exit-relays-hijacked-banks-spot-rogue-ai-agents-self-rebuilding-macos-ransomware/> | `news-generic` | `en` | `low` | SecurityWeek roundup mentioning Tor exit relay hijacking and other security news. |
| 1551 | <https://www.securityweek.com/ip-spoofing-attack-tried-to-disrupt-tor-network/> | `tor-navigation` | `en` | `low` | SecurityWeek Nov 2024 article on IP-spoofing attack against Tor directory authorities. |
| 1552 | <https://www.securityweek.com/old-uefi-shims-expose-systems-to-secure-boot-bypass/> | `byovd-kernel` | `en` | `medium` | SecurityWeek coverage of ESET's finding on vulnerable MS-signed UEFI shims enabling Secure Boot bypass, relevant to preboot cheat loaders. |
| 1553 | <https://www.securityweek.com/recent-firefox-zero-day-exploited-against-tor-browser-users/> | `tor-navigation` | `en` | `low` | SecurityWeek report on a Firefox zero-day exploited against Tor Browser users. |
| 1554 | <https://www.skycheats.com/hwid-spoofer-changer-cleaner/> | `hwid-spoof` | `en` | `medium` | SkyCheats HWID spoofer/changer/cleaner product listing. |
| 1555 | <https://www.slcyber.io/learn/hacking-forums> | `generic-anticheat` | `en` | `adjacent` | Searchlight Cyber vendor blog indexing hacking forums (XSS/Exploit/BreachForums/Dread). |
| 1556 | <https://m.sohu.com/a/1083979534_121814834> | `eac-reverse` | `zh-cn` | `high` | Sohu news on BattlEye and EAC officially supporting Steam Deck via Linux/Proton. |
| 1557 | <https://www.sohu.com/a/1083982393_122348420> | `eac-reverse` | `zh-cn` | `high` | Sohu news that Rocket League will adopt EAC anti-cheat in April 2026. |
| 1558 | <https://www.sohu.com/a/1088033457_122598898> | `fortnite-direct` | `zh-cn` | `high` | Sohu news about Fortnite Linux testing with Steam Deck users excluded. |
| 1559 | <https://www.sohu.com/a/1090383847_122004016> | `dma-hardware` | `zh-cn` | `medium` | Sohu news about DMA cheats proliferating in offline internet cafes. |
| 1560 | <https://www.sohu.com/a/1109608166_122004016> | `generic-anticheat` | `zh-cn` | `high` | Sohu news on Apex Legends dropping EAC for EA Javelin Anticheat with 26.7M cheat attempts blocked. |
| 1561 | <https://www.sohu.com/a/1109608346_122004016> | `generic-anticheat` | `zh-cn` | `medium` | Sohu news on the end of the DMA/AI cheat era across major FPS titles. |
| 1562 | <https://www.sohu.com/a/492304394_114760> | `dma-hardware` | `zh-cn` | `medium` | Sohu news article about DMA hardware cheats and the anti-cheat cheat war. |
| 1563 | <https://www.sohu.com/a/935602489_121827486> | `eac-reverse` | `zh-cn` | `high` | Sohu news on Helldivers 2 switching from GameGuard to EAC anti-cheat. |
| 1564 | <https://m.sohu.com/a/989309844_121814834> | `dma-hardware` | `zh-cn` | `medium` | Sohu news on Tencent vs Delta Force DMA cheat team bust. |
| 1565 | <https://www.talkesport.com/news/fortnite/fortnite-linux-proton-beta-easy-anti-cheat-v2/> | `eac-reverse` | `en` | `high` | TalkEsport article on Fortnite Proton beta, EAC v2 details, and Steam Deck exclusion. |
| 1566 | <https://www.techno-edge.net/article/2024/03/18/2996.html> | `generic-anticheat` | `ja` | `medium` | Techno-Edge interview with hacker on Apex NA eSports forced-cheat attack motive. |
| 1567 | <https://www.techno-edge.net/article/2024/03/20/3010.html> | `generic-anticheat` | `ja` | `low` | Techno-Edge news on NVIDIA RTX Spark SoC with EAC Arm native support mention. |
| 1568 | <https://www.techno-edge.net/article/2024/03/21/3012.html> | `generic-anticheat` | `ja` | `medium` | Techno-Edge news: profile of Destroyer2009 hacker behind Apex forced-cheat injection. |
| 1569 | <https://www.techno-edge.net/article/2024/03/24/3031.html> | `generic-anticheat` | `ja` | `medium` | Techno-Edge news on Apex Legends eSports hack incident and EAC RCE rumor response update. |
| 1570 | <https://www.techno-edge.net/article/2026/06/01/5130.html> | `fortnite-direct` | `ja` | `high` | Techno-Edge news: Epic developing EAC Linux v2 without kernel driver for Fortnite Linux pilot. |
| 1571 | <https://www.techno-edge.net/article/2026/10/17/5600.html> | `windows-internals` | `ja` | `low` | Techno-Edge Japanese virtualization primer on WSL2 + HyperKit (hypervisor/host/container types). |
| 1572 | <https://www.technology.org/2026/12/02/fake-game-cheats-hugging-face-github-infostealer-jfrog/> | `cheat-market` | `en` | `medium` | Technology.org Dec 2 2026 writeup of JFrog-sourced fake cheat infostealer campaign on HF and GitHub. |
| 1573 | <https://www.techradar.com/news/players-cheating-in-fortnite-are-flooding-internet-with-malware> | `fortnite-direct` | `en` | `high` | TechRadar piece citing Rainway on malware-laced Fortnite cheats flooding the internet. |
| 1574 | <https://www.techradar.com/pro/security/attackers-spam-hugging-face-and-github-with-thousands-of-fake-game-cheat-pages-steering-users-toward-malware> | `cheat-market` | `en` | `medium` | TechRadar Dec 2026 coverage of the fake game-cheat spam campaign on Hugging Face and GitHub. |
| 1575 | <https://www.techradar.com/pro/security/no-new-vulnerability-is-needed-to-bypass-uefi-secure-boot-experts-find-attackers-can-exploit-decades-old-flaws-to-gain-access-to-key-systems> | `byovd-kernel` | `en` | `low` | TechRadar summary of ESET research showing existing decade-old flaws suffice to bypass UEFI Secure Boot. |
| 1576 | <https://www.terapep.com/blog/cachyos-eac-kernel-fortnite-linux-setup-guide-2026/> | `fortnite-direct` | `en` | `high` | Terapep blog guide on CachyOS linux-cachyos-eac signed kernel and eac-setup for Fortnite. |
| 1577 | <https://www.thebuddyforum.com/threads/how-blizzard-detects-if-you-are-botting-actual-information-here.234178/> | `generic-anticheat` | `en` | `medium` | Bot-dev forum thread detailing Blizzard behavioural detection vectors beyond Warden memory scans. |
| 1578 | <https://www.theregister.com/Tag/Tor/> | `tor-navigation` | `en` | `adjacent` | The Register tag page aggregating Tor-related news coverage. |
| 1579 | <https://www.theregister.com/os-platforms/2026/12/04/good-news-everyone-fortnite-on-linux-is-in-beta/5314701> | `fortnite-direct` | `en` | `high` | The Register article on Fortnite Linux beta via EAC v2 (Dec 2026). |
| 1580 | <https://www.tomshardware.com/video-games/pc-gaming/epic-games-brings-fortnite-to-linux-with-eac-v2-but-steam-deck-and-steam-machine-miss-out-the-ball-is-in-valves-court> | `fortnite-direct` | `en` | `high` | Tom's Hardware article on Fortnite EAC v2 Linux launch excluding Steam Deck. |
| 1581 | <https://www.turkhackteam.org/konular/bypass-anticheat.1832766/> | `generic-anticheat` | `tr` | `medium` | TurkHackTeam Turkish forum thread on bypassing anti-cheat systems. |
| 1582 | <https://www.turkhackteam.org/konular/eac-bypass-nasil-yapabilirim.2085542/> | `eac-reverse` | `tr` | `high` | Turkish TurkHackTeam thread on Rust EAC bypass via Ring0 callbacks, driver IRP dispatch, and malicious .sys. |
| 1583 | <https://www.turkhackteam.org/konular/easy-anti-cheat-bypass-nasil-yapabilirim.2085542/> | `eac-reverse` | `tr` | `high` | TurkHackTeam Turkish forum thread asking how to bypass Easy Anti-Cheat. |
| 1584 | <https://www.turkhackteam.org/konular/gemini-3-5-flash-lite-jailbreak.2087653/> | `generic-anticheat` | `tr` | `medium` | Turkish THT thread sharing a Gemini jailbreak prompt listing EAC/BE/Vanguard/VAC bypass capabilities. |
| 1585 | <https://www.turkhackteam.org/konular/hile-yardim.2088317/> | `byovd-kernel` | `tr` | `medium` | Turkish THT thread on writing a Rust kernel driver (via Gemini jailbreak) for Vanguard cheats. |
| 1586 | <https://www.turkhackteam.org/konular/kernel-duzeyde-calisan-anticheatleri-nasil-asabilirim.2087975/> | `generic-anticheat` | `tr` | `medium` | TurkHackTeam Turkish forum thread asking how to bypass kernel-level anti-cheats. |
| 1587 | <https://www.turkhackteam.org/konular/oyun-hilesi-nasil-kodlanir.2051170/> | `cheat-dev-general` | `tr` | `medium` | TurkHackTeam thread recommending GHA, GuidedHacking, UC, MPGH for learning cheat development. |
| 1588 | <https://www.turkhackteam.org/konular/ring-0-kernel-level-security-bypass-nasil-yapilir.2075533/> | `byovd-kernel` | `tr` | `medium` | Turkish TurkHackTeam thread on prerequisites for Ring-0 kernel-level bypass (WDM/KMDF, PatchGuard, IDA/Ghidra/WinDbg). |
| 1589 | <https://www.turkhackteam.org/konular/valorant-bypas-sorulariniz.2085414/> | `vanguard-reverse` | `tr` | `medium` | Turkish THT thread discussing Valorant Vanguard bypass questions and kernel driver approaches. |
| 1590 | <https://www.turkhackteam.org/konular/valorant-vanguard-nasil-bypass-edilir.2083182/> | `vanguard-reverse` | `tr` | `medium` | Turkish TurkHackTeam thread on Valorant Vanguard bypass via sc stop plus pipe/DNS cache tricks. |
| 1591 | <https://www.turkhackteam.org/konular/valorant-vanguard-nasil-bypasslerim.2084833/> | `vanguard-reverse` | `tr` | `medium` | Turkish TurkHackTeam thread asking how to bypass Valorant Vanguard. |
| 1592 | <https://www.turkmmo.com/fortnite-hile-para-cezasi-h1000144939.html> | `legal-case` | `tr` | `medium` | TurkMMO news on $175k fine and lifetime Fortnite ban against a cheater. |
| 1593 | <https://www.unknowncheats.me/forum/anti-cheat-bypass/> | `generic-anticheat` | `en` | `high` | UnknownCheats Anti-Cheat Bypass subforum index. |
| 1594 | <https://www.unknowncheats.me/forum/anti-cheat-bypass/430627-hyperhide.html> | `hypervisor-bypass` | `en` | `high` | UnknownCheats Anti-Cheat Bypass thread for Hyperhide, a hypervisor-based cheat hider targeting EAC/BE scans. |
| 1595 | <https://www.unknowncheats.me/forum/anti-cheat-bypass/513478-eac-detects-every-single-hypervisor-exits.html> | `eac-reverse` | `en` | `high` | UC thread discussing EAC's detection of VMEXIT timing on custom hypervisors. |
| 1596 | <https://www.unknowncheats.me/forum/anti-cheat-bypass/577089-mandelbulb.html> | `hypervisor-bypass` | `en` | `high` | UC thread on MandelBulb UEFI hypervisor cheat framework for anti-cheat bypass. |
| 1597 | <https://www.wangan.com/p/11v7606a96b0a7a3> | `generic-anticheat` | `zh-cn` | `medium` | Wangan FPS anti-cheat driver-layer article: hypervisor like TP, ObRegisterCallbacks handle stripping. |
| 1598 | <https://www.wangan.com/p/11v78605a02d2315> | `byovd-kernel` | `zh-cn` | `medium` | Wangan blog on kernel and driver file infection techniques (rootkits). |
| 1599 | <https://www.wangan.com/p/7fy78y55a88d6632> | `battleye-reverse` | `zh-cn` | `high` | Wangan deep BattlEye kernel driver RE: BEDaisy, PCI tree walk for DMA cards, VMProtect unpacking. |
| 1600 | <https://www.wangan.com/p/7fy78y65051cb5be> | `kernel-driver-dev` | `zh-cn` | `medium` | Wangan game anti-cheat article with kernel code locating PspNotifyEnableMask to disable ImageLoad callbacks. |
| 1601 | <https://www.wangan.com/p/7fy7f852d91ba776> | `generic-anticheat` | `zh-cn` | `medium` | Wangan blog: Tencent game security one-stop protection vendor overview (ACE cheat sample lib, anti-DDoS, gold-farmer). |
| 1602 | <https://www.wangan.com/p/7fygfg3ad99f6d15> | `generic-anticheat` | `zh-cn` | `medium` | Wangan FPS anti-cheat design article on API-call traceback for detecting manual-map/fileless DLL injection via MEM_PRIVATE scan. |
| 1603 | <https://www.wangan.com/p/7fygfg8fd734eea1> | `anti-debug` | `zh-cn` | `medium` | Wangan blog exploring Windows debug internals and anti-attach primitives relevant to anti-cheat. |
| 1604 | <https://www.woxcheats.com/hwidspoofer2.html> | `hwid-spoof` | `tr` | `medium` | WoxCheats Silver-tier HWID spoofer product page priced around 800-950 TL monthly. |
| 1605 | <https://www.xda-developers.com/eac-linux-v2-is-finally-here-as-fortnite-becomes-playable-through-proton-but-not-steamos-yet/> | `fortnite-direct` | `en` | `high` | XDA Developers article on EAC Linux v2 launch enabling Fortnite via Proton, Steam Deck excluded. |
| 1606 | <https://www.xn--dl5bw2md5f.net/information/undefined-4> | `hwid-spoof` | `ko` | `low` | Secondary KR hardban-related informational page from a macro/spoofer vendor site (punycode domain). |
| 1607 | <https://www.youtube.com/channel/UCRBuhH1Nvyqc2dfyzB0mMAw> | `game-reversing-general` | `en` | `medium` | YouTube channel linked from the RE/underground blog cluster covering reversing content. |
| 1608 | <https://www.youtube.com/watch?v=yQDQMBu8Zxk> | `dma-hardware` | `en` | `medium` | YouTube video related to DMA cheating scene. |
| 1609 | <https://www.zhihu.com/question/2036175988502045133> | `vanguard-reverse` | `zh-cn` | `low` | Zhihu Q&A on LoL PBE Vanguard VAN57 error and vgc service checks. |
| 1610 | <https://www.zhihu.com/question/2043005665489286393> | `eac-reverse` | `zh-cn` | `high` | Zhihu Q&A on Epic suing cheat devs and Kamu/EAC acquisition for Fortnite anti-cheat. |
| 1611 | <https://www.zhihu.com/question/265380283> | `eac-reverse` | `zh-cn` | `low` | Zhihu Q&A thread discussing EAC or anti-cheat context (Chinese). |
| 1612 | <https://www.zhihu.com/question/402056906> | `fortnite-direct` | `zh-cn` | `high` | Zhihu Q&A about Jarvis's perma-ban by Epic for aimbot usage in self-made Fortnite videos. |
| 1613 | <https://x.com/axel__tv/status/1945835028614615487> | `battleye-reverse` | `en` | `medium` | X/Twitter thread by axel__tv debating BattlEye subscription tiers and kernel coverage versus Vanguard. |
| 1614 | <https://x.com/mvanhorn/status/2110369313811247497> | `game-reversing-general` | `en` | `low` | Matt Van Horn X thread on Reverse Engineer Anything GitHub project uptake. |
| 1615 | <https://x.com/xss_is/status/1090556147914944512?lang=en> | `tor-navigation` | `en` | `adjacent` | Official XSS.is tweet announcing a Tor hidden service availability. |
| 1616 | <https://xakep.ru/2007/02/07/36659/> | `obfuscation-crypto` | `ru` | `low` | Xakep 2007 article on cracking Sentinel Super PRO dongle protection via DeviceIoControl hook. |
| 1617 | <https://xakep.ru/2011/07/04/56127/> | `game-reversing-general` | `ru` | `low` | Xakep 2011 article on Samsung TV firmware/driver reversing via USB and Games menu. |
| 1618 | <https://xakep.ru/2012/12/12/remote-control-system/> | `kernel-driver-dev` | `ru` | `low` | Xakep 2012 deep dive into HackingTeam Remote Control System x86/x64 kernel drivers (ndisk.sys). |
| 1619 | <https://xakep.ru/2013/11/16/forensic-ram-ringerprints/> | `dma-hardware` | `ru` | `low` | Russian Xakep primer on FireWire DMA RAM forensics. |
| 1620 | <https://xakep.ru/2014/07/05/blind-antichit-system/> | `generic-anticheat` | `ru` | `low` | Xakep.ru 2014 article on bypassing a blind anti-cheat system. |
| 1621 | <https://xakep.ru/2016/09/27/street-fighter-v-anti-cheat/> | `generic-anticheat` | `ru` | `low` | Xakep.ru 2016 article on Street Fighter V anti-cheat rootkit controversy. |
| 1622 | <https://xakep.ru/2016/12/16/pcileech/> | `pcileech` | `ru` | `medium` | Russian Xakep writeup on PCILeech $300 DMA device cracking FileVault2. |
| 1623 | <https://xakep.ru/2018/12/04/apps4hack/> | `cheat-dev-general` | `ru` | `low` | Xakep.ru 2018 roundup of apps/tools for game hacking. |
| 1624 | <https://xakep.ru/2019/04/11/games-hacking/> | `game-reversing-general` | `ru` | `medium` | Xakep.ru 2019 primer on game hacking techniques. |
| 1625 | <https://xakep.ru/2019/05/06/games-hacking-2/> | `game-reversing-general` | `ru` | `medium` | Xakep.ru 2019 part-2 primer on game hacking techniques. |
| 1626 | <https://xakep.ru/2021/06/29/netfilter/> | `byovd-kernel` | `ru` | `medium` | Xakep article on Microsoft accidentally WHQL-signing Netfilter driver used by Chinese game cheat/location-spoof crews. |
| 1627 | <https://xakep.ru/2022/01/24/dark-souls-rce/> | `game-reversing-general` | `ru` | `low` | Xakep article on Dark Souls 3 RCE vulnerability and Blue Sentinel fan anti-cheat patch. |
| 1628 | <https://xakep.ru/2022/03/01/nvidia-lhr/> | `misc-off-scope` | `ru` | `low` | Xakep article on LAPSUS$ selling Nvidia LHR bypass driver tool. |
| 1629 | <https://xakep.ru/2022/08/26/mhypro2-sys/> | `generic-anticheat` | `ru` | `medium` | Xakep.ru teardown of Genshin Impact mhypro2.sys anti-cheat driver. |
| 1630 | <https://xakep.ru/2023/01/27/aguard-cve/> | `generic-anticheat` | `ru` | `medium` | Xakep.ru article analyzing a CVE in the AGuard anti-cheat driver. |
| 1631 | <https://xakep.ru/2023/05/30/hacking-smartphone/> | `misc-off-scope` | `ru` | `low` | Xakep article on using Android as offensive hacker tool with modprobe and Mousejack. |
| 1632 | <https://xakep.ru/2024/05/28/unity-anticheat-bypass/> | `generic-anticheat` | `ru` | `medium` | Xakep.ru 2024 writeup on bypassing a Unity-based anti-cheat. |
| 1633 | <https://xakep.ru/2024/10/21/ricochet-ban-bug/> | `generic-anticheat` | `ru` | `medium` | Russian Xakep article on Ricochet CoD ban bug via memory signature griefing. |
| 1634 | <https://xakep.ru/2024/12/04/damagecard/> | `dma-hardware` | `ru` | `medium` | Russian Xakep article on DamageCard DMA attack hardware. |
| 1635 | <https://xakep.ru/2025/07/01/android-game-hacking/> | `generic-anticheat` | `ru` | `medium` | Xakep article on DIY Android game cheats, memory edits, and anti-cheat bypass. |
| 1636 | <https://xakep.ru/2025/12/22/uefi-bug/> | `vanguard-reverse` | `ru` | `medium` | Xakep article on UEFI DMA vulnerability in Gigabyte/MSI/Asus/ASRock boards blocked by Vanguard. |
| 1637 | <https://xakep.ru/tag/igry/> | `game-reversing-general` | `ru` | `low` | Xakep.ru games tag index aggregating game reversing / cheating articles. |
| 1638 | <https://xakep.ru/tag/scf/> | `misc-off-scope` | `ru` | `off-topic` | Xakep SCF tag index page covering HTB Driver writeup and PrintNightmare SCF content. |
| 1639 | <https://xakep.ru/tag/simulyator/> | `misc-off-scope` | `ru` | `off-topic` | Xakep tag index page for 'simulator' articles including hacking simulators. |
| 1640 | <https://yeuapk.com/creehack-full-hack-game-khong-can-root-cho-android/> | `cheat-dev-general` | `vi` | `adjacent` | Vietnamese blog on CreeHack, an Android in-app purchase cheat without root. |
| 1641 | <https://yougame.biz/> | `cheat-market` | `ru` | `medium` | YouGame.biz forum root — Russian cheat marketplace index covering Fortnite DMA, KMBox/Makcu and DMA firmware subforums. |
| 1642 | <https://yougame.biz/forums/1292/> | `hwid-spoof` | `ru` | `high` | yougame.biz subforum 1292 — HWID spoofer section covering EAC/BE/Ricochet kernel spoofers. |
| 1643 | <https://yougame.biz/forums/1303/> | `generic-anticheat` | `ru` | `high` | yougame.biz main anti-cheat bypass subforum covering EAC, BattlEye, FACEIT AC, DMA, and HWID spoofer discussion. |
| 1644 | <https://yougame.biz/forums/1432/> | `dma-hardware` | `ru` | `high` | YouGame.biz subforum index for Fortnite DMA cheats, KMBox/Makcu, DMA cards and firmware. |
| 1645 | <https://yougame.biz/forums/698/> | `fortnite-direct` | `ru` | `high` | yougame.biz subforum 698 index — Fortnite cheats/spoofers section. |
| 1646 | <https://yougame.biz/forums/909/> | `cheat-dev-general` | `ru` | `medium` | yougame subforum index for cheat development/releases including Fortnite cheat source and driver threads. |
| 1647 | <https://yougame.biz/tags/antichit/> | `generic-anticheat` | `ru` | `medium` | yougame.biz tag index for anti-cheat discussion threads. |
| 1648 | <https://yougame.biz/tags/battleye/> | `battleye-reverse` | `ru` | `high` | yougame.biz BattlEye tag index — BEDaisy.sys dump, APC+kernel MM injector, mouclass ring buffer injection threads. |
| 1649 | <https://yougame.biz/tags/bypass/page-4> | `generic-anticheat` | `ru` | `medium` | yougame.biz bypass tag index (archive page 4) listing older anti-cheat bypass threads. |
| 1650 | <https://yougame.biz/tags/bypass-battleye/> | `battleye-reverse` | `ru` | `high` | YouGame.biz tag index aggregating threads on BattlEye bypass techniques. |
| 1651 | <https://yougame.biz/tags/chity-fortnajt/> | `fortnite-direct` | `ru` | `high` | yougame.biz tag index for Fortnite cheats threads. |
| 1652 | <https://yougame.biz/tags/draivery/> | `kernel-driver-dev` | `ru` | `medium` | yougame tag page aggregating kernel driver releases, BYOVD and signed driver packs. |
| 1653 | <https://yougame.biz/tags/dump/> | `offset-dumper` | `ru` | `medium` | yougame.biz dump tag index for memory-dumping and anti-cheat dump-bypass threads. |
| 1654 | <https://yougame.biz/tags/fortnajt/> | `fortnite-direct` | `ru` | `high` | yougame Fortnite tag page aggregating Fortnite-specific cheat and dumping threads. |
| 1655 | <https://yougame.biz/tags/fortnite/> | `fortnite-direct` | `ru` | `high` | yougame.biz tag index aggregating Fortnite-tagged threads. |
| 1656 | <https://yougame.biz/tags/hwid/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz HWID tag index aggregating Ultimate Spoofer, FiveM MatrixSpoofer, kernel MAC and MW2 IW4x spoofer threads. |
| 1657 | <https://yougame.biz/tags/kernel/> | `kernel-driver-dev` | `ru` | `high` | yougame.biz kernel tag index — threads on EAC VM analysis, mouclass injection, EOS IOCTL/MBA reverse, vulnerable driver packs. |
| 1658 | <https://yougame.biz/tags/kupit-chit-dlja-fortnite/> | `cheat-market` | `ru` | `high` | yougame.biz tag index for 'buy Fortnite cheat' listings — cheat marketplace. |
| 1659 | <https://yougame.biz/tags/offsety/> | `offset-dumper` | `ru` | `high` | yougame offsets tag page including Fortnite 14.60 Alea plus KsDumper partial-dump thread. |
| 1660 | <https://yougame.biz/tags/reverse-engineering/page-2> | `game-reversing-general` | `ru` | `medium` | yougame.biz reverse-engineering tag index (page 2) listing threads including EAC UserMode x86 reversal, NMI bypass, EOS.sys init. |
| 1661 | <https://yougame.biz/tags/spoofer/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz tag index aggregating spoofer threads including kernel HWID spoofers targeting EAC/BE/Ricochet/VAC. |
| 1662 | <https://yougame.biz/tags/spoofer-eac/> | `hwid-spoof` | `ru` | `high` | yougame.biz spoofer-eac tag index listing EAC-targeted HWID spoofer threads. |
| 1663 | <https://yougame.biz/tags/spoofer-fortnite/> | `hwid-spoof` | `ru` | `high` | yougame.biz tag index aggregating threads tagged Fortnite spoofer (HWID bypass). |
| 1664 | <https://yougame.biz/tags/spufer/page-2> | `hwid-spoof` | `ru` | `medium` | yougame.biz spoofer tag index (page 2) listing HWID spoofer threads including kernel-driver insta-ban discussion. |
| 1665 | <https://yougame.biz/threads/120424/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz free spoofer thread referencing GitHub sr2echa/Monotone-HWID-Spoofer for War Thunder and Rust. |
| 1666 | <https://yougame.biz/threads/135751/> | `battleye-reverse` | `ru` | `medium` | Russian yougame thread on a driver-only BattlEye injector using PhysicalMemory alloc/RW and SystemThread to overwrite a one-shot function. |
| 1667 | <https://yougame.biz/threads/190158/> | `generic-anticheat` | `ru` | `low` | yougame thread on Minecraft anti-cheat test server discussion covering AAC 5.2.0, Matrix, Vulcan. |
| 1668 | <https://yougame.biz/threads/232087/> | `kernel-driver-dev` | `ru` | `medium` | yougame.biz Russian Q&A thread on learning kernel driver development to bypass EAC in Rust, referencing UnknownCheats research. |
| 1669 | <https://yougame.biz/threads/265942/> | `game-reversing-general` | `ru` | `medium` | yougame Game RE / IDA Pro subforum — core reversing discussion hub. |
| 1670 | <https://yougame.biz/threads/269613/> | `fortnite-direct` | `ru` | `high` | yougame Fortnite 14.60 Alea custom AC thread on KsDumper 17MB truncated dump problem. |
| 1671 | <https://yougame.biz/threads/277360/> | `eac-reverse` | `ru` | `high` | YouGame.biz Russian thread on EAC bypass using kdmapper + DirectIo64.sys pre-EAC load with renamed NtGdiDdDDINetDispGetNextChunkInfo hook. |
| 1672 | <https://yougame.biz/threads/280383/> | `generic-anticheat` | `ru` | `low` | yougame thread requesting leak/crack of Alice AntiCheat Minecraft plugin v1.1.8+. |
| 1673 | <https://yougame.biz/threads/309585/> | `dma-hardware` | `ru` | `high` | YouGame.biz vendor thread for FBI private DMA Fortnite cheat with Kmbox/KmboxNET/PicoW support bypassing EAC and BE. |
| 1674 | <https://yougame.biz/threads/314238/> | `tpm-spoof` | `ru` | `medium` | YouGame.biz thread on bypassing Vanguard TPM 2.0 checks on Win11 via ACPI ID spoofing and a custom driver returning expected responses. |
| 1675 | <https://yougame.biz/threads/328804/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz thread on a free PyLingual-decompiled Python HWID/GUID spoofer using winreg and pystyle. |
| 1676 | <https://yougame.biz/threads/333121/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz thread sharing stripped UNIHwid source (github.com/HEJlbCOH/UNIHwid) requiring KDMapper and WDK. |
| 1677 | <https://yougame.biz/threads/338980/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz thread releasing a Python Valorant cheat source combining Triggerbot, Instalock and HWID spoofer with GUI. |
| 1678 | <https://yougame.biz/threads/340451/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz thread sharing a free HWID spoofer for Warzone 2 (Intel only) via external download. |
| 1679 | <https://yougame.biz/threads/340743/> | `ue4-ue5-reversing` | `ru` | `high` | yougame tutorial thread 'Writing an Unreal Engine 5 cheat part 1' noting KsDumper for EAC kernel-protected games. |
| 1680 | <https://yougame.biz/threads/341229/> | `triggerbot` | `ru` | `medium` | YouGame.biz Python Valorant cheat source thread featuring color aimbot and UUID-replacement HWID spoofer. |
| 1681 | <https://yougame.biz/threads/344297/> | `kmbox` | `ru` | `high` | YouGame.biz thread comparing KMBox NET, B+ Pro, Makcu pass-through and Pico DIY input emulators for DMA cheats. |
| 1682 | <https://yougame.biz/threads/345221/> | `dma-hardware` | `ru` | `high` | YouGame.biz vendor thread for Direct — a Read-Only DMA Fortnite cheat with ESP/AIM and Kmbox support on Win10/11. |
| 1683 | <https://yougame.biz/threads/345563/> | `eac-reverse` | `ru` | `high` | YouGame.biz thread on bypassing EAC DSE via Cheat Engine attached to EAC process, patching KERNELBASE WakeConditionVariable. |
| 1684 | <https://yougame.biz/threads/346736/> | `aimbot-esp` | `ru` | `medium` | YouGame.biz DragonHack NAIM V3.0 neural-net cheat vendor thread for Rust, Fortnite and Warface recommending KmBox NET. |
| 1685 | <https://yougame.biz/threads/349525/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian thread 'Обходи EAC как бабочка' — older EAC bypass guide using Cheat Engine Stealth Mode plus CE_Bypass.sys kernel R/W driver. |
| 1686 | <https://yougame.biz/threads/350739/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian thread on EAC / BattlEye kernel reverse and spoofers. |
| 1687 | <https://yougame.biz/threads/369496/> | `vanguard-reverse` | `ru` | `medium` | YouGame.biz Part 2 guide on Vanguard Spoofer Rev 2 — Valorant HWID bypass without OS reinstall and new-account flow. |
| 1688 | <https://yougame.biz/threads/372368/> | `ring0-mapper` | `ru` | `medium` | Russian yougame thread releasing a personal kernel manual mapper with relocate/IAT/hidden alloc/static TLS, undetected 1+ year. |
| 1689 | <https://yougame.biz/threads/373520/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz Russian thread in the free spoofer subforum discussing carbonspoofer.lol, ubgg mureh driver leak, and KiTPM Kiwataka. |
| 1690 | <https://yougame.biz/threads/373713/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz Russian thread discussing a kernel HWID spoofer targeting ACE/EAC/BE for Arena Breakout, Rust and Fortnite. |
| 1691 | <https://yougame.biz/threads/376242/> | `dma-hardware` | `ru` | `high` | YouGame.biz Hardware DMA FAQ thread covering Fortnite, Valorant, CS2, EFT, Rust, Apex, R6 and KmBox B Pro recommendation. |
| 1692 | <https://yougame.biz/threads/376721/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz vendor listing for Xernel private kernel spoofer covering EAC, BE, Valve and Ricochet. |
| 1693 | <https://yougame.biz/threads/377164/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian thread releasing leaked kernel driver source and mapper for Rust external cheat with IOCTL 0x300-0x350 MmCopyMemory RPM. |
| 1694 | <https://yougame.biz/threads/377199/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian thread on Fortnite/Rust EAC update causing BSOD 0xD1 in EasyAntiCheat_EOS.sys on custom SVM hypervisors. |
| 1695 | <https://yougame.biz/threads/377436/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian forum thread on EAC.sys kernel RE / BattlEye / spoofer work. |
| 1696 | <https://yougame.biz/threads/377815/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian analysis of EAC kernel-mode Win32k screenshot capture detection with EacJumpThunk obfuscation. |
| 1697 | <https://yougame.biz/threads/378170/> | `mac-spoof` | `ru` | `medium` | Russian yougame thread on router-level MAC change via OpenWrt UCI to evade Vanguard VAN 152/9003 detection. |
| 1698 | <https://yougame.biz/threads/378293/> | `eac-reverse` | `ru` | `high` | yougame.biz Russian thread on EAC-related kernel reverse engineering (EacJumpThunk / EOS sys). |
| 1699 | <https://yougame.biz/threads/378376/> | `hwid-spoof` | `ru` | `medium` | YouGame.biz Russian thread on spoofer tooling for EAC-protected games. |
| 1700 | <https://yougame.biz/threads/379706/> | `kernel-driver-dev` | `ru` | `high` | yougame.biz Russian thread releasing kWalk source — stealth R/W via manual page table walk and MDL remap with zero-offset auto-resolver on Win 21H2+. |
| 1701 | <https://yougame.biz/threads/380831/> | `fortnite-direct` | `ru` | `high` | yougame.biz Russian forum thread on Fortnite cheats/spoofers with .sys driver reversal content. |
| 1702 | <https://yougame.biz/threads/393562/> | `hwid-spoof` | `ru` | `high` | yougame.biz vendor thread for Xernel kernel HWID spoofer from $6 supporting EAC/BattlEye/Ricochet/VAC on Fortnite/Rust/EFT/Apex. |
| 1703 | <https://yougame.biz/threads/398164/> | `mac-spoof` | `ru` | `medium` | YouGame.biz source-code thread by hex_cat on in-place NDIS_MINIPORT_BLOCK patching to defeat EAC/BE OID miniport MAC queries. |
| 1704 | <https://yougame.biz/threads/399953/> | `fortnite-direct` | `ru` | `high` | yougame.biz Russian forum thread on Fortnite cheats or spoofer driver reversal. |
| 1705 | <https://yougame.biz/threads/42423/> | `byovd-kernel` | `ru` | `high` | yougame.biz Russian thread on EAC vs DSE bypass explaining why g_CiOptions/CiValidateImageHeader patching is detected via PsLoadedModuleList. |
| 1706 | <https://yougame.biz/threads/52281/> | `vanguard-reverse` | `ru` | `medium` | YouGame.biz Part 1 guide on Valorant HWID bypass using BIOS mods and MAC change for Vanguard. |
| 1707 | <https://yougame.biz/threads/55252/> | `eac-reverse` | `ru` | `high` | yougame.biz thread on bypassing external EAC and BattlEye via Windows address sanitization abuse (kernel pool + TlsGetValue hook). |
| 1708 | <https://yougame.biz/threads/79667/> | `tpm-spoof` | `ru` | `medium` | Russian yougame thread on bypassing TPM 2.0 for Vanguard on unsupported Windows 11 via ACPI ID spoofing and a custom driver. |
| 1709 | <https://zadeyo.com/blog/fortnite-cheating-community-reddit-discord> | `fortnite-direct` | `en` | `high` | Zadeyo 2026 writeup mapping Fortnite cheating communities across subreddits, Discords, vendor hubs, and EAC status bots. |
| 1710 | <https://zdnet.co.kr/view/?no=20220208073300> | `fortnite-direct` | `ko` | `high` | Korean ZDNet article quoting Tim Sweeney on EAC kernel driver incompatibility with Steam Deck custom kernel. |
| 1711 | <https://zelenka.guru/> | `cheat-market` | `ru` | `medium` | Zelenka/Lolz Russian forum root — cheat and account marketplace. |
| 1712 | <https://zelenka.guru/threads/2635523/> | `fortnite-direct` | `ru` | `high` | Zelenka/Lolz Russian forum thread in Fortnite cheats subforum. |
| 1713 | <https://zelenka.guru/threads/3314660/> | `offset-dumper` | `ru` | `medium` | Zelenka thread on dumping Stalcraft via Scylla + KsDumper on Win11 with driver AC bypass yielding partial results. |
| 1714 | <https://zenn.dev/53able/articles/909da05b24cd98> | `meta-tool-reference` | `ja` | `off-topic` | Zenn post on SkillSpector static-analysis/YARA/taint gate for vetting external Agent Skills. |
| 1715 | <https://zenn.dev/anko/articles/ctf-crypto-commonkey> | `obfuscation-crypto` | `ja` | `off-topic` | Zenn CTF crypto writeup on symmetric-key ciphers (AES/etc.) and well-known attacks. |
| 1716 | <https://zenn.dev/btc/articles/240403_static_analysis> | `misc-off-scope` | `ja` | `low` | Japanese Zenn article: beginner Android APK malware static-analysis walkthrough. |
| 1717 | <https://zenn.dev/k41531/articles/e80544bee1f4e1> | `byovd-kernel` | `ja` | `medium` | Zenn blog on mhyprot2.sys Genshin anti-cheat driver abused by ransomware with PoC references. |
| 1718 | <https://zenn.dev/kakuremi/articles/nvidia-rtx-spark-consumer-pc-impact-2026> | `misc-off-scope` | `ja` | `off-topic` | Zenn blog on NVIDIA RTX Spark consumer PC impact in 2026, unrelated to anti-cheat. |
| 1719 | <https://zenn.dev/mapellion/articles/975fa2f8150ae5> | `meta-tool-reference` | `ja` | `low` | Zenn practitioners' guide on fuzzing tool selection and ASan crash analysis. |
| 1720 | <https://zenn.dev/musoukun/articles/0598eb29952c74> | `vanguard-reverse` | `ja` | `medium` | Zenn blog on Rust/Tauri build failures caused by Riot Vanguard kernel anti-cheat locking build artifacts. |
| 1721 | <https://zenn.dev/nomuraya/articles/52e546432fb98402f368> | `game-reversing-general` | `ja` | `medium` | Zenn Japanese technical article covering game reversing or anti-cheat research topic. |
| 1722 | <https://zenn.dev/s_ryuuki/articles/e65af482a789cf> | `generic-anticheat` | `ja` | `medium` | Zenn mirror of Unity anti-cheat/anti-reverse memo with OWASP MSTG references. |
| 1723 | <https://zenn.dev/sigma_tom/scraps/ab31835116c04d> | `misc-off-scope` | `ja` | `low` | Japanese Zenn scrap on fuzzing tools and ASan crash analysis for practitioners. |
| 1724 | <https://zenn.dev/sosawa/articles/5184b506f9e927> | `generic-anticheat` | `ja` | `medium` | Zenn blog post with Unity mobile game anti-cheat / anti-reverse engineering memo referencing OWASP MSTG. |
| 1725 | <https://zenn.dev/the_art_of_nerd/articles/a0b8aa4ada58fe> | `generic-anticheat` | `ja` | `low` | Zenn beginner Android APK malware analysis walkthrough. |
| 1726 | <https://zenn.dev/topics/riotgame?order=recent> | `vanguard-reverse` | `ja` | `low` | Zenn tag index page listing Riot Games/Vanguard-related posts. |
| 1727 | <https://zh-hans.martincid.com/technology-zh-hans/%E3%80%8A%E5%A0%A1%E5%9E%92%E4%B9%8B%E5%A4%9C%E3%80%8B%E7%99%BB%E9%99%86linux%EF%BC%8Csteam-deck%E4%BB%8D%E8%A2%AB%E6%8E%92%E9%99%A4%E5%9C%A8%E5%A4%96> | `fortnite-direct` | `zh-cn` | `medium` | Simplified Chinese news article on Fortnite coming to Linux with EAC, noting Steam Deck support. |
| 1728 | <https://zhexcheats.com/en/blog/game-hacking-guides/hwid-spoofer-explained> | `hwid-spoof` | `en` | `medium` | ZhexCheats explainer on how HWID spoofers work. |
| 1729 | <https://zhuanlan.zhihu.com/p/137295546> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu comparison of 10 anti-cheat systems including NetEase Yidun, Tencent ACE, BattlEye, Vanguard, EAC and Ricochet with privacy concerns. |
| 1730 | <https://zhuanlan.zhihu.com/p/144074942> | `vanguard-reverse` | `zh-cn` | `medium` | Zhihu blog on Riot Vanguard kernel-mode driver, CPU hardware access and privacy double-edge. |
| 1731 | <https://zhuanlan.zhihu.com/p/1891078628521006985> | `dma-hardware` | `zh-cn` | `medium` | Zhihu blog on Vanguard forcing IOMMU to kill SATA/NVMe DMA firmware cheats. |
| 1732 | <https://zhuanlan.zhihu.com/p/1894838706248070025> | `dma-hardware` | `zh-cn` | `medium` | Zhihu article explaining why DMA cheats bypass CPU/OS read paths and leave no trace on the target machine. |
| 1733 | <https://zhuanlan.zhihu.com/p/1894875368692880003> | `eac-reverse` | `zh-cn` | `medium` | Zhihu post on empty-folder trick to bypass Apex EAC missing-driver.sys check after updates. |
| 1734 | <https://zhuanlan.zhihu.com/p/1908145934229045455> | `dma-hardware` | `zh-cn` | `medium` | Zhihu long-form article on DMA cheat implementation and EAC considerations. |
| 1735 | <https://zhuanlan.zhihu.com/p/1908538962965959739> | `vanguard-reverse` | `zh-cn` | `medium` | Zhihu Q&A-style evaluation of Vanguard anti-cheat effectiveness, stability and privacy. |
| 1736 | <https://zhuanlan.zhihu.com/p/1918633588649342183> | `ace-tencent-reverse` | `zh-cn` | `medium` | Zhihu RE walkthrough of Tencent ACE architecture: libtersafe.so, device fingerprint, Frida detection and tersafe/TssSDK strings. |
| 1737 | <https://zhuanlan.zhihu.com/p/1928440509224943693> | `vanguard-reverse` | `zh-cn` | `medium` | Zhihu blog on Valorant CN server contrasting Vanguard vs Tencent ACE permission scopes. |
| 1738 | <https://zhuanlan.zhihu.com/p/1934280699009021005> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu vendor comparison of BattlEye, PunkBuster, Ricochet and EAC kernel-mode anti-cheat approaches. |
| 1739 | <https://zhuanlan.zhihu.com/p/1936875371514556687> | `eac-reverse` | `zh-cn` | `medium` | Zhihu breakdown of EAC plus EA Javelin kernel-level anti-cheat, noting Javelin blocked 33M attempts. |
| 1740 | <https://zhuanlan.zhihu.com/p/1936882303386223578> | `cheat-detection-research` | `zh-cn` | `medium` | Huorong analysis exposing CS2 R0Guard anti-cheat as a VMProtected backdoor trojan. |
| 1741 | <https://zhuanlan.zhihu.com/p/1952160427959117454> | `kernel-driver-dev` | `zh-cn` | `medium` | Zhihu reverse-engineering writeup of PUBG Android ARM64 kernel cheat using manual page-table walk and ioremap_cache to bypass ptrace/procmem. |
| 1742 | <https://zhuanlan.zhihu.com/p/1960387114236621499> | `ace-tencent-reverse` | `zh-cn` | `medium` | Zhihu blog on Tencent ACE + Qualcomm Snapdragon X partnership for PC game security. |
| 1743 | <https://zhuanlan.zhihu.com/p/1974916977001784027> | `hwid-spoof` | `zh-cn` | `adjacent` | Zhihu blog on Microsoft blocking Windows digital activation HWID submission via legacy-upgrade channel. |
| 1744 | <https://zhuanlan.zhihu.com/p/1977472998815597053> | `hwid-spoof` | `zh-cn` | `adjacent` | Zhihu blog explaining HWID activation tools exploiting Win7/8 to 10 upgrade loophole being blocked by MS. |
| 1745 | <https://zhuanlan.zhihu.com/p/1986461990638593303> | `vanguard-reverse` | `zh-cn` | `medium` | Zhihu blog discussing Riot Vanguard kernel scan locking Valve Deadlock files causing crashes. |
| 1746 | <https://zhuanlan.zhihu.com/p/1987574884507854321> | `dma-hardware` | `zh-cn` | `medium` | Zhihu news post on Delta Force security team and police arresting 12 in a 4M RMB DMA cheat ring. |
| 1747 | <https://zhuanlan.zhihu.com/p/2001351754537787620> | `eac-reverse` | `zh-cn` | `medium` | Zhihu column article on EAC driver troubleshooting or cheat context (Chinese). |
| 1748 | <https://zhuanlan.zhihu.com/p/2010523781911835204> | `dma-hardware` | `zh-cn` | `medium` | Zhihu blog post on DMA hardware cheat principles and detection techniques (dual-PC+FPGA arch, hardware blacklist/mapping-block detection). |
| 1749 | <https://zhuanlan.zhihu.com/p/2013358434666440694> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu article on anti-cheat / cheat-scene technical analysis (follow-up to the DMA detection writeup). |
| 1750 | <https://zhuanlan.zhihu.com/p/2020072504723517711> | `fortnite-direct` | `zh-cn` | `high` | Zhihu blog covering FNCS Asian champion Sekosama DQ for teaming cheat with $15k prize revoked. |
| 1751 | <https://zhuanlan.zhihu.com/p/2020588019992805466> | `dma-hardware` | `zh-cn` | `high` | Zhihu article deep-diving DMA hardware cheat principles, dual-PC+FPGA architecture, and detection via hw blacklist/mapping-block at 99.6% @ 2ms. |
| 1752 | <https://zhuanlan.zhihu.com/p/2036014959386177982> | `hwid-spoof` | `zh-cn` | `adjacent` | Zhihu blog: Microsoft Activation Scripts MAS technical manual covering gatherosstate.exe HWID generation and GenuineTicket.xml flow. |
| 1753 | <https://zhuanlan.zhihu.com/p/2041519435278800009> | `ace-tencent-reverse` | `zh-cn` | `medium` | Zhihu blog on Tencent's pre-boot anti-cheat mode catching DMA cheat configurations before game start. |
| 1754 | <https://zhuanlan.zhihu.com/p/2052716025804862938> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu Zhiwuyouxue article on Ring0 driver-based anti-cheat bypassing Ring3 restrictions and defeating debug bypass. |
| 1755 | <https://zhuanlan.zhihu.com/p/2057878543766500653> | `eac-reverse` | `zh-cn` | `low` | Zhihu end-user troubleshooting guide for SCUM EasyAntiCheat uninstall/reinstall via EasyAntiCheat_Setup.exe. |
| 1756 | <https://zhuanlan.zhihu.com/p/2060386846107084666> | `eac-reverse` | `zh-cn` | `low` | Zhihu troubleshooting post on Apex EAC vs Microsoft PC Manager ahflt.sys conflict and 5E/ACE platform conflicts. |
| 1757 | <https://zhuanlan.zhihu.com/p/2060786293886474086> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu analysis of AI-based anti-cheat and rwProcMem Android kernel-driver cheat example. |
| 1758 | <https://zhuanlan.zhihu.com/p/2062189056428193411> | `eac-reverse` | `zh-cn` | `low` | Zhihu end-user guide for Elden Ring EAC (小蓝熊) crash and white-screen anti-cheat prompt fixes. |
| 1759 | <https://zhuanlan.zhihu.com/p/2065096533909959474> | `eac-reverse` | `zh-cn` | `low` | Zhihu end-user guide fixing Elden Ring EAC prompt via easyanticheat_eos_setup.exe repair. |
| 1760 | <https://zhuanlan.zhihu.com/p/2067662580009771587> | `dma-hardware` | `zh-cn` | `medium` | Zhihu article on DMA cheat injection and anti-cheat detection. |
| 1761 | <https://zhuanlan.zhihu.com/p/2069476841719608856> | `vanguard-reverse` | `zh-cn` | `medium` | Zhihu piece contrasting Valorant Vanguard with Tencent ACE permission-scope on the CN server. |
| 1762 | <https://zhuanlan.zhihu.com/p/2072018644821872785> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu blog comparing 10 mainstream anti-cheat systems including ACE, BattlEye, Vanguard, EAC, Ricochet with privacy analysis. |
| 1763 | <https://zhuanlan.zhihu.com/p/2079097149074191669> | `ace-tencent-reverse` | `zh-cn` | `low` | Zhihu blog comparing Android packer brands including Tencent ACE/TP using a 233乐园 sample. |
| 1764 | <https://zhuanlan.zhihu.com/p/2084320872245076268> | `eac-reverse` | `zh-cn` | `high` | Zhihu article on VRChat EAC reversing / DMA cheat context. |
| 1765 | <https://zhuanlan.zhihu.com/p/2085505235427054668> | `vanguard-reverse` | `zh-cn` | `medium` | Zhihu blog about Intel IBOT binary-patching optimization triggering Vanguard anti-cheat, now limited to single-player. |
| 1766 | <https://zhuanlan.zhihu.com/p/2094875351163970711> | `hwid-spoof` | `zh-cn` | `adjacent` | Zhihu blog on Windows/Office activation principles with gatherosstate HWID algorithm reversed for offline generation. |
| 1767 | <https://zhuanlan.zhihu.com/p/2100989600634352874> | `ace-tencent-reverse` | `zh-cn` | `medium` | Zhihu blog on limiting Tencent SGuard64.exe disk scan rate to reduce SSD wear. |
| 1768 | <https://zhuanlan.zhihu.com/p/2106073795492631992> | `eac-reverse` | `zh-cn` | `high` | Zhihu article on VRChat / EAC DMA-based cheat approach. |
| 1769 | <https://zhuanlan.zhihu.com/p/33826775> | `generic-anticheat` | `zh-cn` | `low` | Older Zhihu column article on anti-cheat/EAC context (Chinese). |
| 1770 | <https://zhuanlan.zhihu.com/p/367904883> | `dma-hardware` | `zh-cn` | `medium` | Zhihu blog on evolution from DMA cheats to OBS capture-card cheats using AI skeleton models for FPS games. |
| 1771 | <https://zhuanlan.zhihu.com/p/419135593> | `eac-reverse` | `zh-cn` | `low` | Zhihu end-user guide for Apex post-update EAC folder-delete plus Steam file-verify fix. |
| 1772 | <https://zhuanlan.zhihu.com/p/453557622> | `dma-hardware` | `zh-cn` | `medium` | Zhihu column post deep-diving DMA cheat architecture. |
| 1773 | <https://zhuanlan.zhihu.com/p/468142244> | `dma-hardware` | `zh-cn` | `medium` | Zhihu deep-dive on DMA cheat hardware stack. |
| 1774 | <https://zhuanlan.zhihu.com/p/472720641> | `eac-reverse` | `zh-cn` | `low` | Zhihu end-user troubleshooting for War Thunder EAC service and whitelist startup errors. |
| 1775 | <https://zhuanlan.zhihu.com/p/472893102> | `eac-reverse` | `zh-cn` | `low` | Zhihu end-user fix guide for Apex Legends EAC driver-loaded-but-missing-file error via Repair Service. |
| 1776 | <https://zhuanlan.zhihu.com/p/481515394> | `dma-hardware` | `zh-cn` | `medium` | Zhihu overview of DMA cheats in FPS/MOBA games with shared enemy coordinate sharing across teammates. |
| 1777 | <https://zhuanlan.zhihu.com/p/546877394> | `cheat-dev-general` | `zh-cn` | `medium` | Zhihu article covering cheat injection fundamentals. |
| 1778 | <https://zhuanlan.zhihu.com/p/58252065> | `vanguard-reverse` | `zh-cn` | `low` | Zhihu blog: Valorant Vanguard crash/error troubleshooting with hardcore optimization tips. |
| 1779 | <https://zhuanlan.zhihu.com/p/626065235> | `ace-tencent-reverse` | `zh-cn` | `medium` | Zhihu blog on ACE 3.0 2000-machine test reporting 98.7% recognition with 12-24h gap on AI cheats. |
| 1780 | <https://zhuanlan.zhihu.com/p/638803954> | `dma-firmware` | `zh-cn` | `medium` | Zhihu investigative piece on 60B RMB cheat industry with DMA firmware disguised as GPU/NIC/printer devices. |
| 1781 | <https://zhuanlan.zhihu.com/p/643144544> | `generic-anticheat` | `zh-cn` | `medium` | Zhihu article on non-driver FPS cheats plus kernel-driver file/process hiding and countermeasures. |
| 1782 | <https://zhuanlan.zhihu.com/p/659873746> | `ace-tencent-reverse` | `zh-cn` | `medium` | Zhihu blog on Tencent ACE at GDC 2025 showcasing AI-driven anti-cheat and cognitive intervention framework. |
| 1783 | <https://zhuanlan.zhihu.com/p/693963994> | `eac-reverse` | `zh-cn` | `medium` | Zhihu column post on EAC driver issues or reversing (Chinese). |
| 1784 | <https://zhuanlan.zhihu.com/p/763448314> | `dma-hardware` | `zh-cn` | `low` | Zhihu legal-POV blog arguing DMA physical memory reads do not constitute computer intrusion under Chinese law. |
| 1785 | <https://zhuanlan.zhihu.com/p/90926505> | `vanguard-reverse` | `zh-cn` | `low` | Zhihu blog on Valorant VAN error-code fixes after the 8.15 patch. |

---

## Explicitly Rejected as Trash

The following patterns were present in the Ahmia `/onions/` dump and/or clearnet research and were dropped during audit:

- **DeepMarket SEO clones** using `cheat`/`crack` vanity prefixes — actual content is carding/drug market (`cheat2z…`, `cheatpsa…`, `cheathl…`, `crackyiz…`, `crack4u…`, `cracke3dd…`).
- **Hacker-for-hire services** keyword-stuffing "game hacking tools" — generic social-engineering offers (`hacks2ibtd…`, `crack3jjn…`, `cheatgptr…`, `bypass2vpm…`, `csk74dkk…`).
- **BreachForums + credential-leak mirrors** (`breached26t…`, `breach5wma…`, `breachdbs…`, `breached4w…`) — no game-cheat subforums.
- **Account markets** — Revolut/PayPal only, not Fortnite accounts (`accountb57…`, `accounhyz…`, `accountmwy…`, `accoumtb…`).
- **SEO keyword-spam networks** — "EXTREME", "PERFECT", "INTERRACIAL", "ACCOUNTS WIKI" clones.
- **v2-deprecated onions** (Tor retired v2 in Oct 2021) — `nichank62kpkrxvg.onion`, `xsstorweb56srs3a.onion`, `fb2lib3argrtulnw.onion`.
- **Generic hacking forums with zero game-cheat overlap** — CheatGPT (hacker AI bot), DarkNetArmy forums, Blender coin mixer.
- **Search engines + directory indexes** — Ahmia search, DuckDuckGo, Torch, Submarine, Phobos, Haystak, dark.fail (listed as utility only, not scope).
- **Privacy services** — ProtonMail, Whonix, Tor Project, SecureDrop, Wikipedia, Sci-Hub, Library Genesis (off-scope).
- **tor2web ebook library fragments** — `fb2lib3argrtulnw.onion.ly/media/bookz/*` (completely off-topic).
- **Round-2 SEO/hire-a-hacker findings** — `uc*`, `guid*`, `r6s*`, `rust*`, `phan*`, `perf*`, `accou*`, `inter*`, `ext*`, `oe*` prefix vanity onions returned only SEO spam and coin mixers; zero relevance.

---

## Artifacts on Disk

```
C:\Users\user\Downloads\Claude\Claude\Workspace\\
├── FINDINGS.md                      ← this file (master synthesis)
├── FORTNITE_EAC_RESEARCH_FINAL.txt  ← prior plain-text consolidation (predecessor of this file)
├── links.txt                        ← 5-wave original URL compendium (1,801 unique URLs)
├── ahmia_onions_dir_full.txt        ← raw 13,689 v3 .onion addresses from Ahmia /onions/
├── onion_crawl.txt                  ← per-onion Tor-crawl report (title, body, errors)
├── onion_summary.txt                ← reachability buckets from the crawl
└── onion_addresses.txt              ← probed + discovered v3 addresses
```

Grep helpers:

```bash
# Find all Chinese kanxue/52pojie threads about EAC
grep -iE 'kanxue|52pojie' links.txt | grep -iE 'eac|easyanticheat'

# Find all DMA references across all waves
grep -iE 'dma|kmbox|pcileech|makcu|leetdma' links.txt

# Filter the raw onion dump by game-related prefix
grep -iE '^(cheat|hack|crack|fortn|hwid|aimb|dread|xss)' ahmia_onions_dir_full.txt
```

---

## Technical Appendix

### Dread Access Gate (Observed Behavior)

1. Fresh HTTPS GET to new address returns HTTP 200, 8,240 B, title "dread Access Queue".
2. Response sets a `dcap` cookie.
3. Page HTML carries meta-refresh — the queue auto-forwards when user's slot clears.
4. After passing the queue, automated clients lacking Tor Browser's full JS/canvas fingerprint receive:

   ```
   403 DDOS filter killed your path.
   (You probably sent too many requests at once).
   Not calling you a bot, bot, but grab a new identity and try again.
   ```

5. Tor Browser interactive sessions pass through in 30–60 seconds; raw `requests` sessions do not.

### Ahmia Endpoints (Observed Behavior)

| Endpoint | Non-JS Behavior | Useful? |
|----------|-----------------|---------|
| `/` | 200, 4,735 B, homepage shell | No |
| `/search/?q=…` | 302 → `/` (for non-JS clients) | No (JS-gated) |
| `/onions/` | 200, 1,095,606 B, raw list of 13,689 v3 addresses | **Yes** — scrape-friendly |
| `/stats/` | 404 | No |
| `/blacklist/` | 200 — Ahmia's own abuse-material ban list | Filter OUT of any sweep |

### Tor Crawl Hit Rate (Empirical)

- Round 1: 303 / 400 live (75.75%)
- Round 2: 37 / 49 live (75.5%)
- Known-good addresses that missed this session: Haystak, Phobos, Submarine, Deep Search, Torch-new, dark.fail, archive.today, tor.taxi, Sci-Hub, LibGen, XSS.is v3, Exploit.in v3, NZ.gg, `paste2vljv…`, `s7clinmo…`, Tor Project main onion itself.
- All above are publicly documented as live; it's circuit-roulette. Build fresh sessions, retry 3–5 times with hour-spaced attempts across different circuits.

### Classifier Workflow Stats

- Agents run: 73 (parallel, cap 16 concurrent)
- URLs classified: 1799
- Post-dedupe unique: 1785
- Relevance breakdown: adjacent=85, high=414, low=395, medium=791, off-topic=100

---

*This document is reproducible from the artifacts on disk. The classifier verdicts JSON and all crawl logs remain in place.*
