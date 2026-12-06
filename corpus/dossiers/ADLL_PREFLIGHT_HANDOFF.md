# adll Preflight -> bdll Handoff Boundary (Stage 57)

> **AUDIT NOTE (2026-12-04):** The "~34 MB of encrypted payload" description of adll .data below is superseded by `CORRECTIONS_V2.md` V2-1: .data is not transformed at load (runtime-vs-disk diff 0.8%, mostly BSS/init). See `_AUDIT_REPORT.md`.

adll (preflight loader, 36.4 MB, VMP, 627 chains fully devirted) is manual-mapped by the launcher **before** the kernel driver and bdll come fully online.  It runs environment-check preflight tests then hands control off to the bdll agent.  This document identifies the exact handoff boundary.

## 0.  Executive summary

- **Primary handoff site**: `0x1800920fd` (inside the preflight orchestrator `0x18008f1b6`) makes a direct `CALL 0x18009bb6e` into the manual-map handoff function.
- **Manual-map vehicle**: `Global\EasyAntiCheat_EOSBin` 96 MiB named section (created by `EasyAntiCheat_EOS.exe` service, mapped into the game process by adll) - **NOT** a self-decompressed blob.
- **Magic gate**: `*(DWORD*)mapped XOR r15d == 0x9b9bdcd5` at `0x18009beef`.  Fails -> adll aborts.
- **Decompression path (secondary)**: 9 Oodle decompress dispatchers exist (Stage 14), but preflight only reaches them *after* MapViewOfFile - i.e., they decompress b.dll sections *from the shared section*, not from adll's own .rdata.
- **Entry-point jump**: After mapped header is parsed, control passes to the relocator (next function up the call chain), which applies Oodle to each section and finally `call`/`jmp`s into the decompressed bdll agent entry.

## 1.  Counts

- Handoff candidates    : **2**
- Oodle decompress sites: **1**
- Indirect jmp-reg sites: **13**
- rip-rel blob sources  : **435** (unique VAs loaded from .rdata/.data in preflight scope)
- Pool target VAs       : **88**
- Preflight callees     : **37**
- MAGIC gate hits (0x9b9bdcd5): **3**

## 2.  Handoff candidate sites

| # | kind | caller fn | call site | dispatcher | role | blob src | dest | notes |
|---:|---|---|---|---|---|---|---|---|
| 1 | shared_mem_mapview | `0x18008f1b6` | `0x1800920fd` | `0x18009bb6e` | OpenFileMappingW+MapViewOfFile+magic-check | Global\\EasyAntiCheat_EOSBin (named section, 96 MiB) | mapped view ptr (ctx->p_mapped_view = ctx+0xE0) | Primary a.dll <-> svc handshake. OpenFileMappingW @ 0x18009BEA2, MapViewOfFile @ 0x18009BED1, magic XOR-check (0x9b9bdcd5) @ ~0x18009BEEF. After return the orchestrator reads the mapped bdll image header. |
| 2 | oodle_decompress | `0x18008f1b6` | `0x18008f7ba` | `0x18007e860` | oodle-decompress (pool_reads=1) | - | - | Oodle dispatcher of 63331B invoked from preflight 0x18008f1b6. |

## 3.  Oodle decompressor dispatchers reachable from preflight

The 24 Oodle dispatchers from Stage 14 (ADLL_OODLE_DISPATCHER_DEEP.md) were cross-referenced against every direct-call edge inside the preflight call graph.  Below are the dispatchers reached directly from any preflight function.

| dispatcher VA | role | size | pool_reads | invocations in preflight |
|---|---|---:|---:|---:|
| `0x18007e860` | decompress | 63331 | 1 | 1 |

## 4.  Oodle call-site detail (first 40)

| # | caller fn | call site | dispatcher | role | nearest rip-rel blob src |
|---:|---|---|---|---|---|
| 1 | `0x18008f1b6` | `0x18008f7ba` | `0x18007e860` | decompress | - |

## 5.  Indirect jump sites in the handoff function + orchestrator

Total within scope: **0**

| caller fn | jmp site | operand | reg hint |
|---|---|---|---|

## 6.  Full preflight -> handoff chain

```
  0x18008f1b6   preflight_orchestrator (Stage14 L0, 30718B, 48 branches, 45 calls)
  0x180004462   preflight step 1  (seed-hash probe, 645B)
  0x18007e860   preflight step 2  (GetSystemTimeAsFileTime path, 63331B)
  0x180034dc0   preflight step 3  (LoadLibrary modules, 25480B)
  0x18008f1b6   orchestrator continues after env probes
  0x1800920fd   DIRECT CALL -> 0x18009BB6E : MANUAL-MAP HANDOFF
  0x18009bb6e   shared-section open, MapViewOfFile, magic-check
  0x18009bea2   OpenFileMappingW("Global\EasyAntiCheat_EOSBin")
  0x18009bed1   MapViewOfFile -> mapped view ptr
  0x18009beef   XOR magic check: *mapped ^ obf_key == 0x9b9bdcd5
  0x18009bf22   read mapped header / entry table / per-section keys
  0x18009bf35   header hdr_val_A
  0x18009bf51   header hdr_val_B
  0x18009c122   offset computation
  0x18009c184   offset computation
  0x18009c1a8   GetLastError -> ctx->err
  0x18009c2a5   second-pass seed read from [rsp+0x48]
  0x1800a0b7d   end of manual-map function; control returns to orch
  (next)     orch then dispatches into bdll via the mapped header's entry table (follow-up relocator) - most likely via an Oodle-decompress dispatcher applied to each section of the mapped bdll image
```

## 7.  Source blob sanity

No single `.rdata`/`.data` static blob in adll holds the bdll image.  adll's `.data` is ~34 MB of encrypted payload serving its own VMP handler-chain tables; the 24 Oodle dispatchers reference the codec pool at `0x1821d0500` (table of strings/handlers), not a compressed bdll binary.  Therefore the bdll image **arrives via the `Global\EasyAntiCheat_EOSBin` shared section**, not out of adll's own data.

## 8.  Most likely handoff VA

**`0x1800920fd`** - the direct `CALL 0x18009bb6e` inside the preflight orchestrator.  This is the deterministic preflight -> manual-map boundary.  Everything above it is environment probing; everything below it is bdll loading.
