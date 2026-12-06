# EAC Driver — .rdata API Name String Scan

Scanned 6 non-exec sections.

- Total strings extracted (ASCII+UTF16, len>=4): **149**
- Strings matching Windows kernel API prefixes: **3**

## Prefix histogram

| prefix | hits |
|---|---:|
| `Ke` | 1 |
| `Se` | 1 |
| `Flt` | 1 |

## First 200 kernel-API-name strings

| # | kind | VA | section | name |
|---:|---|---|---|---|
| 1 | ASCII | `0x1402e2a30` | `.rdata` | `Kern` |
| 2 | ASCII | `0x14031db74` | `.rdata` | `Selkie` |
| 3 | ASCII | `0x14031de8a` | `.rdata` | `FltRegisterFilter` |

## Sample of OTHER strings (first 30, for sanity)

- ASCII `.rdata` `0x1402d955c` `vH7B`
- ASCII `.rdata` `0x1402d958c` `W4vC`
- ASCII `.rdata` `0x1402db268` `PAGE`
- ASCII `.rdata` `0x1402db298` `PAGE`
- ASCII `.rdata` `0x1402db2c8` `PAGE`
- ASCII `.rdata` `0x1402db738` `PAGE`
- ASCII `.rdata` `0x1402db778` `PAGE`
- ASCII `.rdata` `0x1402dbf68` `PAGE`
- ASCII `.rdata` `0x1402dbf88` `PAGE`
- ASCII `.rdata` `0x1402dbfb0` `PAGE`
- ASCII `.rdata` `0x1402dbff2` `PAGE`
- ASCII `.rdata` `0x1402dc02a` `PAGE`
- ASCII `.rdata` `0x1402dc6f1` `Xk$E`
- ASCII `.rdata` `0x1402de641` `text`
- ASCII `.rdata` `0x1402de66d` `text`
- ASCII `.rdata` `0x1402de6a0` `PAGE`
- ASCII `.rdata` `0x1402de6f0` `PAGE`
- ASCII `.rdata` `0x1402de72e` `PAGE`
- ASCII `.rdata` `0x1402de758` `PAGE`
- ASCII `.rdata` `0x1402de791` `text`
- ASCII `.rdata` `0x1402df838` `Event03`
- ASCII `.rdata` `0x1402dfb31` `text`
- ASCII `.rdata` `0x1402dfb4f` `text`
- ASCII `.rdata` `0x1402dfb71` `text`
- ASCII `.rdata` `0x1402e0aa0` `PAGE`
- ASCII `.rdata` `0x1402e0ac2` `PAGE`
- ASCII `.rdata` `0x1402e0ba8` `PAGE`
- ASCII `.rdata` `0x1402e0bd2` `PAGE`
- ASCII `.rdata` `0x1402e1cb1` `text`
- ASCII `.rdata` `0x1402e1cd3` `text`
