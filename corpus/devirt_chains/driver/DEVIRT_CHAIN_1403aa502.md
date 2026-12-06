# Devirtualized pseudocode — chain driver_1403aa502

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403aa502` |
| seed | `0xb4dbcc9e61f7fd01` |
| insns_emulated | `4000` |
| expected_insns | `403` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x537c660572a7b0b7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 403 |
| raw mem_writes | 7828 |
| stmts after lifting | 8231 |
| constant-only writes before fold | 7907 |
| constant-only writes after fold  | 7907 |
| byte-stores coalesced | 69 |
| stmts killed by DCE | 7415 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x537c660572a79519
   rcx = 0x14032bad0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x537c660572a7b0b9
```

## CSE common sub-expressions

```
    t1 = (v4087 - v4079)
    t2 = (v4097 + v4089)
    t3 = (v4228 * v4230)
    t4 = (v4358 & 0xffffffffffffff00)
    t5 = (v4367 | v4360)
    t6 = (v4376 * v4369)
    t7 = (v4382 * v4369)
    t8 = (v4384 + v4356)
    t9 = (v4423 + v4378)
   t10 = (v4446 * v4165)
   t11 = extract<63:56>(v2048)
   t12 = extract<55:48>(v2048)
   t13 = extract<47:40>(v2048)
   t14 = extract<39:32>(v2048)
   t15 = extract<31:24>(v2048)
   t16 = extract<23:16>(v2048)
   t17 = extract<15:8>(v2048)
   t18 = extract<63:56>(v2050)
   t19 = extract<55:48>(v2050)
   t20 = extract<47:40>(v2050)
   t21 = extract<39:32>(v2050)
   t22 = extract<31:24>(v2050)
   t23 = extract<23:16>(v2050)
   t24 = extract<15:8>(v2050)
   t25 = extract<63:56>(v2054)
   t26 = extract<55:48>(v2054)
   t27 = extract<47:40>(v2054)
   t28 = extract<39:32>(v2054)
   t29 = extract<31:24>(v2054)
   t30 = extract<23:16>(v2054)
   t31 = extract<15:8>(v2054)
   t32 = extract<63:56>(v2058)
   t33 = extract<55:48>(v2058)
   t34 = extract<47:40>(v2058)
   t35 = extract<39:32>(v2058)
   t36 = extract<31:24>(v2058)
   t37 = extract<23:16>(v2058)
   t38 = extract<15:8>(v2058)
   t39 = extract<63:56>(v2056)
   t40 = extract<55:48>(v2056)
   t41 = extract<47:40>(v2056)
   t42 = extract<39:32>(v2056)
   t43 = extract<31:24>(v2056)
   t44 = extract<23:16>(v2056)
   t45 = extract<15:8>(v2056)
   t46 = extract<63:56>(v2051)
   t47 = extract<55:48>(v2051)
   t48 = extract<47:40>(v2051)
   t49 = extract<39:32>(v2051)
   t50 = extract<31:24>(v2051)
   t51 = extract<23:16>(v2051)
   t52 = extract<15:8>(v2051)
   t53 = extract<63:56>(v2053)
   t54 = extract<55:48>(v2053)
   t55 = extract<47:40>(v2053)
   t56 = extract<39:32>(v2053)
   t57 = extract<31:24>(v2053)
   t58 = extract<23:16>(v2053)
   t59 = extract<15:8>(v2053)
   t60 = extract<63:56>(v2055)
   t61 = extract<55:48>(v2055)
   t62 = extract<47:40>(v2055)
   t63 = extract<39:32>(v2055)
   t64 = extract<31:24>(v2055)
   t65 = extract<23:16>(v2055)
   t66 = extract<15:8>(v2055)
   t67 = extract<63:56>(v2057)
   t68 = extract<55:48>(v2057)
   t69 = extract<47:40>(v2057)
   t70 = extract<39:32>(v2057)
   t71 = extract<31:24>(v2057)
   t72 = extract<23:16>(v2057)
   t73 = extract<15:8>(v2057)
   t74 = extract<63:56>(v2403)
   t75 = extract<55:48>(v2403)
   t76 = extract<47:40>(v2403)
   t77 = extract<39:32>(v2403)
   t78 = extract<31:24>(v2403)
   t79 = extract<23:16>(v2403)
   t80 = extract<15:8>(v2403)
   t81 = extract<63:56>(v2059)
   t82 = extract<55:48>(v2059)
   t83 = extract<47:40>(v2059)
   t84 = extract<39:32>(v2059)
   t85 = extract<31:24>(v2059)
   t86 = extract<23:16>(v2059)
   t87 = extract<15:8>(v2059)
   t88 = extract<63:56>(v2049)
   t89 = extract<55:48>(v2049)
   t90 = extract<47:40>(v2049)
   t91 = extract<39:32>(v2049)
   t92 = extract<31:24>(v2049)
   t93 = extract<23:16>(v2049)
   t94 = extract<15:8>(v2049)
   t95 = extract<63:56>(v3081)
   t96 = extract<55:48>(v3081)
   t97 = extract<47:40>(v3081)
   t98 = extract<39:32>(v3081)
   t99 = extract<31:24>(v3081)
  t100 = extract<23:16>(v3081)
  t101 = extract<15:8>(v3081)
  t102 = extract<63:56>(v3146)
  t103 = extract<55:48>(v3146)
  t104 = extract<47:40>(v3146)
  t105 = extract<39:32>(v3146)
  t106 = extract<31:24>(v3146)
  t107 = extract<23:16>(v3146)
  t108 = extract<15:8>(v3146)
  t109 = extract<63:56>(v3205)
  t110 = extract<55:48>(v3205)
  t111 = extract<47:40>(v3205)
  t112 = extract<39:32>(v3205)
  t113 = extract<31:24>(v3205)
  t114 = extract<23:16>(v3205)
  t115 = extract<15:8>(v3205)
  t116 = extract<63:56>(v3218)
  t117 = extract<55:48>(v3218)
  t118 = extract<47:40>(v3218)
  t119 = extract<39:32>(v3218)
  t120 = extract<31:24>(v3218)
  t121 = extract<23:16>(v3218)
  t122 = extract<15:8>(v3218)
  t123 = extract<63:56>(v4240)
  t124 = extract<55:48>(v4240)
  t125 = extract<47:40>(v4240)
  t126 = extract<39:32>(v4240)
  t127 = extract<31:24>(v4240)
  t128 = extract<23:16>(v4240)
  t129 = extract<15:8>(v4240)
  t130 = extract<63:56>(v4427)
  t131 = extract<55:48>(v4427)
  t132 = extract<47:40>(v4427)
  t133 = extract<39:32>(v4427)
  t134 = extract<31:24>(v4427)
  t135 = extract<23:16>(v4427)
  t136 = extract<15:8>(v4427)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14153b5b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14011485d: mov rbp, rsp
    rbp = v2770;

    // 0x140114864: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14011486c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140114874: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1401148d2: add r11, rax
    r11 = v2862;

    // 0x1401148e2: mov rsi, r10
    rsi = v2805;

    // 0x1401148f3: mov rax, rsi
    rax = v2913;

    // 0x1401148f9: mov rdi, rax
    rdi = v2924;

    // 0x14011490c: mov rax, rcx
    rax = v2904;

    // 0x140114912: add rax, rdi
    rax = v2929;

    // 0x14011491f: lea rcx, [rax + rdi]
    rcx = v2958;

    // 0x140114932: add rdi, rdi
    rdi = v2972;

    // 0x140114935: mov rsi, rcx
    rsi = v2960;

    // 0x140114938: sub rcx, rdi
    rcx = v2960;

    // 0x14011493b: mov rdi, rax
    rdi = v2950;

    // 0x140114947: mov rdi, rax
    rdi = v2950;

    // 0x140114966: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140114972: mov rax, r12
    rax = v2673;

    // 0x140114981: mov r9, qword ptr [rax + 0xc0]
    r9 = v2390;

    // 0x14011498e: mov rsi, qword ptr [rax + 0xe8]
    rsi = v2051;

    // 0x1401149b5: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1401149c0: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1401149e3: mov rdi, r10
    rdi = v2805;

    // 0x1401149e6: xor rdi, rsi
    rdi = v3244;

    // 0x1401149ed: mov rcx, rdi
    rcx = v3255;

    // 0x1401149f4: mov rax, rdi
    rax = v3255;

    // 0x140114a0b: mov rbx, r10
    rbx = v2805;

    // 0x140114a0e: xor rbx, r11
    rbx = v3291;

    // 0x140114a15: mov rcx, rbx
    rcx = v3302;

    // 0x140114a1c: mov rdi, rbx
    rdi = v3302;

    // 0x140114a3e: mov r11, r10
    r11 = v2805;

    // 0x140114a41: xor r11, rsi
    r11 = v3353;

    // 0x140114a48: mov rcx, r11
    rcx = v3364;

    // 0x140114a4f: mov rbx, r11
    rbx = v3364;

    // 0x140114a87: mov r11, r10
    r11 = v2805;

    // 0x140114a8a: xor r11, rsi
    r11 = v3430;

    // 0x140114a91: mov rcx, r11
    rcx = v3441;

    // 0x140114a98: mov rbx, r11
    rbx = v3441;

    // 0x140114acc: mov r11, r10
    r11 = v2805;

    // 0x140114acf: xor r11, rdi
    r11 = v3513;

    // 0x140114ad6: mov rcx, r11
    rcx = v3524;

    // 0x140114add: mov rbx, r11
    rbx = v3524;

    // 0x140114b10: mov r11, r12
    r11 = v3115;

    // 0x140114b1a: mov rcx, r11
    rcx = v3608;

    // 0x140114b21: mov rax, r11
    rax = v3608;

    // 0x140114b38: mov r14, r12
    r14 = v3115;

    // 0x140114b42: mov rcx, r14
    rcx = v3655;

    // 0x140114b49: mov rbx, r14
    rbx = v3655;

    // 0x140114b6b: mov r11, r12
    r11 = v3115;

    // 0x140114b75: mov rcx, r11
    rcx = v3717;

    // 0x140114b7c: mov r15, r11
    r15 = v3717;

    // 0x140114bb7: mov rsi, r12
    rsi = v3115;

    // 0x140114bc1: mov rcx, rsi
    rcx = v3800;

    // 0x140114bc8: mov r11, rsi
    r11 = v3800;

    // 0x140114bf0: mov r11, qword ptr [rbp - 0x18]
    r11 = v2807;

    // 0x140114c01: sub rsi, r13
    rsi = v3871;

    // 0x140114c0b: mov r15, rax
    r15 = v3881;

    // 0x140114c31: mov rcx, r12
    rcx = v3927;

    // 0x140114c38: mov r8, r12
    r8 = v3927;

    // 0x140114c5d: sub r8, r13
    r8 = v3967;

    // 0x140114c60: sub r8, rsi
    r8 = v3995;

    // 0x140114c70: add r13, qword ptr [rbp - 0x20]
    r13 = v2792;

    // 0x140114c74: add r13, rsi
    r13 = v4021;

    // 0x140114c88: add rcx, rbx
    rcx = v4039;

    // 0x140114c9f: mov rax, qword ptr [rbp - 0x48]
    rax = v3081;

    // 0x140114ca3: sub rax, r13
    rax = t1;

    // 0x140114cb0: add r14, rax
    r14 = t2;

    // 0x140114ccf: or rdi, r15
    rdi = v3887;

    // 0x140114ce0: mov r8, qword ptr [rbp - 0x40]
    r8 = v3174;

    // 0x140114d05: mov r11, qword ptr [rbp - 0x50]
    r11 = v3218;

    // 0x140114d09: lea rcx, [rbx + r11]
    rcx = v4165;

    // 0x140114d11: or rdi, rdx
    rdi = v3911;

    // 0x140114d25: add r14, rdi
    r14 = v4186;

    // 0x140114d28: mov r13, qword ptr [rbp - 0x58]
    r13 = v2673;

    // 0x140114d2c: mov rax, qword ptr [rbp - 0x10]
    rax = v4051;

    // 0x140114d42: mov rax, qword ptr [rbp - 0x60]
    rax = v3146;

    // 0x140114d46: imul rdi, rax
    rdi = t3;

    // 0x140114d4e: add rdi, rax
    rdi = v4230;

    // 0x140114d5b: sub r15, r10
    r15 = v4259;

    // 0x140114d62: add r15, r10
    r15 = v4142;

    // 0x140114d65: add r15, r8
    r15 = v4132;

    // 0x140114d79: mov rax, qword ptr [rbp - 0x68]
    rax = v3192;

    // 0x140114d85: add rdi, rax
    rdi = v4308;

    // 0x140114d8f: mov r15, qword ptr [rbp - 0x18]
    r15 = v2807;

    // 0x140114d9e: mov rax, qword ptr [rbp - 0x70]
    rax = v3205;

    // 0x140114da2: mov r10, rax
    r10 = v4356;

    // 0x140114da5: and r10, 0xffffffffffffff00
    r10 = t4;

    // 0x140114db0: or rdi, r10
    rdi = t5;

    // 0x140114dbd: imul r10, rdi
    r10 = t6;

    // 0x140114dcb: imul r14, rdi
    r14 = t7;

    // 0x140114dcf: add r14, rax
    r14 = t8;

    // 0x140114de3: or rdi, rdx
    rdi = v4409;

    // 0x140114de6: imul rdi, r14
    rdi = v4388;

    // 0x140114dea: add rdi, r10
    rdi = t9;

    // 0x140114dfe: imul rdi, r11
    rdi = t10;

    // 0x140114e02: add rdi, rbx
    rdi = v4448;

    // 0x140114e05: sub rdi, rcx
    rdi = v4452;

    // 0x140114e08: add rcx, r9
    rcx = v4148;

    // 0x140114e1c: add r9, rdi
    r9 = v4486;

    // 0x140114e34: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3976;

    // 0x140114e3c: add rax, rcx
    rax = v4511;

    // 0x140114e50: add rax, r12
    rax = v4544;

    // 0x140114e58: sub r12, rax
    r12 = v4115;

    // 0x140114e65: add rdi, r12
    rdi = v4566;

    // 0x140114e6c: add rsi, qword ptr [rbp - 0x38]
    rsi = v3125;

    // 0x140114e70: add rsi, rax
    rsi = v4580;

    // 0x140114e73: add rsi, rdi
    rsi = v4588;

    // 0x140114e87: mov r12, r13
    r12 = v4202;

    // 0x140114e8e: pop rbp
    rbp = v2057;

    // 0x1403f495f: mov rsp, r12
    rsp = v4622;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4194;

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
    r9 = v4240;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v4287;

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
    r10 = v4318;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4427;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v4490;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f496f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t11;
    *(uint8_t*)0x7fff001fee4e = t12;
    *(uint8_t*)0x7fff001fee4d = t13;
    *(uint8_t*)0x7fff001fee4c = t14;
    *(uint8_t*)0x7fff001fee4b = t15;
    *(uint8_t*)0x7fff001fee4a = t16;
    *(uint8_t*)0x7fff001fee49 = t17;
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
    *(uint8_t*)0x7fff001fee77 = t18;
    *(uint8_t*)0x7fff001fee76 = t19;
    *(uint8_t*)0x7fff001fee75 = t20;
    *(uint8_t*)0x7fff001fee74 = t21;
    *(uint8_t*)0x7fff001fee73 = t22;
    *(uint8_t*)0x7fff001fee72 = t23;
    *(uint8_t*)0x7fff001fee71 = t24;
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
    *(uint8_t*)0x7fff001fee97 = t25;
    *(uint8_t*)0x7fff001fee96 = t26;
    *(uint8_t*)0x7fff001fee95 = t27;
    *(uint8_t*)0x7fff001fee94 = t28;
    *(uint8_t*)0x7fff001fee93 = t29;
    *(uint8_t*)0x7fff001fee92 = t30;
    *(uint8_t*)0x7fff001fee91 = t31;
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
    *(uint8_t*)0x7fff001feecf = t32;
    *(uint8_t*)0x7fff001feece = t33;
    *(uint8_t*)0x7fff001feecd = t34;
    *(uint8_t*)0x7fff001feecc = t35;
    *(uint8_t*)0x7fff001feecb = t36;
    *(uint8_t*)0x7fff001feeca = t37;
    *(uint8_t*)0x7fff001feec9 = t38;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t39;
    *(uint8_t*)0x7fff001fee26 = t40;
    *(uint8_t*)0x7fff001fee25 = t41;
    *(uint8_t*)0x7fff001fee24 = t42;
    *(uint8_t*)0x7fff001fee23 = t43;
    *(uint8_t*)0x7fff001fee22 = t44;
    *(uint8_t*)0x7fff001fee21 = t45;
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
    *(uint8_t*)0x7fff001fef2f = t46;
    *(uint8_t*)0x7fff001fef2e = t47;
    *(uint8_t*)0x7fff001fef2d = t48;
    *(uint8_t*)0x7fff001fef2c = t49;
    *(uint8_t*)0x7fff001fef2b = t50;
    *(uint8_t*)0x7fff001fef2a = t51;
    *(uint8_t*)0x7fff001fef29 = t52;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t53;
    *(uint8_t*)0x7fff001fef3e = t54;
    *(uint8_t*)0x7fff001fef3d = t55;
    *(uint8_t*)0x7fff001fef3c = t56;
    *(uint8_t*)0x7fff001fef3b = t57;
    *(uint8_t*)0x7fff001fef3a = t58;
    *(uint8_t*)0x7fff001fef39 = t59;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t60;
    *(uint8_t*)0x7fff001fef46 = t61;
    *(uint8_t*)0x7fff001fef45 = t62;
    *(uint8_t*)0x7fff001fef44 = t63;
    *(uint8_t*)0x7fff001fef43 = t64;
    *(uint8_t*)0x7fff001fef42 = t65;
    *(uint8_t*)0x7fff001fef41 = t66;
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
    *(uint8_t*)0x7fff001fef67 = t67;
    *(uint8_t*)0x7fff001fef66 = t68;
    *(uint8_t*)0x7fff001fef65 = t69;
    *(uint8_t*)0x7fff001fef64 = t70;
    *(uint8_t*)0x7fff001fef63 = t71;
    *(uint8_t*)0x7fff001fef62 = t72;
    *(uint8_t*)0x7fff001fef61 = t73;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t74;
    *(uint8_t*)0x7fff001fef96 = t75;
    *(uint8_t*)0x7fff001fef95 = t76;
    *(uint8_t*)0x7fff001fef94 = t77;
    *(uint8_t*)0x7fff001fef93 = t78;
    *(uint8_t*)0x7fff001fef92 = t79;
    *(uint8_t*)0x7fff001fef91 = t80;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t81;
    *(uint8_t*)0x7fff001fef9e = t82;
    *(uint8_t*)0x7fff001fef9d = t83;
    *(uint8_t*)0x7fff001fef9c = t84;
    *(uint8_t*)0x7fff001fef9b = t85;
    *(uint8_t*)0x7fff001fef9a = t86;
    *(uint8_t*)0x7fff001fef99 = t87;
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
    *(uint8_t*)0x7fff001fefb7 = t88;
    *(uint8_t*)0x7fff001fefb6 = t89;
    *(uint8_t*)0x7fff001fefb5 = t90;
    *(uint8_t*)0x7fff001fefb4 = t91;
    *(uint8_t*)0x7fff001fefb3 = t92;
    *(uint8_t*)0x7fff001fefb2 = t93;
    *(uint8_t*)0x7fff001fefb1 = t94;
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

    // 0x1403aa519: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14153b5c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14153b5d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14011485c: push rbp
    *(uint8_t*)0x7fff001fee37 = t67;
    *(uint8_t*)0x7fff001fee36 = t68;
    *(uint8_t*)0x7fff001fee35 = t69;
    *(uint8_t*)0x7fff001fee34 = t70;
    *(uint8_t*)0x7fff001fee33 = t71;
    *(uint8_t*)0x7fff001fee32 = t72;
    *(uint8_t*)0x7fff001fee31 = t73;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140114868: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x7;
    *(uint8_t*)0x7fff001fee16 = 0x33;
    *(uint8_t*)0x7fff001fee15 = 0x5;
    *(uint8_t*)0x7fff001fee14 = 0xb3;
    *(uint8_t*)0x7fff001fee13 = 0x5;
    *(uint8_t*)0x7fff001fee12 = 0xb9;
    *(uint8_t*)0x7fff001fee11 = 0x98;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x14011487c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x88;
    *(uint8_t*)0x7fff001fee1e = 0xd8;
    *(uint8_t*)0x7fff001fee1d = 0x1f;
    *(uint8_t*)0x7fff001fee1c = 0x61;
    *(uint8_t*)0x7fff001fee1b = 0xac;
    *(uint8_t*)0x7fff001fee1a = 0x6f;
    *(uint8_t*)0x7fff001fee19 = 0xd8;
    *(uint64_t*)0x7fff001fee18 = v2807;

    // 0x140114897: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf243460b69ce584f;

    // 0x14011489a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1401148ab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf243460b69ce5850;

    // 0x14011495e: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14011496b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t95;
    *(uint8_t*)0x7fff001fedee = t96;
    *(uint8_t*)0x7fff001feded = t97;
    *(uint8_t*)0x7fff001fedec = t98;
    *(uint8_t*)0x7fff001fedeb = t99;
    *(uint8_t*)0x7fff001fedea = t100;
    *(uint8_t*)0x7fff001fede9 = t101;
    *(uint64_t*)0x7fff001fede8 = v3081;

    // 0x14011496f: cmp rsi, rdi
    *(bytes<0>*)<sym> = v3029;

    // 0x140114975: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x140114988: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3125;

    // 0x140114995: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t102;
    *(uint8_t*)0x7fff001fedd6 = t103;
    *(uint8_t*)0x7fff001fedd5 = t104;
    *(uint8_t*)0x7fff001fedd4 = t105;
    *(uint8_t*)0x7fff001fedd3 = t106;
    *(uint8_t*)0x7fff001fedd2 = t107;
    *(uint8_t*)0x7fff001fedd1 = t108;
    *(uint64_t*)0x7fff001fedd0 = v3146;

    // 0x1401149a6: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x53;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0x66;
    *(uint8_t*)0x7fff001fedf4 = 0x5;
    *(uint8_t*)0x7fff001fedf3 = 0x72;
    *(uint8_t*)0x7fff001fedf2 = 0xa7;
    *(uint8_t*)0x7fff001fedf1 = 0x95;
    *(uint64_t*)0x7fff001fedf0 = v3174;

    // 0x1401149b1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3192;

    // 0x1401149bc: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t109;
    *(uint8_t*)0x7fff001fedc6 = t110;
    *(uint8_t*)0x7fff001fedc5 = t111;
    *(uint8_t*)0x7fff001fedc4 = t112;
    *(uint8_t*)0x7fff001fedc3 = t113;
    *(uint8_t*)0x7fff001fedc2 = t114;
    *(uint8_t*)0x7fff001fedc1 = t115;
    *(uint64_t*)0x7fff001fedc0 = v3205;

    // 0x1401149c7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t116;
    *(uint8_t*)0x7fff001fede6 = t117;
    *(uint8_t*)0x7fff001fede5 = t118;
    *(uint8_t*)0x7fff001fede4 = t119;
    *(uint8_t*)0x7fff001fede3 = t120;
    *(uint8_t*)0x7fff001fede2 = t121;
    *(uint8_t*)0x7fff001fede1 = t122;
    *(uint64_t*)0x7fff001fede0 = v3218;

    // 0x1401149d5: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x7fff001ff00f = 0x53;
    *(uint8_t*)0x7fff001ff00e = 0x7c;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x5;
    *(uint8_t*)0x7fff001ff00b = 0x72;
    *(uint8_t*)0x7fff001ff00a = 0xa7;
    *(uint8_t*)0x7fff001ff009 = 0x95;
    *(uint64_t*)0x7fff001ff008 = v3174;

    // 0x140114afd: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7d280edadc6f3c6d;

    // 0x140114c0e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3881;

    // 0x140114c59: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x65;
    *(uint8_t*)0x7fff001fee06 = 0x20;
    *(uint8_t*)0x7fff001fee05 = 0x96;
    *(uint8_t*)0x7fff001fee04 = 0xa;
    *(uint8_t*)0x7fff001fee03 = 0xd8;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0x7f;
    *(uint64_t*)0x7fff001fee00 = v3976;

    // 0x140114c8b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x3f;
    *(uint8_t*)0x7fff001fee26 = 0x9a;
    *(uint8_t*)0x7fff001fee25 = 0x47;
    *(uint8_t*)0x7fff001fee24 = 0x44;
    *(uint8_t*)0x7fff001fee23 = 0x37;
    *(uint8_t*)0x7fff001fee22 = 0x66;
    *(uint8_t*)0x7fff001fee21 = 0xe3;
    *(uint64_t*)0x7fff001fee20 = v4051;

    // 0x140114d30: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0x3f;
    *(uint8_t*)0x7fff001fee46 = 0x9a;
    *(uint8_t*)0x7fff001fee45 = 0x47;
    *(uint8_t*)0x7fff001fee44 = 0x44;
    *(uint8_t*)0x7fff001fee43 = 0x37;
    *(uint8_t*)0x7fff001fee42 = 0x66;
    *(uint8_t*)0x7fff001fee41 = 0xe3;
    *(uint64_t*)0x7fff001fee40 = v4204;

    // 0x140114d34: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xba;
    *(uint64_t*)0x7fff001fee48 = v4194;

    // 0x140114d51: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t123;
    *(uint8_t*)0x7fff001fef2e = t124;
    *(uint8_t*)0x7fff001fef2d = t125;
    *(uint8_t*)0x7fff001fef2c = t126;
    *(uint8_t*)0x7fff001fef2b = t127;
    *(uint8_t*)0x7fff001fef2a = t128;
    *(uint8_t*)0x7fff001fef29 = t129;
    *(uint64_t*)0x7fff001fef28 = v4240;

    // 0x140114d68: mov qword ptr [r13 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x53;
    *(uint8_t*)0x7fff001fef36 = 0x7c;
    *(uint8_t*)0x7fff001fef35 = 0x66;
    *(uint8_t*)0x7fff001fef34 = 0x5;
    *(uint8_t*)0x7fff001fef33 = 0x72;
    *(uint8_t*)0x7fff001fef32 = 0xa7;
    *(uint8_t*)0x7fff001fef31 = 0x95;
    *(uint64_t*)0x7fff001fef30 = v4287;

    // 0x140114d88: mov qword ptr [r13 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v4318;

    // 0x140114ded: mov qword ptr [r13 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t130;
    *(uint8_t*)0x7fff001fef96 = t131;
    *(uint8_t*)0x7fff001fef95 = t132;
    *(uint8_t*)0x7fff001fef94 = t133;
    *(uint8_t*)0x7fff001fef93 = t134;
    *(uint8_t*)0x7fff001fef92 = t135;
    *(uint8_t*)0x7fff001fef91 = t136;
    *(uint64_t*)0x7fff001fef90 = v4427;

    // 0x140114e1f: mov qword ptr [r13 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v4490;

    // 0x140114e3f: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xaa;
    *(uint8_t*)0x7fff001fefde = 0x89;
    *(uint8_t*)0x7fff001fefdd = 0x8b;
    *(uint8_t*)0x7fff001fefdc = 0x2;
    *(uint8_t*)0x7fff001fefdb = 0x67;
    *(uint8_t*)0x7fff001fefda = 0x3e;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint64_t*)0x7fff001fefd8 = v4525;

    // 0x1403f4962: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4967;

    // 0x1403f496f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1403f4973;

    // 0x537c660572a7b0b7: add byte ptr [rax], al
    *(uint8_t*)0x537c660572a79519 = 0x50;
```
