# Extra EAC binaries (gap-close pass)

Three additional EAC binaries that were in the local research root
alongside the five main EAC artifacts already in `corpus/binaries/`.
Each is < 100 MB so they ship direct (no chunk split).

| File | Size | SHA256 | What it is |
|-|-:|-|-|
| `EasyAntiCheat.packed_1.dll` | 36,403,128 B | `28b0756d2be21386ae826511deafec906976cf7e10db6e34856ad3b863ecd6e7` | Alternate packed EasyAntiCheat.dll copy (duplicate filename on disk disambiguated with `_1`); same build cohort as the main `EasyAntiCheat.dll` already in `corpus/binaries/` |
| `EasyAntiCheat_EOS.dll` | 24,245,760 B | `c4d06ee450c2770588416228a5692265c68e9ae7cb199b19c19c8af8784b5dc0` | EOS-build client-side DLL variant (user-mode companion to the `_EOS.exe` launcher) |
| `EasyAntiCheat_EOS.sys` | 46,171,808 B | `3eabcfe97e8a2bde0b3db1ab1645c66c8183f053588699d3409d93d2235c5d2b` | EOS-build kernel driver variant — the `.sys` form of the driver (driver image signed for CI PnP load) |

## Why these are separate from `corpus/binaries/`

`corpus/binaries/` holds the five primary artifacts the analysis dossiers
reference by name (driver `0x6AFBE7DD`, EOS launcher, etc.). These three
are from the same build cohort but are variant copies / alternate
packaging the analysis didn't anchor on. Shipped here so the repo is
genuinely "nothing missing" vs the local research root.

## Verify

```
cd corpus/binaries/extra
sha256sum *.dll *.sys
# compare against the SHA256 column above
```
