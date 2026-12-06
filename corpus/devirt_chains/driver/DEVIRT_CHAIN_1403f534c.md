# Devirtualized pseudocode — chain driver_1403f534c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f534c` |
| seed | `0x95d5375df2ffb05d` |
| insns_emulated | `3540` |
| expected_insns | `905` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259e2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 6318 |
| stmts after lifting | 2201 |
| constant-only writes before fold | 1554 |
| constant-only writes after fold  | 1554 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 834 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259e4
```

## CSE common sub-expressions

```
    t1 = (v3355 + v2057)
    t2 = (v4925 - v5459)
    t3 = (v5477 - v5459)
    t4 = (v5500 + v5492)
    t5 = (v5648 & v5646)
    t6 = (v5636 & v5646)
    t7 = (v5664 >> 0x25)
    t8 = zext<?>(v5682)
    t9 = zext<?>(v5698)
   t10 = zext<?>(v5722)
   t11 = (v5723 << 0x25)
   t12 = (v5745 - v5738)
   t13 = (v5623 - v5767)
   t14 = (v6161 + v3362)
   t15 = zext<?>(v6253)
   t16 = zext<?>(v6264)
   t17 = (v6163 >> 0x20)
   t18 = zext<?>(v6799)
   t19 = zext<?>(v6808)
   t20 = (v7520 * v7518)
   t21 = (v7526 >> 0x20)
   t22 = (v7535 >> 0x3c)
   t23 = (v7528 >> (zext<64>(extract<7:0>(v7537)) & 0x3f))
   t24 = (v7544 ^ v7522)
   t25 = (v7553 * v7518)
   t26 = (v7560 ^ v7514)
   t27 = (v7585 * v7564)
   t28 = -(v7587)
   t29 = (v7603 * v7564)
   t30 = (v7609 ^ v7514)
   t31 = (v7611 ^ v7605)
   t32 = (v7625 * v7564)
   t33 = (v7631 - v7627)
   t34 = extract<63:56>(v2048)
   t35 = extract<55:48>(v2048)
   t36 = extract<47:40>(v2048)
   t37 = extract<39:32>(v2048)
   t38 = extract<31:24>(v2048)
   t39 = extract<23:16>(v2048)
   t40 = extract<15:8>(v2048)
   t41 = extract<63:56>(v2050)
   t42 = extract<55:48>(v2050)
   t43 = extract<47:40>(v2050)
   t44 = extract<39:32>(v2050)
   t45 = extract<31:24>(v2050)
   t46 = extract<23:16>(v2050)
   t47 = extract<15:8>(v2050)
   t48 = extract<63:56>(v2054)
   t49 = extract<55:48>(v2054)
   t50 = extract<47:40>(v2054)
   t51 = extract<39:32>(v2054)
   t52 = extract<31:24>(v2054)
   t53 = extract<23:16>(v2054)
   t54 = extract<15:8>(v2054)
   t55 = extract<63:56>(v2058)
   t56 = extract<55:48>(v2058)
   t57 = extract<47:40>(v2058)
   t58 = extract<39:32>(v2058)
   t59 = extract<31:24>(v2058)
   t60 = extract<23:16>(v2058)
   t61 = extract<15:8>(v2058)
   t62 = extract<63:56>(v2056)
   t63 = extract<55:48>(v2056)
   t64 = extract<47:40>(v2056)
   t65 = extract<39:32>(v2056)
   t66 = extract<31:24>(v2056)
   t67 = extract<23:16>(v2056)
   t68 = extract<15:8>(v2056)
   t69 = extract<63:56>(v2051)
   t70 = extract<55:48>(v2051)
   t71 = extract<47:40>(v2051)
   t72 = extract<39:32>(v2051)
   t73 = extract<31:24>(v2051)
   t74 = extract<23:16>(v2051)
   t75 = extract<15:8>(v2051)
   t76 = extract<63:56>(v2053)
   t77 = extract<55:48>(v2053)
   t78 = extract<47:40>(v2053)
   t79 = extract<39:32>(v2053)
   t80 = extract<31:24>(v2053)
   t81 = extract<23:16>(v2053)
   t82 = extract<15:8>(v2053)
   t83 = extract<63:56>(v2055)
   t84 = extract<55:48>(v2055)
   t85 = extract<47:40>(v2055)
   t86 = extract<39:32>(v2055)
   t87 = extract<31:24>(v2055)
   t88 = extract<23:16>(v2055)
   t89 = extract<15:8>(v2055)
   t90 = extract<63:56>(v2057)
   t91 = extract<55:48>(v2057)
   t92 = extract<47:40>(v2057)
   t93 = extract<39:32>(v2057)
   t94 = extract<31:24>(v2057)
   t95 = extract<23:16>(v2057)
   t96 = extract<15:8>(v2057)
   t97 = extract<63:56>(v2403)
   t98 = extract<55:48>(v2403)
   t99 = extract<47:40>(v2403)
  t100 = extract<39:32>(v2403)
  t101 = extract<31:24>(v2403)
  t102 = extract<23:16>(v2403)
  t103 = extract<15:8>(v2403)
  t104 = extract<63:56>(v2059)
  t105 = extract<55:48>(v2059)
  t106 = extract<47:40>(v2059)
  t107 = extract<39:32>(v2059)
  t108 = extract<31:24>(v2059)
  t109 = extract<23:16>(v2059)
  t110 = extract<15:8>(v2059)
  t111 = extract<63:56>(v2049)
  t112 = extract<55:48>(v2049)
  t113 = extract<47:40>(v2049)
  t114 = extract<39:32>(v2049)
  t115 = extract<31:24>(v2049)
  t116 = extract<23:16>(v2049)
  t117 = extract<15:8>(v2049)
  t118 = extract<63:56>(v3362)
  t119 = extract<55:48>(v3362)
  t120 = extract<47:40>(v3362)
  t121 = extract<39:32>(v3362)
  t122 = extract<31:24>(v3362)
  t123 = extract<23:16>(v3362)
  t124 = extract<15:8>(v3362)
  t125 = extract<63:56>(v4929)
  t126 = extract<55:48>(v4929)
  t127 = extract<47:40>(v4929)
  t128 = extract<39:32>(v4929)
  t129 = extract<31:24>(v4929)
  t130 = extract<23:16>(v4929)
  t131 = extract<15:8>(v4929)
  t132 = extract<63:56>(v4942)
  t133 = extract<55:48>(v4942)
  t134 = extract<47:40>(v4942)
  t135 = extract<39:32>(v4942)
  t136 = extract<31:24>(v4942)
  t137 = extract<23:16>(v4942)
  t138 = extract<15:8>(v4942)
  t139 = extract<63:56>(v4955)
  t140 = extract<55:48>(v4955)
  t141 = extract<47:40>(v4955)
  t142 = extract<39:32>(v4955)
  t143 = extract<31:24>(v4955)
  t144 = extract<23:16>(v4955)
  t145 = extract<15:8>(v4955)
  t146 = extract<63:56>(v4968)
  t147 = extract<55:48>(v4968)
  t148 = extract<47:40>(v4968)
  t149 = extract<39:32>(v4968)
  t150 = extract<31:24>(v4968)
  t151 = extract<23:16>(v4968)
  t152 = extract<15:8>(v4968)
  t153 = extract<63:56>(v5567)
  t154 = extract<55:48>(v5567)
  t155 = extract<47:40>(v5567)
  t156 = extract<39:32>(v5567)
  t157 = extract<31:24>(v5567)
  t158 = extract<23:16>(v5567)
  t159 = extract<15:8>(v5567)
  t160 = extract<31:0>(v5666)
  t161 = (v5657 - v5650)
  t162 = (extract<31:0>(v5666) + zext<?>(v5692))
  t163 = (v5698 - (v5682 + zext<?>(v5716)))
  t164 = extract<63:56>(v5759)
  t165 = extract<55:48>(v5759)
  t166 = extract<47:40>(v5759)
  t167 = extract<39:32>(v5759)
  t168 = extract<31:24>(v5759)
  t169 = extract<23:16>(v5759)
  t170 = extract<15:8>(v5759)
  t171 = extract<63:56>(v6042)
  t172 = extract<55:48>(v6042)
  t173 = extract<47:40>(v6042)
  t174 = extract<39:32>(v6042)
  t175 = extract<31:24>(v6042)
  t176 = extract<23:16>(v6042)
  t177 = extract<15:8>(v6042)
  t178 = extract<31:0>(v6163)
  t179 = (v6253 + 0xc369f9)
  t180 = extract<31:0>(v6784)
  t181 = (v6799 + 0x35a4e68d)
  t182 = extract<63:56>(v7400)
  t183 = extract<55:48>(v7400)
  t184 = extract<47:40>(v7400)
  t185 = extract<31:24>(v7400)
  t186 = extract<23:16>(v7400)
  t187 = extract<15:8>(v7400)
  t188 = extract<63:56>(v7432)
  t189 = extract<55:48>(v7432)
  t190 = extract<47:40>(v7432)
  t191 = extract<31:24>(v7432)
  t192 = extract<23:16>(v7432)
  t193 = extract<15:8>(v7432)
  t194 = extract<63:56>(v7430)
  t195 = extract<55:48>(v7430)
  t196 = extract<47:40>(v7430)
  t197 = extract<31:24>(v7430)
  t198 = extract<23:16>(v7430)
  t199 = extract<15:8>(v7430)
  t200 = extract<7:0>(v7578)
  t201 = (0x2 * extract<7:0>(v7578))
  t202 = (0x3 * extract<7:0>(v7578))
  t203 = (0x4 * extract<7:0>(v7578))
  t204 = (0x5 * extract<7:0>(v7578))
  t205 = (0x6 * extract<7:0>(v7578))
  t206 = (0x7 * extract<7:0>(v7578))
  t207 = (0x8 * extract<7:0>(v7578))
  t208 = (0x9 * extract<7:0>(v7578))
  t209 = (0xa * extract<7:0>(v7578))
  t210 = (0xb * extract<7:0>(v7578))
  t211 = (0xc * extract<7:0>(v7578))
  t212 = (0xd * extract<7:0>(v7578))
  t213 = (0xe * extract<7:0>(v7578))
  t214 = (0xf * extract<7:0>(v7578))
  t215 = (0x10 * extract<7:0>(v7578))
  t216 = (0x11 * extract<7:0>(v7578))
  t217 = (0x12 * extract<7:0>(v7578))
  t218 = (0x13 * extract<7:0>(v7578))
  t219 = (0x14 * extract<7:0>(v7578))
  t220 = (0x15 * extract<7:0>(v7578))
  t221 = (0x16 * extract<7:0>(v7578))
  t222 = (0x17 * extract<7:0>(v7578))
  t223 = (0x18 * extract<7:0>(v7578))
  t224 = (0x19 * extract<7:0>(v7578))
  t225 = (0x1a * extract<7:0>(v7578))
  t226 = (0x1b * extract<7:0>(v7578))
  t227 = (0x1c * extract<7:0>(v7578))
  t228 = (0x1d * extract<7:0>(v7578))
  t229 = (0x1e * extract<7:0>(v7578))
  t230 = (0x1f * extract<7:0>(v7578))
  t231 = (0x20 * extract<7:0>(v7578))
  t232 = (0x21 * extract<7:0>(v7578))
  t233 = (0x22 * extract<7:0>(v7578))
  t234 = (0x23 * extract<7:0>(v7578))
  t235 = (0x24 * extract<7:0>(v7578))
  t236 = (0x25 * extract<7:0>(v7578))
  t237 = (0x26 * extract<7:0>(v7578))
  t238 = (0x27 * extract<7:0>(v7578))
  t239 = (0x28 * extract<7:0>(v7578))
  t240 = (0x29 * extract<7:0>(v7578))
  t241 = (0x2a * extract<7:0>(v7578))
  t242 = (0x2b * extract<7:0>(v7578))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b4322e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a161d5: mov rbp, rsp
    rbp = v2803;

    // 0x141a161df: mov r13, r12
    r13 = v2673;

    // 0x141a161e2: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141a161f1: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141a161f9: mov r15, qword ptr [r12 + 0x1ac]
    r15 = v2764;

    // 0x141a16220: mov r9, rdx
    r9 = v2870;

    // 0x141a16223: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141a16232: mov rcx, rax
    rcx = v2876;

    // 0x141a16238: mov rdx, rcx
    rdx = v2880;

    // 0x141a16252: add r11, rsi
    r11 = v2912;

    // 0x141a16284: add rsi, rdx
    rsi = v2981;

    // 0x141a162af: mov r11, r9
    r11 = v2872;

    // 0x141a162b2: add rdx, rcx
    rdx = v3017;

    // 0x141a162e4: mov rsi, rbx
    rsi = v2874;

    // 0x141a162e7: xor rsi, rax
    rsi = v3106;

    // 0x141a162ee: mov rcx, rsi
    rcx = v3117;

    // 0x141a162f5: mov r9, rsi
    r9 = v3117;

    // 0x141a16309: mov r8, rbx
    r8 = v2874;

    // 0x141a1630c: xor r8, rdi
    r8 = v3146;

    // 0x141a16313: mov rcx, r8
    rcx = v3157;

    // 0x141a1631a: mov rdx, r8
    rdx = v3157;

    // 0x141a1633c: mov rdi, rbx
    rdi = v2874;

    // 0x141a1633f: xor rdi, rsi
    rdi = v3208;

    // 0x141a16346: mov rcx, rdi
    rcx = v3219;

    // 0x141a1634d: mov rax, rdi
    rax = v3219;

    // 0x141a1636b: mov rdi, rbx
    rdi = v2874;

    // 0x141a16375: xor rdi, rsi
    rdi = v3266;

    // 0x141a1637c: mov rcx, rdi
    rcx = v3288;

    // 0x141a16383: mov r8, rdi
    r8 = v3288;

    // 0x141a163be: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x141a163f1: mov r8, rbx
    r8 = v2874;

    // 0x141a163f4: xor r8, rsi
    r8 = v3425;

    // 0x141a163fb: mov rcx, r8
    rcx = v3436;

    // 0x141a16402: mov r9, r8
    r9 = v3436;

    // 0x141a16428: mov r10, rdx
    r10 = v3500;

    // 0x141a1642b: mov rcx, qword ptr [r12 + 0x19c]
    rcx = v2736;

    // 0x141a16437: mov rdx, qword ptr [r12 + 0x1a4]
    rdx = v2749;

    // 0x141a1643f: mov rsi, rdx
    rsi = v3517;

    // 0x141a16451: mov r9, rsi
    r9 = v3521;

    // 0x141a16454: mov r12, rsi
    r12 = v3521;

    // 0x141a1645e: mov rcx, r9
    rcx = v3541;

    // 0x141a16465: mov rsi, r9
    rsi = v3541;

    // 0x141a1648a: mov r8, r12
    r8 = v3532;

    // 0x141a16494: mov rcx, r8
    rcx = v3610;

    // 0x141a1649b: mov r9, r8
    r9 = v3610;

    // 0x141a164c8: sub rdi, rax
    rdi = v3685;

    // 0x141a164f1: mov r9, r12
    r9 = v3532;

    // 0x141a164fb: mov rcx, r9
    rcx = v3743;

    // 0x141a16502: mov r10, r9
    r10 = v3743;

    // 0x141a1653e: mov r9, r12
    r9 = v3532;

    // 0x141a16548: mov rcx, r9
    rcx = v3836;

    // 0x141a1654f: mov r10, r9
    r10 = v3836;

    // 0x141a16581: mov r11, r8
    r11 = v3906;

    // 0x141a1658e: mov r9, r12
    r9 = v3532;

    // 0x141a16598: mov rcx, r9
    rcx = v3926;

    // 0x141a1659f: mov r10, r9
    r10 = v3926;

    // 0x141a165c1: add rdi, rax
    rdi = v3650;

    // 0x141a165c4: mov rax, r10
    rax = v3984;

    // 0x141a165c7: sub rax, rdi
    rax = v4010;

    // 0x141a165db: mov rsi, rcx
    rsi = v4030;

    // 0x141a165f2: add rsi, rdi
    rsi = v4002;

    // 0x141a165f5: mov r11, rsi
    r11 = v4057;

    // 0x141a16602: mov rdi, rdx
    rdi = v3517;

    // 0x141a1660c: mov rcx, rdi
    rcx = v4078;

    // 0x141a16613: mov rax, rdi
    rax = v4078;

    // 0x141a16627: mov r9, rdx
    r9 = v3517;

    // 0x141a16631: mov rcx, r9
    rcx = v4118;

    // 0x141a16638: mov r10, r9
    r10 = v4118;

    // 0x141a16665: sub r14, r11
    r14 = v4185;

    // 0x141a1669c: mov rdi, rdx
    rdi = v3517;

    // 0x141a166a6: mov rcx, rdi
    rcx = v4258;

    // 0x141a166ad: mov r8, rdi
    r8 = v4258;

    // 0x141a166eb: mov r8, rdx
    r8 = v3517;

    // 0x141a166f5: mov rcx, r8
    rcx = v4353;

    // 0x141a166fc: mov r9, r8
    r9 = v4353;

    // 0x141a16730: mov r8, rcx
    r8 = v4423;

    // 0x141a16744: mov rcx, rdx
    rcx = v4441;

    // 0x141a1674b: mov r9, rdx
    r9 = v4441;

    // 0x141a16770: mov rax, r9
    rax = v4499;

    // 0x141a1677a: sub rax, r11
    rax = v4517;

    // 0x141a16784: sub rax, r14
    rax = v4530;

    // 0x141a16798: mov r10, rcx
    r10 = v4567;

    // 0x141a167c4: mov rax, r12
    rax = v3532;

    // 0x141a167ce: mov rcx, rax
    rcx = v4627;

    // 0x141a167d5: mov rdx, rax
    rdx = v4627;

    // 0x141a167ec: mov r8, r12
    r8 = v3532;

    // 0x141a167f6: mov rcx, r8
    rcx = v4674;

    // 0x141a167fd: mov rax, r8
    rax = v4674;

    // 0x141a16825: add rsi, r11
    rsi = v4065;

    // 0x141a16832: sub r10, rsi
    r10 = v4746;

    // 0x141a1686c: mov rdi, r12
    rdi = v3532;

    // 0x141a16876: mov rcx, rdi
    rcx = v4828;

    // 0x141a1687d: mov r9, rdi
    r9 = v4828;

    // 0x141a168ab: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141a168b3: mov rdi, qword ptr [r13 + 8]
    rdi = v2048;

    // 0x141a168b7: mov rdx, qword ptr [r13 + 0x30]
    rdx = v2050;

    // 0x141a168bb: mov r9, qword ptr [r13 + 0x50]
    r9 = v2054;

    // 0x141a168bf: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x141a168cd: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x141a168db: mov rcx, qword ptr [r13 + 0x158]
    rcx = v2059;

    // 0x141a168e9: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x141a1690f: mov r11, qword ptr [rbp - 0x40]
    r11 = v2920;

    // 0x141a16925: mov r11, qword ptr [rbp - 0x60]
    r11 = v2989;

    // 0x141a16946: mov r11, r12
    r11 = v3532;

    // 0x141a16950: mov rcx, r11
    rcx = v5048;

    // 0x141a16957: mov r15, r11
    r15 = v5048;

    // 0x141a1695e: shr r15, cl
    r15 = v5063;

    // 0x141a1696b: mov r13, qword ptr [rbp - 0x68]
    r13 = v3049;

    // 0x141a1696f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3087;

    // 0x141a169a9: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3532;

    // 0x141a169b7: mov rcx, r12
    rcx = v5151;

    // 0x141a169be: mov r15, r12
    r15 = v5151;

    // 0x141a169d0: mov r11, rcx
    r11 = v5189;

    // 0x141a169e1: mov rax, r15
    rax = v5209;

    // 0x141a169e4: sub rax, qword ptr [rbp - 0xe0]
    rax = v5227;

    // 0x141a169eb: sub rax, qword ptr [rbp - 0xe8]
    rax = v5229;

    // 0x141a169f2: sub rax, qword ptr [rbp - 0xf0]
    rax = v5237;

    // 0x141a169f9: sub rax, r10
    rax = v5245;

    // 0x141a16a09: add rsi, qword ptr [rbp - 0x48]
    rsi = v4910;

    // 0x141a16a0d: add rsi, r10
    rsi = v5271;

    // 0x141a16a1d: mov r14, qword ptr [rbp - 0x38]
    r14 = v2842;

    // 0x141a16a2a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4998;

    // 0x141a16a31: mov rbx, r11
    rbx = v5196;

    // 0x141a16a38: add rax, r8
    rax = v5289;

    // 0x141a16a3f: sub rdi, rsi
    rdi = v4923;

    // 0x141a16a42: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4195;

    // 0x141a16a49: or rcx, qword ptr [rbp - 0xa8]
    rcx = v4756;

    // 0x141a16a50: mov r15, rcx
    r15 = v5360;

    // 0x141a16a53: mov r12, qword ptr [rbp - 0x30]
    r12 = v3667;

    // 0x141a16a57: or r15, r12
    r15 = v5369;

    // 0x141a16a5a: mov r8, qword ptr [rbp - 0x98]
    r8 = v3570;

    // 0x141a16a61: or r15, r8
    r15 = v5378;

    // 0x141a16a64: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4470;

    // 0x141a16a6b: or r15, r10
    r15 = v5387;

    // 0x141a16a6e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3955;

    // 0x141a16a72: or r15, r11
    r15 = v5396;

    // 0x141a16a75: or r15, rbx
    r15 = v5325;

    // 0x141a16a80: add rdi, rsi
    rdi = v5318;

    // 0x141a16a83: mov r13, qword ptr [rbp - 0x90]
    r13 = v2825;

    // 0x141a16a92: mov rax, qword ptr [rbp - 0xf8]
    rax = v4955;

    // 0x141a16a99: sub rdx, rax
    rdx = t2;

    // 0x141a16a9c: mov rsi, r8
    rsi = v5378;

    // 0x141a16ab0: sub rdi, rax
    rdi = t3;

    // 0x141a16ab3: sub rdi, rsi
    rdi = v5484;

    // 0x141a16ac0: add r8, rdi
    r8 = t4;

    // 0x141a16ac3: lea rdi, [rsi + rax]
    rdi = v5459;

    // 0x141a16ac7: sub rdx, rsi
    rdx = v5461;

    // 0x141a16ace: add rdi, r8
    rdi = v5510;

    // 0x141a16ad1: sub rdx, r8
    rdx = v5512;

    // 0x141a16ad4: or rcx, r10
    rcx = v5387;

    // 0x141a16ad7: mov r14, r10
    r14 = v5387;

    // 0x141a16ada: or rcx, r11
    rcx = v5396;

    // 0x141a16add: or rcx, rbx
    rcx = v5325;

    // 0x141a16ae4: add rdx, rdi
    rdx = v5524;

    // 0x141a16aeb: mov r11, qword ptr [rbp - 0x118]
    r11 = v2874;

    // 0x141a16af2: sub r9, r11
    r9 = v4927;

    // 0x141a16af9: add r9, r11
    r9 = v5586;

    // 0x141a16b00: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4998;

    // 0x141a16b04: mov rcx, rsi
    rcx = v5619;

    // 0x141a16b07: mov r10, qword ptr [rbp - 0x100]
    r10 = v4942;

    // 0x141a16b0e: or rcx, r10
    rcx = v5623;

    // 0x141a16b11: lea rdx, [rsi + r10]
    rdx = v5623;

    // 0x141a16b15: mov r9, rsi
    r9 = v5619;

    // 0x141a16b18: mov rsi, rdx
    rsi = v5632;

    // 0x141a16b28: mov rdi, r10
    rdi = v5623;

    // 0x141a16b2b: and rdi, rcx
    rdi = t5;

    // 0x141a16b2e: and rsi, rcx
    rsi = t6;

    // 0x141a16b31: mov r8, r10
    r8 = v5623;

    // 0x141a16b34: shr r8, 0x25
    r8 = t7;

    // 0x141a16b3f: or ebx, r8d
    rbx = t8;

    // 0x141a16b45: adc r9d, r8d
    r9 = t9;

    // 0x141a16b4e: sbb r9d, ebx
    r9 = t10;

    // 0x141a16b51: shl r9, 0x25
    r9 = t11;

    // 0x141a16b55: or r9, rdx
    r9 = v5731;

    // 0x141a16b58: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4929;

    // 0x141a16b5f: sub rcx, r9
    rcx = t12;

    // 0x141a16b66: add rcx, r9
    rcx = v5738;

    // 0x141a16b69: mov rbx, r9
    rbx = v5738;

    // 0x141a16b73: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3504;

    // 0x141a16b77: mov rsi, rdx
    rsi = v5780;

    // 0x141a16b7e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v4981;

    // 0x141a16b9a: mov r9, rdx
    r9 = v5806;

    // 0x141a16bb9: add rax, rcx
    rax = v5818;

    // 0x141a16bc5: sub rsi, r11
    rsi = v5802;

    // 0x141a16bc8: sub rcx, rax
    rcx = v5814;

    // 0x141a16bd9: add rax, rcx
    rax = v5870;

    // 0x141a16bdc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3955;

    // 0x141a16bf0: sub rdi, rdx
    rdi = v5791;

    // 0x141a16bfb: add rcx, rdi
    rcx = v5911;

    // 0x141a16c01: mov r8, rcx
    r8 = v5923;

    // 0x141a16c04: sub r8, r11
    r8 = v5931;

    // 0x141a16c07: add r8, r9
    r8 = v5810;

    // 0x141a16c0e: sub rcx, r8
    rcx = v5923;

    // 0x141a16c11: mov r9, rcx
    r9 = v5953;

    // 0x141a16c14: add rcx, rsi
    rcx = v5843;

    // 0x141a16c17: add rdi, rdx
    rdi = v5901;

    // 0x141a16c1a: add rdi, r8
    rdi = v5949;

    // 0x141a16c25: sub rcx, r9
    rcx = v5963;

    // 0x141a16c28: add rdi, r9
    rdi = v5987;

    // 0x141a16c30: add rdi, rcx
    rdi = v6007;

    // 0x141a16c3a: sub r10, rbx
    r10 = t13;

    // 0x141a16c41: add r10, rbx
    r10 = v5767;

    // 0x141a16c4b: mov rax, qword ptr [rbp - 0x120]
    rax = v4968;

    // 0x141a16c52: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5015;

    // 0x141a16c56: sub rax, rdx
    rax = v6061;

    // 0x141a16c5d: add rax, rdx
    rax = v6063;

    // 0x141a16c82: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2842;

    // 0x141a16c92: mov rax, qword ptr [rbp - 0x70]
    rax = v3047;

    // 0x141a16cac: add r13, qword ptr [rbp - 0x78]
    r13 = t14;

    // 0x141a16cee: mov edx, r13d
    rdx = t15;

    // 0x141a16cf1: sub edx, ebx
    rdx = t15;

    // 0x141a16cf3: add edx, esi
    rdx = t16;

    // 0x141a16d30: mov r14, qword ptr [rbp - 0x48]
    r14 = v4910;

    // 0x141a16d34: mov rax, qword ptr [rbp - 0xb0]
    rax = v2840;

    // 0x141a16e45: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2825;

    // 0x141a16e77: shr r13, 0x20
    r13 = t17;

    // 0x141a16e7e: sub r13d, r15d
    r13 = t18;

    // 0x141a16e81: add r13d, eax
    r13 = t19;

    // 0x141a16efc: mov r15, qword ptr [rbp - 0x90]
    r15 = v2825;

    // 0x141a16f52: mov rax, qword ptr [rbp - 0x78]
    rax = v6489;

    // 0x141a16f5f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6599;

    // 0x141a16f81: mov rax, qword ptr [rbp - 0x48]
    rax = v6443;

    // 0x141a16fa2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5882;

    // 0x141a16fa6: mov r10, qword ptr [rbp - 0x58]
    r10 = v5851;

    // 0x141a16faa: sub r10, rdi
    r10 = v7196;

    // 0x141a16fb7: add rcx, r10
    rcx = v7206;

    // 0x141a16fc2: sub r10, rcx
    r10 = v7198;

    // 0x141a16fcf: lea rdx, [r10 + r8]
    rdx = v7228;

    // 0x141a16fdb: sub r10, rdx
    r10 = v7220;

    // 0x141a16fe8: add rsi, r10
    rsi = v7244;

    // 0x141a16ff3: sub r10, rsi
    r10 = v7236;

    // 0x141a16ff6: add r10, r8
    r10 = v7228;

    // 0x141a16ffe: add rax, qword ptr [rbp - 0xb0]
    rax = v2840;

    // 0x141a17005: add rax, qword ptr [rbp - 0x30]
    rax = v7278;

    // 0x141a17009: add rax, rdi
    rax = v7286;

    // 0x141a1700c: add rax, rcx
    rax = v7294;

    // 0x141a1700f: add rax, rdx
    rax = v7302;

    // 0x141a17012: add rax, rsi
    rax = v7310;

    // 0x141a17015: add rax, r10
    rax = v7318;

    // 0x141a17029: mov r12, r15
    r12 = v6978;

    // 0x141a17033: pop rbp
    rbp = v2057;

    // 0x140396cfc: mov rsp, r12
    rsp = v7352;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5427;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5567;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5600;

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
    r9 = v5759;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6011;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6042;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6077;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7386;

    // 0x14014ff7b: mov rax, rcx
    rax = v7380;

    // 0x14014ff88: mov r10, rsi
    r10 = v7514;

    // 0x14014ff8b: imul r10, r8
    r10 = t20;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7522;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t21;

    // 0x14014ff96: mov rcx, r10
    rcx = v7522;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t22;

    // 0x14014ff9d: shr rbx, cl
    rbx = t23;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7436;

    // 0x14014ffa3: xor rbx, r10
    rbx = t24;

    // 0x14014ffa6: imul rbx, r8
    rbx = t25;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t26;

    // 0x14014ffb1: or rax, r9
    rax = v7410;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t27;

    // 0x14014ffc9: neg rcx
    rcx = t28;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t29;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t30;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t31;

    // 0x14014fff8: imul rdx, rbx
    rdx = t32;

    // 0x140150003: sub r9, rdx
    r9 = t33;

    // 0x140150006: mov rdx, rax
    rdx = v7578;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t34;
    *(uint8_t*)0x7fff001fee4e = t35;
    *(uint8_t*)0x7fff001fee4d = t36;
    *(uint8_t*)0x7fff001fee4c = t37;
    *(uint8_t*)0x7fff001fee4b = t38;
    *(uint8_t*)0x7fff001fee4a = t39;
    *(uint8_t*)0x7fff001fee49 = t40;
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
    *(uint8_t*)0x7fff001fee77 = t41;
    *(uint8_t*)0x7fff001fee76 = t42;
    *(uint8_t*)0x7fff001fee75 = t43;
    *(uint8_t*)0x7fff001fee74 = t44;
    *(uint8_t*)0x7fff001fee73 = t45;
    *(uint8_t*)0x7fff001fee72 = t46;
    *(uint8_t*)0x7fff001fee71 = t47;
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
    *(uint8_t*)0x7fff001fee97 = t48;
    *(uint8_t*)0x7fff001fee96 = t49;
    *(uint8_t*)0x7fff001fee95 = t50;
    *(uint8_t*)0x7fff001fee94 = t51;
    *(uint8_t*)0x7fff001fee93 = t52;
    *(uint8_t*)0x7fff001fee92 = t53;
    *(uint8_t*)0x7fff001fee91 = t54;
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
    *(uint8_t*)0x7fff001feecf = t55;
    *(uint8_t*)0x7fff001feece = t56;
    *(uint8_t*)0x7fff001feecd = t57;
    *(uint8_t*)0x7fff001feecc = t58;
    *(uint8_t*)0x7fff001feecb = t59;
    *(uint8_t*)0x7fff001feeca = t60;
    *(uint8_t*)0x7fff001feec9 = t61;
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
    *(uint8_t*)0x7fff001fee27 = t62;
    *(uint8_t*)0x7fff001fee26 = t63;
    *(uint8_t*)0x7fff001fee25 = t64;
    *(uint8_t*)0x7fff001fee24 = t65;
    *(uint8_t*)0x7fff001fee23 = t66;
    *(uint8_t*)0x7fff001fee22 = t67;
    *(uint8_t*)0x7fff001fee21 = t68;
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
    *(uint8_t*)0x7fff001fef2f = t69;
    *(uint8_t*)0x7fff001fef2e = t70;
    *(uint8_t*)0x7fff001fef2d = t71;
    *(uint8_t*)0x7fff001fef2c = t72;
    *(uint8_t*)0x7fff001fef2b = t73;
    *(uint8_t*)0x7fff001fef2a = t74;
    *(uint8_t*)0x7fff001fef29 = t75;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t76;
    *(uint8_t*)0x7fff001fef3e = t77;
    *(uint8_t*)0x7fff001fef3d = t78;
    *(uint8_t*)0x7fff001fef3c = t79;
    *(uint8_t*)0x7fff001fef3b = t80;
    *(uint8_t*)0x7fff001fef3a = t81;
    *(uint8_t*)0x7fff001fef39 = t82;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t83;
    *(uint8_t*)0x7fff001fef46 = t84;
    *(uint8_t*)0x7fff001fef45 = t85;
    *(uint8_t*)0x7fff001fef44 = t86;
    *(uint8_t*)0x7fff001fef43 = t87;
    *(uint8_t*)0x7fff001fef42 = t88;
    *(uint8_t*)0x7fff001fef41 = t89;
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
    *(uint8_t*)0x7fff001fef67 = t90;
    *(uint8_t*)0x7fff001fef66 = t91;
    *(uint8_t*)0x7fff001fef65 = t92;
    *(uint8_t*)0x7fff001fef64 = t93;
    *(uint8_t*)0x7fff001fef63 = t94;
    *(uint8_t*)0x7fff001fef62 = t95;
    *(uint8_t*)0x7fff001fef61 = t96;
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
    *(uint8_t*)0x7fff001fef97 = t97;
    *(uint8_t*)0x7fff001fef96 = t98;
    *(uint8_t*)0x7fff001fef95 = t99;
    *(uint8_t*)0x7fff001fef94 = t100;
    *(uint8_t*)0x7fff001fef93 = t101;
    *(uint8_t*)0x7fff001fef92 = t102;
    *(uint8_t*)0x7fff001fef91 = t103;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t104;
    *(uint8_t*)0x7fff001fef9e = t105;
    *(uint8_t*)0x7fff001fef9d = t106;
    *(uint8_t*)0x7fff001fef9c = t107;
    *(uint8_t*)0x7fff001fef9b = t108;
    *(uint8_t*)0x7fff001fef9a = t109;
    *(uint8_t*)0x7fff001fef99 = t110;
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
    *(uint8_t*)0x7fff001fefb7 = t111;
    *(uint8_t*)0x7fff001fefb6 = t112;
    *(uint8_t*)0x7fff001fefb5 = t113;
    *(uint8_t*)0x7fff001fefb4 = t114;
    *(uint8_t*)0x7fff001fefb3 = t115;
    *(uint8_t*)0x7fff001fefb2 = t116;
    *(uint8_t*)0x7fff001fefb1 = t117;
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

    // 0x1403f5363: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b4323f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b43259: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x141b4326b: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x141b43280: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x141a161d4: push rbp
    *(uint8_t*)0x7fff001fee37 = t90;
    *(uint8_t*)0x7fff001fee36 = t91;
    *(uint8_t*)0x7fff001fee35 = t92;
    *(uint8_t*)0x7fff001fee34 = t93;
    *(uint8_t*)0x7fff001fee33 = t94;
    *(uint8_t*)0x7fff001fee32 = t95;
    *(uint8_t*)0x7fff001fee31 = t96;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a161ea: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint64_t*)0x7fff001feda8 = v2827;

    // 0x141a1621a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xea3782d8f0dd1572;

    // 0x141a16255: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2920;

    // 0x141a1627a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2840;

    // 0x141a16287: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2989;

    // 0x141a162b5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3049;

    // 0x141a162d6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3087;

    // 0x141a1636e: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2874;

    // 0x141a163c6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t118;
    *(uint8_t*)0x7fff001fedbe = t119;
    *(uint8_t*)0x7fff001fedbd = t120;
    *(uint8_t*)0x7fff001fedbc = t121;
    *(uint8_t*)0x7fff001fedbb = t122;
    *(uint8_t*)0x7fff001fedba = t123;
    *(uint8_t*)0x7fff001fedb9 = t124;
    *(uint64_t*)0x7fff001fedb8 = v3362;

    // 0x141a163cd: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3381;

    // 0x141a16422: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9634e9d9921402b6;

    // 0x141a16433: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3504;

    // 0x141a16472: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3570;

    // 0x141a164b3: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3047;

    // 0x141a164ba: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3667;

    // 0x141a164de: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2b56f14596e35cbe;

    // 0x141a16526: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfb88a106ca6c0c77;

    // 0x141a1656d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc038015012a77b62;

    // 0x141a165ac: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3955;

    // 0x141a165ba: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0xea;
    *(uint8_t*)0x7fff001fed06 = 0x9a;
    *(uint8_t*)0x7fff001fed05 = 0x79;
    *(uint8_t*)0x7fff001fed04 = 0xca;
    *(uint8_t*)0x7fff001fed03 = 0x57;
    *(uint8_t*)0x7fff001fed02 = 0xe6;
    *(uint8_t*)0x7fff001fed01 = 0x99;
    *(uint64_t*)0x7fff001fed00 = v3984;

    // 0x141a165ea: cmp r15, rax
    *(bytes<0>*)<sym> = 0xde99c4394bca9652;

    // 0x141a16653: mov dword ptr [rbp - 0xc8], ebx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x141a1666b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4195;

    // 0x141a16685: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2160f92012d1f56f;

    // 0x141a166d2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xacadb3b6d504c6d2;

    // 0x141a166db: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x141a1671a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x99e9e5222e0db100;

    // 0x141a16726: mov dword ptr [rbp - 0xc0], edi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141a16758: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4470;

    // 0x141a16769: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x75;
    *(uint8_t*)0x7fff001fed0e = 0xfa;
    *(uint8_t*)0x7fff001fed0d = 0xdf;
    *(uint8_t*)0x7fff001fed0c = 0xbf;
    *(uint8_t*)0x7fff001fed0b = 0x3c;
    *(uint8_t*)0x7fff001fed0a = 0x9e;
    *(uint8_t*)0x7fff001fed09 = 0x5e;
    *(uint64_t*)0x7fff001fed08 = v4499;

    // 0x141a16773: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4065;

    // 0x141a1677d: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4208;

    // 0x141a1679b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4567;

    // 0x141a167ae: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x77;
    *(uint8_t*)0x7fff001fedfe = 0xe4;
    *(uint8_t*)0x7fff001fedfd = 0x1f;
    *(uint8_t*)0x7fff001fedfc = 0x14;
    *(uint64_t*)0x7fff001fedf8 = v2842;

    // 0x141a167b2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb542843229a964a6;

    // 0x141a16818: mov dword ptr [rbp - 0xbc], ebx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141a16838: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4756;

    // 0x141a16852: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd24d249250ecc66e;

    // 0x141a16865: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x4e;
    *(uint8_t*)0x7fff001fed5e = 0xdb;
    *(uint8_t*)0x7fff001fed5d = 0x88;
    *(uint8_t*)0x7fff001fed5c = 0x63;
    *(uint8_t*)0x7fff001fed5b = 0x65;
    *(uint8_t*)0x7fff001fed5a = 0xb1;
    *(uint8_t*)0x7fff001fed59 = 0x9;
    *(uint64_t*)0x7fff001fed58 = v3532;

    // 0x141a168a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x898df3b5348cc5a;

    // 0x141a168a4: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2825;

    // 0x141a168af: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4910;

    // 0x141a168c6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t125;
    *(uint8_t*)0x7fff001fed2e = t126;
    *(uint8_t*)0x7fff001fed2d = t127;
    *(uint8_t*)0x7fff001fed2c = t128;
    *(uint8_t*)0x7fff001fed2b = t129;
    *(uint8_t*)0x7fff001fed2a = t130;
    *(uint8_t*)0x7fff001fed29 = t131;
    *(uint64_t*)0x7fff001fed28 = v4929;

    // 0x141a168d4: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t132;
    *(uint8_t*)0x7fff001fed36 = t133;
    *(uint8_t*)0x7fff001fed35 = t134;
    *(uint8_t*)0x7fff001fed34 = t135;
    *(uint8_t*)0x7fff001fed33 = t136;
    *(uint8_t*)0x7fff001fed32 = t137;
    *(uint8_t*)0x7fff001fed31 = t138;
    *(uint64_t*)0x7fff001fed30 = v4942;

    // 0x141a168e2: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t139;
    *(uint8_t*)0x7fff001fed3e = t140;
    *(uint8_t*)0x7fff001fed3d = t141;
    *(uint8_t*)0x7fff001fed3c = t142;
    *(uint8_t*)0x7fff001fed3b = t143;
    *(uint8_t*)0x7fff001fed3a = t144;
    *(uint8_t*)0x7fff001fed39 = t145;
    *(uint64_t*)0x7fff001fed38 = v4955;

    // 0x141a168f0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t146;
    *(uint8_t*)0x7fff001fed16 = t147;
    *(uint8_t*)0x7fff001fed15 = t148;
    *(uint8_t*)0x7fff001fed14 = t149;
    *(uint8_t*)0x7fff001fed13 = t150;
    *(uint8_t*)0x7fff001fed12 = t151;
    *(uint8_t*)0x7fff001fed11 = t152;
    *(uint64_t*)0x7fff001fed10 = v4968;

    // 0x141a168fe: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x70;
    *(uint8_t*)0x7fff001fed22 = 0xc;
    *(uint8_t*)0x7fff001fed21 = 0xa5;
    *(uint64_t*)0x7fff001fed20 = v4981;

    // 0x141a16917: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4998;

    // 0x141a1692d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5015;

    // 0x141a16935: mov dword ptr [rbp - 0xb4], r14d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141a16973: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5081;

    // 0x141a1698e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa0b37f62d4498d8b;

    // 0x141a16998: mov dword ptr [rbp - 0xb8], r8d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141a169dd: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x88;
    *(uint8_t*)0x7fff001fede6 = 0xb6;
    *(uint8_t*)0x7fff001fede5 = 0x13;
    *(uint8_t*)0x7fff001fede4 = 0x7c;
    *(uint8_t*)0x7fff001fede3 = 0x68;
    *(uint8_t*)0x7fff001fede2 = 0xa9;
    *(uint8_t*)0x7fff001fede1 = 0xa6;
    *(uint64_t*)0x7fff001fede0 = v5209;

    // 0x141a16a3b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x94;
    *(uint8_t*)0x7fff001fedce = 0x53;
    *(uint8_t*)0x7fff001fedcd = 0x16;
    *(uint8_t*)0x7fff001fedcc = 0x85;
    *(uint8_t*)0x7fff001fedcb = 0x32;
    *(uint8_t*)0x7fff001fedca = 0x1d;
    *(uint8_t*)0x7fff001fedc9 = 0x5f;
    *(uint64_t*)0x7fff001fedc8 = v5331;

    // 0x141a16a78: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5325;

    // 0x141a16a8a: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0x94;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0x16;
    *(uint8_t*)0x7fff001fee44 = 0x85;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0x1d;
    *(uint8_t*)0x7fff001fee41 = 0x5f;
    *(uint64_t*)0x7fff001fee40 = v5331;

    // 0x141a16a8e: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5427;

    // 0x141a16ae7: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t153;
    *(uint8_t*)0x7fff001fee76 = t154;
    *(uint8_t*)0x7fff001fee75 = t155;
    *(uint8_t*)0x7fff001fee74 = t156;
    *(uint8_t*)0x7fff001fee73 = t157;
    *(uint8_t*)0x7fff001fee72 = t158;
    *(uint8_t*)0x7fff001fee71 = t159;
    *(uint64_t*)0x7fff001fee70 = v5567;

    // 0x141a16afc: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v5600;

    // 0x141a16b3f: or ebx, r8d
    *(bytes<0>*)<sym> = t160;

    // 0x141a16b42: cmp rsi, rdi
    *(bytes<0>*)<sym> = t161;

    // 0x141a16b45: adc r9d, r8d
    *(bytes<0>*)<sym> = t162;

    // 0x141a16b4b: cmp rsi, rdx
    *(bytes<0>*)<sym> = v5657;

    // 0x141a16b4e: sbb r9d, ebx
    *(bytes<0>*)<sym> = t163;

    // 0x141a16b6c: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t164;
    *(uint8_t*)0x7fff001fef2e = t165;
    *(uint8_t*)0x7fff001fef2d = t166;
    *(uint8_t*)0x7fff001fef2c = t167;
    *(uint8_t*)0x7fff001fef2b = t168;
    *(uint8_t*)0x7fff001fef2a = t169;
    *(uint8_t*)0x7fff001fef29 = t170;
    *(uint64_t*)0x7fff001fef28 = v5759;

    // 0x141a16bc1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5828;

    // 0x141a16bcb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5851;

    // 0x141a16be4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5882;

    // 0x141a16c33: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6011;

    // 0x141a16c44: mov qword ptr [r13 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t171;
    *(uint8_t*)0x7fff001fef96 = t172;
    *(uint8_t*)0x7fff001fef95 = t173;
    *(uint8_t*)0x7fff001fef94 = t174;
    *(uint8_t*)0x7fff001fef93 = t175;
    *(uint8_t*)0x7fff001fef92 = t176;
    *(uint8_t*)0x7fff001fef91 = t177;
    *(uint64_t*)0x7fff001fef90 = v6042;

    // 0x141a16c60: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6077;

    // 0x141a16c9f: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x141a16cbd: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x2c;
    *(uint8_t*)0x7fff001fee0e = 0x74;
    *(uint8_t*)0x7fff001fee0d = 0xc2;
    *(uint8_t*)0x7fff001fee0c = 0xab;
    *(uint8_t*)0x7fff001fee0b = 0xe;
    *(uint8_t*)0x7fff001fee0a = 0x3a;
    *(uint8_t*)0x7fff001fee09 = 0xcb;
    *(uint64_t*)0x7fff001fee08 = v6173;

    // 0x141a16ce6: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141a16ceb: mov dword ptr [rbp - 0xc], ebx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x141a16cee: mov edx, r13d
    *(bytes<0>*)<sym> = t178;

    // 0x141a16cf3: add edx, esi
    *(bytes<0>*)<sym> = t179;

    // 0x141a16cfd: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141a16d2d: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141a16da1: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xb4;
    *(uint8_t*)0x7fff001fedee = 0xf7;
    *(uint8_t*)0x7fff001feded = 0x9c;
    *(uint8_t*)0x7fff001fedec = 0x77;
    *(uint8_t*)0x7fff001fedeb = 0x9f;
    *(uint8_t*)0x7fff001fedea = 0x5a;
    *(uint8_t*)0x7fff001fede9 = 0xbe;
    *(uint64_t*)0x7fff001fede8 = v6443;

    // 0x141a16db3: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x141a16ddc: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6489;

    // 0x141a16de8: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x141a16dfe: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6599;

    // 0x141a16e23: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x141a16e4c: mov dword ptr [rbx + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0xff3c9607;

    // 0x141a16e7e: sub r13d, r15d
    *(bytes<0>*)<sym> = t180;

    // 0x141a16e81: add r13d, eax
    *(bytes<0>*)<sym> = t181;

    // 0x141a16e9d: mov dword ptr [rbx + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0xca5b1973;

    // 0x141a16f03: mov dword ptr [r15 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0xb1390740;

    // 0x141a16f4b: mov dword ptr [r15 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xc38c9135;

    // 0x141a16f6a: mov dword ptr [r15 + 0x1a8], eax
    *(uint32_t*)0x7fff001fefe8 = 0x59606901;

    // 0x141a16f7a: mov dword ptr [r15 + 0x1ac], r11d
    *(uint32_t*)0x7fff001fefec = 0x9f5abece;

    // 0x141a16f89: mov dword ptr [r15 + 0x1b0], eax
    *(uint32_t*)0x7fff001feff0 = 0xb4f79c77;

    // 0x140396cff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x140396d04;

    // 0x140396d0c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x140396d10;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v7392;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t182;
    *(uint8_t*)0x7fff001fefee = t183;
    *(uint8_t*)0x7fff001fefed = t184;
    *(uint8_t*)0x7fff001fefeb = t185;
    *(uint8_t*)0x7fff001fefea = t186;
    *(uint8_t*)0x7fff001fefe9 = t187;
    *(uint64_t*)0x7fff001fefe8 = v7400;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t188;
    *(uint8_t*)0x7fff001fefe6 = t189;
    *(uint8_t*)0x7fff001fefe5 = t190;
    *(uint8_t*)0x7fff001fefe3 = t191;
    *(uint8_t*)0x7fff001fefe2 = t192;
    *(uint8_t*)0x7fff001fefe1 = t193;
    *(uint64_t*)0x7fff001fefe0 = v7432;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t194;
    *(uint8_t*)0x7fff001fefde = t195;
    *(uint8_t*)0x7fff001fefdd = t196;
    *(uint8_t*)0x7fff001fefdb = t197;
    *(uint8_t*)0x7fff001fefda = t198;
    *(uint8_t*)0x7fff001fefd9 = t199;
    *(uint64_t*)0x7fff001fefd8 = v7430;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t200;
    *(uint8_t*)0x0 = t200;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t201;
    *(uint8_t*)0x0 = t201;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t202;
    *(uint8_t*)0x0 = t202;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t203;
    *(uint8_t*)0x0 = t203;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t204;
    *(uint8_t*)0x0 = t204;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t205;
    *(uint8_t*)0x0 = t205;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t206;
    *(uint8_t*)0x0 = t206;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t207;
    *(uint8_t*)0x0 = t207;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t208;
    *(uint8_t*)0x0 = t208;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t209;
    *(uint8_t*)0x0 = t209;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t210;
    *(uint8_t*)0x0 = t210;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t211;
    *(uint8_t*)0x0 = t211;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t212;
    *(uint8_t*)0x0 = t212;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t213;
    *(uint8_t*)0x0 = t213;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t214;
    *(uint8_t*)0x0 = t214;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t215;
    *(uint8_t*)0x0 = t215;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t216;
    *(uint8_t*)0x0 = t216;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t217;
    *(uint8_t*)0x0 = t217;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t218;
    *(uint8_t*)0x0 = t218;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t219;
    *(uint8_t*)0x0 = t219;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t220;
    *(uint8_t*)0x0 = t220;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t221;
    *(uint8_t*)0x0 = t221;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t222;
    *(uint8_t*)0x0 = t222;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t223;
    *(uint8_t*)0x0 = t223;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t224;
    *(uint8_t*)0x0 = t224;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t225;
    *(uint8_t*)0x0 = t225;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t226;
    *(uint8_t*)0x0 = t226;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t227;
    *(uint8_t*)0x0 = t227;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t228;
    *(uint8_t*)0x0 = t228;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t229;
    *(uint8_t*)0x0 = t229;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t230;
    *(uint8_t*)0x0 = t230;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t231;
    *(uint8_t*)0x0 = t231;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t232;
    *(uint8_t*)0x0 = t232;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t233;
    *(uint8_t*)0x0 = t233;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t234;
    *(uint8_t*)0x0 = t234;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t235;
    *(uint8_t*)0x0 = t235;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t236;
    *(uint8_t*)0x0 = t236;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t237;
    *(uint8_t*)0x0 = t237;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t238;
    *(uint8_t*)0x0 = t238;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t239;
    *(uint8_t*)0x0 = t239;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t240;
    *(uint8_t*)0x0 = t240;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t241;
    *(uint8_t*)0x0 = t241;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t242;
    *(uint8_t*)0x0 = t242;
```
