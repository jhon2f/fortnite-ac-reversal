# EAC driver — bulk chain walk, step 1 for all VMENTER sites

Byte-verified across 9191 VMENTER sites via formula
`next_VA = K3 + K1 + VIP_seed + 0x140003DC3`

- Step 0 is first-handler specified by VMENTER (template handler)
- Step 1 is the target computed by step 0

## Results

- VMENTER sites analyzed: 9191
- Step 0 is template: 9191
- Step 0 is non-template: 0
- Unique step-1-end targets: **5007**

## Top 50 convergent step-1 targets

| Step-1 target VA | VMENTERs converging |
|---|---|
| `0x140476d4d` | 5 |
| `0x1404021fe` | 4 |
| `0x1403a44e6` | 4 |
| `0x1403b45ef` | 4 |
| `0x14048f15b` | 4 |
| `0x1403bc870` | 4 |
| `0x1403ba4d8` | 4 |
| `0x14044a9bb` | 4 |
| `0x140438066` | 4 |
| `0x14043792e` | 4 |
| `0x140390dc7` | 4 |
| `0x140474d9a` | 4 |
| `0x140411eac` | 4 |
| `0x14040f7cb` | 4 |
| `0x14044e272` | 4 |
| `0x140485785` | 4 |
| `0x1403e153c` | 4 |
| `0x1403d5430` | 4 |
| `0x1404920af` | 4 |
| `0x14044a3af` | 4 |
| `0x14043d6a8` | 4 |
| `0x1403a4e5a` | 4 |
| `0x14043e803` | 4 |
| `0x140418ecc` | 4 |
| `0x140481bde` | 4 |
| `0x14042a25e` | 4 |
| `0x1403bcfd0` | 4 |
| `0x140457a8b` | 4 |
| `0x1403be5fd` | 4 |
| `0x14039ab80` | 4 |
| `0x140483f68` | 4 |
| `0x14045f4c3` | 4 |
| `0x1403a7f59` | 4 |
| `0x1403a09a6` | 4 |
| `0x14041685e` | 4 |
| `0x1403a6f43` | 4 |
| `0x1404049f9` | 4 |
| `0x14046026d` | 4 |
| `0x1403d1004` | 4 |
| `0x140480776` | 4 |
| `0x1404437d6` | 4 |
| `0x140420c2b` | 4 |
| `0x1403c4268` | 4 |
| `0x1403978de` | 4 |
| `0x1404414c0` | 4 |
| `0x1403e7264` | 4 |
| `0x1403bde80` | 4 |
| `0x14045fa80` | 4 |
| `0x14046589e` | 4 |
| `0x140481f6a` | 4 |
