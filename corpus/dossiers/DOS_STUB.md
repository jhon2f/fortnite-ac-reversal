# EAC Every PE's DOS Stub

Generated: 2026-12-06 13:18:12

Each PE begins with a 16-bit DOS stub containing a short DOS program that prints a message when the EXE is run under DOS.  Different linkers write different stubs/messages — byte-level toolchain fingerprint.

## Summary

| binary | stub_size | SHA-256 prefix | strings found |
|---|---:|---|---|
| driver | 120 | `bbec96f83a7ebfe16114934dab38b796` | '!This program cannot be run in DOS mode.$' |
| bdll | 120 | `bbec96f83a7ebfe16114934dab38b796` | '!This program cannot be run in DOS mode.$' |
| adll | 120 | `bbec96f83a7ebfe16114934dab38b796` | '!This program cannot be run in DOS mode.$' |
| eossdk | 336 | `f56d20121d3625eeebb40862452f830c` | '!This program cannot be run in DOS mode.', 'NRich' |
| launcher | 720 | `bcdda06314d504675a048adf0dd05e3f` |  |
| svc | 120 | `bbec96f83a7ebfe16114934dab38b796` | '!This program cannot be run in DOS mode.$' |

## Stub-SHA grouping (PEs sharing a byte-identical DOS stub)

| SHA-256 prefix | PEs with this stub | distinct strings |
|---|---|---|
| `bbec96f83a7ebfe16114934dab38b796` | driver, bdll, adll, svc | '!This program cannot be run in DOS mode |
| `f56d20121d3625eeebb40862452f830c` | eossdk | '!This program cannot be run in DOS mode · 'NRich' |
| `bcdda06314d504675a048adf0dd05e3f` | launcher |  |

## driver

- PE header offset: `0x78`
- Stub size: 120 bytes
- SHA-256 prefix: `bbec96f83a7ebfe16114934dab38b796`
- Strings in stub:
  - `!This program cannot be run in DOS mode.$`

First 128 bytes hex:

```
4d5a78000100000004000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000000000780000000e1fba0e00b409cd21b8014ccd21546869732070726f6772616d2063616e6e6f742062652072756e20696e20444f53206d6f64652e240000
```

## bdll

- PE header offset: `0x78`
- Stub size: 120 bytes
- SHA-256 prefix: `bbec96f83a7ebfe16114934dab38b796`
- Strings in stub:
  - `!This program cannot be run in DOS mode.$`

First 128 bytes hex:

```
4d5a78000100000004000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000000000780000000e1fba0e00b409cd21b8014ccd21546869732070726f6772616d2063616e6e6f742062652072756e20696e20444f53206d6f64652e240000
```

## adll

- PE header offset: `0x78`
- Stub size: 120 bytes
- SHA-256 prefix: `bbec96f83a7ebfe16114934dab38b796`
- Strings in stub:
  - `!This program cannot be run in DOS mode.$`

First 128 bytes hex:

```
4d5a78000100000004000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000000000780000000e1fba0e00b409cd21b8014ccd21546869732070726f6772616d2063616e6e6f742062652072756e20696e20444f53206d6f64652e240000
```

## eossdk

- PE header offset: `0x150`
- Stub size: 336 bytes
- SHA-256 prefix: `f56d20121d3625eeebb40862452f830c`
- Strings in stub:
  - `!This program cannot be run in DOS mode.`
  - `NRich`

First 128 bytes hex:

```
4d5a90000300000004000000ffff0000b800000000000000400000000000000000000000000000000000000000000000000000000000000000000000500100000e1fba0e00b409cd21b8014ccd21546869732070726f6772616d2063616e6e6f742062652072756e20696e20444f53206d6f64652e0d0d0a2400000000000000
```

## launcher

- PE header offset: `0x2d0`
- Stub size: 720 bytes
- SHA-256 prefix: `bcdda06314d504675a048adf0dd05e3f`

First 128 bytes hex:

```
4d5ad0000200000004001000ffff29000001000000000000400000000000000000000000000000000000000000000000000000000000000000000000d00200000e1f83ec1289e5b81300cd106800a00731ffb00fb900faf3aabe0901e86a00be1101e8640031c0894610be5c02e85900be6402e8530069461055620519368946
```

## svc

- PE header offset: `0x78`
- Stub size: 120 bytes
- SHA-256 prefix: `bbec96f83a7ebfe16114934dab38b796`
- Strings in stub:
  - `!This program cannot be run in DOS mode.$`

First 128 bytes hex:

```
4d5a78000100000004000000000000000000000000000000400000000000000000000000000000000000000000000000000000000000000000000000780000000e1fba0e00b409cd21b8014ccd21546869732070726f6772616d2063616e6e6f742062652072756e20696e20444f53206d6f64652e240000
```

