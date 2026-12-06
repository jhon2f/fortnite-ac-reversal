# Devirtualized pseudocode — chain driver_1403fac61

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fac61` |
| seed | `0x4a64d815f5aa825` |
| insns_emulated | `4000` |
| expected_insns | `890` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb15fc12df0768c1a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 842 |
| raw mem_writes | 7187 |
| stmts after lifting | 8029 |
| constant-only writes before fold | 7440 |
| constant-only writes after fold  | 7440 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 6774 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0xb15fc12df076744a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb15fc12df0768c1c
```

## CSE common sub-expressions

```
    t1 = (v2928 ^ v2403)
    t2 = (v5962 * v5968)
    t3 = (v5970 + v5976)
    t4 = (v5974 + v5968)
    t5 = (v6036 + v6028)
    t6 = (v6103 - v6099)
    t7 = (v6149 * v5968)
    t8 = (v6151 + v6075)
    t9 = (v6225 - v6099)
   t10 = (v6370 - v6363)
   t11 = (v6380 + v6372)
   t12 = (v6392 + v6447)
   t13 = (v6528 - v6526)
   t14 = (v6538 + v6526)
   t15 = (v6779 * v6781)
   t16 = (v6801 - v6797)
   t17 = (v6919 * v6921)
   t18 = (v6921 - v6927)
   t19 = (v6923 - v6927)
   t20 = (v6927 + v6937)
   t21 = (v6941 - v6937)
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
  t106 = extract<63:56>(v2936)
  t107 = extract<55:48>(v2936)
  t108 = extract<47:40>(v2936)
  t109 = extract<39:32>(v2936)
  t110 = extract<31:24>(v2936)
  t111 = extract<23:16>(v2936)
  t112 = extract<15:8>(v2936)
  t113 = extract<63:56>(v3119)
  t114 = extract<55:48>(v3119)
  t115 = extract<47:40>(v3119)
  t116 = extract<39:32>(v3119)
  t117 = extract<31:24>(v3119)
  t118 = extract<23:16>(v3119)
  t119 = extract<15:8>(v3119)
  t120 = extract<63:56>(v3132)
  t121 = extract<55:48>(v3132)
  t122 = extract<47:40>(v3132)
  t123 = extract<39:32>(v3132)
  t124 = extract<31:24>(v3132)
  t125 = extract<23:16>(v3132)
  t126 = extract<15:8>(v3132)
  t127 = extract<63:56>(v3145)
  t128 = extract<55:48>(v3145)
  t129 = extract<47:40>(v3145)
  t130 = extract<39:32>(v3145)
  t131 = extract<31:24>(v3145)
  t132 = extract<23:16>(v3145)
  t133 = extract<15:8>(v3145)
  t134 = extract<63:56>(v3160)
  t135 = extract<55:48>(v3160)
  t136 = extract<47:40>(v3160)
  t137 = extract<39:32>(v3160)
  t138 = extract<31:24>(v3160)
  t139 = extract<23:16>(v3160)
  t140 = extract<15:8>(v3160)
  t141 = extract<63:56>(v3175)
  t142 = extract<55:48>(v3175)
  t143 = extract<47:40>(v3175)
  t144 = extract<39:32>(v3175)
  t145 = extract<31:24>(v3175)
  t146 = extract<23:16>(v3175)
  t147 = extract<15:8>(v3175)
  t148 = extract<63:56>(v3188)
  t149 = extract<55:48>(v3188)
  t150 = extract<47:40>(v3188)
  t151 = extract<39:32>(v3188)
  t152 = extract<31:24>(v3188)
  t153 = extract<23:16>(v3188)
  t154 = extract<15:8>(v3188)
  t155 = extract<63:56>(v6542)
  t156 = extract<55:48>(v6542)
  t157 = extract<47:40>(v6542)
  t158 = extract<39:32>(v6542)
  t159 = extract<31:24>(v6542)
  t160 = extract<23:16>(v6542)
  t161 = extract<15:8>(v6542)
  t162 = extract<63:56>(v6716)
  t163 = extract<55:48>(v6716)
  t164 = extract<47:40>(v6716)
  t165 = extract<39:32>(v6716)
  t166 = extract<31:24>(v6716)
  t167 = extract<23:16>(v6716)
  t168 = extract<15:8>(v6716)
  t169 = extract<63:56>(v6451)
  t170 = extract<55:48>(v6451)
  t171 = extract<47:40>(v6451)
  t172 = extract<39:32>(v6451)
  t173 = extract<31:24>(v6451)
  t174 = extract<23:16>(v6451)
  t175 = extract<15:8>(v6451)
  t176 = extract<63:56>(v6831)
  t177 = extract<55:48>(v6831)
  t178 = extract<47:40>(v6831)
  t179 = extract<39:32>(v6831)
  t180 = extract<31:24>(v6831)
  t181 = extract<23:16>(v6831)
  t182 = extract<15:8>(v6831)
  t183 = extract<63:56>(v6969)
  t184 = extract<55:48>(v6969)
  t185 = extract<47:40>(v6969)
  t186 = extract<39:32>(v6969)
  t187 = extract<31:24>(v6969)
  t188 = extract<23:16>(v6969)
  t189 = extract<15:8>(v6969)
  t190 = extract<63:56>(v7004)
  t191 = extract<55:48>(v7004)
  t192 = extract<47:40>(v7004)
  t193 = extract<39:32>(v7004)
  t194 = extract<31:24>(v7004)
  t195 = extract<23:16>(v7004)
  t196 = extract<15:8>(v7004)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424cb3e0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14089a719: mov rbp, rsp
    rbp = v2770;

    // 0x14089a723: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14089a763: mov r9, rdx
    r9 = v2850;

    // 0x14089a766: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14089a775: mov rcx, rdx
    rcx = v2856;

    // 0x14089a778: mov rbx, rdx
    rbx = v2856;

    // 0x14089a77e: mov rdx, rcx
    rdx = v2862;

    // 0x14089a791: imul rsi, r9
    rsi = v2882;

    // 0x14089a795: mov r10, r9
    r10 = v2852;

    // 0x14089a79f: mov r9, rdi
    r9 = v2854;

    // 0x14089a7bc: xor rdi, qword ptr [r12 + 0x150]
    rdi = t1;

    // 0x14089a7e8: imul rdx, r10
    rdx = v2981;

    // 0x14089a82d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14089a845: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14089a851: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14089a85a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14089a869: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14089a871: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14089a880: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14089a888: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14089a897: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14089a8f7: mov rax, r15
    rax = v3290;

    // 0x14089a90e: mov r11, rsi
    r11 = v3173;

    // 0x14089a911: xor r11, r12
    r11 = v3330;

    // 0x14089a918: mov rcx, r11
    rcx = v3341;

    // 0x14089a91f: mov r14, r11
    r14 = v3341;

    // 0x14089a947: mov r11, rsi
    r11 = v3173;

    // 0x14089a94a: xor r11, rax
    r11 = v3391;

    // 0x14089a951: mov rcx, r11
    rcx = v3402;

    // 0x14089a958: mov rdx, r11
    rdx = v3402;

    // 0x14089a983: mov r14, rsi
    r14 = v3173;

    // 0x14089a986: xor r14, r11
    r14 = v3458;

    // 0x14089a98d: mov rcx, r14
    rcx = v3469;

    // 0x14089a994: mov r12, r14
    r12 = v3469;

    // 0x14089a99b: shr r12, cl
    r12 = v3484;

    // 0x14089a9c1: mov r14, r13
    r14 = v3158;

    // 0x14089a9d1: or rcx, rax
    rcx = v3451;

    // 0x14089a9e2: mov rax, rsi
    rax = v3173;

    // 0x14089a9e5: mov r13, rsi
    r13 = v3173;

    // 0x14089a9e8: xor rax, r8
    rax = v3568;

    // 0x14089a9ef: mov rcx, rax
    rcx = v3581;

    // 0x14089a9f6: mov r11, rax
    r11 = v3581;

    // 0x14089aa4d: imul rbx, rax
    rbx = v3372;

    // 0x14089aa51: mov r9, rax
    r9 = v3666;

    // 0x14089aa61: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2792;

    // 0x14089aa88: imul rdx, r9
    rdx = v3726;

    // 0x14089aaa0: mov r10, qword ptr [rbp - 0x18]
    r10 = v3222;

    // 0x14089aadf: mov r12, qword ptr [rbp - 8]
    r12 = v3106;

    // 0x14089aae7: mov rdi, r11
    rdi = v3649;

    // 0x14089aaea: mov rcx, qword ptr [rcx + r11]
    rcx = v3572;

    // 0x14089aaf9: mov rcx, qword ptr [rsi + r11]
    rcx = v3572;

    // 0x14089ab04: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3796;

    // 0x14089ab20: imul r8, r9
    r8 = v3833;

    // 0x14089ab2c: mov r9, r13
    r9 = v3572;

    // 0x14089ab32: mov rbx, r13
    rbx = v3572;

    // 0x14089ab43: mov r8, r10
    r8 = v3967;

    // 0x14089ab51: add r8, r14
    r8 = v3980;

    // 0x14089ab5b: mov rax, rsi
    rax = v3992;

    // 0x14089ab62: add rax, r8
    rax = v3984;

    // 0x14089ab7f: mov r11, rax
    r11 = v4005;

    // 0x14089ab85: mov rcx, rax
    rcx = v4005;

    // 0x14089ab88: add rax, rdx
    rax = v4029;

    // 0x14089ab8b: add r11, r11
    r11 = v4033;

    // 0x14089ab8e: mov rdx, rax
    rdx = v4042;

    // 0x14089ab91: sub rax, r11
    rax = v4042;

    // 0x14089ab9f: add r9, r11
    r9 = v4068;

    // 0x14089aba6: mov r11, r13
    r11 = v3572;

    // 0x14089abb4: add r11, r10
    r11 = v4082;

    // 0x14089abb7: add r11, r9
    r11 = v4074;

    // 0x14089abbe: add rsi, r11
    rsi = v4110;

    // 0x14089abdc: mov r9, r15
    r9 = v4022;

    // 0x14089abfe: mov r10, rdi
    r10 = v4209;

    // 0x14089ac4c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2792;

    // 0x14089ac78: mov rsi, r13
    rsi = v3572;

    // 0x14089ac7b: xor rsi, rdx
    rsi = v4394;

    // 0x14089ac82: mov rcx, rsi
    rcx = v4405;

    // 0x14089ac89: mov rax, rsi
    rax = v4405;

    // 0x14089aca0: mov rdi, r13
    rdi = v3572;

    // 0x14089aca3: xor rdi, rsi
    rdi = v4441;

    // 0x14089acaa: mov rcx, rdi
    rcx = v4452;

    // 0x14089acb1: mov r8, rdi
    r8 = v4452;

    // 0x14089acd0: mov rsi, r13
    rsi = v3572;

    // 0x14089acd3: xor rsi, rdx
    rsi = v4496;

    // 0x14089acda: mov rcx, rsi
    rcx = v4507;

    // 0x14089ace1: mov rdi, rsi
    rdi = v4507;

    // 0x14089acf7: add r10, r9
    r10 = v4339;

    // 0x14089ad11: mov r11, r8
    r11 = v4570;

    // 0x14089ad21: mov r9, rcx
    r9 = v4602;

    // 0x14089ad4c: mov rdi, r13
    rdi = v3572;

    // 0x14089ad4f: xor rdi, rsi
    rdi = v4651;

    // 0x14089ad56: mov rcx, rdi
    rcx = v4662;

    // 0x14089ad5d: mov r8, rdi
    r8 = v4662;

    // 0x14089ad96: mov r8, r13
    r8 = v3572;

    // 0x14089ad99: xor r8, rdi
    r8 = v4738;

    // 0x14089ada0: mov rcx, r8
    rcx = v4749;

    // 0x14089ada7: mov r10, r8
    r10 = v4749;

    // 0x14089addd: imul r9, rdx
    r9 = v4579;

    // 0x14089adeb: mov rsi, r13
    rsi = v3572;

    // 0x14089adee: xor rsi, rdx
    rsi = v4848;

    // 0x14089adf5: mov rcx, rsi
    rcx = v4859;

    // 0x14089adfc: mov rax, rsi
    rax = v4859;

    // 0x14089ae13: mov r8, r13
    r8 = v3572;

    // 0x14089ae16: xor r8, rdi
    r8 = v4895;

    // 0x14089ae1d: mov rcx, r8
    rcx = v4906;

    // 0x14089ae24: mov rsi, r8
    rsi = v4906;

    // 0x14089ae46: mov rdi, r13
    rdi = v3572;

    // 0x14089ae49: xor rdi, rdx
    rdi = v4957;

    // 0x14089ae50: mov rcx, rdi
    rcx = v4968;

    // 0x14089ae57: mov r8, rdi
    r8 = v4968;

    // 0x14089ae85: mov rbx, r14
    rbx = v4348;

    // 0x14089ae8a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2852;

    // 0x14089aea5: imul r10, rsi
    r10 = v5067;

    // 0x14089aeb9: mov rdi, r13
    rdi = v3572;

    // 0x14089aebc: xor rdi, rsi
    rdi = v5088;

    // 0x14089aec3: mov rcx, rdi
    rcx = v5099;

    // 0x14089aeca: mov r11, rdi
    r11 = v5099;

    // 0x14089aedb: mov rsi, r8
    rsi = v5037;

    // 0x14089aef6: mov r8, rdx
    r8 = v5172;

    // 0x14089af07: mov rdi, r13
    rdi = v3572;

    // 0x14089af0a: xor rdi, rsi
    rdi = v5178;

    // 0x14089af11: mov rcx, rdi
    rcx = v5189;

    // 0x14089af18: mov r11, rdi
    r11 = v5189;

    // 0x14089af25: mov r14, r8
    r14 = v5218;

    // 0x14089af3d: mov rax, r11
    rax = v5249;

    // 0x14089af43: mov rdi, r9
    rdi = v5057;

    // 0x14089af57: mov rsi, r13
    rsi = v3572;

    // 0x14089af5a: xor rsi, rdx
    rsi = v5298;

    // 0x14089af61: mov rcx, rsi
    rcx = v5309;

    // 0x14089af68: mov r15, rsi
    r15 = v5309;

    // 0x14089af90: mov rdx, r13
    rdx = v3572;

    // 0x14089af93: xor rdx, rax
    rdx = v5359;

    // 0x14089af9a: mov rcx, rdx
    rcx = v5370;

    // 0x14089afa1: mov rsi, rdx
    rsi = v5370;

    // 0x14089afcc: mov rsi, r13
    rsi = v3572;

    // 0x14089afcf: mov r9, r13
    r9 = v3572;

    // 0x14089afd2: xor rsi, rdx
    rsi = v5426;

    // 0x14089afd9: mov rcx, rsi
    rcx = v5439;

    // 0x14089afe0: mov r11, rsi
    r11 = v5439;

    // 0x14089b008: mov r14, qword ptr [rbp - 8]
    r14 = v3106;

    // 0x14089b00f: lea rsi, [r10 + r8]
    rsi = v5075;

    // 0x14089b03f: mov rax, r13
    rax = v3572;

    // 0x14089b042: xor rax, r11
    rax = v5556;

    // 0x14089b049: mov rcx, rax
    rcx = v5567;

    // 0x14089b050: mov r13, rax
    r13 = v5567;

    // 0x14089b05a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3891;

    // 0x14089b05e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4133;

    // 0x14089b065: mov r12, qword ptr [rbp - 0x90]
    r12 = v4551;

    // 0x14089b0a8: mov r13, r9
    r13 = v5430;

    // 0x14089b0ab: xor r13, rdx
    r13 = v5661;

    // 0x14089b0b2: mov rcx, r13
    rcx = v5683;

    // 0x14089b0b9: mov rax, r13
    rax = v5683;

    // 0x14089b0cd: mov r12, qword ptr [rbp - 0x80]
    r12 = v5057;

    // 0x14089b0d7: sub rax, r8
    rax = v5740;

    // 0x14089b0da: sub rax, rdi
    rax = v5748;

    // 0x14089b0e7: xor r9, rdx
    r9 = v5764;

    // 0x14089b0ee: mov rcx, r9
    rcx = v5773;

    // 0x14089b0f5: mov r15, r9
    r15 = v5773;

    // 0x14089b10c: mov r11, qword ptr [rbp - 0x20]
    r11 = v3695;

    // 0x14089b121: mov rax, r15
    rax = v5832;

    // 0x14089b12a: sub rax, r8
    rax = v5849;

    // 0x14089b131: sub rax, rdi
    rax = v5857;

    // 0x14089b134: sub rax, rcx
    rax = v5869;

    // 0x14089b148: add rsi, rdi
    rsi = v5895;

    // 0x14089b14b: add rsi, rcx
    rsi = v5903;

    // 0x14089b15f: mov r12, r11
    r12 = v5814;

    // 0x14089b162: add rax, rdx
    rax = v5921;

    // 0x14089b173: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2915;

    // 0x14089b189: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3119;

    // 0x14089b190: imul rdx, r9
    rdx = t2;

    // 0x14089b1a2: add rdx, r8
    rdx = t3;

    // 0x14089b1a7: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4718;

    // 0x14089b1b8: mov r10, qword ptr [rbp - 0x18]
    r10 = v4813;

    // 0x14089b1c7: sub rax, rdx
    rax = v5958;

    // 0x14089b1ca: add rsi, r9
    rsi = t4;

    // 0x14089b1cd: add rsi, rax
    rsi = t5;

    // 0x14089b1d0: mov r14, qword ptr [rbp - 0x88]
    r14 = v4209;

    // 0x14089b1db: add r14, qword ptr [rbp - 0xc0]
    r14 = v4022;

    // 0x14089b1e2: mov r10, qword ptr [rbp - 0x58]
    r10 = v4602;

    // 0x14089b1ea: sub r8, r10
    r8 = v5976;

    // 0x14089b1ed: add r14, r8
    r14 = v6075;

    // 0x14089b1f0: sub r14, rdx
    r14 = v6083;

    // 0x14089b1f3: imul r14, qword ptr [rbp - 0x50]
    r14 = v6091;

    // 0x14089b1f8: sub rsi, r10
    rsi = v6044;

    // 0x14089b1fb: sub rsi, r14
    rsi = t6;

    // 0x14089b1fe: mov r11, qword ptr [rbp - 0x30]
    r11 = v2792;

    // 0x14089b20b: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3857;

    // 0x14089b212: mov rax, r13
    rax = v6138;

    // 0x14089b222: imul rcx, r9
    rcx = t7;

    // 0x14089b226: add rax, r8
    rax = v6075;

    // 0x14089b229: add rcx, r8
    rcx = t8;

    // 0x14089b22c: sub rax, rdx
    rax = v6155;

    // 0x14089b22f: sub rcx, rdx
    rcx = v6163;

    // 0x14089b232: add rdx, rdi
    rdx = v5964;

    // 0x14089b235: add rdx, r10
    rdx = v6187;

    // 0x14089b238: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5218;

    // 0x14089b240: sub rax, rdi
    rax = v6171;

    // 0x14089b246: sub rcx, rdi
    rcx = v6179;

    // 0x14089b249: sub rcx, r14
    rcx = t9;

    // 0x14089b24f: sub rsi, rdi
    rsi = v6111;

    // 0x14089b252: add rdx, rdi
    rdx = v6241;

    // 0x14089b25a: sub rsi, rax
    rsi = v6249;

    // 0x14089b25d: sub rcx, rax
    rcx = v6233;

    // 0x14089b260: add rdx, rax
    rdx = v6257;

    // 0x14089b263: mov r8, rbx
    r8 = v5654;

    // 0x14089b26e: sub rcx, rsi
    rcx = v6277;

    // 0x14089b271: add rdx, rsi
    rdx = v6285;

    // 0x14089b289: add rbx, rcx
    rbx = v6347;

    // 0x14089b296: mov rdx, r11
    rdx = v6119;

    // 0x14089b29c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3145;

    // 0x14089b2a3: sub rax, rcx
    rax = t10;

    // 0x14089b2b0: add rdi, rax
    rdi = t11;

    // 0x14089b2cc: or r11, r8
    r11 = v6293;

    // 0x14089b2cf: mov rax, qword ptr [rbp - 0x38]
    rax = v3061;

    // 0x14089b2d3: or rax, r11
    rax = v6420;

    // 0x14089b2da: or r12, rax
    r12 = v6422;

    // 0x14089b2dd: imul rdi, r12
    rdi = v6382;

    // 0x14089b2e1: add rsi, rdi
    rsi = t12;

    // 0x14089b2e4: mov rax, r13
    rax = v6138;

    // 0x14089b2e7: mov r9, r13
    r9 = v6138;

    // 0x14089b311: or r8, r14
    r8 = v6499;

    // 0x14089b31b: mov rax, qword ptr [rbp - 0x68]
    rax = v2936;

    // 0x14089b31f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3132;

    // 0x14089b323: sub rdx, rax
    rdx = t13;

    // 0x14089b326: imul rdx, r12
    rdx = v6530;

    // 0x14089b32a: add rdx, rax
    rdx = t14;

    // 0x14089b378: mov r10, qword ptr [rbp - 0x100]
    r10 = v2673;

    // 0x14089b37f: mov r14, qword ptr [rbp - 8]
    r14 = v5935;

    // 0x14089b38a: mov rax, qword ptr [rbp - 0x40]
    rax = v6542;

    // 0x14089b3b2: or rax, r9
    rax = v6765;

    // 0x14089b3bf: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3160;

    // 0x14089b3c6: imul rcx, rdx
    rcx = t15;

    // 0x14089b3ca: sub rdx, rax
    rdx = v6781;

    // 0x14089b3cd: mov r9, qword ptr [rbp - 0x38]
    r9 = v6422;

    // 0x14089b3d1: imul rdx, r9
    rdx = v6787;

    // 0x14089b3d5: sub rcx, rax
    rcx = v6783;

    // 0x14089b3d8: add rax, rdx
    rax = v6797;

    // 0x14089b3db: sub rcx, rdx
    rcx = t16;

    // 0x14089b3de: mov r8, qword ptr [rbp - 0x20]
    r8 = v5933;

    // 0x14089b3e6: add rcx, rax
    rcx = v6809;

    // 0x14089b3f0: mov rax, qword ptr [rbp - 0x120]
    rax = v2820;

    // 0x14089b3f7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5530;

    // 0x14089b3fb: or rax, rdi
    rax = v6852;

    // 0x14089b3fe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5218;

    // 0x14089b402: or rax, rsi
    rax = v6861;

    // 0x14089b405: or rax, r11
    rax = v6413;

    // 0x14089b408: or rax, r8
    rax = v6825;

    // 0x14089b40b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5430;

    // 0x14089b412: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4339;

    // 0x14089b420: add rcx, rdx
    rcx = v6886;

    // 0x14089b434: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3175;

    // 0x14089b43b: imul rax, rcx
    rax = t17;

    // 0x14089b43f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2936;

    // 0x14089b443: sub rcx, rdx
    rcx = t18;

    // 0x14089b446: imul rcx, r9
    rcx = v6929;

    // 0x14089b44a: sub rax, rdx
    rax = t19;

    // 0x14089b44d: add rdx, rcx
    rdx = t20;

    // 0x14089b450: sub rax, rcx
    rax = t21;

    // 0x14089b457: add rax, rdx
    rax = v6949;

    // 0x14089b461: mov rax, qword ptr [rbp - 0x118]
    rax = v3188;

    // 0x14089b468: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3874;

    // 0x14089b46f: sub rax, rcx
    rax = v6988;

    // 0x14089b472: imul rax, r12
    rax = v6992;

    // 0x14089b476: add rax, rcx
    rax = v7000;

    // 0x14089b4a0: sub rax, rcx
    rax = v7037;

    // 0x14089b4a8: add rax, rcx
    rax = v7033;

    // 0x14089b4ab: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5249;

    // 0x14089b4b2: sub rdx, rax
    rdx = v7059;

    // 0x14089b4c6: sub r15, rax
    r15 = v5832;

    // 0x14089b4c9: sub r15, rcx
    r15 = v7083;

    // 0x14089b4d9: add rax, qword ptr [rbp - 0x78]
    rax = v3091;

    // 0x14089b4dd: add rax, rcx
    rax = v7109;

    // 0x14089b4f1: add rcx, rdx
    rcx = v7127;

    // 0x14089b505: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5039;

    // 0x14089b509: imul rax, rdx
    rax = v7158;

    // 0x14089b517: imul rcx, rdx
    rcx = v7166;

    // 0x14089b52c: mov r9, qword ptr [rbp - 0x28]
    r9 = v5654;

    // 0x14089b530: or r9, rdi
    r9 = v6852;

    // 0x14089b533: sub rcx, rdx
    rcx = v7168;

    // 0x14089b547: sub rcx, rsi
    rcx = v7195;

    // 0x14089b55f: add rax, rdx
    rax = v7239;

    // 0x14089b562: add rax, rsi
    rax = v7247;

    // 0x14089b565: add rax, rdi
    rax = v7255;

    // 0x14089b578: mov r12, r10
    r12 = v6690;

    // 0x14089b582: pop rbp
    rbp = v2057;

    // 0x14040beaf: mov rsp, r12
    rsp = v7289;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6351;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6716;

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
    rsi = v6451;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6831;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6900;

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
    rdi = v6969;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7004;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040bebf: call qword ptr [rsp + 8]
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

    // 0x1403fac78: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424cb3f1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424cb402: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14089a718: push rbp
    *(uint8_t*)0x7fff001fee37 = t78;
    *(uint8_t*)0x7fff001fee36 = t79;
    *(uint8_t*)0x7fff001fee35 = t80;
    *(uint8_t*)0x7fff001fee34 = t81;
    *(uint8_t*)0x7fff001fee33 = t82;
    *(uint8_t*)0x7fff001fee32 = t83;
    *(uint8_t*)0x7fff001fee31 = t84;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14089a744: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5ea4460632f39875;

    // 0x14089a74a: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2820;

    // 0x14089a75d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5ea4460632f39876;

    // 0x14089a798: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x14089a7c4: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t106;
    *(uint8_t*)0x7fff001fedce = t107;
    *(uint8_t*)0x7fff001fedcd = t108;
    *(uint8_t*)0x7fff001fedcc = t109;
    *(uint8_t*)0x7fff001fedcb = t110;
    *(uint8_t*)0x7fff001fedca = t111;
    *(uint8_t*)0x7fff001fedc9 = t112;
    *(uint64_t*)0x7fff001fedc8 = v2936;

    // 0x14089a7ec: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v2915;

    // 0x14089a805: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x6a79cdb8;

    // 0x14089a814: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe27b9100eda450f1;

    // 0x14089a81a: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3061;

    // 0x14089a82a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe27b9100eda450f2;

    // 0x14089a831: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xfd;
    *(uint8_t*)0x7fff001fedbe = 0x3c;
    *(uint8_t*)0x7fff001fedbd = 0x51;
    *(uint8_t*)0x7fff001fedbc = 0x2e;
    *(uint8_t*)0x7fff001fedbb = 0x82;
    *(uint8_t*)0x7fff001fedba = 0xf;
    *(uint8_t*)0x7fff001fedb9 = 0x33;
    *(uint64_t*)0x7fff001fedb8 = v3091;

    // 0x14089a841: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3106;

    // 0x14089a84a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t113;
    *(uint8_t*)0x7fff001fed4e = t114;
    *(uint8_t*)0x7fff001fed4d = t115;
    *(uint8_t*)0x7fff001fed4c = t116;
    *(uint8_t*)0x7fff001fed4b = t117;
    *(uint8_t*)0x7fff001fed4a = t118;
    *(uint8_t*)0x7fff001fed49 = t119;
    *(uint64_t*)0x7fff001fed48 = v3119;

    // 0x14089a856: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t120;
    *(uint8_t*)0x7fff001fedf6 = t121;
    *(uint8_t*)0x7fff001fedf5 = t122;
    *(uint8_t*)0x7fff001fedf4 = t123;
    *(uint8_t*)0x7fff001fedf3 = t124;
    *(uint8_t*)0x7fff001fedf2 = t125;
    *(uint8_t*)0x7fff001fedf1 = t126;
    *(uint64_t*)0x7fff001fedf0 = v3132;

    // 0x14089a862: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t127;
    *(uint8_t*)0x7fff001fed3e = t128;
    *(uint8_t*)0x7fff001fed3d = t129;
    *(uint8_t*)0x7fff001fed3c = t130;
    *(uint8_t*)0x7fff001fed3b = t131;
    *(uint8_t*)0x7fff001fed3a = t132;
    *(uint8_t*)0x7fff001fed39 = t133;
    *(uint64_t*)0x7fff001fed38 = v3145;

    // 0x14089a879: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t134;
    *(uint8_t*)0x7fff001fed2e = t135;
    *(uint8_t*)0x7fff001fed2d = t136;
    *(uint8_t*)0x7fff001fed2c = t137;
    *(uint8_t*)0x7fff001fed2b = t138;
    *(uint8_t*)0x7fff001fed2a = t139;
    *(uint8_t*)0x7fff001fed29 = t140;
    *(uint64_t*)0x7fff001fed28 = v3160;

    // 0x14089a890: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t141;
    *(uint8_t*)0x7fff001fed26 = t142;
    *(uint8_t*)0x7fff001fed25 = t143;
    *(uint8_t*)0x7fff001fed24 = t144;
    *(uint8_t*)0x7fff001fed23 = t145;
    *(uint8_t*)0x7fff001fed22 = t146;
    *(uint8_t*)0x7fff001fed21 = t147;
    *(uint64_t*)0x7fff001fed20 = v3175;

    // 0x14089a89f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t148;
    *(uint8_t*)0x7fff001fed1e = t149;
    *(uint8_t*)0x7fff001fed1d = t150;
    *(uint8_t*)0x7fff001fed1c = t151;
    *(uint8_t*)0x7fff001fed1b = t152;
    *(uint8_t*)0x7fff001fed1a = t153;
    *(uint8_t*)0x7fff001fed19 = t154;
    *(uint64_t*)0x7fff001fed18 = v3188;

    // 0x14089a8b0: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x14089a8b7: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3222;

    // 0x14089a8c5: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xda;
    *(uint8_t*)0x7fff001fee06 = 0x8c;
    *(uint8_t*)0x7fff001fee05 = 0x6;
    *(uint8_t*)0x7fff001fee04 = 0xb2;
    *(uint8_t*)0x7fff001fee03 = 0x67;
    *(uint8_t*)0x7fff001fee02 = 0xb4;
    *(uint8_t*)0x7fff001fee01 = 0xc8;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x14089a8f3: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3158;

    // 0x14089a8fd: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x14089a9a8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xcd;
    *(uint8_t*)0x7fff001fed66 = 0x40;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0x21;
    *(uint8_t*)0x7fff001fed63 = 0xce;
    *(uint8_t*)0x7fff001fed62 = 0x2c;
    *(uint8_t*)0x7fff001fed61 = 0x17;
    *(uint64_t*)0x7fff001fed60 = v3438;

    // 0x14089aa0d: mov dword ptr [rcx + rdi], esi
    *(uint32_t*)0x7fff001fecf0 = 0x6a79cdb8;

    // 0x14089aa24: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089aa2e: mov qword ptr [r9 + r11], r13
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3572;

    // 0x14089aa8c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3695;

    // 0x14089aaee: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3857;

    // 0x14089aafd: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3874;

    // 0x14089ab0c: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3891;

    // 0x14089abc5: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4133;

    // 0x14089abe5: cmp r14, r8
    *(bytes<0>*)<sym> = v3980;

    // 0x14089abec: cmp r15, r8
    *(bytes<0>*)<sym> = v4022;

    // 0x14089abef: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4022;

    // 0x14089ac01: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4209;

    // 0x14089ac0d: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089ac2b: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4157;

    // 0x14089ac5a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0xb1;
    *(uint8_t*)0x7fff001fed56 = 0x5f;
    *(uint8_t*)0x7fff001fed55 = 0xc1;
    *(uint8_t*)0x7fff001fed54 = 0x2d;
    *(uint8_t*)0x7fff001fed53 = 0xf0;
    *(uint8_t*)0x7fff001fed52 = 0x76;
    *(uint8_t*)0x7fff001fed51 = 0x74;
    *(uint64_t*)0x7fff001fed50 = v4339;

    // 0x14089acfa: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xb1;
    *(uint8_t*)0x7fff001feda6 = 0x5f;
    *(uint8_t*)0x7fff001feda5 = 0xc1;
    *(uint8_t*)0x7fff001feda4 = 0x2d;
    *(uint8_t*)0x7fff001feda3 = 0xf0;
    *(uint8_t*)0x7fff001feda2 = 0x76;
    *(uint8_t*)0x7fff001feda1 = 0x74;
    *(uint64_t*)0x7fff001feda0 = v4551;

    // 0x14089ad14: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x9f;
    *(uint8_t*)0x7fff001fed6e = 0x54;
    *(uint8_t*)0x7fff001fed6d = 0xc;
    *(uint8_t*)0x7fff001fed6c = 0x4e;
    *(uint8_t*)0x7fff001fed6b = 0x10;
    *(uint8_t*)0x7fff001fed6a = 0x2b;
    *(uint8_t*)0x7fff001fed69 = 0xd6;
    *(uint64_t*)0x7fff001fed68 = v4570;

    // 0x14089ad24: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4602;

    // 0x14089ad38: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0x53;
    *(uint8_t*)0x7fff001fed8d = 0xa5;
    *(uint8_t*)0x7fff001fed8c = 0x53;
    *(uint8_t*)0x7fff001fed8b = 0x91;
    *(uint8_t*)0x7fff001fed8a = 0xcc;
    *(uint8_t*)0x7fff001fed89 = 0x9a;
    *(uint64_t*)0x7fff001fed88 = v4631;

    // 0x14089ad81: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x71;
    *(uint8_t*)0x7fff001fed96 = 0x6e;
    *(uint8_t*)0x7fff001fed95 = 0x5f;
    *(uint8_t*)0x7fff001fed94 = 0xd9;
    *(uint8_t*)0x7fff001fed93 = 0x34;
    *(uint8_t*)0x7fff001fed92 = 0xc9;
    *(uint8_t*)0x7fff001fed91 = 0x96;
    *(uint64_t*)0x7fff001fed90 = v4718;

    // 0x14089adc7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe1260e4f8cbdd537;

    // 0x14089adcd: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4813;

    // 0x14089ae91: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5039;

    // 0x14089aef0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf7ace915ffff1d0f;

    // 0x14089af28: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5218;

    // 0x14089af36: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0xe1;
    *(uint8_t*)0x7fff001fed7e = 0x8f;
    *(uint8_t*)0x7fff001fed7d = 0xde;
    *(uint8_t*)0x7fff001fed7c = 0x4d;
    *(uint8_t*)0x7fff001fed7b = 0x2e;
    *(uint8_t*)0x7fff001fed7a = 0x70;
    *(uint8_t*)0x7fff001fed79 = 0xf5;
    *(uint64_t*)0x7fff001fed78 = v5249;

    // 0x14089af46: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x7d;
    *(uint8_t*)0x7fff001fedb6 = 0xb9;
    *(uint8_t*)0x7fff001fedb5 = 0x65;
    *(uint8_t*)0x7fff001fedb4 = 0x8c;
    *(uint8_t*)0x7fff001fedb3 = 0x82;
    *(uint8_t*)0x7fff001fedb2 = 0x51;
    *(uint8_t*)0x7fff001fedb1 = 0x99;
    *(uint64_t*)0x7fff001fedb0 = v5057;

    // 0x14089b027: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5530;

    // 0x14089b06c: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0xb1;
    *(uint8_t*)0x7fff001ff00e = 0x5f;
    *(uint8_t*)0x7fff001ff00d = 0xc1;
    *(uint8_t*)0x7fff001ff00c = 0x2d;
    *(uint8_t*)0x7fff001ff00b = 0xf0;
    *(uint8_t*)0x7fff001ff00a = 0x76;
    *(uint8_t*)0x7fff001ff009 = 0x74;
    *(uint64_t*)0x7fff001ff008 = v5600;

    // 0x14089b087: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3bb5e0bd57d2c86e;

    // 0x14089b0a1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5430;

    // 0x14089b165: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0xd9;
    *(uint8_t*)0x7fff001fee2e = 0x18;
    *(uint8_t*)0x7fff001fee2d = 0x75;
    *(uint8_t*)0x7fff001fee2c = 0xfb;
    *(uint8_t*)0x7fff001fee2b = 0x4;
    *(uint8_t*)0x7fff001fee2a = 0xf3;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5935;

    // 0x14089b1bf: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6006;

    // 0x14089b266: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5654;

    // 0x14089b281: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5933;

    // 0x14089b2d6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6422;

    // 0x14089b32d: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t155;
    *(uint8_t*)0x7fff001fedf6 = t156;
    *(uint8_t*)0x7fff001fedf5 = t157;
    *(uint8_t*)0x7fff001fedf4 = t158;
    *(uint8_t*)0x7fff001fedf3 = t159;
    *(uint8_t*)0x7fff001fedf2 = t160;
    *(uint8_t*)0x7fff001fedf1 = t161;
    *(uint64_t*)0x7fff001fedf0 = v6542;

    // 0x14089b346: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x14089b35a: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x14089b365: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14089b375: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x3fffff;

    // 0x14089b383: mov qword ptr [r10], r14
    *(uint8_t*)0x7fff001fee47 = 0xd9;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0x75;
    *(uint8_t*)0x7fff001fee44 = 0xfb;
    *(uint8_t*)0x7fff001fee43 = 0x4;
    *(uint8_t*)0x7fff001fee42 = 0xf3;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v6692;

    // 0x14089b386: mov qword ptr [r10 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6351;

    // 0x14089b38e: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
    *(uint64_t*)0x7fff001fee70 = v6716;

    // 0x14089b392: mov qword ptr [r10 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t169;
    *(uint8_t*)0x7fff001feece = t170;
    *(uint8_t*)0x7fff001feecd = t171;
    *(uint8_t*)0x7fff001feecc = t172;
    *(uint8_t*)0x7fff001feecb = t173;
    *(uint8_t*)0x7fff001feeca = t174;
    *(uint8_t*)0x7fff001feec9 = t175;
    *(uint64_t*)0x7fff001feec8 = v6451;

    // 0x14089b3e9: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t176;
    *(uint8_t*)0x7fff001fef2e = t177;
    *(uint8_t*)0x7fff001fef2d = t178;
    *(uint8_t*)0x7fff001fef2c = t179;
    *(uint8_t*)0x7fff001fef2b = t180;
    *(uint8_t*)0x7fff001fef2a = t181;
    *(uint8_t*)0x7fff001fef29 = t182;
    *(uint64_t*)0x7fff001fef28 = v6831;

    // 0x14089b423: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xb1;
    *(uint8_t*)0x7fff001fef36 = 0x5f;
    *(uint8_t*)0x7fff001fef35 = 0xc1;
    *(uint8_t*)0x7fff001fef34 = 0x2d;
    *(uint8_t*)0x7fff001fef33 = 0xf0;
    *(uint8_t*)0x7fff001fef32 = 0x76;
    *(uint8_t*)0x7fff001fef31 = 0x74;
    *(uint64_t*)0x7fff001fef30 = v6900;

    // 0x14089b45a: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
    *(uint64_t*)0x7fff001fef98 = v6969;

    // 0x14089b479: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
    *(uint64_t*)0x7fff001fefb0 = v7004;

    // 0x14089b4f4: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x43;
    *(uint8_t*)0x7fff001fefde = 0x61;
    *(uint8_t*)0x7fff001fefdd = 0x31;
    *(uint8_t*)0x7fff001fefdc = 0x88;
    *(uint8_t*)0x7fff001fefdb = 0xa1;
    *(uint8_t*)0x7fff001fefda = 0x7b;
    *(uint8_t*)0x7fff001fefd9 = 0xd6;
    *(uint64_t*)0x7fff001fefd8 = v7139;

    // 0x14040beb2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x14040beb7;

    // 0x14040bebf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x14040bec3;

    // 0xb15fc12df0768c1a: add byte ptr [rax], al
    *(uint8_t*)0xb15fc12df076744a = 0x5a;
```
