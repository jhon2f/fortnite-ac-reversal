# EAC — MASTER per-function role index

Every function in every binary, categorized by:
1. **Known anchor** — if we have a confirmed semantic name
2. **Primary auto-label** — rule-based classification
3. **Size + call pattern** — for unlabeled functions

---

## driver (5602 functions)

### Known semantic anchors (25)

- **`0x1400012f0`** (222B, 3 callers) — TLV variant writer outer dispatch
- **`0x140001340`** (?B, ? callers) — TLV variant writer inner (bitmap-gated)
- **`0x140004ef0`** (?B, ? callers) — telemetry TLV serializer for msg class 0x176
- **`0x140005360`** (?B, ? callers) — write_u8
- **`0x1400053f0`** (?B, ? callers) — write_u32 v2
- **`0x1400054a0`** (?B, ? callers) — bounded write_u32
- **`0x1400055d0`** (470B, 13 callers) — TLV type-header stamper (119-entry type table at rip+0x2ca0c6)
- **`0x140006010`** (240B, 11 callers) — bounded write_bytes with /GS
- **`0x140006600`** (251B, 3 callers) — bounded write_bytes
- **`0x14000bb97`** (10772B, 0 callers) — RFC1951 inflate decoder (10772B)
- **`0x14000da90`** (?B, ? callers) — inflate outer loop entry
- **`0x14000db50`** (?B, ? callers) — inflate inner body
- **`0x14001c5fc`** (703B, 0 callers) — SHA-1 impl (0x2bf bytes)
- **`0x1401737ce`** (2568B, 0 callers) — SHA-256 instance A (0xa08B)
- **`0x1402058f2`** (19905B, 0 callers) — LARGEST orchestrator (19905B, 49 direct calls) — top-level dispatcher candidate
- **`0x140243410`** (2549B, 0 callers) — SHA-256 instance B (0x9f5B)
- **`0x14027bdd0`** (30B, 76 callers) — __security_check_cookie (MSVC /GS, 30B, 76 callers)
- **`0x14027bf40`** (682B, 1300 callers) — __memmove_small (MSVC intrinsic, hottest: 1300x)
- **`0x14027c408`** (?B, ? callers) — __security_init_cookie
- **`0x14027c438`** (44B, 0 callers) — DriverEntry prologue
- **`0x14038d063`** (?B, ? callers) — VMP primary context prologue (serves 9191 handlers)
- **`0x14038d2b0`** (?B, ? callers) — VMP alternate context prologue (serves 2865 handlers)
- **`0x14038d559`** (?B, ? callers) — VMP XMM memcpy loop (16-byte stride)
- **`0x14038d576`** (?B, ? callers) — VMP primary dispatcher (jmp rbx)
- **`0x14038f00f`** (?B, ? callers) — VMP alternate dispatcher (jmp rbx)

### Auto-label distribution

| Label | Count | % |
|---|---|---|
| small-unknown | 4070 | 72.7% |
| unlabeled | 1057 | 18.9% |
| dispatch-table | 310 | 5.5% |
| trivial-getter | 70 | 1.2% |
| orchestrator | 32 | 0.6% |
| MSR-op | 26 | 0.5% |
| large-unlabeled | 12 | 0.2% |
| tiny-stub | 9 | 0.2% |
| thunk | 9 | 0.2% |
| sha-primitive | 3 | 0.1% |
| cpuid-fingerprint | 2 | 0.0% |
| hot-helper | 2 | 0.0% |

### Sample VAs per label (first 3)

- **small-unknown**: `0x140061e92, 0x140088ab6, 0x1400b5cd0` +4067 more
- **unlabeled**: `0x140001020, 0x1400010a0, 0x140001150` +1054 more
- **dispatch-table**: `0x14000aa94, 0x1400134c9, 0x1400153dd` +307 more
- **trivial-getter**: `0x1400129f2, 0x140012a48, 0x140012aed` +67 more
- **orchestrator**: `0x140026f10, 0x14002acb8, 0x140030c9e` +29 more
- **MSR-op**: `0x1400808bb, 0x14008091f, 0x14038d9e3` +23 more
- **large-unlabeled**: `0x14000bb97, 0x14001b184, 0x140046024` +9 more
- **tiny-stub**: `0x1402720fb, 0x1402723fb, 0x140276c60` +6 more
- **thunk**: `0x14027bdd0, 0x14039375c, 0x1403c5d09` +6 more
- **sha-primitive**: `0x14001c5fc, 0x1401737ce, 0x140243410`
- **cpuid-fingerprint**: `0x14025bc34, 0x140272010`
- **hot-helper**: `0x14027bf40, 0x14027c200`

---

## bdll (2894 functions)

### Known semantic anchors (16)

- **`0x180004550`** (?B, ? callers) — VMP memcpy wrapper → 0x180291f30
- **`0x1800045a0`** (?B, ? callers) — VMP memcpy wrapper variant → 0x180291f30
- **`0x180007e90`** (?B, ? callers) — VMP memcpy wrapper (larger) → 0x180291f30
- **`0x18000a9ee`** (?B, ? callers) — DllMain stub (returns TRUE)
- **`0x18000d322`** (703B, 0 callers) — SHA-1 impl (0x2bf bytes)
- **`0x1800d4ba4`** (2566B, 0 callers) — SHA-256 impl (0xa06 bytes)
- **`0x1800f4d14`** (21850B, 0 callers) — LARGEST b.dll orchestrator (21850B, 47 calls)
- **`0x18012ecfa`** (100B, 0 callers) — bounded memcpy w/ obf arithmetic preamble
- **`0x18023f0b3`** (330B, 0 callers) — xxHash64 main hash fn (330B)
- **`0x18023f2e0`** (343B, 0 callers) — xxHash64 variant (seed/long input, 343B)
- **`0x18023f460`** (59B, 1 callers) — xxHash64 short-input fast path (59B)
- **`0x18023f49b`** (170B, 0 callers) — xxHash64 per-lane update (170B)
- **`0x18023f545`** (42B, 0 callers) — xxHash64 finalize (42B)
- **`0x18023f570`** (248B, 0 callers) — xxHash64 secondary variant (248B)
- **`0x180291f30`** (1645B, 1345 callers) — MSVC CRT small memcpy jump table (1345x calls)
- **`0x1802925d0`** (904B, 1674 callers) — HOTTEST b.dll helper (1674x calls, 904B)

### Auto-label distribution

| Label | Count | % |
|---|---|---|
| unlabeled | 1588 | 54.9% |
| small-unknown | 722 | 24.9% |
| dispatch-table | 441 | 15.2% |
| trivial-getter | 55 | 1.9% |
| orchestrator | 35 | 1.2% |
| tiny-stub | 24 | 0.8% |
| large-unlabeled | 10 | 0.3% |
| thunk | 9 | 0.3% |
| xxHash64-primitive | 4 | 0.1% |
| sha-primitive | 2 | 0.1% |
| cpuid-fingerprint | 2 | 0.1% |
| hot-helper | 2 | 0.1% |

### Sample VAs per label (first 3)

- **unlabeled**: `0x180001000, 0x1800010f2, 0x1800011e6` +1585 more
- **small-unknown**: `0x18002d75c, 0x180043636, 0x18004365a` +719 more
- **dispatch-table**: `0x1800015dc, 0x180001928, 0x180002b02` +438 more
- **trivial-getter**: `0x1800cf7c5, 0x1801f2dd9, 0x1801f3063` +52 more
- **orchestrator**: `0x180002e6a, 0x180015fea, 0x18003d106` +32 more
- **tiny-stub**: `0x18022c860, 0x18022c862, 0x18022dda0` +21 more
- **large-unlabeled**: `0x18000bcfa, 0x180032cab, 0x18004d8f2` +7 more
- **thunk**: `0x180192dc0, 0x18022ddd0, 0x18022de00` +6 more
- **xxHash64-primitive**: `0x18023f0b3, 0x18023f2e0, 0x18023f49b` +1 more
- **sha-primitive**: `0x18000d322, 0x1800d4ba4`
- **cpuid-fingerprint**: `0x18022b980, 0x18023a0ea`
- **hot-helper**: `0x180291f30, 0x1802925d0`

---

## adll (689 functions)

### Known semantic anchors (8)

- **`0x1800473a0`** (?B, ? callers) — CreateThread call site (scanner thread spawn candidate)
- **`0x1800545aa`** (?B, ? callers) — PE EntryPoint = VM dispatcher (fires at DLL_PROCESS_ATTACH)
- **`0x18008f1b6`** (30718B, 0 callers) — pre-flight orchestrator (30718B, 425 calls, 7 IAT: LoadLibrary/GetModuleHandle/SetEnvVar/GetTempPath/CreateEvent/GetLastError/DeleteFile)
- **`0x18009bcae`** (?B, ? callers) — manual-map fn (OpenEventW×3 + OpenFileMappingW + MapViewOfFile)
- **`0x1800a22aa`** (6175B, 0 callers) — SHA-1 with X.509 chain parsing (6175B)
- **`0x1800e88a0`** (904B, 959 callers) — HOTTEST a.dll helper (959x calls, 904B) — likely MSVC CRT
- **`0x1800e8c60`** (1645B, 503 callers) — 2nd hottest a.dll (503x calls) — MSVC CRT variant
- **`0x18089efb0`** (?B, ? callers) — FNV-1a prime site (single — .rdata reference)

### Auto-label distribution

| Label | Count | % |
|---|---|---|
| unlabeled | 473 | 68.7% |
| dispatch-table | 133 | 19.3% |
| small-unknown | 29 | 4.2% |
| orchestrator | 17 | 2.5% |
| trivial-getter | 11 | 1.6% |
| tiny-stub | 8 | 1.2% |
| large-unlabeled | 7 | 1.0% |
| service-management | 3 | 0.4% |
| thunk | 2 | 0.3% |
| sync-primitive | 2 | 0.3% |
| hot-helper | 2 | 0.3% |
| sha-primitive | 1 | 0.1% |
| cpuid-fingerprint | 1 | 0.1% |

### Sample VAs per label (first 3)

- **unlabeled**: `0x180001000, 0x1800012e0, 0x180001520` +470 more
- **dispatch-table**: `0x180003734, 0x180003b1c, 0x180004462` +130 more
- **small-unknown**: `0x180003a24, 0x180046f38, 0x18008e946` +26 more
- **orchestrator**: `0x180007c08, 0x18000d566, 0x1800126e6` +14 more
- **trivial-getter**: `0x1800a6c99, 0x1800a6f28, 0x1800a7263` +8 more
- **tiny-stub**: `0x1800dbd70, 0x1800deafb, 0x1800dedfb` +5 more
- **large-unlabeled**: `0x180054f29, 0x18006ea61, 0x1800d5580` +4 more
- **service-management**: `0x18008ec70, 0x180097740, 0x1800a3d36`
- **thunk**: `0x180046f58, 0x1800cabe0`
- **sync-primitive**: `0x18008f1b6, 0x18009bb6e`
- **hot-helper**: `0x1800e88a0, 0x1800e8c60`
- **sha-primitive**: `0x1800a22aa`
- **cpuid-fingerprint**: `0x1800c88a0`

---

## svc (5236 functions)

### Auto-label distribution

| Label | Count | % |
|---|---|---|
| unlabeled | 2446 | 46.7% |
| tiny-stub | 1289 | 24.6% |
| small-unknown | 1256 | 24.0% |
| trivial-getter | 64 | 1.2% |
| orchestrator | 51 | 1.0% |
| dispatch-table | 44 | 0.8% |
| winsock-net-io | 17 | 0.3% |
| thunk | 13 | 0.2% |
| eac-identifier-user | 12 | 0.2% |
| service-management | 7 | 0.1% |
| registry-accessor | 7 | 0.1% |
| process-access | 6 | 0.1% |
| runtime-linking | 5 | 0.1% |
| crit-section-guarded | 4 | 0.1% |
| sync-primitive | 3 | 0.1% |
| crypto-api-user | 3 | 0.1% |
| anti-debug-check | 2 | 0.0% |
| virtual-memory-op | 2 | 0.0% |
| rdtsc-timing | 1 | 0.0% |
| error-path | 1 | 0.0% |
| file-io | 1 | 0.0% |
| hot-helper | 1 | 0.0% |
| large-unlabeled | 1 | 0.0% |

### Sample VAs per label (first 3)

- **unlabeled**: `0x401006, 0x401114, 0x4011a0` +2443 more
- **tiny-stub**: `0x401000, 0x401110, 0x401480` +1286 more
- **small-unknown**: `0x4010f1, 0x401180, 0x401266` +1253 more
- **trivial-getter**: `0x433550, 0x4342d0, 0x434dd0` +61 more
- **orchestrator**: `0x402106, 0x4035d7, 0x407a09` +48 more
- **dispatch-table**: `0x409049, 0x409543, 0x419cd4` +41 more
- **winsock-net-io**: `0x438cb0, 0x43937b, 0x43df93` +14 more
- **thunk**: `0x437cb2, 0x43da20, 0x4444b8` +10 more
- **eac-identifier-user**: `0x4179c6, 0x41cd40, 0x41f5ef` +9 more
- **service-management**: `0x41b106, 0x41ed00, 0x4284d6` +4 more
- **registry-accessor**: `0x41f44e, 0x4251e2, 0x42cce9` +4 more
- **process-access**: `0x41aa4c, 0x41c834, 0x424350` +3 more
- **runtime-linking**: `0x409920, 0x417546, 0x418a9f` +2 more
- **crit-section-guarded**: `0x43db3a, 0x43dd7a, 0x43e0f3` +1 more
- **sync-primitive**: `0x413d14, 0x424385, 0x424423`
- **crypto-api-user**: `0x461dd0, 0x465223, 0x465560`
- **anti-debug-check**: `0x46a4ae, 0x495f33`
- **virtual-memory-op**: `0x49f5c2, 0x49fb5d`
- **rdtsc-timing**: `0x416ed0`
- **error-path**: `0x41bb76`
- **file-io**: `0x424b95`
- **hot-helper**: `0x44c724`
- **large-unlabeled**: `0x484356`

---

## Cross-binary label totals

- **small-unknown**: 6077
- **unlabeled**: 5564
- **tiny-stub**: 1330
- **dispatch-table**: 928
- **trivial-getter**: 200
- **orchestrator**: 135
- **known-anchor**: 49
- **thunk**: 33
- **large-unlabeled**: 30
- **MSR-op**: 26
- **winsock-net-io**: 17
- **eac-identifier-user**: 12
- **service-management**: 10
- **hot-helper**: 7
- **registry-accessor**: 7
- **sha-primitive**: 6
- **process-access**: 6
- **cpuid-fingerprint**: 5
- **sync-primitive**: 5
- **runtime-linking**: 5
- **xxHash64-primitive**: 4
- **crit-section-guarded**: 4
- **crypto-api-user**: 3
- **anti-debug-check**: 2
- **virtual-memory-op**: 2
- **rdtsc-timing**: 1
- **error-path**: 1
- **file-io**: 1
