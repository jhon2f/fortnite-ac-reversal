# docs/ — numbered reading order

The numbered set is the structural reference. Each doc covers one subject
to the floor — architectural claim, byte evidence, detection vector,
historical bypass surface, references. The new flat notes under
`research/` are where the material was first written up; the numbered
docs are the version that holds across build drops.

Reading paths:

- **Fast tour (first-time reader):** `00_glossary.md` → `01_reading_order.md`
  → `10_architecture_overview.md` → `30_usermode_module_layout.md` →
  `41_ban_taxonomy.md`.
- **Kernel only:** `10` → `11_driver_load_and_init.md` → `12` → `13` →
  `14` → `15` → `16` → `17` → `18` → `19` → `20` → `21` → `22` → `23`.
- **User-mode only:** `30` → `31_usermode_hooks.md` → `32` → `33` → `34` →
  `35` → `36` → `37` → `38` → `39`.
- **Detection surface:** `12` + `14` + `22` + `30` + `31` + `34` + `41` +
  `46_unknowncheats_thread_catalog.md`.
- **Bypass surface (historical / public):** `23` + `44` + `52_linux_eac_v2_port_surface.md`.

## The map

| Range | Scope |
|-|-|
| `00`, `01` | Meta — glossary, reading order |
| `10` – `23` | Kernel: driver load, callbacks, handles, memory scans, DSE / HVCI, hypervisor detection, PatchGuard, TSC, cert chain, physical memory, IOCTL, module integrity, historical bypass surface |
| `24` – `29` | Kernel (deep): murmur fmix64 dispatch, splitmix64 clustering in `b.dll`, direct-syscall table, IOCTL handler walk, minifilter altitude table, per-thread context table |
| `30` – `38` | User mode: module layout + hooks, env scans, input integrity, overlay/window, DXGI / GPU, launcher + service, EOS SDK, UE5 anti-tamper |
| `39` | Telemetry channel (DataRouter + libcurl + Schannel) |
| `40` – `42` | Backend: verdict pipeline, ban taxonomy, HWID |
| `43` – `44` | User-mode: BattlEye coexistence, historical user-mode bypass surface |
| `45` | References + BYOVD CVE map |
| `46` – `49` | UnknownCheats thread catalog, full EOSSDK export walk, launcher strings + 62 `error_*` keys, VMP/Themida coverage map |
| `50` – `55` | Nov 2026 additions: EAC module CDN + on-wire module format, EAC-EOS binary internals fresh reversal, Linux EAC v2 port surface, external research index + MCP RE tooling, Fortnite backend client surface, Fortnite backend fork sprawl + endpoint drift |

Every numbered doc follows the same five-section contract (Overview,
Internals, Detection Vectors, Known Bypass Surface (historical / public),
References) with YAML front-matter pinning the sample binaries each
claim is derived from.
