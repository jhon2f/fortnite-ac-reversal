# Devirtualized pseudocode — chain driver_14041bc9f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041bc9f` |
| seed | `0xa22ea695ce880070` |
| insns_emulated | `4000` |
| expected_insns | `666` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x333b49f7a25502b6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 642 |
| raw mem_writes | 7408 |
| stmts after lifting | 8050 |
| constant-only writes before fold | 7635 |
| constant-only writes after fold  | 7635 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 7062 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x333b49f7a254e926
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x333b49f7a25502b8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v5418 - v5416)
    t3 = extract<63:56>(v2048)
    t4 = extract<55:48>(v2048)
    t5 = extract<47:40>(v2048)
    t6 = extract<39:32>(v2048)
    t7 = extract<31:24>(v2048)
    t8 = extract<23:16>(v2048)
    t9 = extract<15:8>(v2048)
   t10 = extract<63:56>(v2050)
   t11 = extract<55:48>(v2050)
   t12 = extract<47:40>(v2050)
   t13 = extract<39:32>(v2050)
   t14 = extract<31:24>(v2050)
   t15 = extract<23:16>(v2050)
   t16 = extract<15:8>(v2050)
   t17 = extract<63:56>(v2054)
   t18 = extract<55:48>(v2054)
   t19 = extract<47:40>(v2054)
   t20 = extract<39:32>(v2054)
   t21 = extract<31:24>(v2054)
   t22 = extract<23:16>(v2054)
   t23 = extract<15:8>(v2054)
   t24 = extract<63:56>(v2058)
   t25 = extract<55:48>(v2058)
   t26 = extract<47:40>(v2058)
   t27 = extract<39:32>(v2058)
   t28 = extract<31:24>(v2058)
   t29 = extract<23:16>(v2058)
   t30 = extract<15:8>(v2058)
   t31 = extract<63:56>(v2056)
   t32 = extract<55:48>(v2056)
   t33 = extract<47:40>(v2056)
   t34 = extract<39:32>(v2056)
   t35 = extract<31:24>(v2056)
   t36 = extract<23:16>(v2056)
   t37 = extract<15:8>(v2056)
   t38 = extract<63:56>(v2051)
   t39 = extract<55:48>(v2051)
   t40 = extract<47:40>(v2051)
   t41 = extract<39:32>(v2051)
   t42 = extract<31:24>(v2051)
   t43 = extract<23:16>(v2051)
   t44 = extract<15:8>(v2051)
   t45 = extract<63:56>(v2053)
   t46 = extract<55:48>(v2053)
   t47 = extract<47:40>(v2053)
   t48 = extract<39:32>(v2053)
   t49 = extract<31:24>(v2053)
   t50 = extract<23:16>(v2053)
   t51 = extract<15:8>(v2053)
   t52 = extract<63:56>(v2055)
   t53 = extract<55:48>(v2055)
   t54 = extract<47:40>(v2055)
   t55 = extract<39:32>(v2055)
   t56 = extract<31:24>(v2055)
   t57 = extract<23:16>(v2055)
   t58 = extract<15:8>(v2055)
   t59 = extract<63:56>(v2057)
   t60 = extract<55:48>(v2057)
   t61 = extract<47:40>(v2057)
   t62 = extract<39:32>(v2057)
   t63 = extract<31:24>(v2057)
   t64 = extract<23:16>(v2057)
   t65 = extract<15:8>(v2057)
   t66 = extract<63:56>(v2403)
   t67 = extract<55:48>(v2403)
   t68 = extract<47:40>(v2403)
   t69 = extract<39:32>(v2403)
   t70 = extract<31:24>(v2403)
   t71 = extract<23:16>(v2403)
   t72 = extract<15:8>(v2403)
   t73 = extract<63:56>(v2059)
   t74 = extract<55:48>(v2059)
   t75 = extract<47:40>(v2059)
   t76 = extract<39:32>(v2059)
   t77 = extract<31:24>(v2059)
   t78 = extract<23:16>(v2059)
   t79 = extract<15:8>(v2059)
   t80 = extract<63:56>(v2049)
   t81 = extract<55:48>(v2049)
   t82 = extract<47:40>(v2049)
   t83 = extract<39:32>(v2049)
   t84 = extract<31:24>(v2049)
   t85 = extract<23:16>(v2049)
   t86 = extract<15:8>(v2049)
   t87 = extract<63:56>(v5065)
   t88 = extract<55:48>(v5065)
   t89 = extract<47:40>(v5065)
   t90 = extract<39:32>(v5065)
   t91 = extract<31:24>(v5065)
   t92 = extract<23:16>(v5065)
   t93 = extract<15:8>(v5065)
   t94 = extract<63:56>(v5080)
   t95 = extract<55:48>(v5080)
   t96 = extract<47:40>(v5080)
   t97 = extract<39:32>(v5080)
   t98 = extract<31:24>(v5080)
   t99 = extract<23:16>(v5080)
  t100 = extract<15:8>(v5080)
  t101 = extract<63:56>(v5108)
  t102 = extract<55:48>(v5108)
  t103 = extract<47:40>(v5108)
  t104 = extract<39:32>(v5108)
  t105 = extract<31:24>(v5108)
  t106 = extract<23:16>(v5108)
  t107 = extract<15:8>(v5108)
  t108 = extract<63:56>(v5121)
  t109 = extract<55:48>(v5121)
  t110 = extract<47:40>(v5121)
  t111 = extract<39:32>(v5121)
  t112 = extract<31:24>(v5121)
  t113 = extract<23:16>(v5121)
  t114 = extract<15:8>(v5121)
  t115 = extract<63:56>(v5603)
  t116 = extract<55:48>(v5603)
  t117 = extract<47:40>(v5603)
  t118 = extract<39:32>(v5603)
  t119 = extract<31:24>(v5603)
  t120 = extract<23:16>(v5603)
  t121 = extract<15:8>(v5603)
  t122 = extract<63:56>(v5624)
  t123 = extract<55:48>(v5624)
  t124 = extract<47:40>(v5624)
  t125 = extract<39:32>(v5624)
  t126 = extract<31:24>(v5624)
  t127 = extract<23:16>(v5624)
  t128 = extract<15:8>(v5624)
  t129 = extract<63:56>(v5760)
  t130 = extract<55:48>(v5760)
  t131 = extract<47:40>(v5760)
  t132 = extract<39:32>(v5760)
  t133 = extract<31:24>(v5760)
  t134 = extract<23:16>(v5760)
  t135 = extract<15:8>(v5760)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415a25a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fcca60: mov rbp, rsp
    rbp = v2770;

    // 0x140fcca6a: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140fcca8c: seta bl
    rbx = t1;

    // 0x140fcca92: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140fccaeb: add r8, rcx
    r8 = v2865;

    // 0x140fccaf7: mov r11, rdi
    r11 = v2819;

    // 0x140fccb04: mov rbx, rdi
    rbx = v2819;

    // 0x140fccb07: mov r15, rdi
    r15 = v2819;

    // 0x140fccb18: mov rdi, r8
    rdi = v2960;

    // 0x140fccb1f: add rdi, rdx
    rdi = v2938;

    // 0x140fccb29: mov r9, r10
    r9 = v2981;

    // 0x140fccb30: add r9, rdi
    r9 = v2973;

    // 0x140fccb40: add r14, r14
    r14 = v3004;

    // 0x140fccb4d: add rcx, r9
    rcx = v3019;

    // 0x140fccb50: mov rsi, rcx
    rsi = v3021;

    // 0x140fccb53: sub rcx, r14
    rcx = v3021;

    // 0x140fccb71: mov r11, r15
    r11 = v2944;

    // 0x140fccb85: mov r10, rdi
    r10 = v2973;

    // 0x140fccba8: mov r14, rdi
    r14 = v3117;

    // 0x140fccc28: mov rdi, r15
    rdi = v2944;

    // 0x140fccc2b: xor rdi, rdx
    rdi = v3335;

    // 0x140fccc32: mov rcx, rdi
    rcx = v3346;

    // 0x140fccc39: mov rsi, rdi
    rsi = v3346;

    // 0x140fccc40: shr rsi, cl
    rsi = v3361;

    // 0x140fccc4d: mov r9, r15
    r9 = v2944;

    // 0x140fccc50: xor r9, r8
    r9 = v3375;

    // 0x140fccc57: mov rcx, r9
    rcx = v3386;

    // 0x140fccc5e: mov r10, r9
    r10 = v3386;

    // 0x140fccc90: mov r8, r15
    r8 = v2944;

    // 0x140fccc93: xor r8, rdi
    r8 = v3454;

    // 0x140fccc9a: mov rcx, r8
    rcx = v3465;

    // 0x140fccca1: mov r9, r8
    r9 = v3465;

    // 0x140fccccc: mov r9, r15
    r9 = v2944;

    // 0x140fccccf: xor r9, rdi
    r9 = v3521;

    // 0x140fcccd6: mov rcx, r9
    rcx = v3532;

    // 0x140fcccdd: mov r10, r9
    r10 = v3532;

    // 0x140fccd11: mov r9, r15
    r9 = v2944;

    // 0x140fccd14: xor r9, r8
    r9 = v3604;

    // 0x140fccd1b: mov rcx, r9
    rcx = v3615;

    // 0x140fccd22: mov r10, r9
    r10 = v3615;

    // 0x140fccd4d: mov rbx, rcx
    rbx = v3676;

    // 0x140fccd5e: mov r8, r15
    r8 = v2944;

    // 0x140fccd61: xor r8, rdi
    r8 = v3696;

    // 0x140fccd68: mov rcx, r8
    rcx = v3707;

    // 0x140fccd6f: mov rsi, r8
    rsi = v3707;

    // 0x140fccd83: mov r10, r15
    r10 = v2944;

    // 0x140fccd86: xor r10, r9
    r10 = v3736;

    // 0x140fccd8d: mov rcx, r10
    rcx = v3747;

    // 0x140fccd94: mov r11, r10
    r11 = v3747;

    // 0x140fccdbc: mov r10, rcx
    r10 = v3807;

    // 0x140fccdd0: mov r8, r15
    r8 = v2944;

    // 0x140fccdd3: xor r8, rdi
    r8 = v3827;

    // 0x140fccdda: mov rcx, r8
    rcx = v3838;

    // 0x140fccde1: mov r9, r8
    r9 = v3838;

    // 0x140fcce0d: mov r14, r13
    r14 = v2792;

    // 0x140fcce2f: sub rdi, rdx
    rdi = v3944;

    // 0x140fcce32: imul rdi, rcx
    rdi = v3946;

    // 0x140fcce36: mov rcx, r10
    rcx = v3814;

    // 0x140fcce49: mov r9, r15
    r9 = v2944;

    // 0x140fcce4c: xor r9, r8
    r9 = v3969;

    // 0x140fcce53: mov rcx, r9
    rcx = v3980;

    // 0x140fcce5a: mov r10, r9
    r10 = v3980;

    // 0x140fcce89: mov r10, rcx
    r10 = v4061;

    // 0x140fcce99: mov r9, r15
    r9 = v2944;

    // 0x140fcce9c: xor r9, r8
    r9 = v4067;

    // 0x140fccea3: mov rcx, r9
    rcx = v4078;

    // 0x140fcceaa: mov r11, r9
    r11 = v4078;

    // 0x140fccecf: add rdi, rdx
    rdi = v3954;

    // 0x140fcced2: mov rax, r11
    rax = v4136;

    // 0x140fccee9: add rcx, rdi
    rcx = v4154;

    // 0x140fcceec: mov rdi, rcx
    rdi = v4186;

    // 0x140fccefe: mov r8, r9
    r8 = v4196;

    // 0x140fccf08: mov rcx, r8
    rcx = v4209;

    // 0x140fccf0f: mov rdx, r8
    rdx = v4209;

    // 0x140fccf16: shr rdx, cl
    rdx = v4224;

    // 0x140fccf23: mov r11, r9
    r11 = v4196;

    // 0x140fccf2d: mov rcx, r11
    rcx = v4249;

    // 0x140fccf34: mov rax, r11
    rax = v4249;

    // 0x140fccf66: mov r8, r9
    r8 = v4196;

    // 0x140fccf70: mov rcx, r8
    rcx = v4327;

    // 0x140fccf77: mov r10, r8
    r10 = v4327;

    // 0x140fccf7e: shr r10, cl
    r10 = v4342;

    // 0x140fccfc1: mov r10, r8
    r10 = v4428;

    // 0x140fccfd4: mov rsi, r9
    rsi = v4196;

    // 0x140fccfde: mov rcx, rsi
    rcx = v4454;

    // 0x140fccfe5: mov r8, rsi
    r8 = v4454;

    // 0x140fcd00e: mov r11, rdx
    r11 = v4525;

    // 0x140fcd01b: mov r8, r9
    r8 = v4196;

    // 0x140fcd025: mov rcx, r8
    rcx = v4540;

    // 0x140fcd02c: mov rdx, r8
    rdx = v4540;

    // 0x140fcd03c: mov r13, r11
    r13 = v4571;

    // 0x140fcd054: sub rdx, r10
    rdx = v4609;

    // 0x140fcd057: mov r12, r10
    r12 = v4432;

    // 0x140fcd068: mov r11, r15
    r11 = v2944;

    // 0x140fcd06b: xor r11, rsi
    r11 = v4649;

    // 0x140fcd072: mov rcx, r11
    rcx = v4660;

    // 0x140fcd079: mov rax, r11
    rax = v4660;

    // 0x140fcd0a1: mov rsi, r15
    rsi = v2944;

    // 0x140fcd0a4: xor rsi, rdx
    rsi = v4710;

    // 0x140fcd0ab: mov rcx, rsi
    rcx = v4721;

    // 0x140fcd0b2: mov rbx, rsi
    rbx = v4721;

    // 0x140fcd0dd: mov rsi, r15
    rsi = v2944;

    // 0x140fcd0e0: xor rsi, rdx
    rsi = v4777;

    // 0x140fcd0e7: mov rcx, rsi
    rcx = v4788;

    // 0x140fcd0ee: mov rbx, rsi
    rbx = v4788;

    // 0x140fcd116: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3322;

    // 0x140fcd120: add rsi, rdi
    rsi = v4194;

    // 0x140fcd14e: mov r13, r15
    r13 = v2944;

    // 0x140fcd155: xor r15, r11
    r15 = v4905;

    // 0x140fcd15c: mov rcx, r15
    rcx = v4927;

    // 0x140fcd163: mov r14, r15
    r14 = v4927;

    // 0x140fcd194: mov rbx, rdi
    rbx = v4997;

    // 0x140fcd1a3: or rcx, rdi
    rcx = v5017;

    // 0x140fcd1b0: imul r14, rcx
    r14 = v5031;

    // 0x140fcd1cb: imul r15, rcx
    r15 = v5047;

    // 0x140fcd1dc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x140fcd1e0: imul rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x140fcd1e9: imul rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x140fcd1f5: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x140fcd1ff: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x140fcd207: mov rdi, qword ptr [rcx + 0x88]
    rdi = v2058;

    // 0x140fcd212: mov r14, qword ptr [rcx + 0xc0]
    r14 = v2390;

    // 0x140fcd219: mov rdi, rcx
    rdi = v5063;

    // 0x140fcd226: mov r11, qword ptr [rbp - 0x40]
    r11 = v3273;

    // 0x140fcd22a: mov r15, qword ptr [rbp - 0x20]
    r15 = v2908;

    // 0x140fcd23c: xor r13, r15
    r13 = v5155;

    // 0x140fcd243: mov rcx, r13
    rcx = v5164;

    // 0x140fcd24a: mov r12, r13
    r12 = v5164;

    // 0x140fcd262: sub r12, qword ptr [rbp - 0x68]
    r12 = v5211;

    // 0x140fcd266: sub r12, r10
    r12 = v5219;

    // 0x140fcd269: sub r12, r8
    r12 = v5227;

    // 0x140fcd27c: add rsi, r8
    rsi = v5253;

    // 0x140fcd28c: mov r10, rbx
    r10 = v5004;

    // 0x140fcd297: add rax, rcx
    rax = v5271;

    // 0x140fcd2d4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2792;

    // 0x140fcd2e1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4043;

    // 0x140fcd2ef: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5121;

    // 0x140fcd2f3: mov r14, qword ptr [rbp - 0x58]
    r14 = v5108;

    // 0x140fcd2f7: sub r14, rbx
    r14 = t2;

    // 0x140fcd32c: add rcx, rdx
    rcx = v5479;

    // 0x140fcd32f: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3926;

    // 0x140fcd336: imul rcx, r12
    rcx = v5481;

    // 0x140fcd34a: mov r13, qword ptr [rbp - 0xb8]
    r13 = v4107;

    // 0x140fcd355: sub rdx, rsi
    rdx = v5495;

    // 0x140fcd365: mov r11, qword ptr [rbp - 0x98]
    r11 = v4415;

    // 0x140fcd370: sub rdx, rdi
    rdx = v5519;

    // 0x140fcd380: mov r9, qword ptr [rbp - 0x10]
    r9 = v4571;

    // 0x140fcd388: mov r15, qword ptr [rbp - 0x90]
    r15 = v4879;

    // 0x140fcd38f: or r9, r15
    r9 = v5567;

    // 0x140fcd392: or r9, r10
    r9 = v5279;

    // 0x140fcd398: or rax, r11
    rax = v5537;

    // 0x140fcd39b: or rax, r9
    rax = v5576;

    // 0x140fcd3a2: add rax, rbx
    rax = v5416;

    // 0x140fcd3a5: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x140fcd3ad: mov rax, qword ptr [rbp - 0x80]
    rax = v5065;

    // 0x140fcd3bf: mov r10, qword ptr [rbp - 0x40]
    r10 = v3273;

    // 0x140fcd3c7: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2944;

    // 0x140fcd3cb: sub r10, rbx
    r10 = v5639;

    // 0x140fcd3ce: imul r10, r12
    r10 = v5647;

    // 0x140fcd3d2: sub rax, rbx
    rax = v5641;

    // 0x140fcd3dc: add rax, r10
    rax = v5655;

    // 0x140fcd3ed: add rbx, rax
    rbx = v5679;

    // 0x140fcd3f7: add rbx, r10
    rbx = v5693;

    // 0x140fcd3fa: add r10, rax
    r10 = v5679;

    // 0x140fcd404: add r10, rbx
    r10 = v5713;

    // 0x140fcd40e: mov rax, qword ptr [rbp - 0x18]
    rax = v5080;

    // 0x140fcd438: sub r9, rax
    r9 = v5787;

    // 0x140fcd43f: add r9, rax
    r9 = v5783;

    // 0x140fcd44c: sub rax, r9
    rax = v5809;

    // 0x140fcd44f: add r9, qword ptr [rbp - 0x88]
    r9 = v5095;

    // 0x140fcd467: add r10, rax
    r10 = v5829;

    // 0x140fcd480: sub rdx, r8
    rdx = v5543;

    // 0x140fcd494: sub rdx, r9
    rdx = v5866;

    // 0x140fcd4a9: add rcx, rax
    rcx = v5491;

    // 0x140fcd4ac: add rcx, rsi
    rcx = v5910;

    // 0x140fcd4af: add rcx, rdi
    rcx = v5918;

    // 0x140fcd4b2: add rcx, r8
    rcx = v5926;

    // 0x140fcd4b5: add rcx, r9
    rcx = v5934;

    // 0x140fcd4b8: add rcx, r10
    rcx = v5942;

    // 0x140fcd4cc: mov r12, r14
    r12 = v5611;

    // 0x140fcd4d6: pop rbp
    rbp = v2057;

    // 0x1403c5372: mov rsp, r12
    rsp = v5976;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5603;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5624;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5741;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5760;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c5382: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t3;
    *(uint8_t*)0x7fff001fee4e = t4;
    *(uint8_t*)0x7fff001fee4d = t5;
    *(uint8_t*)0x7fff001fee4c = t6;
    *(uint8_t*)0x7fff001fee4b = t7;
    *(uint8_t*)0x7fff001fee4a = t8;
    *(uint8_t*)0x7fff001fee49 = t9;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t10;
    *(uint8_t*)0x7fff001fee76 = t11;
    *(uint8_t*)0x7fff001fee75 = t12;
    *(uint8_t*)0x7fff001fee74 = t13;
    *(uint8_t*)0x7fff001fee73 = t14;
    *(uint8_t*)0x7fff001fee72 = t15;
    *(uint8_t*)0x7fff001fee71 = t16;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t17;
    *(uint8_t*)0x7fff001fee96 = t18;
    *(uint8_t*)0x7fff001fee95 = t19;
    *(uint8_t*)0x7fff001fee94 = t20;
    *(uint8_t*)0x7fff001fee93 = t21;
    *(uint8_t*)0x7fff001fee92 = t22;
    *(uint8_t*)0x7fff001fee91 = t23;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t24;
    *(uint8_t*)0x7fff001feece = t25;
    *(uint8_t*)0x7fff001feecd = t26;
    *(uint8_t*)0x7fff001feecc = t27;
    *(uint8_t*)0x7fff001feecb = t28;
    *(uint8_t*)0x7fff001feeca = t29;
    *(uint8_t*)0x7fff001feec9 = t30;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t31;
    *(uint8_t*)0x7fff001fee26 = t32;
    *(uint8_t*)0x7fff001fee25 = t33;
    *(uint8_t*)0x7fff001fee24 = t34;
    *(uint8_t*)0x7fff001fee23 = t35;
    *(uint8_t*)0x7fff001fee22 = t36;
    *(uint8_t*)0x7fff001fee21 = t37;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t38;
    *(uint8_t*)0x7fff001fef2e = t39;
    *(uint8_t*)0x7fff001fef2d = t40;
    *(uint8_t*)0x7fff001fef2c = t41;
    *(uint8_t*)0x7fff001fef2b = t42;
    *(uint8_t*)0x7fff001fef2a = t43;
    *(uint8_t*)0x7fff001fef29 = t44;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t45;
    *(uint8_t*)0x7fff001fef3e = t46;
    *(uint8_t*)0x7fff001fef3d = t47;
    *(uint8_t*)0x7fff001fef3c = t48;
    *(uint8_t*)0x7fff001fef3b = t49;
    *(uint8_t*)0x7fff001fef3a = t50;
    *(uint8_t*)0x7fff001fef39 = t51;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t52;
    *(uint8_t*)0x7fff001fef46 = t53;
    *(uint8_t*)0x7fff001fef45 = t54;
    *(uint8_t*)0x7fff001fef44 = t55;
    *(uint8_t*)0x7fff001fef43 = t56;
    *(uint8_t*)0x7fff001fef42 = t57;
    *(uint8_t*)0x7fff001fef41 = t58;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t59;
    *(uint8_t*)0x7fff001fef66 = t60;
    *(uint8_t*)0x7fff001fef65 = t61;
    *(uint8_t*)0x7fff001fef64 = t62;
    *(uint8_t*)0x7fff001fef63 = t63;
    *(uint8_t*)0x7fff001fef62 = t64;
    *(uint8_t*)0x7fff001fef61 = t65;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t66;
    *(uint8_t*)0x7fff001fef96 = t67;
    *(uint8_t*)0x7fff001fef95 = t68;
    *(uint8_t*)0x7fff001fef94 = t69;
    *(uint8_t*)0x7fff001fef93 = t70;
    *(uint8_t*)0x7fff001fef92 = t71;
    *(uint8_t*)0x7fff001fef91 = t72;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t73;
    *(uint8_t*)0x7fff001fef9e = t74;
    *(uint8_t*)0x7fff001fef9d = t75;
    *(uint8_t*)0x7fff001fef9c = t76;
    *(uint8_t*)0x7fff001fef9b = t77;
    *(uint8_t*)0x7fff001fef9a = t78;
    *(uint8_t*)0x7fff001fef99 = t79;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t80;
    *(uint8_t*)0x7fff001fefb6 = t81;
    *(uint8_t*)0x7fff001fefb5 = t82;
    *(uint8_t*)0x7fff001fefb4 = t83;
    *(uint8_t*)0x7fff001fefb3 = t84;
    *(uint8_t*)0x7fff001fefb2 = t85;
    *(uint8_t*)0x7fff001fefb1 = t86;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041bcb6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415a25ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415a25cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fcca5f: push rbp
    *(uint8_t*)0x7fff001fee37 = t59;
    *(uint8_t*)0x7fff001fee36 = t60;
    *(uint8_t*)0x7fff001fee35 = t61;
    *(uint8_t*)0x7fff001fee34 = t62;
    *(uint8_t*)0x7fff001fee33 = t63;
    *(uint8_t*)0x7fff001fee32 = t64;
    *(uint8_t*)0x7fff001fee31 = t65;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fcca89: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd611214fcb5795ba;

    // 0x140fccaa6: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2ac0cefc44e859e4;

    // 0x140fccab6: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x2ac0cefc44e859e3;

    // 0x140fccabc: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140fccacc: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x140fccaee: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x140fccbb2: cmp rdx, r10
    *(bytes<0>*)<sym> = v2938;

    // 0x140fccbb9: cmp rdi, r10
    *(bytes<0>*)<sym> = v3117;

    // 0x140fccbd6: cmp rsi, r9
    *(bytes<0>*)<sym> = v3133;

    // 0x140fccbdf: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fccbf3: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x33;
    *(uint8_t*)0x7fff001fedf6 = 0x3b;
    *(uint8_t*)0x7fff001fedf5 = 0x49;
    *(uint8_t*)0x7fff001fedf4 = 0xf7;
    *(uint8_t*)0x7fff001fedf3 = 0xa2;
    *(uint8_t*)0x7fff001fedf2 = 0x54;
    *(uint8_t*)0x7fff001fedf1 = 0xe9;
    *(uint64_t*)0x7fff001fedf0 = v3273;

    // 0x140fccc01: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa635c3b993c62e0f;

    // 0x140fccc14: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa635c3b993c62e10;

    // 0x140fccc1a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3322;

    // 0x140fccd40: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc057bf5d1b5e3c7b;

    // 0x140fccd50: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3676;

    // 0x140fccdbf: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x79;
    *(uint8_t*)0x7fff001fed86 = 0xb6;
    *(uint8_t*)0x7fff001fed85 = 0xa6;
    *(uint8_t*)0x7fff001fed84 = 0x2c;
    *(uint8_t*)0x7fff001fed83 = 0x77;
    *(uint8_t*)0x7fff001fed82 = 0x8c;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v3807;

    // 0x140fcce02: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xe9;
    *(uint8_t*)0x7fff001fed8e = 0xed;
    *(uint8_t*)0x7fff001fed8d = 0xfc;
    *(uint8_t*)0x7fff001fed8c = 0xd9;
    *(uint8_t*)0x7fff001fed8b = 0x91;
    *(uint8_t*)0x7fff001fed8a = 0x42;
    *(uint8_t*)0x7fff001fed89 = 0xce;
    *(uint64_t*)0x7fff001fed88 = v3887;

    // 0x140fcce16: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xe4;

    // 0x140fcce1e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3926;

    // 0x140fcce7f: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x71;
    *(uint8_t*)0x7fff001fed96 = 0xcc;
    *(uint8_t*)0x7fff001fed95 = 0x85;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0x72;
    *(uint8_t*)0x7fff001fed91 = 0x28;
    *(uint64_t*)0x7fff001fed90 = v4043;

    // 0x140fcceb7: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4107;

    // 0x140fccec8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0xea;
    *(uint8_t*)0x7fff001fed76 = 0x56;
    *(uint8_t*)0x7fff001fed75 = 0x7a;
    *(uint8_t*)0x7fff001fed74 = 0xd1;
    *(uint8_t*)0x7fff001fed73 = 0x7d;
    *(uint8_t*)0x7fff001fed72 = 0x86;
    *(uint8_t*)0x7fff001fed71 = 0x2a;
    *(uint64_t*)0x7fff001fed70 = v4136;

    // 0x140fccfa2: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x83;
    *(uint8_t*)0x7fff001fedc6 = 0xce;
    *(uint8_t*)0x7fff001fedc5 = 0x3b;
    *(uint8_t*)0x7fff001fedc4 = 0x5b;
    *(uint8_t*)0x7fff001fedc3 = 0xd2;
    *(uint8_t*)0x7fff001fedc2 = 0x7f;
    *(uint8_t*)0x7fff001fedc1 = 0x28;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140fccfb6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4415;

    // 0x140fcd008: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe4d8b4b3076de159;

    // 0x140fcd03f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4571;

    // 0x140fcd050: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x17;
    *(uint8_t*)0x7fff001fedd6 = 0xa2;
    *(uint8_t*)0x7fff001fedd5 = 0xdf;
    *(uint8_t*)0x7fff001fedd4 = 0x65;
    *(uint8_t*)0x7fff001fedd3 = 0x4e;
    *(uint8_t*)0x7fff001fedd2 = 0x25;
    *(uint8_t*)0x7fff001fedd1 = 0x59;
    *(uint64_t*)0x7fff001fedd0 = v4194;

    // 0x140fcd05a: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4432;

    // 0x140fcd133: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4879;

    // 0x140fcd151: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2944;

    // 0x140fcd183: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaeec582ed38fd41;

    // 0x140fcd1e5: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t87;
    *(uint8_t*)0x7fff001fedb6 = t88;
    *(uint8_t*)0x7fff001fedb5 = t89;
    *(uint8_t*)0x7fff001fedb4 = t90;
    *(uint8_t*)0x7fff001fedb3 = t91;
    *(uint8_t*)0x7fff001fedb2 = t92;
    *(uint8_t*)0x7fff001fedb1 = t93;
    *(uint64_t*)0x7fff001fedb0 = v5065;

    // 0x140fcd1f1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t94;
    *(uint8_t*)0x7fff001fee1e = t95;
    *(uint8_t*)0x7fff001fee1d = t96;
    *(uint8_t*)0x7fff001fee1c = t97;
    *(uint8_t*)0x7fff001fee1b = t98;
    *(uint8_t*)0x7fff001fee1a = t99;
    *(uint8_t*)0x7fff001fee19 = t100;
    *(uint64_t*)0x7fff001fee18 = v5080;

    // 0x140fcd1f8: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x62;
    *(uint8_t*)0x7fff001fedae = 0x1f;
    *(uint8_t*)0x7fff001fedad = 0xa5;
    *(uint8_t*)0x7fff001fedac = 0xd6;
    *(uint8_t*)0x7fff001fedab = 0x57;
    *(uint8_t*)0x7fff001fedaa = 0x60;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v5095;

    // 0x140fcd203: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t101;
    *(uint8_t*)0x7fff001fedde = t102;
    *(uint8_t*)0x7fff001feddd = t103;
    *(uint8_t*)0x7fff001feddc = t104;
    *(uint8_t*)0x7fff001feddb = t105;
    *(uint8_t*)0x7fff001fedda = t106;
    *(uint8_t*)0x7fff001fedd9 = t107;
    *(uint64_t*)0x7fff001fedd8 = v5108;

    // 0x140fcd20e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t108;
    *(uint8_t*)0x7fff001fede6 = t109;
    *(uint8_t*)0x7fff001fede5 = t110;
    *(uint8_t*)0x7fff001fede4 = t111;
    *(uint8_t*)0x7fff001fede3 = t112;
    *(uint8_t*)0x7fff001fede2 = t113;
    *(uint8_t*)0x7fff001fede1 = t114;
    *(uint64_t*)0x7fff001fede0 = v5121;

    // 0x140fcd22e: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x33;
    *(uint8_t*)0x7fff001ff00e = 0x3b;
    *(uint8_t*)0x7fff001ff00d = 0x49;
    *(uint8_t*)0x7fff001ff00c = 0xf7;
    *(uint8_t*)0x7fff001ff00b = 0xa2;
    *(uint8_t*)0x7fff001ff00a = 0x54;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v5140;

    // 0x140fcd28f: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5004;

    // 0x140fcd2ae: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x92;
    *(uint8_t*)0x7fff001fee16 = 0x81;
    *(uint8_t*)0x7fff001fee15 = 0xb3;
    *(uint8_t*)0x7fff001fee14 = 0xf8;
    *(uint8_t*)0x7fff001fee13 = 0xdb;
    *(uint8_t*)0x7fff001fee12 = 0xcd;
    *(uint8_t*)0x7fff001fee11 = 0xb0;
    *(uint64_t*)0x7fff001fee10 = v5315;

    // 0x140fcd2b6: cmp rdx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x140fcd2de: mov byte ptr [rdx + rsi], cl
    *(uint8_t*)0x7fff001fed60 = 0xa2;

    // 0x140fcd309: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = 0x92;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0xb3;
    *(uint8_t*)0x7fff001fee44 = 0xf7;
    *(uint8_t*)0x7fff001fee43 = 0x9b;
    *(uint8_t*)0x7fff001fee42 = 0xcd;
    *(uint8_t*)0x7fff001fee41 = 0x72;
    *(uint64_t*)0x7fff001fee40 = v5296;

    // 0x140fcd3a9: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
    *(uint64_t*)0x7fff001fee48 = v5603;

    // 0x140fcd3b1: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t122;
    *(uint8_t*)0x7fff001fee96 = t123;
    *(uint8_t*)0x7fff001fee95 = t124;
    *(uint8_t*)0x7fff001fee94 = t125;
    *(uint8_t*)0x7fff001fee93 = t126;
    *(uint8_t*)0x7fff001fee92 = t127;
    *(uint8_t*)0x7fff001fee91 = t128;
    *(uint64_t*)0x7fff001fee90 = v5624;

    // 0x140fcd407: mov qword ptr [r14 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x33;
    *(uint8_t*)0x7fff001fef36 = 0x3b;
    *(uint8_t*)0x7fff001fef35 = 0x49;
    *(uint8_t*)0x7fff001fef34 = 0xf7;
    *(uint8_t*)0x7fff001fef33 = 0xa2;
    *(uint8_t*)0x7fff001fef32 = 0x54;
    *(uint8_t*)0x7fff001fef31 = 0xe9;
    *(uint64_t*)0x7fff001fef30 = v5741;

    // 0x140fcd412: mov qword ptr [r14 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t129;
    *(uint8_t*)0x7fff001fef46 = t130;
    *(uint8_t*)0x7fff001fef45 = t131;
    *(uint8_t*)0x7fff001fef44 = t132;
    *(uint8_t*)0x7fff001fef43 = t133;
    *(uint8_t*)0x7fff001fef42 = t134;
    *(uint8_t*)0x7fff001fef41 = t135;
    *(uint64_t*)0x7fff001fef40 = v5760;

    // 0x140fcd46a: mov qword ptr [r14 + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = 0xd5;
    *(uint8_t*)0x7fff001fefde = 0x5a;
    *(uint8_t*)0x7fff001fefdd = 0xaf;
    *(uint8_t*)0x7fff001fefdc = 0x4;
    *(uint8_t*)0x7fff001fefdb = 0x58;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0x12;
    *(uint64_t*)0x7fff001fefd8 = v5841;

    // 0x1403c5375: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x53;
    *(uint64_t*)0x7fff001fee38 = 0x1403c537a;

    // 0x1403c5382: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x53;
    *(uint64_t*)0x7fff001feff8 = 0x1403c5386;

    // 0x333b49f7a25502b6: add byte ptr [rax], al
    *(uint8_t*)0x333b49f7a254e926 = 0xd6;
```
