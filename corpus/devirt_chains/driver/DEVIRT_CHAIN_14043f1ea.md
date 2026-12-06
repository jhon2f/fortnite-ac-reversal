# Devirtualized pseudocode — chain driver_14043f1ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043f1ea` |
| seed | `0xaea1d393704d3e15` |
| insns_emulated | `4000` |
| expected_insns | `1090` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c08` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1079 |
| raw mem_writes | 6792 |
| stmts after lifting | 7871 |
| constant-only writes before fold | 7123 |
| constant-only writes after fold  | 7123 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 6458 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c0a
```

## CSE common sub-expressions

```
    t1 = (v2807 - v2898)
    t2 = (v2902 + v2909)
    t3 = (v2925 + v2917)
    t4 = (v3464 + v3472)
    t5 = (v3523 + v2909)
    t6 = (v3538 + v3530)
    t7 = (v3562 + v3554)
    t8 = (v6728 * v6730)
    t9 = (v6730 - v6736)
   t10 = (v6732 - v6736)
   t11 = concat(extract<63:8>(v6911), 0x1)
   t12 = (v7068 * v6736)
   t13 = (v7097 * v7099)
   t14 = (v7732 * v7734)
   t15 = (v8382 * v8380)
   t16 = (v8388 >> 0x20)
   t17 = (v8397 >> 0x3c)
   t18 = (v8390 >> (zext<64>(extract<7:0>(v8399)) & 0x3f))
   t19 = (v8406 ^ v8384)
   t20 = (v8415 * v8380)
   t21 = (v8422 ^ v8376)
   t22 = (v8447 * v8426)
   t23 = -(v8449)
   t24 = (v8465 * v8426)
   t25 = (v8471 ^ v8376)
   t26 = (v8473 ^ v8467)
   t27 = (v8487 * v8426)
   t28 = (v8493 - v8489)
   t29 = extract<63:56>(v2048)
   t30 = extract<55:48>(v2048)
   t31 = extract<47:40>(v2048)
   t32 = extract<39:32>(v2048)
   t33 = extract<31:24>(v2048)
   t34 = extract<23:16>(v2048)
   t35 = extract<15:8>(v2048)
   t36 = extract<63:56>(v2050)
   t37 = extract<55:48>(v2050)
   t38 = extract<47:40>(v2050)
   t39 = extract<39:32>(v2050)
   t40 = extract<31:24>(v2050)
   t41 = extract<23:16>(v2050)
   t42 = extract<15:8>(v2050)
   t43 = extract<63:56>(v2054)
   t44 = extract<55:48>(v2054)
   t45 = extract<47:40>(v2054)
   t46 = extract<39:32>(v2054)
   t47 = extract<31:24>(v2054)
   t48 = extract<23:16>(v2054)
   t49 = extract<15:8>(v2054)
   t50 = extract<63:56>(v2058)
   t51 = extract<55:48>(v2058)
   t52 = extract<47:40>(v2058)
   t53 = extract<39:32>(v2058)
   t54 = extract<31:24>(v2058)
   t55 = extract<23:16>(v2058)
   t56 = extract<15:8>(v2058)
   t57 = extract<63:56>(v2056)
   t58 = extract<55:48>(v2056)
   t59 = extract<47:40>(v2056)
   t60 = extract<39:32>(v2056)
   t61 = extract<31:24>(v2056)
   t62 = extract<23:16>(v2056)
   t63 = extract<15:8>(v2056)
   t64 = extract<63:56>(v2051)
   t65 = extract<55:48>(v2051)
   t66 = extract<47:40>(v2051)
   t67 = extract<39:32>(v2051)
   t68 = extract<31:24>(v2051)
   t69 = extract<23:16>(v2051)
   t70 = extract<15:8>(v2051)
   t71 = extract<63:56>(v2053)
   t72 = extract<55:48>(v2053)
   t73 = extract<47:40>(v2053)
   t74 = extract<39:32>(v2053)
   t75 = extract<31:24>(v2053)
   t76 = extract<23:16>(v2053)
   t77 = extract<15:8>(v2053)
   t78 = extract<63:56>(v2055)
   t79 = extract<55:48>(v2055)
   t80 = extract<47:40>(v2055)
   t81 = extract<39:32>(v2055)
   t82 = extract<31:24>(v2055)
   t83 = extract<23:16>(v2055)
   t84 = extract<15:8>(v2055)
   t85 = extract<63:56>(v2057)
   t86 = extract<55:48>(v2057)
   t87 = extract<47:40>(v2057)
   t88 = extract<39:32>(v2057)
   t89 = extract<31:24>(v2057)
   t90 = extract<23:16>(v2057)
   t91 = extract<15:8>(v2057)
   t92 = extract<63:56>(v2403)
   t93 = extract<55:48>(v2403)
   t94 = extract<47:40>(v2403)
   t95 = extract<39:32>(v2403)
   t96 = extract<31:24>(v2403)
   t97 = extract<23:16>(v2403)
   t98 = extract<15:8>(v2403)
   t99 = extract<63:56>(v2059)
  t100 = extract<55:48>(v2059)
  t101 = extract<47:40>(v2059)
  t102 = extract<39:32>(v2059)
  t103 = extract<31:24>(v2059)
  t104 = extract<23:16>(v2059)
  t105 = extract<15:8>(v2059)
  t106 = extract<63:56>(v2049)
  t107 = extract<55:48>(v2049)
  t108 = extract<47:40>(v2049)
  t109 = extract<39:32>(v2049)
  t110 = extract<31:24>(v2049)
  t111 = extract<23:16>(v2049)
  t112 = extract<15:8>(v2049)
  t113 = extract<63:56>(v2946)
  t114 = extract<55:48>(v2946)
  t115 = extract<47:40>(v2946)
  t116 = extract<39:32>(v2946)
  t117 = extract<31:24>(v2946)
  t118 = extract<23:16>(v2946)
  t119 = extract<15:8>(v2946)
  t120 = extract<63:56>(v2963)
  t121 = extract<55:48>(v2963)
  t122 = extract<47:40>(v2963)
  t123 = extract<39:32>(v2963)
  t124 = extract<31:24>(v2963)
  t125 = extract<23:16>(v2963)
  t126 = extract<15:8>(v2963)
  t127 = extract<63:56>(v2989)
  t128 = extract<55:48>(v2989)
  t129 = extract<47:40>(v2989)
  t130 = extract<39:32>(v2989)
  t131 = extract<31:24>(v2989)
  t132 = extract<23:16>(v2989)
  t133 = extract<15:8>(v2989)
  t134 = extract<63:56>(v3002)
  t135 = extract<55:48>(v3002)
  t136 = extract<47:40>(v3002)
  t137 = extract<39:32>(v3002)
  t138 = extract<31:24>(v3002)
  t139 = extract<23:16>(v3002)
  t140 = extract<15:8>(v3002)
  t141 = extract<63:56>(v3028)
  t142 = extract<55:48>(v3028)
  t143 = extract<47:40>(v3028)
  t144 = extract<39:32>(v3028)
  t145 = extract<31:24>(v3028)
  t146 = extract<23:16>(v3028)
  t147 = extract<15:8>(v3028)
  t148 = extract<63:56>(v3054)
  t149 = extract<55:48>(v3054)
  t150 = extract<47:40>(v3054)
  t151 = extract<39:32>(v3054)
  t152 = extract<31:24>(v3054)
  t153 = extract<23:16>(v3054)
  t154 = extract<15:8>(v3054)
  t155 = extract<63:56>(v3080)
  t156 = extract<55:48>(v3080)
  t157 = extract<47:40>(v3080)
  t158 = extract<39:32>(v3080)
  t159 = extract<31:24>(v3080)
  t160 = extract<23:16>(v3080)
  t161 = extract<15:8>(v3080)
  t162 = extract<63:56>(v6911)
  t163 = extract<55:48>(v6911)
  t164 = extract<47:40>(v6911)
  t165 = extract<39:32>(v6911)
  t166 = extract<31:24>(v6911)
  t167 = extract<23:16>(v6911)
  t168 = extract<15:8>(v6911)
  t169 = extract<63:56>(v7078)
  t170 = extract<55:48>(v7078)
  t171 = extract<47:40>(v7078)
  t172 = extract<39:32>(v7078)
  t173 = extract<31:24>(v7078)
  t174 = extract<23:16>(v7078)
  t175 = extract<15:8>(v7078)
  t176 = extract<63:56>(v7746)
  t177 = extract<55:48>(v7746)
  t178 = extract<47:40>(v7746)
  t179 = extract<39:32>(v7746)
  t180 = extract<31:24>(v7746)
  t181 = extract<23:16>(v7746)
  t182 = extract<15:8>(v7746)
  t183 = extract<63:56>(v8254)
  t184 = extract<55:48>(v8254)
  t185 = extract<47:40>(v8254)
  t186 = extract<39:32>(v8254)
  t187 = extract<31:24>(v8254)
  t188 = extract<23:16>(v8254)
  t189 = extract<15:8>(v8254)
  t190 = extract<63:56>(v8294)
  t191 = extract<55:48>(v8294)
  t192 = extract<47:40>(v8294)
  t193 = extract<39:32>(v8294)
  t194 = extract<31:24>(v8294)
  t195 = extract<23:16>(v8294)
  t196 = extract<15:8>(v8294)
  t197 = extract<63:56>(v8292)
  t198 = extract<55:48>(v8292)
  t199 = extract<47:40>(v8292)
  t200 = extract<39:32>(v8292)
  t201 = extract<31:24>(v8292)
  t202 = extract<23:16>(v8292)
  t203 = extract<15:8>(v8292)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f66371: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418c01b2: mov rbp, rsp
    rbp = v2770;

    // 0x1418c01bc: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418c01c7: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1418c01cf: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1418c01d7: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1418c0200: mov rax, rcx
    rax = v2809;

    // 0x1418c020e: mov rdi, rsi
    rdi = v2805;

    // 0x1418c0211: mov r13, rsi
    r13 = v2805;

    // 0x1418c0249: sub rdx, rsi
    rdx = t1;

    // 0x1418c024c: add rdi, rdx
    rdi = t2;

    // 0x1418c0259: add rsi, rdi
    rsi = t3;

    // 0x1418c0263: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1418c0273: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x1418c028b: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1418c0297: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1418c02a6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418c02b2: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1418c02be: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1418c02cd: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1418c02eb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1418c0309: mov r9, rcx
    r9 = v3093;

    // 0x1418c030c: mov r11, rcx
    r11 = v3093;

    // 0x1418c030f: xor r9, r8
    r9 = v3095;

    // 0x1418c0316: mov rcx, r9
    rcx = v3108;

    // 0x1418c031d: mov rdi, r9
    rdi = v3108;

    // 0x1418c0331: mov rbx, r11
    rbx = v3099;

    // 0x1418c0334: mov r15, r11
    r15 = v3099;

    // 0x1418c0337: xor rbx, r10
    rbx = v3137;

    // 0x1418c033e: mov rcx, rbx
    rcx = v3150;

    // 0x1418c0345: mov r11, rbx
    r11 = v3150;

    // 0x1418c0360: mov rbx, r11
    rbx = v3197;

    // 0x1418c037a: mov r11, r15
    r11 = v3141;

    // 0x1418c0381: mov r8, r15
    r8 = v3141;

    // 0x1418c0384: xor r8, rdi
    r8 = v3219;

    // 0x1418c038b: mov rcx, r8
    rcx = v3243;

    // 0x1418c0392: mov r10, r8
    r10 = v3243;

    // 0x1418c03a6: mov r15, rbx
    r15 = v3208;

    // 0x1418c03d2: mov r12, rdi
    r12 = v3334;

    // 0x1418c03db: or rcx, r9
    rcx = v3212;

    // 0x1418c03ec: mov r10, r11
    r10 = v3221;

    // 0x1418c03ef: xor r10, r9
    r10 = v3371;

    // 0x1418c03f6: mov rcx, r10
    rcx = v3382;

    // 0x1418c03fd: mov rbx, r10
    rbx = v3382;

    // 0x1418c0428: mov r9, rcx
    r9 = v3443;

    // 0x1418c042b: mov rcx, r12
    rcx = v3342;

    // 0x1418c043e: imul rsi, r9
    rsi = v2927;

    // 0x1418c0446: add rdi, rsi
    rdi = t4;

    // 0x1418c0450: add r8, rdi
    r8 = v3499;

    // 0x1418c046b: mov r12, rax
    r12 = v2842;

    // 0x1418c0471: add rcx, rdx
    rcx = t5;

    // 0x1418c047e: add rsi, rcx
    rsi = t6;

    // 0x1418c0485: mov rcx, rdx
    rcx = v3548;

    // 0x1418c0492: imul rsi, r9
    rsi = v3540;

    // 0x1418c0496: add rsi, rcx
    rsi = t7;

    // 0x1418c04c4: mov rcx, rdx
    rcx = v3548;

    // 0x1418c04ef: mov rcx, rdi
    rcx = v3517;

    // 0x1418c0514: mov r14, rdi
    r14 = v3517;

    // 0x1418c053e: mov r9, rdi
    r9 = v3517;

    // 0x1418c0541: mov r15, rdi
    r15 = v3517;

    // 0x1418c0544: xor r9, r10
    r9 = v3785;

    // 0x1418c054b: mov rcx, r9
    rcx = v3798;

    // 0x1418c0552: mov rdi, r9
    rdi = v3798;

    // 0x1418c0566: mov r13, r15
    r13 = v3789;

    // 0x1418c0569: xor r13, rdx
    r13 = v3827;

    // 0x1418c0570: mov rcx, r13
    rcx = v3838;

    // 0x1418c0577: mov rax, r13
    rax = v3838;

    // 0x1418c05a9: mov r9, r15
    r9 = v3789;

    // 0x1418c05ac: xor r9, rdi
    r9 = v3905;

    // 0x1418c05b3: mov rcx, r9
    rcx = v3916;

    // 0x1418c05ba: mov r10, r9
    r10 = v3916;

    // 0x1418c05c1: shr r10, cl
    r10 = v3931;

    // 0x1418c05e5: mov r10, r15
    r10 = v3789;

    // 0x1418c05ef: xor r10, r9
    r10 = v3972;

    // 0x1418c05f6: mov rcx, r10
    rcx = v3994;

    // 0x1418c05fd: mov r13, r10
    r13 = v3994;

    // 0x1418c0637: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2850;

    // 0x1418c0665: mov r10, rcx
    r10 = v4109;

    // 0x1418c0668: mov r15, rcx
    r15 = v4109;

    // 0x1418c066b: xor r10, rax
    r10 = v4128;

    // 0x1418c0672: mov rcx, r10
    rcx = v4141;

    // 0x1418c0679: mov rsi, r10
    rsi = v4141;

    // 0x1418c06a1: mov r11, r15
    r11 = v4132;

    // 0x1418c06a4: mov r10, r15
    r10 = v4132;

    // 0x1418c06a7: xor r11, r12
    r11 = v4191;

    // 0x1418c06ae: mov rcx, r11
    rcx = v4204;

    // 0x1418c06b5: mov r15, r11
    r15 = v4204;

    // 0x1418c06c9: mov rdx, r10
    rdx = v4195;

    // 0x1418c06cc: xor rdx, r9
    rdx = v4233;

    // 0x1418c06d3: mov rcx, rdx
    rcx = v4244;

    // 0x1418c06da: mov rax, rdx
    rax = v4244;

    // 0x1418c06e1: shr rax, cl
    rax = v4259;

    // 0x1418c0723: mov rax, rdx
    rax = v4355;

    // 0x1418c0726: mov r13, rdx
    r13 = v4355;

    // 0x1418c0729: mov r11, qword ptr [rbp - 0x28]
    r11 = v3641;

    // 0x1418c074b: mov r8, r10
    r8 = v4195;

    // 0x1418c074e: mov r12, r10
    r12 = v4195;

    // 0x1418c0751: xor r8, rdx
    r8 = v4394;

    // 0x1418c0758: mov rcx, r8
    rcx = v4407;

    // 0x1418c075f: mov r9, r8
    r9 = v4407;

    // 0x1418c0795: mov r9, rcx
    r9 = v4478;

    // 0x1418c0798: add rdi, r11
    rdi = v4361;

    // 0x1418c079b: sub rdi, rax
    rdi = v4491;

    // 0x1418c079e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3015;

    // 0x1418c07a5: add rbx, rax
    rbx = v4509;

    // 0x1418c07a8: mov r14, qword ptr [rbp - 0x20]
    r14 = v2844;

    // 0x1418c07b0: add rbx, rdi
    rbx = v4517;

    // 0x1418c07cf: mov r11, qword ptr [rbp - 0x10]
    r11 = v3521;

    // 0x1418c07d6: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3612;

    // 0x1418c07f7: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4090;

    // 0x1418c080b: mov rdx, r13
    rdx = v4359;

    // 0x1418c0812: mov rdi, r9
    rdi = v4489;

    // 0x1418c081d: add rsi, rcx
    rsi = v4577;

    // 0x1418c0820: sub rsi, rdx
    rsi = v4637;

    // 0x1418c0826: add rax, rdx
    rax = v4653;

    // 0x1418c082d: add rax, rsi
    rax = v4661;

    // 0x1418c084b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3334;

    // 0x1418c087c: mov rcx, r13
    rcx = v4359;

    // 0x1418c087f: mov rbx, r13
    rbx = v4359;

    // 0x1418c088a: add rsi, rax
    rsi = v4706;

    // 0x1418c0891: sub rsi, rcx
    rsi = v4753;

    // 0x1418c0894: add rdx, rcx
    rdx = v4761;

    // 0x1418c089b: add rdx, rsi
    rdx = v4777;

    // 0x1418c08e6: mov r10, r9
    r10 = v4683;

    // 0x1418c08e9: xor r9, rdi
    r9 = v4855;

    // 0x1418c08f0: mov rcx, r9
    rcx = v4866;

    // 0x1418c08f7: mov r8, r9
    r8 = v4866;

    // 0x1418c0901: add rax, rsi
    rax = v4843;

    // 0x1418c0915: mov r9, r10
    r9 = v4857;

    // 0x1418c0918: mov r11, r10
    r11 = v4857;

    // 0x1418c091b: xor r9, rdi
    r9 = v4914;

    // 0x1418c0922: mov rcx, r9
    rcx = v4927;

    // 0x1418c0929: mov rsi, r9
    rsi = v4927;

    // 0x1418c0954: mov r8, r10
    r8 = v4857;

    // 0x1418c0957: xor r8, rdi
    r8 = v4983;

    // 0x1418c095e: mov rcx, r8
    rcx = v4994;

    // 0x1418c0965: mov r10, r8
    r10 = v4994;

    // 0x1418c099e: mov r14, rbx
    r14 = v4743;

    // 0x1418c09bb: mov r8, r11
    r8 = v4918;

    // 0x1418c09be: xor r8, rdi
    r8 = v5089;

    // 0x1418c09c5: mov rcx, r8
    rcx = v5111;

    // 0x1418c09cc: mov r9, r8
    r9 = v5111;

    // 0x1418c09f3: mov r9, rdi
    r9 = v5175;

    // 0x1418c0a00: mov r8, r11
    r8 = v4918;

    // 0x1418c0a03: xor r8, rdi
    r8 = v5179;

    // 0x1418c0a0a: mov rcx, r8
    rcx = v5190;

    // 0x1418c0a11: mov r10, r8
    r10 = v5190;

    // 0x1418c0a18: shr r10, cl
    r10 = v5205;

    // 0x1418c0a2c: mov r11, r9
    r11 = v5232;

    // 0x1418c0a44: mov r9, r12
    r9 = v4398;

    // 0x1418c0a47: mov rdi, r12
    rdi = v4398;

    // 0x1418c0a4a: xor rdi, rdx
    rdi = v5263;

    // 0x1418c0a51: mov rcx, rdi
    rcx = v5276;

    // 0x1418c0a58: mov rax, rdi
    rax = v5276;

    // 0x1418c0a8b: add rdx, r14
    rdx = v5347;

    // 0x1418c0a9c: mov r8, qword ptr [rbp - 0x20]
    r8 = v2844;

    // 0x1418c0aa6: sub r14, rdx
    r14 = v5343;

    // 0x1418c0ab3: add r11, r14
    r11 = v5399;

    // 0x1418c0ac1: add rax, r14
    rax = v5334;

    // 0x1418c0ac4: sub rax, r11
    rax = v5426;

    // 0x1418c0acd: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3141;

    // 0x1418c0ad1: or rdi, rdx
    rdi = v5451;

    // 0x1418c0ade: xor rdx, r10
    rdx = v5460;

    // 0x1418c0ae5: mov rcx, rdx
    rcx = v5469;

    // 0x1418c0aec: mov rsi, rdx
    rsi = v5469;

    // 0x1418c0b12: mov rax, qword ptr [rbp - 0x40]
    rax = v4489;

    // 0x1418c0b21: lea rax, [r14 + rsi]
    rax = v5519;

    // 0x1418c0b25: sub rax, r11
    rax = v5561;

    // 0x1418c0b28: sub rax, r12
    rax = v5563;

    // 0x1418c0b42: mov rbx, rdi
    rbx = v5453;

    // 0x1418c0b45: xor rbx, rdx
    rbx = v5589;

    // 0x1418c0b4c: mov rcx, rbx
    rcx = v5600;

    // 0x1418c0b53: mov rax, rbx
    rax = v5600;

    // 0x1418c0b6a: mov rsi, rdi
    rsi = v5453;

    // 0x1418c0b6d: xor rsi, r15
    rsi = v5636;

    // 0x1418c0b74: mov rcx, rsi
    rcx = v5647;

    // 0x1418c0b7b: mov rbx, rsi
    rbx = v5647;

    // 0x1418c0b9d: mov rsi, rdi
    rsi = v5453;

    // 0x1418c0ba0: xor rsi, rdx
    rsi = v5698;

    // 0x1418c0ba7: mov rcx, rsi
    rcx = v5709;

    // 0x1418c0bae: mov r15, rsi
    r15 = v5709;

    // 0x1418c0bdc: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3450;

    // 0x1418c0c02: mov rbx, rdi
    rbx = v5453;

    // 0x1418c0c05: xor rbx, rsi
    rbx = v5818;

    // 0x1418c0c0c: mov rcx, rbx
    rcx = v5829;

    // 0x1418c0c13: mov r15, rbx
    r15 = v5829;

    // 0x1418c0c5a: xor rdi, rdx
    rdi = v5927;

    // 0x1418c0c61: mov rcx, rdi
    rcx = v5936;

    // 0x1418c0c68: mov rbx, rdi
    rbx = v5936;

    // 0x1418c0c7c: add rbx, r14
    rbx = v5976;

    // 0x1418c0c7f: sub rbx, r11
    rbx = v5983;

    // 0x1418c0c82: sub rbx, r12
    rbx = v5991;

    // 0x1418c0c85: sub rbx, r10
    rbx = v5999;

    // 0x1418c0c92: mov rdi, r9
    rdi = v5265;

    // 0x1418c0c95: xor rdi, rax
    rdi = v6015;

    // 0x1418c0c9c: mov rcx, rdi
    rcx = v6026;

    // 0x1418c0ca3: mov rdx, rdi
    rdx = v6026;

    // 0x1418c0ccb: mov rdi, r9
    rdi = v5265;

    // 0x1418c0cce: xor rdi, rax
    rdi = v6076;

    // 0x1418c0cd5: mov rcx, rdi
    rcx = v6087;

    // 0x1418c0cdc: mov rbx, rdi
    rbx = v6087;

    // 0x1418c0d16: mov rdi, r9
    rdi = v5265;

    // 0x1418c0d19: xor rdi, rax
    rdi = v6164;

    // 0x1418c0d20: mov rcx, rdi
    rcx = v6175;

    // 0x1418c0d27: mov rbx, rdi
    rbx = v6175;

    // 0x1418c0d58: mov rax, r9
    rax = v5265;

    // 0x1418c0d5b: xor rax, rdi
    rax = v6241;

    // 0x1418c0d62: mov rcx, rax
    rcx = v6252;

    // 0x1418c0d69: mov rbx, rax
    rbx = v6252;

    // 0x1418c0d97: mov r15, rax
    r15 = v6320;

    // 0x1418c0da4: xor r9, rax
    r9 = v6329;

    // 0x1418c0dab: mov rcx, r9
    rcx = v6338;

    // 0x1418c0db2: mov rdi, r9
    rdi = v6338;

    // 0x1418c0dcd: add r14, rdi
    r14 = v6378;

    // 0x1418c0dd0: sub r14, r11
    r14 = v6396;

    // 0x1418c0dd3: sub r14, r12
    r14 = v6404;

    // 0x1418c0dd6: sub r14, r10
    r14 = v6412;

    // 0x1418c0dd9: sub r14, r8
    r14 = v6420;

    // 0x1418c0de9: add r13, qword ptr [rbp - 0x98]
    r13 = v2792;

    // 0x1418c0df0: add r13, qword ptr [rbp - 0xc0]
    r13 = v6446;

    // 0x1418c0df7: add r13, r11
    r13 = v6454;

    // 0x1418c0dfa: add r13, r12
    r13 = v6462;

    // 0x1418c0dfd: add r13, r10
    r13 = v6470;

    // 0x1418c0e00: add r13, r8
    r13 = v6478;

    // 0x1418c0e10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3521;

    // 0x1418c0e1a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4541;

    // 0x1418c0e25: add r12, rax
    r12 = v6496;

    // 0x1418c0e2c: mov rax, qword ptr [rbp - 0xe0]
    rax = v2946;

    // 0x1418c0e33: sub rax, rdi
    rax = v6553;

    // 0x1418c0e36: mov r9, qword ptr [rbp - 0x48]
    r9 = v5409;

    // 0x1418c0e3a: mov r8, r9
    r8 = v6563;

    // 0x1418c0e3d: mov r14, qword ptr [rbp - 8]
    r14 = v4743;

    // 0x1418c0e41: or r8, r14
    r8 = v6567;

    // 0x1418c0e44: mov r13, qword ptr [rbp - 0x18]
    r13 = v5232;

    // 0x1418c0e48: or r8, r13
    r8 = v6576;

    // 0x1418c0e53: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4918;

    // 0x1418c0e57: sub rsi, rdi
    rsi = v6600;

    // 0x1418c0e5e: sub rsi, r8
    rsi = v6602;

    // 0x1418c0e61: sub rax, r8
    rax = v6555;

    // 0x1418c0e64: mov rdi, rsi
    rdi = v6612;

    // 0x1418c0e67: mov r11, qword ptr [rbp - 0x40]
    r11 = v5539;

    // 0x1418c0e6f: add rcx, rdi
    rcx = v6632;

    // 0x1418c0e72: sub rax, rdi
    rax = v6620;

    // 0x1418c0e75: sub rsi, rdi
    rsi = v6612;

    // 0x1418c0e78: mov rdi, rax
    rdi = v6644;

    // 0x1418c0e7b: mov r10, rax
    r10 = v6644;

    // 0x1418c0e7e: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5776;

    // 0x1418c0e86: add rcx, rdi
    rcx = v6666;

    // 0x1418c0e89: sub rsi, rdi
    rsi = v6652;

    // 0x1418c0e8c: sub r10, rdi
    r10 = v6662;

    // 0x1418c0e8f: mov rax, qword ptr [rbp - 0x30]
    rax = v5909;

    // 0x1418c0e97: add rcx, rsi
    rcx = v6696;

    // 0x1418c0e9a: sub r10, rsi
    r10 = v6686;

    // 0x1418c0ea1: add r10, rcx
    r10 = v6700;

    // 0x1418c0eae: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2963;

    // 0x1418c0eb5: imul rcx, rsi
    rcx = t8;

    // 0x1418c0eb9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2989;

    // 0x1418c0ec0: sub rsi, rdx
    rsi = t9;

    // 0x1418c0ec3: mov rdi, r14
    rdi = v6567;

    // 0x1418c0ec6: or rdi, r13
    rdi = v6576;

    // 0x1418c0ecd: sub rcx, rdx
    rcx = t10;

    // 0x1418c0ed0: sub rcx, rdi
    rcx = v6759;

    // 0x1418c0ed3: sub rsi, rdi
    rsi = v6738;

    // 0x1418c0ed6: add rdi, rdx
    rdi = v6736;

    // 0x1418c0ed9: mov r8, rcx
    r8 = v6767;

    // 0x1418c0ee0: mov r14, r9
    r14 = v6563;

    // 0x1418c0ee3: add rdi, r8
    rdi = v6783;

    // 0x1418c0ee6: sub rsi, r8
    rsi = v6775;

    // 0x1418c0ee9: sub rcx, r8
    rcx = v6767;

    // 0x1418c0eec: mov r8, rsi
    r8 = v6807;

    // 0x1418c0ef3: add rdi, r8
    rdi = v6799;

    // 0x1418c0ef6: sub rcx, r8
    rcx = v6815;

    // 0x1418c0ef9: sub rsi, r8
    rsi = v6807;

    // 0x1418c0efc: mov r8, rcx
    r8 = v6837;

    // 0x1418c0eff: mov r9, rbx
    r9 = v6664;

    // 0x1418c0f06: add rdi, r8
    rdi = v6829;

    // 0x1418c0f09: sub rsi, r8
    rsi = v6845;

    // 0x1418c0f0c: sub rcx, r8
    rcx = v6837;

    // 0x1418c0f13: add rdi, rsi
    rdi = v6861;

    // 0x1418c0f16: sub rcx, rsi
    rcx = v6877;

    // 0x1418c0f19: mov r8, r15
    r8 = v6327;

    // 0x1418c0f20: add rcx, rdi
    rcx = v6889;

    // 0x1418c0f23: mov rax, qword ptr [rbp - 0xb8]
    rax = v5885;

    // 0x1418c0f39: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4456;

    // 0x1418c0f47: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2673;

    // 0x1418c0f59: setne cl
    rcx = t11;

    // 0x1418c0f5c: or cl, al
    rcx = t11;

    // 0x1418c0f7d: mov rax, qword ptr [rbp - 0xf8]
    rax = v2976;

    // 0x1418c0f8c: add rsi, rax
    rsi = v7037;

    // 0x1418c0f8f: mov rbx, rdi
    rbx = v6948;

    // 0x1418c0fa0: imul rsi, rdx
    rsi = t12;

    // 0x1418c0fa8: add rsi, rdx
    rsi = v6736;

    // 0x1418c0fb9: mov rax, qword ptr [rbp - 0x100]
    rax = v3002;

    // 0x1418c0fc0: imul rsi, rax
    rsi = t13;

    // 0x1418c0fc4: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3789;

    // 0x1418c0fcb: sub rsi, rdx
    rsi = v7101;

    // 0x1418c0fce: mov rdi, rsi
    rdi = v7107;

    // 0x1418c0fd5: sub rax, rdx
    rax = v7099;

    // 0x1418c0fd8: sub rax, rdi
    rax = v7121;

    // 0x1418c0fdb: sub rsi, rdi
    rsi = v7107;

    // 0x1418c0fde: add rdi, rdx
    rdi = v7105;

    // 0x1418c0fe1: mov rdx, r11
    rdx = v6630;

    // 0x1418c0fe4: mov r8, r11
    r8 = v6630;

    // 0x1418c0feb: add rdi, r8
    rdi = v7157;

    // 0x1418c0fee: sub rsi, r8
    rsi = v7137;

    // 0x1418c0ff1: sub rax, r8
    rax = v7129;

    // 0x1418c0ff4: mov r8, rsi
    r8 = v7169;

    // 0x1418c0ff7: mov r13, r9
    r13 = v6855;

    // 0x1418c0ffe: add rdi, r8
    rdi = v7189;

    // 0x1418c1001: sub rax, r8
    rax = v7177;

    // 0x1418c1004: sub rsi, r8
    rsi = v7169;

    // 0x1418c1007: mov r9, qword ptr [rbp - 0x30]
    r9 = v5909;

    // 0x1418c100f: add rdi, rax
    rdi = v7219;

    // 0x1418c1012: sub rsi, rax
    rsi = v7209;

    // 0x1418c1020: add rsi, rdi
    rsi = v7223;

    // 0x1418c102a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4541;

    // 0x1418c102e: mov rdi, rcx
    rdi = v7273;

    // 0x1418c104f: and r10, rax
    r10 = v7297;

    // 0x1418c106d: or rsi, rax
    rsi = v7331;

    // 0x1418c1070: mov rax, qword ptr [rbp - 0x68]
    rax = v3028;

    // 0x1418c1074: sub rax, rsi
    rax = v7376;

    // 0x1418c1077: mov rdi, r13
    rdi = v7187;

    // 0x1418c107a: mov r11, r13
    r11 = v7187;

    // 0x1418c107d: or rdi, rdx
    rdi = v7153;

    // 0x1418c1080: or rdi, r15
    rdi = v6327;

    // 0x1418c1083: or rdi, r9
    rdi = v7217;

    // 0x1418c1086: or rdi, qword ptr [rbp - 0x10]
    rdi = v6578;

    // 0x1418c108e: add rdi, rsi
    rdi = v7369;

    // 0x1418c10b8: mov rax, qword ptr [rbp - 8]
    rax = v4743;

    // 0x1418c10d2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5232;

    // 0x1418c10e4: add r8, rax
    r8 = v7492;

    // 0x1418c10f5: sub r10, rdi
    r10 = v7506;

    // 0x1418c10fc: sub rax, r8
    rax = v7482;

    // 0x1418c110d: lea r15, [rax + rcx]
    r15 = v7539;

    // 0x1418c1115: mov rbx, r14
    rbx = v6797;

    // 0x1418c1118: mov rax, qword ptr [rbp - 0x108]
    rax = v3041;

    // 0x1418c113f: add r14, rcx
    r14 = v7563;

    // 0x1418c1150: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3789;

    // 0x1418c115b: sub rcx, r14
    rcx = v7563;

    // 0x1418c115e: mov r12, rcx
    r12 = v7587;

    // 0x1418c1161: sub r12, rax
    r12 = v7595;

    // 0x1418c1164: add r13, r12
    r13 = v7597;

    // 0x1418c1167: add r12, rdx
    r12 = v7581;

    // 0x1418c1178: add rbx, rax
    rbx = v7549;

    // 0x1418c117f: add rax, rcx
    rax = v7587;

    // 0x1418c1182: add r14, rbx
    r14 = v7627;

    // 0x1418c1185: mov rsi, r11
    rsi = v7388;

    // 0x1418c118c: sub r12, r13
    r12 = v7613;

    // 0x1418c118f: sub rax, r13
    rax = v7639;

    // 0x1418c1192: add r14, r13
    r14 = v7657;

    // 0x1418c1199: sub rax, r12
    rax = v7669;

    // 0x1418c119c: add r14, r12
    r14 = v7685;

    // 0x1418c119f: mov r13, qword ptr [rbp - 0xa8]
    r13 = v6327;

    // 0x1418c11aa: add r14, rax
    r14 = v7707;

    // 0x1418c11ad: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1418c11c6: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3054;

    // 0x1418c11cd: imul rax, rcx
    rax = t14;

    // 0x1418c11d1: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7017;

    // 0x1418c11d9: add rax, rcx
    rax = v7734;

    // 0x1418c11ee: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3067;

    // 0x1418c11fd: add rax, rcx
    rax = v7767;

    // 0x1418c1208: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3080;

    // 0x1418c120f: mov rax, qword ptr [rbp - 0x38]
    rax = v4918;

    // 0x1418c1213: sub rdx, rax
    rdx = v7796;

    // 0x1418c1216: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6578;

    // 0x1418c121e: mov r11, qword ptr [rbp - 0x28]
    r11 = v4541;

    // 0x1418c1222: sub r11, rax
    r11 = v7814;

    // 0x1418c1225: add rax, rcx
    rax = v7810;

    // 0x1418c1228: sub r11, rcx
    r11 = v7816;

    // 0x1418c122b: sub rdx, rcx
    rdx = v7800;

    // 0x1418c122e: mov rcx, r11
    rcx = v7832;

    // 0x1418c1231: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5539;

    // 0x1418c1239: add rax, rcx
    rax = v7852;

    // 0x1418c123c: sub rdx, rcx
    rdx = v7840;

    // 0x1418c123f: sub r11, rcx
    r11 = v7832;

    // 0x1418c1242: mov rcx, rdx
    rcx = v7864;

    // 0x1418c1249: add rax, rcx
    rax = v7882;

    // 0x1418c124c: sub r11, rcx
    r11 = v7872;

    // 0x1418c124f: sub rdx, rcx
    rdx = v7864;

    // 0x1418c1256: add rax, r11
    rax = v7910;

    // 0x1418c1259: sub rdx, r11
    rdx = v7902;

    // 0x1418c1260: add rdx, rax
    rdx = v7914;

    // 0x1418c126b: add r10, rdi
    r10 = v7488;

    // 0x1418c126e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5519;

    // 0x1418c1272: sub rcx, r10
    rcx = v7961;

    // 0x1418c1286: mov r14, rsi
    r14 = v7655;

    // 0x1418c1289: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6378;

    // 0x1418c1290: sub rcx, r10
    rcx = v7987;

    // 0x1418c1293: sub rcx, rax
    rcx = v7989;

    // 0x1418c1296: mov rdx, rcx
    rdx = v7997;

    // 0x1418c12a6: add r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x1418c12ad: add r10, rax
    r10 = v8017;

    // 0x1418c12c1: add rax, rcx
    rax = v8035;

    // 0x1418c12cc: mov rdi, qword ptr [rbp - 8]
    rdi = v7520;

    // 0x1418c12d0: sub rdi, r15
    rdi = v8066;

    // 0x1418c12dd: lea rcx, [rdi + rax]
    rcx = v8076;

    // 0x1418c12e5: sub rdi, rcx
    rdi = v8068;

    // 0x1418c12f2: lea rdx, [rdi + rsi]
    rdx = v8092;

    // 0x1418c12fa: sub rdi, rdx
    rdi = v8084;

    // 0x1418c12fd: add rax, rdi
    rax = v8076;

    // 0x1418c1304: sub rdi, rax
    rdi = v8100;

    // 0x1418c1307: add rdi, rsi
    rdi = v8092;

    // 0x1418c130e: mov r9, qword ptr [rbp - 0x68]
    r9 = v7465;

    // 0x1418c1312: add r9, qword ptr [rbp - 0x78]
    r9 = v3015;

    // 0x1418c1316: add r9, r8
    r9 = v8142;

    // 0x1418c1319: add r9, r15
    r9 = v8150;

    // 0x1418c131c: add r9, rcx
    r9 = v8158;

    // 0x1418c131f: add r9, rdx
    r9 = v8166;

    // 0x1418c1322: add r9, rax
    r9 = v8174;

    // 0x1418c1325: add r9, rdi
    r9 = v8182;

    // 0x1418c1340: pop rbp
    rbp = v2057;

    // 0x1403ac254: mov rsp, r12
    rsp = v7719;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6720;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6911;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7047;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7078;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7254;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7422;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7711;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7746;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7777;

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
    rdx = v7934;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8248;

    // 0x14014ff7b: mov rax, rcx
    rax = v8242;

    // 0x14014ff88: mov r10, rsi
    r10 = v8376;

    // 0x14014ff8b: imul r10, r8
    r10 = t15;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8384;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t16;

    // 0x14014ff96: mov rcx, r10
    rcx = v8384;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t17;

    // 0x14014ff9d: shr rbx, cl
    rbx = t18;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8298;

    // 0x14014ffa3: xor rbx, r10
    rbx = t19;

    // 0x14014ffa6: imul rbx, r8
    rbx = t20;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t21;

    // 0x14014ffb1: or rax, r9
    rax = v8272;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t22;

    // 0x14014ffc9: neg rcx
    rcx = t23;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t24;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t25;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t26;

    // 0x14014fff8: imul rdx, rbx
    rdx = t27;

    // 0x140150003: sub r9, rdx
    r9 = t28;

    // 0x140150006: mov rdx, rax
    rdx = v8440;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t29;
    *(uint8_t*)0x7fff001fee4e = t30;
    *(uint8_t*)0x7fff001fee4d = t31;
    *(uint8_t*)0x7fff001fee4c = t32;
    *(uint8_t*)0x7fff001fee4b = t33;
    *(uint8_t*)0x7fff001fee4a = t34;
    *(uint8_t*)0x7fff001fee49 = t35;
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
    *(uint8_t*)0x7fff001fee77 = t36;
    *(uint8_t*)0x7fff001fee76 = t37;
    *(uint8_t*)0x7fff001fee75 = t38;
    *(uint8_t*)0x7fff001fee74 = t39;
    *(uint8_t*)0x7fff001fee73 = t40;
    *(uint8_t*)0x7fff001fee72 = t41;
    *(uint8_t*)0x7fff001fee71 = t42;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t43;
    *(uint8_t*)0x7fff001fee96 = t44;
    *(uint8_t*)0x7fff001fee95 = t45;
    *(uint8_t*)0x7fff001fee94 = t46;
    *(uint8_t*)0x7fff001fee93 = t47;
    *(uint8_t*)0x7fff001fee92 = t48;
    *(uint8_t*)0x7fff001fee91 = t49;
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
    *(uint8_t*)0x7fff001feecf = t50;
    *(uint8_t*)0x7fff001feece = t51;
    *(uint8_t*)0x7fff001feecd = t52;
    *(uint8_t*)0x7fff001feecc = t53;
    *(uint8_t*)0x7fff001feecb = t54;
    *(uint8_t*)0x7fff001feeca = t55;
    *(uint8_t*)0x7fff001feec9 = t56;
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
    *(uint8_t*)0x7fff001fee27 = t57;
    *(uint8_t*)0x7fff001fee26 = t58;
    *(uint8_t*)0x7fff001fee25 = t59;
    *(uint8_t*)0x7fff001fee24 = t60;
    *(uint8_t*)0x7fff001fee23 = t61;
    *(uint8_t*)0x7fff001fee22 = t62;
    *(uint8_t*)0x7fff001fee21 = t63;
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
    *(uint8_t*)0x7fff001fef2f = t64;
    *(uint8_t*)0x7fff001fef2e = t65;
    *(uint8_t*)0x7fff001fef2d = t66;
    *(uint8_t*)0x7fff001fef2c = t67;
    *(uint8_t*)0x7fff001fef2b = t68;
    *(uint8_t*)0x7fff001fef2a = t69;
    *(uint8_t*)0x7fff001fef29 = t70;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t71;
    *(uint8_t*)0x7fff001fef3e = t72;
    *(uint8_t*)0x7fff001fef3d = t73;
    *(uint8_t*)0x7fff001fef3c = t74;
    *(uint8_t*)0x7fff001fef3b = t75;
    *(uint8_t*)0x7fff001fef3a = t76;
    *(uint8_t*)0x7fff001fef39 = t77;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t78;
    *(uint8_t*)0x7fff001fef46 = t79;
    *(uint8_t*)0x7fff001fef45 = t80;
    *(uint8_t*)0x7fff001fef44 = t81;
    *(uint8_t*)0x7fff001fef43 = t82;
    *(uint8_t*)0x7fff001fef42 = t83;
    *(uint8_t*)0x7fff001fef41 = t84;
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
    *(uint8_t*)0x7fff001fef67 = t85;
    *(uint8_t*)0x7fff001fef66 = t86;
    *(uint8_t*)0x7fff001fef65 = t87;
    *(uint8_t*)0x7fff001fef64 = t88;
    *(uint8_t*)0x7fff001fef63 = t89;
    *(uint8_t*)0x7fff001fef62 = t90;
    *(uint8_t*)0x7fff001fef61 = t91;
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
    *(uint8_t*)0x7fff001fef97 = t92;
    *(uint8_t*)0x7fff001fef96 = t93;
    *(uint8_t*)0x7fff001fef95 = t94;
    *(uint8_t*)0x7fff001fef94 = t95;
    *(uint8_t*)0x7fff001fef93 = t96;
    *(uint8_t*)0x7fff001fef92 = t97;
    *(uint8_t*)0x7fff001fef91 = t98;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t99;
    *(uint8_t*)0x7fff001fef9e = t100;
    *(uint8_t*)0x7fff001fef9d = t101;
    *(uint8_t*)0x7fff001fef9c = t102;
    *(uint8_t*)0x7fff001fef9b = t103;
    *(uint8_t*)0x7fff001fef9a = t104;
    *(uint8_t*)0x7fff001fef99 = t105;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t106;
    *(uint8_t*)0x7fff001fefb6 = t107;
    *(uint8_t*)0x7fff001fefb5 = t108;
    *(uint8_t*)0x7fff001fefb4 = t109;
    *(uint8_t*)0x7fff001fefb3 = t110;
    *(uint8_t*)0x7fff001fefb2 = t111;
    *(uint8_t*)0x7fff001fefb1 = t112;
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

    // 0x14043f201: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f66382: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f66393: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418c01b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t85;
    *(uint8_t*)0x7fff001fee36 = t86;
    *(uint8_t*)0x7fff001fee35 = t87;
    *(uint8_t*)0x7fff001fee34 = t88;
    *(uint8_t*)0x7fff001fee33 = t89;
    *(uint8_t*)0x7fff001fee32 = t90;
    *(uint8_t*)0x7fff001fee31 = t91;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418c01c0: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xf3;
    *(uint8_t*)0x7fff001fed9e = 0xbd;
    *(uint8_t*)0x7fff001fed9d = 0x2a;
    *(uint8_t*)0x7fff001fed9c = 0xdb;
    *(uint8_t*)0x7fff001fed9b = 0x14;
    *(uint8_t*)0x7fff001fed9a = 0xec;
    *(uint8_t*)0x7fff001fed99 = 0xad;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x1418c01e9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xddf1fcd966289519;

    // 0x1418c01fd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xddf1fcd96628951a;

    // 0x1418c0217: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x1418c025c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1418c0268: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t113;
    *(uint8_t*)0x7fff001fed56 = t114;
    *(uint8_t*)0x7fff001fed55 = t115;
    *(uint8_t*)0x7fff001fed54 = t116;
    *(uint8_t*)0x7fff001fed53 = t117;
    *(uint8_t*)0x7fff001fed52 = t118;
    *(uint8_t*)0x7fff001fed51 = t119;
    *(uint64_t*)0x7fff001fed50 = v2946;

    // 0x1418c0278: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t120;
    *(uint8_t*)0x7fff001fed4e = t121;
    *(uint8_t*)0x7fff001fed4d = t122;
    *(uint8_t*)0x7fff001fed4c = t123;
    *(uint8_t*)0x7fff001fed4b = t124;
    *(uint8_t*)0x7fff001fed4a = t125;
    *(uint8_t*)0x7fff001fed49 = t126;
    *(uint64_t*)0x7fff001fed48 = v2963;

    // 0x1418c0284: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x60;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x4;
    *(uint64_t*)0x7fff001fed38 = v2976;

    // 0x1418c0290: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t127;
    *(uint8_t*)0x7fff001fed46 = t128;
    *(uint8_t*)0x7fff001fed45 = t129;
    *(uint8_t*)0x7fff001fed44 = t130;
    *(uint8_t*)0x7fff001fed43 = t131;
    *(uint8_t*)0x7fff001fed42 = t132;
    *(uint8_t*)0x7fff001fed41 = t133;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x1418c029f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t134;
    *(uint8_t*)0x7fff001fed36 = t135;
    *(uint8_t*)0x7fff001fed35 = t136;
    *(uint8_t*)0x7fff001fed34 = t137;
    *(uint8_t*)0x7fff001fed33 = t138;
    *(uint8_t*)0x7fff001fed32 = t139;
    *(uint8_t*)0x7fff001fed31 = t140;
    *(uint64_t*)0x7fff001fed30 = v3002;

    // 0x1418c02ae: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v3015;

    // 0x1418c02ba: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t141;
    *(uint8_t*)0x7fff001fedce = t142;
    *(uint8_t*)0x7fff001fedcd = t143;
    *(uint8_t*)0x7fff001fedcc = t144;
    *(uint8_t*)0x7fff001fedcb = t145;
    *(uint8_t*)0x7fff001fedca = t146;
    *(uint8_t*)0x7fff001fedc9 = t147;
    *(uint64_t*)0x7fff001fedc8 = v3028;

    // 0x1418c02c6: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3041;

    // 0x1418c02d5: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t148;
    *(uint8_t*)0x7fff001fed26 = t149;
    *(uint8_t*)0x7fff001fed25 = t150;
    *(uint8_t*)0x7fff001fed24 = t151;
    *(uint8_t*)0x7fff001fed23 = t152;
    *(uint8_t*)0x7fff001fed22 = t153;
    *(uint8_t*)0x7fff001fed21 = t154;
    *(uint64_t*)0x7fff001fed20 = v3054;

    // 0x1418c02e4: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3067;

    // 0x1418c02f3: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t155;
    *(uint8_t*)0x7fff001fed16 = t156;
    *(uint8_t*)0x7fff001fed15 = t157;
    *(uint8_t*)0x7fff001fed14 = t158;
    *(uint8_t*)0x7fff001fed13 = t159;
    *(uint8_t*)0x7fff001fed12 = t160;
    *(uint8_t*)0x7fff001fed11 = t161;
    *(uint64_t*)0x7fff001fed10 = v3080;

    // 0x1418c037d: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v3141;

    // 0x1418c03a9: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3208;

    // 0x1418c03cb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2850;

    // 0x1418c03d5: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3334;

    // 0x1418c041b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418c0442: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3450;

    // 0x1418c04cb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3612;

    // 0x1418c04df: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3641;

    // 0x1418c04e3: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x1418c0507: cmp rdx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418c051e: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v3521;

    // 0x1418c05e8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3789;

    // 0x1418c062f: mov qword ptr [rsi + rax], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3789;

    // 0x1418c0642: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4090;

    // 0x1418c0736: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x95;
    *(uint8_t*)0x7fff001fed5e = 0x2b;
    *(uint8_t*)0x7fff001fed5d = 0xfc;
    *(uint8_t*)0x7fff001fed5c = 0x65;
    *(uint8_t*)0x7fff001fed5b = 0xfb;
    *(uint8_t*)0x7fff001fed5a = 0xbc;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v4374;

    // 0x1418c0780: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x98;
    *(uint8_t*)0x7fff001fed66 = 0x92;
    *(uint8_t*)0x7fff001fed65 = 0x22;
    *(uint8_t*)0x7fff001fed64 = 0xa;
    *(uint8_t*)0x7fff001fed63 = 0x4e;
    *(uint8_t*)0x7fff001fed62 = 0xcf;
    *(uint8_t*)0x7fff001fed61 = 0x47;
    *(uint64_t*)0x7fff001fed60 = v4456;

    // 0x1418c07c1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4541;

    // 0x1418c0815: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4489;

    // 0x1418c09a1: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v4743;

    // 0x1418c09b7: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4918;

    // 0x1418c09ec: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x700457d29543d9f8;

    // 0x1418c0a25: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4895;

    // 0x1418c0a2f: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5232;

    // 0x1418c0a65: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0xd2;
    *(uint8_t*)0x7fff001fede6 = 0x4e;
    *(uint8_t*)0x7fff001fede5 = 0x44;
    *(uint8_t*)0x7fff001fede4 = 0x4d;
    *(uint8_t*)0x7fff001fede3 = 0xd1;
    *(uint8_t*)0x7fff001fede2 = 0xb3;
    *(uint8_t*)0x7fff001fede1 = 0x63;
    *(uint64_t*)0x7fff001fede0 = v5305;

    // 0x1418c0a95: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5365;

    // 0x1418c0ab9: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5409;

    // 0x1418c0b0e: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xba;
    *(uint8_t*)0x7fff001fedde = 0x8c;
    *(uint8_t*)0x7fff001feddd = 0xe3;
    *(uint8_t*)0x7fff001feddc = 0xfb;
    *(uint8_t*)0x7fff001feddb = 0x50;
    *(uint8_t*)0x7fff001fedda = 0xa2;
    *(uint8_t*)0x7fff001fedd9 = 0x3;
    *(uint64_t*)0x7fff001fedd8 = v5519;

    // 0x1418c0b19: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5539;

    // 0x1418c0be3: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5776;

    // 0x1418c0bee: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x7f;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0x9b;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0x7b;
    *(uint8_t*)0x7fff001fed6a = 0x5e;
    *(uint8_t*)0x7fff001fed69 = 0xbf;
    *(uint64_t*)0x7fff001fed68 = v5798;

    // 0x1418c0c37: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xcf;
    *(uint8_t*)0x7fff001fed7e = 0xe3;
    *(uint8_t*)0x7fff001fed7d = 0x8c;
    *(uint8_t*)0x7fff001fed7c = 0x6b;
    *(uint8_t*)0x7fff001fed7b = 0xd3;
    *(uint8_t*)0x7fff001fed7a = 0xea;
    *(uint8_t*)0x7fff001fed79 = 0x72;
    *(uint64_t*)0x7fff001fed78 = v5885;

    // 0x1418c0c4c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5909;

    // 0x1418c0d01: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8bbbb4d642d07cbd;

    // 0x1418c0d47: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x92252b15bcdc629a;

    // 0x1418c0d87: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4caa29b4007bd1a9;

    // 0x1418c0dc6: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xd0;
    *(uint8_t*)0x7fff001fed86 = 0x3b;
    *(uint8_t*)0x7fff001fed85 = 0x6;
    *(uint8_t*)0x7fff001fed84 = 0x88;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0x49;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v6378;

    // 0x1418c0e28: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x1;
    *(uint8_t*)0x7fff001fee16 = 0x93;
    *(uint8_t*)0x7fff001fee15 = 0xd8;
    *(uint8_t*)0x7fff001fee14 = 0xa5;
    *(uint8_t*)0x7fff001fee13 = 0xa0;
    *(uint8_t*)0x7fff001fee12 = 0x6a;
    *(uint8_t*)0x7fff001fee11 = 0x28;
    *(uint64_t*)0x7fff001fee10 = v6534;

    // 0x1418c0e4b: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6578;

    // 0x1418c0f4e: mov qword ptr [rdi], r12
    *(uint8_t*)0x7fff001fee47 = 0x1;
    *(uint8_t*)0x7fff001fee46 = 0x93;
    *(uint8_t*)0x7fff001fee45 = 0xd8;
    *(uint8_t*)0x7fff001fee44 = 0xa5;
    *(uint8_t*)0x7fff001fee43 = 0xa0;
    *(uint8_t*)0x7fff001fee42 = 0x6a;
    *(uint8_t*)0x7fff001fee41 = 0x28;
    *(uint64_t*)0x7fff001fee40 = v6534;

    // 0x1418c0f51: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6720;

    // 0x1418c0f55: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
    *(uint64_t*)0x7fff001fee70 = v6911;

    // 0x1418c0f6f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7017;

    // 0x1418c0f92: mov qword ptr [rdi + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7047;

    // 0x1418c0fab: mov qword ptr [rdi + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
    *(uint64_t*)0x7fff001fee90 = v7078;

    // 0x1418c1015: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6327;

    // 0x1418c1023: mov qword ptr [rbx + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v7254;

    // 0x1418c1054: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418c1060: cmp r10, rax
    *(bytes<0>*)<sym> = v7299;

    // 0x1418c1091: mov qword ptr [rbx + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7422;

    // 0x1418c10c0: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7465;

    // 0x1418c10ff: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7520;

    // 0x1418c11b4: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7711;

    // 0x1418c11dc: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
    *(uint64_t*)0x7fff001fef60 = v7746;

    // 0x1418c1200: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7777;

    // 0x1418c1263: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7934;

    // 0x1418c12c4: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8047;

    // 0x1403ac257: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac25c;

    // 0x1403ac264: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac268;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t183;
    *(uint8_t*)0x7fff001feff6 = t184;
    *(uint8_t*)0x7fff001feff5 = t185;
    *(uint8_t*)0x7fff001feff4 = t186;
    *(uint8_t*)0x7fff001feff3 = t187;
    *(uint8_t*)0x7fff001feff2 = t188;
    *(uint8_t*)0x7fff001feff1 = t189;
    *(uint64_t*)0x7fff001feff0 = v8254;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8262;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t190;
    *(uint8_t*)0x7fff001fefe6 = t191;
    *(uint8_t*)0x7fff001fefe5 = t192;
    *(uint8_t*)0x7fff001fefe4 = t193;
    *(uint8_t*)0x7fff001fefe3 = t194;
    *(uint8_t*)0x7fff001fefe2 = t195;
    *(uint8_t*)0x7fff001fefe1 = t196;
    *(uint64_t*)0x7fff001fefe0 = v8294;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t197;
    *(uint8_t*)0x7fff001fefde = t198;
    *(uint8_t*)0x7fff001fefdd = t199;
    *(uint8_t*)0x7fff001fefdc = t200;
    *(uint8_t*)0x7fff001fefdb = t201;
    *(uint8_t*)0x7fff001fefda = t202;
    *(uint8_t*)0x7fff001fefd9 = t203;
    *(uint64_t*)0x7fff001fefd8 = v8292;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25c08: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
