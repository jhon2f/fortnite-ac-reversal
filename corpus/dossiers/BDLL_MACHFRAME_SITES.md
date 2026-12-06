# bdll UWOP_PUSH_MACHFRAME Site Investigation

Total sites found: 3

## Site 1: RVA `0x22dda0` - `0x22ddaf`

- VA: `0x18022dda0` - `0x18022ddaf`
- Size: 15 bytes
- Host section: `.text`
- UnwindData RVA: `0x304d98` (file offset `0x303d98`)

### UNWIND_INFO decode

- version: 1
- flags: `0x0` ()
- prolog size: 4
- count of codes: 40
- frame register / offset: `0x00`

### UNWIND_CODE sequence

```
  [0] offs=0x04 op= 2 info=0x3 ALLOC_SMALL size=32
  [1] offs=0x00 op= 8 info=0xf SAVE_XMM128
  [3] offs=0x00 op= 8 info=0xe SAVE_XMM128
  [5] offs=0x00 op= 8 info=0xd SAVE_XMM128
  [7] offs=0x00 op= 8 info=0xc SAVE_XMM128
  [9] offs=0x00 op= 8 info=0xb SAVE_XMM128
  [11] offs=0x00 op= 8 info=0xa SAVE_XMM128
  [13] offs=0x00 op= 8 info=0x9 SAVE_XMM128
  [15] offs=0x00 op= 8 info=0x8 SAVE_XMM128
  [17] offs=0x00 op= 8 info=0x7 SAVE_XMM128
  [19] offs=0x00 op= 8 info=0x6 SAVE_XMM128
  [21] offs=0x00 op= 4 info=0xf SAVE_NONVOL
  [23] offs=0x00 op= 4 info=0xe SAVE_NONVOL
  [25] offs=0x00 op= 4 info=0xd SAVE_NONVOL
  [27] offs=0x00 op= 4 info=0xc SAVE_NONVOL
  [29] offs=0x00 op= 4 info=0x7 SAVE_NONVOL
  [31] offs=0x00 op= 4 info=0x6 SAVE_NONVOL
  [33] offs=0x00 op= 4 info=0x5 SAVE_NONVOL
  [35] offs=0x00 op= 4 info=0x3 SAVE_NONVOL
  [37] offs=0x00 op= 1 info=0x0 ALLOC_LARGE
  [39] offs=0x00 op=10 info=0x0 PUSH_MACHFRAME machine_frame_type=0 (0=w/o errcode, 1=with errcode)
```

### First 30 instructions

```asm
0x18022dda0  4883ec20                  sub      rsp, 0x20
0x18022dda4  e8c5b1ffff                call     0x180228f6e
0x18022dda9  4883c420                  add      rsp, 0x20
0x18022ddad  ffe0                      jmp      rax
```

## Site 2: RVA `0x22ddb0` - `0x22ddbf`

- VA: `0x18022ddb0` - `0x18022ddbf`
- Size: 15 bytes
- Host section: `.text`
- UnwindData RVA: `0x304dec` (file offset `0x303dec`)

### UNWIND_INFO decode

- version: 1
- flags: `0x0` ()
- prolog size: 4
- count of codes: 3
- frame register / offset: `0x00`

### UNWIND_CODE sequence

```
  [0] offs=0x04 op= 2 info=0x3 ALLOC_SMALL size=32
  [1] offs=0x00 op= 2 info=0x5 ALLOC_SMALL size=48
  [2] offs=0x00 op=10 info=0x0 PUSH_MACHFRAME machine_frame_type=0 (0=w/o errcode, 1=with errcode)
```

### First 30 instructions

```asm
0x18022ddb0  4883ec20                  sub      rsp, 0x20
0x18022ddb4  e8e1b1ffff                call     0x180228f9a
0x18022ddb9  4883c420                  add      rsp, 0x20
0x18022ddbd  ffe0                      jmp      rax
```

## Site 3: RVA `0x22ddc0` - `0x22ddc8`

- VA: `0x18022ddc0` - `0x18022ddc8`
- Size: 8 bytes
- Host section: `.text`
- UnwindData RVA: `0x304df8` (file offset `0x303df8`)

### UNWIND_INFO decode

- version: 1
- flags: `0x0` ()
- prolog size: 0
- count of codes: 39
- frame register / offset: `0x00`

### UNWIND_CODE sequence

```
  [0] offs=0x00 op= 8 info=0xf SAVE_XMM128
  [2] offs=0x00 op= 8 info=0xe SAVE_XMM128
  [4] offs=0x00 op= 8 info=0xd SAVE_XMM128
  [6] offs=0x00 op= 8 info=0xc SAVE_XMM128
  [8] offs=0x00 op= 8 info=0xb SAVE_XMM128
  [10] offs=0x00 op= 8 info=0xa SAVE_XMM128
  [12] offs=0x00 op= 8 info=0x9 SAVE_XMM128
  [14] offs=0x00 op= 8 info=0x8 SAVE_XMM128
  [16] offs=0x00 op= 8 info=0x7 SAVE_XMM128
  [18] offs=0x00 op= 8 info=0x6 SAVE_XMM128
  [20] offs=0x00 op= 4 info=0xf SAVE_NONVOL
  [22] offs=0x00 op= 4 info=0xe SAVE_NONVOL
  [24] offs=0x00 op= 4 info=0xd SAVE_NONVOL
  [26] offs=0x00 op= 4 info=0xc SAVE_NONVOL
  [28] offs=0x00 op= 4 info=0x7 SAVE_NONVOL
  [30] offs=0x00 op= 4 info=0x6 SAVE_NONVOL
  [32] offs=0x00 op= 4 info=0x5 SAVE_NONVOL
  [34] offs=0x00 op= 4 info=0x3 SAVE_NONVOL
  [36] offs=0x00 op= 1 info=0x0 ALLOC_LARGE
  [38] offs=0x00 op=10 info=0x0 PUSH_MACHFRAME machine_frame_type=0 (0=w/o errcode, 1=with errcode)
```

### First 30 instructions

```asm
0x18022ddc0  fc                        cld      
0x18022ddc1  e82fb2ffff                call     0x180228ff5
0x18022ddc6  ffe0                      jmp      rax
```

