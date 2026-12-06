# Devirtualized pseudocode — chain driver_14047d6b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047d6b8` |
| seed | `0x26cb0f43642838b6` |
| insns_emulated | `3445` |
| expected_insns | `752` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x332b9fbab053f12c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 753 |
| raw mem_writes | 6172 |
| stmts after lifting | 1809 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x332b9fbab053dcdc
   rcx = 0x6bcd5ec1f8c399fe
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x332b9fbab053f12e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v2937 ^ v2055)
    t3 = (v3197 ^ v3195)
    t4 = (v3201 * v3195)
    t5 = (v3212 >> 0x3c)
    t6 = (v3221 >> 0x20)
    t7 = (v3223 >> (zext<64>(extract<7:0>(v3214)) & 0x3f))
    t8 = (v3239 ^ v3237)
    t9 = (v3241 * v3237)
   t10 = (v3252 >> 0x3c)
   t11 = (v3261 >> 0x20)
   t12 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
   t13 = (v3230 ^ v3208)
   t14 = (v3277 * v3195)
   t15 = (v3270 ^ v3248)
   t16 = (v3288 * v3237)
   t17 = (v3295 ^ v3284)
   t18 = (v3306 + v3299)
   t19 = (v3318 ^ v3316)
   t20 = (v3320 * v3316)
   t21 = (v3331 >> 0x3c)
   t22 = (v3340 >> 0x20)
   t23 = (v3342 >> (zext<64>(extract<7:0>(v3333)) & 0x3f))
   t24 = (v3349 ^ v3327)
   t25 = (v3356 * v3316)
   t26 = (v3363 ^ v3284)
   t27 = (v3374 ^ v3367)
   t28 = (v3385 ^ v3383)
   t29 = (v3398 * v3383)
   t30 = (v3409 >> 0x3c)
   t31 = (v3418 >> 0x20)
   t32 = (v3420 >> (zext<64>(extract<7:0>(v3411)) & 0x3f))
   t33 = (v3427 ^ v3405)
   t34 = (v3434 * v3383)
   t35 = (v3441 ^ v3284)
   t36 = (v3452 ^ v3445)
   t37 = (v3454 | v3376)
   t38 = concat(0x0, ((v3473 == 1) ? 0x1 : 0x0))
   t39 = (v3479 ^ v3477)
   t40 = (v3481 * v3477)
   t41 = (v3492 >> 0x3c)
   t42 = (v3501 >> 0x20)
   t43 = (v3503 >> (zext<64>(extract<7:0>(v3494)) & 0x3f))
   t44 = (v3510 ^ v3488)
   t45 = (v3517 * v3477)
   t46 = (v3524 ^ v3284)
   t47 = concat(0x0, ((v3543 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3620)
   t49 = (v3628 * v3308)
   t50 = (v3865 - v3674)
   t51 = (v3880 + 0x45788)
   t52 = (v3867 + v3896)
   t53 = (v4099 - v4097)
   t54 = (v4149 + v4101)
   t55 = concat(extract<63:8>(v4151), 0x1)
   t56 = (v4340 - v4332)
   t57 = (v4550 - v4332)
   t58 = (v4552 - v4363)
   t59 = (v4568 + v4560)
   t60 = (v4622 + v4332)
   t61 = (v4643 - v4635)
   t62 = (v4999 - v4332)
   t63 = (v5001 - v4363)
   t64 = (v5017 - v4833)
   t65 = (v5033 + v5025)
   t66 = (v5043 + v5045)
   t67 = (v3896 + v5047)
   t68 = (v5074 + v4622)
   t69 = (v5082 + v4833)
   t70 = (v5098 + v5090)
   t71 = zext<?>(v5183)
   t72 = (v5191 - v5184)
   t73 = (v5230 - v5184)
   t74 = (v5184 + v5226)
   t75 = (v5232 - v5226)
   t76 = (v5193 - v5226)
   t77 = (v5240 + v5264)
   t78 = (v5276 - v5264)
   t79 = (v5521 >> 0xc)
   t80 = (v5545 - v5523)
   t81 = (v5523 + v5557)
   t82 = (v5547 - v5557)
   t83 = (v5747 - v5813)
   t84 = (v5813 + v5825)
   t85 = (v5754 - v5825)
   t86 = (v5883 - v5881)
   t87 = (v5885 - v5874)
   t88 = (v5903 + v5901)
   t89 = (v5981 - v5977)
   t90 = (v5969 - v5977)
   t91 = (v5989 + v6013)
   t92 = (v6005 - v6013)
   t93 = (v4543 - v3674)
   t94 = (v6232 - v6240)
   t95 = (v6250 + v6242)
   t96 = (v6260 + v6240)
   t97 = (v6270 + v6262)
   t98 = (v6473 + v5125)
   t99 = (v6657 * v6655)
  t100 = (v6663 >> 0x20)
  t101 = (v6672 >> 0x3c)
  t102 = (v6665 >> (zext<64>(extract<7:0>(v6674)) & 0x3f))
  t103 = (v6681 ^ v6659)
  t104 = (v6688 * v6655)
  t105 = (v6695 ^ v6651)
  t106 = (v6719 * v6699)
  t107 = (v6725 ^ v6651)
  t108 = (v6727 ^ v6721)
  t109 = (v6699 * v6653)
  t110 = (v6745 - v6741)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2050)
  t119 = extract<55:48>(v2050)
  t120 = extract<47:40>(v2050)
  t121 = extract<39:32>(v2050)
  t122 = extract<31:24>(v2050)
  t123 = extract<23:16>(v2050)
  t124 = extract<15:8>(v2050)
  t125 = extract<63:56>(v2054)
  t126 = extract<55:48>(v2054)
  t127 = extract<47:40>(v2054)
  t128 = extract<39:32>(v2054)
  t129 = extract<31:24>(v2054)
  t130 = extract<23:16>(v2054)
  t131 = extract<15:8>(v2054)
  t132 = extract<63:56>(v2058)
  t133 = extract<55:48>(v2058)
  t134 = extract<47:40>(v2058)
  t135 = extract<39:32>(v2058)
  t136 = extract<31:24>(v2058)
  t137 = extract<23:16>(v2058)
  t138 = extract<15:8>(v2058)
  t139 = extract<63:56>(v2056)
  t140 = extract<55:48>(v2056)
  t141 = extract<47:40>(v2056)
  t142 = extract<39:32>(v2056)
  t143 = extract<31:24>(v2056)
  t144 = extract<23:16>(v2056)
  t145 = extract<15:8>(v2056)
  t146 = extract<63:56>(v2051)
  t147 = extract<55:48>(v2051)
  t148 = extract<47:40>(v2051)
  t149 = extract<39:32>(v2051)
  t150 = extract<31:24>(v2051)
  t151 = extract<23:16>(v2051)
  t152 = extract<15:8>(v2051)
  t153 = extract<63:56>(v2053)
  t154 = extract<55:48>(v2053)
  t155 = extract<47:40>(v2053)
  t156 = extract<39:32>(v2053)
  t157 = extract<31:24>(v2053)
  t158 = extract<23:16>(v2053)
  t159 = extract<15:8>(v2053)
  t160 = extract<63:56>(v2055)
  t161 = extract<55:48>(v2055)
  t162 = extract<47:40>(v2055)
  t163 = extract<39:32>(v2055)
  t164 = extract<31:24>(v2055)
  t165 = extract<23:16>(v2055)
  t166 = extract<15:8>(v2055)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2403)
  t175 = extract<55:48>(v2403)
  t176 = extract<47:40>(v2403)
  t177 = extract<39:32>(v2403)
  t178 = extract<31:24>(v2403)
  t179 = extract<23:16>(v2403)
  t180 = extract<15:8>(v2403)
  t181 = extract<63:56>(v2059)
  t182 = extract<55:48>(v2059)
  t183 = extract<47:40>(v2059)
  t184 = extract<39:32>(v2059)
  t185 = extract<31:24>(v2059)
  t186 = extract<23:16>(v2059)
  t187 = extract<15:8>(v2059)
  t188 = extract<63:56>(v2049)
  t189 = extract<55:48>(v2049)
  t190 = extract<47:40>(v2049)
  t191 = extract<39:32>(v2049)
  t192 = extract<31:24>(v2049)
  t193 = extract<23:16>(v2049)
  t194 = extract<15:8>(v2049)
  t195 = extract<63:56>(v2945)
  t196 = extract<55:48>(v2945)
  t197 = extract<47:40>(v2945)
  t198 = extract<39:32>(v2945)
  t199 = extract<31:24>(v2945)
  t200 = extract<23:16>(v2945)
  t201 = extract<15:8>(v2945)
  t202 = extract<63:56>(v3199)
  t203 = extract<55:48>(v3199)
  t204 = extract<47:40>(v3199)
  t205 = extract<39:32>(v3199)
  t206 = extract<31:24>(v3199)
  t207 = extract<23:16>(v3199)
  t208 = extract<15:8>(v3199)
  t209 = (v3528 - v3535)
  t210 = extract<63:56>(v3558)
  t211 = extract<55:48>(v3558)
  t212 = extract<47:40>(v3558)
  t213 = extract<39:32>(v3558)
  t214 = extract<31:24>(v3558)
  t215 = extract<23:16>(v3558)
  t216 = extract<15:8>(v3558)
  t217 = extract<63:56>(v3571)
  t218 = extract<55:48>(v3571)
  t219 = extract<47:40>(v3571)
  t220 = extract<39:32>(v3571)
  t221 = extract<31:24>(v3571)
  t222 = extract<23:16>(v3571)
  t223 = extract<15:8>(v3571)
  t224 = extract<63:56>(v3586)
  t225 = extract<55:48>(v3586)
  t226 = extract<47:40>(v3586)
  t227 = extract<39:32>(v3586)
  t228 = extract<31:24>(v3586)
  t229 = extract<23:16>(v3586)
  t230 = extract<15:8>(v3586)
  t231 = extract<63:56>(v3599)
  t232 = extract<55:48>(v3599)
  t233 = extract<47:40>(v3599)
  t234 = extract<39:32>(v3599)
  t235 = extract<31:24>(v3599)
  t236 = extract<23:16>(v3599)
  t237 = extract<15:8>(v3599)
  t238 = (extract<31:0>(v3618) & extract<31:0>(v3475))
  t239 = extract<63:56>(v3674)
  t240 = extract<55:48>(v3674)
  t241 = extract<47:40>(v3674)
  t242 = extract<39:32>(v3674)
  t243 = extract<31:24>(v3674)
  t244 = extract<23:16>(v3674)
  t245 = extract<15:8>(v3674)
  t246 = extract<63:56>(v4622)
  t247 = extract<55:48>(v4622)
  t248 = extract<47:40>(v4622)
  t249 = extract<39:32>(v4622)
  t250 = extract<31:24>(v4622)
  t251 = extract<23:16>(v4622)
  t252 = extract<15:8>(v4622)
  t253 = extract<63:56>(v5047)
  t254 = extract<55:48>(v5047)
  t255 = extract<47:40>(v5047)
  t256 = extract<39:32>(v5047)
  t257 = extract<31:24>(v5047)
  t258 = extract<23:16>(v5047)
  t259 = extract<15:8>(v5047)
  t260 = extract<63:56>(v5125)
  t261 = extract<55:48>(v5125)
  t262 = extract<47:40>(v5125)
  t263 = extract<39:32>(v5125)
  t264 = extract<31:24>(v5125)
  t265 = extract<23:16>(v5125)
  t266 = extract<15:8>(v5125)
  t267 = (0x9fd9a797 & extract<31:0>(v3586))
  t268 = extract<63:56>(v5133)
  t269 = extract<55:48>(v5133)
  t270 = extract<47:40>(v5133)
  t271 = extract<39:32>(v5133)
  t272 = extract<31:24>(v5133)
  t273 = extract<23:16>(v5133)
  t274 = extract<15:8>(v5133)
  t275 = extract<63:56>(v5290)
  t276 = extract<55:48>(v5290)
  t277 = extract<47:40>(v5290)
  t278 = extract<39:32>(v5290)
  t279 = extract<31:24>(v5290)
  t280 = extract<23:16>(v5290)
  t281 = extract<15:8>(v5290)
  t282 = extract<63:56>(v5561)
  t283 = extract<55:48>(v5561)
  t284 = extract<47:40>(v5561)
  t285 = extract<39:32>(v5561)
  t286 = extract<31:24>(v5561)
  t287 = extract<23:16>(v5561)
  t288 = extract<15:8>(v5561)
  t289 = extract<63:56>(v5849)
  t290 = extract<55:48>(v5849)
  t291 = extract<47:40>(v5849)
  t292 = extract<39:32>(v5849)
  t293 = extract<31:24>(v5849)
  t294 = extract<23:16>(v5849)
  t295 = extract<15:8>(v5849)
  t296 = extract<63:56>(v6037)
  t297 = extract<55:48>(v6037)
  t298 = extract<47:40>(v6037)
  t299 = extract<39:32>(v6037)
  t300 = extract<31:24>(v6037)
  t301 = extract<23:16>(v6037)
  t302 = extract<15:8>(v6037)
  t303 = extract<63:56>(v6286)
  t304 = extract<55:48>(v6286)
  t305 = extract<47:40>(v6286)
  t306 = extract<39:32>(v6286)
  t307 = extract<31:24>(v6286)
  t308 = extract<23:16>(v6286)
  t309 = extract<15:8>(v6286)
  t310 = extract<63:56>(v6535)
  t311 = extract<55:48>(v6535)
  t312 = extract<47:40>(v6535)
  t313 = extract<39:32>(v6535)
  t314 = extract<31:24>(v6535)
  t315 = extract<23:16>(v6535)
  t316 = extract<15:8>(v6535)
  t317 = extract<63:56>(v6567)
  t318 = extract<55:48>(v6567)
  t319 = extract<47:40>(v6567)
  t320 = extract<39:32>(v6567)
  t321 = extract<31:24>(v6567)
  t322 = extract<23:16>(v6567)
  t323 = extract<15:8>(v6567)
  t324 = extract<63:56>(v6565)
  t325 = extract<55:48>(v6565)
  t326 = extract<47:40>(v6565)
  t327 = extract<39:32>(v6565)
  t328 = extract<31:24>(v6565)
  t329 = extract<23:16>(v6565)
  t330 = extract<15:8>(v6565)
  t331 = extract<63:56>(v6521)
  t332 = extract<55:48>(v6521)
  t333 = extract<47:40>(v6521)
  t334 = extract<39:32>(v6521)
  t335 = extract<31:24>(v6521)
  t336 = extract<23:16>(v6521)
  t337 = extract<15:8>(v6521)
  t338 = extract<7:0>(v6747)
  t339 = (0x2 * extract<7:0>(v6747))
  t340 = (0x3 * extract<7:0>(v6747))
  t341 = (0x4 * extract<7:0>(v6747))
  t342 = (0x5 * extract<7:0>(v6747))
  t343 = (0x6 * extract<7:0>(v6747))
  t344 = (0x7 * extract<7:0>(v6747))
  t345 = (0x8 * extract<7:0>(v6747))
  t346 = (0x9 * extract<7:0>(v6747))
  t347 = (0xa * extract<7:0>(v6747))
  t348 = (0xb * extract<7:0>(v6747))
  t349 = (0xc * extract<7:0>(v6747))
  t350 = (0xd * extract<7:0>(v6747))
  t351 = (0xe * extract<7:0>(v6747))
  t352 = (0xf * extract<7:0>(v6747))
  t353 = (0x10 * extract<7:0>(v6747))
  t354 = (0x11 * extract<7:0>(v6747))
  t355 = (0x12 * extract<7:0>(v6747))
  t356 = (0x13 * extract<7:0>(v6747))
  t357 = (0x14 * extract<7:0>(v6747))
  t358 = (0x15 * extract<7:0>(v6747))
  t359 = (0x16 * extract<7:0>(v6747))
  t360 = (0x17 * extract<7:0>(v6747))
  t361 = (0x18 * extract<7:0>(v6747))
  t362 = (0x19 * extract<7:0>(v6747))
  t363 = (0x1a * extract<7:0>(v6747))
  t364 = (0x1b * extract<7:0>(v6747))
  t365 = (0x1c * extract<7:0>(v6747))
  t366 = (0x1d * extract<7:0>(v6747))
  t367 = (0x1e * extract<7:0>(v6747))
  t368 = (0x1f * extract<7:0>(v6747))
  t369 = (0x20 * extract<7:0>(v6747))
  t370 = (0x21 * extract<7:0>(v6747))
  t371 = (0x22 * extract<7:0>(v6747))
  t372 = (0x23 * extract<7:0>(v6747))
  t373 = (0x24 * extract<7:0>(v6747))
  t374 = (0x25 * extract<7:0>(v6747))
  t375 = (0x26 * extract<7:0>(v6747))
  t376 = (0x27 * extract<7:0>(v6747))
  t377 = (0x28 * extract<7:0>(v6747))
  t378 = (0x29 * extract<7:0>(v6747))
  t379 = (0x2a * extract<7:0>(v6747))
  t380 = (0x2b * extract<7:0>(v6747))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d2a456: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14236d413: mov rbp, rsp
    rbp = v2770;

    // 0x14236d41d: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14236d425: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14236d444: mov rdx, rcx
    rdx = v2807;

    // 0x14236d464: seta bl
    rbx = t1;

    // 0x14236d496: imul rsi, rdi
    rsi = v2827;

    // 0x14236d4c1: xor rsi, qword ptr [r12 + 0x100]
    rsi = t2;

    // 0x14236d4ea: imul rdx, rdi
    rdx = v2982;

    // 0x14236d512: mov rdi, rsi
    rdi = v3025;

    // 0x14236d535: imul rsi, rdi
    rsi = v3056;

    // 0x14236d570: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14236d58f: imul rsi, rdi
    rsi = v3131;

    // 0x14236d59a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14236d5a9: mov rdi, rcx
    rdi = v3193;

    // 0x14236d5ac: mov r9, rcx
    r9 = v3193;

    // 0x14236d5af: xor rdi, rdx
    rdi = t3;

    // 0x14236d5b2: imul rdi, rdx
    rdi = t4;

    // 0x14236d5b6: mov rcx, rdi
    rcx = v3208;

    // 0x14236d5b9: shr rcx, 0x3c
    rcx = t5;

    // 0x14236d5bd: mov rsi, rdi
    rsi = v3208;

    // 0x14236d5c0: shr rsi, 0x20
    rsi = t6;

    // 0x14236d5c4: shr rsi, cl
    rsi = t7;

    // 0x14236d5d1: mov r14, r9
    r14 = v3199;

    // 0x14236d5d4: xor r14, r8
    r14 = t8;

    // 0x14236d5d7: imul r14, r8
    r14 = t9;

    // 0x14236d5db: mov rcx, r14
    rcx = v3248;

    // 0x14236d5de: shr rcx, 0x3c
    rcx = t10;

    // 0x14236d5e2: mov r15, r14
    r15 = v3248;

    // 0x14236d5e5: shr r15, 0x20
    r15 = t11;

    // 0x14236d5e9: shr r15, cl
    r15 = t12;

    // 0x14236d5ec: xor rsi, rdi
    rsi = t13;

    // 0x14236d5ef: imul rsi, rdx
    rsi = t14;

    // 0x14236d5f3: xor r15, r14
    r15 = t15;

    // 0x14236d5f6: imul r15, r8
    r15 = t16;

    // 0x14236d5fa: xor r15, rsi
    r15 = t17;

    // 0x14236d607: add rdx, r15
    rdx = t18;

    // 0x14236d614: mov r8, r9
    r8 = v3199;

    // 0x14236d617: xor r8, rdi
    r8 = t19;

    // 0x14236d61a: imul r8, rdi
    r8 = t20;

    // 0x14236d61e: mov rcx, r8
    rcx = v3327;

    // 0x14236d621: shr rcx, 0x3c
    rcx = t21;

    // 0x14236d625: mov r14, r8
    r14 = v3327;

    // 0x14236d628: shr r14, 0x20
    r14 = t22;

    // 0x14236d62c: shr r14, cl
    r14 = t23;

    // 0x14236d62f: xor r14, r8
    r14 = t24;

    // 0x14236d632: imul r14, rdi
    r14 = t25;

    // 0x14236d636: xor r14, rsi
    r14 = t26;

    // 0x14236d643: xor r8, r14
    r8 = t27;

    // 0x14236d650: mov r14, r9
    r14 = v3199;

    // 0x14236d65a: xor r14, rdi
    r14 = t28;

    // 0x14236d65d: imul r14, rdi
    r14 = t29;

    // 0x14236d661: mov rcx, r14
    rcx = v3405;

    // 0x14236d664: shr rcx, 0x3c
    rcx = t30;

    // 0x14236d668: mov r15, r14
    r15 = v3405;

    // 0x14236d66b: shr r15, 0x20
    r15 = t31;

    // 0x14236d66f: shr r15, cl
    r15 = t32;

    // 0x14236d672: xor r15, r14
    r15 = t33;

    // 0x14236d675: imul r15, rdi
    r15 = t34;

    // 0x14236d679: xor r15, rsi
    r15 = t35;

    // 0x14236d686: xor rcx, r15
    rcx = t36;

    // 0x14236d68b: or rcx, r8
    rcx = t37;

    // 0x14236d68e: sete dil
    rdi = t38;

    // 0x14236d69c: mov r14, r9
    r14 = v3199;

    // 0x14236d69f: xor r14, r8
    r14 = t39;

    // 0x14236d6a2: imul r14, r8
    r14 = t40;

    // 0x14236d6a6: mov rcx, r14
    rcx = v3488;

    // 0x14236d6a9: shr rcx, 0x3c
    rcx = t41;

    // 0x14236d6ad: mov r15, r14
    r15 = v3488;

    // 0x14236d6b0: shr r15, 0x20
    r15 = t42;

    // 0x14236d6b4: shr r15, cl
    r15 = t43;

    // 0x14236d6b7: xor r15, r14
    r15 = t44;

    // 0x14236d6ba: imul r15, r8
    r15 = t45;

    // 0x14236d6be: xor r15, rsi
    r15 = t46;

    // 0x14236d6ce: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14236d6d6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14236d6e2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14236d6ee: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14236d6f6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14236d702: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14236d724: sete al
    rax = t47;

    // 0x14236d727: and eax, edi
    rax = t48;

    // 0x14236d729: mov r8, rax
    r8 = v3621;

    // 0x14236d736: mov rdi, r9
    rdi = v3614;

    // 0x14236d739: xor rdi, rsi
    rdi = v3630;

    // 0x14236d740: mov rcx, rdi
    rcx = v3641;

    // 0x14236d747: mov rax, rdi
    rax = v3641;

    // 0x14236d751: imul r8, rdx
    r8 = t49;

    // 0x14236d755: mov r14, r8
    r14 = v3670;

    // 0x14236d769: mov rsi, r9
    rsi = v3614;

    // 0x14236d76c: xor rsi, rdx
    rsi = v3687;

    // 0x14236d773: mov rcx, rsi
    rcx = v3698;

    // 0x14236d77a: mov rdi, rsi
    rdi = v3698;

    // 0x14236d7a5: mov rdi, r9
    rdi = v3614;

    // 0x14236d7a8: xor rdi, rsi
    rdi = v3754;

    // 0x14236d7af: mov rcx, rdi
    rcx = v3765;

    // 0x14236d7b6: mov r8, rdi
    r8 = v3765;

    // 0x14236d7fd: mov r15, r14
    r15 = v3674;

    // 0x14236d804: sub rdi, r14
    rdi = t50;

    // 0x14236d807: add rdi, 0x45788
    rdi = t51;

    // 0x14236d80e: imul rdi, rsi
    rdi = v3888;

    // 0x14236d829: mov r8, r9
    r8 = v3614;

    // 0x14236d82c: xor r8, rsi
    r8 = v3909;

    // 0x14236d833: mov rcx, r8
    rcx = v3931;

    // 0x14236d83a: mov r14, r8
    r14 = v3931;

    // 0x14236d863: mov r8, rdx
    r8 = v4002;

    // 0x14236d870: mov rsi, r9
    rsi = v3614;

    // 0x14236d873: xor rsi, rdx
    rsi = v4006;

    // 0x14236d87a: mov rcx, rsi
    rcx = v4017;

    // 0x14236d881: mov r9, rsi
    r9 = v4017;

    // 0x14236d892: mov r10, r8
    r10 = v4048;

    // 0x14236d8aa: lea r14, [r15 + rdi]
    r14 = t52;

    // 0x14236d8ae: mov rdx, r9
    rdx = v4079;

    // 0x14236d8b1: sub rdx, r14
    rdx = t53;

    // 0x14236d8be: mov r8, r11
    r8 = v3584;

    // 0x14236d8c1: xor r8, rsi
    r8 = v4109;

    // 0x14236d8c8: mov rcx, r8
    rcx = v4120;

    // 0x14236d8cf: mov rax, r8
    rax = v4120;

    // 0x14236d8e3: add r9, rdx
    r9 = t54;

    // 0x14236d8f7: mov r8, r11
    r8 = v3584;

    // 0x14236d8fa: xor r8, rsi
    r8 = v4170;

    // 0x14236d901: mov rcx, r8
    rcx = v4181;

    // 0x14236d908: mov rdx, r8
    rdx = v4181;

    // 0x14236d926: mov r8, r11
    r8 = v3584;

    // 0x14236d929: xor r8, rsi
    r8 = v4228;

    // 0x14236d930: mov rcx, r8
    rcx = v4239;

    // 0x14236d937: mov r13, r8
    r13 = v4239;

    // 0x14236d965: mov r8, r9
    r8 = v4151;

    // 0x14236d970: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2794;

    // 0x14236d974: mov r9b, byte ptr [rbp - 0x18]
    r9 = t55;

    // 0x14236d97b: add r14, r8
    r14 = v4097;

    // 0x14236d988: sub r8, r14
    r8 = t56;

    // 0x14236d993: imul r8, rsi
    r8 = v4342;

    // 0x14236d9a7: mov r15, r11
    r15 = v3584;

    // 0x14236d9aa: xor r15, rsi
    r15 = v4376;

    // 0x14236d9b1: mov rcx, r15
    rcx = v4387;

    // 0x14236d9b8: mov r13, r15
    r13 = v4387;

    // 0x14236d9cc: mov r10, qword ptr [rbp - 0x10]
    r10 = v3174;

    // 0x14236d9fc: mov rbx, rsi
    rbx = v4472;

    // 0x14236da0d: mov rsi, r11
    rsi = v3584;

    // 0x14236da10: xor rsi, rdx
    rsi = v4492;

    // 0x14236da17: mov rcx, rsi
    rcx = v4503;

    // 0x14236da1e: mov r10, rsi
    r10 = v4503;

    // 0x14236da32: mov rax, r10
    rax = v4543;

    // 0x14236da35: sub rax, r14
    rax = t57;

    // 0x14236da38: sub rax, r8
    rax = t58;

    // 0x14236da45: add r13, rax
    r13 = t59;

    // 0x14236da52: mov r9, r11
    r9 = v3584;

    // 0x14236da55: xor r9, rdx
    r9 = v4578;

    // 0x14236da5c: mov rcx, r9
    rcx = v4589;

    // 0x14236da63: mov rax, r9
    rax = v4589;

    // 0x14236da71: lea rcx, [r8 + r13]
    rcx = v4363;

    // 0x14236da79: add rcx, r14
    rcx = t60;

    // 0x14236da86: sub rsi, rcx
    rsi = t61;

    // 0x14236da9a: mov r9, r11
    r9 = v3584;

    // 0x14236da9d: xor r9, rdx
    r9 = v4664;

    // 0x14236daa4: mov rcx, r9
    rcx = v4675;

    // 0x14236daab: mov r15, r9
    r15 = v4675;

    // 0x14236dada: mov r12, r11
    r12 = v3584;

    // 0x14236dadd: xor r12, r9
    r12 = v4731;

    // 0x14236dae4: mov rcx, r12
    rcx = v4753;

    // 0x14236daeb: mov r15, r12
    r15 = v4753;

    // 0x14236db0c: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x14236db10: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3027;

    // 0x14236db1f: imul rsi, r9
    rsi = v4645;

    // 0x14236db35: mov r15, r11
    r15 = v3584;

    // 0x14236db38: xor r15, r9
    r15 = v4853;

    // 0x14236db3f: mov rcx, r15
    rcx = v4864;

    // 0x14236db46: mov r12, r15
    r12 = v4864;

    // 0x14236db6e: mov rbx, r9
    rbx = v4928;

    // 0x14236db7b: mov r12, r11
    r12 = v3584;

    // 0x14236db7e: xor r12, r15
    r12 = v4932;

    // 0x14236db85: mov rcx, r12
    rcx = v4943;

    // 0x14236db8c: mov r9, r12
    r9 = v4943;

    // 0x14236dba5: mov rax, r9
    rax = v4992;

    // 0x14236dba8: sub rax, r14
    rax = t62;

    // 0x14236dbab: sub rax, r8
    rax = t63;

    // 0x14236dbae: sub rax, r13
    rax = v5009;

    // 0x14236dbb1: sub rax, rsi
    rax = t64;

    // 0x14236dbbe: add rcx, rax
    rcx = t65;

    // 0x14236dbc1: mov rax, qword ptr [rbp - 0x68]
    rax = v3545;

    // 0x14236dbc5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3674;

    // 0x14236dbc9: add rax, rdx
    rax = t66;

    // 0x14236dbd0: add rdi, rax
    rdi = t67;

    // 0x14236dbd3: add rdi, qword ptr [rbp - 0x30]
    rdi = v5066;

    // 0x14236dbd7: add rdi, qword ptr [rbp - 0x78]
    rdi = t68;

    // 0x14236dbdb: add rdi, rsi
    rdi = t69;

    // 0x14236dbe8: add rax, rdi
    rax = t70;

    // 0x14236dbef: mov r14, rbx
    r14 = v4974;

    // 0x14236dbf6: add rax, rcx
    rax = v5100;

    // 0x14236dbf9: mov rbx, rax
    rbx = v5125;

    // 0x14236dc06: mov rax, qword ptr [rbp - 0x58]
    rax = v4350;

    // 0x14236dc0c: mov r12, qword ptr [rbp - 0x20]
    r12 = v2794;

    // 0x14236dc1f: and ecx, dword ptr [rbp - 0x28]
    rcx = t71;

    // 0x14236dc22: mov r8, qword ptr [rbp - 0x88]
    r8 = v3199;

    // 0x14236dc29: sub r8, rcx
    r8 = t72;

    // 0x14236dc32: or rax, qword ptr [rbp - 0x18]
    rax = v5203;

    // 0x14236dc36: or rax, qword ptr [rbp - 0x50]
    rax = v5210;

    // 0x14236dc3a: mov rdx, rax
    rdx = v5217;

    // 0x14236dc3d: imul rdx, r8
    rdx = v5193;

    // 0x14236dc41: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2945;

    // 0x14236dc45: sub rsi, rcx
    rsi = t73;

    // 0x14236dc48: add rcx, rdx
    rcx = t74;

    // 0x14236dc4b: sub rsi, rdx
    rsi = t75;

    // 0x14236dc4e: sub r8, rdx
    r8 = t76;

    // 0x14236dc51: imul rsi, qword ptr [rbp - 0x10]
    rsi = v5248;

    // 0x14236dc56: add rcx, rsi
    rcx = t77;

    // 0x14236dc59: mov rdx, r8
    rdx = v5256;

    // 0x14236dc5c: sub rdx, rsi
    rdx = t78;

    // 0x14236dc63: add rdx, rcx
    rdx = v5268;

    // 0x14236dc66: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x14236dc76: mov rdi, r11
    rdi = v3584;

    // 0x14236dc7c: mov rcx, rdi
    rcx = v5324;

    // 0x14236dc91: mov rbx, rsi
    rbx = v5360;

    // 0x14236dca3: add rbx, rdx
    rbx = v5373;

    // 0x14236dcad: mov r14, r13
    r14 = v5396;

    // 0x14236dcb4: add r14, rbx
    r14 = v5388;

    // 0x14236dcc4: add r15, r15
    r15 = v5419;

    // 0x14236dcd1: add rdx, r14
    rdx = v5434;

    // 0x14236dcd4: mov r8, rdx
    r8 = v5436;

    // 0x14236dcd7: sub rdx, r15
    rdx = v5436;

    // 0x14236dd08: mov r11, qword ptr [rbp - 0x28]
    r11 = v3586;

    // 0x14236dd0c: shr r11, cl
    r11 = t79;

    // 0x14236dd16: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3558;

    // 0x14236dd1d: sub rdi, r11
    rdi = t80;

    // 0x14236dd20: mov r13, rax
    r13 = v5217;

    // 0x14236dd23: imul r13, rdi
    r13 = v5547;

    // 0x14236dd27: add r11, r13
    r11 = t81;

    // 0x14236dd2e: mov r15, rbx
    r15 = v5388;

    // 0x14236dd51: mov rcx, r11
    rcx = v5591;

    // 0x14236dd9c: sub rdi, r13
    rdi = t82;

    // 0x14236ddab: mov r15, qword ptr [rbp - 0x80]
    r15 = v4974;

    // 0x14236ddaf: or rdx, r15
    rdx = v5780;

    // 0x14236ddb2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5324;

    // 0x14236ddbd: add rsi, rcx
    rsi = v5747;

    // 0x14236ddc0: mov r8, rsi
    r8 = v5803;

    // 0x14236ddc3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5561;

    // 0x14236ddc7: sub rcx, rsi
    rcx = t83;

    // 0x14236ddca: mov r14, qword ptr [rbp - 0x10]
    r14 = v4820;

    // 0x14236ddce: imul rcx, r14
    rcx = v5815;

    // 0x14236ddd2: add rsi, rcx
    rsi = t84;

    // 0x14236ddd5: sub rdi, rcx
    rdi = t85;

    // 0x14236dddc: add rdi, rsi
    rdi = v5829;

    // 0x14236dddf: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x14236ddf2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2794;

    // 0x14236ddf9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2792;

    // 0x14236de00: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3571;

    // 0x14236de07: sub rsi, rdi
    rsi = t86;

    // 0x14236de0a: sub rsi, rcx
    rsi = t87;

    // 0x14236de0d: mov r11, rsi
    r11 = v5893;

    // 0x14236de1a: add rsi, r11
    rsi = t88;

    // 0x14236de31: add rsi, rdx
    rsi = v5927;

    // 0x14236de41: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3599;

    // 0x14236de48: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3614;

    // 0x14236de4f: sub rsi, rcx
    rsi = v5965;

    // 0x14236de52: imul rax, rsi
    rax = v5969;

    // 0x14236de56: sub rdx, rcx
    rdx = v5927;

    // 0x14236de59: add rcx, rax
    rcx = v5977;

    // 0x14236de5c: sub rdx, rax
    rdx = t89;

    // 0x14236de5f: sub rsi, rax
    rsi = t90;

    // 0x14236de62: imul rdx, r14
    rdx = v5997;

    // 0x14236de66: add rcx, rdx
    rcx = t91;

    // 0x14236de69: sub rsi, rdx
    rsi = t92;

    // 0x14236de70: add rsi, rcx
    rsi = v6017;

    // 0x14236de88: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3545;

    // 0x14236dea3: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4048;

    // 0x14236deab: sub rdx, rax
    rdx = v6067;

    // 0x14236deae: add rax, rcx
    rax = v6058;

    // 0x14236dec1: mov r11, qword ptr [rbp - 0x58]
    r11 = v4350;

    // 0x14236dec5: imul rcx, r11
    rcx = v6117;

    // 0x14236dedc: mov r8, qword ptr [rbp - 0x18]
    r8 = v4472;

    // 0x14236dee4: sub rdx, rcx
    rdx = v6147;

    // 0x14236dee7: mov rsi, rdx
    rsi = v6171;

    // 0x14236def7: add rcx, rax
    rcx = v6139;

    // 0x14236df0b: add rax, rdx
    rax = v6201;

    // 0x14236df16: sub r10, qword ptr [rbp - 0x60]
    r10 = t93;

    // 0x14236df1a: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3139;

    // 0x14236df21: sub r10, r9
    r10 = t94;

    // 0x14236df2e: add rax, r10
    rax = t95;

    // 0x14236df31: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5047;

    // 0x14236df35: add rdx, r9
    rdx = t96;

    // 0x14236df42: add rcx, rdx
    rcx = t97;

    // 0x14236df49: mov r10, r8
    r10 = v6165;

    // 0x14236df4c: add rcx, rax
    rcx = v6272;

    // 0x14236df61: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3847;

    // 0x14236df68: imul rax, r8
    rax = v6305;

    // 0x14236df76: imul r8, rcx
    r8 = v6313;

    // 0x14236df8b: sub r8, rcx
    r8 = v6315;

    // 0x14236df9b: imul rdx, r11
    rdx = v6343;

    // 0x14236dfb3: sub r8, rsi
    r8 = v6355;

    // 0x14236dfc3: imul rdi, r14
    rdi = v6387;

    // 0x14236dfca: mov r10, r8
    r10 = v6399;

    // 0x14236dfe1: add rax, rcx
    rax = v6423;

    // 0x14236dfe7: add rax, rsi
    rax = v6439;

    // 0x14236dfed: add rax, r8
    rax = v6455;

    // 0x14236dffd: add rcx, qword ptr [rbp - 0x30]
    rcx = t98;

    // 0x14236e008: pop rbp
    rbp = v2057;

    // 0x1403ac20e: mov rsp, r12
    rsp = v5857;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5290;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5849;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5935;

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
    rax = v5811;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6037;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v6571;

    // 0x14001603c: mov rax, rcx
    rax = v6515;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v6515;

    // 0x140016056: imul r10, r9
    r10 = t99;

    // 0x14001605a: mov rbx, r10
    rbx = v6659;

    // 0x14001605d: shr rbx, 0x20
    rbx = t100;

    // 0x140016061: mov rcx, r10
    rcx = v6659;

    // 0x140016064: shr rcx, 0x3c
    rcx = t101;

    // 0x140016068: shr rbx, cl
    rbx = t102;

    // 0x14001606b: xor rbx, r10
    rbx = t103;

    // 0x14001606e: imul rbx, r9
    rbx = t104;

    // 0x140016072: xor rbx, rax
    rbx = t105;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t106;

    // 0x140016099: xor rdi, rax
    rdi = t107;

    // 0x14001609c: xor rdi, rcx
    rdi = t108;

    // 0x14001609f: imul rbx, rdx
    rbx = t109;

    // 0x1400160aa: sub rax, rbx
    rax = t110;

    // 0x1400160ad: mov rcx, rdi
    rcx = v6734;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t111;
    *(uint8_t*)0x7fff001fee4e = t112;
    *(uint8_t*)0x7fff001fee4d = t113;
    *(uint8_t*)0x7fff001fee4c = t114;
    *(uint8_t*)0x7fff001fee4b = t115;
    *(uint8_t*)0x7fff001fee4a = t116;
    *(uint8_t*)0x7fff001fee49 = t117;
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
    *(uint8_t*)0x7fff001fee77 = t118;
    *(uint8_t*)0x7fff001fee76 = t119;
    *(uint8_t*)0x7fff001fee75 = t120;
    *(uint8_t*)0x7fff001fee74 = t121;
    *(uint8_t*)0x7fff001fee73 = t122;
    *(uint8_t*)0x7fff001fee72 = t123;
    *(uint8_t*)0x7fff001fee71 = t124;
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
    *(uint8_t*)0x7fff001fee97 = t125;
    *(uint8_t*)0x7fff001fee96 = t126;
    *(uint8_t*)0x7fff001fee95 = t127;
    *(uint8_t*)0x7fff001fee94 = t128;
    *(uint8_t*)0x7fff001fee93 = t129;
    *(uint8_t*)0x7fff001fee92 = t130;
    *(uint8_t*)0x7fff001fee91 = t131;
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
    *(uint8_t*)0x7fff001feecf = t132;
    *(uint8_t*)0x7fff001feece = t133;
    *(uint8_t*)0x7fff001feecd = t134;
    *(uint8_t*)0x7fff001feecc = t135;
    *(uint8_t*)0x7fff001feecb = t136;
    *(uint8_t*)0x7fff001feeca = t137;
    *(uint8_t*)0x7fff001feec9 = t138;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t139;
    *(uint8_t*)0x7fff001fee26 = t140;
    *(uint8_t*)0x7fff001fee25 = t141;
    *(uint8_t*)0x7fff001fee24 = t142;
    *(uint8_t*)0x7fff001fee23 = t143;
    *(uint8_t*)0x7fff001fee22 = t144;
    *(uint8_t*)0x7fff001fee21 = t145;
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
    *(uint8_t*)0x7fff001fef2f = t146;
    *(uint8_t*)0x7fff001fef2e = t147;
    *(uint8_t*)0x7fff001fef2d = t148;
    *(uint8_t*)0x7fff001fef2c = t149;
    *(uint8_t*)0x7fff001fef2b = t150;
    *(uint8_t*)0x7fff001fef2a = t151;
    *(uint8_t*)0x7fff001fef29 = t152;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t153;
    *(uint8_t*)0x7fff001fef3e = t154;
    *(uint8_t*)0x7fff001fef3d = t155;
    *(uint8_t*)0x7fff001fef3c = t156;
    *(uint8_t*)0x7fff001fef3b = t157;
    *(uint8_t*)0x7fff001fef3a = t158;
    *(uint8_t*)0x7fff001fef39 = t159;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t160;
    *(uint8_t*)0x7fff001fef46 = t161;
    *(uint8_t*)0x7fff001fef45 = t162;
    *(uint8_t*)0x7fff001fef44 = t163;
    *(uint8_t*)0x7fff001fef43 = t164;
    *(uint8_t*)0x7fff001fef42 = t165;
    *(uint8_t*)0x7fff001fef41 = t166;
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
    *(uint8_t*)0x7fff001fef67 = t167;
    *(uint8_t*)0x7fff001fef66 = t168;
    *(uint8_t*)0x7fff001fef65 = t169;
    *(uint8_t*)0x7fff001fef64 = t170;
    *(uint8_t*)0x7fff001fef63 = t171;
    *(uint8_t*)0x7fff001fef62 = t172;
    *(uint8_t*)0x7fff001fef61 = t173;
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
    *(uint8_t*)0x7fff001fef97 = t174;
    *(uint8_t*)0x7fff001fef96 = t175;
    *(uint8_t*)0x7fff001fef95 = t176;
    *(uint8_t*)0x7fff001fef94 = t177;
    *(uint8_t*)0x7fff001fef93 = t178;
    *(uint8_t*)0x7fff001fef92 = t179;
    *(uint8_t*)0x7fff001fef91 = t180;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t181;
    *(uint8_t*)0x7fff001fef9e = t182;
    *(uint8_t*)0x7fff001fef9d = t183;
    *(uint8_t*)0x7fff001fef9c = t184;
    *(uint8_t*)0x7fff001fef9b = t185;
    *(uint8_t*)0x7fff001fef9a = t186;
    *(uint8_t*)0x7fff001fef99 = t187;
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
    *(uint8_t*)0x7fff001fefb7 = t188;
    *(uint8_t*)0x7fff001fefb6 = t189;
    *(uint8_t*)0x7fff001fefb5 = t190;
    *(uint8_t*)0x7fff001fefb4 = t191;
    *(uint8_t*)0x7fff001fefb3 = t192;
    *(uint8_t*)0x7fff001fefb2 = t193;
    *(uint8_t*)0x7fff001fefb1 = t194;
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

    // 0x14047d6cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d2a467: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d2a478: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14236d412: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14236d461: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x57f491fa560cc24a;

    // 0x14236d477: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xab3873c0b423c9ec;

    // 0x14236d488: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xab3873c0b423c9eb;

    // 0x14236d48e: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14236d49d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x14236d4c9: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t195;
    *(uint8_t*)0x7fff001fedf6 = t196;
    *(uint8_t*)0x7fff001fedf5 = t197;
    *(uint8_t*)0x7fff001fedf4 = t198;
    *(uint8_t*)0x7fff001fedf3 = t199;
    *(uint8_t*)0x7fff001fedf2 = t200;
    *(uint8_t*)0x7fff001fedf1 = t201;
    *(uint64_t*)0x7fff001fedf0 = v2945;

    // 0x14236d4f8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3a7dec6063f65af7;

    // 0x14236d4fb: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14236d50b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3a7dec6063f65af8;

    // 0x14236d539: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3027;

    // 0x14236d578: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3139;

    // 0x14236d596: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3174;

    // 0x14236d653: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t202;
    *(uint8_t*)0x7fff001fedae = t203;
    *(uint8_t*)0x7fff001fedad = t204;
    *(uint8_t*)0x7fff001fedac = t205;
    *(uint8_t*)0x7fff001fedab = t206;
    *(uint8_t*)0x7fff001fedaa = t207;
    *(uint8_t*)0x7fff001feda9 = t208;
    *(uint64_t*)0x7fff001feda8 = v3199;

    // 0x14236d6cb: cmp r15, rcx
    *(bytes<0>*)<sym> = t209;

    // 0x14236d6d2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xdb;
    *(uint8_t*)0x7fff001fedce = 0xc4;
    *(uint8_t*)0x7fff001fedcd = 0xb3;
    *(uint8_t*)0x7fff001fedcc = 0xa8;
    *(uint8_t*)0x7fff001fedcb = 0xc;
    *(uint8_t*)0x7fff001fedca = 0x14;
    *(uint8_t*)0x7fff001fedc9 = 0x67;
    *(uint64_t*)0x7fff001fedc8 = v3545;

    // 0x14236d6db: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t210;
    *(uint8_t*)0x7fff001fed96 = t211;
    *(uint8_t*)0x7fff001fed95 = t212;
    *(uint8_t*)0x7fff001fed94 = t213;
    *(uint8_t*)0x7fff001fed93 = t214;
    *(uint8_t*)0x7fff001fed92 = t215;
    *(uint8_t*)0x7fff001fed91 = t216;
    *(uint64_t*)0x7fff001fed90 = v3558;

    // 0x14236d6e7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t217;
    *(uint8_t*)0x7fff001fed8e = t218;
    *(uint8_t*)0x7fff001fed8d = t219;
    *(uint8_t*)0x7fff001fed8c = t220;
    *(uint8_t*)0x7fff001fed8b = t221;
    *(uint8_t*)0x7fff001fed8a = t222;
    *(uint8_t*)0x7fff001fed89 = t223;
    *(uint64_t*)0x7fff001fed88 = v3571;

    // 0x14236d6fe: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t224;
    *(uint8_t*)0x7fff001fee0e = t225;
    *(uint8_t*)0x7fff001fee0d = t226;
    *(uint8_t*)0x7fff001fee0c = t227;
    *(uint8_t*)0x7fff001fee0b = t228;
    *(uint8_t*)0x7fff001fee0a = t229;
    *(uint8_t*)0x7fff001fee09 = t230;
    *(uint64_t*)0x7fff001fee08 = v3586;

    // 0x14236d70a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t231;
    *(uint8_t*)0x7fff001fed7e = t232;
    *(uint8_t*)0x7fff001fed7d = t233;
    *(uint8_t*)0x7fff001fed7c = t234;
    *(uint8_t*)0x7fff001fed7b = t235;
    *(uint8_t*)0x7fff001fed7a = t236;
    *(uint8_t*)0x7fff001fed79 = t237;
    *(uint64_t*)0x7fff001fed78 = v3599;

    // 0x14236d727: and eax, edi
    *(bytes<0>*)<sym> = t238;

    // 0x14236d7d7: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0xd2;
    *(uint8_t*)0x7fff001fee16 = 0x57;
    *(uint8_t*)0x7fff001fee15 = 0x17;
    *(uint8_t*)0x7fff001fee14 = 0xef;
    *(uint8_t*)0x7fff001fee13 = 0x4e;
    *(uint8_t*)0x7fff001fee12 = 0x3d;
    *(uint8_t*)0x7fff001fee11 = 0xdf;
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x14236d7e2: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x2c;

    // 0x14236d7ec: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3847;

    // 0x14236d800: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t239;
    *(uint8_t*)0x7fff001fedd6 = t240;
    *(uint8_t*)0x7fff001fedd5 = t241;
    *(uint8_t*)0x7fff001fedd4 = t242;
    *(uint8_t*)0x7fff001fedd3 = t243;
    *(uint8_t*)0x7fff001fedd2 = t244;
    *(uint8_t*)0x7fff001fedd1 = t245;
    *(uint64_t*)0x7fff001fedd0 = v3674;

    // 0x14236d822: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3614;

    // 0x14236d85d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7cf3d9df8f50036e;

    // 0x14236d895: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4048;

    // 0x14236d8a3: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x59;
    *(uint8_t*)0x7fff001fed9e = 0x1f;
    *(uint8_t*)0x7fff001fed9d = 0xff;
    *(uint8_t*)0x7fff001fed9c = 0xf6;
    *(uint8_t*)0x7fff001fed9b = 0x10;
    *(uint8_t*)0x7fff001fed9a = 0x9e;
    *(uint8_t*)0x7fff001fed99 = 0x73;
    *(uint64_t*)0x7fff001fed98 = v4079;

    // 0x14236d96c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4306;

    // 0x14236d98f: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4350;

    // 0x14236d9d0: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v4418;

    // 0x14236d9eb: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xef5f8688b833eaba;

    // 0x14236d9ff: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4472;

    // 0x14236da75: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t246;
    *(uint8_t*)0x7fff001fedbe = t247;
    *(uint8_t*)0x7fff001fedbd = t248;
    *(uint8_t*)0x7fff001fedbc = t249;
    *(uint8_t*)0x7fff001fedbb = t250;
    *(uint8_t*)0x7fff001fedba = t251;
    *(uint8_t*)0x7fff001fedb9 = t252;
    *(uint64_t*)0x7fff001fedb8 = v4622;

    // 0x14236dad6: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x14236db1b: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4820;

    // 0x14236db67: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdaf17c99256518ee;

    // 0x14236dbcc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t253;
    *(uint8_t*)0x7fff001fedfe = t254;
    *(uint8_t*)0x7fff001fedfd = t255;
    *(uint8_t*)0x7fff001fedfc = t256;
    *(uint8_t*)0x7fff001fedfb = t257;
    *(uint8_t*)0x7fff001fedfa = t258;
    *(uint8_t*)0x7fff001fedf9 = t259;
    *(uint64_t*)0x7fff001fedf8 = v5047;

    // 0x14236dbf2: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4974;

    // 0x14236dbfc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t260;
    *(uint8_t*)0x7fff001fee06 = t261;
    *(uint8_t*)0x7fff001fee05 = t262;
    *(uint8_t*)0x7fff001fee04 = t263;
    *(uint8_t*)0x7fff001fee03 = t264;
    *(uint8_t*)0x7fff001fee02 = t265;
    *(uint8_t*)0x7fff001fee01 = t266;
    *(uint64_t*)0x7fff001fee00 = v5125;

    // 0x14236dc1f: and ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t267;

    // 0x14236dc6a: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t268;
    *(uint8_t*)0x7fff001fee46 = t269;
    *(uint8_t*)0x7fff001fee45 = t270;
    *(uint8_t*)0x7fff001fee44 = t271;
    *(uint8_t*)0x7fff001fee43 = t272;
    *(uint8_t*)0x7fff001fee42 = t273;
    *(uint8_t*)0x7fff001fee41 = t274;
    *(uint64_t*)0x7fff001fee40 = v5133;

    // 0x14236dc6d: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
    *(uint64_t*)0x7fff001fee48 = v5290;

    // 0x14236dc7f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5324;

    // 0x14236dc9f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5373;

    // 0x14236dd2a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t282;
    *(uint8_t*)0x7fff001fee0e = t283;
    *(uint8_t*)0x7fff001fee0d = t284;
    *(uint8_t*)0x7fff001fee0c = t285;
    *(uint8_t*)0x7fff001fee0b = t286;
    *(uint8_t*)0x7fff001fee0a = t287;
    *(uint8_t*)0x7fff001fee09 = t288;
    *(uint64_t*)0x7fff001fee08 = v5561;

    // 0x14236dd5b: cmp qword ptr [rbp - 0x40], r15
    *(bytes<0>*)<sym> = v5373;

    // 0x14236dd63: cmp r11, r15
    *(bytes<0>*)<sym> = v5591;

    // 0x14236dd81: cmp r8, r14
    *(bytes<0>*)<sym> = v5607;

    // 0x14236dd89: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14236dde3: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
    *(uint64_t*)0x7fff001fee70 = v5849;

    // 0x14236de34: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xf0;
    *(uint64_t*)0x7fff001fee90 = v5935;

    // 0x14236de39: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x71;
    *(uint8_t*)0x7fff001fef36 = 0x61;
    *(uint8_t*)0x7fff001fef35 = 0x44;
    *(uint8_t*)0x7fff001fef34 = 0xb5;
    *(uint8_t*)0x7fff001fef33 = 0xf2;
    *(uint8_t*)0x7fff001fef32 = 0xef;
    *(uint8_t*)0x7fff001fef31 = 0xe4;
    *(uint64_t*)0x7fff001fef30 = v5811;

    // 0x14236de73: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t296;
    *(uint8_t*)0x7fff001fefb6 = t297;
    *(uint8_t*)0x7fff001fefb5 = t298;
    *(uint8_t*)0x7fff001fefb4 = t299;
    *(uint8_t*)0x7fff001fefb3 = t300;
    *(uint8_t*)0x7fff001fefb2 = t301;
    *(uint8_t*)0x7fff001fefb1 = t302;
    *(uint64_t*)0x7fff001fefb0 = v6037;

    // 0x14236df0e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6213;

    // 0x14236df4f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t303;
    *(uint8_t*)0x7fff001fefe6 = t304;
    *(uint8_t*)0x7fff001fefe5 = t305;
    *(uint8_t*)0x7fff001fefe4 = t306;
    *(uint8_t*)0x7fff001fefe3 = t307;
    *(uint8_t*)0x7fff001fefe2 = t308;
    *(uint8_t*)0x7fff001fefe1 = t309;
    *(uint64_t*)0x7fff001fefe0 = v6286;

    // 0x1403ac211: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xc2;
    *(uint64_t*)0x7fff001fee38 = 0x1403ac216;

    // 0x1403ac21e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xc2;
    *(uint64_t*)0x7fff001feff8 = 0x1403ac222;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x7f;
    *(uint8_t*)0x7fff001feff4 = 0xff;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x1f;
    *(uint8_t*)0x7fff001feff1 = 0xf0;
    *(uint64_t*)0x7fff001feff0 = v6527;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t310;
    *(uint8_t*)0x7fff001fefee = t311;
    *(uint8_t*)0x7fff001fefed = t312;
    *(uint8_t*)0x7fff001fefec = t313;
    *(uint8_t*)0x7fff001fefeb = t314;
    *(uint8_t*)0x7fff001fefea = t315;
    *(uint8_t*)0x7fff001fefe9 = t316;
    *(uint64_t*)0x7fff001fefe8 = v6535;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t317;
    *(uint8_t*)0x7fff001fefe6 = t318;
    *(uint8_t*)0x7fff001fefe5 = t319;
    *(uint8_t*)0x7fff001fefe4 = t320;
    *(uint8_t*)0x7fff001fefe3 = t321;
    *(uint8_t*)0x7fff001fefe2 = t322;
    *(uint8_t*)0x7fff001fefe1 = t323;
    *(uint64_t*)0x7fff001fefe0 = v6567;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t324;
    *(uint8_t*)0x7fff001fefde = t325;
    *(uint8_t*)0x7fff001fefdd = t326;
    *(uint8_t*)0x7fff001fefdc = t327;
    *(uint8_t*)0x7fff001fefdb = t328;
    *(uint8_t*)0x7fff001fefda = t329;
    *(uint8_t*)0x7fff001fefd9 = t330;
    *(uint64_t*)0x7fff001fefd8 = v6565;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0b7 = t331;
    *(uint8_t*)0x7fff001ff0b6 = t332;
    *(uint8_t*)0x7fff001ff0b5 = t333;
    *(uint8_t*)0x7fff001ff0b4 = t334;
    *(uint8_t*)0x7fff001ff0b3 = t335;
    *(uint8_t*)0x7fff001ff0b2 = t336;
    *(uint8_t*)0x7fff001ff0b1 = t337;
    *(uint64_t*)0x7fff001ff0b0 = v6521;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x332b9fbab053dcdc: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t338;
    *(uint8_t*)0x332b9fbab053dcdc = t338;

    // 0x332b9fbab053dcde: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t339;
    *(uint8_t*)0x332b9fbab053dcdc = t339;

    // 0x332b9fbab053dce0: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t340;
    *(uint8_t*)0x332b9fbab053dcdc = t340;

    // 0x332b9fbab053dce2: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t341;
    *(uint8_t*)0x332b9fbab053dcdc = t341;

    // 0x332b9fbab053dce4: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t342;
    *(uint8_t*)0x332b9fbab053dcdc = t342;

    // 0x332b9fbab053dce6: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t343;
    *(uint8_t*)0x332b9fbab053dcdc = t343;

    // 0x332b9fbab053dce8: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t344;
    *(uint8_t*)0x332b9fbab053dcdc = t344;

    // 0x332b9fbab053dcea: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t345;
    *(uint8_t*)0x332b9fbab053dcdc = t345;

    // 0x332b9fbab053dcec: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t346;
    *(uint8_t*)0x332b9fbab053dcdc = t346;

    // 0x332b9fbab053dcee: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t347;
    *(uint8_t*)0x332b9fbab053dcdc = t347;

    // 0x332b9fbab053dcf0: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t348;
    *(uint8_t*)0x332b9fbab053dcdc = t348;

    // 0x332b9fbab053dcf2: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t349;
    *(uint8_t*)0x332b9fbab053dcdc = t349;

    // 0x332b9fbab053dcf4: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t350;
    *(uint8_t*)0x332b9fbab053dcdc = t350;

    // 0x332b9fbab053dcf6: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t351;
    *(uint8_t*)0x332b9fbab053dcdc = t351;

    // 0x332b9fbab053dcf8: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t352;
    *(uint8_t*)0x332b9fbab053dcdc = t352;

    // 0x332b9fbab053dcfa: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t353;
    *(uint8_t*)0x332b9fbab053dcdc = t353;

    // 0x332b9fbab053dcfc: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t354;
    *(uint8_t*)0x332b9fbab053dcdc = t354;

    // 0x332b9fbab053dcfe: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t355;
    *(uint8_t*)0x332b9fbab053dcdc = t355;

    // 0x332b9fbab053dd00: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t356;
    *(uint8_t*)0x332b9fbab053dcdc = t356;

    // 0x332b9fbab053dd02: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t357;
    *(uint8_t*)0x332b9fbab053dcdc = t357;

    // 0x332b9fbab053dd04: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t358;
    *(uint8_t*)0x332b9fbab053dcdc = t358;

    // 0x332b9fbab053dd06: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t359;
    *(uint8_t*)0x332b9fbab053dcdc = t359;

    // 0x332b9fbab053dd08: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t360;
    *(uint8_t*)0x332b9fbab053dcdc = t360;

    // 0x332b9fbab053dd0a: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t361;
    *(uint8_t*)0x332b9fbab053dcdc = t361;

    // 0x332b9fbab053dd0c: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t362;
    *(uint8_t*)0x332b9fbab053dcdc = t362;

    // 0x332b9fbab053dd0e: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t363;
    *(uint8_t*)0x332b9fbab053dcdc = t363;

    // 0x332b9fbab053dd10: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t364;
    *(uint8_t*)0x332b9fbab053dcdc = t364;

    // 0x332b9fbab053dd12: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t365;
    *(uint8_t*)0x332b9fbab053dcdc = t365;

    // 0x332b9fbab053dd14: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t366;
    *(uint8_t*)0x332b9fbab053dcdc = t366;

    // 0x332b9fbab053dd16: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t367;
    *(uint8_t*)0x332b9fbab053dcdc = t367;

    // 0x332b9fbab053dd18: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t368;
    *(uint8_t*)0x332b9fbab053dcdc = t368;

    // 0x332b9fbab053dd1a: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t369;
    *(uint8_t*)0x332b9fbab053dcdc = t369;

    // 0x332b9fbab053dd1c: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t370;
    *(uint8_t*)0x332b9fbab053dcdc = t370;

    // 0x332b9fbab053dd1e: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t371;
    *(uint8_t*)0x332b9fbab053dcdc = t371;

    // 0x332b9fbab053dd20: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t372;
    *(uint8_t*)0x332b9fbab053dcdc = t372;

    // 0x332b9fbab053dd22: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t373;
    *(uint8_t*)0x332b9fbab053dcdc = t373;

    // 0x332b9fbab053dd24: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t374;
    *(uint8_t*)0x332b9fbab053dcdc = t374;

    // 0x332b9fbab053dd26: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t375;
    *(uint8_t*)0x332b9fbab053dcdc = t375;

    // 0x332b9fbab053dd28: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t376;
    *(uint8_t*)0x332b9fbab053dcdc = t376;

    // 0x332b9fbab053dd2a: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t377;
    *(uint8_t*)0x332b9fbab053dcdc = t377;

    // 0x332b9fbab053dd2c: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t378;
    *(uint8_t*)0x332b9fbab053dcdc = t378;

    // 0x332b9fbab053dd2e: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t379;
    *(uint8_t*)0x332b9fbab053dcdc = t379;

    // 0x332b9fbab053dd30: add byte ptr [rax], al
    *(uint8_t*)0x332b9fbab053dcdc = t380;
    *(uint8_t*)0x332b9fbab053dcdc = t380;
```
