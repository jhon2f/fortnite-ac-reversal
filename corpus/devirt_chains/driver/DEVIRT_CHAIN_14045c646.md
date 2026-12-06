# Devirtualized pseudocode — chain driver_14045c646

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c646` |
| seed | `0x2cb8521f4f6a9e38` |
| insns_emulated | `3824` |
| expected_insns | `1847` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5ff53f037dd50580` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1094 |
| raw mem_writes | 6330 |
| stmts after lifting | 2278 |
| constant-only writes before fold | 1534 |
| constant-only writes after fold  | 1534 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 830 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x2f7b05552837ea20
   rcx = 0x541a5889f691fa6a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5ff53f037dd50582
```

## CSE common sub-expressions

```
    t1 = (v5332 ^ v5330)
    t2 = (v5334 * v5330)
    t3 = (v5345 >> 0x3c)
    t4 = (v5354 >> 0x20)
    t5 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
    t6 = (v5363 ^ v5341)
    t7 = (v5380 * v5330)
    t8 = (v5393 ^ v5391)
    t9 = (v5395 * v5391)
   t10 = (v5406 >> 0x3c)
   t11 = (v5415 >> 0x20)
   t12 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t13 = (v5424 ^ v5402)
   t14 = (v5431 * v5391)
   t15 = (v5387 ^ v5438)
   t16 = (v5451 ^ v5449)
   t17 = (v5453 * v5449)
   t18 = (v5464 >> 0x3c)
   t19 = (v5473 >> 0x20)
   t20 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
   t21 = (v5489 ^ v5442)
   t22 = (v5482 ^ v5460)
   t23 = (v5498 * v5449)
   t24 = (v5505 ^ v5438)
   t25 = (v5328 ^ v5516)
   t26 = (v5518 * v5516)
   t27 = (v5529 >> 0x3c)
   t28 = (v5538 >> 0x20)
   t29 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t30 = (v5554 ^ v5509)
   t31 = (v5556 | v5491)
   t32 = (v5547 ^ v5525)
   t33 = (v5570 * v5516)
   t34 = (v5577 ^ v5438)
   t35 = (v5588 ^ v5581)
   t36 = (v5590 | v5563)
   t37 = concat(0x0, ((v5626 == 0) ? 0x1 : 0x0))
   t38 = (v6329 ^ v6316)
   t39 = (v6353 - v6349)
   t40 = (v6308 ^ v6316)
   t41 = (v6369 - v6349)
   t42 = (v6376 - v6365)
   t43 = (v6349 + v6398)
   t44 = -(v6398)
   t45 = (v6595 - v6575)
   t46 = (v7274 - v7017)
   t47 = (v7289 + v7281)
   t48 = (v7619 - v7303)
   t49 = (v7634 + v7626)
   t50 = (v7708 - v7710)
   t51 = (v7761 - v7754)
   t52 = (v7771 + v7763)
   t53 = (v8499 * v8497)
   t54 = (v8505 >> 0x20)
   t55 = (v8514 >> 0x3c)
   t56 = (v8507 >> (zext<64>(extract<7:0>(v8516)) & 0x3f))
   t57 = (v8523 ^ v8501)
   t58 = (v8530 * v8497)
   t59 = (v8537 ^ v8495)
   t60 = (v8548 * v8541)
   t61 = (v8554 ^ v8495)
   t62 = (v8556 ^ v8550)
   t63 = (v8570 * v8541)
   t64 = (v8576 ^ v8572)
   t65 = (v8585 * v8541)
   t66 = (v8591 - v8587)
   t67 = extract<63:56>(v2048)
   t68 = extract<55:48>(v2048)
   t69 = extract<47:40>(v2048)
   t70 = extract<39:32>(v2048)
   t71 = extract<31:24>(v2048)
   t72 = extract<23:16>(v2048)
   t73 = extract<15:8>(v2048)
   t74 = extract<63:56>(v2050)
   t75 = extract<55:48>(v2050)
   t76 = extract<47:40>(v2050)
   t77 = extract<39:32>(v2050)
   t78 = extract<31:24>(v2050)
   t79 = extract<23:16>(v2050)
   t80 = extract<15:8>(v2050)
   t81 = extract<63:56>(v2054)
   t82 = extract<55:48>(v2054)
   t83 = extract<47:40>(v2054)
   t84 = extract<39:32>(v2054)
   t85 = extract<31:24>(v2054)
   t86 = extract<23:16>(v2054)
   t87 = extract<15:8>(v2054)
   t88 = extract<63:56>(v2058)
   t89 = extract<55:48>(v2058)
   t90 = extract<47:40>(v2058)
   t91 = extract<39:32>(v2058)
   t92 = extract<31:24>(v2058)
   t93 = extract<23:16>(v2058)
   t94 = extract<15:8>(v2058)
   t95 = extract<63:56>(v2056)
   t96 = extract<55:48>(v2056)
   t97 = extract<47:40>(v2056)
   t98 = extract<39:32>(v2056)
   t99 = extract<31:24>(v2056)
  t100 = extract<23:16>(v2056)
  t101 = extract<15:8>(v2056)
  t102 = extract<63:56>(v2051)
  t103 = extract<55:48>(v2051)
  t104 = extract<47:40>(v2051)
  t105 = extract<39:32>(v2051)
  t106 = extract<31:24>(v2051)
  t107 = extract<23:16>(v2051)
  t108 = extract<15:8>(v2051)
  t109 = extract<63:56>(v2053)
  t110 = extract<55:48>(v2053)
  t111 = extract<47:40>(v2053)
  t112 = extract<39:32>(v2053)
  t113 = extract<31:24>(v2053)
  t114 = extract<23:16>(v2053)
  t115 = extract<15:8>(v2053)
  t116 = extract<63:56>(v2055)
  t117 = extract<55:48>(v2055)
  t118 = extract<47:40>(v2055)
  t119 = extract<39:32>(v2055)
  t120 = extract<31:24>(v2055)
  t121 = extract<23:16>(v2055)
  t122 = extract<15:8>(v2055)
  t123 = extract<63:56>(v2057)
  t124 = extract<55:48>(v2057)
  t125 = extract<47:40>(v2057)
  t126 = extract<39:32>(v2057)
  t127 = extract<31:24>(v2057)
  t128 = extract<23:16>(v2057)
  t129 = extract<15:8>(v2057)
  t130 = extract<63:56>(v2403)
  t131 = extract<55:48>(v2403)
  t132 = extract<47:40>(v2403)
  t133 = extract<39:32>(v2403)
  t134 = extract<31:24>(v2403)
  t135 = extract<23:16>(v2403)
  t136 = extract<15:8>(v2403)
  t137 = extract<63:56>(v2059)
  t138 = extract<55:48>(v2059)
  t139 = extract<47:40>(v2059)
  t140 = extract<39:32>(v2059)
  t141 = extract<31:24>(v2059)
  t142 = extract<23:16>(v2059)
  t143 = extract<15:8>(v2059)
  t144 = extract<63:56>(v2049)
  t145 = extract<55:48>(v2049)
  t146 = extract<47:40>(v2049)
  t147 = extract<39:32>(v2049)
  t148 = extract<31:24>(v2049)
  t149 = extract<23:16>(v2049)
  t150 = extract<15:8>(v2049)
  t151 = extract<63:56>(v6316)
  t152 = extract<55:48>(v6316)
  t153 = extract<47:40>(v6316)
  t154 = extract<39:32>(v6316)
  t155 = extract<31:24>(v6316)
  t156 = extract<23:16>(v6316)
  t157 = extract<15:8>(v6316)
  t158 = extract<63:56>(v6331)
  t159 = extract<55:48>(v6331)
  t160 = extract<47:40>(v6331)
  t161 = extract<39:32>(v6331)
  t162 = extract<31:24>(v6331)
  t163 = extract<23:16>(v6331)
  t164 = extract<15:8>(v6331)
  t165 = extract<63:56>(v6479)
  t166 = extract<55:48>(v6479)
  t167 = extract<47:40>(v6479)
  t168 = extract<39:32>(v6479)
  t169 = extract<31:24>(v6479)
  t170 = extract<23:16>(v6479)
  t171 = extract<15:8>(v6479)
  t172 = extract<63:56>(v7019)
  t173 = extract<55:48>(v7019)
  t174 = extract<47:40>(v7019)
  t175 = extract<39:32>(v7019)
  t176 = extract<31:24>(v7019)
  t177 = extract<23:16>(v7019)
  t178 = extract<15:8>(v7019)
  t179 = extract<63:56>(v7440)
  t180 = extract<55:48>(v7440)
  t181 = extract<47:40>(v7440)
  t182 = extract<39:32>(v7440)
  t183 = extract<31:24>(v7440)
  t184 = extract<23:16>(v7440)
  t185 = extract<15:8>(v7440)
  t186 = extract<63:56>(v6623)
  t187 = extract<55:48>(v6623)
  t188 = extract<47:40>(v6623)
  t189 = extract<39:32>(v6623)
  t190 = extract<31:24>(v6623)
  t191 = extract<23:16>(v6623)
  t192 = extract<15:8>(v6623)
  t193 = extract<63:56>(v7650)
  t194 = extract<55:48>(v7650)
  t195 = extract<47:40>(v7650)
  t196 = extract<39:32>(v7650)
  t197 = extract<31:24>(v7650)
  t198 = extract<23:16>(v7650)
  t199 = extract<15:8>(v7650)
  t200 = extract<63:56>(v7733)
  t201 = extract<55:48>(v7733)
  t202 = extract<47:40>(v7733)
  t203 = extract<39:32>(v7733)
  t204 = extract<31:24>(v7733)
  t205 = extract<23:16>(v7733)
  t206 = extract<15:8>(v7733)
  t207 = extract<63:56>(v8391)
  t208 = extract<55:48>(v8391)
  t209 = extract<47:40>(v8391)
  t210 = extract<39:32>(v8391)
  t211 = extract<31:24>(v8391)
  t212 = extract<23:16>(v8391)
  t213 = extract<15:8>(v8391)
  t214 = extract<63:56>(v8423)
  t215 = extract<55:48>(v8423)
  t216 = extract<47:40>(v8423)
  t217 = extract<39:32>(v8423)
  t218 = extract<31:24>(v8423)
  t219 = extract<23:16>(v8423)
  t220 = extract<15:8>(v8423)
  t221 = extract<63:56>(v8421)
  t222 = extract<55:48>(v8421)
  t223 = extract<47:40>(v8421)
  t224 = extract<39:32>(v8421)
  t225 = extract<31:24>(v8421)
  t226 = extract<23:16>(v8421)
  t227 = extract<15:8>(v8421)
  t228 = extract<7:0>(v8587)
  t229 = (0x2 * extract<7:0>(v8587))
  t230 = (0x3 * extract<7:0>(v8587))
  t231 = (0x4 * extract<7:0>(v8587))
  t232 = (0x5 * extract<7:0>(v8587))
  t233 = (0x6 * extract<7:0>(v8587))
  t234 = (0x7 * extract<7:0>(v8587))
  t235 = (0x8 * extract<7:0>(v8587))
  t236 = (0x9 * extract<7:0>(v8587))
  t237 = (0xa * extract<7:0>(v8587))
  t238 = (0xb * extract<7:0>(v8587))
  t239 = (0xc * extract<7:0>(v8587))
  t240 = (0xd * extract<7:0>(v8587))
  t241 = (0xe * extract<7:0>(v8587))
  t242 = (0xf * extract<7:0>(v8587))
  t243 = (0x10 * extract<7:0>(v8587))
  t244 = (0x11 * extract<7:0>(v8587))
  t245 = (0x12 * extract<7:0>(v8587))
  t246 = (0x13 * extract<7:0>(v8587))
  t247 = (0x14 * extract<7:0>(v8587))
  t248 = (0x15 * extract<7:0>(v8587))
  t249 = (0x16 * extract<7:0>(v8587))
  t250 = (0x17 * extract<7:0>(v8587))
  t251 = (0x18 * extract<7:0>(v8587))
  t252 = (0x19 * extract<7:0>(v8587))
  t253 = (0x1a * extract<7:0>(v8587))
  t254 = (0x1b * extract<7:0>(v8587))
  t255 = (0x1c * extract<7:0>(v8587))
  t256 = (0x1d * extract<7:0>(v8587))
  t257 = (0x1e * extract<7:0>(v8587))
  t258 = (0x1f * extract<7:0>(v8587))
  t259 = (0x20 * extract<7:0>(v8587))
  t260 = (0x21 * extract<7:0>(v8587))
  t261 = (0x22 * extract<7:0>(v8587))
  t262 = (0x23 * extract<7:0>(v8587))
  t263 = (0x24 * extract<7:0>(v8587))
  t264 = (0x25 * extract<7:0>(v8587))
  t265 = (0x26 * extract<7:0>(v8587))
  t266 = (0x27 * extract<7:0>(v8587))
  t267 = (0x28 * extract<7:0>(v8587))
  t268 = (0x29 * extract<7:0>(v8587))
  t269 = (0x2a * extract<7:0>(v8587))
  t270 = (0x2b * extract<7:0>(v8587))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414bbab1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e8824a: mov rbp, rsp
    rbp = v2770;

    // 0x141e88254: mov rcx, r12
    rcx = v2673;

    // 0x141e8825b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141e88263: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141e8826b: mov r14, qword ptr [rcx + 0x198]
    r14 = v2731;

    // 0x141e882a6: mov rdx, rax
    rdx = v2848;

    // 0x141e882a9: xor rdx, r8
    rdx = v2850;

    // 0x141e882b0: mov rcx, rdx
    rcx = v2861;

    // 0x141e882b7: mov rsi, rdx
    rsi = v2861;

    // 0x141e882ce: mov r10, rax
    r10 = v2848;

    // 0x141e882d1: xor r10, r9
    r10 = v2897;

    // 0x141e882d8: mov rcx, r10
    rcx = v2908;

    // 0x141e882df: mov rdx, r10
    rdx = v2908;

    // 0x141e8831a: mov r9, rax
    r9 = v2848;

    // 0x141e8831d: xor r9, rsi
    r9 = v2988;

    // 0x141e88324: mov rcx, r9
    rcx = v2999;

    // 0x141e8832b: mov r10, r9
    r10 = v2999;

    // 0x141e8835b: or rcx, r8
    rcx = v2968;

    // 0x141e8836b: mov r8, rax
    r8 = v2848;

    // 0x141e8836e: xor r8, rsi
    r8 = v3091;

    // 0x141e88375: mov rcx, r8
    rcx = v3102;

    // 0x141e8837c: mov r9, r8
    r9 = v3102;

    // 0x141e883b1: mov r10, rsi
    r10 = v3186;

    // 0x141e883be: mov r9, rax
    r9 = v2848;

    // 0x141e883c1: xor r9, r8
    r9 = v3190;

    // 0x141e883c8: mov rcx, r9
    rcx = v3201;

    // 0x141e883cf: mov rsi, r9
    rsi = v3201;

    // 0x141e883dc: mov r15, r10
    r15 = v3230;

    // 0x141e883f4: mov r9, rax
    r9 = v2848;

    // 0x141e883f7: xor r9, r8
    r9 = v3261;

    // 0x141e883fe: mov rcx, r9
    rcx = v3272;

    // 0x141e88405: mov r10, r9
    r10 = v3272;

    // 0x141e88430: mov r10, rax
    r10 = v2848;

    // 0x141e88433: xor r10, r9
    r10 = v3328;

    // 0x141e8843a: mov rcx, r10
    rcx = v3339;

    // 0x141e88441: mov r11, r10
    r11 = v3339;

    // 0x141e88478: mov r9, rax
    r9 = v2848;

    // 0x141e8847b: xor r9, r8
    r9 = v3422;

    // 0x141e88482: mov rcx, r9
    rcx = v3433;

    // 0x141e88489: mov r10, r9
    r10 = v3433;

    // 0x141e884bb: mov r8, rcx
    r8 = v3504;

    // 0x141e884be: mov r9, rcx
    r9 = v3504;

    // 0x141e884c5: or r8, r15
    r8 = v3237;

    // 0x141e884c8: imul r8, rdi
    r8 = v2840;

    // 0x141e884cc: mov r15, r8
    r15 = v3533;

    // 0x141e884ed: mov r13, rdi
    r13 = v3578;

    // 0x141e8851a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2673;

    // 0x141e8851e: mov rdi, qword ptr [rdi + 0xc0]
    rdi = v2390;

    // 0x141e88540: add rdi, r8
    rdi = v3643;

    // 0x141e88554: mov r9, r12
    r9 = v2807;

    // 0x141e88557: xor r9, rdi
    r9 = v3674;

    // 0x141e8855e: mov rcx, r9
    rcx = v3685;

    // 0x141e88565: mov r8, r9
    r8 = v3685;

    // 0x141e8856c: shr r8, cl
    r8 = v3700;

    // 0x141e8857c: mov r11, r12
    r11 = v2807;

    // 0x141e8857f: xor r11, r10
    r11 = v3721;

    // 0x141e88586: mov rcx, r11
    rcx = v3732;

    // 0x141e8858d: mov r9, r11
    r9 = v3732;

    // 0x141e885af: mov r11, r12
    r11 = v2807;

    // 0x141e885b2: xor r11, r10
    r11 = v3783;

    // 0x141e885b9: mov rcx, r11
    rcx = v3794;

    // 0x141e885c0: mov rbx, r11
    rbx = v3794;

    // 0x141e885ee: mov r14, rcx
    r14 = v3853;

    // 0x141e88602: mov r10, r12
    r10 = v2807;

    // 0x141e88605: xor r10, r9
    r10 = v3873;

    // 0x141e8860c: mov rcx, r10
    rcx = v3884;

    // 0x141e88613: mov r11, r10
    r11 = v3884;

    // 0x141e88653: mov r15, r13
    r15 = v3580;

    // 0x141e8865f: mov rcx, r10
    rcx = v3933;

    // 0x141e88672: mov r10, r12
    r10 = v2807;

    // 0x141e88679: xor r10, r9
    r10 = v4006;

    // 0x141e88680: mov rcx, r10
    rcx = v4028;

    // 0x141e88687: mov r11, r10
    r11 = v4028;

    // 0x141e886c0: mov r9, rax
    r9 = v2848;

    // 0x141e886c3: xor r9, r8
    r9 = v4104;

    // 0x141e886ca: mov rcx, r9
    rcx = v4115;

    // 0x141e886d1: mov r10, r9
    r10 = v4115;

    // 0x141e886f3: sub r10, rdi
    r10 = v4173;

    // 0x141e8870d: xor rax, r8
    rax = v4202;

    // 0x141e88714: mov rcx, rax
    rcx = v4211;

    // 0x141e8871b: mov rdx, rax
    rdx = v4211;

    // 0x141e8872f: imul r13, qword ptr [rbp - 0x40]
    r13 = v4194;

    // 0x141e88734: add r13, rdi
    r13 = v4258;

    // 0x141e8874f: mov rdi, r9
    rdi = v4287;

    // 0x141e88752: xor rdi, rsi
    rdi = v4294;

    // 0x141e88759: mov rcx, rdi
    rcx = v4305;

    // 0x141e88760: mov r10, rdi
    r10 = v4305;

    // 0x141e88788: mov rsi, r9
    rsi = v4287;

    // 0x141e8878b: xor rsi, rdx
    rsi = v4355;

    // 0x141e88792: mov rcx, rsi
    rcx = v4366;

    // 0x141e88799: mov r8, rsi
    r8 = v4366;

    // 0x141e887af: mov rax, qword ptr [rbp - 0x48]
    rax = v2809;

    // 0x141e887b3: mov rdx, r15
    rdx = v3975;

    // 0x141e887c0: lea rdi, [r12 + r13]
    rdi = v4262;

    // 0x141e887cf: mov rsi, rdi
    rsi = v4467;

    // 0x141e887fa: mov r11, r9
    r11 = v4287;

    // 0x141e887fd: xor r11, r10
    r11 = v4516;

    // 0x141e88804: mov rcx, r11
    rcx = v4527;

    // 0x141e8880b: mov r14, r11
    r14 = v4527;

    // 0x141e88844: mov r11, r9
    r11 = v4287;

    // 0x141e88847: xor r11, r10
    r11 = v4607;

    // 0x141e8884e: mov rcx, r11
    rcx = v4629;

    // 0x141e88855: mov r14, r11
    r14 = v4629;

    // 0x141e88885: mov rdx, rax
    rdx = v4704;

    // 0x141e88899: xor r9, r10
    r9 = v4724;

    // 0x141e888a0: mov rcx, r9
    rcx = v4733;

    // 0x141e888a7: mov rax, r9
    rax = v4733;

    // 0x141e888c2: mov r10, rax
    r10 = v4773;

    // 0x141e888c8: sub r10, r12
    r10 = v4793;

    // 0x141e888cb: sub r10, rsi
    r10 = v4801;

    // 0x141e888ce: mov r9, rsi
    r9 = v4477;

    // 0x141e888d5: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x141e888d9: mov rcx, rax
    rcx = v4830;

    // 0x141e88906: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2673;

    // 0x141e8890a: mov r12, rax
    r12 = v4881;

    // 0x141e8890d: xor r12, r15
    r12 = v4888;

    // 0x141e88914: mov rcx, r12
    rcx = v4901;

    // 0x141e8891b: mov r14, r12
    r14 = v4901;

    // 0x141e88943: mov r15, rax
    r15 = v4881;

    // 0x141e88946: xor r15, r10
    r15 = v4951;

    // 0x141e8894d: mov rcx, r15
    rcx = v4962;

    // 0x141e88954: mov r12, r15
    r12 = v4962;

    // 0x141e8898b: mov r15, rax
    r15 = v4881;

    // 0x141e8898e: xor r15, r10
    r15 = v5039;

    // 0x141e88995: mov rcx, r15
    rcx = v5050;

    // 0x141e8899c: mov r12, r15
    r12 = v5050;

    // 0x141e889b0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3975;

    // 0x141e889d9: mov r11, rax
    r11 = v4881;

    // 0x141e889dc: xor r11, r15
    r11 = v5134;

    // 0x141e889e3: mov rcx, r11
    rcx = v5145;

    // 0x141e889ea: mov r12, r11
    r12 = v5145;

    // 0x141e88a25: xor rax, r10
    rax = v5227;

    // 0x141e88a2c: mov rcx, rax
    rcx = v5236;

    // 0x141e88a33: mov r11, rax
    r11 = v5236;

    // 0x141e88a4e: mov rax, r11
    rax = v5276;

    // 0x141e88a54: sub rax, qword ptr [rbp - 0x20]
    rax = v5296;

    // 0x141e88a58: sub rax, r9
    rax = v5304;

    // 0x141e88a5b: sub rax, r8
    rax = v5312;

    // 0x141e88a5e: mov r9, qword ptr [rsi + 0x88]
    r9 = v2058;

    // 0x141e88a6f: mov r11, r9
    r11 = v5328;

    // 0x141e88a72: xor r11, r10
    r11 = t1;

    // 0x141e88a75: imul r11, r10
    r11 = t2;

    // 0x141e88a79: mov rcx, r11
    rcx = v5341;

    // 0x141e88a7c: shr rcx, 0x3c
    rcx = t3;

    // 0x141e88a80: mov r14, r11
    r14 = v5341;

    // 0x141e88a83: shr r14, 0x20
    r14 = t4;

    // 0x141e88a87: shr r14, cl
    r14 = t5;

    // 0x141e88a97: xor r14, r11
    r14 = t6;

    // 0x141e88a9a: imul r14, r10
    r14 = t7;

    // 0x141e88aa8: mov r10, r9
    r10 = v5328;

    // 0x141e88aab: xor r10, rax
    r10 = t8;

    // 0x141e88aae: imul r10, rax
    r10 = t9;

    // 0x141e88ab2: mov rcx, r10
    rcx = v5402;

    // 0x141e88ab5: shr rcx, 0x3c
    rcx = t10;

    // 0x141e88ab9: mov r11, r10
    r11 = v5402;

    // 0x141e88abc: shr r11, 0x20
    r11 = t11;

    // 0x141e88ac0: shr r11, cl
    r11 = t12;

    // 0x141e88ac3: xor r11, r10
    r11 = t13;

    // 0x141e88ac6: imul r11, rax
    r11 = t14;

    // 0x141e88aca: xor r14, r11
    r14 = t15;

    // 0x141e88ad7: mov r15, r9
    r15 = v5328;

    // 0x141e88ada: xor r15, rax
    r15 = t16;

    // 0x141e88add: imul r15, rax
    r15 = t17;

    // 0x141e88ae1: mov rcx, r15
    rcx = v5460;

    // 0x141e88ae4: shr rcx, 0x3c
    rcx = t18;

    // 0x141e88ae8: mov r10, r15
    r10 = v5460;

    // 0x141e88aeb: shr r10, 0x20
    r10 = t19;

    // 0x141e88aef: shr r10, cl
    r10 = t20;

    // 0x141e88afc: xor r12, r14
    r12 = t21;

    // 0x141e88aff: xor r10, r15
    r10 = t22;

    // 0x141e88b02: imul r10, rax
    r10 = t23;

    // 0x141e88b06: xor r10, r11
    r10 = t24;

    // 0x141e88b13: xor r9, rax
    r9 = t25;

    // 0x141e88b16: imul r9, rax
    r9 = t26;

    // 0x141e88b1a: mov rcx, r9
    rcx = v5525;

    // 0x141e88b1d: shr rcx, 0x3c
    rcx = t27;

    // 0x141e88b21: mov r14, r9
    r14 = v5525;

    // 0x141e88b24: shr r14, 0x20
    r14 = t28;

    // 0x141e88b28: shr r14, cl
    r14 = t29;

    // 0x141e88b35: xor rcx, r10
    rcx = t30;

    // 0x141e88b38: or rcx, r12
    rcx = t31;

    // 0x141e88b3b: xor r14, r9
    r14 = t32;

    // 0x141e88b3e: imul r14, rax
    r14 = t33;

    // 0x141e88b42: xor r14, r11
    r14 = t34;

    // 0x141e88b4f: xor rax, r14
    rax = t35;

    // 0x141e88b56: mov r12, rdx
    r12 = v5220;

    // 0x141e88b63: or rax, rcx
    rax = t36;

    // 0x141e88b66: setne r11b
    r11 = t37;

    // 0x141e88b6a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4834;

    // 0x141e88b90: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x141e88bc4: mov rax, r9
    rax = v5763;

    // 0x141e88bce: mov rcx, rax
    rcx = v5781;

    // 0x141e88bd5: mov r10, rax
    r10 = v5781;

    // 0x141e88bec: mov r15, r9
    r15 = v5763;

    // 0x141e88bf6: mov rcx, r15
    rcx = v5828;

    // 0x141e88bfd: mov rax, r15
    rax = v5828;

    // 0x141e88c04: shr rax, cl
    rax = v5843;

    // 0x141e88c31: mov r14, r9
    r14 = v5763;

    // 0x141e88c3b: mov rcx, r14
    rcx = v5909;

    // 0x141e88c42: mov r15, r14
    r15 = v5909;

    // 0x141e88c77: mov r14, r9
    r14 = v5763;

    // 0x141e88c81: mov rcx, r14
    rcx = v5993;

    // 0x141e88c88: mov r15, r14
    r15 = v5993;

    // 0x141e88cb6: mov r11, rcx
    r11 = v6061;

    // 0x141e88cca: mov rcx, r9
    rcx = v6079;

    // 0x141e88cd1: mov rdx, r9
    rdx = v6079;

    // 0x141e88ce9: mov r9, qword ptr [rbp - 0x28]
    r9 = v4477;

    // 0x141e88ced: sub rdi, r9
    rdi = v4467;

    // 0x141e88cf3: sub rdi, r8
    rdi = v6147;

    // 0x141e88cf6: sub rdi, r13
    rdi = v6155;

    // 0x141e88d06: mov r10, rsi
    r10 = v4890;

    // 0x141e88d09: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x141e88d10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4443;

    // 0x141e88d17: add rdx, r9
    rdx = v6198;

    // 0x141e88d1a: add rdx, r8
    rdx = v6206;

    // 0x141e88d1d: add rdx, r13
    rdx = v6214;

    // 0x141e88d2d: mov rdi, r11
    rdi = v6068;

    // 0x141e88d3b: add rcx, rax
    rcx = v6232;

    // 0x141e88d4c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2809;

    // 0x141e88d7a: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x141e88d88: mov r8, rsi
    r8 = v6289;

    // 0x141e88d8b: xor r8, r9
    r8 = t38;

    // 0x141e88d95: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x141e88d99: mov rbx, r10
    rbx = v6181;

    // 0x141e88d9c: mov rdx, r8
    rdx = v6331;

    // 0x141e88d9f: sub rdx, rcx
    rdx = t39;

    // 0x141e88da2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3230;

    // 0x141e88da6: imul rdx, r10
    rdx = v6355;

    // 0x141e88daa: xor rax, r9
    rax = t40;

    // 0x141e88dad: sub rax, rcx
    rax = t41;

    // 0x141e88db0: sub rax, rdx
    rax = t42;

    // 0x141e88db3: mov r11, qword ptr [rbp - 0x50]
    r11 = v3504;

    // 0x141e88dbb: add rax, rdx
    rax = v6365;

    // 0x141e88dbe: add rcx, rax
    rcx = t43;

    // 0x141e88dc1: neg rax
    rax = t44;

    // 0x141e88dc4: mov r9, qword ptr [rbp - 0x88]
    r9 = v4704;

    // 0x141e88dcb: mov r13, qword ptr [rbp - 0x78]
    r13 = v4425;

    // 0x141e88dcf: or r9, r13
    r9 = v6424;

    // 0x141e88dd2: mov rdx, rdi
    rdx = v6240;

    // 0x141e88dd5: or rdx, r12
    rdx = v5601;

    // 0x141e88dd8: mov rdi, rdx
    rdi = v6435;

    // 0x141e88ddb: mov r8, rdx
    r8 = v6435;

    // 0x141e88de5: or rdi, r9
    rdi = v6426;

    // 0x141e88df0: add rdi, rcx
    rdi = v6406;

    // 0x141e88dfa: mov rax, qword ptr [rbp - 0xe8]
    rax = v4084;

    // 0x141e88e12: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3173;

    // 0x141e88e1f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2975;

    // 0x141e88e2c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3482;

    // 0x141e88e3f: or rax, r9
    rax = v6426;

    // 0x141e88e42: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141e88e58: add rdx, rcx
    rdx = v6575;

    // 0x141e88e5b: mov rdi, qword ptr [rbx + 0x150]
    rdi = v2403;

    // 0x141e88e62: sub rdi, rcx
    rdi = t45;

    // 0x141e88e73: add r12, rdi
    r12 = v6597;

    // 0x141e88e7a: add r12, rdx
    r12 = v6587;

    // 0x141e88e87: mov rbx, qword ptr [rbp - 8]
    rbx = v2807;

    // 0x141e88e8b: mov rax, rbx
    rax = v6633;

    // 0x141e88e92: mov r8, qword ptr [rbp - 0x90]
    r8 = v4144;

    // 0x141e88eb3: add r8, rax
    r8 = v6637;

    // 0x141e88ec2: add rsi, rax
    rsi = v6289;

    // 0x141e88ec5: add rsi, r14
    rsi = v6684;

    // 0x141e88ec8: imul rsi, r10
    rsi = v6692;

    // 0x141e88ecc: add r8, rsi
    r8 = v6700;

    // 0x141e88ed6: add r9, r14
    r9 = v6712;

    // 0x141e88ed9: mov r10, r9
    r10 = v6724;

    // 0x141e88ee0: sub r14, r10
    r14 = v6712;

    // 0x141e88ee3: mov r15, r14
    r15 = v6738;

    // 0x141e88eea: add r10, r15
    r10 = v6748;

    // 0x141e88eed: add r8, r10
    r8 = v6704;

    // 0x141e88f3a: mov rdx, rsi
    rdx = v6890;

    // 0x141e88f41: or rax, rdx
    rax = v6900;

    // 0x141e88f6f: mov r11, qword ptr [rbp - 0x120]
    r11 = v3533;

    // 0x141e88f7e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2673;

    // 0x141e88f82: mov r11, qword ptr [rbx + 0x100]
    r11 = v2055;

    // 0x141e88f89: mov r13, qword ptr [rbx + 0x170]
    r13 = v2049;

    // 0x141e88f94: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3655;

    // 0x141e88f9b: mov r13, qword ptr [rbp - 0x128]
    r13 = v3971;

    // 0x141e88fbc: or rax, rcx
    rax = v7062;

    // 0x141e88fcd: add rax, qword ptr [rbp - 0x38]
    rax = v6669;

    // 0x141e88fd1: add rax, r14
    rax = v6738;

    // 0x141e88fd4: sub rax, r15
    rax = v7099;

    // 0x141e88fd7: sub r9, r10
    r9 = v6724;

    // 0x141e88fda: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4704;

    // 0x141e88fe5: add r8, rax
    r8 = v6760;

    // 0x141e88fe8: sub r9, rax
    r9 = v7115;

    // 0x141e88feb: mov r10, qword ptr [rbp - 0x70]
    r10 = v4834;

    // 0x141e88ffd: mov rdi, rax
    rdi = v7147;

    // 0x141e89000: xor rdi, rdx
    rdi = v7149;

    // 0x141e89007: mov rcx, rdi
    rcx = v7160;

    // 0x141e8900e: mov rsi, rdi
    rsi = v7160;

    // 0x141e89018: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6435;

    // 0x141e89023: add r9, r8
    r9 = v7129;

    // 0x141e89037: xor rax, rdx
    rax = v7214;

    // 0x141e8903e: mov rcx, rax
    rcx = v7223;

    // 0x141e89045: mov r14, rax
    r14 = v7223;

    // 0x141e89056: mov rax, rsi
    rax = v7210;

    // 0x141e89069: sub rcx, r11
    rcx = t46;

    // 0x141e89076: add r8, rcx
    r8 = t47;

    // 0x141e89081: add r8, r11
    r8 = v7017;

    // 0x141e89084: mov rax, r10
    rax = v7145;

    // 0x141e8908c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4859;

    // 0x141e890b4: mov rdi, rax
    rdi = v7377;

    // 0x141e890bb: or rdx, rdi
    rdx = v7387;

    // 0x141e890c2: mov rax, qword ptr [rbp - 0x18]
    rax = v2673;

    // 0x141e890c6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6257;

    // 0x141e890cd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6479;

    // 0x141e890d8: sbb rdi, rdi
    rdi = v7410;

    // 0x141e890df: mov r12, rax
    r12 = v7425;

    // 0x141e890f3: or rdx, rdi
    rdx = v7476;

    // 0x141e89100: mov r11, rdx
    r11 = v7490;

    // 0x141e8910a: mov rcx, r11
    rcx = v7508;

    // 0x141e89111: mov rdi, r11
    rdi = v7508;

    // 0x141e89134: mov rcx, rdx
    rcx = v7557;

    // 0x141e8913b: mov rax, rdx
    rax = v7557;

    // 0x141e89153: mov rcx, rdi
    rcx = v7593;

    // 0x141e89166: sub rdx, r8
    rdx = t48;

    // 0x141e89173: add rcx, rdx
    rcx = t49;

    // 0x141e89176: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6068;

    // 0x141e89181: add rcx, r8
    rcx = v7303;

    // 0x141e8918c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3062;

    // 0x141e89193: or rcx, qword ptr [rbp - 0x78]
    rcx = v4425;

    // 0x141e89197: or rcx, qword ptr [rbp - 0x98]
    rcx = v3173;

    // 0x141e8919e: or rcx, qword ptr [rbp - 0xa8]
    rcx = v2975;

    // 0x141e891a5: mov r15, qword ptr [rbp - 0x50]
    r15 = v3504;

    // 0x141e891a9: or rcx, r15
    rcx = v7692;

    // 0x141e891ac: or rcx, rbx
    rcx = v7123;

    // 0x141e891af: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6316;

    // 0x141e891b6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6331;

    // 0x141e891bd: sub rdx, r9
    rdx = t50;

    // 0x141e891c0: or rcx, r13
    rcx = v7189;

    // 0x141e891c7: mov r8, rcx
    r8 = v7720;

    // 0x141e891ca: add rdx, r9
    rdx = v7710;

    // 0x141e891e3: mov r9, qword ptr [rbp - 8]
    r9 = v7019;

    // 0x141e891e7: sub r9, rcx
    r9 = t51;

    // 0x141e891f4: add rdx, r9
    rdx = t52;

    // 0x141e89208: add r8, rdx
    r8 = v7787;

    // 0x141e8921d: mov r10, qword ptr [rbp - 0x20]
    r10 = v6183;

    // 0x141e89233: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3975;

    // 0x141e892e4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5276;

    // 0x141e892eb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6119;

    // 0x141e89303: mov r8, qword ptr [rbp - 0x138]
    r8 = v3620;

    // 0x141e8930a: mov rdx, r10
    rdx = v7816;

    // 0x141e89320: add rcx, rax
    rcx = v8172;

    // 0x141e89335: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4144;

    // 0x141e89358: add rdx, rcx
    rdx = v8213;

    // 0x141e8935b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8215;

    // 0x141e89374: sub rcx, rsi
    rcx = v8227;

    // 0x141e89377: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6426;

    // 0x141e8937f: sub rcx, rdi
    rcx = v8249;

    // 0x141e89382: mov r9, rdi
    r9 = v8259;

    // 0x141e89396: add rax, r8
    rax = v8150;

    // 0x141e8939c: add rax, rsi
    rax = v8295;

    // 0x141e8939f: add rax, r9
    rax = v8303;

    // 0x141e893a2: add rax, rdi
    rax = v8311;

    // 0x141e893bd: pop rbp
    rbp = v2057;

    // 0x14049f1f2: mov rsp, r12
    rsp = v7472;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7440;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6623;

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
    rax = v7195;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7650;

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
    rdi = v7733;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7795;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8427;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8371;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8371;

    // 0x1401b0898: imul rdx, rax
    rdx = t53;

    // 0x1401b089c: mov rbx, rdx
    rbx = v8501;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t54;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v8501;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t55;

    // 0x1401b08aa: shr rbx, cl
    rbx = t56;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t57;

    // 0x1401b08b0: imul rbx, rax
    rbx = t58;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t59;

    // 0x1401b08c1: imul rax, rbx
    rax = t60;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t61;

    // 0x1401b08d2: xor rcx, rax
    rcx = t62;

    // 0x1401b08df: imul rax, rbx
    rax = t63;

    // 0x1401b08ed: xor r8, rax
    r8 = t64;

    // 0x1401b08fa: imul rax, rbx
    rax = t65;

    // 0x1401b0905: sub r9, rax
    r9 = t66;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t67;
    *(uint8_t*)0x7fff001fee4e = t68;
    *(uint8_t*)0x7fff001fee4d = t69;
    *(uint8_t*)0x7fff001fee4c = t70;
    *(uint8_t*)0x7fff001fee4b = t71;
    *(uint8_t*)0x7fff001fee4a = t72;
    *(uint8_t*)0x7fff001fee49 = t73;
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
    *(uint8_t*)0x7fff001fee77 = t74;
    *(uint8_t*)0x7fff001fee76 = t75;
    *(uint8_t*)0x7fff001fee75 = t76;
    *(uint8_t*)0x7fff001fee74 = t77;
    *(uint8_t*)0x7fff001fee73 = t78;
    *(uint8_t*)0x7fff001fee72 = t79;
    *(uint8_t*)0x7fff001fee71 = t80;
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
    *(uint8_t*)0x7fff001fee97 = t81;
    *(uint8_t*)0x7fff001fee96 = t82;
    *(uint8_t*)0x7fff001fee95 = t83;
    *(uint8_t*)0x7fff001fee94 = t84;
    *(uint8_t*)0x7fff001fee93 = t85;
    *(uint8_t*)0x7fff001fee92 = t86;
    *(uint8_t*)0x7fff001fee91 = t87;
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
    *(uint8_t*)0x7fff001feecf = t88;
    *(uint8_t*)0x7fff001feece = t89;
    *(uint8_t*)0x7fff001feecd = t90;
    *(uint8_t*)0x7fff001feecc = t91;
    *(uint8_t*)0x7fff001feecb = t92;
    *(uint8_t*)0x7fff001feeca = t93;
    *(uint8_t*)0x7fff001feec9 = t94;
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
    *(uint8_t*)0x7fff001fee27 = t95;
    *(uint8_t*)0x7fff001fee26 = t96;
    *(uint8_t*)0x7fff001fee25 = t97;
    *(uint8_t*)0x7fff001fee24 = t98;
    *(uint8_t*)0x7fff001fee23 = t99;
    *(uint8_t*)0x7fff001fee22 = t100;
    *(uint8_t*)0x7fff001fee21 = t101;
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
    *(uint8_t*)0x7fff001fef2f = t102;
    *(uint8_t*)0x7fff001fef2e = t103;
    *(uint8_t*)0x7fff001fef2d = t104;
    *(uint8_t*)0x7fff001fef2c = t105;
    *(uint8_t*)0x7fff001fef2b = t106;
    *(uint8_t*)0x7fff001fef2a = t107;
    *(uint8_t*)0x7fff001fef29 = t108;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t109;
    *(uint8_t*)0x7fff001fef3e = t110;
    *(uint8_t*)0x7fff001fef3d = t111;
    *(uint8_t*)0x7fff001fef3c = t112;
    *(uint8_t*)0x7fff001fef3b = t113;
    *(uint8_t*)0x7fff001fef3a = t114;
    *(uint8_t*)0x7fff001fef39 = t115;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t116;
    *(uint8_t*)0x7fff001fef46 = t117;
    *(uint8_t*)0x7fff001fef45 = t118;
    *(uint8_t*)0x7fff001fef44 = t119;
    *(uint8_t*)0x7fff001fef43 = t120;
    *(uint8_t*)0x7fff001fef42 = t121;
    *(uint8_t*)0x7fff001fef41 = t122;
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
    *(uint8_t*)0x7fff001fef67 = t123;
    *(uint8_t*)0x7fff001fef66 = t124;
    *(uint8_t*)0x7fff001fef65 = t125;
    *(uint8_t*)0x7fff001fef64 = t126;
    *(uint8_t*)0x7fff001fef63 = t127;
    *(uint8_t*)0x7fff001fef62 = t128;
    *(uint8_t*)0x7fff001fef61 = t129;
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
    *(uint8_t*)0x7fff001fef97 = t130;
    *(uint8_t*)0x7fff001fef96 = t131;
    *(uint8_t*)0x7fff001fef95 = t132;
    *(uint8_t*)0x7fff001fef94 = t133;
    *(uint8_t*)0x7fff001fef93 = t134;
    *(uint8_t*)0x7fff001fef92 = t135;
    *(uint8_t*)0x7fff001fef91 = t136;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t137;
    *(uint8_t*)0x7fff001fef9e = t138;
    *(uint8_t*)0x7fff001fef9d = t139;
    *(uint8_t*)0x7fff001fef9c = t140;
    *(uint8_t*)0x7fff001fef9b = t141;
    *(uint8_t*)0x7fff001fef9a = t142;
    *(uint8_t*)0x7fff001fef99 = t143;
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
    *(uint8_t*)0x7fff001fefb7 = t144;
    *(uint8_t*)0x7fff001fefb6 = t145;
    *(uint8_t*)0x7fff001fefb5 = t146;
    *(uint8_t*)0x7fff001fefb4 = t147;
    *(uint8_t*)0x7fff001fefb3 = t148;
    *(uint8_t*)0x7fff001fefb2 = t149;
    *(uint8_t*)0x7fff001fefb1 = t150;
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

    // 0x14045c65d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414bbac2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414bbad3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e88249: push rbp
    *(uint8_t*)0x7fff001fee37 = t123;
    *(uint8_t*)0x7fff001fee36 = t124;
    *(uint8_t*)0x7fff001fee35 = t125;
    *(uint8_t*)0x7fff001fee34 = t126;
    *(uint8_t*)0x7fff001fee33 = t127;
    *(uint8_t*)0x7fff001fee32 = t128;
    *(uint8_t*)0x7fff001fee31 = t129;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e88257: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x141e88309: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2975;

    // 0x141e88352: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3062;

    // 0x141e8839f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e883a6: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3173;

    // 0x141e883df: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3230;

    // 0x141e88467: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3402;

    // 0x141e884aa: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x30;
    *(uint8_t*)0x7fff001fed26 = 0x82;
    *(uint8_t*)0x7fff001fed25 = 0xed;
    *(uint8_t*)0x7fff001fed24 = 0x6c;
    *(uint8_t*)0x7fff001fed23 = 0x2;
    *(uint8_t*)0x7fff001fed22 = 0x2e;
    *(uint8_t*)0x7fff001fed21 = 0xad;
    *(uint64_t*)0x7fff001fed20 = v3482;

    // 0x141e884c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3504;

    // 0x141e884cf: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x2;
    *(uint64_t*)0x7fff001fed10 = v3533;

    // 0x141e884e2: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x1c;
    *(uint8_t*)0x7fff001fedee = 0x8d;
    *(uint8_t*)0x7fff001feded = 0xf1;
    *(uint8_t*)0x7fff001fedec = 0x10;
    *(uint8_t*)0x7fff001fedeb = 0x1e;
    *(uint8_t*)0x7fff001fedea = 0x1a;
    *(uint8_t*)0x7fff001fede9 = 0xaa;
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x141e884e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5d9033b8f3ebc29c;

    // 0x141e88525: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3620;

    // 0x141e88543: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x1b;
    *(uint8_t*)0x7fff001fed01 = 0x8;
    *(uint64_t*)0x7fff001fed00 = v3655;

    // 0x141e885f1: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xf8;
    *(uint8_t*)0x7fff001fed46 = 0x44;
    *(uint8_t*)0x7fff001fed45 = 0xc9;
    *(uint8_t*)0x7fff001fed44 = 0xd8;
    *(uint8_t*)0x7fff001fed43 = 0xd9;
    *(uint8_t*)0x7fff001fed42 = 0xe6;
    *(uint8_t*)0x7fff001fed41 = 0x42;
    *(uint64_t*)0x7fff001fed40 = v3853;

    // 0x141e88634: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0xf2;
    *(uint8_t*)0x7fff001fed3e = 0xed;
    *(uint8_t*)0x7fff001fed3d = 0x25;
    *(uint8_t*)0x7fff001fed3c = 0xe9;
    *(uint8_t*)0x7fff001fed3b = 0x34;
    *(uint8_t*)0x7fff001fed3a = 0x87;
    *(uint8_t*)0x7fff001fed39 = 0xde;
    *(uint64_t*)0x7fff001fed38 = v3933;

    // 0x141e88656: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3971;

    // 0x141e88675: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x141e886ab: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x3a;
    *(uint8_t*)0x7fff001fed4e = 0x83;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x2;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0xe3;
    *(uint8_t*)0x7fff001fed49 = 0x6c;
    *(uint64_t*)0x7fff001fed48 = v4084;

    // 0x141e886de: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4144;

    // 0x141e887b6: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3975;

    // 0x141e887bc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4425;

    // 0x141e887c4: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4406;

    // 0x141e887c8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4443;

    // 0x141e887e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x881ece36d22943a4;

    // 0x141e887ed: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x141e8882d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc9a03ca0fcaf84a;

    // 0x141e88833: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141e88840: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4287;

    // 0x141e88873: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc44a0cb5f6bbd9be;

    // 0x141e8887e: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141e88888: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4704;

    // 0x141e888bb: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xe7;
    *(uint8_t*)0x7fff001fed1e = 0xbf;
    *(uint8_t*)0x7fff001fed1d = 0xa4;
    *(uint8_t*)0x7fff001fed1c = 0xf3;
    *(uint8_t*)0x7fff001fed1b = 0xa2;
    *(uint8_t*)0x7fff001fed1a = 0x99;
    *(uint8_t*)0x7fff001fed19 = 0xc7;
    *(uint64_t*)0x7fff001fed18 = v4773;

    // 0x141e888d1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4477;

    // 0x141e888e0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4834;

    // 0x141e888ec: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4859;

    // 0x141e88978: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1906643cf2afb507;

    // 0x141e8897e: mov dword ptr [rbp - 0x5c], edx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141e889c6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x134bf5a0d5310924;

    // 0x141e889cc: mov dword ptr [rbp - 0x58], edx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141e88a08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xaa55892696a372d;

    // 0x141e88a13: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141e88a47: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x39;
    *(uint8_t*)0x7fff001fed2e = 0x54;
    *(uint8_t*)0x7fff001fed2d = 0x6d;
    *(uint8_t*)0x7fff001fed2c = 0x1c;
    *(uint8_t*)0x7fff001fed2b = 0x1c;
    *(uint8_t*)0x7fff001fed2a = 0x3;
    *(uint8_t*)0x7fff001fed29 = 0x4e;
    *(uint64_t*)0x7fff001fed28 = v5276;

    // 0x141e88b59: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5220;

    // 0x141e88b97: cmp r10b, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88b9d: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88c21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x474f4aeee8e6519e;

    // 0x141e88c63: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66b47a527ae3329e;

    // 0x141e88ca6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6f9c2983e5ab56df;

    // 0x141e88ce5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x18;
    *(uint8_t*)0x7fff001fee06 = 0xeb;
    *(uint8_t*)0x7fff001fee05 = 0x40;
    *(uint8_t*)0x7fff001fee04 = 0x27;
    *(uint8_t*)0x7fff001fee03 = 0x9f;
    *(uint8_t*)0x7fff001fee02 = 0x36;
    *(uint8_t*)0x7fff001fee01 = 0xce;
    *(uint64_t*)0x7fff001fee00 = v6119;

    // 0x141e88d0c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x5f;
    *(uint8_t*)0x7fff001fee16 = 0x4;
    *(uint8_t*)0x7fff001fee15 = 0xea;
    *(uint8_t*)0x7fff001fee14 = 0x18;
    *(uint8_t*)0x7fff001fee13 = 0xf9;
    *(uint8_t*)0x7fff001fee12 = 0xad;
    *(uint8_t*)0x7fff001fee11 = 0xc2;
    *(uint64_t*)0x7fff001fee10 = v6183;

    // 0x141e88d30: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6068;

    // 0x141e88d3e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x94;
    *(uint8_t*)0x7fff001fee26 = 0x32;
    *(uint8_t*)0x7fff001fee25 = 0x3;
    *(uint8_t*)0x7fff001fee24 = 0x1d;
    *(uint8_t*)0x7fff001fee23 = 0x74;
    *(uint8_t*)0x7fff001fee22 = 0xde;
    *(uint8_t*)0x7fff001fee21 = 0x53;
    *(uint64_t*)0x7fff001fee20 = v6257;

    // 0x141e88d81: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t151;
    *(uint8_t*)0x7fff001fed5e = t152;
    *(uint8_t*)0x7fff001fed5d = t153;
    *(uint8_t*)0x7fff001fed5c = t154;
    *(uint8_t*)0x7fff001fed5b = t155;
    *(uint8_t*)0x7fff001fed5a = t156;
    *(uint8_t*)0x7fff001fed59 = t157;
    *(uint64_t*)0x7fff001fed58 = v6316;

    // 0x141e88d8e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t158;
    *(uint8_t*)0x7fff001fed56 = t159;
    *(uint8_t*)0x7fff001fed55 = t160;
    *(uint8_t*)0x7fff001fed54 = t161;
    *(uint8_t*)0x7fff001fed53 = t162;
    *(uint8_t*)0x7fff001fed52 = t163;
    *(uint8_t*)0x7fff001fed51 = t164;
    *(uint64_t*)0x7fff001fed50 = v6331;

    // 0x141e88dde: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6435;

    // 0x141e88de8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6426;

    // 0x141e88df3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t165;
    *(uint8_t*)0x7fff001fed6e = t166;
    *(uint8_t*)0x7fff001fed6d = t167;
    *(uint8_t*)0x7fff001fed6c = t168;
    *(uint8_t*)0x7fff001fed6b = t169;
    *(uint8_t*)0x7fff001fed6a = t170;
    *(uint8_t*)0x7fff001fed69 = t171;
    *(uint64_t*)0x7fff001fed68 = v6479;

    // 0x141e88ebe: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6669;

    // 0x141e88f1c: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88f24: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xf8100000;

    // 0x141e88f48: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88f51: test r11d, r11d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141e88f65: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141e88f90: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t172;
    *(uint8_t*)0x7fff001fee2e = t173;
    *(uint8_t*)0x7fff001fee2d = t174;
    *(uint8_t*)0x7fff001fee2c = t175;
    *(uint8_t*)0x7fff001fee2b = t176;
    *(uint8_t*)0x7fff001fee2a = t177;
    *(uint8_t*)0x7fff001fee29 = t178;
    *(uint64_t*)0x7fff001fee28 = v7019;

    // 0x141e88fa2: mov qword ptr [r13 + rsi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v7032;

    // 0x141e890a0: cmp eax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e890a6: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e890c0: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e890ca: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = 0x94;
    *(uint8_t*)0x7fff001fee46 = 0x32;
    *(uint8_t*)0x7fff001fee45 = 0x3;
    *(uint8_t*)0x7fff001fee44 = 0x1d;
    *(uint8_t*)0x7fff001fee43 = 0x74;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v7427;

    // 0x141e890d4: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
    *(uint64_t*)0x7fff001fee48 = v7440;

    // 0x141e890db: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
    *(uint64_t*)0x7fff001fee70 = v6623;

    // 0x141e8911b: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x46;
    *(uint8_t*)0x7fff001fef36 = 0xa3;
    *(uint8_t*)0x7fff001fef35 = 0x30;
    *(uint8_t*)0x7fff001fef34 = 0x73;
    *(uint8_t*)0x7fff001fef33 = 0x18;
    *(uint8_t*)0x7fff001fef32 = 0xb9;
    *(uint8_t*)0x7fff001fef31 = 0x4b;
    *(uint64_t*)0x7fff001fef30 = v7195;

    // 0x141e89184: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t193;
    *(uint8_t*)0x7fff001fef46 = t194;
    *(uint8_t*)0x7fff001fef45 = t195;
    *(uint8_t*)0x7fff001fef44 = t196;
    *(uint8_t*)0x7fff001fef43 = t197;
    *(uint8_t*)0x7fff001fef42 = t198;
    *(uint8_t*)0x7fff001fef41 = t199;
    *(uint64_t*)0x7fff001fef40 = v7650;

    // 0x141e891cd: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t200;
    *(uint8_t*)0x7fff001fef9e = t201;
    *(uint8_t*)0x7fff001fef9d = t202;
    *(uint8_t*)0x7fff001fef9c = t203;
    *(uint8_t*)0x7fff001fef9b = t204;
    *(uint8_t*)0x7fff001fef9a = t205;
    *(uint8_t*)0x7fff001fef99 = t206;
    *(uint64_t*)0x7fff001fef98 = v7733;

    // 0x141e8920b: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7795;

    // 0x141e89298: mov dword ptr [r12 + 0x198], esi
    *(uint8_t*)0x7fff001fefdb = 0xa3;
    *(uint8_t*)0x7fff001fefda = 0x5f;
    *(uint8_t*)0x7fff001fefd9 = 0x4b;
    *(uint32_t*)0x7fff001fefd8 = 0xa35f4b17;

    // 0x141e892dc: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0x78;
    *(uint8_t*)0x7fff001fefde = 0x86;
    *(uint8_t*)0x7fff001fefdd = 0xc2;
    *(uint8_t*)0x7fff001fefdc = 0x54;
    *(uint32_t*)0x7fff001fefdc = 0x7886c254;

    // 0x141e89323: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8180;

    // 0x14049f1f5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14049f1fa;

    // 0x14049f202: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x14049f206;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t207;
    *(uint8_t*)0x7fff001feff6 = t208;
    *(uint8_t*)0x7fff001feff5 = t209;
    *(uint8_t*)0x7fff001feff4 = t210;
    *(uint8_t*)0x7fff001feff3 = t211;
    *(uint8_t*)0x7fff001feff2 = t212;
    *(uint8_t*)0x7fff001feff1 = t213;
    *(uint64_t*)0x7fff001feff0 = v8391;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t214;
    *(uint8_t*)0x7fff001fefee = t215;
    *(uint8_t*)0x7fff001fefed = t216;
    *(uint8_t*)0x7fff001fefec = t217;
    *(uint8_t*)0x7fff001fefeb = t218;
    *(uint8_t*)0x7fff001fefea = t219;
    *(uint8_t*)0x7fff001fefe9 = t220;
    *(uint64_t*)0x7fff001fefe8 = v8423;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t221;
    *(uint8_t*)0x7fff001fefe6 = t222;
    *(uint8_t*)0x7fff001fefe5 = t223;
    *(uint8_t*)0x7fff001fefe4 = t224;
    *(uint8_t*)0x7fff001fefe3 = t225;
    *(uint8_t*)0x7fff001fefe2 = t226;
    *(uint8_t*)0x7fff001fefe1 = t227;
    *(uint64_t*)0x7fff001fefe0 = v8421;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x5ff53f037dd4f112: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t228;
    *(uint8_t*)0x2f7b05552837ea20 = t228;

    // 0x5ff53f037dd4f114: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t229;
    *(uint8_t*)0x2f7b05552837ea20 = t229;

    // 0x5ff53f037dd4f116: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t230;
    *(uint8_t*)0x2f7b05552837ea20 = t230;

    // 0x5ff53f037dd4f118: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t231;
    *(uint8_t*)0x2f7b05552837ea20 = t231;

    // 0x5ff53f037dd4f11a: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t232;
    *(uint8_t*)0x2f7b05552837ea20 = t232;

    // 0x5ff53f037dd4f11c: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t233;
    *(uint8_t*)0x2f7b05552837ea20 = t233;

    // 0x5ff53f037dd4f11e: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t234;
    *(uint8_t*)0x2f7b05552837ea20 = t234;

    // 0x5ff53f037dd4f120: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t235;
    *(uint8_t*)0x2f7b05552837ea20 = t235;

    // 0x5ff53f037dd4f122: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t236;
    *(uint8_t*)0x2f7b05552837ea20 = t236;

    // 0x5ff53f037dd4f124: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t237;
    *(uint8_t*)0x2f7b05552837ea20 = t237;

    // 0x5ff53f037dd4f126: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t238;
    *(uint8_t*)0x2f7b05552837ea20 = t238;

    // 0x5ff53f037dd4f128: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t239;
    *(uint8_t*)0x2f7b05552837ea20 = t239;

    // 0x5ff53f037dd4f12a: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t240;
    *(uint8_t*)0x2f7b05552837ea20 = t240;

    // 0x5ff53f037dd4f12c: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t241;
    *(uint8_t*)0x2f7b05552837ea20 = t241;

    // 0x5ff53f037dd4f12e: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t242;
    *(uint8_t*)0x2f7b05552837ea20 = t242;

    // 0x5ff53f037dd4f130: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t243;
    *(uint8_t*)0x2f7b05552837ea20 = t243;

    // 0x5ff53f037dd4f132: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t244;
    *(uint8_t*)0x2f7b05552837ea20 = t244;

    // 0x5ff53f037dd4f134: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t245;
    *(uint8_t*)0x2f7b05552837ea20 = t245;

    // 0x5ff53f037dd4f136: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t246;
    *(uint8_t*)0x2f7b05552837ea20 = t246;

    // 0x5ff53f037dd4f138: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t247;
    *(uint8_t*)0x2f7b05552837ea20 = t247;

    // 0x5ff53f037dd4f13a: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t248;
    *(uint8_t*)0x2f7b05552837ea20 = t248;

    // 0x5ff53f037dd4f13c: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t249;
    *(uint8_t*)0x2f7b05552837ea20 = t249;

    // 0x5ff53f037dd4f13e: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t250;
    *(uint8_t*)0x2f7b05552837ea20 = t250;

    // 0x5ff53f037dd4f140: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t251;
    *(uint8_t*)0x2f7b05552837ea20 = t251;

    // 0x5ff53f037dd4f142: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t252;
    *(uint8_t*)0x2f7b05552837ea20 = t252;

    // 0x5ff53f037dd4f144: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t253;
    *(uint8_t*)0x2f7b05552837ea20 = t253;

    // 0x5ff53f037dd4f146: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t254;
    *(uint8_t*)0x2f7b05552837ea20 = t254;

    // 0x5ff53f037dd4f148: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t255;
    *(uint8_t*)0x2f7b05552837ea20 = t255;

    // 0x5ff53f037dd4f14a: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t256;
    *(uint8_t*)0x2f7b05552837ea20 = t256;

    // 0x5ff53f037dd4f14c: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t257;
    *(uint8_t*)0x2f7b05552837ea20 = t257;

    // 0x5ff53f037dd4f14e: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t258;
    *(uint8_t*)0x2f7b05552837ea20 = t258;

    // 0x5ff53f037dd4f150: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t259;
    *(uint8_t*)0x2f7b05552837ea20 = t259;

    // 0x5ff53f037dd4f152: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t260;
    *(uint8_t*)0x2f7b05552837ea20 = t260;

    // 0x5ff53f037dd4f154: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t261;
    *(uint8_t*)0x2f7b05552837ea20 = t261;

    // 0x5ff53f037dd4f156: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t262;
    *(uint8_t*)0x2f7b05552837ea20 = t262;

    // 0x5ff53f037dd4f158: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t263;
    *(uint8_t*)0x2f7b05552837ea20 = t263;

    // 0x5ff53f037dd4f15a: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t264;
    *(uint8_t*)0x2f7b05552837ea20 = t264;

    // 0x5ff53f037dd4f15c: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t265;
    *(uint8_t*)0x2f7b05552837ea20 = t265;

    // 0x5ff53f037dd4f15e: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t266;
    *(uint8_t*)0x2f7b05552837ea20 = t266;

    // 0x5ff53f037dd4f160: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t267;
    *(uint8_t*)0x2f7b05552837ea20 = t267;

    // 0x5ff53f037dd4f162: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t268;
    *(uint8_t*)0x2f7b05552837ea20 = t268;

    // 0x5ff53f037dd4f164: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t269;
    *(uint8_t*)0x2f7b05552837ea20 = t269;

    // 0x5ff53f037dd4f166: add byte ptr [rax], al
    *(uint8_t*)0x2f7b05552837ea20 = t270;
    *(uint8_t*)0x2f7b05552837ea20 = t270;
```
