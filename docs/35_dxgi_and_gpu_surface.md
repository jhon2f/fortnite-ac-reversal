---
title: DXGI and GPU Surface
layer: user
status: final
last_updated: 2026-12-05
---

# DXGI and GPU Surface

## Overview

Every in-process visual cheat (ESP, chams, no-recoil shaders) eventually
touches the DirectX pipeline, and every hook on that pipeline is a
modification the integrity scanner can see. The DXGI/GPU surface is where
EAC's user-mode **memory-hash scanning** meets graphics: swapchain vtables,
`Present`/`ResizeBuffers` detours, and code-section integrity of
`dxgi.dll`/`d3d11.dll` and the game's own render modules. Local byte
evidence proves the scanner machinery; the DXGI-specific target list is
public-model (**[ext]**) and marked as such.

## Internals

### The scanner that covers this surface **[byte/emu]**

b.dll's VM executes 14,726 hash-deterministic MEM_HASH_SCAN chains (99.86%
of classified chains): read a memory region, mix through per-chain-unique
constants, emit a 64-bit fingerprint in VM context slot `[r12+0x198]`,
returned to a native comparator against reference tables
(`_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md`,
`_ALL_14845_HASH_EMPIRICALLY_VERIFIED.md`). Reads go through **106 direct
syscalls** (`BDLL_SYSCALLS.md`) — the scan does not traverse user-mode
hooks. Target selection is enumerated in
`DETECTION_memory_scan_targets.md`; kernel-side memory integrity is in
[./14_memory_integrity_scans.md](./14_memory_integrity_scans.md).

This machinery is exactly what a DXGI-hook check needs: a hooked
`IDXGISwapChain::Present` is either patched prologue bytes (hash mismatch)
or a swapped vtable pointer (pointer outside its module's `.rdata`/section
bounds) — both are read-and-compare operations.

### Public DXGI-hook detection model **[ext]**

1. **Vtable pointer sanity** — the swapchain object's vtable must point
   inside the owning module (`dxgi.dll`); a vtable relocated into heap or a
   foreign module is the classic "vtable swap" tell.
2. **Prologue integrity** — `Present`/`ResizeBuffers`/`CreateSwapChain`
   prologues hashed against reference; inline detours (jmp rel32 /
   `mov rax; jmp rax`) mismatch.
3. **IAT sanity** — the game's import thunks for `CreateDXGIFactory1` /
   `D3D11CreateDevice` must point into the real modules.
4. **Return-address checks** — a `Present` detour that tail-calls back must
   produce a sane call stack; return addresses outside loaded modules are a
   tell. (Public EAC/BE behavior; consistent with b.dll's thread-walk
   capabilities, not separately byte-proven here. **[ext/inf]**)
5. **Render-target anomaly** — pixel-level checks are generally *not* done
   client-side; pixel capture for verification is a backend/ban-review
   matter, not a live scan. **[ext]**

### GPU-adjacent fingerprinting

The DXGI surface doubles as a hardware-fingerprint source: adapter
description, LUID, and driver version via `IDXGIAdapter` enumeration are
stable per-machine values usable in the HWID composite — see
[./42_hwid_fingerprinting.md](./42_hwid_fingerprinting.md). The CPUID probe
side of that composite is byte-verified per-binary
(`DETECTION_hardware_fingerprint.md`); the DXGI-adapter contribution is
public-model **[ext]**.

## Detection Vectors

| Vector | Mechanism | Tier |
|---|---|---|
| Patched `Present`/`ResizeBuffers` prologue | MEM_HASH_SCAN chains over code sections | **[emu]** (chain class) + **[ext]** (target choice) |
| Swapped swapchain vtable | pointer-bounds compare against module extents | **[ext]** |
| Hooked dxgi/d3d11 IAT in game | IAT-entry vs. export-address compare | **[ext]** |
| Foreign module in DXGI call path (injected overlay) | loader-list census + hash scans, see [./32_process_environment_scans.md](./32_process_environment_scans.md) | **[byte]** (census) |
| Callers with return addresses outside known modules | stack-walk class checks | **[ext]** |

## Known Bypass Surface (historical/public)

Conceptual only:

- **Hookless drawing** — external overlay with its own swapchain (no game
  pipeline touch at all); moves detection to
  [./34_overlay_and_window_detection.md](./34_overlay_and_window_detection.md). **[ext]**
- **Kernel/DMA pixel readback** — read game memory for ESP data and draw on
  a second PC; nothing in the DXGI path is modified. The dominant public
  end-state; countered server-side, not in DXGI. **[ext]**
- **Mid-function / IAT-less hook placement** (hooking a callee, using
  shadow vtables that alias real pages) — public escalation ladder; answered
  by widening scan targets and pointer-bounds checks. **[ext]**
- **Hook-restore cycling** (unhook during scans) — races the randomized
  scan scheduler; publicly considered dead against modern cadence. **[ext]**

## References

- Local corpus (byte-verified): `_ALL_CHAINS_ANTICHEAT_PURPOSE_FINAL.md`,
  `_ALL_14845_HASH_EMPIRICALLY_VERIFIED.md`, `BDLL_SYSCALLS.md`,
  `DETECTION_memory_scan_targets.md`, `DETECTION_hardware_fingerprint.md`
- Cross-links: [./14_memory_integrity_scans.md](./14_memory_integrity_scans.md),
  [./34_overlay_and_window_detection.md](./34_overlay_and_window_detection.md),
  [./42_hwid_fingerprinting.md](./42_hwid_fingerprinting.md),
  [./31_usermode_hooks.md](./31_usermode_hooks.md)
- Public background: Microsoft DXGI docs
  <https://learn.microsoft.com/windows/win32/direct3ddxgi/d3d10-graphics-programming-guide-dxgi>;
  UnknownCheats DirectX/ESP sections (local archive `more ac/`)
