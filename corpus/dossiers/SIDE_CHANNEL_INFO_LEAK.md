# EAC Side-Channel and Defender Info-Leak Surface (META8)

**Date:** 2026-12-05
**Scope:** RDTSC/RDPMC timing and performance-counter behavior beyond basic anti-debug.
**Primary evidence:** `HYPERVISOR_DETECTION_SURFACE.md`.

## 1. Timing surfaces

- Driver native `.text`: **32 RDTSC** sites + **1 RDTSCP** site.
- bdll native `.text`: **31 RDTSC** sites + **1 RDTSCP** site.
- VMP sections contain hundreds more timing instructions (driver Sec7: 576 RDTSC).
- Representative native pairs:
  - `0x14002D358` + `0x14002D398` — 0x40-byte-spaced RDTSC pair.
  - `0x1400780F4` + `0x140078120` + `0x140078148` + `0x140078154` — self-timing loop.
- User-mode service avoids raw RDTSC and uses `QueryPerformanceCounter` / `NtQueryPerformanceCounter`.

**Interpretation:** EAC measures execution time around privileged operations (`CPUID`, `INVD`, VM exits) to detect single-stepping, hypervisor interception, and instrumentation. It does not expose these measurements to callers; they feed internal suspicion scoring.

## 2. Performance-counter surface

- Driver has **13 native RDPMC** sites, concentrated at `0x14019700x..0x1401973A1`.
- VMP sections contain **69** RDPMC sites.
- RDPMC allows user/kernel code to read hardware performance counters without an MSR syscall.

**Interpretation:** EAC can use counter deltas to detect abnormal cache/branch behavior from instrumentation or side-channel tooling. The exact counter indices are inside VMP handlers and are not currently devirtualized.

## 3. Info-leak assessment

| Surface | Leaks to attacker? | Notes |
|---|---|---|
| RDTSC results | No direct leak | Used internally for timing comparisons. |
| RDPMC results | No direct leak | Counter indices and results stay inside the driver. |
| Timing side effects | **Yes, weak** | A caller can measure EAC scans and infer when checks run. |
| Shared memory / named pipe | **Potential** | `Global\EasyAntiCheat_EOSBin` and pipe ACLs determine whether other processes can observe telemetry. Needs live DACL capture (G028). |
| ETW-TI events | No public leak | Events are consumed by the driver, not emitted for callers. |

## 4. Attack implications

- A cheat can use timing spikes to detect active scan windows, but this is noisy and server-side correlation remains.
- RDPMC-based counter checks may detect cache-timing side-channel tools; avoiding them requires not touching measured memory regions during checks.
- No evidence of EAC leaking raw HWID or telemetry through timing alone.

## 5. Remaining work

- Recover RDPMC counter indices via devirt of the `0x14019700x` cluster.
- Capture the DACL of `Global\EasyAntiCheat_EOSBin` and the EAC named pipe to assess local info-leak risk.
- Dynamic timing trace if scan-window prediction becomes a research goal.

## References

- `HYPERVISOR_DETECTION_SURFACE.md` §3a, §8.
- CounterLeak (RDPMC side-channel research): https://arxiv.org/pdf/2310.04192
