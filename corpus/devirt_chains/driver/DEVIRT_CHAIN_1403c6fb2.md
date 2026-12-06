# Devirtualized pseudocode — chain driver_1403c6fb2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6fb2` |
| seed | `0x7c838ce2360bd8bb` |
| insns_emulated | `4000` |
| expected_insns | `5113` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14120af31` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3752 |
| raw mem_writes | 1838 |
| stmts after lifting | 5590 |
| constant-only writes before fold | 4220 |
| constant-only writes after fold  | 4220 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 2992 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0xa
   rdx = 0x0
   r12 = 0xa243db1283f66cd1
   r13 = 0xffffffffffffffff
   rsp = 0x7fff001feae0
   rip = 0x14120af34
```

## CSE common sub-expressions

```
    t1 = (v10969 - v10971)
    t2 = (v10989 - v10971)
    t3 = (v10996 - v10981)
    t4 = (v11012 + v11004)
    t5 = (v10981 + v10971)
    t6 = (v11030 + v11056)
    t7 = -(v11056)
    t8 = (v11138 + v11060)
    t9 = (v16683 * v16685)
   t10 = (v16685 - v16676)
   t11 = (v16691 + v16715)
   t12 = (v16715 - v16719)
   t13 = (v16723 + v16691)
   t14 = (v16731 - v16676)
   t15 = (v16687 + v16741)
   t16 = (v16719 + v16676)
   t17 = (v16785 - v16801)
   t18 = (v16793 + v16801)
   t19 = (v16821 + v16813)
   t20 = (v16823 + v16831)
   t21 = (v22345 * v22347)
   t22 = (v22347 - v22337)
   t23 = (v22353 + v22361)
   t24 = (v22349 - v22337)
   t25 = (v22385 + v22361)
   t26 = (v22422 - v22410)
   t27 = (v22363 - v22430)
   t28 = (v22438 - v22456)
   t29 = (v22470 + v22460)
   t30 = (v22337 + v22430)
   t31 = (v22446 - v22468)
   t32 = (v22484 + v22468)
   t33 = (v22492 - v22480)
   t34 = (v22500 + v22480)
   t35 = (v22524 + v22516)
   t36 = (v22526 + v22534)
   t37 = extract<63:56>(v2048)
   t38 = extract<55:48>(v2048)
   t39 = extract<47:40>(v2048)
   t40 = extract<39:32>(v2048)
   t41 = extract<31:24>(v2048)
   t42 = extract<23:16>(v2048)
   t43 = extract<15:8>(v2048)
   t44 = extract<63:56>(v2050)
   t45 = extract<55:48>(v2050)
   t46 = extract<47:40>(v2050)
   t47 = extract<39:32>(v2050)
   t48 = extract<31:24>(v2050)
   t49 = extract<23:16>(v2050)
   t50 = extract<15:8>(v2050)
   t51 = extract<63:56>(v2054)
   t52 = extract<55:48>(v2054)
   t53 = extract<47:40>(v2054)
   t54 = extract<39:32>(v2054)
   t55 = extract<31:24>(v2054)
   t56 = extract<23:16>(v2054)
   t57 = extract<15:8>(v2054)
   t58 = extract<63:56>(v2058)
   t59 = extract<55:48>(v2058)
   t60 = extract<47:40>(v2058)
   t61 = extract<39:32>(v2058)
   t62 = extract<31:24>(v2058)
   t63 = extract<23:16>(v2058)
   t64 = extract<15:8>(v2058)
   t65 = extract<63:56>(v2056)
   t66 = extract<55:48>(v2056)
   t67 = extract<47:40>(v2056)
   t68 = extract<39:32>(v2056)
   t69 = extract<31:24>(v2056)
   t70 = extract<23:16>(v2056)
   t71 = extract<15:8>(v2056)
   t72 = extract<63:56>(v2051)
   t73 = extract<55:48>(v2051)
   t74 = extract<47:40>(v2051)
   t75 = extract<39:32>(v2051)
   t76 = extract<31:24>(v2051)
   t77 = extract<23:16>(v2051)
   t78 = extract<15:8>(v2051)
   t79 = extract<63:56>(v2053)
   t80 = extract<55:48>(v2053)
   t81 = extract<47:40>(v2053)
   t82 = extract<39:32>(v2053)
   t83 = extract<31:24>(v2053)
   t84 = extract<23:16>(v2053)
   t85 = extract<15:8>(v2053)
   t86 = extract<63:56>(v2055)
   t87 = extract<55:48>(v2055)
   t88 = extract<47:40>(v2055)
   t89 = extract<39:32>(v2055)
   t90 = extract<31:24>(v2055)
   t91 = extract<23:16>(v2055)
   t92 = extract<15:8>(v2055)
   t93 = extract<63:56>(v2057)
   t94 = extract<55:48>(v2057)
   t95 = extract<47:40>(v2057)
   t96 = extract<39:32>(v2057)
   t97 = extract<31:24>(v2057)
   t98 = extract<23:16>(v2057)
   t99 = extract<15:8>(v2057)
  t100 = extract<63:56>(v2403)
  t101 = extract<55:48>(v2403)
  t102 = extract<47:40>(v2403)
  t103 = extract<39:32>(v2403)
  t104 = extract<31:24>(v2403)
  t105 = extract<23:16>(v2403)
  t106 = extract<15:8>(v2403)
  t107 = extract<63:56>(v2059)
  t108 = extract<55:48>(v2059)
  t109 = extract<47:40>(v2059)
  t110 = extract<39:32>(v2059)
  t111 = extract<31:24>(v2059)
  t112 = extract<23:16>(v2059)
  t113 = extract<15:8>(v2059)
  t114 = extract<63:56>(v2049)
  t115 = extract<55:48>(v2049)
  t116 = extract<47:40>(v2049)
  t117 = extract<39:32>(v2049)
  t118 = extract<31:24>(v2049)
  t119 = extract<23:16>(v2049)
  t120 = extract<15:8>(v2049)
  t121 = extract<63:56>(v2805)
  t122 = extract<55:48>(v2805)
  t123 = extract<47:40>(v2805)
  t124 = extract<39:32>(v2805)
  t125 = extract<31:24>(v2805)
  t126 = extract<23:16>(v2805)
  t127 = extract<15:8>(v2805)
  t128 = extract<63:56>(v2818)
  t129 = extract<55:48>(v2818)
  t130 = extract<47:40>(v2818)
  t131 = extract<39:32>(v2818)
  t132 = extract<31:24>(v2818)
  t133 = extract<23:16>(v2818)
  t134 = extract<15:8>(v2818)
  t135 = extract<63:56>(v2995)
  t136 = extract<55:48>(v2995)
  t137 = extract<47:40>(v2995)
  t138 = extract<39:32>(v2995)
  t139 = extract<31:24>(v2995)
  t140 = extract<23:16>(v2995)
  t141 = extract<15:8>(v2995)
  t142 = extract<63:56>(v3034)
  t143 = extract<55:48>(v3034)
  t144 = extract<47:40>(v3034)
  t145 = extract<39:32>(v3034)
  t146 = extract<31:24>(v3034)
  t147 = extract<23:16>(v3034)
  t148 = extract<15:8>(v3034)
  t149 = extract<63:56>(v11193)
  t150 = extract<55:48>(v11193)
  t151 = extract<47:40>(v11193)
  t152 = extract<39:32>(v11193)
  t153 = extract<31:24>(v11193)
  t154 = extract<23:16>(v11193)
  t155 = extract<15:8>(v11193)
  t156 = extract<63:56>(v11429)
  t157 = extract<55:48>(v11429)
  t158 = extract<47:40>(v11429)
  t159 = extract<39:32>(v11429)
  t160 = extract<31:24>(v11429)
  t161 = extract<23:16>(v11429)
  t162 = extract<15:8>(v11429)
  t163 = extract<63:56>(v16835)
  t164 = extract<55:48>(v16835)
  t165 = extract<47:40>(v16835)
  t166 = extract<39:32>(v16835)
  t167 = extract<31:24>(v16835)
  t168 = extract<23:16>(v16835)
  t169 = extract<15:8>(v16835)
  t170 = extract<63:56>(v22538)
  t171 = extract<55:48>(v22538)
  t172 = extract<47:40>(v22538)
  t173 = extract<39:32>(v22538)
  t174 = extract<31:24>(v22538)
  t175 = extract<23:16>(v22538)
  t176 = extract<15:8>(v22538)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140080ad9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141206f7b: mov rbp, rsp
    rbp = v2770;

    // 0x141206f7e: sub rsp, 0x350
    rsp = 0x7fff001feae0;

    // 0x141206f85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141206f90: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141206f9c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141206fb4: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141206fbc: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141206fea: mov rsi, rcx
    rsi = v2879;

    // 0x141206ff4: mov rax, rdx
    rax = v2844;

    // 0x141206ff7: mov r11, rdx
    r11 = v2844;

    // 0x14120702a: imul rdx, rsi
    rdx = v2927;

    // 0x14120702e: mov r8, rsi
    r8 = v2881;

    // 0x141207045: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141207054: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141207063: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141207090: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1412070bd: movdqu xmm0, xmmword ptr [rdx + r9]
    zmm0 = 0x0;

    // 0x1412070e0: imul rax, r8
    rax = v3094;

    // 0x1412070f1: mov r8, rcx
    r8 = v3108;

    // 0x14120712a: mov rax, r9
    rax = v3174;

    // 0x141207173: mov r9, rsi
    r9 = v2967;

    // 0x141207176: mov rax, rsi
    rax = v2967;

    // 0x141207187: mov rcx, rsi
    rcx = v2967;

    // 0x1412071a4: mov rcx, rsi
    rcx = v2967;

    // 0x1412071b7: mov rax, rsi
    rax = v2967;

    // 0x1412071d1: mov rax, rsi
    rax = v2967;

    // 0x1412071e3: or rcx, rax
    rcx = v3451;

    // 0x1412071fa: mov r8, rsi
    r8 = v2967;

    // 0x141207201: or r8, rcx
    r8 = v3467;

    // 0x141207204: mov r11, r13
    r11 = v2965;

    // 0x141207207: mov rax, r13
    rax = v2965;

    // 0x141207226: or r8, rax
    r8 = v3523;

    // 0x141207229: mov rax, rsi
    rax = v2967;

    // 0x141207231: mov r13, rax
    r13 = v3548;

    // 0x141207245: or r8, rax
    r8 = v3557;

    // 0x141207252: mov rdx, r8
    rdx = v3573;

    // 0x141207255: xor rdx, rax
    rdx = v3580;

    // 0x14120725c: mov rcx, rdx
    rcx = v3591;

    // 0x141207263: mov rsi, rdx
    rsi = v3591;

    // 0x141207270: mov r12, rsi
    r12 = v3620;

    // 0x14120727d: mov rsi, r8
    rsi = v3573;

    // 0x141207280: xor rsi, rdx
    rsi = v3629;

    // 0x141207287: mov rcx, rsi
    rcx = v3640;

    // 0x14120728e: mov rdi, rsi
    rdi = v3640;

    // 0x1412072a3: imul r10, rbx
    r10 = v3205;

    // 0x1412072ab: mov rax, r11
    rax = v3501;

    // 0x1412072f1: mov rdx, r8
    rdx = v3573;

    // 0x1412072f4: xor rdx, rax
    rdx = v3762;

    // 0x1412072fb: mov rcx, rdx
    rcx = v3784;

    // 0x141207302: mov rsi, rdx
    rsi = v3784;

    // 0x14120733f: xor r8, rax
    r8 = v3870;

    // 0x141207346: mov rcx, r8
    rcx = v3879;

    // 0x14120734d: mov rsi, r8
    rsi = v3879;

    // 0x14120737b: mov r8, r9
    r8 = v3282;

    // 0x141207385: mov rax, r9
    rax = v3282;

    // 0x141207393: mov rcx, r11
    rcx = v3501;

    // 0x1412073b8: mov rax, r8
    rax = v3954;

    // 0x14120741d: or r9, rdx
    r9 = v4181;

    // 0x141207428: mov rsi, r11
    rsi = v3501;

    // 0x14120742b: mov r14, r11
    r14 = v3501;

    // 0x141207478: or r9, rax
    r9 = v4310;

    // 0x14120747b: mov r8, qword ptr [rbp - 0x40]
    r8 = v2935;

    // 0x14120747f: mov rcx, r8
    rcx = v4333;

    // 0x14120748a: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x141207494: mov rcx, r15
    rcx = v4352;

    // 0x1412074a7: mov rdi, rcx
    rdi = v4363;

    // 0x1412074aa: mov rcx, rsi
    rcx = v4371;

    // 0x1412074be: or r9, rcx
    r9 = v4388;

    // 0x1412074d1: mov rsi, r15
    rsi = v4352;

    // 0x1412074fc: or r9, rax
    r9 = v4483;

    // 0x141207501: mov r13, qword ptr [rbp - 0x150]
    r13 = v2831;

    // 0x141207529: or r9, rcx
    r9 = v4520;

    // 0x141207572: or r9, rax
    r9 = v4627;

    // 0x141207575: mov rcx, r8
    rcx = v4333;

    // 0x141207580: mov rcx, r15
    rcx = v4352;

    // 0x1412075a7: or r9, rdi
    r9 = v4689;

    // 0x1412075b8: mov rdi, r15
    rdi = v4352;

    // 0x1412075e0: mov rcx, r9
    rcx = v4705;

    // 0x1412075e6: or rcx, rax
    rcx = v4778;

    // 0x1412075f3: mov r9, rcx
    r9 = v4796;

    // 0x1412075f6: mov rsi, rcx
    rsi = v4796;

    // 0x1412075f9: xor r9, rdi
    r9 = v4803;

    // 0x141207600: mov rcx, r9
    rcx = v4816;

    // 0x141207607: mov rax, r9
    rax = v4816;

    // 0x14120761e: mov r10, rsi
    r10 = v4807;

    // 0x141207621: mov r12, rsi
    r12 = v4807;

    // 0x141207624: xor r10, r9
    r10 = v4852;

    // 0x14120762b: mov rcx, r10
    rcx = v4865;

    // 0x141207632: mov rsi, r10
    rsi = v4865;

    // 0x141207670: mov rdi, r12
    rdi = v4856;

    // 0x14120767a: xor rdi, rax
    rdi = v4944;

    // 0x141207681: mov rcx, rdi
    rcx = v4966;

    // 0x141207688: mov r9, rdi
    r9 = v4966;

    // 0x1412076cb: mov rdi, r12
    rdi = v4856;

    // 0x1412076ce: xor rdi, rax
    rdi = v5059;

    // 0x1412076d5: mov rcx, rdi
    rcx = v5070;

    // 0x1412076dc: mov r9, rdi
    r9 = v5070;

    // 0x141207718: mov r12, r13
    r12 = v4508;

    // 0x14120771b: mov rcx, r13
    rcx = v4508;

    // 0x141207724: mov rdx, rcx
    rdx = v5162;

    // 0x141207729: mov rcx, r15
    rcx = v4352;

    // 0x141207734: mov rcx, r11
    rcx = v4514;

    // 0x14120773d: mov rdi, rdx
    rdi = v5209;

    // 0x14120774c: mov rsi, r13
    rsi = v4508;

    // 0x141207753: mov rdx, r15
    rdx = v4352;

    // 0x141207761: mov rdx, r11
    rdx = v4514;

    // 0x141207874: mov rcx, r12
    rcx = v5158;

    // 0x14120787f: mov rcx, r11
    rcx = v4514;

    // 0x1412078ac: mov rdi, r11
    rdi = v4514;

    // 0x1412078e2: mov rcx, rdx
    rcx = v5902;

    // 0x1412078f0: or r13, rcx
    r13 = v5917;

    // 0x1412078fb: mov rcx, r8
    rcx = v4333;

    // 0x141207902: mov r9, r15
    r9 = v4352;

    // 0x141207938: or r13, rax
    r13 = v6035;

    // 0x14120793b: mov rdi, r12
    rdi = v5158;

    // 0x141207942: mov rax, r11
    rax = v4514;

    // 0x141207952: mov rdi, rdx
    rdi = v6086;

    // 0x14120796d: or r13, rdi
    r13 = v6101;

    // 0x14120797c: mov r9, r11
    r9 = v4514;

    // 0x1412079b8: or r13, rax
    r13 = v6228;

    // 0x1412079c0: mov r14, qword ptr [rbp - 0x160]
    r14 = v3159;

    // 0x1412079e6: or r13, rcx
    r13 = v6274;

    // 0x141207a20: or r13, rax
    r13 = v6365;

    // 0x141207a23: mov rcx, r12
    rcx = v5158;

    // 0x141207a2a: mov rax, r11
    rax = v4514;

    // 0x141207a36: mov rcx, rdx
    rcx = v6414;

    // 0x141207a51: or r13, rcx
    r13 = v6429;

    // 0x141207a54: mov rdi, r15
    rdi = v4352;

    // 0x141207a5f: mov rcx, r12
    rcx = v5158;

    // 0x141207a66: mov r9, r15
    r9 = v4352;

    // 0x141207a6d: mov r10, r11
    r10 = v4514;

    // 0x141207aa2: or r13, rax
    r13 = v6567;

    // 0x141207aaf: mov r10, r13
    r10 = v6583;

    // 0x141207ab2: xor r10, rax
    r10 = v6590;

    // 0x141207ab9: mov rcx, r10
    rcx = v6601;

    // 0x141207ac0: mov rdx, r10
    rdx = v6601;

    // 0x141207acd: mov rsi, rdx
    rsi = v6630;

    // 0x141207ada: mov r8, r13
    r8 = v6583;

    // 0x141207add: xor r8, r10
    r8 = v6639;

    // 0x141207ae4: mov rcx, r8
    rcx = v6650;

    // 0x141207aeb: mov rdx, r8
    rdx = v6650;

    // 0x141207b26: mov rdx, r13
    rdx = v6583;

    // 0x141207b29: xor rdx, rax
    rdx = v6731;

    // 0x141207b30: mov rcx, rdx
    rcx = v6742;

    // 0x141207b37: mov r8, rdx
    r8 = v6742;

    // 0x141207b74: mov rdx, r13
    rdx = v6583;

    // 0x141207b77: xor rdx, rax
    rdx = v6826;

    // 0x141207b7e: mov rcx, rdx
    rcx = v6837;

    // 0x141207b85: mov r8, rdx
    r8 = v6837;

    // 0x141207bae: mov r8, qword ptr [rbp - 0x40]
    r8 = v2935;

    // 0x141207bf7: mov rsi, rdx
    rsi = v7034;

    // 0x141207c26: mov rdx, r8
    rdx = v6910;

    // 0x141207c5d: mov r10, qword ptr [rbp - 0x38]
    r10 = v5182;

    // 0x141207ca9: mov rcx, r8
    rcx = v6910;

    // 0x141207d0b: mov rcx, rsi
    rcx = v7451;

    // 0x141207d19: or r15, rcx
    r15 = v7466;

    // 0x141207d23: mov rcx, r12
    rcx = v5158;

    // 0x141207d2a: mov rdi, r11
    rdi = v4514;

    // 0x141207d65: or r15, rax
    r15 = v7595;

    // 0x141207d8f: or r15, rcx
    r15 = v7643;

    // 0x141207dc9: or r15, rax
    r15 = v7741;

    // 0x141207dcc: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3501;

    // 0x141207df0: mov rcx, rdx
    rcx = v7789;

    // 0x141207e04: or r15, rcx
    r15 = v7806;

    // 0x141207e3f: or r15, rax
    r15 = v7906;

    // 0x141207e42: mov rcx, rdi
    rcx = v7755;

    // 0x141207e71: or r15, rdx
    r15 = v7959;

    // 0x141207ea9: or r15, rax
    r15 = v8055;

    // 0x141207eb6: mov rdx, r15
    rdx = v8062;

    // 0x141207eb9: xor rdx, rax
    rdx = v8069;

    // 0x141207ec0: mov rcx, rdx
    rcx = v8080;

    // 0x141207ec7: mov rsi, rdx
    rsi = v8080;

    // 0x141207ed4: mov rdi, rsi
    rdi = v8109;

    // 0x141207ee1: mov rsi, r15
    rsi = v8062;

    // 0x141207ee4: xor rsi, rdx
    rsi = v8118;

    // 0x141207eeb: mov rcx, rsi
    rcx = v8129;

    // 0x141207ef2: mov r8, rsi
    r8 = v8129;

    // 0x141207f0a: mov r9, rdi
    r9 = v8158;

    // 0x141207f31: mov rdx, r15
    rdx = v8062;

    // 0x141207f34: xor rdx, rax
    rdx = v8210;

    // 0x141207f3b: mov rcx, rdx
    rcx = v8221;

    // 0x141207f42: mov rsi, rdx
    rsi = v8221;

    // 0x141207f81: mov rdx, r15
    rdx = v8062;

    // 0x141207f84: xor rdx, rax
    rdx = v8307;

    // 0x141207f8b: mov rcx, rdx
    rcx = v8318;

    // 0x141207f92: mov rsi, rdx
    rsi = v8318;

    // 0x141207fc0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3108;

    // 0x141207fc4: mov rax, qword ptr [rbp - 0x58]
    rax = v3215;

    // 0x141207fcb: mov r9, qword ptr [rbp - 0x28]
    r9 = v3684;

    // 0x141208008: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3263;

    // 0x14120800c: imul rdx, rax
    rdx = v8480;

    // 0x141208013: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v2844;

    // 0x141208020: mov r9, qword ptr [rbp - 0x50]
    r9 = v2881;

    // 0x141208024: imul rcx, r9
    rcx = v8486;

    // 0x14120802b: mov r10, rsi
    r10 = v8518;

    // 0x141208038: mov r12, qword ptr [rbp - 0x48]
    r12 = v2846;

    // 0x14120803f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3174;

    // 0x14120807a: imul r8, rax
    r8 = v8588;

    // 0x14120807e: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8551;

    // 0x14120809f: imul rax, r9
    rax = v8630;

    // 0x1412080eb: imul rdx, r9
    rdx = v8705;

    // 0x141208103: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2982;

    // 0x14120810a: mov rdx, rdi
    rdx = v8756;

    // 0x14120810d: xor rdx, rax
    rdx = v8754;

    // 0x141208114: mov rcx, rdx
    rcx = v8767;

    // 0x14120811b: mov rbx, rdx
    rbx = v8767;

    // 0x141208132: mov rsi, rdi
    rsi = v8756;

    // 0x141208135: xor rsi, rdx
    rsi = v8803;

    // 0x14120813c: mov rcx, rsi
    rcx = v8814;

    // 0x141208143: mov r14, rsi
    r14 = v8814;

    // 0x141208165: mov rdx, rdi
    rdx = v8756;

    // 0x141208168: xor rdx, rax
    rdx = v8865;

    // 0x14120816f: mov rcx, rdx
    rcx = v8876;

    // 0x141208176: mov rsi, rdx
    rsi = v8876;

    // 0x1412081ae: mov rsi, rdi
    rsi = v8756;

    // 0x1412081b1: xor rsi, rax
    rsi = v8942;

    // 0x1412081b8: mov rcx, rsi
    rcx = v8953;

    // 0x1412081bf: mov r8, rsi
    r8 = v8953;

    // 0x1412081f2: mov rsi, rdi
    rsi = v8756;

    // 0x1412081f5: mov r9, rdi
    r9 = v8756;

    // 0x1412081f8: xor rsi, rdx
    rsi = v9025;

    // 0x1412081ff: mov rcx, rsi
    rcx = v9038;

    // 0x141208206: mov r8, rsi
    r8 = v9038;

    // 0x14120822c: mov r8, rdx
    r8 = v9102;

    // 0x141208241: mov rsi, rdi
    rsi = v9108;

    // 0x141208244: xor rsi, rdx
    rsi = v9115;

    // 0x14120824b: mov rcx, rsi
    rcx = v9126;

    // 0x141208252: mov rbx, rsi
    rbx = v9126;

    // 0x141208259: shr rbx, cl
    rbx = v9141;

    // 0x14120825f: mov r14, r8
    r14 = v9155;

    // 0x141208277: mov rsi, rdi
    rsi = v9108;

    // 0x14120827a: xor rsi, rdx
    rsi = v9186;

    // 0x141208281: mov rcx, rsi
    rcx = v9197;

    // 0x141208288: mov rax, rsi
    rax = v9197;

    // 0x1412082a6: mov rsi, rdi
    rsi = v9108;

    // 0x1412082a9: xor rsi, rdx
    rsi = v9244;

    // 0x1412082b0: mov rcx, rsi
    rcx = v9255;

    // 0x1412082b7: mov r8, rsi
    r8 = v9255;

    // 0x1412082e9: mov rsi, r12
    rsi = v8530;

    // 0x1412082f4: mov r12, qword ptr [rbp - 0x18]
    r12 = v3161;

    // 0x141208309: sub rbx, r11
    rbx = v9359;

    // 0x14120830c: imul rbx, rsi
    rbx = v9361;

    // 0x141208310: or rdx, rcx
    rdx = v9286;

    // 0x141208320: mov r14, rdi
    r14 = v9108;

    // 0x141208323: xor r14, rsi
    r14 = v9382;

    // 0x14120832a: mov rcx, r14
    rcx = v9393;

    // 0x141208331: mov r8, r14
    r8 = v9393;

    // 0x141208363: mov r8, rsi
    r8 = v9463;

    // 0x141208374: xor rdi, rdx
    rdi = v9483;

    // 0x14120837b: mov rcx, rdi
    rcx = v9492;

    // 0x141208382: mov rsi, rdi
    rsi = v9492;

    // 0x14120839d: add rbx, r11
    rbx = v9369;

    // 0x1412083a0: mov rax, rsi
    rax = v9532;

    // 0x1412083bd: mov rax, r9
    rax = v9029;

    // 0x1412083c0: xor rax, rsi
    rax = v9578;

    // 0x1412083c7: mov rcx, rax
    rcx = v9589;

    // 0x1412083ce: mov r14, rax
    r14 = v9589;

    // 0x1412083e5: mov rdi, r9
    rdi = v9029;

    // 0x1412083e8: xor rdi, rdx
    rdi = v9625;

    // 0x1412083ef: mov rcx, rdi
    rcx = v9636;

    // 0x1412083f6: mov rax, rdi
    rax = v9636;

    // 0x141208418: mov rsi, r9
    rsi = v9029;

    // 0x14120841b: xor rsi, rdx
    rsi = v9687;

    // 0x141208422: mov rcx, rsi
    rcx = v9698;

    // 0x141208429: mov rdi, rsi
    rdi = v9698;

    // 0x141208457: imul r11, r8
    r11 = v9570;

    // 0x14120846e: mov rsi, r9
    rsi = v9029;

    // 0x141208471: mov r12, r9
    r12 = v9029;

    // 0x141208474: xor rsi, rdx
    rsi = v9783;

    // 0x14120847b: mov rcx, rsi
    rcx = v9796;

    // 0x141208482: mov rdi, rsi
    rdi = v9796;

    // 0x1412084b6: mov rdi, rdx
    rdi = v9864;

    // 0x1412084c3: mov rdx, r12
    rdx = v9787;

    // 0x1412084c6: xor rdx, r8
    rdx = v9868;

    // 0x1412084cd: mov rcx, rdx
    rcx = v9879;

    // 0x1412084d4: mov rsi, rdx
    rsi = v9879;

    // 0x14120850f: add rbx, r11
    rbx = v9957;

    // 0x14120851c: mov rsi, r9
    rsi = v9862;

    // 0x14120851f: xor rsi, r14
    rsi = v9995;

    // 0x141208526: mov rcx, rsi
    rcx = v10006;

    // 0x14120852d: mov r11, rsi
    r11 = v10006;

    // 0x141208541: mov rdi, r9
    rdi = v9862;

    // 0x141208544: xor rdi, rdx
    rdi = v10035;

    // 0x14120854b: mov rcx, rdi
    rcx = v10046;

    // 0x141208552: mov rax, rdi
    rax = v10046;

    // 0x141208584: mov rsi, r9
    rsi = v9862;

    // 0x141208587: xor rsi, rdx
    rsi = v10113;

    // 0x14120858e: mov rcx, rsi
    rcx = v10124;

    // 0x141208595: mov rdi, rsi
    rdi = v10124;

    // 0x1412085b6: mov r8, qword ptr [rbp - 0x50]
    r8 = v2881;

    // 0x1412085bd: mov r10, qword ptr [rbp - 0x48]
    r10 = v2846;

    // 0x1412085d8: imul r11, rdx
    r11 = v10195;

    // 0x1412085ed: mov rsi, r9
    rsi = v9862;

    // 0x1412085f0: mov r12, r9
    r12 = v9862;

    // 0x1412085fa: xor rsi, rdx
    rsi = v10229;

    // 0x141208601: mov rcx, rsi
    rcx = v10253;

    // 0x141208608: mov rdi, rsi
    rdi = v10253;

    // 0x14120860f: shr rdi, cl
    rdi = v10268;

    // 0x14120863d: mov rsi, r12
    rsi = v10233;

    // 0x141208640: xor rsi, rdx
    rsi = v10326;

    // 0x141208647: mov rcx, rsi
    rcx = v10337;

    // 0x14120864e: mov rdi, rsi
    rdi = v10337;

    // 0x141208670: mov rax, rdi
    rax = v10386;

    // 0x141208683: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3573;

    // 0x14120868a: xor rdi, rdx
    rdi = v10422;

    // 0x141208691: mov rcx, rdi
    rcx = v10433;

    // 0x141208698: mov rsi, rdi
    rsi = v10433;

    // 0x1412086ba: mov rdi, rsi
    rdi = v10483;

    // 0x1412086ce: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4856;

    // 0x1412086d5: xor rdx, rax
    rdx = v10503;

    // 0x1412086dc: mov rcx, rdx
    rcx = v10514;

    // 0x1412086e3: mov r12, rdx
    r12 = v10514;

    // 0x1412086fa: xor r13, rdx
    r13 = v10550;

    // 0x141208701: mov rcx, r13
    rcx = v10559;

    // 0x141208708: mov rsi, r13
    rsi = v10559;

    // 0x141208723: xor r15, rdx
    r15 = v10599;

    // 0x14120872a: mov rcx, r15
    rcx = v10608;

    // 0x141208731: mov r13, r15
    r13 = v10608;

    // 0x141208781: mov rax, rdi
    rax = v10490;

    // 0x14120878a: sub rax, r14
    rax = v10743;

    // 0x1412087a7: add rbx, r14
    rbx = v10785;

    // 0x1412087c6: imul rcx, rdx
    rcx = v10769;

    // 0x1412087d4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2805;

    // 0x1412087db: mov r14, qword ptr [rbp - 0x90]
    r14 = v9862;

    // 0x1412087e2: sub rsi, r14
    rsi = v10852;

    // 0x1412087ee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9463;

    // 0x1412087f2: or rcx, qword ptr [rbp - 0x78]
    rcx = v10873;

    // 0x1412087fd: mov rax, qword ptr [rbp - 0x40]
    rax = v9341;

    // 0x141208801: or rax, qword ptr [rbp - 0x80]
    rax = v10893;

    // 0x141208805: or rax, rcx
    rax = v10895;

    // 0x141208812: mov r15, rdx
    r15 = v10822;

    // 0x141208820: imul rcx, rsi
    rcx = v10856;

    // 0x141208824: mov r11, rcx
    r11 = v10963;

    // 0x141208827: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2818;

    // 0x14120882e: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v2995;

    // 0x141208835: sub rcx, rdi
    rcx = t1;

    // 0x141208838: imul rax, rcx
    rax = v10973;

    // 0x14120883c: mov rsi, rcx
    rsi = v10973;

    // 0x14120884c: sub rcx, rdi
    rcx = t2;

    // 0x14120884f: sub rcx, rax
    rcx = t3;

    // 0x14120885c: add rdx, rcx
    rdx = t4;

    // 0x141208862: add rax, rdi
    rax = t5;

    // 0x141208865: or r9, qword ptr [rbp - 0x18]
    r9 = v10203;

    // 0x141208870: imul rdx, r9
    rdx = v11014;

    // 0x141208874: add rax, rdx
    rax = t6;

    // 0x141208877: sub rsi, rdx
    rsi = t7;

    // 0x14120887a: mov r10, rsi
    r10 = v11068;

    // 0x14120887d: mov rcx, qword ptr [rbp - 0x280]
    rcx = v4614;

    // 0x14120888d: mov r8, qword ptr [rbp - 0x278]
    r8 = v6261;

    // 0x14120889e: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v6352;

    // 0x1412088b3: imul r10, r15
    r10 = v11076;

    // 0x1412088ca: mov rdi, r8
    rdi = v11144;

    // 0x1412088cd: mov r15, r8
    r15 = v11144;

    // 0x1412088d0: xor rdi, rdx
    rdi = v11151;

    // 0x1412088d7: mov rcx, rdi
    rcx = v11164;

    // 0x1412088de: mov r8, rdi
    r8 = v11164;

    // 0x1412088e8: add r10, rax
    r10 = t8;

    // 0x141208903: mov rdi, r15
    rdi = v11155;

    // 0x141208906: xor rdi, rdx
    rdi = v11223;

    // 0x14120890d: mov rcx, rdi
    rcx = v11234;

    // 0x141208914: mov rax, rdi
    rax = v11234;

    // 0x14120893f: mov r8, r15
    r8 = v11155;

    // 0x141208942: xor r8, rdi
    r8 = v11290;

    // 0x141208949: mov rcx, r8
    rcx = v11301;

    // 0x141208950: mov r10, r8
    r10 = v11301;

    // 0x14120897b: xor r15, rdi
    r15 = v11357;

    // 0x141208982: mov rcx, r15
    rcx = v11366;

    // 0x141208989: mov r10, r15
    r10 = v11366;

    // 0x141208993: or r8, rdx
    r8 = v11283;

    // 0x1412089ad: add r11, r14
    r11 = v10967;

    // 0x1412089b7: or rax, r8
    rax = v11395;

    // 0x1412089be: mov rax, qword ptr [rbp - 0x260]
    rax = v7728;

    // 0x1412089ce: mov rcx, qword ptr [rbp - 0x258]
    rcx = v7789;

    // 0x1412089dd: mov rax, qword ptr [rbp - 0xc8]
    rax = v7893;

    // 0x141208a04: mov rax, rcx
    rax = v11517;

    // 0x141208a07: mov r9, rcx
    r9 = v11517;

    // 0x141208a0a: xor rax, r11
    rax = v11526;

    // 0x141208a11: mov rcx, rax
    rcx = v11539;

    // 0x141208a18: mov r10, rax
    r10 = v11539;

    // 0x141208a2f: mov rbx, r9
    rbx = v11530;

    // 0x141208a32: xor rbx, rdi
    rbx = v11575;

    // 0x141208a39: mov rcx, rbx
    rcx = v11586;

    // 0x141208a40: mov rax, rbx
    rax = v11586;

    // 0x141208a62: mov r11, r9
    r11 = v11530;

    // 0x141208a65: xor r11, rdi
    r11 = v11637;

    // 0x141208a6c: mov rcx, r11
    rcx = v11648;

    // 0x141208a73: mov rbx, r11
    rbx = v11648;

    // 0x141208aa1: or rdi, rcx
    rdi = v11679;

    // 0x141208aae: xor r9, r10
    r9 = v11720;

    // 0x141208ab5: mov rcx, r9
    rcx = v11729;

    // 0x141208abc: mov r11, r9
    r11 = v11729;

    // 0x141208add: or rax, rdi
    rax = v11713;

    // 0x141208af2: mov rdi, qword ptr [rbp - 0x268]
    rdi = v7946;

    // 0x141208b08: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8042;

    // 0x141208b24: mov r11, rdi
    r11 = v11863;

    // 0x141208b27: mov rax, rdi
    rax = v11863;

    // 0x141208b2a: xor r11, r10
    r11 = v11870;

    // 0x141208b31: mov rcx, r11
    rcx = v11883;

    // 0x141208b38: mov rdi, r11
    rdi = v11883;

    // 0x141208b4c: mov r14, rax
    r14 = v11874;

    // 0x141208b4f: xor r14, r9
    r14 = v11912;

    // 0x141208b56: mov rcx, r14
    rcx = v11923;

    // 0x141208b5d: mov r15, r14
    r15 = v11923;

    // 0x141208b8f: mov r11, rax
    r11 = v11874;

    // 0x141208b92: xor r11, r10
    r11 = v11990;

    // 0x141208b99: mov rcx, r11
    rcx = v12001;

    // 0x141208ba0: mov r14, r11
    r14 = v12001;

    // 0x141208bc1: or r10, r9
    r10 = v11983;

    // 0x141208bce: xor rax, r9
    rax = v12064;

    // 0x141208bd5: mov rcx, rax
    rcx = v12073;

    // 0x141208bdc: mov r11, rax
    r11 = v12073;

    // 0x141208c02: or rcx, r10
    rcx = v12057;

    // 0x141208c09: mov rax, qword ptr [rbp - 0x2a0]
    rax = v4297;

    // 0x141208c19: mov r9, qword ptr [rbp - 0x270]
    r9 = v7451;

    // 0x141208c31: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v7582;

    // 0x141208c54: mov r8, r9
    r8 = v12224;

    // 0x141208c57: mov rax, r9
    rax = v12224;

    // 0x141208c5a: xor r8, r10
    r8 = v12231;

    // 0x141208c61: mov rcx, r8
    rcx = v12244;

    // 0x141208c68: mov r9, r8
    r9 = v12244;

    // 0x141208c7f: mov r14, rax
    r14 = v12235;

    // 0x141208c82: xor r14, r11
    r14 = v12280;

    // 0x141208c89: mov rcx, r14
    rcx = v12291;

    // 0x141208c90: mov r8, r14
    r8 = v12291;

    // 0x141208cb2: mov r11, rax
    r11 = v12235;

    // 0x141208cb5: xor r11, r10
    r11 = v12342;

    // 0x141208cbc: mov rcx, r11
    rcx = v12353;

    // 0x141208cc3: mov r14, r11
    r14 = v12353;

    // 0x141208cf1: or r9, rcx
    r9 = v12384;

    // 0x141208cfe: xor rax, r10
    rax = v12425;

    // 0x141208d05: mov rcx, rax
    rcx = v12434;

    // 0x141208d0c: mov r11, rax
    r11 = v12434;

    // 0x141208d34: or rcx, r9
    rcx = v12418;

    // 0x141208d49: mov rax, qword ptr [rbp - 0x2b8]
    rax = v3701;

    // 0x141208d6d: mov r10, rax
    r10 = v12563;

    // 0x141208d70: xor r10, r9
    r10 = v12570;

    // 0x141208d77: mov rcx, r10
    rcx = v12581;

    // 0x141208d7e: mov r8, r10
    r8 = v12581;

    // 0x141208d99: mov r11, rax
    r11 = v12563;

    // 0x141208d9c: xor r11, r9
    r11 = v12621;

    // 0x141208da3: mov rcx, r11
    rcx = v12632;

    // 0x141208daa: mov r10, r11
    r10 = v12632;

    // 0x141208dc8: mov r14, rax
    r14 = v12563;

    // 0x141208dcb: xor r14, r11
    r14 = v12679;

    // 0x141208dd2: mov rcx, r14
    rcx = v12690;

    // 0x141208dd9: mov r9, r14
    r9 = v12690;

    // 0x141208e04: xor rax, r10
    rax = v12746;

    // 0x141208e0b: mov rcx, rax
    rcx = v12755;

    // 0x141208e12: mov r11, rax
    r11 = v12755;

    // 0x141208e29: or rcx, r15
    rcx = v12721;

    // 0x141208e49: or r8, rcx
    r8 = v12793;

    // 0x141208e50: mov rax, qword ptr [rbp - 0x288]
    rax = v6414;

    // 0x141208e5a: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3505;

    // 0x141208e67: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6554;

    // 0x141208e89: mov r11, r8
    r11 = v12900;

    // 0x141208e8c: xor r11, r10
    r11 = v12907;

    // 0x141208e93: mov rcx, r11
    rcx = v12918;

    // 0x141208e9a: mov r9, r11
    r9 = v12918;

    // 0x141208eb5: mov r11, r8
    r11 = v12900;

    // 0x141208eb8: xor r11, r10
    r11 = v12958;

    // 0x141208ebf: mov rcx, r11
    rcx = v12969;

    // 0x141208ec6: mov r14, r11
    r14 = v12969;

    // 0x141208ef1: mov r14, r8
    r14 = v12900;

    // 0x141208ef4: xor r14, r11
    r14 = v13025;

    // 0x141208efb: mov rcx, r14
    rcx = v13036;

    // 0x141208f02: mov r15, r14
    r15 = v13036;

    // 0x141208f2d: xor r8, r14
    r8 = v13092;

    // 0x141208f34: mov rcx, r8
    rcx = v13101;

    // 0x141208f3b: mov r15, r8
    r15 = v13101;

    // 0x141208f45: or r11, r10
    r11 = v13018;

    // 0x141208f66: or rcx, r11
    rcx = v13130;

    // 0x141208f76: mov r8, qword ptr [rbp - 0x208]
    r8 = v3989;

    // 0x141208fa0: mov r14, r8
    r14 = v13235;

    // 0x141208fa3: xor r14, r11
    r14 = v13242;

    // 0x141208faa: mov rcx, r14
    rcx = v13253;

    // 0x141208fb1: mov r10, r14
    r10 = v13253;

    // 0x141208fc5: mov r12, r8
    r12 = v13235;

    // 0x141208fc8: xor r12, r15
    r12 = v13282;

    // 0x141208fcf: mov rcx, r12
    rcx = v13293;

    // 0x141208fd6: mov r9, r12
    r9 = v13293;

    // 0x141209008: mov r14, r8
    r14 = v13235;

    // 0x14120900b: xor r14, r10
    r14 = v13360;

    // 0x141209012: mov rcx, r14
    rcx = v13371;

    // 0x141209019: mov r15, r14
    r15 = v13371;

    // 0x14120903a: or r10, r11
    r10 = v13353;

    // 0x141209047: xor r8, r11
    r8 = v13434;

    // 0x14120904e: mov rcx, r8
    rcx = v13443;

    // 0x141209055: mov r14, r8
    r14 = v13443;

    // 0x14120907c: or rcx, r10
    rcx = v13427;

    // 0x141209083: mov rcx, qword ptr [rbp - 0x298]
    rcx = v6086;

    // 0x14120908d: mov r12, qword ptr [rbp - 0x118]
    r12 = v4226;

    // 0x141209097: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6215;

    // 0x1412090b4: mov r10, r12
    r10 = v13563;

    // 0x1412090b7: xor r10, r9
    r10 = v13570;

    // 0x1412090be: mov rcx, r10
    rcx = v13581;

    // 0x1412090c5: mov r8, r10
    r8 = v13581;

    // 0x1412090e0: mov r11, r12
    r11 = v13563;

    // 0x1412090e3: xor r11, r9
    r11 = v13621;

    // 0x1412090ea: mov rcx, r11
    rcx = v13632;

    // 0x1412090f1: mov r10, r11
    r10 = v13632;

    // 0x14120910f: mov r14, r12
    r14 = v13563;

    // 0x141209112: xor r14, r11
    r14 = v13679;

    // 0x141209119: mov rcx, r14
    rcx = v13690;

    // 0x141209120: mov r9, r14
    r9 = v13690;

    // 0x14120914b: xor r12, r10
    r12 = v13746;

    // 0x141209152: mov rcx, r12
    rcx = v13755;

    // 0x141209159: mov r11, r12
    r11 = v13755;

    // 0x141209170: or rcx, r15
    rcx = v13721;

    // 0x14120918e: or r8, rcx
    r8 = v13793;

    // 0x141209195: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3282;

    // 0x1412091c2: mov r15, r9
    r15 = v13877;

    // 0x1412091c5: xor r15, r14
    r15 = v13884;

    // 0x1412091cc: mov rcx, r15
    rcx = v13895;

    // 0x1412091d3: mov r11, r15
    r11 = v13895;

    // 0x1412091e7: mov r13, r9
    r13 = v13877;

    // 0x1412091ea: xor r13, r12
    r13 = v13924;

    // 0x1412091f1: mov rcx, r13
    rcx = v13935;

    // 0x1412091f8: mov r10, r13
    r10 = v13935;

    // 0x14120922a: mov r15, r9
    r15 = v13877;

    // 0x14120922d: xor r15, r11
    r15 = v14002;

    // 0x141209234: mov rcx, r15
    rcx = v14013;

    // 0x14120923b: mov r12, r15
    r12 = v14013;

    // 0x14120925c: or r11, r14
    r11 = v13995;

    // 0x141209269: xor r9, r14
    r9 = v14076;

    // 0x141209270: mov rcx, r9
    rcx = v14085;

    // 0x141209277: mov r15, r9
    r15 = v14085;

    // 0x1412092a4: or rcx, r11
    rcx = v14069;

    // 0x1412092b9: mov r8, qword ptr [rbp - 0x100]
    r8 = v3356;

    // 0x1412092f2: mov r11, r8
    r11 = v14239;

    // 0x1412092f5: xor r11, r10
    r11 = v14246;

    // 0x1412092fc: mov rcx, r11
    rcx = v14257;

    // 0x141209303: mov r9, r11
    r9 = v14257;

    // 0x141209317: mov r14, r8
    r14 = v14239;

    // 0x14120931a: xor r14, rbx
    r14 = v14286;

    // 0x141209321: mov rcx, r14
    rcx = v14297;

    // 0x141209328: mov r15, r14
    r15 = v14297;

    // 0x14120935a: mov rbx, r8
    rbx = v14239;

    // 0x14120935d: xor rbx, r10
    rbx = v14364;

    // 0x141209364: mov rcx, rbx
    rcx = v14375;

    // 0x14120936b: mov r14, rbx
    r14 = v14375;

    // 0x14120938c: or r10, r11
    r10 = v14357;

    // 0x141209399: xor r8, r11
    r8 = v14438;

    // 0x1412093a0: mov rcx, r8
    rcx = v14447;

    // 0x1412093a7: mov rbx, r8
    rbx = v14447;

    // 0x1412093ca: or rcx, r10
    rcx = v14431;

    // 0x141209404: mov r11, r8
    r11 = v14561;

    // 0x141209407: xor r11, r10
    r11 = v14570;

    // 0x14120940e: mov rcx, r11
    rcx = v14581;

    // 0x141209415: mov r9, r11
    r9 = v14581;

    // 0x141209430: mov r14, r8
    r14 = v14561;

    // 0x141209433: xor r14, r10
    r14 = v14621;

    // 0x14120943a: mov rcx, r14
    rcx = v14632;

    // 0x141209441: mov r11, r14
    r11 = v14632;

    // 0x14120945f: mov r15, r8
    r15 = v14561;

    // 0x141209462: xor r15, r14
    r15 = v14679;

    // 0x141209469: mov rcx, r15
    rcx = v14690;

    // 0x141209470: mov r10, r15
    r10 = v14690;

    // 0x14120949b: xor r8, r11
    r8 = v14746;

    // 0x1412094a2: mov rcx, r8
    rcx = v14755;

    // 0x1412094a9: mov r14, r8
    r14 = v14755;

    // 0x1412094c0: or rcx, r12
    rcx = v14721;

    // 0x1412094e0: or r8, rcx
    r8 = v14793;

    // 0x1412094e7: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v5902;

    // 0x1412094f1: mov r8, qword ptr [rbp - 0x210]
    r8 = v3390;

    // 0x1412094fe: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6022;

    // 0x14120951b: mov r14, r8
    r14 = v14898;

    // 0x14120951e: xor r14, r10
    r14 = v14905;

    // 0x141209525: mov rcx, r14
    rcx = v14916;

    // 0x14120952c: mov r11, r14
    r11 = v14916;

    // 0x14120954e: mov r14, r8
    r14 = v14898;

    // 0x141209551: xor r14, rbx
    r14 = v14970;

    // 0x141209558: mov rcx, r14
    rcx = v14981;

    // 0x14120955f: mov r10, r14
    r10 = v14981;

    // 0x14120957d: mov r15, r8
    r15 = v14898;

    // 0x141209580: xor r15, r14
    r15 = v15028;

    // 0x141209587: mov rcx, r15
    rcx = v15039;

    // 0x14120958e: mov rbx, r15
    rbx = v15039;

    // 0x1412095b9: xor r8, r11
    r8 = v15095;

    // 0x1412095c0: mov rcx, r8
    rcx = v15104;

    // 0x1412095c7: mov r14, r8
    r14 = v15104;

    // 0x1412095de: or rcx, r12
    rcx = v15070;

    // 0x1412095fb: or r10, rcx
    r10 = v15142;

    // 0x141209609: mov r15, qword ptr [rbp - 0x2d0]
    r15 = v4676;

    // 0x14120961b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4765;

    // 0x141209638: mov r9, r15
    r9 = v15246;

    // 0x14120963b: xor r9, r11
    r9 = v15253;

    // 0x141209642: mov rcx, r9
    rcx = v15264;

    // 0x141209649: mov r10, r9
    r10 = v15264;

    // 0x141209660: mov r14, r15
    r14 = v15246;

    // 0x141209663: xor r14, rbx
    r14 = v15300;

    // 0x14120966a: mov rcx, r14
    rcx = v15311;

    // 0x141209671: mov r9, r14
    r9 = v15311;

    // 0x141209678: shr r9, cl
    r9 = v15326;

    // 0x141209693: mov rbx, r15
    rbx = v15246;

    // 0x141209696: xor rbx, r11
    rbx = v15362;

    // 0x14120969d: mov rcx, rbx
    rcx = v15373;

    // 0x1412096a4: mov r14, rbx
    r14 = v15373;

    // 0x1412096d2: or r10, rcx
    r10 = v15404;

    // 0x1412096df: xor r15, r11
    r15 = v15445;

    // 0x1412096e6: mov rcx, r15
    rcx = v15454;

    // 0x1412096ed: mov rbx, r15
    rbx = v15454;

    // 0x141209710: or rcx, r10
    rcx = v15438;

    // 0x14120971f: mov r9, qword ptr [rbp - 0x218]
    r9 = v4041;

    // 0x141209745: mov r14, r9
    r14 = v15574;

    // 0x141209748: xor r14, r11
    r14 = v15581;

    // 0x14120974f: mov rcx, r14
    rcx = v15592;

    // 0x141209756: mov r10, r14
    r10 = v15592;

    // 0x141209777: mov r14, r9
    r14 = v15574;

    // 0x14120977a: xor r14, r11
    r14 = v15646;

    // 0x141209781: mov rcx, r14
    rcx = v15657;

    // 0x141209788: mov r8, r14
    r8 = v15657;

    // 0x1412097a6: mov r15, r9
    r15 = v15574;

    // 0x1412097a9: xor r15, r14
    r15 = v15704;

    // 0x1412097b0: mov rcx, r15
    rcx = v15715;

    // 0x1412097b7: mov r11, r15
    r11 = v15715;

    // 0x1412097e2: xor r9, r10
    r9 = v15771;

    // 0x1412097e9: mov rcx, r9
    rcx = v15780;

    // 0x1412097f0: mov r14, r9
    r14 = v15780;

    // 0x141209807: or rcx, r12
    rcx = v15746;

    // 0x141209824: or r8, rcx
    r8 = v15818;

    // 0x141209834: mov r10, qword ptr [rbp - 0x220]
    r10 = v3433;

    // 0x141209863: mov r14, r10
    r14 = v15925;

    // 0x141209866: xor r14, r11
    r14 = v15932;

    // 0x14120986d: mov rcx, r14
    rcx = v15943;

    // 0x141209874: mov r8, r14
    r8 = v15943;

    // 0x141209892: mov r14, r10
    r14 = v15925;

    // 0x141209895: xor r14, rbx
    r14 = v15990;

    // 0x14120989c: mov rcx, r14
    rcx = v16001;

    // 0x1412098a3: mov r11, r14
    r11 = v16001;

    // 0x1412098ce: mov r14, r10
    r14 = v15925;

    // 0x1412098d1: xor r14, r8
    r14 = v16057;

    // 0x1412098d8: mov rcx, r14
    rcx = v16068;

    // 0x1412098df: mov r15, r14
    r15 = v16068;

    // 0x14120990a: xor r10, r8
    r10 = v16124;

    // 0x141209911: mov rcx, r10
    rcx = v16133;

    // 0x141209918: mov r15, r10
    r15 = v16133;

    // 0x141209922: or r14, rbx
    r14 = v16050;

    // 0x14120993e: or rcx, r14
    rcx = v16162;

    // 0x141209944: mov r12, qword ptr [rbp - 0x2d8]
    r12 = v4371;

    // 0x141209959: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4470;

    // 0x141209973: mov r14, r12
    r14 = v16252;

    // 0x141209976: xor r14, r11
    r14 = v16259;

    // 0x14120997d: mov rcx, r14
    rcx = v16270;

    // 0x141209984: mov r10, r14
    r10 = v16270;

    // 0x1412099a5: mov r14, r12
    r14 = v16252;

    // 0x1412099a8: xor r14, r11
    r14 = v16324;

    // 0x1412099af: mov rcx, r14
    rcx = v16335;

    // 0x1412099b6: mov r9, r14
    r9 = v16335;

    // 0x1412099d4: mov r14, r12
    r14 = v16252;

    // 0x1412099d7: xor r14, r13
    r14 = v16382;

    // 0x1412099de: mov rcx, r14
    rcx = v16393;

    // 0x1412099e5: mov r11, r14
    r11 = v16393;

    // 0x141209a10: xor r12, r10
    r12 = v16449;

    // 0x141209a17: mov rcx, r12
    rcx = v16458;

    // 0x141209a1e: mov r14, r12
    r14 = v16458;

    // 0x141209a35: or rcx, r15
    rcx = v16424;

    // 0x141209a52: or r9, rcx
    r9 = v16496;

    // 0x141209a7e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2982;

    // 0x141209a85: sub r10, rcx
    r10 = v16567;

    // 0x141209a88: imul r10, qword ptr [rbp - 0x18]
    r10 = v16584;

    // 0x141209a8d: sub rdi, rcx
    rdi = v16578;

    // 0x141209a98: add rdi, r10
    rdi = v16592;

    // 0x141209a9b: add rcx, rdi
    rcx = v16616;

    // 0x141209aa1: mov r14, qword ptr [rbp - 0x60]
    r14 = v10822;

    // 0x141209aa5: imul rdi, r14
    rdi = v16632;

    // 0x141209ad1: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v2995;

    // 0x141209ad8: imul r9, rbx
    r9 = t9;

    // 0x141209adc: sub rbx, rcx
    rbx = t10;

    // 0x141209ae5: or rdi, qword ptr [rbp - 0x70]
    rdi = v9463;

    // 0x141209af3: lea r10, [rbx + r11]
    r10 = t11;

    // 0x141209af7: imul rdi, r10
    rdi = v16717;

    // 0x141209afb: sub r11, rdi
    r11 = t12;

    // 0x141209afe: mov r10, r11
    r10 = v16723;

    // 0x141209b01: add r11, rbx
    r11 = t13;

    // 0x141209b04: sub r10, rcx
    r10 = t14;

    // 0x141209b07: add r9, r10
    r9 = t15;

    // 0x141209b0a: add r10, qword ptr [rbp - 0x90]
    r10 = v16741;

    // 0x141209b11: add rdi, rcx
    rdi = t16;

    // 0x141209b19: sub r11, r9
    r11 = v16733;

    // 0x141209b1c: sub r10, r9
    r10 = v16757;

    // 0x141209b1f: add rdi, r9
    rdi = v16765;

    // 0x141209b22: imul r11, qword ptr [rbp - 0xb0]
    r11 = v16777;

    // 0x141209b2a: sub r10, r11
    r10 = t17;

    // 0x141209b2d: add rdi, r11
    rdi = t18;

    // 0x141209b3a: add rcx, rdi
    rcx = t19;

    // 0x141209b3d: imul r10, r14
    r10 = v16805;

    // 0x141209b41: add rcx, r10
    rcx = t20;

    // 0x141209b50: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3021;

    // 0x141209b5f: sbb rax, qword ptr [rbp - 0xe8]
    rax = v16875;

    // 0x141209b77: mov r10, rsi
    r10 = v11104;

    // 0x141209b7a: xor r10, r9
    r10 = v16896;

    // 0x141209b81: mov rcx, r10
    rcx = v16907;

    // 0x141209b88: mov r11, r10
    r11 = v16907;

    // 0x141209ba3: mov r14, rsi
    r14 = v11104;

    // 0x141209ba6: xor r14, r10
    r14 = v16947;

    // 0x141209bad: mov rcx, r14
    rcx = v16958;

    // 0x141209bb4: mov r9, r14
    r9 = v16958;

    // 0x141209bdf: mov r14, rsi
    r14 = v11104;

    // 0x141209be2: xor r14, r11
    r14 = v17014;

    // 0x141209be9: mov rcx, r14
    rcx = v17025;

    // 0x141209bf0: mov r15, r14
    r15 = v17025;

    // 0x141209c1b: xor rsi, r14
    rsi = v17081;

    // 0x141209c22: mov rcx, rsi
    rcx = v17090;

    // 0x141209c29: mov r15, rsi
    r15 = v17090;

    // 0x141209c33: or r11, r10
    r11 = v17007;

    // 0x141209c4d: or rcx, r11
    rcx = v17119;

    // 0x141209c5e: mov r10, rdx
    r10 = v11483;

    // 0x141209c61: xor r10, r9
    r10 = v17162;

    // 0x141209c68: mov rcx, r10
    rcx = v17173;

    // 0x141209c6f: mov r11, r10
    r11 = v17173;

    // 0x141209c8a: mov r14, rdx
    r14 = v11483;

    // 0x141209c8d: xor r14, r10
    r14 = v17213;

    // 0x141209c94: mov rcx, r14
    rcx = v17224;

    // 0x141209c9b: mov r9, r14
    r9 = v17224;

    // 0x141209ca2: shr r9, cl
    r9 = v17239;

    // 0x141209cc6: mov r14, rdx
    r14 = v11483;

    // 0x141209cc9: xor r14, r11
    r14 = v17280;

    // 0x141209cd0: mov rcx, r14
    rcx = v17291;

    // 0x141209cd7: mov r15, r14
    r15 = v17291;

    // 0x141209d02: xor rdx, r14
    rdx = v17347;

    // 0x141209d09: mov rcx, rdx
    rcx = v17356;

    // 0x141209d10: mov r15, rdx
    r15 = v17356;

    // 0x141209d1a: or r11, r10
    r11 = v17273;

    // 0x141209d39: or rcx, r11
    rcx = v17385;

    // 0x141209d4c: mov rax, qword ptr [rbp - 0x110]
    rax = v11820;

    // 0x141209d53: mov r11, rax
    r11 = v17452;

    // 0x141209d56: xor r11, r9
    r11 = v17450;

    // 0x141209d5d: mov rcx, r11
    rcx = v17463;

    // 0x141209d64: mov r10, r11
    r10 = v17463;

    // 0x141209d85: mov r11, rax
    r11 = v17452;

    // 0x141209d88: xor r11, r9
    r11 = v17513;

    // 0x141209d8f: mov rcx, r11
    rcx = v17524;

    // 0x141209d96: mov rdx, r11
    rdx = v17524;

    // 0x141209dc1: mov r11, rax
    r11 = v17452;

    // 0x141209dc4: xor r11, r10
    r11 = v17580;

    // 0x141209dcb: mov rcx, r11
    rcx = v17591;

    // 0x141209dd2: mov r14, r11
    r14 = v17591;

    // 0x141209dd9: shr r14, cl
    r14 = v17606;

    // 0x141209dfd: xor rax, r11
    rax = v17647;

    // 0x141209e04: mov rcx, rax
    rcx = v17656;

    // 0x141209e0b: mov r14, rax
    r14 = v17656;

    // 0x141209e15: or r10, r9
    r10 = v17573;

    // 0x141209e31: or rax, r10
    rax = v17685;

    // 0x141209e3f: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7582;

    // 0x141209e59: mov rdx, rax
    rdx = v17774;

    // 0x141209e5c: xor rdx, r10
    rdx = v17776;

    // 0x141209e63: mov rcx, rdx
    rcx = v17787;

    // 0x141209e6a: mov r9, rdx
    r9 = v17787;

    // 0x141209e81: mov r14, rax
    r14 = v17774;

    // 0x141209e84: xor r14, r11
    r14 = v17823;

    // 0x141209e8b: mov rcx, r14
    rcx = v17834;

    // 0x141209e92: mov rdx, r14
    rdx = v17834;

    // 0x141209eb4: mov r11, rax
    r11 = v17774;

    // 0x141209eb7: xor r11, r10
    r11 = v17885;

    // 0x141209ebe: mov rcx, r11
    rcx = v17896;

    // 0x141209ec5: mov r14, r11
    r14 = v17896;

    // 0x141209ef3: or r10, rcx
    r10 = v17927;

    // 0x141209f00: xor rax, r9
    rax = v17968;

    // 0x141209f07: mov rcx, rax
    rcx = v17977;

    // 0x141209f0e: mov r11, rax
    r11 = v17977;

    // 0x141209f32: or rax, r10
    rax = v17961;

    // 0x141209f5f: mov r11, rax
    r11 = v18082;

    // 0x141209f62: xor r11, r10
    r11 = v18084;

    // 0x141209f69: mov rcx, r11
    rcx = v18095;

    // 0x141209f70: mov rdx, r11
    rdx = v18095;

    // 0x141209f8e: mov r10, rax
    r10 = v18082;

    // 0x141209f91: xor r10, r9
    r10 = v18143;

    // 0x141209f98: mov rcx, r10
    rcx = v18154;

    // 0x141209f9f: mov r11, r10
    r11 = v18154;

    // 0x141209fca: mov r11, rax
    r11 = v18082;

    // 0x141209fcd: xor r11, r10
    r11 = v18210;

    // 0x141209fd4: mov rcx, r11
    rcx = v18221;

    // 0x141209fdb: mov r14, r11
    r14 = v18221;

    // 0x14120a006: xor rax, r11
    rax = v18277;

    // 0x14120a00d: mov rcx, rax
    rcx = v18286;

    // 0x14120a014: mov r14, rax
    r14 = v18286;

    // 0x14120a01e: or r10, r9
    r10 = v18203;

    // 0x14120a03a: or rax, r10
    rax = v18315;

    // 0x14120a049: mov rax, qword ptr [rbp - 0xa8]
    rax = v6554;

    // 0x14120a063: mov rdx, rax
    rdx = v18404;

    // 0x14120a066: xor rdx, r10
    rdx = v18406;

    // 0x14120a06d: mov rcx, rdx
    rcx = v18417;

    // 0x14120a074: mov r9, rdx
    r9 = v18417;

    // 0x14120a08b: mov r14, rax
    r14 = v18404;

    // 0x14120a08e: xor r14, r11
    r14 = v18453;

    // 0x14120a095: mov rcx, r14
    rcx = v18464;

    // 0x14120a09c: mov rdx, r14
    rdx = v18464;

    // 0x14120a0be: mov r11, rax
    r11 = v18404;

    // 0x14120a0c1: xor r11, r10
    r11 = v18515;

    // 0x14120a0c8: mov rcx, r11
    rcx = v18526;

    // 0x14120a0cf: mov r14, r11
    r14 = v18526;

    // 0x14120a0fd: or r9, rcx
    r9 = v18557;

    // 0x14120a10a: xor rax, r10
    rax = v18598;

    // 0x14120a111: mov rcx, rax
    rcx = v18607;

    // 0x14120a118: mov r11, rax
    r11 = v18607;

    // 0x14120a13b: or rax, r9
    rax = v18591;

    // 0x14120a151: and rbx, rsi
    rbx = v18694;

    // 0x14120a161: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v5539;

    // 0x14120a168: mov rdx, r10
    rdx = v18712;

    // 0x14120a16b: xor rdx, rsi
    rdx = v18710;

    // 0x14120a172: mov rcx, rdx
    rcx = v18723;

    // 0x14120a179: mov rax, rdx
    rax = v18723;

    // 0x14120a190: mov r11, r10
    r11 = v18712;

    // 0x14120a193: xor r11, r9
    r11 = v18759;

    // 0x14120a19a: mov rcx, r11
    rcx = v18770;

    // 0x14120a1a1: mov rdx, r11
    rdx = v18770;

    // 0x14120a1c3: mov r11, r10
    r11 = v18712;

    // 0x14120a1c6: xor r11, r9
    r11 = v18821;

    // 0x14120a1cd: mov rcx, r11
    rcx = v18832;

    // 0x14120a1d4: mov r14, r11
    r14 = v18832;

    // 0x14120a202: or rdx, rcx
    rdx = v18863;

    // 0x14120a20f: xor r10, r9
    r10 = v18904;

    // 0x14120a216: mov rcx, r10
    rcx = v18913;

    // 0x14120a21d: mov r11, r10
    r11 = v18913;

    // 0x14120a241: or rax, rdx
    rax = v18897;

    // 0x14120a248: mov rax, qword ptr [rbp - 0xb8]
    rax = v6215;

    // 0x14120a266: and rbx, rcx
    rbx = v19017;

    // 0x14120a26c: mov r11, rax
    r11 = v19026;

    // 0x14120a26f: xor r11, r8
    r11 = v16124;

    // 0x14120a276: mov rcx, r11
    rcx = v19037;

    // 0x14120a27d: mov rdx, r11
    rdx = v19037;

    // 0x14120a29b: mov r9, rax
    r9 = v19026;

    // 0x14120a29e: xor r9, r8
    r9 = v19084;

    // 0x14120a2a5: mov rcx, r9
    rcx = v19095;

    // 0x14120a2ac: mov r11, r9
    r11 = v19095;

    // 0x14120a2d7: mov r11, rax
    r11 = v19026;

    // 0x14120a2da: xor r11, r9
    r11 = v19151;

    // 0x14120a2e1: mov rcx, r11
    rcx = v19162;

    // 0x14120a2e8: mov r14, r11
    r14 = v19162;

    // 0x14120a313: xor rax, r11
    rax = v19218;

    // 0x14120a31a: mov rcx, rax
    rcx = v19227;

    // 0x14120a321: mov r14, rax
    r14 = v19227;

    // 0x14120a32b: or r9, r8
    r9 = v19144;

    // 0x14120a347: or rax, r9
    rax = v19256;

    // 0x14120a35d: and rbx, r10
    rbx = v19321;

    // 0x14120a37f: mov r9, rax
    r9 = v19354;

    // 0x14120a382: xor r9, r8
    r9 = v19356;

    // 0x14120a389: mov rcx, r9
    rcx = v19367;

    // 0x14120a390: mov rdx, r9
    rdx = v19367;

    // 0x14120a3a4: mov r14, rax
    r14 = v19354;

    // 0x14120a3a7: xor r14, r11
    r14 = v19396;

    // 0x14120a3ae: mov rcx, r14
    rcx = v19407;

    // 0x14120a3b5: mov r15, r14
    r15 = v19407;

    // 0x14120a3e7: mov r11, rax
    r11 = v19354;

    // 0x14120a3ea: xor r11, r8
    r11 = v19474;

    // 0x14120a3f1: mov rcx, r11
    rcx = v19485;

    // 0x14120a3f8: mov r14, r11
    r14 = v19485;

    // 0x14120a419: or r8, r9
    r8 = v19467;

    // 0x14120a426: xor rax, r9
    rax = v19548;

    // 0x14120a42d: mov rcx, rax
    rcx = v19557;

    // 0x14120a434: mov r11, rax
    r11 = v19557;

    // 0x14120a43b: shr r11, cl
    r11 = v19572;

    // 0x14120a458: or rax, r8
    rax = v19541;

    // 0x14120a47b: mov r8, rax
    r8 = v19646;

    // 0x14120a47e: xor r8, rsi
    r8 = v19648;

    // 0x14120a485: mov rcx, r8
    rcx = v19659;

    // 0x14120a48c: mov rdx, r8
    rdx = v19659;

    // 0x14120a4a3: mov r14, rax
    r14 = v19646;

    // 0x14120a4a6: xor r14, r11
    r14 = v19695;

    // 0x14120a4ad: mov rcx, r14
    rcx = v19706;

    // 0x14120a4b4: mov r8, r14
    r8 = v19706;

    // 0x14120a4d6: mov r14, rax
    r14 = v19646;

    // 0x14120a4d9: xor r14, r11
    r14 = v19757;

    // 0x14120a4e0: mov rcx, r14
    rcx = v19768;

    // 0x14120a4e7: mov r15, r14
    r15 = v19768;

    // 0x14120a4ee: shr r15, cl
    r15 = v19783;

    // 0x14120a515: or r8, rcx
    r8 = v19799;

    // 0x14120a522: xor rax, r11
    rax = v19840;

    // 0x14120a529: mov rcx, rax
    rcx = v19849;

    // 0x14120a530: mov r14, rax
    r14 = v19849;

    // 0x14120a556: or rax, r8
    rax = v19833;

    // 0x14120a56d: mov r12, qword ptr [rbp - 0x2e0]
    r12 = v7155;

    // 0x14120a574: mov r8, r12
    r8 = v19938;

    // 0x14120a577: xor r8, rdx
    r8 = v19936;

    // 0x14120a57e: mov rcx, r8
    rcx = v19949;

    // 0x14120a585: mov rax, r8
    rax = v19949;

    // 0x14120a5a0: mov r11, r12
    r11 = v19938;

    // 0x14120a5a3: xor r11, rdx
    r11 = v19989;

    // 0x14120a5aa: mov rcx, r11
    rcx = v20000;

    // 0x14120a5b1: mov r8, r11
    r8 = v20000;

    // 0x14120a5cf: mov r14, r12
    r14 = v19938;

    // 0x14120a5d2: xor r14, r11
    r14 = v20047;

    // 0x14120a5d9: mov rcx, r14
    rcx = v20058;

    // 0x14120a5e0: mov rdx, r14
    rdx = v20058;

    // 0x14120a60b: mov r14, r12
    r14 = v19938;

    // 0x14120a60e: xor r14, r8
    r14 = v20114;

    // 0x14120a615: mov rcx, r14
    rcx = v20125;

    // 0x14120a61c: mov r11, r14
    r11 = v20125;

    // 0x14120a633: or rcx, r15
    rcx = v20089;

    // 0x14120a64f: or rax, rcx
    rax = v20163;

    // 0x14120a681: mov rax, qword ptr [rbp - 0xc0]
    rax = v6022;

    // 0x14120a69b: mov rdx, rax
    rdx = v20307;

    // 0x14120a69e: xor rdx, r14
    rdx = v20309;

    // 0x14120a6a5: mov rcx, rdx
    rcx = v20320;

    // 0x14120a6ac: mov r8, rdx
    r8 = v20320;

    // 0x14120a6c3: mov r12, rax
    r12 = v20307;

    // 0x14120a6c6: xor r12, r15
    r12 = v20356;

    // 0x14120a6cd: mov rcx, r12
    rcx = v20367;

    // 0x14120a6d4: mov rdx, r12
    rdx = v20367;

    // 0x14120a6f6: mov r15, rax
    r15 = v20307;

    // 0x14120a6f9: xor r15, r14
    r15 = v20418;

    // 0x14120a700: mov rcx, r15
    rcx = v20429;

    // 0x14120a707: mov r12, r15
    r12 = v20429;

    // 0x14120a735: or r8, rcx
    r8 = v20460;

    // 0x14120a742: xor rax, r14
    rax = v20501;

    // 0x14120a749: mov rcx, rax
    rcx = v20510;

    // 0x14120a750: mov r15, rax
    r15 = v20510;

    // 0x14120a771: or rax, r8
    rax = v20494;

    // 0x14120a78d: mov rax, qword ptr [rbp - 0xd8]
    rax = v4765;

    // 0x14120a7aa: mov rdx, rax
    rdx = v20630;

    // 0x14120a7ad: xor rdx, r14
    rdx = v20632;

    // 0x14120a7b4: mov rcx, rdx
    rcx = v20643;

    // 0x14120a7bb: mov r8, rdx
    r8 = v20643;

    // 0x14120a7d2: mov r12, rax
    r12 = v20630;

    // 0x14120a7d5: xor r12, r15
    r12 = v20679;

    // 0x14120a7dc: mov rcx, r12
    rcx = v20690;

    // 0x14120a7e3: mov rdx, r12
    rdx = v20690;

    // 0x14120a805: mov r15, rax
    r15 = v20630;

    // 0x14120a808: xor r15, r14
    r15 = v20741;

    // 0x14120a80f: mov rcx, r15
    rcx = v20752;

    // 0x14120a816: mov r12, r15
    r12 = v20752;

    // 0x14120a844: or r8, rcx
    r8 = v20783;

    // 0x14120a851: xor rax, r14
    rax = v20824;

    // 0x14120a858: mov rcx, rax
    rcx = v20833;

    // 0x14120a85f: mov r15, rax
    r15 = v20833;

    // 0x14120a882: or rax, r8
    rax = v20817;

    // 0x14120a8ab: mov r15, rax
    r15 = v20939;

    // 0x14120a8ae: xor r15, r14
    r15 = v20941;

    // 0x14120a8b5: mov rcx, r15
    rcx = v20952;

    // 0x14120a8bc: mov r8, r15
    r8 = v20952;

    // 0x14120a8de: mov r15, rax
    r15 = v20939;

    // 0x14120a8e1: xor r15, r14
    r15 = v21006;

    // 0x14120a8e8: mov rcx, r15
    rcx = v21017;

    // 0x14120a8ef: mov rdx, r15
    rdx = v21017;

    // 0x14120a90d: mov r12, rax
    r12 = v20939;

    // 0x14120a910: xor r12, r15
    r12 = v21064;

    // 0x14120a917: mov rcx, r12
    rcx = v21075;

    // 0x14120a91e: mov r14, r12
    r14 = v21075;

    // 0x14120a949: xor rax, r8
    rax = v21131;

    // 0x14120a950: mov rcx, rax
    rcx = v21140;

    // 0x14120a957: mov r15, rax
    r15 = v21140;

    // 0x14120a96e: or rcx, r13
    rcx = v21106;

    // 0x14120a98a: or rax, rcx
    rax = v21178;

    // 0x14120a9a6: and r9, rcx
    r9 = v21245;

    // 0x14120a9bc: mov r15, rax
    r15 = v21263;

    // 0x14120a9bf: xor r15, r8
    r15 = v21265;

    // 0x14120a9c6: mov rcx, r15
    rcx = v21276;

    // 0x14120a9cd: mov r14, r15
    r14 = v21276;

    // 0x14120a9eb: mov r15, rax
    r15 = v21263;

    // 0x14120a9ee: xor r15, r8
    r15 = v21324;

    // 0x14120a9f5: mov rcx, r15
    rcx = v21335;

    // 0x14120a9fc: mov rdx, r15
    rdx = v21335;

    // 0x14120aa27: mov r15, rax
    r15 = v21263;

    // 0x14120aa2a: xor r15, r14
    r15 = v21391;

    // 0x14120aa31: mov rcx, r15
    rcx = v21402;

    // 0x14120aa38: mov r12, r15
    r12 = v21402;

    // 0x14120aa63: xor rax, r15
    rax = v21458;

    // 0x14120aa6a: mov rcx, rax
    rcx = v21467;

    // 0x14120aa71: mov r12, rax
    r12 = v21467;

    // 0x14120aa7b: or r14, r8
    r14 = v21384;

    // 0x14120aa9e: or rax, r14
    rax = v21496;

    // 0x14120aaa5: mov rax, qword ptr [rbp - 0xe0]
    rax = v4470;

    // 0x14120aabf: and r9, rcx
    r9 = v21582;

    // 0x14120aad6: mov r15, rax
    r15 = v21600;

    // 0x14120aad9: xor r15, r14
    r15 = v21602;

    // 0x14120aae0: mov rcx, r15
    rcx = v21613;

    // 0x14120aae7: mov rdx, r15
    rdx = v21613;

    // 0x14120ab05: mov r14, rax
    r14 = v21600;

    // 0x14120ab08: xor r14, r8
    r14 = v21661;

    // 0x14120ab0f: mov rcx, r14
    rcx = v21672;

    // 0x14120ab16: mov r15, r14
    r15 = v21672;

    // 0x14120ab41: mov r15, rax
    r15 = v21600;

    // 0x14120ab44: xor r15, r14
    r15 = v21728;

    // 0x14120ab4b: mov rcx, r15
    rcx = v21739;

    // 0x14120ab52: mov r12, r15
    r12 = v21739;

    // 0x14120ab7d: xor rax, r15
    rax = v21795;

    // 0x14120ab84: mov rcx, rax
    rcx = v21804;

    // 0x14120ab8b: mov r12, rax
    r12 = v21804;

    // 0x14120ab92: shr r12, cl
    r12 = v21819;

    // 0x14120ab95: or r14, r8
    r14 = v21721;

    // 0x14120abba: or rax, r14
    rax = v21833;

    // 0x14120abc0: and r9, r10
    r9 = v19321;

    // 0x14120abd2: mov r15, rbx
    r15 = v19330;

    // 0x14120abd5: mov rsi, qword ptr [rbp - 0x200]
    rsi = v3021;

    // 0x14120abdc: sub r15, rsi
    r15 = v21945;

    // 0x14120abdf: mov r14, r9
    r14 = v21918;

    // 0x14120abe2: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3008;

    // 0x14120abe9: sbb r14, r10
    r14 = v21957;

    // 0x14120abec: mov rax, qword ptr [rbp - 0x18]
    rax = v10203;

    // 0x14120abf0: imul r14, rax
    r14 = v21961;

    // 0x14120abf4: imul r15, rax
    r15 = v21949;

    // 0x14120abf8: add rsi, r15
    rsi = v21975;

    // 0x14120abfb: adc r10, r14
    r10 = v21971;

    // 0x14120ac16: mov rax, rbx
    rax = v19330;

    // 0x14120ac1c: mov rcx, rax
    rcx = v22005;

    // 0x14120ac29: mov r11, rdi
    r11 = v16867;

    // 0x14120ac2c: sub r11, r15
    r11 = 0x1;

    // 0x14120ac2f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v16877;

    // 0x14120ac36: sbb rdi, r14
    rdi = v22042;

    // 0x14120ac3c: adc r8, rdi
    r8 = v22024;

    // 0x14120ac3f: mov rax, qword ptr [rbp - 0x58]
    rax = v10368;

    // 0x14120ac4b: add rsi, rcx
    rsi = v21979;

    // 0x14120ac4e: adc r10, r8
    r10 = v21987;

    // 0x14120ac9e: mov rax, qword ptr [rbp - 0x108]
    rax = v6718;

    // 0x14120acaa: mov r12, rax
    r12 = v22191;

    // 0x14120acb7: mov r13, rbx
    r13 = v19330;

    // 0x14120acc8: mov rax, rbx
    rax = v19330;

    // 0x14120acdb: adc r9, rdi
    r9 = v22229;

    // 0x14120acde: sub rax, rcx
    rax = v22237;

    // 0x14120ace1: sbb r9, r8
    r9 = v22245;

    // 0x14120aceb: imul r9, r12
    r9 = v22261;

    // 0x14120acef: imul rax, r12
    rax = v22253;

    // 0x14120acfa: adc r9, r10
    r9 = 0x6c1dec7882134571;

    // 0x14120ad0b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2846;

    // 0x14120ad23: mov rcx, qword ptr [rbp - 0x308]
    rcx = v3034;

    // 0x14120ad2a: imul rdx, rcx
    rdx = t21;

    // 0x14120ad2e: sub rcx, rax
    rcx = t22;

    // 0x14120ad3b: add rcx, rdi
    rcx = t23;

    // 0x14120ad3e: mov r8, qword ptr [rbp - 0x80]
    r8 = v9155;

    // 0x14120ad46: sub rdx, rax
    rdx = t24;

    // 0x14120ad49: sub rdx, r8
    rdx = v22377;

    // 0x14120ad4c: add rdx, rdi
    rdx = t25;

    // 0x14120ad5c: imul rdx, qword ptr [rbp - 0x40]
    rdx = v22393;

    // 0x14120ad64: sub rdi, r8
    rdi = v22414;

    // 0x14120ad67: add r8, rdx
    r8 = v22410;

    // 0x14120ad6a: sub rdi, rdx
    rdi = t26;

    // 0x14120ad6d: sub rcx, r8
    rcx = t27;

    // 0x14120ad70: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10875;

    // 0x14120ad77: imul rdx, rcx
    rdx = v22446;

    // 0x14120ad7b: sub rdi, rdx
    rdi = t28;

    // 0x14120ad7e: mov rsi, rdx
    rsi = v22456;

    // 0x14120ad8b: add rdx, rdi
    rdx = t29;

    // 0x14120ad8e: imul rdx, qword ptr [rbp - 0xb0]
    rdx = v22472;

    // 0x14120ad96: add rax, r8
    rax = t30;

    // 0x14120ad99: sub rcx, rsi
    rcx = t31;

    // 0x14120ad9c: add rax, rsi
    rax = t32;

    // 0x14120ad9f: sub rcx, rdx
    rcx = t33;

    // 0x14120ada2: add rax, rdx
    rax = t34;

    // 0x14120adaf: add rdx, rax
    rdx = t35;

    // 0x14120adb2: imul rcx, qword ptr [rbp - 0x60]
    rcx = v22508;

    // 0x14120adb7: add rdx, rcx
    rdx = t36;

    // 0x14120adbe: mov rax, qword ptr [rbp - 0x230]
    rax = v3060;

    // 0x14120add3: sbb rax, qword ptr [rbp - 0x238]
    rax = v22578;

    // 0x14120adde: mov rax, qword ptr [rbp - 0x1f8]
    rax = v6352;

    // 0x14120adfb: mov r8, rax
    r8 = v22616;

    // 0x14120adfe: xor r8, rdx
    r8 = v22618;

    // 0x14120ae05: mov rcx, r8
    rcx = v22629;

    // 0x14120ae0c: mov rdi, r8
    rdi = v22629;

    // 0x14120ae27: mov rbx, rax
    rbx = v22616;

    // 0x14120ae2a: xor rbx, r8
    rbx = v22669;

    // 0x14120ae31: mov rcx, rbx
    rcx = v22680;

    // 0x14120ae38: mov rdx, rbx
    rdx = v22680;

    // 0x14120ae56: mov r14, rax
    r14 = v22616;

    // 0x14120ae59: xor r14, rbx
    r14 = v22727;

    // 0x14120ae60: mov rcx, r14
    rcx = v22738;

    // 0x14120ae67: mov r8, r14
    r8 = v22738;

    // 0x14120ae92: xor rax, rdi
    rax = v22794;

    // 0x14120ae99: mov rcx, rax
    rcx = v22803;

    // 0x14120aea0: mov rbx, rax
    rbx = v22803;

    // 0x14120aeb7: or rcx, r15
    rcx = v22769;

    // 0x14120aed1: or rax, rcx
    rax = v22841;

    // 0x14120aed4: sete al
    rax = 0x1;

    // 0x14120aed7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7893;

    // 0x14120aee7: movzx edx, cl
    rdx = 0x0;

    // 0x14120aeea: movabs rbx, 0x5529cea5db92d5c7
    rbx = 0x5529cea5db92d5c7;

    // 0x14120aef4: mov r14, rdx
    r14 = v22901;

    // 0x14120aef7: xor r14, rbx
    r14 = v22903;

    // 0x14120aefa: imul r14, rbx
    r14 = 0xb76664810380c0b1;

    // 0x14120aefe: mov rcx, r14
    rcx = v22914;

    // 0x14120af05: mov r8, r14
    r8 = v22914;

    // 0x14120af0c: shr r8, cl
    r8 = 0x16eccc;

    // 0x14120af0f: movabs r15, 0x5ae3b9a25d4e33b7
    r15 = 0x5ae3b9a25d4e33b7;

    // 0x14120af19: mov r12, rdx
    r12 = v22901;

    // 0x14120af1c: xor r12, r15
    r12 = v22943;

    // 0x14120af1f: imul r12, r15
    r12 = 0xa243db1283f66cd1;

    // 0x14120af23: mov rcx, r12
    rcx = v22954;

    // 0x14120af26: shr rcx, 0x3c
    rcx = 0xa;

    // 0x14120af2a: mov rdi, r12
    rdi = v22954;

    // 0x14120af31: shr rdi, cl
    rdi = 0x2890f6;

    // 0x1403c6fba: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x1403c6fbf;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t37;
    *(uint8_t*)0x7fff001fee4e = t38;
    *(uint8_t*)0x7fff001fee4d = t39;
    *(uint8_t*)0x7fff001fee4c = t40;
    *(uint8_t*)0x7fff001fee4b = t41;
    *(uint8_t*)0x7fff001fee4a = t42;
    *(uint8_t*)0x7fff001fee49 = t43;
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
    *(uint8_t*)0x7fff001fee77 = t44;
    *(uint8_t*)0x7fff001fee76 = t45;
    *(uint8_t*)0x7fff001fee75 = t46;
    *(uint8_t*)0x7fff001fee74 = t47;
    *(uint8_t*)0x7fff001fee73 = t48;
    *(uint8_t*)0x7fff001fee72 = t49;
    *(uint8_t*)0x7fff001fee71 = t50;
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
    *(uint8_t*)0x7fff001fee97 = t51;
    *(uint8_t*)0x7fff001fee96 = t52;
    *(uint8_t*)0x7fff001fee95 = t53;
    *(uint8_t*)0x7fff001fee94 = t54;
    *(uint8_t*)0x7fff001fee93 = t55;
    *(uint8_t*)0x7fff001fee92 = t56;
    *(uint8_t*)0x7fff001fee91 = t57;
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
    *(uint8_t*)0x7fff001feecf = t58;
    *(uint8_t*)0x7fff001feece = t59;
    *(uint8_t*)0x7fff001feecd = t60;
    *(uint8_t*)0x7fff001feecc = t61;
    *(uint8_t*)0x7fff001feecb = t62;
    *(uint8_t*)0x7fff001feeca = t63;
    *(uint8_t*)0x7fff001feec9 = t64;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t65;
    *(uint8_t*)0x7fff001fee26 = t66;
    *(uint8_t*)0x7fff001fee25 = t67;
    *(uint8_t*)0x7fff001fee24 = t68;
    *(uint8_t*)0x7fff001fee23 = t69;
    *(uint8_t*)0x7fff001fee22 = t70;
    *(uint8_t*)0x7fff001fee21 = t71;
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
    *(uint8_t*)0x7fff001fef2f = t72;
    *(uint8_t*)0x7fff001fef2e = t73;
    *(uint8_t*)0x7fff001fef2d = t74;
    *(uint8_t*)0x7fff001fef2c = t75;
    *(uint8_t*)0x7fff001fef2b = t76;
    *(uint8_t*)0x7fff001fef2a = t77;
    *(uint8_t*)0x7fff001fef29 = t78;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t79;
    *(uint8_t*)0x7fff001fef3e = t80;
    *(uint8_t*)0x7fff001fef3d = t81;
    *(uint8_t*)0x7fff001fef3c = t82;
    *(uint8_t*)0x7fff001fef3b = t83;
    *(uint8_t*)0x7fff001fef3a = t84;
    *(uint8_t*)0x7fff001fef39 = t85;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t86;
    *(uint8_t*)0x7fff001fef46 = t87;
    *(uint8_t*)0x7fff001fef45 = t88;
    *(uint8_t*)0x7fff001fef44 = t89;
    *(uint8_t*)0x7fff001fef43 = t90;
    *(uint8_t*)0x7fff001fef42 = t91;
    *(uint8_t*)0x7fff001fef41 = t92;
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
    *(uint8_t*)0x7fff001fef67 = t93;
    *(uint8_t*)0x7fff001fef66 = t94;
    *(uint8_t*)0x7fff001fef65 = t95;
    *(uint8_t*)0x7fff001fef64 = t96;
    *(uint8_t*)0x7fff001fef63 = t97;
    *(uint8_t*)0x7fff001fef62 = t98;
    *(uint8_t*)0x7fff001fef61 = t99;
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
    *(uint8_t*)0x7fff001fef97 = t100;
    *(uint8_t*)0x7fff001fef96 = t101;
    *(uint8_t*)0x7fff001fef95 = t102;
    *(uint8_t*)0x7fff001fef94 = t103;
    *(uint8_t*)0x7fff001fef93 = t104;
    *(uint8_t*)0x7fff001fef92 = t105;
    *(uint8_t*)0x7fff001fef91 = t106;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t107;
    *(uint8_t*)0x7fff001fef9e = t108;
    *(uint8_t*)0x7fff001fef9d = t109;
    *(uint8_t*)0x7fff001fef9c = t110;
    *(uint8_t*)0x7fff001fef9b = t111;
    *(uint8_t*)0x7fff001fef9a = t112;
    *(uint8_t*)0x7fff001fef99 = t113;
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
    *(uint8_t*)0x7fff001fefb7 = t114;
    *(uint8_t*)0x7fff001fefb6 = t115;
    *(uint8_t*)0x7fff001fefb5 = t116;
    *(uint8_t*)0x7fff001fefb4 = t117;
    *(uint8_t*)0x7fff001fefb3 = t118;
    *(uint8_t*)0x7fff001fefb2 = t119;
    *(uint8_t*)0x7fff001fefb1 = t120;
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

    // 0x1403c6fc9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140080aea: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xbd;
    *(uint8_t*)0x7fff001fee46 = 0xeb;
    *(uint8_t*)0x7fff001fee45 = 0xba;
    *(uint8_t*)0x7fff001fee44 = 0xb7;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0x7b;
    *(uint8_t*)0x7fff001fee41 = 0x22;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140080afb: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf1;
    *(uint8_t*)0x7fff001fefde = 0x1b;
    *(uint8_t*)0x7fff001fefdd = 0xdf;
    *(uint8_t*)0x7fff001fefdc = 0x25;
    *(uint8_t*)0x7fff001fefdb = 0x92;
    *(uint8_t*)0x7fff001fefda = 0xad;
    *(uint8_t*)0x7fff001fefd9 = 0xe9;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141206f7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t93;
    *(uint8_t*)0x7fff001fee36 = t94;
    *(uint8_t*)0x7fff001fee35 = t95;
    *(uint8_t*)0x7fff001fee34 = t96;
    *(uint8_t*)0x7fff001fee33 = t97;
    *(uint8_t*)0x7fff001fee32 = t98;
    *(uint8_t*)0x7fff001fee31 = t99;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141206f89: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0xbd;
    *(uint8_t*)0x7fff001febf6 = 0xeb;
    *(uint8_t*)0x7fff001febf5 = 0xba;
    *(uint8_t*)0x7fff001febf4 = 0xb7;
    *(uint8_t*)0x7fff001febf3 = 0xc5;
    *(uint8_t*)0x7fff001febf2 = 0x7b;
    *(uint8_t*)0x7fff001febf1 = 0x22;
    *(uint64_t*)0x7fff001febf0 = v2792;

    // 0x141206f95: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t121;
    *(uint8_t*)0x7fff001fed86 = t122;
    *(uint8_t*)0x7fff001fed85 = t123;
    *(uint8_t*)0x7fff001fed84 = t124;
    *(uint8_t*)0x7fff001fed83 = t125;
    *(uint8_t*)0x7fff001fed82 = t126;
    *(uint8_t*)0x7fff001fed81 = t127;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141206fa1: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t128;
    *(uint8_t*)0x7fff001fecce = t129;
    *(uint8_t*)0x7fff001feccd = t130;
    *(uint8_t*)0x7fff001feccc = t131;
    *(uint8_t*)0x7fff001feccb = t132;
    *(uint8_t*)0x7fff001fecca = t133;
    *(uint8_t*)0x7fff001fecc9 = t134;
    *(uint64_t*)0x7fff001fecc8 = v2818;

    // 0x141206fad: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v2831;

    // 0x141206fce: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3537d2f252d07d4f;

    // 0x141206fe4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3537d2f252d07d50;

    // 0x141206ffa: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v2844;

    // 0x141207026: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2935;

    // 0x141207031: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2881;

    // 0x14120704d: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x1;
    *(uint8_t*)0x7fff001febeb = 0x40;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x3d;
    *(uint64_t*)0x7fff001febe8 = v2969;

    // 0x14120705c: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2982;

    // 0x14120706b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t135;
    *(uint8_t*)0x7fff001fed96 = t136;
    *(uint8_t*)0x7fff001fed95 = t137;
    *(uint8_t*)0x7fff001fed94 = t138;
    *(uint8_t*)0x7fff001fed93 = t139;
    *(uint8_t*)0x7fff001fed92 = t140;
    *(uint8_t*)0x7fff001fed91 = t141;
    *(uint64_t*)0x7fff001fed90 = v2995;

    // 0x14120707a: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x141207089: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3021;

    // 0x141207098: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t142;
    *(uint8_t*)0x7fff001feb2e = t143;
    *(uint8_t*)0x7fff001feb2d = t144;
    *(uint8_t*)0x7fff001feb2c = t145;
    *(uint8_t*)0x7fff001feb2b = t146;
    *(uint8_t*)0x7fff001feb2a = t147;
    *(uint8_t*)0x7fff001feb29 = t148;
    *(uint64_t*)0x7fff001feb28 = v3034;

    // 0x1412070a7: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3047;

    // 0x1412070b6: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3060;

    // 0x1412070f4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3108;

    // 0x141207102: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6efad34474bb139b;

    // 0x141207105: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141207115: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6efad34474bb139c;

    // 0x14120711f: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3161;

    // 0x141207126: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3174;

    // 0x14120714a: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3215;

    // 0x14120715b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2846;

    // 0x14120716f: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3263;

    // 0x14120717d: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3286;

    // 0x14120718e: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v3313;

    // 0x14120719c: mov dword ptr [rbp - 0x190], ecx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1412071ab: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3356;

    // 0x1412071be: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3390;

    // 0x1412071d8: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3433;

    // 0x1412071f3: mov qword ptr [rbp - 0x330], r12
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x7f;
    *(uint8_t*)0x7fff001feb04 = 0xff;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x1f;
    *(uint8_t*)0x7fff001feb01 = 0xee;
    *(uint64_t*)0x7fff001feb00 = v2673;

    // 0x14120720e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3505;

    // 0x1412072a7: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3684;

    // 0x1412072b2: mov qword ptr [rbp - 0x2b8], rax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v3701;

    // 0x1412072c1: mov qword ptr [rbp - 0x310], r13
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v3721;

    // 0x1412072d5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412072dc: mov byte ptr [rbp - 7], dil
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x1412072ea: mov qword ptr [rbp - 0x148], r8
    *(uint64_t*)0x7fff001fece8 = v3573;

    // 0x141207316: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v3669;

    // 0x141207326: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120732f: mov dword ptr [rbp - 0x1e0], ecx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x1;
    *(uint32_t*)0x7fff001fec50 = 0x1;

    // 0x14120736d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207375: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x1;
    *(uint32_t*)0x7fff001fec54 = 0x1;

    // 0x14120737e: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3282;

    // 0x14120738c: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3969;

    // 0x14120739a: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3989;

    // 0x1412073af: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1412073bf: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4041;

    // 0x1412073d6: mov qword ptr [rbp - 0x318], r8
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v4075;

    // 0x141207404: mov qword ptr [rbp - 0x160], r15
    *(uint64_t*)0x7fff001fecd0 = v3159;

    // 0x14120742e: mov qword ptr [rbp - 0x158], r11
    *(uint64_t*)0x7fff001fecd8 = v3501;

    // 0x141207439: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4226;

    // 0x141207447: mov dword ptr [rbp - 0x120], r8d
    *(uint32_t*)0x7fff001fed10 = 0x92ad0000;

    // 0x141207457: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207460: mov qword ptr [rbp - 0x2a0], rax
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v4297;

    // 0x1412074a0: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v4371;

    // 0x1412074ca: mov qword ptr [rbp - 0x2f0], rdi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v4420;

    // 0x1412074db: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412074e4: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4470;

    // 0x141207536: mov dword ptr [rbp - 0x110], esi
    *(uint32_t*)0x7fff001fed20 = 0x92ad0000;

    // 0x141207542: mov dword ptr [rbp - 0xd0], edi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x141207551: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120755a: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v4614;

    // 0x14120758f: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v4676;

    // 0x1412075b1: mov dword ptr [rbp - 0x1c8], r10d
    *(uint8_t*)0x7fff001fec6b = 0x92;
    *(uint8_t*)0x7fff001fec6a = 0xad;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x92ad0000;

    // 0x1412075c2: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412075cb: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4765;

    // 0x141207656: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207660: mov dword ptr [rbp - 0x1d8], edi
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x1;
    *(uint32_t*)0x7fff001fec58 = 0x1;

    // 0x141207673: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v4856;

    // 0x14120769f: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v4905;

    // 0x1412076b2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412076bb: mov dword ptr [rbp - 0x1d4], ecx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x1;
    *(uint32_t*)0x7fff001fec5c = 0x1;

    // 0x1412076fa: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207705: mov dword ptr [rbp - 0x1d0], eax
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x1;
    *(uint32_t*)0x7fff001fec60 = 0x1;

    // 0x141207730: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5182;

    // 0x141207740: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v5209;

    // 0x14120775a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v5256;

    // 0x14120776c: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207773: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14120777d: mov qword ptr [rbp - 0x2a8], rsi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v5322;

    // 0x1412077b3: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v5411;

    // 0x1412077ca: mov dword ptr [rbp - 0x1b8], r10d
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1412077d1: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412077d7: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412077ee: mov dword ptr [rbp - 0x1a8], edx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1412077f7: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x141207800: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v5539;

    // 0x141207840: mov dword ptr [rbp - 0x178], edx
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x141207858: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207860: mov dword ptr [rbp - 0x174], eax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint32_t*)0x7fff001fecbc = 0x0;

    // 0x14120788c: mov dword ptr [rbp - 0x17c], edi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint32_t*)0x7fff001fecb4 = 0x0;

    // 0x1412078a6: mov dword ptr [rbp - 0x198], edx
    *(uint8_t*)0x7fff001fec9b = 0x92;
    *(uint8_t*)0x7fff001fec9a = 0xad;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x92ad0000;

    // 0x1412078b6: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412078e5: mov qword ptr [rbp - 0x2c8], rdx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v5902;

    // 0x14120790c: mov byte ptr [rbp - 6], dl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x14120790f: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207915: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141207920: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6022;

    // 0x141207955: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v6086;

    // 0x141207986: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x141207989: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14120798f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1412079a0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6215;

    // 0x1412079ce: mov qword ptr [rbp - 0x278], rcx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v6261;

    // 0x1412079f1: mov dword ptr [rbp - 0x1cc], edx
    *(uint8_t*)0x7fff001fec67 = 0x92;
    *(uint8_t*)0x7fff001fec66 = 0xad;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x92ad0000;

    // 0x141207a00: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207a08: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v6352;

    // 0x141207a39: mov qword ptr [rbp - 0x288], rdx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6414;

    // 0x141207a77: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141207a7a: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207a7f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141207a8a: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v6554;

    // 0x141207b0f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207b15: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v6718;

    // 0x141207b4b: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v6679;

    // 0x141207b5e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207b64: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x141207ba5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207bab: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x141207bc7: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141207bd2: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207bd8: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141207bfa: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v7034;

    // 0x141207c0a: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x141207c10: cmp al, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207c17: cmp r15b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141207c35: mov dword ptr [rbp - 0x19c], edx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x141207c3e: mov dword ptr [rbp - 0x180], edx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x141207c47: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v7155;

    // 0x141207c68: mov dword ptr [rbp - 0x18c], ecx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x141207c83: mov dword ptr [rbp - 0x1bc], edx
    *(uint8_t*)0x7fff001fec77 = 0x92;
    *(uint8_t*)0x7fff001fec76 = 0xad;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x92ad0000;

    // 0x141207c8c: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207ca0: mov dword ptr [rbp - 0x38], eax
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141207cba: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x141207cd5: mov dword ptr [rbp - 0x1a4], edx
    *(uint8_t*)0x7fff001fec8f = 0x92;
    *(uint8_t*)0x7fff001fec8e = 0xad;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x92ad0000;

    // 0x141207cde: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207cef: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141207d0e: mov qword ptr [rbp - 0x270], rsi
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7451;

    // 0x141207d38: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141207d3c: cmp r8b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207d42: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141207d5a: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7582;

    // 0x141207d9b: mov dword ptr [rbp - 0x170], esi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x141207da8: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207dbe: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v7728;

    // 0x141207de7: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v7789;

    // 0x141207e10: mov dword ptr [rbp - 0x1c0], esi
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x141207e1f: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207e34: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7893;

    // 0x141207e59: mov qword ptr [rbp - 0x268], rdx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7946;

    // 0x141207e7b: mov dword ptr [rbp - 0x1c4], esi
    *(uint8_t*)0x7fff001fec6f = 0x92;
    *(uint8_t*)0x7fff001fec6e = 0xad;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint32_t*)0x7fff001fec6c = 0x92ad0000;

    // 0x141207e88: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207e9e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8042;

    // 0x141207f19: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207f21: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x141207f53: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0xa1;
    *(uint8_t*)0x7fff001febe6 = 0x9e;
    *(uint8_t*)0x7fff001febe5 = 0xf1;
    *(uint8_t*)0x7fff001febe4 = 0x3d;
    *(uint8_t*)0x7fff001febe3 = 0x21;
    *(uint8_t*)0x7fff001febe2 = 0x6f;
    *(uint8_t*)0x7fff001febe1 = 0xd;
    *(uint64_t*)0x7fff001febe0 = v8180;

    // 0x141207f69: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207f71: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint32_t*)0x7fff001fec7c = 0x1;

    // 0x141207fb2: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141207fba: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x1;
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x141207fff: mov dword ptr [rbp - 0x16c], eax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint32_t*)0x7fff001fecc4 = 0x1;

    // 0x1412080a6: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x8;
    *(uint8_t*)0x7fff001fecd6 = 0x71;
    *(uint8_t*)0x7fff001fecd5 = 0xdc;
    *(uint8_t*)0x7fff001fecd4 = 0xbc;
    *(uint8_t*)0x7fff001fecd3 = 0x68;
    *(uint8_t*)0x7fff001fecd2 = 0xf2;
    *(uint8_t*)0x7fff001fecd1 = 0x66;
    *(uint64_t*)0x7fff001fecd0 = v8658;

    // 0x1412080f2: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x1b;
    *(uint8_t*)0x7fff001fecd9 = 0xc;
    *(uint64_t*)0x7fff001fecd8 = v8735;

    // 0x141208226: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2e8d26176714273b;

    // 0x141208262: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9155;

    // 0x1412082fb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9341;

    // 0x141208352: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141208366: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9463;

    // 0x141208396: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xe3;
    *(uint8_t*)0x7fff001fece6 = 0x29;
    *(uint8_t*)0x7fff001fece5 = 0xe;
    *(uint8_t*)0x7fff001fece4 = 0xad;
    *(uint8_t*)0x7fff001fece3 = 0x8a;
    *(uint8_t*)0x7fff001fece2 = 0x23;
    *(uint8_t*)0x7fff001fece1 = 0x2;
    *(uint64_t*)0x7fff001fece0 = v9532;

    // 0x1412084a2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf8eac2102122eb36;

    // 0x1412084e3: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9910;

    // 0x1412084f1: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x6f;
    *(uint8_t*)0x7fff001feb36 = 0x50;
    *(uint8_t*)0x7fff001feb35 = 0xb9;
    *(uint8_t*)0x7fff001feb34 = 0x73;
    *(uint8_t*)0x7fff001feb33 = 0xf4;
    *(uint8_t*)0x7fff001feb32 = 0xd7;
    *(uint8_t*)0x7fff001feb31 = 0xa1;
    *(uint64_t*)0x7fff001feb30 = v9939;

    // 0x1412085d4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10203;

    // 0x1412085f3: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9862;

    // 0x14120862c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb3e2f2134a1861e2;

    // 0x141208669: mov qword ptr [rbp - 0x2f8], rdi
    *(uint8_t*)0x7fff001feb3f = 0xa4;
    *(uint8_t*)0x7fff001feb3e = 0x62;
    *(uint8_t*)0x7fff001feb3d = 0x60;
    *(uint8_t*)0x7fff001feb3c = 0x9a;
    *(uint8_t*)0x7fff001feb3b = 0x93;
    *(uint8_t*)0x7fff001feb3a = 0x5d;
    *(uint8_t*)0x7fff001feb39 = 0x1b;
    *(uint64_t*)0x7fff001feb38 = v10386;

    // 0x1412086bd: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x28;
    *(uint8_t*)0x7fff001fecee = 0x82;
    *(uint8_t*)0x7fff001feced = 0x29;
    *(uint8_t*)0x7fff001fecec = 0x46;
    *(uint8_t*)0x7fff001feceb = 0x22;
    *(uint8_t*)0x7fff001fecea = 0x3d;
    *(uint8_t*)0x7fff001fece9 = 0x2d;
    *(uint64_t*)0x7fff001fece8 = v10483;

    // 0x14120877a: mov qword ptr [rbp - 0x140], r13
    *(uint8_t*)0x7fff001fecf7 = 0xd6;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x1c;
    *(uint8_t*)0x7fff001fecf4 = 0x3e;
    *(uint8_t*)0x7fff001fecf3 = 0x79;
    *(uint8_t*)0x7fff001fecf2 = 0xab;
    *(uint8_t*)0x7fff001fecf1 = 0xcf;
    *(uint64_t*)0x7fff001fecf0 = v10718;

    // 0x1412087cd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xb9;
    *(uint8_t*)0x7fff001fecfe = 0xd0;
    *(uint8_t*)0x7fff001fecfd = 0x7c;
    *(uint8_t*)0x7fff001fecfc = 0xab;
    *(uint8_t*)0x7fff001fecfb = 0x8e;
    *(uint8_t*)0x7fff001fecfa = 0x4e;
    *(uint8_t*)0x7fff001fecf9 = 0x36;
    *(uint64_t*)0x7fff001fecf8 = v10833;

    // 0x1412087f6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10875;

    // 0x141208815: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10822;

    // 0x141208819: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10368;

    // 0x141208869: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11038;

    // 0x1412088eb: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t149;
    *(uint8_t*)0x7fff001fecce = t150;
    *(uint8_t*)0x7fff001feccd = t151;
    *(uint8_t*)0x7fff001feccc = t152;
    *(uint8_t*)0x7fff001feccb = t153;
    *(uint8_t*)0x7fff001fecca = t154;
    *(uint8_t*)0x7fff001fecc9 = t155;
    *(uint64_t*)0x7fff001fecc8 = v11193;

    // 0x1412089b0: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t156;
    *(uint8_t*)0x7fff001fed06 = t157;
    *(uint8_t*)0x7fff001fed05 = t158;
    *(uint8_t*)0x7fff001fed04 = t159;
    *(uint8_t*)0x7fff001fed03 = t160;
    *(uint8_t*)0x7fff001fed02 = t161;
    *(uint8_t*)0x7fff001fed01 = t162;
    *(uint64_t*)0x7fff001fed00 = v11429;

    // 0x141208aff: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11820;

    // 0x141208c27: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12179;

    // 0x1412092b3: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x1;
    *(uint32_t*)0x7fff001fed18 = 0x1ff;

    // 0x141209aac: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v16646;

    // 0x141209b44: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t163;
    *(uint8_t*)0x7fff001fee0e = t164;
    *(uint8_t*)0x7fff001fee0d = t165;
    *(uint8_t*)0x7fff001fee0c = t166;
    *(uint8_t*)0x7fff001fee0b = t167;
    *(uint8_t*)0x7fff001fee0a = t168;
    *(uint8_t*)0x7fff001fee09 = t169;
    *(uint64_t*)0x7fff001fee08 = v16835;

    // 0x141209b66: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v16877;

    // 0x14120a55d: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x14120a655: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x14120a668: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v20238;

    // 0x14120a77c: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x14120a888: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x14120aa97: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v21530;

    // 0x14120abb1: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v21867;

    // 0x14120abce: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v21926;

    // 0x14120ace4: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v22198;

    // 0x14120acf6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xd9;
    *(uint8_t*)0x7fff001fedce = 0x52;
    *(uint8_t*)0x7fff001fedcd = 0xe1;
    *(uint8_t*)0x7fff001fedcc = 0x1b;
    *(uint8_t*)0x7fff001fedcb = 0x21;
    *(uint8_t*)0x7fff001fedca = 0xe9;
    *(uint8_t*)0x7fff001fedc9 = 0x4f;
    *(uint64_t*)0x7fff001fedc8 = v22288;

    // 0x14120acfd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x6c;
    *(uint8_t*)0x7fff001fede6 = 0x1d;
    *(uint8_t*)0x7fff001fede5 = 0xec;
    *(uint8_t*)0x7fff001fede4 = 0x78;
    *(uint8_t*)0x7fff001fede3 = 0x82;
    *(uint8_t*)0x7fff001fede2 = 0x13;
    *(uint8_t*)0x7fff001fede1 = 0x45;
    *(uint64_t*)0x7fff001fede0 = v22307;

    // 0x14120adba: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t170;
    *(uint8_t*)0x7fff001fedee = t171;
    *(uint8_t*)0x7fff001feded = t172;
    *(uint8_t*)0x7fff001fedec = t173;
    *(uint8_t*)0x7fff001fedeb = t174;
    *(uint8_t*)0x7fff001fedea = t175;
    *(uint8_t*)0x7fff001fede9 = t176;
    *(uint64_t*)0x7fff001fede8 = v22538;

    // 0x14120adc8: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v22559;

    // 0x14120adda: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22580;
```
