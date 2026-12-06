# EAC IOCTL Dispatcher — VMPLift Devirtualization Result

**Date:** 2026-12-05
**Target:** `EasyAntiCheat_EOS.sys` (SHA256 `3EABCFE9…C5D2B`)
**VMENTER:** `0x140433822`
**Seed:** `0x8686BA577AE3B6A8`

## Result

VMPLift's Unicorn path now completes **27 VM steps** and reaches a top-level `ret`.

Previous behavior:
- NoVmp failed immediately on the newer VMENTER format.
- VMPLift chain stopped after 2 handlers because it skipped the unnamed VMP section and stopped on helper `ret` / external native calls.

Current behavior:
- Full path traced from `0x140433822` through the VMP dispatcher and back to `0x140001000` (`ret`).
- Output: `extract/vmplift_ioctl_dispatcher/vip_trace.txt` and `.json`.

## Toolchain fixes applied

1. **Stripped-section support** — `util.cpp` treats empty section names as VMP payload sections.
2. **Realistic r12 VM context** — `vip_context.cpp` maps a VM heap and seeds the VMENTER seed + dispatcher base (`image_base + 0x3DC3`).
3. **Call-depth tracking** — helper `ret` no longer terminates the trace; only top-level return does.
4. **External native bridges** — `call [rsp+8]` is skipped in the offline image so the VM trace continues.

## Verified path

```
0x140433822 → 0x141B8236C → 0x14044A070 → 0x141F675F3 → 0x14038D51D
→ 0x14043E891 → 0x141D53128 → 0x14040772C → 0x1414E8928
→ 0x14042058D → 0x1418A2371 → 0x1403A06C4 → 0x141D0E795
→ 0x1403D8A26 → 0x140EA3788 → 0x14039FFCB → 0x1429DE376
→ 0x1403BB9AF → 0x140A984F5 → 0x14038D643 → 0x14038D691
→ 0x1403D18DA → 0x14021629D → 0x14040CC9A → 0x1415A8EEC
→ 0x14047FC5B → 0x140001000 (ret)
```

## What this proves

- The IOCTL dispatcher is a threaded-code VM program with rolling per-handler keys.
- The VMENTER seed and dispatcher base are sufficient to follow one concrete path.
- Computed indirect jumps resolve correctly once the VM context is initialized.

## What remains

- **Semantic classification of each handler.** VMPLift currently classifies most steps as generic `xfer`; it does not yet recover C-level operations.
- **Input-dependent paths.** The current path is one concrete execution. Other IOCTL codes require seeding the IRP/IO_STACK_LOCATION state that selects them.
- **Full devirtualization.** This is a successful path trace, not a complete C reconstruction.

## Reproduce

```bash
export PATH="/c/Users/user/AppData/Local/Microsoft/WinGet/Packages/BrechtSanders.WinLibs.POSIX.UCRT_Microsoft.Winget.Source_8wekyb3d8bbwe/mingw64/bin:$PWD/extract/tools/VMPLift/build:$PATH"
./extract/tools/VMPLift/build/vmp-lift.exe lift EasyAntiCheat_EOS.sys \
  --vmenter 0x140433822 --max-handlers 1000 --mode chain \
  --out-dir extract/vmplift_ioctl_dispatcher
```
