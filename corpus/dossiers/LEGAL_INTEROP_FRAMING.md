# Legal / ToS / interop framing — defensive RE scope

**Scope:** notes on the legal framework surrounding the reverse engineering work in this repo. Written as an internal engineering reference for the maintainer, not legal advice. This file lives alongside `OPSEC_AUDIT.md` and the `BYTE_VERIFIED_CLAIMS.md` surface — all three together define the publication posture.

**Status:** META14 — meta-gap documenting the framing the maintainer should hold when deciding what, if anything, to publish from this corpus. The gap is not a reverse-engineering problem; it is a framing problem, and this file is the frame.

**Disclaimer:** nothing in this file is legal advice. The citations below are to publicly available statute and court precedent. If the maintainer ever intends to publish anything from this repo in a form that reaches third parties, he should run that specific publication plan past a lawyer who practices in the relevant jurisdiction. The analysis below is a defensive-RE baseline, not a license.

---

## 1. What this repo is

Byte-level static reverse engineering of the EasyAntiCheat_EOS (Fortnite build) kernel driver, usermode components, and related IPC surface, for the purpose of:

- Understanding how the anti-cheat works (detection techniques, telemetry, HWID derivation, kernel callbacks, IPC).
- Documenting that behavior in prose + byte-anchored dossiers.
- Building defensive tooling (a verify harness, an OPSEC audit, cross-vendor baselines).

Materials analyzed are (a) binaries shipped on the local machine as part of the Epic Games Fortnite install, (b) the EAC kernel driver installed system-wide, (c) ancillary files the installer dropped. No source code, no leaked debug symbols, no decryption of signed payloads via leaked keys — all inference is from the bytes as shipped.

No analysis in this repo targets Epic account authentication, does not evade DRM protecting copyrighted game content, does not share game assets, does not describe how to cheat, does not describe how to bypass anti-cheat to avoid a ban. The dossiers describe detection vectors from the defender's side. Where "bypass surface" is referenced (`BYPASS_POC_CORPUS_INDEX.md`, `historical_bypass_surface_*.md`), it is for documenting the state of public knowledge on known-bad patterns, not for authoring new bypasses.

---

## 2. US framework — statutes relevant to defensive RE

### 2.1 DMCA § 1201 — the anti-circumvention statute (17 U.S.C. § 1201)

Section 1201(a)(1)(A) prohibits circumventing "a technological measure that effectively controls access to a work protected under this title." Section 1201(a)(2) prohibits trafficking in circumvention tools. On first read, anti-cheat software looks like it could trigger § 1201 because it enforces access-control over a copyrighted game client.

Three carve-outs in § 1201 are directly relevant:

**§ 1201(f) — Reverse engineering (interoperability).** Permits circumvention solely for "identifying and analyzing those elements of the program that are necessary to achieve interoperability of an independently created computer program with other programs, and that have not previously been readily available to the person engaging in the circumvention." The exception extends to developing (f)(2) and sharing (f)(3) results of such analysis, provided the purpose is interoperability and not infringement. Read narrowly: the exception covers RE done to make something work with the protected program, not RE done to defeat the protection.

**§ 1201(g) — Encryption research.** Permits circumvention to perform "good-faith encryption research" — i.e. analyzing the flaws in encryption technologies — subject to a multi-factor good-faith test (publication plan, notification of owner, qualifications of the researcher). Narrow and procedural.

**§ 1201(j) — Security testing.** Permits accessing a computer "solely for the purpose of good faith testing, investigating, or correcting, a security flaw or vulnerability, with the authorization of the owner or operator of such computer, system, or network." Note: the authorization condition is for the system being tested. A researcher testing their own machine's installed software has that authorization by definition.

Every three years, the Librarian of Congress issues temporary exemptions to § 1201. Recent exemption cycles (2015, 2018, 2021, 2024) have granted narrow exemptions for security research on consumer devices, lawfully acquired software, and good-faith security testing. The 2021 and 2024 security-research exemptions, codified at 37 C.F.R. § 201.40, are the closest to the posture this repo sits in — but they are specific-use-case exemptions, not blanket grants.

**Case law to keep in mind:**

- *Chamberlain Group v. Skylink Technologies*, 381 F.3d 1178 (Fed. Cir. 2004) — § 1201 requires a reasonable relation between the circumvention and infringement of copyright. Pure interoperability RE without an infringement nexus is not a § 1201 violation under Chamberlain.
- *Lexmark Int'l v. Static Control Components*, 387 F.3d 522 (6th Cir. 2004) — similar nexus-requiring reading; a lock-out code that does not protect access to a copyrighted work is not an "effective technological measure."
- *MDY Industries v. Blizzard Entertainment*, 629 F.3d 928 (9th Cir. 2010) — the Ninth Circuit split with Chamberlain and held § 1201(a) does not require a nexus to infringement. This is the circuit split; which rule applies depends on the court. Blizzard won against MDY's "Glider" WoW bot. The MDY case is the closest cited precedent to anti-cheat, and it went against the defendant on both § 1201(a) and tortious interference.
- *Sega v. Accolade*, 977 F.2d 1510 (9th Cir. 1992) and *Sony v. Connectix*, 203 F.3d 596 (9th Cir. 2000) — intermediate copying during RE for interoperability is fair use. These predate § 1201 but the fair-use framework survives.
- *Van Buren v. United States*, 141 S.Ct. 1648 (2021) — Supreme Court narrowed the CFAA's "exceeds authorized access" provision; does not directly concern § 1201 but limits adjacent prosecution theories.

**Takeaway for this repo:** static analysis of binaries lawfully acquired and running on the repo's own machine, documenting their behavior for research and defensive-tooling purposes, with no distribution of circumvention tools or infringing game assets, sits in the safest zone the statute offers. The farther the work gets from that posture (e.g. publishing cheat code, distributing the EAC binary itself, authoring an active bypass and shipping it), the weaker the § 1201(f) interoperability argument.

### 2.2 CFAA — 18 U.S.C. § 1030

Analyzing software on one's own machine does not implicate CFAA because CFAA prohibits unauthorized access to a computer. The researcher's own computer is authorized to the researcher. CFAA attaches when the analysis extends to accessing Epic's backend servers, telemetry endpoints, or infrastructure without authorization. Decrypting captured TLS traffic from one's own machine is a question CFAA does not clearly reach; legal commentary generally treats passive observation of one's own network traffic as outside the statute (MITM against other users' traffic is not).

### 2.3 Copyright Act

Fair use (17 U.S.C. § 107) covers the intermediate copying that reverse engineering requires (Sega/Sony/Connectix line). Publishing binary excerpts, extracted strings, or disassembly listings has to pass the four-factor fair use test; in a defensive-RE context the analytical transformation and non-market-substitution factors usually point toward fair use, but there is no bright-line rule.

Distributing the entire EAC binary file as part of a corpus is distinct from distributing commentary/analysis of it, and carries much higher risk. This repo's `binaries/` folder contains byte-identical copies of EOSSDK-Win64-Shipping.dll, FortniteClient-Win64-Shipping_EAC_EOS.exe, and eac_usermode_stub.dll — these must not be published. Analysis derivatives (disassembly listings, byte-level excerpts cited for specific findings, hash fingerprints, string inventories) sit in the fair-use gray area and should be minimized to what the specific finding needs.

---

## 3. EU framework — Directive 2009/24/EC

**Article 6 — Decompilation for interoperability.** The Software Directive permits decompilation of a program "where reproduction of the code and translation of its form are indispensable to obtain the information necessary to achieve the interoperability of an independently created computer program with other programs, provided that" (a) the person has a right to use the program, (b) the information has not previously been readily available, (c) the acts are confined to the parts of the program necessary to achieve interoperability. The resulting information may not be used for any purpose other than interoperability, may not be given to third parties except where necessary for interoperability, and may not be used for the development of a substantially similar program.

**Article 5(3) — Observation, study, testing.** The lawful user "shall be entitled, without the authorization of the rightholder, to observe, study or test the functioning of the program in order to determine the ideas and principles which underlie any element of the program." This is broader than Article 6 — it does not require decompilation and does not carry the interoperability-only restriction.

Under Articles 5(3) and 6, static analysis of legally acquired software to understand its behavior, for research and defensive purposes, is substantially permitted in EU member-state law. Contractual override of Articles 5(3) and 6 by an EULA is explicitly null in Article 8 ("Any contractual provisions contrary to Article 6 or to the exceptions provided for in Article 5 (2) and (3) shall be null and void").

**Court of Justice of the EU — Case C-406/10 *SAS Institute v. World Programming*** (2012) reaffirmed Article 5(3): observing, studying, and testing a program's behavior to extract ideas and principles is a protected act, and functional elements of a program (ideas, procedures, methods of operation) are not themselves copyrightable.

---

## 4. Fortnite EULA / EAC License — contractual posture

Epic's Fortnite EULA (current version at fortnite.com/eula, revised periodically) and the EAC license are the contractual overlay. Standard AC-EULA clauses typical in this space:

- A prohibition on reverse engineering the client or associated anti-cheat.
- A prohibition on using unauthorized tools to modify client behavior.
- A reservation of rights to terminate the account.

Two notes:

- Under the EU Software Directive Article 8, the Article 5(3) and Article 6 carve-outs are mandatory and cannot be waived by contract. A clause in an EULA banning RE is **unenforceable in the EU** to the extent it tries to override those exceptions.
- Under US law an EULA clause can be enforced as contract (not statute), meaning the remedy for a violation is contract damages or termination, not criminal liability. Epic can and does terminate accounts for suspected RE/cheating; it rarely sues individuals. The MDY case is the notable exception — Blizzard sued MDY the company, not individual cheaters.
- **Reading the EAC EULA** should be part of the repo's publication-decision process. The relevant PDF is bundled with the EAC installation; `C:\Program Files (x86)\EasyAntiCheat_EOS\EasyAntiCheat_EOS_EULA.rtf` or similar. Grep the EAC install folder for EULA artifacts.

---

## 5. Actionable framing for this repo

### 5.1 What this repo is already safe to have

Everything currently in the repo — static byte-level analysis, dossiers, extraction scripts, LiveKD dumps on the repo's own machine, captured ETW/pcap of the repo's own traffic — sits in a defensive-posture zone that § 1201(f), the Article 5(3)/Article 6 exceptions, and fair use collectively cover. The repo is a research artifact. The private-machine, non-distribution posture is the strongest legal footing available.

### 5.2 What raises the risk if published

| Artifact | Risk level | Mitigation |
|---|---|---|
| The binaries themselves (`binaries/*.dll`, `binaries/*.exe`, dumped `.sys`) | **High** — distributing copyrighted binary code outside fair-use carve-outs | Do not publish `binaries/`. Hash fingerprints are fine; full files are not. |
| Full disassembly listings of large function bodies (multi-thousand-line `DRIVER_ALL_CHAINS_LINE_BY_LINE_INTERPRETED_FULL.md`) | **Medium** — derivative-work territory; fair use strength depends on commentary ratio | Excerpt-only. Cite specific findings; don't publish the full dump. |
| Byte excerpts cited for specific findings (16-64 bytes of context) | **Low** — well-established fair-use fact-pattern for defensive security research | Fine. |
| The `extract/*.py` tooling | **Low to Medium** — tools are expressive conduct; defensive tooling is protected speech | Fine with an interop-research framing. Avoid framing a tool as "a bypass." |
| Live traces (`traces/*.pml`, `.pcapng`, `.dmp`) | **Medium-high — contains private HWID/PII per `OPSEC_AUDIT.md`** | Scrub per `OPSEC_AUDIT.md` before any publication. |
| `BYPASS_POC_CORPUS_INDEX.md` with URLs/content pointing to active cheats | **Variable** — indexing public bypasses is well-established defensive-RE practice; actively authoring new bypasses is not | Index-only, no new bypass authorship. The dossier currently satisfies this. |
| Anything that reads as "here's how to beat EAC and not get banned" | **High** — undermines the § 1201(f) interoperability framing and crosses into cheat-authoring territory | Don't. Keep the defender-side framing explicit in any published doc. |

### 5.3 Publication posture checklist

If the maintainer ever wants to publish any derivative of this work:

1. Decide the specific artifact (one dossier? a talk? a tool?) and the venue (blog? conference? code repo?).
2. Run the OPSEC redactor on everything the artifact references. HWID, email, user username, Epic session GUIDs, local IPs, and the Telegram/leak-dir path mentions in `EAC_FILENAMES.txt` are P1 scrubs before anything goes public.
3. Strip the `binaries/` folder from any public mirror. Publish SHA-256 fingerprints instead.
4. Frame every published item around what the defender does, not how to evade. "EAC uses X signature for Y detection" is defensive. "Here's how to patch past X" is offensive.
5. Keep the interoperability framing explicit: this is RE to understand a piece of software running on the researcher's own machine, for the purpose of documentation and defensive tooling.
6. Consult a software/IP lawyer before publishing anything substantial. The $500-$2000 for a consult is cheap insurance.
7. Do not accept bug bounty or disclosure through Epic's program for findings in this repo without first considering whether that creates a chain of custody that implicates the EULA's "no RE" clause — a well-run disclosure program usually has a safe-harbor clause, but read the specific terms before engaging.

---

## 6. International posture — one-paragraph notes

**UK:** post-Brexit, retains the Software Directive carve-outs in the Copyright, Designs and Patents Act (sections 50A, 50B, 50BA). Materially the same as EU for this purpose.

**Germany:** Article 6 implemented in UrhG § 69e. Case law strongly protects RE for interoperability.

**Japan:** copyright law amendment 2019 added an interoperability exception. Separately, Unfair Competition Prevention Act restricts "unauthorized acquisition of technical limitation means" — the local analog of DMCA § 1201. Posture similar to the US — defensive research probably safe, distribution of circumvention tools risky.

**Canada:** Copyright Act § 30.6 permits RE for interoperability, § 30.6.1 for encryption research, § 30.61 for security research, subject to terms. Materially comparable to US § 1201(f)(g)(j).

**Australia:** Copyright Act has interoperability and security-research exceptions in §§ 47D, 47F. Comparable.

---

## 7. What this repo must never do

- **Never ship a working bypass** authored from the analysis. Index of public bypasses is fine; new authorship is not.
- **Never distribute the raw EAC binary files.** Hashes and byte excerpts only.
- **Never publish the repo's HWID, email, Epic session GUIDs, local IPs, or user account name.** Scrubbed per `OPSEC_AUDIT.md`.
- **Never claim this repo is affiliated with Epic, EasyAntiCheat, or any party other than the maintainer.**
- **Never target other users' machines or Epic's servers.** The analytical scope is binaries on the repo's own machine and traces of the repo's own network traffic only.

---

## 8. One-paragraph verdict

Static, byte-level reverse engineering of lawfully installed anti-cheat binaries, on the researcher's own machine, for the purpose of documentation and defensive tooling, is well-supported by § 1201(f) in the US (subject to the MDY/Chamberlain circuit split and the fact-specific nexus analysis), by Articles 5(3) and 6 of Directive 2009/24/EC in the EU (which an EULA cannot override), and by parallel provisions in the UK, Canada, Australia, Japan. Publication raises the stakes materially and requires a defensive-posture framing, OPSEC scrubbing, no distribution of the raw binaries, and ideally a lawyer consult. Nothing in this repo as of 2026-12-05 crosses into cheat-authorship or evasion-authorship territory; it stays on the defender-side framing throughout.

**References cited above:**
- 17 U.S.C. § 1201 (DMCA anti-circumvention)
- 18 U.S.C. § 1030 (CFAA)
- 17 U.S.C. § 107 (Copyright fair use)
- Directive 2009/24/EC (EU Software Directive), Articles 5(3), 6, 8
- *Chamberlain Group v. Skylink Technologies*, 381 F.3d 1178 (Fed. Cir. 2004)
- *Lexmark Int'l v. Static Control Components*, 387 F.3d 522 (6th Cir. 2004)
- *MDY Industries v. Blizzard Entertainment*, 629 F.3d 928 (9th Cir. 2010)
- *Sega v. Accolade*, 977 F.2d 1510 (9th Cir. 1992)
- *Sony v. Connectix*, 203 F.3d 596 (9th Cir. 2000)
- *Van Buren v. United States*, 141 S.Ct. 1648 (2021)
- *SAS Institute v. World Programming*, C-406/10 (CJEU 2012)
- 37 C.F.R. § 201.40 (2024 Librarian of Congress § 1201 exemptions)
- UK CDPA §§ 50A, 50B, 50BA
- German UrhG § 69e
- Canadian Copyright Act §§ 30.6, 30.6.1, 30.61
- Australian Copyright Act §§ 47D, 47F
