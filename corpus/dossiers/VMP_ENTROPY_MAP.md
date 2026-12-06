# EAC Exec-Section Byte Entropy Map

Generated: 2026-11-23 13:28:01

For every executable section of every EAC PE, compute Shannon entropy of every 4 KB page.  Pages are classified by their entropy band:

- **padding** (≤1.0 bits/byte): aligned zeros / 0xCC padding
- **very-low** (1-4): simple repetition
- **low** (4-5.5): structured data
- **mid** (5.5-6.5): typical x86 code
- **high** (6.5-7.5): dense code or mild compression
- **very-high** (≥7.5): encrypted or compressed blobs

## driver

### `..text` — 2,602,496 bytes (636 pages of 4 KB), mean entropy = 6.383 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 17 |
| low (4-5.5) | 17 |
| mid (5.5-6.5) ← typical code | 252 |
| high (6.5-7.5) ← dense code / mild compression | 350 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 3.471
- max entropy: 6.999

### `.<anon>` — 31,744 bytes (8 pages of 4 KB), mean entropy = 6.296 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 0 |
| mid (5.5-6.5) ← typical code | 8 |
| high (6.5-7.5) ← dense code / mild compression | 0 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 5.533
- max entropy: 6.464

### `.<anon>` — 42,697,728 bytes (10425 pages of 4 KB), mean entropy = 6.496 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 29 |
| low (4-5.5) | 0 |
| mid (5.5-6.5) ← typical code | 3,528 |
| high (6.5-7.5) ← dense code / mild compression | 6,868 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 2.896
- max entropy: 6.976

## bdll

### `..text` — 2,694,144 bytes (658 pages of 4 KB), mean entropy = 6.509 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 19 |
| mid (5.5-6.5) ← typical code | 211 |
| high (6.5-7.5) ← dense code / mild compression | 428 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 4.527
- max entropy: 6.992

### `.<anon>` — 20,975,104 bytes (5121 pages of 4 KB), mean entropy = 6.506 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 1 |
| low (4-5.5) | 5 |
| mid (5.5-6.5) ← typical code | 1,874 |
| high (6.5-7.5) ← dense code / mild compression | 3,241 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 3.563
- max entropy: 6.789

## adll

### `..text` — 951,808 bytes (233 pages of 4 KB), mean entropy = 6.454 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 5 |
| mid (5.5-6.5) ← typical code | 106 |
| high (6.5-7.5) ← dense code / mild compression | 122 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 4.280
- max entropy: 7.007

### `.<anon>` — 926,208 bytes (226 pages of 4 KB), mean entropy = 6.542 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 0 |
| mid (5.5-6.5) ← typical code | 54 |
| high (6.5-7.5) ← dense code / mild compression | 172 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 5.997
- max entropy: 6.710

## eossdk

### `..text` — 27,740,672 bytes (6773 pages of 4 KB), mean entropy = 6.059 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 3 |
| low (4-5.5) | 458 |
| mid (5.5-6.5) ← typical code | 6,167 |
| high (6.5-7.5) ← dense code / mild compression | 107 |
| very-high (≥7.5) ← encrypted / compressed | 38 |

**First 20 high-entropy (≥7.5) page VAs**:
- `0x1806a9000`
- `0x1806aa000`
- `0x1806ab000`
- `0x1806ac000`
- `0x1806ad000`
- `0x1806ae000`
- `0x1806af000`
- `0x1806b0000`
- `0x1806b1000`
- `0x1806b2000`
- `0x1806b3000`
- `0x1806b4000`
- `0x1806b5000`
- `0x1806b6000`
- `0x1806b7000`
- `0x1806b8000`
- `0x1806b9000`
- `0x1806ba000`
- `0x1806bb000`
- `0x1806bc000`

- min entropy: 3.618
- max entropy: 7.962

### `.malloc_h` — 2,048 bytes (1 pages of 4 KB), mean entropy = 6.183 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 0 |
| mid (5.5-6.5) ← typical code | 1 |
| high (6.5-7.5) ← dense code / mild compression | 0 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 6.183
- max entropy: 6.183

### `..rodata` — 2,560 bytes (1 pages of 4 KB), mean entropy = 3.964 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 1 |
| low (4-5.5) | 0 |
| mid (5.5-6.5) ← typical code | 0 |
| high (6.5-7.5) ← dense code / mild compression | 0 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 3.964
- max entropy: 3.964

## launcher

### `..text` — 3,030,528 bytes (740 pages of 4 KB), mean entropy = 6.148 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 19 |
| mid (5.5-6.5) ← typical code | 703 |
| high (6.5-7.5) ← dense code / mild compression | 18 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 4.888
- max entropy: 6.625

## svc

### `..text` — 716,800 bytes (175 pages of 4 KB), mean entropy = 6.254 bits/byte

| band | pages |
|---|---:|
| padding (≤1.0) | 0 |
| very-low (1-4) | 0 |
| low (4-5.5) | 0 |
| mid (5.5-6.5) ← typical code | 154 |
| high (6.5-7.5) ← dense code / mild compression | 21 |
| very-high (≥7.5) ← encrypted / compressed | 0 |

- min entropy: 5.528
- max entropy: 6.594

