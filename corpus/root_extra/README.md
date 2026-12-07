# Loose research-root files — gap-close pass

Stragglers from the local research root that didn't fit the main corpus
subdirs by theme. Each subdir here groups them by kind. Nothing is
duplicated with the main corpus — these are genuine additions found in
the final filename audit.

| Subdir | Count | What's in it |
|-|-:|-|
| `callbacks/` | 7 | Per-callback evidence boundary dossiers (bugcheck / image-notify / object / process-notify / registry / thread-notify callbacks + the IOCTL `0x22E04B` boundary note). Current-build (driver `0x6AFBE7DD`) findings. |
| `svc/` | 4 | Service-side state dumps: composer output, error-report state, event-ID map, event-variant chain. |
| `sections/` | 2 | Section-sync-cap arithmetic + evidence. |
| `live_sessions/` | 2 | Live-session dossiers from 2026-12-06: dynamic forensic sweep + ETW analysis. |
| `network/` | 1 | Network-policy feed audit. |
| `driver_sig/` | 4 | Driver signature scans: full / hypervisor-full / new-hit-disasm / securekernel-full. Current-build driver `0x6AFBE7DD`. |
| `misc/` | 2 | ADLL_B2_TARGETED (focused anti-cheat DLL dossier), ERRRPT_WRITER_SURFACE (error-report writer surface audit). |
| `obj/` | 11 | PoC compile intermediates (`*.obj`) from the research-root rebuild. Kept so you can diff against your own build-tree. |

## Reading order

For kernel-surface gap analysis, start in `callbacks/` — each dossier is
the current-build boundary condition for one callback family. These are
the *"what trips which trip-wire at build 0x6AFBE7DD"* answers.

For loader / spoofer work, `driver_sig/` is the signature-scan family
the driver runs across hypervisor + securekernel; mimic the fingerprint
or stay outside the scan surface.

For service-side evidence (what the user-mode service composes before
posting to the backend), `svc/` has the composer output + event map.

## Why `obj/`

The eleven `.obj` files are leftover compile outputs from the PoC
rebuild chain (hook.obj / trampoline.obj / hde64.obj / injector.obj /
ioctl_logger.obj / buffer.obj / adll_d_breakpoint.obj + the four
`*_layout_check.obj` sanity-sized stubs). They are not needed to rebuild
the PoCs — `poc/*/build.bat` regenerates them — but they are kept here
so a reader can check that *our* intermediates match *theirs* if they
suspect a toolchain drift between the published PoC sources and the
objects we linked from.
