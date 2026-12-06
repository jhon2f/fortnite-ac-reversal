# EasyAntiCheat (EOS) — kernel driver teardown

Notes from statically reverse engineering the Easy Anti-Cheat driver that ships with the Epic Online Services build (the one you get bundled with a Rust install). This is a write-up about how a modern kernel-mode anti-cheat is put together and what it actually looks at — it is not a bypass, not a tool, and there are no binaries in this repo. See [Scope & ethics](#scope--ethics) at the bottom.

Most of this came out of the static image, with a couple of crash dumps to confirm the parts you can't see statically. Where something is confirmed I say so; where it's inferred from imports and the general shape of the thing, I say that too. The hashes, cleartext strings, and PE facts behind the claims are collected in [EVIDENCE.md](EVIDENCE.md). Two small scripts let you reproduce them on your own copy: [`tools/pe_triage.py`](tools/pe_triage.py) for the PE layout (single import, the high-entropy blob) and [`tools/indicator_scan.py`](tools/indicator_scan.py) for the indicator strings.

## The moving parts

EAC/EOS isn't one binary, it's four that talk to each other:

- **Service / bootstrap** (`...EOS.exe`, x86, LocalSystem) — installs and hardens its own service, validates certificates, runs TPM attestation, ships telemetry. This one isn't packed and reads cleanly in IDA.
- **Kernel driver** (`...EOS.sys`, x64, ~40 MB) — the ring-0 component, where most of the interesting detection lives. Almost entirely virtualized (more below).
- **In-game module** (`easyanticheat_x64.eac`) — the user-mode, per-frame scanner. Pulled from a CDN at runtime and mapped into the game process. On disk it's fully encrypted (entropy 8.00), so there's nothing to read statically until it's unpacked in memory. Out of scope here.
- **The game** itself, linked against the EOS SDK.

They coordinate over named shared sections and events (`Global\EasyAntiCheat_EOS*`) plus a private device with a randomized name, driven by a single IOCTL.

## The driver is basically a VM

Two things jump out the moment you open the `.sys`:

1. It has exactly **one** static import: `FltRegisterFilter` from FLTMGR. Every other kernel call it makes — Ps/Ob/Cm/Mm/Zw/Ex/Io, all of it — is resolved at runtime by hash. So the usual "find the imported function and xref it" approach is dead on arrival; the names simply aren't in the binary.
2. Past a small ~2 MB `.text` there's a ~38 MB unnamed executable section sitting at ~6.5 entropy. That's not code you disassemble linearly — it's bytecode plus handlers for a custom code-virtualization protector. Same idea as VMProtect, home-grown.

Conceptually the VM works the way these usually do: a context-save spills the register state into a guest register file, a dispatcher reads the next handler and jumps to it, and the constants that drive control flow are "whitened" so that where you go next is a deterministic function of a running token and constants baked into the image. Deterministic means recoverable — but only with real emulation work, which is the whole point of the design.

Net effect: the *surface* is visible statically — the single import, the section layout, cleartext strings, the trust tables. The detection logic itself is behind the VM and only comes out through emulation or by catching the driver live.

## What the driver watches — kernel callbacks

Confirmed from a live crash dump (read with Volatility), the driver registers the usual ring-0 notification surface:

- **Process-create / thread-create / image-load** notify routines — new processes with their command lines and parents, remote-thread injection into the game, and every DLL/driver that maps in (unsigned, manual-mapped, blacklisted).
- **Registry callback** — watches keys, including guarding its own service keys.
- **DbgPrint callback** — a cheap kernel-debugger tell.
- **Two bugcheck-reason callbacks** — and this is the nice one: on a BSOD they scrub the module's pages out of the crash dump, specifically so you *can't* just crash the machine and recover the decrypted module from the dump.
- **IOCTL handler** on the private device — the ring-3 ↔ ring-0 command channel.

One honest caveat. Every one of those callbacks early-outs on a runtime "is EAC active" flag. In a purely static image that flag is zero, so you can see the callback exists and what it reaches for, but the exact thresholds — which process fields it reads, which command lines it cares about — need a real process behind them. You can't learn what it checks about a process without a process; that's a limit of static analysis, not of tooling.

## Detecting hypervisors and VMs

A large slice of the virtualized logic is anti-VM. The primitives are the classic ones, run by a coordinator that first reads the CPUID hypervisor-present bit and then fans out to individual probes:

- **CPUID exit timing** — time `cpuid` (which normally forces a VM-exit) against a plain `rdtsc`/`rdtsc` baseline at raised IRQL. A hypervisor makes `cpuid` disproportionately expensive.
- **MSR write-back check** — write a modified value to an MSR and read it straight back; a hypervisor that intercepts that MSR gives itself away when the write doesn't stick.
- **Descriptor red pill** — `sidt` / `sgdt` to see where the IDT/GDT base ended up, since plenty of hypervisors relocate them.
- **RDTSCP core-id coherence** — an inconsistent core id across reads hints at vCPU migration underneath.
- Lighter primitives on top: `xgetbv`, `rdpmc`, `smsw`, `str`.

None of this is novel — it's the standard virtualization-detection toolbox — but it's a useful catalogue of what a shipping anti-cheat actually bothers to implement, and how it stacks timing checks with architectural ones.

## Trust, and no trust — WinTrust in ring 0

Rather than trust the OS code-integrity verdict, the driver **carries its own copy of the WinTrust provider chain in kernel mode**: the Softpub / Authenticode action GUIDs, its own driver-policy callbacks, and a set of trusted roots (DigiCert, the Microsoft roots) read out of the registry certificate stores. It re-validates driver and module signatures itself, under a stricter policy than the box applies by default. That's the mechanism by which unsigned or self-signed drivers get flagged even on a system where Driver Signature Enforcement would otherwise be satisfied.

## Machine fingerprint

Cleartext format strings in the driver show the hardware id it assembles: MAC address, MBR disk signature, partition number, disk LUN. On the service side there's TPM attestation through the Microsoft Platform Crypto Provider. The attestation is the part that carries weight — the fingerprint is bound to the account through a TPM quote, so the individual pieces have to stay internally consistent to be believed.

## How this was analysed

Three angles, because no single one is enough:

- **Static** — IDA on the service EXE (clean) and on the driver (surface only), string and import triage, the trust and HWID tables.
- **Emulation** — stepping the driver's virtualized entry to recover the constants the protector bakes in, up to the point its anti-emulation logic starts spinning.
- **Crash dump** — a live Rust+EAC bugcheck read with Volatility, which is what actually *confirmed* the callback set instead of leaving it inferred.

The recurring lesson: static analysis honestly gets you maybe a third of the behaviour. The rest is deliberately behind the VM, the encrypted module, and the hash-resolved imports, and only a live or faithfully reconstructed context gives it up.

## Scope & ethics

This is educational security research into anti-cheat internals — the same territory as conference talks and academic papers on the subject.

- **No binaries, databases, or dumps** are in this repo. Nothing proprietary is redistributed; reproducing any of it needs your own legitimately obtained install.
- It's a description of *how the protection works*, not a way around it. There is nothing here about evading detection or building a cheat.
- Reverse engineering third-party software can be limited by its licence and by local law, and the interoperability/analysis carve-outs (for example EU Directive 2009/24/EC Art. 6) are narrow. Know the rules where you are.

Build-specific names, offsets, and constants are left out on purpose — they drift between versions and they aren't the interesting part. The interesting part is the shape of the thing.
