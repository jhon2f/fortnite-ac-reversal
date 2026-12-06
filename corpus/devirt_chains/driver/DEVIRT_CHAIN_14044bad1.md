# Devirtualized pseudocode — chain driver_14044bad1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044bad1` |
| seed | `0x38164041816a6c44` |
| insns_emulated | `4000` |
| expected_insns | `1179` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d021` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1089 |
| raw mem_writes | 6776 |
| stmts after lifting | 7865 |
| constant-only writes before fold | 7047 |
| constant-only writes after fold  | 7047 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 6386 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d023
```

## CSE common sub-expressions

```
    t1 = (v2920 - v2792)
    t2 = (v2933 - v2798)
    t3 = (v2960 + v2952)
    t4 = (v2798 + v2792)
    t5 = (v3002 ^ v3000)
    t6 = (v3004 * v3000)
    t7 = (v3015 >> 0x3c)
    t8 = (v3024 >> 0x20)
    t9 = (v3026 >> (zext<64>(extract<7:0>(v3017)) & 0x3f))
   t10 = (v2992 + v2988)
   t11 = (v3033 ^ v3011)
   t12 = (v3048 * v3000)
   t13 = (v3061 ^ v3059)
   t14 = (v3063 * v3059)
   t15 = (v3074 >> 0x3c)
   t16 = (v3083 >> 0x20)
   t17 = (v3085 >> (zext<64>(extract<7:0>(v3076)) & 0x3f))
   t18 = (v3092 ^ v3070)
   t19 = (v3099 * v3059)
   t20 = (v3106 ^ v3055)
   t21 = (v3117 ^ v3110)
   t22 = (v3128 ^ v3126)
   t23 = (v3130 * v3126)
   t24 = (v3141 >> 0x3c)
   t25 = (v3150 >> 0x20)
   t26 = (v3152 >> (zext<64>(extract<7:0>(v3143)) & 0x3f))
   t27 = (v3159 ^ v3137)
   t28 = (v3166 * v3126)
   t29 = (v3173 ^ v3055)
   t30 = (v3225 ^ v3207)
   t31 = (v3227 | v3119)
   t32 = concat(0x0, ((v3246 == 1) ? 0x1 : 0x0))
   t33 = (v3252 ^ v3250)
   t34 = (v3254 * v3250)
   t35 = (v3265 >> 0x3c)
   t36 = (v3274 >> 0x20)
   t37 = (v3276 >> (zext<64>(extract<7:0>(v3267)) & 0x3f))
   t38 = (v3283 ^ v3261)
   t39 = (v3290 * v3250)
   t40 = (v3297 ^ v3055)
   t41 = concat(0x0, ((v3323 == 1) ? 0x1 : 0x0))
   t42 = (v3331 ^ v3329)
   t43 = (v3333 * v3329)
   t44 = (v3344 >> 0x3c)
   t45 = (v3353 >> 0x20)
   t46 = (v3355 >> (zext<64>(extract<7:0>(v3346)) & 0x3f))
   t47 = zext<?>(v3369)
   t48 = (v3362 ^ v3340)
   t49 = (v3388 * v3329)
   t50 = (v3401 ^ v3399)
   t51 = (v3403 * v3399)
   t52 = (v3414 >> 0x3c)
   t53 = (v3423 >> 0x20)
   t54 = (v3425 >> (zext<64>(extract<7:0>(v3416)) & 0x3f))
   t55 = (v3432 ^ v3410)
   t56 = (v3439 * v3399)
   t57 = (v3395 ^ v3446)
   t58 = concat(extract<63:8>(v3446), ((v3476 == 1) ? 0x1 : 0x0))
   t59 = (v3486 ^ v3484)
   t60 = (v3499 * v3484)
   t61 = (v3510 >> 0x3c)
   t62 = (v3519 >> 0x20)
   t63 = (v3521 >> (zext<64>(extract<7:0>(v3512)) & 0x3f))
   t64 = (v3528 ^ v3506)
   t65 = (v3535 * v3484)
   t66 = (v3542 ^ v3466)
   t67 = concat(0x0, ((v3579 == 1) ? 0x1 : 0x0))
   t68 = (v3596 ^ v3594)
   t69 = (v3598 * v3594)
   t70 = (v3609 >> 0x3c)
   t71 = (v3618 >> 0x20)
   t72 = (v3620 >> (zext<64>(extract<7:0>(v3611)) & 0x3f))
   t73 = (v3627 ^ v3605)
   t74 = (v3634 * v3594)
   t75 = concat(extract<63:8>(v3446), (((v3476 == 1) ? 0x1 : 0x0) & ((v3579 == 1) ? 0x1 : 0x0)))
   t76 = concat(extract<63:8>(v3446), 0x0)
   t77 = (v3641 ^ v3466)
   t78 = concat(0x0, ((v3674 == 1) ? 0x1 : 0x0))
   t79 = (v3783 * v3370)
   t80 = (v3785 + v2390)
   t81 = (v3945 - v3936)
   t82 = (v3955 + v3947)
   t83 = (v3936 + v3971)
   t84 = (v3973 + v3967)
   t85 = (v4013 - v3995)
   t86 = (v4023 + v4015)
   t87 = (v3995 + v3971)
   t88 = (v4037 + v4033)
   t89 = (v4497 - v4488)
   t90 = (v4507 + v4499)
   t91 = (v4488 + v4521)
   t92 = (v4523 + v4517)
   t93 = (v4495 - v4858)
   t94 = (v4873 + v4865)
   t95 = (v4858 + v4521)
   t96 = (v4887 + v4883)
   t97 = (v5231 - v5224)
   t98 = (v5241 + v5233)
   t99 = (v5224 + v4521)
  t100 = (v5257 + v5251)
  t101 = (v5661 - v5632)
  t102 = (v5663 + v5654)
  t103 = (v5691 + v5683)
  t104 = (v6433 ^ v6431)
  t105 = (v6435 * v6431)
  t106 = (v6446 >> 0x3c)
  t107 = (v6455 >> 0x20)
  t108 = (v6457 >> (zext<64>(extract<7:0>(v6448)) & 0x3f))
  t109 = (v6464 ^ v6442)
  t110 = (v6471 * v6431)
  t111 = (v6478 ^ v3055)
  t112 = (v6489 + v6482)
  t113 = (v6491 * v3370)
  t114 = (v6791 - v6774)
  t115 = (v6926 - v6918)
  t116 = (v6936 + v6928)
  t117 = (v7069 - v6990)
  t118 = (v7365 - v6990)
  t119 = (v7383 + v7375)
  t120 = (v7393 ^ v7307)
  t121 = (v7395 * v7307)
  t122 = (v7406 >> 0x3c)
  t123 = (v7415 >> 0x20)
  t124 = (v7417 >> (zext<64>(extract<7:0>(v7408)) & 0x3f))
  t125 = (v7424 ^ v7402)
  t126 = (v7431 * v7307)
  t127 = (v7438 ^ v3466)
  t128 = (v7474 - v6990)
  t129 = (v7511 - v7466)
  t130 = (v7548 + v7540)
  t131 = (v7466 + v3808)
  t132 = (v7574 + v7566)
  t133 = (v7613 - v7611)
  t134 = (v7883 - v7611)
  t135 = zext<?>(v7967)
  t136 = concat(extract<63:8>(v7968), (((v3674 == 1) ? 0x1 : 0x0) & ((v3476 == 1) ? 0x1 : 0x0)))
  t137 = concat(extract<63:8>(v7968), 0x0)
  t138 = (v8161 * v3370)
  t139 = (v8173 + v8163)
  t140 = (v8197 + v8189)
  t141 = (v8375 + v8367)
  t142 = (v8397 + v8389)
  t143 = (v8528 - v8535)
  t144 = (v8545 + v8537)
  t145 = (v8757 + v7442)
  t146 = (v8800 + v8792)
  t147 = (v8822 + v8814)
  t148 = (v8884 + v8876)
  t149 = (v8886 + v7590)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2792)
  t235 = extract<55:48>(v2792)
  t236 = extract<47:40>(v2792)
  t237 = extract<39:32>(v2792)
  t238 = extract<31:24>(v2792)
  t239 = extract<23:16>(v2792)
  t240 = extract<15:8>(v2792)
  t241 = extract<63:56>(v2933)
  t242 = extract<55:48>(v2933)
  t243 = extract<47:40>(v2933)
  t244 = extract<39:32>(v2933)
  t245 = extract<31:24>(v2933)
  t246 = extract<23:16>(v2933)
  t247 = extract<15:8>(v2933)
  t248 = extract<63:56>(v3055)
  t249 = extract<55:48>(v3055)
  t250 = extract<47:40>(v3055)
  t251 = extract<39:32>(v3055)
  t252 = extract<31:24>(v3055)
  t253 = extract<23:16>(v3055)
  t254 = extract<15:8>(v3055)
  t255 = (v3301 - v3308)
  t256 = (extract<31:0>(v3327) & extract<31:0>(v3248))
  t257 = extract<63:56>(v3370)
  t258 = extract<55:48>(v3370)
  t259 = extract<47:40>(v3370)
  t260 = extract<39:32>(v3370)
  t261 = extract<31:24>(v3369)
  t262 = extract<23:16>(v3369)
  t263 = extract<15:8>(v3369)
  t264 = (v3459 - v3468)
  t265 = ((v3476 == 1) ? 0x1 : 0x0)
  t266 = extract<63:56>(v2886)
  t267 = extract<55:48>(v2886)
  t268 = extract<47:40>(v2886)
  t269 = extract<39:32>(v2886)
  t270 = extract<31:24>(v2886)
  t271 = extract<23:16>(v2886)
  t272 = extract<15:8>(v2886)
  t273 = extract<63:56>(v3466)
  t274 = extract<55:48>(v3466)
  t275 = extract<47:40>(v3466)
  t276 = extract<39:32>(v3466)
  t277 = extract<31:24>(v3466)
  t278 = extract<23:16>(v3466)
  t279 = extract<15:8>(v3466)
  t280 = (v3546 - v3564)
  t281 = (v3659 - v3666)
  t282 = ((v3674 == 1) ? 0x1 : 0x0)
  t283 = extract<31:0>(v3678)
  t284 = extract<63:56>(v3768)
  t285 = extract<55:48>(v3768)
  t286 = extract<47:40>(v3768)
  t287 = extract<39:32>(v3768)
  t288 = extract<31:24>(v3768)
  t289 = extract<23:16>(v3768)
  t290 = extract<15:8>(v3768)
  t291 = extract<63:56>(v3789)
  t292 = extract<55:48>(v3789)
  t293 = extract<47:40>(v3789)
  t294 = extract<39:32>(v3789)
  t295 = extract<31:24>(v3789)
  t296 = extract<23:16>(v3789)
  t297 = extract<15:8>(v3789)
  t298 = extract<63:56>(v3821)
  t299 = extract<55:48>(v3821)
  t300 = extract<47:40>(v3821)
  t301 = extract<39:32>(v3821)
  t302 = extract<31:24>(v3821)
  t303 = extract<23:16>(v3821)
  t304 = extract<15:8>(v3821)
  t305 = extract<63:56>(v3847)
  t306 = extract<55:48>(v3847)
  t307 = extract<47:40>(v3847)
  t308 = extract<39:32>(v3847)
  t309 = extract<31:24>(v3847)
  t310 = extract<23:16>(v3847)
  t311 = extract<15:8>(v3847)
  t312 = extract<63:56>(v3860)
  t313 = extract<55:48>(v3860)
  t314 = extract<47:40>(v3860)
  t315 = extract<39:32>(v3860)
  t316 = extract<31:24>(v3860)
  t317 = extract<23:16>(v3860)
  t318 = extract<15:8>(v3860)
  t319 = extract<63:56>(v3912)
  t320 = extract<55:48>(v3912)
  t321 = extract<47:40>(v3912)
  t322 = extract<39:32>(v3912)
  t323 = extract<31:24>(v3912)
  t324 = extract<23:16>(v3912)
  t325 = extract<15:8>(v3912)
  t326 = extract<63:56>(v4895)
  t327 = extract<55:48>(v4895)
  t328 = extract<47:40>(v4895)
  t329 = extract<39:32>(v4895)
  t330 = extract<31:24>(v4895)
  t331 = extract<23:16>(v4895)
  t332 = extract<15:8>(v4895)
  t333 = extract<63:56>(v5265)
  t334 = extract<55:48>(v5265)
  t335 = extract<47:40>(v5265)
  t336 = extract<39:32>(v5265)
  t337 = extract<31:24>(v5265)
  t338 = extract<23:16>(v5265)
  t339 = extract<15:8>(v5265)
  t340 = extract<63:56>(v7442)
  t341 = extract<55:48>(v7442)
  t342 = extract<47:40>(v7442)
  t343 = extract<39:32>(v7442)
  t344 = extract<31:24>(v7442)
  t345 = extract<23:16>(v7442)
  t346 = extract<15:8>(v7442)
  t347 = extract<63:56>(v7590)
  t348 = extract<55:48>(v7590)
  t349 = extract<47:40>(v7590)
  t350 = extract<39:32>(v7590)
  t351 = extract<31:24>(v7590)
  t352 = extract<23:16>(v7590)
  t353 = extract<15:8>(v7590)
  t354 = extract<63:56>(v7598)
  t355 = extract<55:48>(v7598)
  t356 = extract<47:40>(v7598)
  t357 = extract<39:32>(v7598)
  t358 = extract<31:24>(v7598)
  t359 = extract<23:16>(v7598)
  t360 = extract<15:8>(v7598)
  t361 = extract<63:56>(v7690)
  t362 = extract<55:48>(v7690)
  t363 = extract<47:40>(v7690)
  t364 = extract<39:32>(v7690)
  t365 = extract<31:24>(v7690)
  t366 = extract<23:16>(v7690)
  t367 = extract<15:8>(v7690)
  t368 = extract<63:56>(v7879)
  t369 = extract<55:48>(v7879)
  t370 = extract<47:40>(v7879)
  t371 = extract<39:32>(v7879)
  t372 = extract<31:24>(v7879)
  t373 = extract<23:16>(v7879)
  t374 = extract<15:8>(v7879)
  t375 = extract<63:56>(v7897)
  t376 = extract<55:48>(v7897)
  t377 = extract<47:40>(v7897)
  t378 = extract<39:32>(v7897)
  t379 = extract<31:24>(v7897)
  t380 = extract<23:16>(v7897)
  t381 = extract<15:8>(v7897)
  t382 = extract<63:56>(v8513)
  t383 = extract<55:48>(v8513)
  t384 = extract<47:40>(v8513)
  t385 = extract<39:32>(v8513)
  t386 = extract<31:24>(v8513)
  t387 = extract<23:16>(v8513)
  t388 = extract<15:8>(v8513)
  t389 = extract<63:56>(v8559)
  t390 = extract<55:48>(v8559)
  t391 = extract<47:40>(v8559)
  t392 = extract<39:32>(v8559)
  t393 = extract<31:24>(v8559)
  t394 = extract<23:16>(v8559)
  t395 = extract<15:8>(v8559)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14022957a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14079d492: mov rbp, rsp
    rbp = v2770;

    // 0x14079d49c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14079d4a4: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14079d4e0: mov r10, rdi
    r10 = v2841;

    // 0x14079d4fd: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14079d518: mov r8, rdi
    r8 = v2905;

    // 0x14079d52d: sub rcx, rsi
    rcx = t1;

    // 0x14079d534: sub rcx, r14
    rcx = t2;

    // 0x14079d541: add rax, rcx
    rax = t3;

    // 0x14079d544: or r8, r10
    r8 = v2907;

    // 0x14079d54b: imul rax, r8
    rax = v2962;

    // 0x14079d54f: add r14, rsi
    r14 = t4;

    // 0x14079d55c: mov r11, r9
    r11 = v2886;

    // 0x14079d55f: xor r11, r10
    r11 = t5;

    // 0x14079d562: imul r11, r10
    r11 = t6;

    // 0x14079d566: mov rcx, r11
    rcx = v3011;

    // 0x14079d569: shr rcx, 0x3c
    rcx = t7;

    // 0x14079d56d: mov rdx, r11
    rdx = v3011;

    // 0x14079d570: shr rdx, 0x20
    rdx = t8;

    // 0x14079d574: shr rdx, cl
    rdx = t9;

    // 0x14079d577: add r14, rax
    r14 = t10;

    // 0x14079d57a: xor rdx, r11
    rdx = t11;

    // 0x14079d57d: imul rdx, r10
    rdx = t12;

    // 0x14079d58b: mov r10, r9
    r10 = v2886;

    // 0x14079d58e: xor r10, rax
    r10 = t13;

    // 0x14079d591: imul r10, rax
    r10 = t14;

    // 0x14079d595: mov rcx, r10
    rcx = v3070;

    // 0x14079d598: shr rcx, 0x3c
    rcx = t15;

    // 0x14079d59c: mov r11, r10
    r11 = v3070;

    // 0x14079d59f: shr r11, 0x20
    r11 = t16;

    // 0x14079d5a3: shr r11, cl
    r11 = t17;

    // 0x14079d5a6: xor r11, r10
    r11 = t18;

    // 0x14079d5a9: imul r11, rax
    r11 = t19;

    // 0x14079d5ad: xor r11, rdx
    r11 = t20;

    // 0x14079d5ba: xor r10, r11
    r10 = t21;

    // 0x14079d5c7: mov r11, r9
    r11 = v2886;

    // 0x14079d5ca: xor r11, rax
    r11 = t22;

    // 0x14079d5cd: imul r11, rax
    r11 = t23;

    // 0x14079d5d1: mov rcx, r11
    rcx = v3137;

    // 0x14079d5d4: shr rcx, 0x3c
    rcx = t24;

    // 0x14079d5d8: mov rbx, r11
    rbx = v3137;

    // 0x14079d5db: shr rbx, 0x20
    rbx = t25;

    // 0x14079d5df: shr rbx, cl
    rbx = t26;

    // 0x14079d5e2: xor rbx, r11
    rbx = t27;

    // 0x14079d5e5: imul rbx, rax
    rbx = t28;

    // 0x14079d5f3: mov r8, r15
    r8 = v2794;

    // 0x14079d605: xor rbx, rdx
    rbx = t29;

    // 0x14079d619: xor rcx, rbx
    rcx = t30;

    // 0x14079d61e: or rcx, r10
    rcx = t31;

    // 0x14079d621: sete al
    rax = t32;

    // 0x14079d62e: mov r11, r9
    r11 = v2886;

    // 0x14079d631: xor r11, r10
    r11 = t33;

    // 0x14079d634: imul r11, r10
    r11 = t34;

    // 0x14079d638: mov rcx, r11
    rcx = v3261;

    // 0x14079d63b: shr rcx, 0x3c
    rcx = t35;

    // 0x14079d63f: mov rbx, r11
    rbx = v3261;

    // 0x14079d642: shr rbx, 0x20
    rbx = t36;

    // 0x14079d646: shr rbx, cl
    rbx = t37;

    // 0x14079d649: xor rbx, r11
    rbx = t38;

    // 0x14079d64c: imul rbx, r10
    rbx = t39;

    // 0x14079d650: xor rbx, rdx
    rbx = t40;

    // 0x14079d663: sete r10b
    r10 = t41;

    // 0x14079d667: mov r15, r10
    r15 = v3325;

    // 0x14079d674: mov rbx, r9
    rbx = v2886;

    // 0x14079d677: xor rbx, r11
    rbx = t42;

    // 0x14079d67a: imul rbx, r11
    rbx = t43;

    // 0x14079d67e: mov rcx, rbx
    rcx = v3340;

    // 0x14079d681: shr rcx, 0x3c
    rcx = t44;

    // 0x14079d685: mov r10, rbx
    r10 = v3340;

    // 0x14079d688: shr r10, 0x20
    r10 = t45;

    // 0x14079d68c: shr r10, cl
    r10 = t46;

    // 0x14079d68f: and r15d, eax
    r15 = t47;

    // 0x14079d696: xor r10, rbx
    r10 = t48;

    // 0x14079d699: imul r10, r11
    r10 = t49;

    // 0x14079d6a7: mov r11, r9
    r11 = v2886;

    // 0x14079d6aa: xor r11, rax
    r11 = t50;

    // 0x14079d6ad: imul r11, rax
    r11 = t51;

    // 0x14079d6b1: mov rcx, r11
    rcx = v3410;

    // 0x14079d6b4: shr rcx, 0x3c
    rcx = t52;

    // 0x14079d6b8: mov rsi, r11
    rsi = v3410;

    // 0x14079d6bb: shr rsi, 0x20
    rsi = t53;

    // 0x14079d6bf: shr rsi, cl
    rsi = t54;

    // 0x14079d6c2: xor rsi, r11
    rsi = t55;

    // 0x14079d6c5: imul rsi, rax
    rsi = t56;

    // 0x14079d6d0: xor r10, rsi
    r10 = t57;

    // 0x14079d6d3: mov rax, rsi
    rax = v3446;

    // 0x14079d6e3: sete sil
    rsi = t58;

    // 0x14079d6f5: mov r11, r9
    r11 = v2886;

    // 0x14079d6ff: xor r11, r10
    r11 = t59;

    // 0x14079d702: imul r11, r10
    r11 = t60;

    // 0x14079d706: mov rcx, r11
    rcx = v3506;

    // 0x14079d709: shr rcx, 0x3c
    rcx = t61;

    // 0x14079d70d: mov rbx, r11
    rbx = v3506;

    // 0x14079d710: shr rbx, 0x20
    rbx = t62;

    // 0x14079d714: shr rbx, cl
    rbx = t63;

    // 0x14079d717: xor rbx, r11
    rbx = t64;

    // 0x14079d71a: imul rbx, r10
    rbx = t65;

    // 0x14079d71e: xor rbx, rax
    rbx = t66;

    // 0x14079d738: sete r10b
    r10 = t67;

    // 0x14079d74d: mov r11, r9
    r11 = v2886;

    // 0x14079d750: xor r11, rdx
    r11 = t68;

    // 0x14079d753: imul r11, rdx
    r11 = t69;

    // 0x14079d757: mov rcx, r11
    rcx = v3605;

    // 0x14079d75a: shr rcx, 0x3c
    rcx = t70;

    // 0x14079d75e: mov rbx, r11
    rbx = v3605;

    // 0x14079d761: shr rbx, 0x20
    rbx = t71;

    // 0x14079d765: shr rbx, cl
    rbx = t72;

    // 0x14079d768: xor rbx, r11
    rbx = t73;

    // 0x14079d76b: imul rbx, rdx
    rbx = t74;

    // 0x14079d76f: and sil, r10b
    rsi = t75;

    // 0x14079d772: and sil, byte ptr [rbp - 0x30]
    rsi = t76;

    // 0x14079d776: xor rbx, rax
    rbx = t77;

    // 0x14079d78b: sete al
    rax = t78;

    // 0x14079d7b6: or r13, rax
    r13 = v2822;

    // 0x14079d7b9: or r13, rcx
    r13 = v3738;

    // 0x14079d7c6: imul rax, r13
    rax = v3752;

    // 0x14079d7d7: imul rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14079d7f1: imul rax, r15
    rax = t79;

    // 0x14079d7f5: add rax, qword ptr [r12 + 0xc0]
    rax = t80;

    // 0x14079d804: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14079d80f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14079d827: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14079d833: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14079d860: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14079d86f: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14079d897: mov r14, r8
    r14 = v3179;

    // 0x14079d89d: mov r9, qword ptr [rbp - 0x10]
    r9 = v2933;

    // 0x14079d8a1: mov rcx, r9
    rcx = v3943;

    // 0x14079d8a4: sub rcx, rax
    rcx = t81;

    // 0x14079d8b1: add rdx, rcx
    rdx = t82;

    // 0x14079d8b4: mov r13, qword ptr [rbp - 0x20]
    r13 = v2970;

    // 0x14079d8b8: imul rdx, r13
    rdx = v3957;

    // 0x14079d8bc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2792;

    // 0x14079d8c0: add rax, rdi
    rax = t83;

    // 0x14079d8c3: add rax, rdx
    rax = t84;

    // 0x14079d8e5: mov rcx, r9
    rcx = v3943;

    // 0x14079d8e8: sub rcx, rax
    rcx = t85;

    // 0x14079d8f5: add rdx, rcx
    rdx = t86;

    // 0x14079d8f8: imul rdx, r13
    rdx = v4025;

    // 0x14079d8fc: add rax, rdi
    rax = t87;

    // 0x14079d8ff: add rax, rdx
    rax = t88;

    // 0x14079d933: mov rdi, rsi
    rdi = v3991;

    // 0x14079d93c: mov r15, rdi
    r15 = v4132;

    // 0x14079d951: mov r10, rsi
    r10 = v3991;

    // 0x14079d954: mov r8, rsi
    r8 = v3991;

    // 0x14079d999: mov r11, r8
    r11 = v4174;

    // 0x14079d9a0: mov r12, r11
    r12 = v4292;

    // 0x14079d9a7: mov r11, r8
    r11 = v4174;

    // 0x14079da1e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2933;

    // 0x14079da22: mov rcx, rdi
    rcx = v4495;

    // 0x14079da25: sub rcx, rax
    rcx = t89;

    // 0x14079da32: add rdx, rcx
    rdx = t90;

    // 0x14079da35: imul rdx, r13
    rdx = v4509;

    // 0x14079da39: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x14079da3d: add rax, r9
    rax = t91;

    // 0x14079da40: add rax, rdx
    rax = t92;

    // 0x14079da70: mov r13, qword ptr [rbp - 0x48]
    r13 = v4176;

    // 0x14079da8c: mov r8, qword ptr [rbp - 0x40]
    r8 = v4132;

    // 0x14079daaf: mov r12, qword ptr [rbp - 0x28]
    r12 = v4314;

    // 0x14079dae8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4292;

    // 0x14079db19: sub rdi, r10
    rdi = t93;

    // 0x14079db26: add rsi, rdi
    rsi = t94;

    // 0x14079db29: imul rsi, qword ptr [rbp - 0x20]
    rsi = v4875;

    // 0x14079db2e: add r10, r9
    r10 = t95;

    // 0x14079db31: add r10, rsi
    r10 = t96;

    // 0x14079db40: mov r10, qword ptr [rbp - 0x80]
    r10 = v4174;

    // 0x14079dbd1: mov r12, qword ptr [rbp - 0x18]
    r12 = v4292;

    // 0x14079dc00: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3179;

    // 0x14079dc07: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2933;

    // 0x14079dc0b: sub rcx, rdx
    rcx = t97;

    // 0x14079dc18: add rax, rcx
    rax = t98;

    // 0x14079dc1b: imul rax, qword ptr [rbp - 0x20]
    rax = v5243;

    // 0x14079dc20: mov r11, r9
    r11 = v4521;

    // 0x14079dc23: add rdx, r9
    rdx = t99;

    // 0x14079dc26: add rdx, rax
    rdx = t100;

    // 0x14079dc2d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4174;

    // 0x14079dc98: mov rax, qword ptr [rbp - 0x28]
    rax = v4314;

    // 0x14079dd07: mov rdi, rcx
    rdi = v5615;

    // 0x14079dd15: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3188;

    // 0x14079dd36: mov rdx, r11
    rdx = v5255;

    // 0x14079dd39: sub rdx, rsi
    rdx = t101;

    // 0x14079dd3c: add rdx, rcx
    rdx = t102;

    // 0x14079dd43: sub rdx, rdi
    rdx = v5671;

    // 0x14079dd50: add rcx, rdx
    rcx = t103;

    // 0x14079dd53: sub rax, rdi
    rax = v5644;

    // 0x14079dd56: add rdi, rsi
    rdi = v5632;

    // 0x14079dd5e: sub rax, rcx
    rax = v5701;

    // 0x14079dd61: add rdi, rcx
    rdi = v5709;

    // 0x14079dd69: add rdi, rax
    rdi = v5729;

    // 0x14079dd75: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3899;

    // 0x14079dd7c: mov rcx, r11
    rcx = v5762;

    // 0x14079dd82: mov r13, r11
    r13 = v5762;

    // 0x14079dd93: mov r8, rsi
    r8 = v5789;

    // 0x14079dda1: mov rdx, rdi
    rdx = v5802;

    // 0x14079ddaf: add rdx, rbx
    rdx = v5815;

    // 0x14079ddb2: mov r10, rdx
    r10 = v5819;

    // 0x14079ddb5: add rdx, r8
    rdx = v5795;

    // 0x14079ddd5: add rax, rax
    rax = v5855;

    // 0x14079dde2: add rdx, r12
    rdx = v5870;

    // 0x14079dde5: mov r8, rdx
    r8 = v5872;

    // 0x14079dde8: sub rdx, rax
    rdx = v5872;

    // 0x14079de20: mov r11, r9
    r11 = v5846;

    // 0x14079de67: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4174;

    // 0x14079de8c: mov r13, rsi
    r13 = v6104;

    // 0x14079de96: mov r8, qword ptr [rbp - 0x48]
    r8 = v4176;

    // 0x14079deab: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4132;

    // 0x14079debf: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4895;

    // 0x14079decc: mov rdi, rsi
    rdi = v6199;

    // 0x14079dee1: mov r9, qword ptr [rbp - 0x28]
    r9 = v4314;

    // 0x14079df06: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4292;

    // 0x14079df17: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5265;

    // 0x14079df3b: mov rbx, r11
    rbx = v6097;

    // 0x14079df4f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2886;

    // 0x14079df56: xor rsi, rax
    rsi = t104;

    // 0x14079df59: imul rsi, rax
    rsi = t105;

    // 0x14079df5d: mov rcx, rsi
    rcx = v6442;

    // 0x14079df60: shr rcx, 0x3c
    rcx = t106;

    // 0x14079df64: mov rdi, rsi
    rdi = v6442;

    // 0x14079df67: shr rdi, 0x20
    rdi = t107;

    // 0x14079df6b: shr rdi, cl
    rdi = t108;

    // 0x14079df6e: xor rdi, rsi
    rdi = t109;

    // 0x14079df71: imul rdi, rax
    rdi = t110;

    // 0x14079df75: xor rdi, qword ptr [rbp - 0x90]
    rdi = t111;

    // 0x14079df86: add rax, rdi
    rax = t112;

    // 0x14079df93: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3834;

    // 0x14079df9a: mov r8, r12
    r8 = v6501;

    // 0x14079dfa4: mov rcx, r8
    rcx = v6512;

    // 0x14079dfab: mov rdi, r8
    rdi = v6512;

    // 0x14079dfbf: mov r10, r12
    r10 = v6501;

    // 0x14079dfc9: mov rcx, r10
    rcx = v6552;

    // 0x14079dfd0: mov r11, r10
    r11 = v6552;

    // 0x14079e002: mov r9, r12
    r9 = v6501;

    // 0x14079e00c: mov rcx, r9
    rcx = v6630;

    // 0x14079e013: mov r11, r9
    r11 = v6630;

    // 0x14079e03e: mov r9, r12
    r9 = v6501;

    // 0x14079e048: mov rcx, r9
    rcx = v6697;

    // 0x14079e04f: mov r11, r9
    r11 = v6697;

    // 0x14079e073: mov r14, qword ptr [rbp - 0x68]
    r14 = v2873;

    // 0x14079e07b: add rdx, rbx
    rdx = v6410;

    // 0x14079e07e: imul rax, qword ptr [rbp - 0x70]
    rax = t113;

    // 0x14079e083: mov r11, qword ptr [rbp - 0x20]
    r11 = v5615;

    // 0x14079e08a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3179;

    // 0x14079e09b: sub r9, rax
    r9 = t114;

    // 0x14079e0b7: mov rsi, rcx
    rsi = v6829;

    // 0x14079e0c8: mov r11, r12
    r11 = v6501;

    // 0x14079e0d2: mov rcx, r11
    rcx = v6860;

    // 0x14079e0d9: mov rbx, r11
    rbx = v6860;

    // 0x14079e0f1: add r9, rax
    r9 = v6774;

    // 0x14079e0f4: mov rax, rbx
    rax = v6900;

    // 0x14079e0f7: sub rax, r9
    rax = t115;

    // 0x14079e104: add r15, rax
    r15 = t116;

    // 0x14079e115: mov rdi, r13
    rdi = v6152;

    // 0x14079e118: xor rdi, rax
    rdi = v6950;

    // 0x14079e11f: mov rcx, rdi
    rcx = v6961;

    // 0x14079e126: mov r10, rdi
    r10 = v6961;

    // 0x14079e130: add r15, r9
    r15 = v6918;

    // 0x14079e144: mov r9, r13
    r9 = v6152;

    // 0x14079e147: xor r9, rax
    r9 = v7009;

    // 0x14079e14e: mov rcx, r9
    rcx = v7020;

    // 0x14079e155: mov rdi, r9
    rdi = v7020;

    // 0x14079e176: sub rax, r15
    rax = t117;

    // 0x14079e1a5: mov r11, r13
    r11 = v6152;

    // 0x14079e1a8: xor r11, r10
    r11 = v7116;

    // 0x14079e1af: mov rcx, r11
    rcx = v7127;

    // 0x14079e1b6: mov rbx, r11
    rbx = v7127;

    // 0x14079e1bd: shr rbx, cl
    rbx = v7142;

    // 0x14079e1eb: mov r10, r13
    r10 = v6152;

    // 0x14079e1ee: xor r10, r9
    r10 = v7196;

    // 0x14079e1f5: mov rcx, r10
    rcx = v7207;

    // 0x14079e1fc: mov r11, r10
    r11 = v7207;

    // 0x14079e210: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5741;

    // 0x14079e248: mov rbx, rsi
    rbx = v7298;

    // 0x14079e255: mov r11, r13
    r11 = v6152;

    // 0x14079e258: xor r11, r9
    r11 = v7307;

    // 0x14079e25f: mov rcx, r11
    rcx = v7318;

    // 0x14079e266: mov r13, r11
    r13 = v7318;

    // 0x14079e27a: mov rcx, r13
    rcx = v7358;

    // 0x14079e27d: sub rcx, r15
    rcx = t118;

    // 0x14079e280: sub rcx, rax
    rcx = v7367;

    // 0x14079e28d: add rdi, rcx
    rdi = t119;

    // 0x14079e290: mov r11, qword ptr [rbp - 0x98]
    r11 = v2886;

    // 0x14079e297: xor r11, r9
    r11 = t120;

    // 0x14079e29a: imul r11, r9
    r11 = t121;

    // 0x14079e29e: mov rcx, r11
    rcx = v7402;

    // 0x14079e2a1: shr rcx, 0x3c
    rcx = t122;

    // 0x14079e2a5: mov rsi, r11
    rsi = v7402;

    // 0x14079e2a8: shr rsi, 0x20
    rsi = t123;

    // 0x14079e2ac: shr rsi, cl
    rsi = t124;

    // 0x14079e2af: xor rsi, r11
    rsi = t125;

    // 0x14079e2b2: imul rsi, r9
    rsi = t126;

    // 0x14079e2b6: xor rsi, qword ptr [rbp - 0xe0]
    rsi = t127;

    // 0x14079e2c9: add rcx, r15
    rcx = v6990;

    // 0x14079e2cc: mov r9, rsi
    r9 = v7442;

    // 0x14079e2cf: sub r9, r15
    r9 = t128;

    // 0x14079e2d2: sub r9, rax
    r9 = v7476;

    // 0x14079e2d5: sub r9, rdi
    r9 = v7484;

    // 0x14079e2d8: mov r10, r8
    r10 = v6782;

    // 0x14079e2eb: sub rdi, rcx
    rdi = t129;

    // 0x14079e2f5: mov r11, rax
    r11 = v7521;

    // 0x14079e2fc: sub r9, rdi
    r9 = v7492;

    // 0x14079e309: add rax, r9
    rax = t130;

    // 0x14079e30c: add rcx, qword ptr [rbp - 0xc0]
    rcx = t131;

    // 0x14079e313: add rcx, rdi
    rcx = v7558;

    // 0x14079e320: add rsi, rcx
    rsi = t132;

    // 0x14079e323: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3689;

    // 0x14079e32e: add rsi, rax
    rsi = v7576;

    // 0x14079e331: mov r9, rsi
    r9 = v7590;

    // 0x14079e338: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3860;

    // 0x14079e33f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3821;

    // 0x14079e346: sub rdi, rsi
    rdi = t133;

    // 0x14079e349: or rdx, r11
    rdx = v7527;

    // 0x14079e34c: mov rax, qword ptr [rbp - 0x10]
    rax = v6801;

    // 0x14079e350: or rax, qword ptr [rbp - 0x20]
    rax = v7079;

    // 0x14079e354: or rax, qword ptr [rbp - 0x28]
    rax = v6829;

    // 0x14079e358: or rax, rdx
    rax = v7623;

    // 0x14079e35b: mov r11, rbx
    r11 = v7305;

    // 0x14079e365: or rax, rbx
    rax = v7305;

    // 0x14079e36c: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x14079e376: add rax, rsi
    rax = v7611;

    // 0x14079e38a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3834;

    // 0x14079e3ae: mov r9, qword ptr [rbp - 0x120]
    r9 = v2905;

    // 0x14079e3be: mov r12, qword ptr [rbp - 0xe8]
    r12 = v3707;

    // 0x14079e3c8: mov rbx, r9
    rbx = v7749;

    // 0x14079e3d2: or rdi, rdx
    rdi = v7785;

    // 0x14079e3d5: imul rdi, rcx
    rdi = v7730;

    // 0x14079e3ed: mov rax, qword ptr [rbp - 0x100]
    rax = v3720;

    // 0x14079e3f4: or rax, r9
    rax = v7749;

    // 0x14079e3f7: or rax, rdx
    rax = v7829;

    // 0x14079e3fe: or rax, r11
    rax = v7836;

    // 0x14079e401: mov rcx, rax
    rcx = v7854;

    // 0x14079e40e: imul rax, rcx
    rax = v7863;

    // 0x14079e41f: imul r11, qword ptr [rbp - 0xf8]
    r11 = v3847;

    // 0x14079e427: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3912;

    // 0x14079e42e: sub r8, rsi
    r8 = t134;

    // 0x14079e435: add r8, rsi
    r8 = v7611;

    // 0x14079e442: mov rdx, r10
    rdx = v7500;

    // 0x14079e448: mov rax, qword ptr [rbp - 0x108]
    rax = v3886;

    // 0x14079e45c: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3873;

    // 0x14079e47a: mov eax, dword ptr [rbp - 0x9c]
    rax = t135;

    // 0x14079e480: and al, byte ptr [rbp - 1]
    rax = t136;

    // 0x14079e483: mov r10, qword ptr [rbp - 0x30]
    r10 = v2841;

    // 0x14079e487: and al, r10b
    rax = t137;

    // 0x14079e48d: mov r11, qword ptr [rbp - 0x118]
    r11 = v3581;

    // 0x14079e4a5: mov rax, rbx
    rax = v7776;

    // 0x14079e4b3: or rax, r11
    rax = v8045;

    // 0x14079e4b6: imul rsi, rax
    rsi = v7948;

    // 0x14079e4ba: mul r9
    rax = v7940;

    // 0x14079e4bd: or rdx, rsi
    rdx = v8054;

    // 0x14079e4f5: mov r12, r15
    r12 = v7677;

    // 0x14079e502: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3808;

    // 0x14079e51a: imul rsi, qword ptr [rbp - 0x70]
    rsi = t138;

    // 0x14079e51f: mov r8, qword ptr [rbp - 0x28]
    r8 = v6829;

    // 0x14079e531: add r10, rsi
    r10 = t139;

    // 0x14079e534: mov rax, qword ptr [rbp - 0x10]
    rax = v6801;

    // 0x14079e53c: sub rsi, r10
    rsi = v8163;

    // 0x14079e549: add rdx, rsi
    rdx = t140;

    // 0x14079e550: mov r9, rdx
    r9 = v8207;

    // 0x14079e557: or r8, rax
    r8 = v8183;

    // 0x14079e57b: sub r11, rcx
    r11 = v8143;

    // 0x14079e58b: mov rax, qword ptr [rbp - 0x20]
    rax = v7079;

    // 0x14079e593: add rcx, rbx
    rcx = v8290;

    // 0x14079e5a4: sub rdx, rcx
    rdx = v8313;

    // 0x14079e5a7: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7305;

    // 0x14079e5da: sub rsi, r9
    rsi = v8189;

    // 0x14079e5e7: add r13, rsi
    r13 = t141;

    // 0x14079e5ee: sub rsi, r13
    rsi = v8367;

    // 0x14079e5fb: add r15, rsi
    r15 = t142;

    // 0x14079e602: or rdi, rax
    rdi = v8288;

    // 0x14079e605: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3899;

    // 0x14079e60c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6097;

    // 0x14079e617: mov rax, qword ptr [rbp - 0x80]
    rax = v4174;

    // 0x14079e61e: sub rax, r8
    rax = v8436;

    // 0x14079e625: add rcx, r8
    rcx = v8420;

    // 0x14079e628: sub r9, r8
    r9 = v8422;

    // 0x14079e62b: add rcx, rax
    rcx = v8456;

    // 0x14079e62e: sub r9, rax
    r9 = v8464;

    // 0x14079e631: mov rax, qword ptr [rbp - 0x40]
    rax = v7623;

    // 0x14079e639: add r9, rcx
    r9 = v8472;

    // 0x14079e644: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3768;

    // 0x14079e661: mov r9, qword ptr [rbp - 0x98]
    r9 = v2886;

    // 0x14079e668: sub rcx, r9
    rcx = t143;

    // 0x14079e675: add r8, rcx
    r8 = t144;

    // 0x14079e67c: add r8, r9
    r8 = v8535;

    // 0x14079e687: sub r11, rbx
    r11 = v8270;

    // 0x14079e68a: sub r11, rdx
    r11 = v8578;

    // 0x14079e69a: add rdx, qword ptr [rbp - 0x70]
    rdx = v8294;

    // 0x14079e69e: mov r9, qword ptr [rbp - 0x48]
    r9 = v7521;

    // 0x14079e6a6: add rdx, rcx
    rdx = v8614;

    // 0x14079e6b3: sub rcx, rdx
    rcx = v8626;

    // 0x14079e6c0: add rdi, rdx
    rdi = v8636;

    // 0x14079e6c3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3689;

    // 0x14079e6ce: add rdi, rcx
    rdi = v8638;

    // 0x14079e6e3: add rax, qword ptr [rbp - 0x18]
    rax = v8671;

    // 0x14079e6f1: add rcx, qword ptr [rbp - 0x10]
    rcx = v8681;

    // 0x14079e6f9: add rcx, rax
    rcx = v8683;

    // 0x14079e70e: sub rax, r14
    rax = v8714;

    // 0x14079e71b: add rcx, r14
    rcx = v8724;

    // 0x14079e722: add rcx, rax
    rcx = v8726;

    // 0x14079e737: add rax, qword ptr [rbp - 0x68]
    rax = t145;

    // 0x14079e73f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8251;

    // 0x14079e743: add rcx, rax
    rcx = v8771;

    // 0x14079e74e: sub rsi, r15
    rsi = v8389;

    // 0x14079e75b: add rax, rsi
    rax = t146;

    // 0x14079e762: sub rsi, rax
    rsi = v8792;

    // 0x14079e76f: add rcx, rsi
    rcx = t147;

    // 0x14079e776: add r10, qword ptr [rbp - 0x130]
    r10 = v3789;

    // 0x14079e77d: add r10, qword ptr [rbp - 0x30]
    r10 = v8836;

    // 0x14079e781: add r10, r13
    r10 = v8844;

    // 0x14079e784: add r10, r15
    r10 = v8852;

    // 0x14079e787: add r10, rax
    r10 = v8860;

    // 0x14079e78a: add r10, rcx
    r10 = v8868;

    // 0x14079e797: add rax, r10
    rax = t148;

    // 0x14079e79a: add rax, qword ptr [rbp - 0x58]
    rax = t149;

    // 0x14079e7a5: pop rbp
    rbp = v2057;

    // 0x1403f725e: mov rsp, r12
    rsp = v8139;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7690;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7808;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7879;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7897;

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
    rax = v8494;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8513;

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
    rdi = v8559;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f726e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x14044bae8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022958b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022959c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14079d491: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14079d4c6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7ba1979c29892b41;

    // 0x14079d4d9: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7ba1979c29892b42;

    // 0x14079d4e3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2841;

    // 0x14079d4f3: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7ef3a731170aa1f2;

    // 0x14079d4f9: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2873;

    // 0x14079d511: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7ef3a731170aa1f1;

    // 0x14079d51b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2905;

    // 0x14079d529: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t234;
    *(uint8_t*)0x7fff001fede6 = t235;
    *(uint8_t*)0x7fff001fede5 = t236;
    *(uint8_t*)0x7fff001fede4 = t237;
    *(uint8_t*)0x7fff001fede3 = t238;
    *(uint8_t*)0x7fff001fede2 = t239;
    *(uint8_t*)0x7fff001fede1 = t240;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14079d530: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x14079d547: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2970;

    // 0x14079d601: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3188;

    // 0x14079d608: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t248;
    *(uint8_t*)0x7fff001feda6 = t249;
    *(uint8_t*)0x7fff001feda5 = t250;
    *(uint8_t*)0x7fff001feda4 = t251;
    *(uint8_t*)0x7fff001feda3 = t252;
    *(uint8_t*)0x7fff001feda2 = t253;
    *(uint8_t*)0x7fff001feda1 = t254;
    *(uint64_t*)0x7fff001feda0 = v3055;

    // 0x14079d660: cmp rbx, rcx
    *(bytes<0>*)<sym> = t255;

    // 0x14079d68f: and r15d, eax
    *(bytes<0>*)<sym> = t256;

    // 0x14079d692: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t257;
    *(uint8_t*)0x7fff001fedc6 = t258;
    *(uint8_t*)0x7fff001fedc5 = t259;
    *(uint8_t*)0x7fff001fedc4 = t260;
    *(uint8_t*)0x7fff001fedc3 = t261;
    *(uint8_t*)0x7fff001fedc2 = t262;
    *(uint8_t*)0x7fff001fedc1 = t263;
    *(uint64_t*)0x7fff001fedc0 = v3370;

    // 0x14079d6e0: cmp r10, rcx
    *(bytes<0>*)<sym> = t264;

    // 0x14079d6e7: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t265;
    *(uint8_t*)0x7fff001fee2f = t265;

    // 0x14079d6f8: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t266;
    *(uint8_t*)0x7fff001fed9e = t267;
    *(uint8_t*)0x7fff001fed9d = t268;
    *(uint8_t*)0x7fff001fed9c = t269;
    *(uint8_t*)0x7fff001fed9b = t270;
    *(uint8_t*)0x7fff001fed9a = t271;
    *(uint8_t*)0x7fff001fed99 = t272;
    *(uint64_t*)0x7fff001fed98 = v2886;

    // 0x14079d721: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t273;
    *(uint8_t*)0x7fff001fed56 = t274;
    *(uint8_t*)0x7fff001fed55 = t275;
    *(uint8_t*)0x7fff001fed54 = t276;
    *(uint8_t*)0x7fff001fed53 = t277;
    *(uint8_t*)0x7fff001fed52 = t278;
    *(uint8_t*)0x7fff001fed51 = t279;
    *(uint64_t*)0x7fff001fed50 = v3466;

    // 0x14079d735: cmp rbx, rcx
    *(bytes<0>*)<sym> = t280;

    // 0x14079d73c: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3581;

    // 0x14079d783: cmp rbx, r10
    *(bytes<0>*)<sym> = t281;

    // 0x14079d78e: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t282;
    *(uint32_t*)0x7fff001fed94 = t283;

    // 0x14079d79a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3689;

    // 0x14079d7a5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3707;

    // 0x14079d7af: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3720;

    // 0x14079d7e0: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t284;
    *(uint8_t*)0x7fff001fed0e = t285;
    *(uint8_t*)0x7fff001fed0d = t286;
    *(uint8_t*)0x7fff001fed0c = t287;
    *(uint8_t*)0x7fff001fed0b = t288;
    *(uint8_t*)0x7fff001fed0a = t289;
    *(uint8_t*)0x7fff001fed09 = t290;
    *(uint64_t*)0x7fff001fed08 = v3768;

    // 0x14079d7fd: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t291;
    *(uint8_t*)0x7fff001fed06 = t292;
    *(uint8_t*)0x7fff001fed05 = t293;
    *(uint8_t*)0x7fff001fed04 = t294;
    *(uint8_t*)0x7fff001fed03 = t295;
    *(uint8_t*)0x7fff001fed02 = t296;
    *(uint8_t*)0x7fff001fed01 = t297;
    *(uint64_t*)0x7fff001fed00 = v3789;

    // 0x14079d808: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x8e;
    *(uint8_t*)0x7fff001fed76 = 0x3f;
    *(uint8_t*)0x7fff001fed75 = 0x9d;
    *(uint8_t*)0x7fff001fed74 = 0x85;
    *(uint8_t*)0x7fff001fed73 = 0x1b;
    *(uint8_t*)0x7fff001fed72 = 0x6d;
    *(uint8_t*)0x7fff001fed71 = 0x1e;
    *(uint64_t*)0x7fff001fed70 = v3808;

    // 0x14079d814: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t298;
    *(uint8_t*)0x7fff001fed5e = t299;
    *(uint8_t*)0x7fff001fed5d = t300;
    *(uint8_t*)0x7fff001fed5c = t301;
    *(uint8_t*)0x7fff001fed5b = t302;
    *(uint8_t*)0x7fff001fed5a = t303;
    *(uint8_t*)0x7fff001fed59 = t304;
    *(uint64_t*)0x7fff001fed58 = v3821;

    // 0x14079d820: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v3834;

    // 0x14079d82c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t305;
    *(uint8_t*)0x7fff001fed3e = t306;
    *(uint8_t*)0x7fff001fed3d = t307;
    *(uint8_t*)0x7fff001fed3c = t308;
    *(uint8_t*)0x7fff001fed3b = t309;
    *(uint8_t*)0x7fff001fed3a = t310;
    *(uint8_t*)0x7fff001fed39 = t311;
    *(uint64_t*)0x7fff001fed38 = v3847;

    // 0x14079d83b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t312;
    *(uint8_t*)0x7fff001fed66 = t313;
    *(uint8_t*)0x7fff001fed65 = t314;
    *(uint8_t*)0x7fff001fed64 = t315;
    *(uint8_t*)0x7fff001fed63 = t316;
    *(uint8_t*)0x7fff001fed62 = t317;
    *(uint8_t*)0x7fff001fed61 = t318;
    *(uint64_t*)0x7fff001fed60 = v3860;

    // 0x14079d84a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3873;

    // 0x14079d859: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3886;

    // 0x14079d868: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3899;

    // 0x14079d877: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t319;
    *(uint8_t*)0x7fff001fed46 = t320;
    *(uint8_t*)0x7fff001fed45 = t321;
    *(uint8_t*)0x7fff001fed44 = t322;
    *(uint8_t*)0x7fff001fed43 = t323;
    *(uint8_t*)0x7fff001fed42 = t324;
    *(uint8_t*)0x7fff001fed41 = t325;
    *(uint64_t*)0x7fff001fed40 = v3912;

    // 0x14079d888: mov word ptr [rax + r14], cx
    *(uint16_t*)0x7fff001fecf8 = 0x0;

    // 0x14079d8e1: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x50;
    *(uint8_t*)0x7fff001fedbe = 0x29;
    *(uint8_t*)0x7fff001fedbd = 0x6f;
    *(uint8_t*)0x7fff001fedbc = 0x73;
    *(uint8_t*)0x7fff001fedbb = 0x67;
    *(uint8_t*)0x7fff001fedba = 0x23;
    *(uint8_t*)0x7fff001fedb9 = 0x4d;
    *(uint64_t*)0x7fff001fedb8 = v3179;

    // 0x14079d910: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x14079d93f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4132;

    // 0x14079d94e: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14079d95b: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v4176;

    // 0x14079d96a: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079d970: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x2eca32;

    // 0x14079d992: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x14079d9a3: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4292;

    // 0x14079d9ae: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4314;

    // 0x14079d9c3: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079d9d2: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079d9df: cmp edx, edi
    *(bytes<0>*)<sym> = 0x15c8ff;

    // 0x14079da0d: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fecf8 = v4466;

    // 0x14079da48: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4174;

    // 0x14079da7f: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079da89: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x1c98a7;

    // 0x14079dac7: test ebx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dad6: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dae6: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1e7d2c;

    // 0x14079db34: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t326;
    *(uint8_t*)0x7fff001fedae = t327;
    *(uint8_t*)0x7fff001fedad = t328;
    *(uint8_t*)0x7fff001fedac = t329;
    *(uint8_t*)0x7fff001fedab = t330;
    *(uint8_t*)0x7fff001fedaa = t331;
    *(uint8_t*)0x7fff001feda9 = t332;
    *(uint64_t*)0x7fff001feda8 = v4895;

    // 0x14079db71: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079db77: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x6dcdb;

    // 0x14079db8d: mov qword ptr [r11 + rax], rcx
    *(uint64_t*)0x7fff001fecf8 = v4849;

    // 0x14079dbb0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dbbe: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dbcf: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x3870e2;

    // 0x14079dc29: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
    *(uint64_t*)0x7fff001fee20 = v5265;

    // 0x14079dc60: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dc68: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dca8: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dcaf: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dcc1: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dd01: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf37827500c91f1ae;

    // 0x14079dd0a: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5615;

    // 0x14079dd6c: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x46;
    *(uint8_t*)0x7fff001fedfe = 0x1b;
    *(uint8_t*)0x7fff001fedfd = 0xf4;
    *(uint8_t*)0x7fff001fedfc = 0xb7;
    *(uint8_t*)0x7fff001fedfb = 0xa6;
    *(uint8_t*)0x7fff001fedfa = 0x3f;
    *(uint8_t*)0x7fff001fedf9 = 0x31;
    *(uint64_t*)0x7fff001fedf8 = v5741;

    // 0x14079de29: cmp rbx, r10
    *(bytes<0>*)<sym> = v5815;

    // 0x14079de2f: cmp r9, r10
    *(bytes<0>*)<sym> = v5846;

    // 0x14079de4a: cmp r8, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079de53: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dea3: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079dea8: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x34e444;

    // 0x14079dec6: mov qword ptr [rcx + rdi], r15
    *(uint64_t*)0x7fff001fecf8 = v5213;

    // 0x14079deee: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14079df03: cmp edi, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x251bcd;

    // 0x14079df1b: mov qword ptr [rax + rcx], r14
    *(uint8_t*)0x7fff001fecff = 0xbd;
    *(uint8_t*)0x7fff001fecfe = 0x75;
    *(uint8_t*)0x7fff001fecfd = 0x81;
    *(uint8_t*)0x7fff001fecfc = 0x44;
    *(uint8_t*)0x7fff001fecfb = 0x49;
    *(uint8_t*)0x7fff001fecfa = 0x37;
    *(uint8_t*)0x7fff001fecf9 = 0x22;
    *(uint64_t*)0x7fff001fecf8 = v5591;

    // 0x14079df3e: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xb4;
    *(uint8_t*)0x7fff001fede6 = 0x73;
    *(uint8_t*)0x7fff001fede5 = 0xee;
    *(uint8_t*)0x7fff001fede4 = 0x7a;
    *(uint8_t*)0x7fff001fede3 = 0xc7;
    *(uint8_t*)0x7fff001fede2 = 0xc8;
    *(uint8_t*)0x7fff001fede1 = 0xba;
    *(uint64_t*)0x7fff001fede0 = v6097;

    // 0x14079e0a1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6801;

    // 0x14079e0ba: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6829;

    // 0x14079e0ed: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x87;
    *(uint8_t*)0x7fff001fedd6 = 0x72;
    *(uint8_t*)0x7fff001fedd5 = 0x18;
    *(uint8_t*)0x7fff001fedd4 = 0x11;
    *(uint8_t*)0x7fff001fedd3 = 0x44;
    *(uint8_t*)0x7fff001fedd2 = 0x5d;
    *(uint8_t*)0x7fff001fedd1 = 0xfa;
    *(uint64_t*)0x7fff001fedd0 = v6900;

    // 0x14079e17c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7079;

    // 0x14079e214: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v6766;

    // 0x14079e22f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xee16f8cc554ca769;

    // 0x14079e2bd: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t340;
    *(uint8_t*)0x7fff001fedce = t341;
    *(uint8_t*)0x7fff001fedcd = t342;
    *(uint8_t*)0x7fff001fedcc = t343;
    *(uint8_t*)0x7fff001fedcb = t344;
    *(uint8_t*)0x7fff001fedca = t345;
    *(uint8_t*)0x7fff001fedc9 = t346;
    *(uint64_t*)0x7fff001fedc8 = v7442;

    // 0x14079e2f8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7521;

    // 0x14079e334: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t347;
    *(uint8_t*)0x7fff001fedde = t348;
    *(uint8_t*)0x7fff001feddd = t349;
    *(uint8_t*)0x7fff001feddc = t350;
    *(uint8_t*)0x7fff001feddb = t351;
    *(uint8_t*)0x7fff001fedda = t352;
    *(uint8_t*)0x7fff001fedd9 = t353;
    *(uint64_t*)0x7fff001fedd8 = v7590;

    // 0x14079e35e: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7305;

    // 0x14079e373: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t354;
    *(uint8_t*)0x7fff001fee46 = t355;
    *(uint8_t*)0x7fff001fee45 = t356;
    *(uint8_t*)0x7fff001fee44 = t357;
    *(uint8_t*)0x7fff001fee43 = t358;
    *(uint8_t*)0x7fff001fee42 = t359;
    *(uint8_t*)0x7fff001fee41 = t360;
    *(uint64_t*)0x7fff001fee40 = v7598;

    // 0x14079e379: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t361;
    *(uint8_t*)0x7fff001fee4e = t362;
    *(uint8_t*)0x7fff001fee4d = t363;
    *(uint8_t*)0x7fff001fee4c = t364;
    *(uint8_t*)0x7fff001fee4b = t365;
    *(uint8_t*)0x7fff001fee4a = t366;
    *(uint8_t*)0x7fff001fee49 = t367;
    *(uint64_t*)0x7fff001fee48 = v7690;

    // 0x14079e3e9: mov qword ptr [r15 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7808;

    // 0x14079e3fa: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7623;

    // 0x14079e476: mov qword ptr [r15 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
    *(uint64_t*)0x7fff001fee90 = v7879;

    // 0x14079e47a: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t283;

    // 0x14079e4c6: mov qword ptr [r15 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
    *(uint64_t*)0x7fff001feec8 = v7897;

    // 0x14079e4e7: mov qword ptr [r15 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8109;

    // 0x14079e4ee: mov qword ptr [r15 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8099;

    // 0x14079e553: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8207;

    // 0x14079e577: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xbc;
    *(uint8_t*)0x7fff001fee0e = 0x1;
    *(uint8_t*)0x7fff001fee0d = 0x29;
    *(uint8_t*)0x7fff001fee0c = 0x47;
    *(uint8_t*)0x7fff001fee0b = 0x28;
    *(uint8_t*)0x7fff001fee0a = 0xc5;
    *(uint8_t*)0x7fff001fee09 = 0xd0;
    *(uint64_t*)0x7fff001fee08 = v8251;

    // 0x14079e596: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8294;

    // 0x14079e5c0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8331;

    // 0x14079e5d2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8348;

    // 0x14079e63c: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v8494;

    // 0x14079e64b: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
    *(uint64_t*)0x7fff001fef40 = v8513;

    // 0x14079e67f: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
    *(uint64_t*)0x7fff001fef98 = v8559;

    // 0x14079e6d1: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xd1;
    *(uint8_t*)0x7fff001fefde = 0x7f;
    *(uint8_t*)0x7fff001fefdd = 0xf7;
    *(uint8_t*)0x7fff001fefdc = 0xf9;
    *(uint8_t*)0x7fff001fefdb = 0x99;
    *(uint8_t*)0x7fff001fefda = 0xb3;
    *(uint8_t*)0x7fff001fefd9 = 0xd7;
    *(uint64_t*)0x7fff001fefd8 = v8652;

    // 0x14079e6fc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x1b;
    *(uint8_t*)0x7fff001fefe6 = 0x70;
    *(uint8_t*)0x7fff001fefe5 = 0xcd;
    *(uint8_t*)0x7fff001fefe4 = 0x38;
    *(uint8_t*)0x7fff001fefe3 = 0x43;
    *(uint8_t*)0x7fff001fefe2 = 0xc8;
    *(uint8_t*)0x7fff001fefe1 = 0xd7;
    *(uint64_t*)0x7fff001fefe0 = v8695;

    // 0x14079e725: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x16;
    *(uint8_t*)0x7fff001fefee = 0x8b;
    *(uint8_t*)0x7fff001fefed = 0xe;
    *(uint8_t*)0x7fff001fefec = 0x76;
    *(uint8_t*)0x7fff001fefeb = 0x93;
    *(uint8_t*)0x7fff001fefea = 0xc6;
    *(uint8_t*)0x7fff001fefe9 = 0x33;
    *(uint64_t*)0x7fff001fefe8 = v8738;

    // 0x14079e746: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xbc;
    *(uint8_t*)0x7fff001feff6 = 0x1;
    *(uint8_t*)0x7fff001feff5 = 0x29;
    *(uint8_t*)0x7fff001feff4 = 0x47;
    *(uint8_t*)0x7fff001feff3 = 0x28;
    *(uint8_t*)0x7fff001feff2 = 0xc5;
    *(uint8_t*)0x7fff001feff1 = 0xd0;
    *(uint64_t*)0x7fff001feff0 = v8773;

    // 0x1403f7261: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x72;
    *(uint64_t*)0x7fff001fee38 = 0x1403f7266;

    // 0x1403f726e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x72;
    *(uint64_t*)0x7fff001feff8 = 0x1403f7272;

    // 0xb473ee7ac7c8d021: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0xd8;
```
