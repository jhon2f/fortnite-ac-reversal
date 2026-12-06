# Devirtualized pseudocode — chain driver_1403f94d6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f94d6` |
| seed | `0xd6ce7f972051ec25` |
| insns_emulated | `4000` |
| expected_insns | `974` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x22c6bbec4efc3ce7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 922 |
| raw mem_writes | 7020 |
| stmts after lifting | 7942 |
| constant-only writes before fold | 7243 |
| constant-only writes after fold  | 7243 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 6621 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x22c6bbec4efc25bf
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x22c6bbec4efc3ce9
```

## CSE common sub-expressions

```
    t1 = (v2817 + v2057)
    t2 = (v2896 - v2888)
    t3 = (v2906 + v2898)
    t4 = (v2916 + v2888)
    t5 = (v5649 ^ v5645)
    t6 = (v5651 * v5645)
    t7 = (v5662 >> 0x3c)
    t8 = (v5671 >> 0x20)
    t9 = (v5673 >> (zext<64>(extract<7:0>(v5664)) & 0x3f))
   t10 = (v5689 ^ v5687)
   t11 = (v5691 * v5687)
   t12 = (v5702 >> 0x3c)
   t13 = (v5711 >> 0x20)
   t14 = (v5713 >> (zext<64>(extract<7:0>(v5704)) & 0x3f))
   t15 = (v5680 ^ v5658)
   t16 = (v5727 * v5645)
   t17 = (v5720 ^ v5698)
   t18 = (v5738 * v5687)
   t19 = (v5751 ^ v5749)
   t20 = (v5753 * v5749)
   t21 = (v5764 >> 0x3c)
   t22 = (v5773 >> 0x20)
   t23 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
   t24 = (v5782 ^ v5760)
   t25 = (v5789 * v5749)
   t26 = (v5796 ^ v5745)
   t27 = (v5809 ^ v5807)
   t28 = (v5811 * v5807)
   t29 = (v5822 >> 0x3c)
   t30 = (v5831 >> 0x20)
   t31 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
   t32 = (v5847 ^ v5800)
   t33 = (v5840 ^ v5818)
   t34 = (v5856 * v5807)
   t35 = (v5863 ^ v5745)
   t36 = (v5874 ^ v5867)
   t37 = (v5734 ^ v5745)
   t38 = (v5901 + v5883)
   t39 = (v5876 | v5849)
   t40 = concat(0x0, ((v5923 == 1) ? 0x1 : 0x0))
   t41 = (v5929 ^ v5927)
   t42 = (v5931 * v5927)
   t43 = (v5942 >> 0x3c)
   t44 = (v5951 >> 0x20)
   t45 = (v5953 >> (zext<64>(extract<7:0>(v5944)) & 0x3f))
   t46 = (v5960 ^ v5938)
   t47 = (v5980 * v5927)
   t48 = (v5987 ^ v5745)
   t49 = concat(0x0, ((v6013 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v6057)
   t51 = (v5903 * v6058)
   t52 = (v6098 - v6094)
   t53 = (v6108 + v6100)
   t54 = (v6120 + v6094)
   t55 = (v6165 - v6124)
   t56 = (v6260 - v6124)
   t57 = (v6262 - v6175)
   t58 = (v6278 + v6270)
   t59 = (v6294 + v6124)
   t60 = (v6298 - v6296)
   t61 = (v6362 - v6314)
   t62 = (v6401 - v6124)
   t63 = (v6403 - v6175)
   t64 = (v6449 + v6441)
   t65 = (v6124 + v4344)
   t66 = (v6459 + v6294)
   t67 = (v6491 + v6483)
   t68 = (v6535 - v6528)
   t69 = (v6537 + v6545)
   t70 = (v6555 | v6058)
   t71 = (v6557 * v6547)
   t72 = (v6570 - v6564)
   t73 = (v6572 - v6528)
   t74 = (v6580 + v6545)
   t75 = (v6547 - v6598)
   t76 = (v6602 - v6564)
   t77 = (v6564 + v6528)
   t78 = (v6653 + v6598)
   t79 = (v6669 + v6661)
   t80 = (v6716 - v6568)
   t81 = (v6726 + v6568)
   t82 = (v6568 - v6738)
   t83 = (v6754 * v6738)
   t84 = (v7064 + v5883)
   t85 = zext<?>(v7163)
   t86 = zext<?>(v7178)
   t87 = zext<?>(v7189)
   t88 = zext<?>(v7213)
   t89 = zext<?>(v7242)
   t90 = zext<?>(v7267)
   t91 = (v7072 >> 0x20)
   t92 = zext<?>(v7363)
   t93 = zext<?>(v7378)
   t94 = zext<?>(v7394)
   t95 = zext<?>(v7414)
   t96 = zext<?>(v7431)
   t97 = zext<?>(v7451)
   t98 = (v7598 * v7600)
   t99 = (v7606 * v7600)
  t100 = (v7608 + v7612)
  t101 = (v7608 - v7616)
  t102 = (v7628 + v7620)
  t103 = (v7620 - v7638)
  t104 = (v7650 + v7642)
  t105 = (v7664 + v7672)
  t106 = (v7612 + v7680)
  t107 = (v7700 + v7672)
  t108 = (v7602 + v7557)
  t109 = (v7720 + v7616)
  t110 = (v7728 + v7638)
  t111 = (v7776 + v7768)
  t112 = (v7778 + v6507)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2920)
  t198 = extract<55:48>(v2920)
  t199 = extract<47:40>(v2920)
  t200 = extract<39:32>(v2920)
  t201 = extract<31:24>(v2920)
  t202 = extract<23:16>(v2920)
  t203 = extract<15:8>(v2920)
  t204 = extract<63:56>(v4357)
  t205 = extract<55:48>(v4357)
  t206 = extract<47:40>(v4357)
  t207 = extract<39:32>(v4357)
  t208 = extract<31:24>(v4357)
  t209 = extract<23:16>(v4357)
  t210 = extract<15:8>(v4357)
  t211 = extract<63:56>(v4370)
  t212 = extract<55:48>(v4370)
  t213 = extract<47:40>(v4370)
  t214 = extract<39:32>(v4370)
  t215 = extract<31:24>(v4370)
  t216 = extract<23:16>(v4370)
  t217 = extract<15:8>(v4370)
  t218 = extract<63:56>(v4398)
  t219 = extract<55:48>(v4398)
  t220 = extract<47:40>(v4398)
  t221 = extract<39:32>(v4398)
  t222 = extract<31:24>(v4398)
  t223 = extract<23:16>(v4398)
  t224 = extract<15:8>(v4398)
  t225 = extract<63:56>(v4411)
  t226 = extract<55:48>(v4411)
  t227 = extract<47:40>(v4411)
  t228 = extract<39:32>(v4411)
  t229 = extract<31:24>(v4411)
  t230 = extract<23:16>(v4411)
  t231 = extract<15:8>(v4411)
  t232 = extract<63:56>(v4424)
  t233 = extract<55:48>(v4424)
  t234 = extract<47:40>(v4424)
  t235 = extract<39:32>(v4424)
  t236 = extract<31:24>(v4424)
  t237 = extract<23:16>(v4424)
  t238 = extract<15:8>(v4424)
  t239 = extract<63:56>(v4437)
  t240 = extract<55:48>(v4437)
  t241 = extract<47:40>(v4437)
  t242 = extract<39:32>(v4437)
  t243 = extract<31:24>(v4437)
  t244 = extract<23:16>(v4437)
  t245 = extract<15:8>(v4437)
  t246 = extract<63:56>(v5883)
  t247 = extract<55:48>(v5883)
  t248 = extract<47:40>(v5883)
  t249 = extract<39:32>(v5883)
  t250 = extract<31:24>(v5883)
  t251 = extract<23:16>(v5883)
  t252 = extract<15:8>(v5883)
  t253 = (v5991 - v5998)
  t254 = (extract<31:0>(v6015) & extract<31:0>(v5925))
  t255 = extract<63:56>(v6058)
  t256 = extract<55:48>(v6058)
  t257 = extract<47:40>(v6058)
  t258 = extract<39:32>(v6058)
  t259 = extract<31:24>(v6057)
  t260 = extract<23:16>(v6057)
  t261 = extract<15:8>(v6057)
  t262 = extract<63:56>(v6507)
  t263 = extract<55:48>(v6507)
  t264 = extract<47:40>(v6507)
  t265 = extract<39:32>(v6507)
  t266 = extract<31:24>(v6507)
  t267 = extract<23:16>(v6507)
  t268 = extract<15:8>(v6507)
  t269 = extract<63:56>(v6935)
  t270 = extract<55:48>(v6935)
  t271 = extract<47:40>(v6935)
  t272 = extract<39:32>(v6935)
  t273 = extract<31:24>(v6935)
  t274 = extract<23:16>(v6935)
  t275 = extract<15:8>(v6935)
  t276 = extract<63:56>(v6679)
  t277 = extract<55:48>(v6679)
  t278 = extract<47:40>(v6679)
  t279 = extract<39:32>(v6679)
  t280 = extract<31:24>(v6679)
  t281 = extract<23:16>(v6679)
  t282 = extract<15:8>(v6679)
  t283 = extract<63:56>(v6808)
  t284 = extract<55:48>(v6808)
  t285 = extract<47:40>(v6808)
  t286 = extract<39:32>(v6808)
  t287 = extract<31:24>(v6808)
  t288 = extract<23:16>(v6808)
  t289 = extract<15:8>(v6808)
  t290 = extract<63:56>(v6730)
  t291 = extract<55:48>(v6730)
  t292 = extract<47:40>(v6730)
  t293 = extract<39:32>(v6730)
  t294 = extract<31:24>(v6730)
  t295 = extract<23:16>(v6730)
  t296 = extract<15:8>(v6730)
  t297 = extract<63:56>(v7041)
  t298 = extract<55:48>(v7041)
  t299 = extract<47:40>(v7041)
  t300 = extract<39:32>(v7041)
  t301 = extract<31:24>(v7041)
  t302 = extract<23:16>(v7041)
  t303 = extract<15:8>(v7041)
  t304 = (0x95e8ef97 - extract<31:0>(v7072))
  t305 = (v7163 + extract<31:0>(v7072))
  t306 = (0xf29234c3 - v7178)
  t307 = (0xb7426d2f - v7178)
  t308 = (0xcb195109 - v7178)
  t309 = (v7213 + 0xf468924e)
  t310 = extract<31:24>(v7178)
  t311 = extract<23:16>(v7178)
  t312 = extract<15:8>(v7178)
  t313 = (0xf71944cc - extract<31:0>(v7349))
  t314 = (v7363 + extract<31:0>(v7349))
  t315 = (0xc929c9a3 - v7378)
  t316 = (0xefde813e - v7378)
  t317 = (v7414 + 0x2cf47e58)
  t318 = (0x22ca2d6a - v7378)
  t319 = extract<31:24>(v7378)
  t320 = extract<23:16>(v7378)
  t321 = extract<15:8>(v7378)
  t322 = extract<7:0>(v7378)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b1200e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141798db9: mov rbp, rsp
    rbp = v2791;

    // 0x141798dc3: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x141798e00: mov rsi, rdx
    rsi = v2871;

    // 0x141798e07: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141798e0f: add rcx, qword ptr [r12 + 0x120]
    rcx = t1;

    // 0x141798e1e: sub rdx, rcx
    rdx = t2;

    // 0x141798e2b: add rdi, rdx
    rdi = t3;

    // 0x141798e2e: imul rdi, rsi
    rdi = v2908;

    // 0x141798e32: add rdi, rcx
    rdi = t4;

    // 0x141798e59: mov r8, rax
    r8 = v2886;

    // 0x141798e5c: xor r8, rdi
    r8 = v2969;

    // 0x141798e63: mov rcx, r8
    rcx = v2980;

    // 0x141798e6a: mov rdx, r8
    rdx = v2980;

    // 0x141798e81: mov r9, rax
    r9 = v2886;

    // 0x141798e84: xor r9, r8
    r9 = v3016;

    // 0x141798e8b: mov rcx, r9
    rcx = v3027;

    // 0x141798e92: mov rsi, r9
    rsi = v3027;

    // 0x141798ecb: mov r8, rax
    r8 = v2886;

    // 0x141798ed2: xor r8, rdx
    r8 = v3107;

    // 0x141798ed9: mov rcx, r8
    rcx = v3129;

    // 0x141798ee0: mov r9, r8
    r9 = v3129;

    // 0x141798f1a: mov r9, rax
    r9 = v2886;

    // 0x141798f1d: xor r9, rdx
    r9 = v3216;

    // 0x141798f24: mov rcx, r9
    rcx = v3227;

    // 0x141798f2b: mov r10, r9
    r10 = v3227;

    // 0x141798f6a: mov rbx, r11
    rbx = v3303;

    // 0x141798f74: mov rcx, rbx
    rcx = v3316;

    // 0x141798f7b: mov r9, rbx
    r9 = v3316;

    // 0x141798f8f: mov r15, r11
    r15 = v3303;

    // 0x141798f99: mov rcx, r15
    rcx = v3356;

    // 0x141798fa0: mov rax, r12
    rax = v2673;

    // 0x141798fa7: mov r12, r15
    r12 = v3356;

    // 0x141798fd9: mov r14, r11
    r14 = v3303;

    // 0x141798fe3: mov rcx, r14
    rcx = v3447;

    // 0x141798fea: mov r15, r14
    r15 = v3447;

    // 0x141799015: mov r15, r11
    r15 = v3303;

    // 0x14179901f: mov rcx, r15
    rcx = v3514;

    // 0x141799026: mov r12, r15
    r12 = v3514;

    // 0x14179904a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2956;

    // 0x1417990e2: mov r12, r13
    r12 = v2813;

    // 0x141799103: mov r14, rax
    r14 = v3833;

    // 0x14179910d: mov rcx, r14
    rcx = v3846;

    // 0x141799114: mov r13, r14
    r13 = v3846;

    // 0x141799138: mov r11, rax
    r11 = v3833;

    // 0x141799142: mov rcx, r11
    rcx = v3913;

    // 0x141799149: mov r14, r11
    r14 = v3913;

    // 0x141799164: mov r15, rsi
    r15 = v3577;

    // 0x14179916a: mov rsi, rcx
    rsi = v3971;

    // 0x14179919d: mov r11, rax
    r11 = v3833;

    // 0x1417991a7: mov rcx, r11
    rcx = v4046;

    // 0x1417991ae: mov r14, r11
    r14 = v4046;

    // 0x1417991f8: mov rcx, rax
    rcx = v4148;

    // 0x1417991ff: mov r14, rax
    r14 = v4148;

    // 0x14179923d: or rdx, r8
    rdx = v3301;

    // 0x141799243: or rdi, qword ptr [rbp - 0x20]
    rdi = v4250;

    // 0x14179924f: mov r8, rcx
    r8 = v4225;

    // 0x141799252: or r8, rax
    r8 = v4264;

    // 0x14179925c: or rdi, r8
    rdi = v4257;

    // 0x14179925f: or rdi, rsi
    rdi = v4297;

    // 0x14179926c: imul rcx, rdi
    rcx = v4311;

    // 0x14179927d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x141799290: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x141799297: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1417992a2: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x1417992ad: mov rsi, qword ptr [rcx + 0xa8]
    rsi = v2315;

    // 0x1417992b4: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1417992c2: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x1417992d0: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1417992de: mov rax, qword ptr [rcx + 0x158]
    rax = v2059;

    // 0x1417992ec: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x141799304: mov rax, qword ptr [rbp - 8]
    rax = v2920;

    // 0x141799316: mov rdx, rcx
    rdx = v4454;

    // 0x141799319: mov rdi, rcx
    rdi = v4454;

    // 0x14179931c: xor rdx, rax
    rdx = v4456;

    // 0x141799323: mov rcx, rdx
    rcx = v4469;

    // 0x14179932a: mov r8, rdx
    r8 = v4469;

    // 0x141799345: mov rdx, rdi
    rdx = v4460;

    // 0x141799348: mov r10, rdi
    r10 = v4460;

    // 0x14179934b: xor rdx, rax
    rdx = v4509;

    // 0x141799352: mov rcx, rdx
    rcx = v4522;

    // 0x141799359: mov rdi, rdx
    rdi = v4522;

    // 0x14179936d: mov r11, r8
    r11 = v4505;

    // 0x14179937a: mov r9, r10
    r9 = v4513;

    // 0x141799384: xor r9, r8
    r9 = v4571;

    // 0x14179938b: mov rcx, r9
    rcx = v4593;

    // 0x141799392: mov rax, r9
    rax = v4593;

    // 0x1417993c4: mov r8, r10
    r8 = v4513;

    // 0x1417993c7: xor r8, rdi
    r8 = v4660;

    // 0x1417993ce: mov rcx, r8
    rcx = v4671;

    // 0x1417993d5: mov r9, r8
    r9 = v4671;

    // 0x1417993ec: mov r10, rcx
    r10 = v4702;

    // 0x141799440: or r10, rdx
    r10 = v4624;

    // 0x141799455: imul rcx, r8
    rcx = v4751;

    // 0x141799479: imul rdi, qword ptr [rbp - 0x18]
    rdi = v4866;

    // 0x14179948e: mov r8, r12
    r8 = v3796;

    // 0x1417994c4: add r13, rax
    r13 = v4971;

    // 0x1417994cc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2886;

    // 0x1417994d0: mov r9, rdx
    r9 = v4993;

    // 0x1417994e4: mov rsi, r12
    rsi = v5018;

    // 0x1417994f2: mov rcx, rdi
    rcx = v5031;

    // 0x141799504: add rcx, rax
    rcx = v5044;

    // 0x141799507: mov r15, rcx
    r15 = v5059;

    // 0x14179950a: add rcx, rsi
    rcx = v5024;

    // 0x141799560: mov r11, rcx
    r11 = v5069;

    // 0x1417995bc: mov rax, qword ptr [rbp - 0x30]
    rax = v2886;

    // 0x1417995cf: mov rax, rsi
    rax = v5106;

    // 0x141799645: mov rdx, qword ptr [rbp - 8]
    rdx = v5079;

    // 0x141799650: mov rax, rcx
    rax = v5573;

    // 0x141799670: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2871;

    // 0x141799674: imul rcx, rsi
    rcx = v5613;

    // 0x141799685: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4398;

    // 0x14179968c: mov rdi, r11
    rdi = v5647;

    // 0x14179968f: xor rdi, rdx
    rdi = t5;

    // 0x141799692: imul rdi, rdx
    rdi = t6;

    // 0x141799696: mov rcx, rdi
    rcx = v5658;

    // 0x141799699: shr rcx, 0x3c
    rcx = t7;

    // 0x14179969d: mov rbx, rdi
    rbx = v5658;

    // 0x1417996a0: shr rbx, 0x20
    rbx = t8;

    // 0x1417996a4: shr rbx, cl
    rbx = t9;

    // 0x1417996b1: mov r9, r11
    r9 = v5647;

    // 0x1417996b4: xor r9, r8
    r9 = t10;

    // 0x1417996b7: imul r9, r8
    r9 = t11;

    // 0x1417996bb: mov rcx, r9
    rcx = v5698;

    // 0x1417996be: shr rcx, 0x3c
    rcx = t12;

    // 0x1417996c2: mov rax, r9
    rax = v5698;

    // 0x1417996c5: shr rax, 0x20
    rax = t13;

    // 0x1417996c9: shr rax, cl
    rax = t14;

    // 0x1417996cc: xor rbx, rdi
    rbx = t15;

    // 0x1417996cf: imul rbx, rdx
    rbx = t16;

    // 0x1417996d3: xor rax, r9
    rax = t17;

    // 0x1417996d6: imul rax, r8
    rax = t18;

    // 0x1417996e4: mov r8, r11
    r8 = v5647;

    // 0x1417996e7: xor r8, rdi
    r8 = t19;

    // 0x1417996ea: imul r8, rdi
    r8 = t20;

    // 0x1417996ee: mov rcx, r8
    rcx = v5760;

    // 0x1417996f1: shr rcx, 0x3c
    rcx = t21;

    // 0x1417996f5: mov rdx, r8
    rdx = v5760;

    // 0x1417996f8: shr rdx, 0x20
    rdx = t22;

    // 0x1417996fc: shr rdx, cl
    rdx = t23;

    // 0x1417996ff: xor rdx, r8
    rdx = t24;

    // 0x141799702: imul rdx, rdi
    rdx = t25;

    // 0x141799706: xor rdx, rax
    rdx = t26;

    // 0x141799713: mov r8, r11
    r8 = v5647;

    // 0x141799716: xor r8, rdi
    r8 = t27;

    // 0x141799719: imul r8, rdi
    r8 = t28;

    // 0x14179971d: mov rcx, r8
    rcx = v5818;

    // 0x141799720: shr rcx, 0x3c
    rcx = t29;

    // 0x141799724: mov r9, r8
    r9 = v5818;

    // 0x141799727: shr r9, 0x20
    r9 = t30;

    // 0x14179972b: shr r9, cl
    r9 = t31;

    // 0x141799738: xor rcx, rdx
    rcx = t32;

    // 0x14179973b: xor r9, r8
    r9 = t33;

    // 0x14179973e: imul r9, rdi
    r9 = t34;

    // 0x141799742: xor r9, rax
    r9 = t35;

    // 0x14179974f: xor rdx, r9
    rdx = t36;

    // 0x141799752: xor rbx, rax
    rbx = t37;

    // 0x141799763: add rdi, rbx
    rdi = t38;

    // 0x141799768: or rdx, rcx
    rdx = t39;

    // 0x14179976b: sete bl
    rbx = t40;

    // 0x141799778: mov r9, r11
    r9 = v5647;

    // 0x14179977b: xor r9, rdx
    r9 = t41;

    // 0x14179977e: imul r9, rdx
    r9 = t42;

    // 0x141799782: mov rcx, r9
    rcx = v5938;

    // 0x141799785: shr rcx, 0x3c
    rcx = t43;

    // 0x141799789: mov r8, r9
    r8 = v5938;

    // 0x14179978c: shr r8, 0x20
    r8 = t44;

    // 0x141799790: shr r8, cl
    r8 = t45;

    // 0x1417997a1: xor r8, r9
    r8 = t46;

    // 0x1417997a4: imul r8, rdx
    r8 = t47;

    // 0x1417997a8: xor r8, rax
    r8 = t48;

    // 0x1417997ba: sete dl
    rdx = t49;

    // 0x1417997c7: mov r8, qword ptr [rbp - 0x98]
    r8 = v4513;

    // 0x1417997ce: xor r8, rax
    r8 = v6017;

    // 0x1417997d5: mov rcx, r8
    rcx = v6028;

    // 0x1417997dc: mov r14, r8
    r14 = v6028;

    // 0x1417997e6: and edx, ebx
    rdx = t50;

    // 0x1417997fa: imul rdi, rdx
    rdi = t51;

    // 0x1417997fe: mov rcx, r14
    rcx = v6087;

    // 0x141799801: sub rcx, rdi
    rcx = t52;

    // 0x14179980e: add rax, rcx
    rax = t53;

    // 0x141799811: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4817;

    // 0x141799815: imul rax, rcx
    rax = v6110;

    // 0x141799819: add rax, rdi
    rax = t54;

    // 0x14179981c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3196;

    // 0x141799824: mov r11, qword ptr [rbp - 0x88]
    r11 = v3796;

    // 0x14179982e: mov rdx, rsi
    rdx = v5631;

    // 0x141799841: sub r9, rax
    r9 = t55;

    // 0x141799844: imul r9, rdi
    r9 = v6167;

    // 0x14179985f: mov r15, qword ptr [rbp - 0x30]
    r15 = v2886;

    // 0x141799863: xor r15, rbx
    r15 = v6195;

    // 0x14179986a: mov rcx, r15
    rcx = v6206;

    // 0x141799871: mov r10, r15
    r10 = v6206;

    // 0x141799888: mov rcx, r10
    rcx = v6253;

    // 0x14179988b: sub rcx, rax
    rcx = t56;

    // 0x14179988e: sub rcx, r9
    rcx = t57;

    // 0x14179989b: add r12, rcx
    r12 = t58;

    // 0x1417998a2: mov r13, rsi
    r13 = v6235;

    // 0x1417998a5: lea rbx, [r9 + r12]
    rbx = v6175;

    // 0x1417998a9: lea rdx, [rbx + rax]
    rdx = t59;

    // 0x1417998b7: sub r15, rdx
    r15 = t60;

    // 0x1417998ba: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4264;

    // 0x1417998c2: add rdx, r15
    rdx = v6296;

    // 0x1417998cf: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3833;

    // 0x1417998dd: mov rcx, r8
    rcx = v6333;

    // 0x1417998e4: mov rdi, r8
    rdi = v6333;

    // 0x1417998f8: sub rcx, rdx
    rcx = t61;

    // 0x14179990d: mov rdx, rdi
    rdx = v6383;

    // 0x141799910: sub rdx, rax
    rdx = t62;

    // 0x141799913: sub rdx, r9
    rdx = t63;

    // 0x141799916: sub rdx, r12
    rdx = v6411;

    // 0x141799919: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3971;

    // 0x141799924: sub rdx, r15
    rdx = v6419;

    // 0x141799927: sub rdx, rcx
    rdx = v6433;

    // 0x141799934: add rsi, rdx
    rsi = t64;

    // 0x141799937: add rax, qword ptr [rbp - 0x20]
    rax = t65;

    // 0x14179993b: add rax, rbx
    rax = t66;

    // 0x14179993e: add rax, r15
    rax = v6467;

    // 0x141799941: add rax, rcx
    rax = v6475;

    // 0x14179994e: add rdx, rax
    rdx = t67;

    // 0x141799951: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4225;

    // 0x14179995c: add rdx, rsi
    rdx = v6493;

    // 0x141799970: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4357;

    // 0x141799977: sub rbx, rax
    rbx = t68;

    // 0x141799984: add rbx, rdx
    rbx = t69;

    // 0x141799987: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4817;

    // 0x14179998b: or rsi, qword ptr [rbp - 8]
    rsi = t70;

    // 0x14179998f: imul rsi, rbx
    rsi = t71;

    // 0x141799993: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4424;

    // 0x14179999a: mov r9, r15
    r9 = v6568;

    // 0x14179999d: sub r9, rsi
    r9 = t72;

    // 0x1417999a0: sub r9, rax
    r9 = t73;

    // 0x1417999a3: add r9, rdx
    r9 = t74;

    // 0x1417999a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6147;

    // 0x1417999aa: imul r9, rdi
    r9 = v6588;

    // 0x1417999ae: sub rbx, r9
    rbx = t75;

    // 0x1417999b1: sub rbx, rsi
    rbx = t76;

    // 0x1417999b4: mov r11, rbx
    r11 = v6610;

    // 0x1417999b7: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4279;

    // 0x1417999be: or rbx, r13
    rbx = v6292;

    // 0x1417999c5: mov rdx, rbx
    rdx = v6622;

    // 0x1417999c8: or rdx, r8
    rdx = v6427;

    // 0x1417999cf: add rsi, rax
    rsi = t77;

    // 0x1417999d2: add rsi, r9
    rsi = t78;

    // 0x1417999df: add rax, rsi
    rax = t79;

    // 0x1417999e2: add rax, rdx
    rax = v6671;

    // 0x1417999e5: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4908;

    // 0x1417999ec: or rsi, rcx
    rsi = v6687;

    // 0x1417999ff: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4411;

    // 0x141799a06: sub rdx, r15
    rdx = t80;

    // 0x141799a09: imul r9, rdx
    r9 = v6718;

    // 0x141799a0d: add r9, r15
    r9 = t81;

    // 0x141799a10: mov r12, qword ptr [rbp - 0x108]
    r12 = v4370;

    // 0x141799a17: sub r15, r12
    r15 = t82;

    // 0x141799a1a: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4264;

    // 0x141799a2c: imul rsi, r12
    rsi = t83;

    // 0x141799a30: add r12, rdx
    r12 = v6738;

    // 0x141799a33: sub rsi, rdx
    rsi = v6756;

    // 0x141799a36: sub r15, rdx
    r15 = v6740;

    // 0x141799a3d: add r12, rsi
    r12 = v6760;

    // 0x141799a40: sub r15, rsi
    r15 = v6776;

    // 0x141799a47: add r15, r12
    r15 = v6788;

    // 0x141799a54: mov r11, qword ptr [rbp - 0x40]
    r11 = v5573;

    // 0x141799a5c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2886;

    // 0x141799a60: sub r11, rsi
    r11 = v6818;

    // 0x141799a63: imul r11, rdi
    r11 = v6826;

    // 0x141799a67: sub rdx, rsi
    rdx = v6820;

    // 0x141799a71: add rdx, r11
    rdx = v6834;

    // 0x141799a74: add rsi, rdx
    rsi = v6858;

    // 0x141799a77: mov r11, r8
    r11 = v6427;

    // 0x141799a7a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4279;

    // 0x141799a81: or rcx, r8
    rcx = v6427;

    // 0x141799a8b: add rdx, rsi
    rdx = v6866;

    // 0x141799a8e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4437;

    // 0x141799a95: mov r8, qword ptr [rbp - 0x98]
    r8 = v4513;

    // 0x141799a9c: sub rcx, r8
    rcx = v6905;

    // 0x141799aa1: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4797;

    // 0x141799aa8: or r12, qword ptr [rbp - 0xf8]
    r12 = v4768;

    // 0x141799aaf: mov r12, qword ptr [rbp - 0x68]
    r12 = v2673;

    // 0x141799ab3: mov r13, qword ptr [rbp - 0x18]
    r13 = v6507;

    // 0x141799acd: mov rax, qword ptr [rbp - 0x118]
    rax = v4329;

    // 0x141799aeb: or rbx, rdi
    rbx = v6596;

    // 0x141799aee: or rbx, r11
    rbx = v7014;

    // 0x141799af1: mov r13, r11
    r13 = v6874;

    // 0x141799af4: or rbx, rsi
    rbx = v7021;

    // 0x141799af7: imul rbx, rcx
    rbx = v6909;

    // 0x141799afb: add rbx, r8
    rbx = v7037;

    // 0x141799b10: mov r8, qword ptr [rbp - 0x20]
    r8 = v4344;

    // 0x141799b17: add r11, qword ptr [rbp - 0x38]
    r11 = t84;

    // 0x141799b3b: mov r12, qword ptr [rbp - 0x88]
    r12 = v3796;

    // 0x141799b45: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2956;

    // 0x141799b5e: sub r10d, r11d
    r10 = t85;

    // 0x141799b61: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4817;

    // 0x141799b65: imul r10d, ecx
    r10 = t85;

    // 0x141799b69: add r10d, r11d
    r10 = t86;

    // 0x141799b6e: sub ebx, r10d
    rbx = t87;

    // 0x141799b71: mov r15, qword ptr [rbp - 0x48]
    r15 = v6292;

    // 0x141799b83: sub r9d, r10d
    r9 = t88;

    // 0x141799b86: sub r9d, ebx
    r9 = t88;

    // 0x141799b99: sub r14d, r10d
    r14 = t89;

    // 0x141799b9c: sub r14d, ebx
    r14 = t89;

    // 0x141799b9f: add ebx, r10d
    rbx = t86;

    // 0x141799ba2: add r9d, 0xf468924e
    r9 = t90;

    // 0x141799ba9: mov r10d, r9d
    r10 = t90;

    // 0x141799bb0: sub r14d, r10d
    r14 = t89;

    // 0x141799bb3: sub r9d, r10d
    r9 = t90;

    // 0x141799bb6: add ebx, r10d
    rbx = t86;

    // 0x141799bbd: sub r9d, r14d
    r9 = t90;

    // 0x141799bc0: add ebx, r14d
    rbx = t86;

    // 0x141799bcb: add ebx, r9d
    rbx = t86;

    // 0x141799bce: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x141799bd9: shr r11, 0x20
    r11 = t91;

    // 0x141799be1: sub esi, r11d
    rsi = t92;

    // 0x141799be4: imul esi, ecx
    rsi = t92;

    // 0x141799be7: mov r10, rcx
    r10 = v7172;

    // 0x141799bea: add esi, r11d
    rsi = t93;

    // 0x141799bf1: sub edx, esi
    rdx = t94;

    // 0x141799bfe: sub r12d, esi
    r12 = t95;

    // 0x141799c01: sub r12d, edx
    r12 = t95;

    // 0x141799c04: add r12d, 0x2cf47e58
    r12 = t96;

    // 0x141799c13: sub edi, esi
    rdi = t97;

    // 0x141799c15: sub edi, edx
    rdi = t97;

    // 0x141799c17: sub edi, eax
    rdi = t97;

    // 0x141799c1d: sub r12d, eax
    r12 = t96;

    // 0x141799c20: sub r12d, edi
    r12 = t96;

    // 0x141799c27: add edx, esi
    rdx = t93;

    // 0x141799c29: add edx, eax
    rdx = t93;

    // 0x141799c2b: add edx, edi
    rdx = t93;

    // 0x141799c2d: add edx, r12d
    rdx = t93;

    // 0x141799c30: mov r12, r14
    r12 = v7340;

    // 0x141799c48: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4225;

    // 0x141799c53: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4385;

    // 0x141799c5a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4344;

    // 0x141799c6e: add rdx, rax
    rdx = v7571;

    // 0x141799c83: mov rcx, qword ptr [rbp - 8]
    rcx = v6058;

    // 0x141799c87: imul rax, rcx
    rax = t98;

    // 0x141799c95: imul rdx, rcx
    rdx = t99;

    // 0x141799ca3: lea rdi, [rdx + rsi]
    rdi = t100;

    // 0x141799ca7: imul rdi, r10
    rdi = v7614;

    // 0x141799cab: sub rdx, rdi
    rdx = t101;

    // 0x141799cb8: add r9, rdx
    r9 = t102;

    // 0x141799cbb: imul r9, qword ptr [rbp - 0x28]
    r9 = v7630;

    // 0x141799cc0: sub rdx, r9
    rdx = t103;

    // 0x141799ccd: add r10, rdx
    r10 = t104;

    // 0x141799cd4: sub rdx, r10
    rdx = v7642;

    // 0x141799ce1: lea r11, [rdx + r8]
    r11 = t105;

    // 0x141799cea: sub rdx, r11
    rdx = v7664;

    // 0x141799ced: add rsi, rdx
    rsi = t106;

    // 0x141799cf4: sub rdx, rsi
    rdx = v7680;

    // 0x141799cf7: add rdx, r8
    rdx = t107;

    // 0x141799cfe: add rax, r14
    rax = t108;

    // 0x141799d01: add rax, rdi
    rax = t109;

    // 0x141799d04: add rax, r9
    rax = t110;

    // 0x141799d07: add rax, r10
    rax = v7736;

    // 0x141799d0a: add rax, r11
    rax = v7744;

    // 0x141799d0d: add rax, rsi
    rax = v7752;

    // 0x141799d10: add rax, rdx
    rax = v7760;

    // 0x141799d1d: add rdx, rax
    rdx = t111;

    // 0x141799d20: add rdx, qword ptr [rbp - 0x18]
    rdx = t112;

    // 0x141799d2b: pop rbp
    rbp = v2057;

    // 0x1403c7020: mov rsp, r12
    rsp = v7532;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6679;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6808;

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
    rax = v6897;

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
    r10 = v6981;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6730;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7041;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c7030: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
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
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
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

    // 0x1403f94ed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b1201f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b1202a: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x7f3032d2d8de01209651b54c8ee8944;

    // 0x142b12040: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xe1;
    *(uint8_t*)0x7fff001fefee = 0xd7;
    *(uint8_t*)0x7fff001fefed = 0x9b;
    *(uint8_t*)0x7fff001fefec = 0xa2;
    *(uint8_t*)0x7fff001fefeb = 0x49;
    *(uint8_t*)0x7fff001fefea = 0x60;
    *(uint8_t*)0x7fff001fefe9 = 0x45;
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x141798db8: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141798de4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x38daa6d51e98c283;

    // 0x141798dea: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2841;

    // 0x141798dfa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x38daa6d51e98c284;

    // 0x141798e03: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2871;

    // 0x141798e35: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t197;
    *(uint8_t*)0x7fff001fee2e = t198;
    *(uint8_t*)0x7fff001fee2d = t199;
    *(uint8_t*)0x7fff001fee2c = t200;
    *(uint8_t*)0x7fff001fee2b = t201;
    *(uint8_t*)0x7fff001fee2a = t202;
    *(uint8_t*)0x7fff001fee29 = t203;
    *(uint64_t*)0x7fff001fee28 = v2920;

    // 0x141798e45: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeaa9054088e4ba96;

    // 0x141798e4b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2956;

    // 0x141798eb9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3087;

    // 0x141798ece: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2886;

    // 0x141798ef1: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3067;

    // 0x141798f08: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3196;

    // 0x141798f4e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x5;
    *(uint8_t*)0x7fff001fed16 = 0x81;
    *(uint8_t*)0x7fff001fed15 = 0x6b;
    *(uint8_t*)0x7fff001fed14 = 0x5d;
    *(uint8_t*)0x7fff001fed13 = 0x88;
    *(uint8_t*)0x7fff001fed12 = 0xe;
    *(uint8_t*)0x7fff001fed11 = 0x1d;
    *(uint64_t*)0x7fff001fed10 = v3283;

    // 0x141798fa3: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x141799080: cmp r12w, 7
    *(bytes<0>*)<sym> = 0x36bc;

    // 0x14179908c: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x36bc;

    // 0x1417990a3: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x1c45;

    // 0x1417990b1: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x1c45;

    // 0x141799161: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x4;
    *(uint32_t*)0x7fff001fedbc = 0x4;

    // 0x14179916d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3971;

    // 0x141799183: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbda1bd91ba5af7f;

    // 0x141799189: mov dword ptr [rbp - 0x7c], ebx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x141799196: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x9;
    *(uint8_t*)0x7fff001fed52 = 0x65;
    *(uint8_t*)0x7fff001fed51 = 0x1b;
    *(uint64_t*)0x7fff001fed50 = v3833;

    // 0x1417991c5: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0xa9;
    *(uint8_t*)0x7fff001fed4e = 0x81;
    *(uint8_t*)0x7fff001fed4d = 0x5c;
    *(uint8_t*)0x7fff001fed4c = 0xc1;
    *(uint8_t*)0x7fff001fed4b = 0x32;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xd0;
    *(uint64_t*)0x7fff001fed48 = v3898;

    // 0x1417991d9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbd2729d60385082;

    // 0x1417991e3: mov dword ptr [rbp - 0x78], r9d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x14179921d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6efca5e9860831c3;

    // 0x141799236: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4225;

    // 0x14179924b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4264;

    // 0x141799255: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4279;

    // 0x141799289: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4329;

    // 0x141799293: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x6c;
    *(uint8_t*)0x7fff001fee16 = 0xdc;
    *(uint8_t*)0x7fff001fee15 = 0xad;
    *(uint8_t*)0x7fff001fee14 = 0x1f;
    *(uint8_t*)0x7fff001fee13 = 0xb0;
    *(uint8_t*)0x7fff001fee12 = 0xbd;
    *(uint8_t*)0x7fff001fee11 = 0xba;
    *(uint64_t*)0x7fff001fee10 = v4344;

    // 0x14179929b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t204;
    *(uint8_t*)0x7fff001fed66 = t205;
    *(uint8_t*)0x7fff001fed65 = t206;
    *(uint8_t*)0x7fff001fed64 = t207;
    *(uint8_t*)0x7fff001fed63 = t208;
    *(uint8_t*)0x7fff001fed62 = t209;
    *(uint8_t*)0x7fff001fed61 = t210;
    *(uint64_t*)0x7fff001fed60 = v4357;

    // 0x1417992a6: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t211;
    *(uint8_t*)0x7fff001fed2e = t212;
    *(uint8_t*)0x7fff001fed2d = t213;
    *(uint8_t*)0x7fff001fed2c = t214;
    *(uint8_t*)0x7fff001fed2b = t215;
    *(uint8_t*)0x7fff001fed2a = t216;
    *(uint8_t*)0x7fff001fed29 = t217;
    *(uint64_t*)0x7fff001fed28 = v4370;

    // 0x1417992bb: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v4385;

    // 0x1417992c9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t218;
    *(uint8_t*)0x7fff001fed86 = t219;
    *(uint8_t*)0x7fff001fed85 = t220;
    *(uint8_t*)0x7fff001fed84 = t221;
    *(uint8_t*)0x7fff001fed83 = t222;
    *(uint8_t*)0x7fff001fed82 = t223;
    *(uint8_t*)0x7fff001fed81 = t224;
    *(uint64_t*)0x7fff001fed80 = v4398;

    // 0x1417992d7: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t225;
    *(uint8_t*)0x7fff001fed36 = t226;
    *(uint8_t*)0x7fff001fed35 = t227;
    *(uint8_t*)0x7fff001fed34 = t228;
    *(uint8_t*)0x7fff001fed33 = t229;
    *(uint8_t*)0x7fff001fed32 = t230;
    *(uint8_t*)0x7fff001fed31 = t231;
    *(uint64_t*)0x7fff001fed30 = v4411;

    // 0x1417992e5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t232;
    *(uint8_t*)0x7fff001fed5e = t233;
    *(uint8_t*)0x7fff001fed5d = t234;
    *(uint8_t*)0x7fff001fed5c = t235;
    *(uint8_t*)0x7fff001fed5b = t236;
    *(uint8_t*)0x7fff001fed5a = t237;
    *(uint8_t*)0x7fff001fed59 = t238;
    *(uint64_t*)0x7fff001fed58 = v4424;

    // 0x1417992f3: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t239;
    *(uint8_t*)0x7fff001fed26 = t240;
    *(uint8_t*)0x7fff001fed25 = t241;
    *(uint8_t*)0x7fff001fed24 = t242;
    *(uint8_t*)0x7fff001fed23 = t243;
    *(uint8_t*)0x7fff001fed22 = t244;
    *(uint8_t*)0x7fff001fed21 = t245;
    *(uint64_t*)0x7fff001fed20 = v4437;

    // 0x14179937d: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4513;

    // 0x1417993b3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x11;
    *(uint8_t*)0x7fff001fed7e = 0xbb;
    *(uint8_t*)0x7fff001fed7d = 0x58;
    *(uint8_t*)0x7fff001fed7c = 0x3d;
    *(uint8_t*)0x7fff001fed7b = 0x1e;
    *(uint8_t*)0x7fff001fed7a = 0xd2;
    *(uint8_t*)0x7fff001fed79 = 0x34;
    *(uint64_t*)0x7fff001fed78 = v4569;

    // 0x14179942d: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4768;

    // 0x141799443: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4797;

    // 0x141799451: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4817;

    // 0x14179948b: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xeaa9054088e4ba95;

    // 0x141799491: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xe1;
    *(uint8_t*)0x7fff001fedae = 0xd7;
    *(uint8_t*)0x7fff001fedad = 0x9b;
    *(uint8_t*)0x7fff001fedac = 0xa2;
    *(uint8_t*)0x7fff001fedab = 0x49;
    *(uint8_t*)0x7fff001fedaa = 0x60;
    *(uint8_t*)0x7fff001feda9 = 0x45;
    *(uint64_t*)0x7fff001feda8 = v3796;

    // 0x14179949c: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4908;

    // 0x141799500: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5044;

    // 0x14179951a: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5079;

    // 0x14179956d: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x14179957c: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141799582: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x3c25bf;

    // 0x1417995d8: cmp qword ptr [rbp - 0x38], r15
    *(bytes<0>*)<sym> = v5044;

    // 0x1417995e0: cmp rsi, r15
    *(bytes<0>*)<sym> = v5106;

    // 0x1417995fb: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141799609: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14179961e: cmp r11d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x2fb13b;

    // 0x141799641: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x22;
    *(uint8_t*)0x7fff001fedf6 = 0xc6;
    *(uint8_t*)0x7fff001fedf5 = 0xbb;
    *(uint8_t*)0x7fff001fedf4 = 0xec;
    *(uint8_t*)0x7fff001fedf3 = 0x4e;
    *(uint8_t*)0x7fff001fedf2 = 0xfc;
    *(uint8_t*)0x7fff001fedf1 = 0x25;
    *(uint64_t*)0x7fff001fedf0 = v5573;

    // 0x141799755: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t246;
    *(uint8_t*)0x7fff001fedfe = t247;
    *(uint8_t*)0x7fff001fedfd = t248;
    *(uint8_t*)0x7fff001fedfc = t249;
    *(uint8_t*)0x7fff001fedfb = t250;
    *(uint8_t*)0x7fff001fedfa = t251;
    *(uint8_t*)0x7fff001fedf9 = t252;
    *(uint64_t*)0x7fff001fedf8 = v5883;

    // 0x14179979d: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001ff00f = 0x22;
    *(uint8_t*)0x7fff001ff00e = 0xc6;
    *(uint8_t*)0x7fff001ff00d = 0xbb;
    *(uint8_t*)0x7fff001ff00c = 0xec;
    *(uint8_t*)0x7fff001ff00b = 0x4e;
    *(uint8_t*)0x7fff001ff00a = 0xfc;
    *(uint8_t*)0x7fff001ff009 = 0x25;
    *(uint64_t*)0x7fff001ff008 = v5637;

    // 0x1417997b7: cmp r8, rax
    *(bytes<0>*)<sym> = t253;

    // 0x1417997e6: and edx, ebx
    *(bytes<0>*)<sym> = t254;

    // 0x1417997e8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t255;
    *(uint8_t*)0x7fff001fee2e = t256;
    *(uint8_t*)0x7fff001fee2d = t257;
    *(uint8_t*)0x7fff001fee2c = t258;
    *(uint8_t*)0x7fff001fee2b = t259;
    *(uint8_t*)0x7fff001fee2a = t260;
    *(uint8_t*)0x7fff001fee29 = t261;
    *(uint64_t*)0x7fff001fee28 = v6058;

    // 0x141799833: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6147;

    // 0x141799909: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x97;
    *(uint8_t*)0x7fff001fede6 = 0x2b;
    *(uint8_t*)0x7fff001fede5 = 0xca;
    *(uint8_t*)0x7fff001fede4 = 0x78;
    *(uint8_t*)0x7fff001fede3 = 0x79;
    *(uint8_t*)0x7fff001fede2 = 0xde;
    *(uint8_t*)0x7fff001fede1 = 0x90;
    *(uint64_t*)0x7fff001fede0 = v6383;

    // 0x14179995f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t262;
    *(uint8_t*)0x7fff001fee1e = t263;
    *(uint8_t*)0x7fff001fee1d = t264;
    *(uint8_t*)0x7fff001fee1c = t265;
    *(uint8_t*)0x7fff001fee1b = t266;
    *(uint8_t*)0x7fff001fee1a = t267;
    *(uint8_t*)0x7fff001fee19 = t268;
    *(uint64_t*)0x7fff001fee18 = v6507;

    // 0x1417999c1: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6292;

    // 0x141799ab7: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t269;
    *(uint8_t*)0x7fff001fee46 = t270;
    *(uint8_t*)0x7fff001fee45 = t271;
    *(uint8_t*)0x7fff001fee44 = t272;
    *(uint8_t*)0x7fff001fee43 = t273;
    *(uint8_t*)0x7fff001fee42 = t274;
    *(uint8_t*)0x7fff001fee41 = t275;
    *(uint64_t*)0x7fff001fee40 = v6935;

    // 0x141799abb: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
    *(uint64_t*)0x7fff001fee48 = v6679;

    // 0x141799ac0: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t283;
    *(uint8_t*)0x7fff001fee76 = t284;
    *(uint8_t*)0x7fff001fee75 = t285;
    *(uint8_t*)0x7fff001fee74 = t286;
    *(uint8_t*)0x7fff001fee73 = t287;
    *(uint8_t*)0x7fff001fee72 = t288;
    *(uint8_t*)0x7fff001fee71 = t289;
    *(uint64_t*)0x7fff001fee70 = v6808;

    // 0x141799ac5: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x22;
    *(uint8_t*)0x7fff001fef36 = 0xc6;
    *(uint8_t*)0x7fff001fef35 = 0xbb;
    *(uint8_t*)0x7fff001fef34 = 0xec;
    *(uint8_t*)0x7fff001fef33 = 0x4e;
    *(uint8_t*)0x7fff001fef32 = 0xfc;
    *(uint8_t*)0x7fff001fef31 = 0x25;
    *(uint64_t*)0x7fff001fef30 = v6897;

    // 0x141799ad4: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6981;

    // 0x141799adc: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t290;
    *(uint8_t*)0x7fff001fef96 = t291;
    *(uint8_t*)0x7fff001fef95 = t292;
    *(uint8_t*)0x7fff001fef94 = t293;
    *(uint8_t*)0x7fff001fef93 = t294;
    *(uint8_t*)0x7fff001fef92 = t295;
    *(uint8_t*)0x7fff001fef91 = t296;
    *(uint64_t*)0x7fff001fef90 = v6730;

    // 0x141799afe: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t297;
    *(uint8_t*)0x7fff001fefb6 = t298;
    *(uint8_t*)0x7fff001fefb5 = t299;
    *(uint8_t*)0x7fff001fefb4 = t300;
    *(uint8_t*)0x7fff001fefb3 = t301;
    *(uint8_t*)0x7fff001fefb2 = t302;
    *(uint8_t*)0x7fff001fefb1 = t303;
    *(uint64_t*)0x7fff001fefb0 = v7041;

    // 0x141799b58: mov dword ptr [rbp - 0xc], ecx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x141799b5e: sub r10d, r11d
    *(bytes<0>*)<sym> = t304;

    // 0x141799b69: add r10d, r11d
    *(bytes<0>*)<sym> = t305;

    // 0x141799b6e: sub ebx, r10d
    *(bytes<0>*)<sym> = t306;

    // 0x141799b83: sub r9d, r10d
    *(bytes<0>*)<sym> = t307;

    // 0x141799b99: sub r14d, r10d
    *(bytes<0>*)<sym> = t308;

    // 0x141799ba2: add r9d, 0xf468924e
    *(bytes<0>*)<sym> = t309;

    // 0x141799bd2: mov dword ptr [r14 + 0x198], ebx
    *(uint8_t*)0x7fff001fefdb = t310;
    *(uint8_t*)0x7fff001fefda = t311;
    *(uint8_t*)0x7fff001fefd9 = t312;
    *(uint32_t*)0x7fff001fefd8 = v7178;

    // 0x141799be1: sub esi, r11d
    *(bytes<0>*)<sym> = t313;

    // 0x141799bea: add esi, r11d
    *(bytes<0>*)<sym> = t314;

    // 0x141799bf1: sub edx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x141799bfe: sub r12d, esi
    *(bytes<0>*)<sym> = t316;

    // 0x141799c04: add r12d, 0x2cf47e58
    *(bytes<0>*)<sym> = t317;

    // 0x141799c13: sub edi, esi
    *(bytes<0>*)<sym> = t318;

    // 0x141799c33: mov dword ptr [r14 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t319;
    *(uint8_t*)0x7fff001fefde = t320;
    *(uint8_t*)0x7fff001fefdd = t321;
    *(uint8_t*)0x7fff001fefdc = t322;
    *(uint32_t*)0x7fff001fefdc = v7378;

    // 0x141799c71: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x49;
    *(uint8_t*)0x7fff001fefe1 = 0x7;
    *(uint64_t*)0x7fff001fefe0 = v7579;

    // 0x1403c7023: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1403c7028;

    // 0x1403c7030: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x1403c7034;

    // 0x22c6bbec4efc3ce7: add byte ptr [rax], al
    *(uint8_t*)0x22c6bbec4efc25bf = 0x2b;
```
