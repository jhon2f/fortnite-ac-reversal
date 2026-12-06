# Devirtualized pseudocode — chain driver_140424bb5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424bb5` |
| seed | `0x6dabd74f59ea01fb` |
| insns_emulated | `4000` |
| expected_insns | `704` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b629234c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 684 |
| raw mem_writes | 7343 |
| stmts after lifting | 8027 |
| constant-only writes before fold | 7598 |
| constant-only writes after fold  | 7598 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 7019 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x1400f9204
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b629234c4
```

## CSE common sub-expressions

```
    t1 = (0x10 + v2792)
    t2 = (v2792 >> 0x29)
    t3 = (v2807 & v2816)
    t4 = zext<?>(v2833)
    t5 = (v2834 << 0x29)
    t6 = (v2842 | v2818)
    t7 = concat(extract<63:8>(v2054), 0x0)
    t8 = concat(extract<63:8>(v2403), 0x1)
    t9 = (v2957 - v2849)
   t10 = (v2982 * v2054)
   t11 = (v3115 & v2816)
   t12 = (v2990 >> 0x29)
   t13 = zext<?>(v3150)
   t14 = (v3151 << 0x29)
   t15 = (v3159 | v3117)
   t16 = (v3173 - v3166)
   t17 = zext<?>(v3235)
   t18 = concat(extract<63:8>(v3236), 0x0)
   t19 = (v5351 - v5343)
   t20 = (v5361 + v5353)
   t21 = (v5771 - v5769)
   t22 = extract<63:56>(v2048)
   t23 = extract<55:48>(v2048)
   t24 = extract<47:40>(v2048)
   t25 = extract<39:32>(v2048)
   t26 = extract<31:24>(v2048)
   t27 = extract<23:16>(v2048)
   t28 = extract<15:8>(v2048)
   t29 = extract<63:56>(v2050)
   t30 = extract<55:48>(v2050)
   t31 = extract<47:40>(v2050)
   t32 = extract<39:32>(v2050)
   t33 = extract<31:24>(v2050)
   t34 = extract<23:16>(v2050)
   t35 = extract<15:8>(v2050)
   t36 = extract<63:56>(v2054)
   t37 = extract<55:48>(v2054)
   t38 = extract<47:40>(v2054)
   t39 = extract<39:32>(v2054)
   t40 = extract<31:24>(v2054)
   t41 = extract<23:16>(v2054)
   t42 = extract<15:8>(v2054)
   t43 = extract<63:56>(v2058)
   t44 = extract<55:48>(v2058)
   t45 = extract<47:40>(v2058)
   t46 = extract<39:32>(v2058)
   t47 = extract<31:24>(v2058)
   t48 = extract<23:16>(v2058)
   t49 = extract<15:8>(v2058)
   t50 = extract<63:56>(v2056)
   t51 = extract<55:48>(v2056)
   t52 = extract<47:40>(v2056)
   t53 = extract<39:32>(v2056)
   t54 = extract<31:24>(v2056)
   t55 = extract<23:16>(v2056)
   t56 = extract<15:8>(v2056)
   t57 = extract<63:56>(v2051)
   t58 = extract<55:48>(v2051)
   t59 = extract<47:40>(v2051)
   t60 = extract<39:32>(v2051)
   t61 = extract<31:24>(v2051)
   t62 = extract<23:16>(v2051)
   t63 = extract<15:8>(v2051)
   t64 = extract<63:56>(v2053)
   t65 = extract<55:48>(v2053)
   t66 = extract<47:40>(v2053)
   t67 = extract<39:32>(v2053)
   t68 = extract<31:24>(v2053)
   t69 = extract<23:16>(v2053)
   t70 = extract<15:8>(v2053)
   t71 = extract<63:56>(v2055)
   t72 = extract<55:48>(v2055)
   t73 = extract<47:40>(v2055)
   t74 = extract<39:32>(v2055)
   t75 = extract<31:24>(v2055)
   t76 = extract<23:16>(v2055)
   t77 = extract<15:8>(v2055)
   t78 = extract<63:56>(v2057)
   t79 = extract<55:48>(v2057)
   t80 = extract<47:40>(v2057)
   t81 = extract<39:32>(v2057)
   t82 = extract<31:24>(v2057)
   t83 = extract<23:16>(v2057)
   t84 = extract<15:8>(v2057)
   t85 = extract<63:56>(v2403)
   t86 = extract<55:48>(v2403)
   t87 = extract<47:40>(v2403)
   t88 = extract<39:32>(v2403)
   t89 = extract<31:24>(v2403)
   t90 = extract<23:16>(v2403)
   t91 = extract<15:8>(v2403)
   t92 = extract<63:56>(v2059)
   t93 = extract<55:48>(v2059)
   t94 = extract<47:40>(v2059)
   t95 = extract<39:32>(v2059)
   t96 = extract<31:24>(v2059)
   t97 = extract<23:16>(v2059)
   t98 = extract<15:8>(v2059)
   t99 = extract<63:56>(v2049)
  t100 = extract<55:48>(v2049)
  t101 = extract<47:40>(v2049)
  t102 = extract<39:32>(v2049)
  t103 = extract<31:24>(v2049)
  t104 = extract<23:16>(v2049)
  t105 = extract<15:8>(v2049)
  t106 = extract<63:56>(v2792)
  t107 = extract<55:48>(v2792)
  t108 = extract<47:40>(v2792)
  t109 = extract<39:32>(v2792)
  t110 = extract<31:24>(v2792)
  t111 = extract<23:16>(v2792)
  t112 = extract<15:8>(v2792)
  t113 = (v2818 - 0x10)
  t114 = (extract<31:0>(v2809) + zext<?>(v2827))
  t115 = extract<63:56>(v3037)
  t116 = extract<55:48>(v3037)
  t117 = extract<47:40>(v3037)
  t118 = extract<39:32>(v3037)
  t119 = extract<31:24>(v3037)
  t120 = extract<23:16>(v3037)
  t121 = extract<15:8>(v3037)
  t122 = extract<63:56>(v3091)
  t123 = extract<55:48>(v3091)
  t124 = extract<47:40>(v3091)
  t125 = extract<39:32>(v3091)
  t126 = extract<31:24>(v3091)
  t127 = extract<23:16>(v3091)
  t128 = extract<15:8>(v3091)
  t129 = (extract<31:0>(v3135) + zext<?>(v3144))
  t130 = extract<31:0>(v2866)
  t131 = extract<63:56>(v5785)
  t132 = extract<55:48>(v5785)
  t133 = extract<47:40>(v5785)
  t134 = extract<39:32>(v5785)
  t135 = extract<31:24>(v5785)
  t136 = extract<23:16>(v5785)
  t137 = extract<15:8>(v5785)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14158164e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14279639e: mov rbp, rsp
    rbp = v2770;

    // 0x1427963a8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1427963b7: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1427963bf: lea rdx, [rcx + 0x10]
    rdx = t1;

    // 0x1427963c3: shr rcx, 0x29
    rcx = t2;

    // 0x1427963d1: and rdx, rax
    rdx = t3;

    // 0x1427963d8: adc ecx, 0
    rcx = t4;

    // 0x1427963db: shl rcx, 0x29
    rcx = t5;

    // 0x1427963df: or rcx, rdx
    rcx = t6;

    // 0x1427963ef: setb r14b
    r14 = t7;

    // 0x142796404: seta bl
    rbx = t8;

    // 0x142796448: mov r8, rdx
    r8 = v2955;

    // 0x14279644b: sub r8, rcx
    r8 = t9;

    // 0x14279644e: imul r8, rdi
    r8 = v2959;

    // 0x14279646c: imul r10, qword ptr [r12 + 0x50]
    r10 = t10;

    // 0x14279647f: mov rbx, r9
    rbx = v2805;

    // 0x14279648e: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x142796496: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1427964ab: mov r9, qword ptr [r12 + 0x90]
    r9 = v2267;

    // 0x1427964ba: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1427964c9: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1427964d1: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1427964e4: mov rcx, r9
    rcx = v3104;

    // 0x1427964ea: lea r8, [r10 + r9]
    r8 = v2990;

    // 0x1427964ee: and r8, rax
    r8 = t11;

    // 0x1427964f1: mov rax, r9
    rax = v3104;

    // 0x1427964f4: mov r13, r9
    r13 = v3104;

    // 0x1427964fb: shr r10, 0x29
    r10 = t12;

    // 0x142796502: adc r10d, eax
    r10 = t13;

    // 0x142796505: shl r10, 0x29
    r10 = t14;

    // 0x142796509: or r10, r8
    r10 = t15;

    // 0x14279650c: mov r11, rdx
    r11 = v2955;

    // 0x14279650f: sub r11, r10
    r11 = t16;

    // 0x142796512: imul r11, rdi
    r11 = v3175;

    // 0x14279653c: mov ecx, r14d
    rcx = t17;

    // 0x14279653f: or cl, dl
    rcx = t18;

    // 0x142796548: add rcx, rsi
    rcx = v3016;

    // 0x14279654f: mov rdi, r15
    rdi = v3089;

    // 0x142796568: mov rax, rdi
    rax = v3272;

    // 0x14279656e: mov rsi, rax
    rsi = v3287;

    // 0x142796571: mov rcx, rdx
    rcx = v3288;

    // 0x142796583: mov rbx, r15
    rbx = v3089;

    // 0x142796586: mov rax, r15
    rax = v3089;

    // 0x1427965a6: add rax, rsi
    rax = v3292;

    // 0x1427965b5: lea rcx, [rax + r9]
    rcx = v3373;

    // 0x1427965bc: add r9, r9
    r9 = v3377;

    // 0x1427965bf: mov rsi, rcx
    rsi = v3375;

    // 0x1427965c2: sub rcx, r9
    rcx = v3375;

    // 0x1427965c8: mov r8, rax
    r8 = v3357;

    // 0x1427965d2: mov rdx, rax
    rdx = v3357;

    // 0x14279660a: mov r15, r8
    r15 = v3525;

    // 0x14279661b: mov rdx, rbx
    rdx = v3314;

    // 0x14279661e: xor rdx, rax
    rdx = v3545;

    // 0x142796625: mov rcx, rdx
    rcx = v3556;

    // 0x14279662c: mov r8, rdx
    r8 = v3556;

    // 0x142796643: mov rdi, rbx
    rdi = v3314;

    // 0x142796646: xor rdi, rsi
    rdi = v3592;

    // 0x14279664d: mov rcx, rdi
    rcx = v3603;

    // 0x142796654: mov rdx, rdi
    rdx = v3603;

    // 0x142796673: mov rsi, rbx
    rsi = v3314;

    // 0x142796676: xor rsi, rax
    rsi = v3647;

    // 0x14279667d: mov rcx, rsi
    rcx = v3658;

    // 0x142796684: mov r9, rsi
    r9 = v3658;

    // 0x1427966af: mov rsi, rbx
    rsi = v3314;

    // 0x1427966b2: xor rsi, rax
    rsi = v3714;

    // 0x1427966b9: mov rcx, rsi
    rcx = v3725;

    // 0x1427966c0: mov r9, rsi
    r9 = v3725;

    // 0x14279670b: mov r9, rbx
    r9 = v3314;

    // 0x14279670e: xor r9, rdi
    r9 = v3825;

    // 0x142796715: mov rcx, r9
    rcx = v3836;

    // 0x142796720: mov r12, r9
    r12 = v3836;

    // 0x14279674b: mov r8, rcx
    r8 = v3908;

    // 0x14279675c: mov rdi, r13
    rdi = v3126;

    // 0x14279675f: xor rdi, rsi
    rdi = v3928;

    // 0x142796766: mov rcx, rdi
    rcx = v3939;

    // 0x14279676d: mov rdx, rdi
    rdx = v3939;

    // 0x142796784: mov r12, r13
    r12 = v3126;

    // 0x142796787: xor r12, r9
    r12 = v3975;

    // 0x14279678e: mov rcx, r12
    rcx = v3986;

    // 0x142796795: mov rdi, r12
    rdi = v3986;

    // 0x1427967b7: mov r9, r13
    r9 = v3126;

    // 0x1427967ba: xor r9, rsi
    r9 = v4037;

    // 0x1427967c1: mov rcx, r9
    rcx = v4048;

    // 0x1427967c8: mov r12, r9
    r12 = v4048;

    // 0x1427967fa: mov r12, qword ptr [rbp - 0x10]
    r12 = v2805;

    // 0x142796819: sub rsi, rax
    rsi = v4141;

    // 0x14279681c: imul rsi, r8
    rsi = v4143;

    // 0x142796838: mov r10, r13
    r10 = v3126;

    // 0x14279683b: mov r8, r13
    r8 = v3126;

    // 0x142796842: xor r10, r9
    r10 = v4170;

    // 0x142796849: mov rcx, r10
    rcx = v4194;

    // 0x142796850: mov r11, r10
    r11 = v4194;

    // 0x142796864: mov r13, qword ptr [rbp - 0x18]
    r13 = v3251;

    // 0x142796898: mov r9, rdi
    r9 = v4281;

    // 0x1427968a9: xor r8, rdi
    r8 = v4301;

    // 0x1427968b0: mov rcx, r8
    rcx = v4310;

    // 0x1427968b7: mov r13, r8
    r13 = v4310;

    // 0x1427968cb: add rsi, rax
    rsi = v4151;

    // 0x1427968ce: mov rax, r13
    rax = v4350;

    // 0x1427968eb: mov rdi, rbx
    rdi = v3314;

    // 0x1427968ee: xor rdi, rdx
    rdi = v4385;

    // 0x1427968f5: mov rcx, rdi
    rcx = v4396;

    // 0x1427968fc: mov rax, rdi
    rax = v4396;

    // 0x14279690a: add r14, rsi
    r14 = v4357;

    // 0x14279691e: mov rdi, rbx
    rdi = v3314;

    // 0x142796921: xor rdi, rsi
    rdi = v4448;

    // 0x142796928: mov rcx, rdi
    rcx = v4459;

    // 0x14279692f: mov rdx, rdi
    rdx = v4459;

    // 0x14279694d: mov rdi, rbx
    rdi = v3314;

    // 0x142796950: mov r8, rbx
    r8 = v3314;

    // 0x142796953: xor rdi, rsi
    rdi = v4506;

    // 0x14279695a: mov rcx, rdi
    rcx = v4519;

    // 0x142796961: mov r9, rdi
    r9 = v4519;

    // 0x142796978: mov rdx, rcx
    rdx = v4550;

    // 0x1427969b6: imul r9, rcx
    r9 = v4621;

    // 0x1427969ba: mov rcx, rdx
    rcx = v4557;

    // 0x1427969cd: mov rdi, r8
    rdi = v4510;

    // 0x1427969d4: xor rdi, rsi
    rdi = v4657;

    // 0x1427969db: mov rcx, rdi
    rcx = v4679;

    // 0x1427969e2: mov r11, rdi
    r11 = v4679;

    // 0x142796a16: mov rdi, r8
    rdi = v4510;

    // 0x142796a19: xor rdi, rsi
    rdi = v4751;

    // 0x142796a20: mov rcx, rdi
    rcx = v4762;

    // 0x142796a27: mov r11, rdi
    r11 = v4762;

    // 0x142796a62: mov r10, qword ptr [rbp - 0x80]
    r10 = v3050;

    // 0x142796a66: mov rsi, r10
    rsi = v4857;

    // 0x142796a70: mov rcx, rsi
    rcx = v4868;

    // 0x142796a77: mov rdx, rsi
    rdx = v4868;

    // 0x142796a8b: mov rax, r10
    rax = v4857;

    // 0x142796a95: mov rcx, rax
    rcx = v4908;

    // 0x142796a9c: mov rbx, rax
    rbx = v4908;

    // 0x142796ace: mov r8, r10
    r8 = v4857;

    // 0x142796ad8: mov rcx, r8
    rcx = v4986;

    // 0x142796adf: mov rbx, r8
    rbx = v4986;

    // 0x142796ae6: shr rbx, cl
    rbx = v5001;

    // 0x142796b0a: mov r8, r10
    r8 = v4857;

    // 0x142796b14: mov rcx, r8
    rcx = v5053;

    // 0x142796b1b: mov rbx, r8
    rbx = v5053;

    // 0x142796b43: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x142796b4f: mov r15, qword ptr [rbp - 0x30]
    r15 = v3222;

    // 0x142796b56: lea rsi, [r9 + rdi]
    rsi = v4642;

    // 0x142796b8d: mov r11, r10
    r11 = v4857;

    // 0x142796b97: mov rcx, r11
    rcx = v5213;

    // 0x142796b9e: mov r10, r11
    r10 = v5213;

    // 0x142796bb2: mov rcx, r10
    rcx = v5253;

    // 0x142796bbb: sub rcx, rdi
    rcx = v5270;

    // 0x142796bbe: sub rcx, rax
    rcx = v5278;

    // 0x142796bd2: add rsi, rax
    rsi = v5304;

    // 0x142796bd9: add rsi, rdx
    rsi = v5312;

    // 0x142796bea: mov r11, qword ptr [rbp - 0x98]
    r11 = v3076;

    // 0x142796bf4: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3037;

    // 0x142796bfb: sub rdx, rax
    rdx = t19;

    // 0x142796c08: add rcx, rdx
    rcx = t20;

    // 0x142796c0f: mov rdx, r15
    rdx = v5195;

    // 0x142796c16: mov r14, qword ptr [rbp - 0x40]
    r14 = v5162;

    // 0x142796c1a: or rdx, r14
    rdx = v5391;

    // 0x142796c4c: or r8, rdx
    r8 = v5393;

    // 0x142796c53: add r9, rcx
    r9 = v5445;

    // 0x142796c6f: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x142796c84: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3063;

    // 0x142796c94: mov rsi, r9
    rsi = v5534;

    // 0x142796c97: mov r12, r9
    r12 = v5534;

    // 0x142796ca6: or r9, rsi
    r9 = v5565;

    // 0x142796ca9: or rdi, qword ptr [rbp - 0xb0]
    rdi = v2931;

    // 0x142796cb3: mov rsi, rdi
    rsi = v5579;

    // 0x142796cb6: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4629;

    // 0x142796cba: or rsi, rbx
    rsi = v5596;

    // 0x142796cbd: or rsi, r14
    rsi = v5598;

    // 0x142796cc0: mov rcx, r14
    rcx = v5391;

    // 0x142796cc3: or rsi, r15
    rsi = v5605;

    // 0x142796cc6: mov r15, qword ptr [rbp - 0x28]
    r15 = v4793;

    // 0x142796cca: or rsi, r15
    rsi = v5614;

    // 0x142796ccd: mov r14, qword ptr [rbp - 0x20]
    r14 = v4281;

    // 0x142796cd1: or rsi, r14
    rsi = v5623;

    // 0x142796cd4: imul rsi, r12
    rsi = v5586;

    // 0x142796ce2: or r15, rbx
    r15 = v5596;

    // 0x142796ce5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3126;

    // 0x142796ce9: mov r9, qword ptr [rbp - 0x58]
    r9 = v4510;

    // 0x142796ced: sub r9, rsi
    r9 = v5671;

    // 0x142796cf0: or rdi, r14
    rdi = v5630;

    // 0x142796cf7: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3525;

    // 0x142796cfb: sub rbx, rsi
    rbx = v5692;

    // 0x142796cfe: add rsi, rdi
    rsi = v5688;

    // 0x142796d01: sub rbx, rdi
    rbx = v5694;

    // 0x142796d04: sub r9, rdi
    r9 = v5673;

    // 0x142796d07: imul rbx, r15
    rbx = v5710;

    // 0x142796d0b: add rsi, rbx
    rsi = v5726;

    // 0x142796d15: add r9, rsi
    r9 = v5730;

    // 0x142796d1f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2792;

    // 0x142796d26: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3091;

    // 0x142796d2d: sub rsi, rdx
    rsi = t21;

    // 0x142796d34: add rsi, rdx
    rsi = v5769;

    // 0x142796d4f: mov r9, qword ptr [rbp - 0x70]
    r9 = v3908;

    // 0x142796d65: add rdx, r11
    rdx = v5341;

    // 0x142796d68: sub r11, rsi
    r11 = v5341;

    // 0x142796d78: mov r11, qword ptr [rbp - 0x88]
    r11 = v4123;

    // 0x142796d7f: imul r8, r11
    r8 = v5844;

    // 0x142796d83: add r8, rsi
    r8 = v5854;

    // 0x142796d9d: lea rdi, [r8 + rsi]
    rdi = v5858;

    // 0x142796da1: sub r10, rsi
    r10 = v5888;

    // 0x142796db1: mov rbx, rcx
    rbx = v5612;

    // 0x142796db8: sub r10, rsi
    r10 = v5898;

    // 0x142796dcc: add rdi, rsi
    rdi = v5940;

    // 0x142796ddc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5195;

    // 0x142796de4: add rsi, r8
    rsi = v5958;

    // 0x142796e06: add rdi, rsi
    rdi = v5997;

    // 0x142796e09: imul rdi, r11
    rdi = v5999;

    // 0x142796e22: sub rsi, r8
    rsi = v6011;

    // 0x142796e32: imul r9, r15
    r9 = v6037;

    // 0x142796e4a: sub rsi, r10
    rsi = v6049;

    // 0x142796e57: add rdx, r8
    rdx = v6091;

    // 0x142796e5d: add rdx, r10
    rdx = v6107;

    // 0x142796e60: add rdx, rsi
    rdx = v6115;

    // 0x142796e74: mov r12, rax
    r12 = v5497;

    // 0x142796e7e: pop rbp
    rbp = v2057;

    // 0x14039733d: mov rsp, r12
    rsp = v6149;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5466;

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
    r14 = v2054;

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
    rax = v5750;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v5785;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039734d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t22;
    *(uint8_t*)0x7fff001fee4e = t23;
    *(uint8_t*)0x7fff001fee4d = t24;
    *(uint8_t*)0x7fff001fee4c = t25;
    *(uint8_t*)0x7fff001fee4b = t26;
    *(uint8_t*)0x7fff001fee4a = t27;
    *(uint8_t*)0x7fff001fee49 = t28;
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
    *(uint8_t*)0x7fff001fee77 = t29;
    *(uint8_t*)0x7fff001fee76 = t30;
    *(uint8_t*)0x7fff001fee75 = t31;
    *(uint8_t*)0x7fff001fee74 = t32;
    *(uint8_t*)0x7fff001fee73 = t33;
    *(uint8_t*)0x7fff001fee72 = t34;
    *(uint8_t*)0x7fff001fee71 = t35;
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
    *(uint8_t*)0x7fff001fee97 = t36;
    *(uint8_t*)0x7fff001fee96 = t37;
    *(uint8_t*)0x7fff001fee95 = t38;
    *(uint8_t*)0x7fff001fee94 = t39;
    *(uint8_t*)0x7fff001fee93 = t40;
    *(uint8_t*)0x7fff001fee92 = t41;
    *(uint8_t*)0x7fff001fee91 = t42;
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
    *(uint8_t*)0x7fff001feecf = t43;
    *(uint8_t*)0x7fff001feece = t44;
    *(uint8_t*)0x7fff001feecd = t45;
    *(uint8_t*)0x7fff001feecc = t46;
    *(uint8_t*)0x7fff001feecb = t47;
    *(uint8_t*)0x7fff001feeca = t48;
    *(uint8_t*)0x7fff001feec9 = t49;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t50;
    *(uint8_t*)0x7fff001fee26 = t51;
    *(uint8_t*)0x7fff001fee25 = t52;
    *(uint8_t*)0x7fff001fee24 = t53;
    *(uint8_t*)0x7fff001fee23 = t54;
    *(uint8_t*)0x7fff001fee22 = t55;
    *(uint8_t*)0x7fff001fee21 = t56;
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
    *(uint8_t*)0x7fff001fef2f = t57;
    *(uint8_t*)0x7fff001fef2e = t58;
    *(uint8_t*)0x7fff001fef2d = t59;
    *(uint8_t*)0x7fff001fef2c = t60;
    *(uint8_t*)0x7fff001fef2b = t61;
    *(uint8_t*)0x7fff001fef2a = t62;
    *(uint8_t*)0x7fff001fef29 = t63;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t64;
    *(uint8_t*)0x7fff001fef3e = t65;
    *(uint8_t*)0x7fff001fef3d = t66;
    *(uint8_t*)0x7fff001fef3c = t67;
    *(uint8_t*)0x7fff001fef3b = t68;
    *(uint8_t*)0x7fff001fef3a = t69;
    *(uint8_t*)0x7fff001fef39 = t70;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t71;
    *(uint8_t*)0x7fff001fef46 = t72;
    *(uint8_t*)0x7fff001fef45 = t73;
    *(uint8_t*)0x7fff001fef44 = t74;
    *(uint8_t*)0x7fff001fef43 = t75;
    *(uint8_t*)0x7fff001fef42 = t76;
    *(uint8_t*)0x7fff001fef41 = t77;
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
    *(uint8_t*)0x7fff001fef67 = t78;
    *(uint8_t*)0x7fff001fef66 = t79;
    *(uint8_t*)0x7fff001fef65 = t80;
    *(uint8_t*)0x7fff001fef64 = t81;
    *(uint8_t*)0x7fff001fef63 = t82;
    *(uint8_t*)0x7fff001fef62 = t83;
    *(uint8_t*)0x7fff001fef61 = t84;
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
    *(uint8_t*)0x7fff001fef97 = t85;
    *(uint8_t*)0x7fff001fef96 = t86;
    *(uint8_t*)0x7fff001fef95 = t87;
    *(uint8_t*)0x7fff001fef94 = t88;
    *(uint8_t*)0x7fff001fef93 = t89;
    *(uint8_t*)0x7fff001fef92 = t90;
    *(uint8_t*)0x7fff001fef91 = t91;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t92;
    *(uint8_t*)0x7fff001fef9e = t93;
    *(uint8_t*)0x7fff001fef9d = t94;
    *(uint8_t*)0x7fff001fef9c = t95;
    *(uint8_t*)0x7fff001fef9b = t96;
    *(uint8_t*)0x7fff001fef9a = t97;
    *(uint8_t*)0x7fff001fef99 = t98;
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
    *(uint8_t*)0x7fff001fefb7 = t99;
    *(uint8_t*)0x7fff001fefb6 = t100;
    *(uint8_t*)0x7fff001fefb5 = t101;
    *(uint8_t*)0x7fff001fefb4 = t102;
    *(uint8_t*)0x7fff001fefb3 = t103;
    *(uint8_t*)0x7fff001fefb2 = t104;
    *(uint8_t*)0x7fff001fefb1 = t105;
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

    // 0x140424bcc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14158165f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141581670: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14279639d: push rbp
    *(uint8_t*)0x7fff001fee37 = t78;
    *(uint8_t*)0x7fff001fee36 = t79;
    *(uint8_t*)0x7fff001fee35 = t80;
    *(uint8_t*)0x7fff001fee34 = t81;
    *(uint8_t*)0x7fff001fee33 = t82;
    *(uint8_t*)0x7fff001fee32 = t83;
    *(uint8_t*)0x7fff001fee31 = t84;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427963b0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t106;
    *(uint8_t*)0x7fff001fed76 = t107;
    *(uint8_t*)0x7fff001fed75 = t108;
    *(uint8_t*)0x7fff001fed74 = t109;
    *(uint8_t*)0x7fff001fed73 = t110;
    *(uint8_t*)0x7fff001fed72 = t111;
    *(uint8_t*)0x7fff001fed71 = t112;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1427963d4: cmp rdx, 0x10
    *(bytes<0>*)<sym> = t113;

    // 0x1427963d8: adc ecx, 0
    *(bytes<0>*)<sym> = t114;

    // 0x1427963ec: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x11a7c01e85720177;

    // 0x1427963f3: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142796401: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x11a7c01e85720178;

    // 0x142796416: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1cd2561cfdeff184;

    // 0x14279641d: mov dword ptr [rbp - 0x20], esi
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x14279642c: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x1cd2561cfdeff183;

    // 0x142796433: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2931;

    // 0x142796482: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x142796492: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x89;
    *(uint8_t*)0x7fff001fedfe = 0x2f;
    *(uint8_t*)0x7fff001fedfd = 0xa2;
    *(uint8_t*)0x7fff001fedfc = 0xc8;
    *(uint8_t*)0x7fff001fedfb = 0x42;
    *(uint8_t*)0x7fff001fedfa = 0x74;
    *(uint8_t*)0x7fff001fedf9 = 0x5a;
    *(uint64_t*)0x7fff001fedf8 = v3024;

    // 0x14279649b: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t115;
    *(uint8_t*)0x7fff001fed96 = t116;
    *(uint8_t*)0x7fff001fed95 = t117;
    *(uint8_t*)0x7fff001fed94 = t118;
    *(uint8_t*)0x7fff001fed93 = t119;
    *(uint8_t*)0x7fff001fed92 = t120;
    *(uint8_t*)0x7fff001fed91 = t121;
    *(uint64_t*)0x7fff001fed90 = v3037;

    // 0x1427964a7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x4;
    *(uint64_t*)0x7fff001fedb0 = v3050;

    // 0x1427964b3: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3063;

    // 0x1427964c2: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3076;

    // 0x1427964d9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t122;
    *(uint8_t*)0x7fff001fed7e = t123;
    *(uint8_t*)0x7fff001fed7d = t124;
    *(uint8_t*)0x7fff001fed7c = t125;
    *(uint8_t*)0x7fff001fed7b = t126;
    *(uint8_t*)0x7fff001fed7a = t127;
    *(uint8_t*)0x7fff001fed79 = t128;
    *(uint64_t*)0x7fff001fed78 = v3091;

    // 0x1427964ff: cmp r8, rcx
    *(bytes<0>*)<sym> = v3117;

    // 0x142796502: adc r10d, eax
    *(bytes<0>*)<sym> = t129;

    // 0x142796532: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdfb2f62e92e23304;

    // 0x142796538: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3222;

    // 0x14279653c: mov ecx, r14d
    *(bytes<0>*)<sym> = t130;

    // 0x14279654b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3251;

    // 0x1427965e9: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427965f2: cmp rsi, rdx
    *(bytes<0>*)<sym> = v3434;

    // 0x14279660d: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x46;
    *(uint8_t*)0x7fff001fedce = 0x50;
    *(uint8_t*)0x7fff001fedcd = 0x54;
    *(uint8_t*)0x7fff001fedcc = 0x5b;
    *(uint8_t*)0x7fff001fedcb = 0x62;
    *(uint8_t*)0x7fff001fedca = 0x92;
    *(uint8_t*)0x7fff001fedc9 = 0x1b;
    *(uint64_t*)0x7fff001fedc8 = v3525;

    // 0x1427966e4: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x90;
    *(uint8_t*)0x7fff001feda6 = 0x73;
    *(uint8_t*)0x7fff001feda5 = 0xa5;
    *(uint8_t*)0x7fff001feda4 = 0xd8;
    *(uint8_t*)0x7fff001feda3 = 0xf3;
    *(uint8_t*)0x7fff001feda2 = 0xa3;
    *(uint8_t*)0x7fff001feda1 = 0x6f;
    *(uint64_t*)0x7fff001feda0 = v3781;

    // 0x14279671c: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14279673e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x240f2de73639d8f4;

    // 0x14279674e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3908;

    // 0x142796808: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4123;

    // 0x142796827: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14279683e: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3126;

    // 0x142796868: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v3532;

    // 0x142796886: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x82da1cc6629be293;

    // 0x14279689b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4281;

    // 0x14279697b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x38;
    *(uint8_t*)0x7fff001fede6 = 0x1d;
    *(uint8_t*)0x7fff001fede5 = 0xd8;
    *(uint8_t*)0x7fff001fede4 = 0x34;
    *(uint8_t*)0x7fff001fede3 = 0xf6;
    *(uint8_t*)0x7fff001fede2 = 0xc4;
    *(uint8_t*)0x7fff001fede1 = 0x94;
    *(uint64_t*)0x7fff001fede0 = v4550;

    // 0x142796996: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x12;
    *(uint8_t*)0x7fff001fedee = 0x49;
    *(uint8_t*)0x7fff001feded = 0xb7;
    *(uint8_t*)0x7fff001fedec = 0x13;
    *(uint8_t*)0x7fff001fedeb = 0xc5;
    *(uint8_t*)0x7fff001fedea = 0x4e;
    *(uint8_t*)0x7fff001fede9 = 0x3a;
    *(uint64_t*)0x7fff001fede8 = v4590;

    // 0x1427969b2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4629;

    // 0x1427969d0: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4510;

    // 0x142796a37: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4793;

    // 0x142796b6e: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5162;

    // 0x142796c12: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x142796c6b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x19;
    *(uint8_t*)0x7fff001fee26 = 0x3f;
    *(uint8_t*)0x7fff001fee25 = 0x56;
    *(uint8_t*)0x7fff001fee24 = 0x8c;
    *(uint8_t*)0x7fff001fee23 = 0xf8;
    *(uint8_t*)0x7fff001fee22 = 0xd9;
    *(uint8_t*)0x7fff001fee21 = 0xc0;
    *(uint64_t*)0x7fff001fee20 = v5478;

    // 0x142796c73: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x19;
    *(uint8_t*)0x7fff001fee46 = 0x3f;
    *(uint8_t*)0x7fff001fee45 = 0x56;
    *(uint8_t*)0x7fff001fee44 = 0x8c;
    *(uint8_t*)0x7fff001fee43 = 0xf8;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xc0;
    *(uint64_t*)0x7fff001fee40 = v5478;

    // 0x142796c76: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0xf;
    *(uint8_t*)0x7fff001fee49 = 0x92;
    *(uint64_t*)0x7fff001fee48 = v5466;

    // 0x142796cdb: mov qword ptr [rax + 0x90], rsi
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v5643;

    // 0x142796d18: mov qword ptr [rax + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x46;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x54;
    *(uint8_t*)0x7fff001fef34 = 0x5b;
    *(uint8_t*)0x7fff001fef33 = 0x62;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x1b;
    *(uint64_t*)0x7fff001fef30 = v5750;

    // 0x142796d37: mov qword ptr [rax + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t131;
    *(uint8_t*)0x7fff001fefb6 = t132;
    *(uint8_t*)0x7fff001fefb5 = t133;
    *(uint8_t*)0x7fff001fefb4 = t134;
    *(uint8_t*)0x7fff001fefb3 = t135;
    *(uint8_t*)0x7fff001fefb2 = t136;
    *(uint8_t*)0x7fff001fefb1 = t137;
    *(uint64_t*)0x7fff001fefb0 = v5785;

    // 0x142796de7: mov qword ptr [rax + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x40;
    *(uint8_t*)0x7fff001fefd9 = 0x36;
    *(uint64_t*)0x7fff001fefd8 = v5972;

    // 0x140397340: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x140397345;

    // 0x14039734d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x140397351;

    // 0x4650545b629234c2: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = 0x3a;
```
