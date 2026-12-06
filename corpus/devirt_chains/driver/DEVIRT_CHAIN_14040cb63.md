# Devirtualized pseudocode — chain driver_14040cb63

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040cb63` |
| seed | `0xfc1e93294740838a` |
| insns_emulated | `4000` |
| expected_insns | `1431` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa079e2f26edf4288` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1358 |
| raw mem_writes | 6477 |
| stmts after lifting | 2963 |
| constant-only writes before fold | 1707 |
| constant-only writes after fold  | 1707 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 973 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0xa079e2f26edf2f30
   rcx = 0xc4fd1df65d34e8f6
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa079e2f26edf428a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2822)
    t4 = zext<?>(v2825)
    t5 = (v2833 >> 0x1a)
    t6 = zext<?>(v2842)
    t7 = zext<?>(v2845)
    t8 = zext<?>(v2861)
    t9 = zext<?>(v2872)
   t10 = (v2862 << 0x1a)
   t11 = (v2826 | v2880)
   t12 = (v2807 >> 0x34)
   t13 = concat(extract<63:16>(v2894), (extract<15:0>(v2894) + zext<?>(v2903)))
   t14 = zext<?>(v2918)
   t15 = (v2919 << 0x34)
   t16 = (v2887 & v2928)
   t17 = (v2930 | v2921)
   t18 = (v2980 - v2937)
   t19 = (v3052 + v2057)
   t20 = zext<?>(v3254)
   t21 = zext<?>(v3257)
   t22 = (v3265 >> 0x1a)
   t23 = concat(0x0, ((v3283 == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v3291)
   t25 = (v3294 << 0x1a)
   t26 = (v3258 | v3296)
   t27 = (v3310 >> 0x34)
   t28 = concat(0x0, ((v3357 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v3361)
   t30 = zext<?>(v3369)
   t31 = (v3370 << 0x34)
   t32 = (v3303 & v2928)
   t33 = (v3385 | v3378)
   t34 = (v3399 - v3392)
   t35 = zext<?>(v3623)
   t36 = zext<?>(v3626)
   t37 = zext<?>(v3634)
   t38 = zext<?>(v3637)
   t39 = zext<?>(v3646)
   t40 = (v3654 >> 0x1a)
   t41 = concat(0x0, (((~(v3692) & ~(v3696)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v3700)
   t43 = zext<?>(v3726)
   t44 = zext<?>(v3744)
   t45 = (v3745 << 0x1a)
   t46 = (v3647 | v3768)
   t47 = zext<?>(v3782)
   t48 = (v3185 >> 0x34)
   t49 = concat(0x0, (((~(v3813) & ~(v3817)) == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, ((v3833 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3837)
   t52 = zext<?>(v3845)
   t53 = zext<?>(v3866)
   t54 = concat(extract<63:16>(v3883), ((extract<15:0>(v3845) + extract<15:0>(v3853)) + zext<?>(v3877)))
   t55 = zext<?>(v3894)
   t56 = (v3895 << 0x34)
   t57 = (v3775 & v3904)
   t58 = (v3906 | v3897)
   t59 = (v3920 - v3913)
   t60 = (v3962 - v3913)
   t61 = (v3970 - v3934)
   t62 = (v3986 + v3978)
   t63 = (v3913 + v3934)
   t64 = (v3922 - v3934)
   t65 = (v4094 - v4096)
   t66 = zext<?>(v4112)
   t67 = zext<?>(v4119)
   t68 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4144)
   t70 = (v4153 << 0x1a)
   t71 = (v4120 | v4155)
   t72 = concat(0x0, ((v4181 == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v4185)
   t74 = zext<?>(v4193)
   t75 = (v4194 << 0x34)
   t76 = (v4162 & v4209)
   t77 = (v4211 | v4202)
   t78 = zext<?>(v4229)
   t79 = zext<?>(v4232)
   t80 = (v4241 - v4218)
   t81 = zext<?>(v4255)
   t82 = zext<?>(v4271)
   t83 = (v4272 << 0x1a)
   t84 = (v4256 | v4282)
   t85 = zext<?>(v4296)
   t86 = concat(extract<63:16>(v3846), ((extract<15:0>(v3845) + extract<15:0>(v3790)) + zext<?>(v4306)))
   t87 = zext<?>(v4325)
   t88 = (v4326 << 0x34)
   t89 = (v4289 & v4335)
   t90 = (v4337 | v4328)
   t91 = (v4351 - v4344)
   t92 = (v4384 << 0x1a)
   t93 = (v3627 | v4386)
   t94 = (v3867 << 0x34)
   t95 = (v4393 & v4335)
   t96 = (v4407 | v4400)
   t97 = (v4421 - v4414)
   t98 = (v4746 - v4765)
   t99 = (v4775 + v4767)
  t100 = (v5221 - v5217)
  t101 = (v6995 ^ v6991)
  t102 = (v6997 * v6991)
  t103 = (v7008 >> 0x3c)
  t104 = (v7034 >> 0x26)
  t105 = zext<?>(v7045)
  t106 = (v7038 >> (zext<64>(extract<7:0>(v7010)) & 0x3f))
  t107 = (v7067 ^ v7065)
  t108 = (v7069 * v7065)
  t109 = (v7080 >> 0x3c)
  t110 = (v7089 >> 0x26)
  t111 = zext<?>(v7100)
  t112 = (v7093 >> (zext<64>(extract<7:0>(v7082)) & 0x3f))
  t113 = (v7048 ^ v7004)
  t114 = (v7110 * v6991)
  t115 = (v7103 ^ v7076)
  t116 = (v7121 * v7065)
  t117 = (v7128 ^ v7117)
  t118 = concat(0x0, ((v7226 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7230)
  t120 = (v7242 ^ v7240)
  t121 = (v7244 * v7240)
  t122 = (v7255 >> 0x3c)
  t123 = (v7264 >> 0x26)
  t124 = zext<?>(v7275)
  t125 = (v7268 >> (zext<64>(extract<7:0>(v7257)) & 0x3f))
  t126 = (v7278 ^ v7251)
  t127 = (v7285 * v7240)
  t128 = (v7292 ^ v7117)
  t129 = concat(extract<63:8>(v7204), ((v7311 == 1) ? 0x1 : 0x0))
  t130 = (v7321 ^ v7319)
  t131 = (v7323 * v7319)
  t132 = (v7334 >> 0x3c)
  t133 = (v7343 >> 0x26)
  t134 = zext<?>(v7354)
  t135 = (v7347 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t136 = (v7357 ^ v7330)
  t137 = (v7364 * v7319)
  t138 = concat(extract<63:8>(v7375), (((v7226 == 1) ? 0x1 : 0x0) & ((v7311 == 1) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v7375), 0x0)
  t140 = (v7371 ^ v7117)
  t141 = concat(0x0, ((v7413 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7417)
  t143 = (v7429 ^ v7427)
  t144 = (v7431 * v7427)
  t145 = (v7442 >> 0x3c)
  t146 = (v7451 >> 0x26)
  t147 = zext<?>(v7464)
  t148 = (v7457 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t149 = (v7467 ^ v7453)
  t150 = (v7474 * v7427)
  t151 = (v7481 ^ v7117)
  t152 = (v7503 - v6498)
  t153 = (v7537 + v7529)
  t154 = (v7606 >> 0x16)
  t155 = (v7668 - v7608)
  t156 = (v8084 - v7706)
  t157 = (v8106 + v8099)
  t158 = (v7680 - v8128)
  t159 = (v8144 - v7706)
  t160 = (v7706 + v8124)
  t161 = (v8146 - v8124)
  t162 = (v8375 - v8353)
  t163 = (v8399 - v8391)
  t164 = zext<?>(v8533)
  t165 = zext<?>(v8538)
  t166 = (v8546 >> 0x1a)
  t167 = zext<?>(v8557)
  t168 = zext<?>(v8560)
  t169 = zext<?>(v8570)
  t170 = zext<?>(v8575)
  t171 = concat(0x0, ((v8596 == 0) ? 0x1 : 0x0))
  t172 = concat(0x0, (((~(v8611) & ~(v8615)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v8636)
  t174 = zext<?>(v8645)
  t175 = zext<?>(v8650)
  t176 = zext<?>(v8658)
  t177 = zext<?>(v8667)
  t178 = zext<?>(v8676)
  t179 = (v8668 << 0x1a)
  t180 = zext<?>(v8691)
  t181 = (v8692 | v8684)
  t182 = concat(0x0, ((v8718 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v8722)
  t184 = concat(0x0, ((v8739 == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v8747)
  t186 = concat(0x0, (((~(v8764) & ~(v8768)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v8850)
  t188 = zext<?>(v8859)
  t189 = concat(0x0, ((v8880 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v8884)
  t191 = zext<?>(v8892)
  t192 = zext<?>(v8900)
  t193 = (v8699 & v8909)
  t194 = (v8901 << 0x34)
  t195 = (v8911 | v8918)
  t196 = (v9011 - v8925)
  t197 = (v9025 - v8925)
  t198 = (v9021 + v8925)
  t199 = (v9027 - v9021)
  t200 = (v9013 - v9021)
  t201 = zext<?>(v9336)
  t202 = concat(extract<63:8>(v9337), (((v7413 == 1) ? 0x1 : 0x0) & ((v7311 == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v9337), 0x0)
  t204 = zext<?>(v9355)
  t205 = (v9483 - v9485)
  t206 = -(v9503)
  t207 = (v9521 - v9517)
  t208 = (v8302 - v9485)
  t209 = (v9503 + v9517)
  t210 = (v9545 - v9517)
  t211 = (v9809 - v9759)
  t212 = (v9835 + v9827)
  t213 = (v10240 * v10238)
  t214 = (v10246 >> 0x20)
  t215 = (v10255 >> 0x3c)
  t216 = (v10248 >> (zext<64>(extract<7:0>(v10257)) & 0x3f))
  t217 = (v10264 ^ v10242)
  t218 = (v10271 * v10238)
  t219 = (v10278 ^ v10154)
  t220 = (v10302 * v10282)
  t221 = (v10308 ^ v10154)
  t222 = (v10310 ^ v10304)
  t223 = (v10282 * v10236)
  t224 = (v10328 - v10324)
  t225 = extract<63:56>(v2048)
  t226 = extract<55:48>(v2048)
  t227 = extract<47:40>(v2048)
  t228 = extract<39:32>(v2048)
  t229 = extract<31:24>(v2048)
  t230 = extract<23:16>(v2048)
  t231 = extract<15:8>(v2048)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2054)
  t240 = extract<55:48>(v2054)
  t241 = extract<47:40>(v2054)
  t242 = extract<39:32>(v2054)
  t243 = extract<31:24>(v2054)
  t244 = extract<23:16>(v2054)
  t245 = extract<15:8>(v2054)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2056)
  t254 = extract<55:48>(v2056)
  t255 = extract<47:40>(v2056)
  t256 = extract<39:32>(v2056)
  t257 = extract<31:24>(v2056)
  t258 = extract<23:16>(v2056)
  t259 = extract<15:8>(v2056)
  t260 = extract<63:56>(v2051)
  t261 = extract<55:48>(v2051)
  t262 = extract<47:40>(v2051)
  t263 = extract<39:32>(v2051)
  t264 = extract<31:24>(v2051)
  t265 = extract<23:16>(v2051)
  t266 = extract<15:8>(v2051)
  t267 = extract<63:56>(v2053)
  t268 = extract<55:48>(v2053)
  t269 = extract<47:40>(v2053)
  t270 = extract<39:32>(v2053)
  t271 = extract<31:24>(v2053)
  t272 = extract<23:16>(v2053)
  t273 = extract<15:8>(v2053)
  t274 = extract<63:56>(v2055)
  t275 = extract<55:48>(v2055)
  t276 = extract<47:40>(v2055)
  t277 = extract<39:32>(v2055)
  t278 = extract<31:24>(v2055)
  t279 = extract<23:16>(v2055)
  t280 = extract<15:8>(v2055)
  t281 = extract<63:56>(v2057)
  t282 = extract<55:48>(v2057)
  t283 = extract<47:40>(v2057)
  t284 = extract<39:32>(v2057)
  t285 = extract<31:24>(v2057)
  t286 = extract<23:16>(v2057)
  t287 = extract<15:8>(v2057)
  t288 = extract<63:56>(v2403)
  t289 = extract<55:48>(v2403)
  t290 = extract<47:40>(v2403)
  t291 = extract<39:32>(v2403)
  t292 = extract<31:24>(v2403)
  t293 = extract<23:16>(v2403)
  t294 = extract<15:8>(v2403)
  t295 = extract<63:56>(v2059)
  t296 = extract<55:48>(v2059)
  t297 = extract<47:40>(v2059)
  t298 = extract<39:32>(v2059)
  t299 = extract<31:24>(v2059)
  t300 = extract<23:16>(v2059)
  t301 = extract<15:8>(v2059)
  t302 = extract<63:56>(v2049)
  t303 = extract<55:48>(v2049)
  t304 = extract<47:40>(v2049)
  t305 = extract<39:32>(v2049)
  t306 = extract<31:24>(v2049)
  t307 = extract<23:16>(v2049)
  t308 = extract<15:8>(v2049)
  t309 = extract<31:0>(v2807)
  t310 = (v2811 & 0x3ffffff)
  t311 = extract<31:0>((0x6c + v2807))
  t312 = (v2822 & 0x3ffffff)
  t313 = extract<31:0>(v2835)
  t314 = (v2842 & 0x3ffffff)
  t315 = (v2825 - v2814)
  t316 = (extract<31:0>(v2835) + zext<?>(v2855))
  t317 = (v2861 & 0x3ffffff)
  t318 = (v2872 - v2845)
  t319 = (extract<15:0>(v2894) + zext<?>(v2903))
  t320 = zext<?>(v2917)
  t321 = extract<63:56>(v3060)
  t322 = extract<55:48>(v3060)
  t323 = extract<47:40>(v3060)
  t324 = extract<39:32>(v3060)
  t325 = extract<31:24>(v3060)
  t326 = extract<23:16>(v3060)
  t327 = extract<15:8>(v3060)
  t328 = extract<63:56>(v3079)
  t329 = extract<55:48>(v3079)
  t330 = extract<47:40>(v3079)
  t331 = extract<39:32>(v3079)
  t332 = extract<31:24>(v3079)
  t333 = extract<23:16>(v3079)
  t334 = extract<15:8>(v3079)
  t335 = extract<63:56>(v3092)
  t336 = extract<55:48>(v3092)
  t337 = extract<47:40>(v3092)
  t338 = extract<39:32>(v3092)
  t339 = extract<31:24>(v3092)
  t340 = extract<23:16>(v3092)
  t341 = extract<15:8>(v3092)
  t342 = extract<63:56>(v3118)
  t343 = extract<55:48>(v3118)
  t344 = extract<47:40>(v3118)
  t345 = extract<39:32>(v3118)
  t346 = extract<31:24>(v3118)
  t347 = extract<23:16>(v3118)
  t348 = extract<15:8>(v3118)
  t349 = extract<63:56>(v3131)
  t350 = extract<55:48>(v3131)
  t351 = extract<47:40>(v3131)
  t352 = extract<39:32>(v3131)
  t353 = extract<31:24>(v3131)
  t354 = extract<23:16>(v3131)
  t355 = extract<15:8>(v3131)
  t356 = extract<63:56>(v3157)
  t357 = extract<55:48>(v3157)
  t358 = extract<47:40>(v3157)
  t359 = extract<39:32>(v3157)
  t360 = extract<31:24>(v3157)
  t361 = extract<23:16>(v3157)
  t362 = extract<15:8>(v3157)
  t363 = extract<63:56>(v3213)
  t364 = extract<55:48>(v3213)
  t365 = extract<47:40>(v3213)
  t366 = extract<39:32>(v3213)
  t367 = extract<31:24>(v3213)
  t368 = extract<23:16>(v3213)
  t369 = extract<15:8>(v3213)
  t370 = extract<31:0>((0x20 + v3183))
  t371 = (v3254 & 0x3ffffff)
  t372 = (v3257 - 0x20)
  t373 = extract<31:0>((v3289 + v3267))
  t374 = extract<63:56>(v3183)
  t375 = extract<55:48>(v3183)
  t376 = extract<47:40>(v3183)
  t377 = extract<39:32>(v3183)
  t378 = extract<31:24>(v3183)
  t379 = extract<23:16>(v3183)
  t380 = extract<15:8>(v3183)
  t381 = extract<63:56>(v3325)
  t382 = extract<55:48>(v3325)
  t383 = extract<47:40>(v3325)
  t384 = extract<39:32>(v3325)
  t385 = extract<31:24>(v3325)
  t386 = extract<23:16>(v3325)
  t387 = extract<15:8>(v3325)
  t388 = (v3291 & 0x3ffffff)
  t389 = (extract<31:0>(v3359) & extract<31:0>(v3289))
  t390 = (v3361 + extract<31:0>(v3332))
  t391 = extract<31:0>(v3185)
  t392 = (v3623 & 0x3ffffff)
  t393 = (v3634 + 0x20)
  t394 = (v3637 & 0x3ffffff)
  t395 = extract<63:56>(v3185)
  t396 = extract<55:48>(v3185)
  t397 = extract<47:40>(v3185)
  t398 = extract<39:32>(v3185)
  t399 = extract<31:24>(v3185)
  t400 = extract<23:16>(v3185)
  t401 = extract<15:8>(v3185)
  t402 = -(v3626)
  t403 = (extract<31:0>(v3667) + extract<31:0>(v3698))
  t404 = extract<63:56>(v3709)
  t405 = extract<55:48>(v3709)
  t406 = extract<47:40>(v3709)
  t407 = extract<39:32>(v3709)
  t408 = extract<31:24>(v3700)
  t409 = extract<23:16>(v3700)
  t410 = extract<15:8>(v3700)
  t411 = (v3700 & 0x3ffffff)
  t412 = (v3646 - v3626)
  t413 = (v3700 + zext<?>(v3736))
  t414 = extract<63:56>(v3312)
  t415 = extract<55:48>(v3312)
  t416 = extract<47:40>(v3312)
  t417 = extract<39:32>(v3312)
  t418 = extract<31:24>(v3312)
  t419 = extract<23:16>(v3312)
  t420 = extract<15:8>(v3312)
  t421 = (v3744 & 0x3ffffff)
  t422 = extract<31:24>(v3726)
  t423 = extract<23:16>(v3726)
  t424 = extract<15:8>(v3726)
  t425 = -(v3726)
  t426 = (extract<31:0>(v3835) & extract<31:0>(v3698))
  t427 = (v3837 | extract<31:0>(v3819))
  t428 = extract<63:56>(v3790)
  t429 = extract<55:48>(v3790)
  t430 = extract<47:40>(v3790)
  t431 = extract<39:32>(v3790)
  t432 = extract<31:24>(v3790)
  t433 = extract<23:16>(v3790)
  t434 = extract<15:8>(v3790)
  t435 = (extract<31:0>(v3790) + v3845)
  t436 = (v3782 - v3726)
  t437 = ((extract<15:0>(v3845) + extract<15:0>(v3853)) + zext<?>(v3877))
  t438 = zext<?>(v3893)
  t439 = extract<31:0>((0x10 + v4096))
  t440 = (v4112 & 0x3ffffff)
  t441 = (v4119 - 0x10)
  t442 = (extract<31:0>(v3267) + extract<31:0>(v4142))
  t443 = (v4144 & 0x3ffffff)
  t444 = (extract<31:0>(v4183) & extract<31:0>(v4142))
  t445 = (v4185 + extract<31:0>(v3325))
  t446 = extract<31:0>(v4227)
  t447 = (v4229 + 0x10)
  t448 = (v4232 & 0x3ffffff)
  t449 = (v4255 - v3626)
  t450 = (v3700 + zext<?>(v4265))
  t451 = (v4271 & 0x3ffffff)
  t452 = (v4296 - v3726)
  t453 = ((extract<15:0>(v3845) + extract<15:0>(v3790)) + zext<?>(v4306))
  t454 = zext<?>(v4324)
  t455 = extract<63:56>(v4789)
  t456 = extract<55:48>(v4789)
  t457 = extract<47:40>(v4789)
  t458 = extract<39:32>(v4789)
  t459 = extract<31:24>(v4789)
  t460 = extract<23:16>(v4789)
  t461 = extract<15:8>(v4789)
  t462 = extract<63:56>(v4875)
  t463 = extract<55:48>(v4875)
  t464 = extract<47:40>(v4875)
  t465 = extract<39:32>(v4875)
  t466 = extract<31:24>(v4875)
  t467 = extract<23:16>(v4875)
  t468 = extract<15:8>(v4875)
  t469 = extract<63:56>(v4939)
  t470 = extract<55:48>(v4939)
  t471 = extract<47:40>(v4939)
  t472 = extract<39:32>(v4939)
  t473 = extract<31:24>(v4939)
  t474 = extract<23:16>(v4939)
  t475 = extract<15:8>(v4939)
  t476 = extract<31:0>(v7010)
  t477 = extract<31:0>(v7082)
  t478 = (v7204 - v7211)
  t479 = extract<31:0>(v7228)
  t480 = ((v7226 == 1) ? 0x1 : 0x0)
  t481 = extract<31:0>(v7257)
  t482 = (v7296 - v7303)
  t483 = ((v7311 == 1) ? 0x1 : 0x0)
  t484 = extract<31:0>(v7336)
  t485 = (v7391 - v7398)
  t486 = extract<31:0>(v7415)
  t487 = ((v7413 == 1) ? 0x1 : 0x0)
  t488 = extract<31:0>(v7444)
  t489 = extract<63:56>(v7485)
  t490 = extract<55:48>(v7485)
  t491 = extract<47:40>(v7485)
  t492 = extract<39:32>(v7485)
  t493 = extract<31:24>(v7485)
  t494 = extract<23:16>(v7485)
  t495 = extract<15:8>(v7485)
  t496 = extract<63:56>(v8272)
  t497 = extract<55:48>(v8272)
  t498 = extract<47:40>(v8272)
  t499 = extract<39:32>(v8272)
  t500 = extract<31:24>(v8272)
  t501 = extract<23:16>(v8272)
  t502 = extract<15:8>(v8272)
  t503 = extract<63:56>(v8433)
  t504 = extract<55:48>(v8433)
  t505 = extract<47:40>(v8433)
  t506 = extract<39:32>(v8433)
  t507 = extract<31:24>(v8433)
  t508 = extract<23:16>(v8433)
  t509 = extract<15:8>(v8433)
  t510 = extract<31:0>(v8531)
  t511 = (v8533 & 0x3ffffff)
  t512 = extract<31:0>(v8548)
  t513 = (v8557 | 0x3fffff)
  t514 = extract<31:0>((0xffffffffffffffff + v8531))
  t515 = (v8570 & 0x3ffffff)
  t516 = (v8575 - 0x3ffffff)
  t517 = (v8538 - v8575)
  t518 = (extract<31:0>(v8548) + extract<31:0>(v8600))
  t519 = extract<31:0>((v8637 + v8568))
  t520 = (v8645 & 0x3ffffff)
  t521 = (v8645 - v8560)
  t522 = (v8658 - extract<31:0>(v8617))
  t523 = (0x3ffffff & v8667)
  t524 = (extract<31:0>(v8573) & 0x3ffffff)
  t525 = (v8636 & 0x3ffffff)
  t526 = (extract<31:0>(v8720) & extract<31:0>(v8600))
  t527 = (v8650 - 0x3fffff)
  t528 = (extract<31:0>(v8745) | v8722)
  t529 = (v8676 - v8650)
  t530 = extract<63:56>(v8800)
  t531 = extract<55:48>(v8800)
  t532 = extract<47:40>(v8800)
  t533 = extract<39:32>(v8800)
  t534 = extract<31:24>(v8800)
  t535 = extract<23:16>(v8800)
  t536 = extract<15:8>(v8800)
  t537 = extract<63:56>(v8813)
  t538 = extract<55:48>(v8813)
  t539 = extract<47:40>(v8813)
  t540 = extract<39:32>(v8813)
  t541 = extract<31:24>(v8813)
  t542 = extract<23:16>(v8813)
  t543 = extract<15:8>(v8813)
  t544 = (v8560 + extract<31:0>(v8617))
  t545 = -(v8850)
  t546 = (v8859 & 0x3c00001)
  t547 = (extract<31:0>(v8882) & extract<31:0>(v8617))
  t548 = (v8884 | extract<31:0>(v8848))
  t549 = (v8747 - v8892)
  t550 = extract<63:56>(v9081)
  t551 = extract<55:48>(v9081)
  t552 = extract<47:40>(v9081)
  t553 = extract<39:32>(v9081)
  t554 = extract<31:24>(v9081)
  t555 = extract<23:16>(v9081)
  t556 = extract<15:8>(v9081)
  t557 = extract<63:56>(v9629)
  t558 = extract<55:48>(v9629)
  t559 = extract<47:40>(v9629)
  t560 = extract<39:32>(v9629)
  t561 = extract<31:24>(v9629)
  t562 = extract<23:16>(v9629)
  t563 = extract<15:8>(v9629)
  t564 = extract<63:56>(v10110)
  t565 = extract<55:48>(v10110)
  t566 = extract<47:40>(v10110)
  t567 = extract<39:32>(v10110)
  t568 = extract<31:24>(v10110)
  t569 = extract<23:16>(v10110)
  t570 = extract<15:8>(v10110)
  t571 = extract<63:56>(v10118)
  t572 = extract<55:48>(v10118)
  t573 = extract<47:40>(v10118)
  t574 = extract<39:32>(v10118)
  t575 = extract<31:24>(v10118)
  t576 = extract<23:16>(v10118)
  t577 = extract<15:8>(v10118)
  t578 = extract<63:56>(v10150)
  t579 = extract<55:48>(v10150)
  t580 = extract<47:40>(v10150)
  t581 = extract<39:32>(v10150)
  t582 = extract<31:24>(v10150)
  t583 = extract<23:16>(v10150)
  t584 = extract<15:8>(v10150)
  t585 = extract<63:56>(v10148)
  t586 = extract<55:48>(v10148)
  t587 = extract<47:40>(v10148)
  t588 = extract<39:32>(v10148)
  t589 = extract<31:24>(v10148)
  t590 = extract<23:16>(v10148)
  t591 = extract<15:8>(v10148)
  t592 = extract<63:56>(v10234)
  t593 = extract<55:48>(v10234)
  t594 = extract<47:40>(v10234)
  t595 = extract<39:32>(v10234)
  t596 = extract<31:24>(v10234)
  t597 = extract<23:16>(v10234)
  t598 = extract<15:8>(v10234)
  t599 = extract<7:0>(v10330)
  t600 = (0x2 * extract<7:0>(v10330))
  t601 = (0x3 * extract<7:0>(v10330))
  t602 = (0x4 * extract<7:0>(v10330))
  t603 = (0x5 * extract<7:0>(v10330))
  t604 = (0x6 * extract<7:0>(v10330))
  t605 = (0x7 * extract<7:0>(v10330))
  t606 = (0x8 * extract<7:0>(v10330))
  t607 = (0x9 * extract<7:0>(v10330))
  t608 = (0xa * extract<7:0>(v10330))
  t609 = (0xb * extract<7:0>(v10330))
  t610 = (0xc * extract<7:0>(v10330))
  t611 = (0xd * extract<7:0>(v10330))
  t612 = (0xe * extract<7:0>(v10330))
  t613 = (0xf * extract<7:0>(v10330))
  t614 = (0x10 * extract<7:0>(v10330))
  t615 = (0x11 * extract<7:0>(v10330))
  t616 = (0x12 * extract<7:0>(v10330))
  t617 = (0x13 * extract<7:0>(v10330))
  t618 = (0x14 * extract<7:0>(v10330))
  t619 = (0x15 * extract<7:0>(v10330))
  t620 = (0x16 * extract<7:0>(v10330))
  t621 = (0x17 * extract<7:0>(v10330))
  t622 = (0x18 * extract<7:0>(v10330))
  t623 = (0x19 * extract<7:0>(v10330))
  t624 = (0x1a * extract<7:0>(v10330))
  t625 = (0x1b * extract<7:0>(v10330))
  t626 = (0x1c * extract<7:0>(v10330))
  t627 = (0x1d * extract<7:0>(v10330))
  t628 = (0x1e * extract<7:0>(v10330))
  t629 = (0x1f * extract<7:0>(v10330))
  t630 = (0x20 * extract<7:0>(v10330))
  t631 = (0x21 * extract<7:0>(v10330))
  t632 = (0x22 * extract<7:0>(v10330))
  t633 = (0x23 * extract<7:0>(v10330))
  t634 = (0x24 * extract<7:0>(v10330))
  t635 = (0x25 * extract<7:0>(v10330))
  t636 = (0x26 * extract<7:0>(v10330))
  t637 = (0x27 * extract<7:0>(v10330))
  t638 = (0x28 * extract<7:0>(v10330))
  t639 = (0x29 * extract<7:0>(v10330))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418b56b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140af087b: mov rbp, rsp
    rbp = v2770;

    // 0x140af0885: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140af0890: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140af0898: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140af08a5: mov edx, ecx
    rdx = t1;

    // 0x140af08a7: and edx, ebx
    rdx = t2;

    // 0x140af08a9: lea eax, [rcx + 0x6c]
    rax = t3;

    // 0x140af08ac: and eax, ebx
    rax = t4;

    // 0x140af08ae: mov rsi, rcx
    rsi = v2807;

    // 0x140af08b1: shr rsi, 0x1a
    rsi = t5;

    // 0x140af08b5: mov edi, esi
    rdi = t6;

    // 0x140af08b7: and edi, ebx
    rdi = t7;

    // 0x140af08bb: adc esi, 0
    rsi = t8;

    // 0x140af08be: mov edx, esi
    rdx = t8;

    // 0x140af08c0: and edx, ebx
    rdx = t9;

    // 0x140af08c2: shl rsi, 0x1a
    rsi = t10;

    // 0x140af08c6: or rax, rsi
    rax = t11;

    // 0x140af08c9: shr rcx, 0x34
    rcx = t12;

    // 0x140af08cf: adc cx, 0
    rcx = t13;

    // 0x140af08d3: movzx ecx, cx
    rcx = t14;

    // 0x140af08d6: shl rcx, 0x34
    rcx = t15;

    // 0x140af08e4: and rax, r15
    rax = t16;

    // 0x140af08e7: or rax, rcx
    rax = t17;

    // 0x140af08ea: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140af0905: mov rdx, r12
    rdx = v2673;

    // 0x140af0916: mov rcx, r9
    rcx = v2978;

    // 0x140af0919: mov r14, r9
    r14 = v2978;

    // 0x140af091c: sub rcx, rax
    rcx = t18;

    // 0x140af091f: imul rcx, rsi
    rcx = v2984;

    // 0x140af0923: mov r13, rsi
    r13 = v2963;

    // 0x140af094f: mov rsi, r9
    rsi = v3031;

    // 0x140af0955: add rsi, qword ptr [r12 + 0x120]
    rsi = t19;

    // 0x140af0961: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x140af096d: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140af0985: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140af098e: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140af099d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140af09ac: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140af09bb: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x140af09ca: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x140af09d2: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x140af09f6: mov rsi, qword ptr [rdx + 0x170]
    rsi = v2049;

    // 0x140af0a24: lea eax, [r9 + 0x20]
    rax = t20;

    // 0x140af0a28: and eax, ebx
    rax = t21;

    // 0x140af0a2a: mov r11, r9
    r11 = v3183;

    // 0x140af0a2d: shr r11, 0x1a
    r11 = t22;

    // 0x140af0a36: setb cl
    rcx = t23;

    // 0x140af0a39: lea edx, [rcx + r11]
    rdx = t24;

    // 0x140af0a3d: mov rsi, rdx
    rsi = v3292;

    // 0x140af0a40: shl rsi, 0x1a
    rsi = t25;

    // 0x140af0a44: or rax, rsi
    rax = t26;

    // 0x140af0a47: mov rsi, r9
    rsi = v3183;

    // 0x140af0a4a: mov rbx, r9
    rbx = v3183;

    // 0x140af0a51: shr rsi, 0x34
    rsi = t27;

    // 0x140af0a55: mov r9, rsi
    r9 = v3325;

    // 0x140af0a64: sete sil
    rsi = t28;

    // 0x140af0a68: and esi, ecx
    rsi = t29;

    // 0x140af0a6a: add esi, r9d
    rsi = t30;

    // 0x140af0a6d: shl rsi, 0x34
    rsi = t31;

    // 0x140af0a71: and rax, r15
    rax = t32;

    // 0x140af0a74: or rax, rsi
    rax = t33;

    // 0x140af0a77: mov rcx, r14
    rcx = v2982;

    // 0x140af0a7a: sub rcx, rax
    rcx = t34;

    // 0x140af0a7d: imul rcx, r13
    rcx = v3401;

    // 0x140af0ad6: mov rdx, r14
    rdx = v2982;

    // 0x140af0af9: imul rsi, rax
    rsi = v3549;

    // 0x140af0b00: mov rcx, r8
    rcx = v2805;

    // 0x140af0b06: mov rdi, r10
    rdi = v3252;

    // 0x140af0b16: lea r14d, [r12 + r10]
    r14 = t35;

    // 0x140af0b1a: and r14d, eax
    r14 = t36;

    // 0x140af0b1d: lea edx, [r10 + r12]
    rdx = t37;

    // 0x140af0b21: add edx, 0x20
    rdx = t38;

    // 0x140af0b24: and edx, eax
    rdx = t39;

    // 0x140af0b26: mov r10, r12
    r10 = v3185;

    // 0x140af0b2d: shr r10, 0x1a
    r10 = t40;

    // 0x140af0b3d: seta al
    rax = t41;

    // 0x140af0b40: add r10d, eax
    r10 = t42;

    // 0x140af0b43: lea esi, [r10 + r15]
    rsi = t42;

    // 0x140af0b4b: mov edi, esi
    rdi = t42;

    // 0x140af0b52: and edi, esi
    rdi = t43;

    // 0x140af0b57: mov r8d, r10d
    r8 = t42;

    // 0x140af0b5a: adc r8d, r15d
    r8 = t44;

    // 0x140af0b6b: mov r9d, r8d
    r9 = t44;

    // 0x140af0b6e: shl r8, 0x1a
    r8 = t45;

    // 0x140af0b72: or rdx, r8
    rdx = t46;

    // 0x140af0b75: and r9d, esi
    r9 = t47;

    // 0x140af0b78: shr r12, 0x34
    r12 = t48;

    // 0x140af0b88: seta r13b
    r13 = t49;

    // 0x140af0b95: sete bl
    rbx = t50;

    // 0x140af0b98: and ebx, eax
    rbx = t51;

    // 0x140af0b9a: or ebx, r13d
    rbx = t52;

    // 0x140af0b9d: mov rsi, r12
    rsi = v3790;

    // 0x140af0ba7: add r12d, ebx
    r12 = t53;

    // 0x140af0bad: mov r9d, ebx
    r9 = t52;

    // 0x140af0bb0: adc r9w, si
    r9 = t54;

    // 0x140af0bb4: movzx r9d, r9w
    r9 = t55;

    // 0x140af0bb8: shl r9, 0x34
    r9 = t56;

    // 0x140af0bc6: and rdx, rax
    rdx = t57;

    // 0x140af0bc9: or rdx, r9
    rdx = t58;

    // 0x140af0bd3: sub r9, rdx
    r9 = t59;

    // 0x140af0bd6: mov r13, r9
    r13 = v3922;

    // 0x140af0bd9: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2963;

    // 0x140af0be0: imul r13, r8
    r13 = v3930;

    // 0x140af0bee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2944;

    // 0x140af0bf5: mov rsi, rcx
    rsi = v3589;

    // 0x140af0c02: sub rax, rdx
    rax = t60;

    // 0x140af0c05: sub rax, r13
    rax = t61;

    // 0x140af0c12: add rcx, rax
    rcx = t62;

    // 0x140af0c15: lea rax, [rdx + r13]
    rax = t63;

    // 0x140af0c19: sub r9, r13
    r9 = t64;

    // 0x140af0c1c: mov r13, qword ptr [rbp - 0x80]
    r13 = v3493;

    // 0x140af0c24: add rax, rcx
    rax = v3996;

    // 0x140af0c27: sub r9, rcx
    r9 = v3998;

    // 0x140af0c3a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3413;

    // 0x140af0c3e: sub rcx, rsi
    rcx = v4037;

    // 0x140af0c52: add rdx, rsi
    rdx = v4045;

    // 0x140af0c65: mov r9, rsi
    r9 = v4092;

    // 0x140af0c68: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3183;

    // 0x140af0c6c: sub r9, rcx
    r9 = t65;

    // 0x140af0c6f: imul r9, r8
    r9 = v4098;

    // 0x140af0c73: mov r13, r8
    r13 = v3932;

    // 0x140af0c76: lea eax, [rcx + 0x10]
    rax = t66;

    // 0x140af0c79: mov r8, rcx
    r8 = v4096;

    // 0x140af0c81: and eax, edi
    rax = t67;

    // 0x140af0c88: setb cl
    rcx = t68;

    // 0x140af0c8b: add r11d, ecx
    r11 = t69;

    // 0x140af0c8e: mov rdx, r11
    rdx = v4145;

    // 0x140af0c91: shl rdx, 0x1a
    rdx = t70;

    // 0x140af0c95: or rax, rdx
    rax = t71;

    // 0x140af0ca1: sete dl
    rdx = t72;

    // 0x140af0ca4: and edx, ecx
    rdx = t73;

    // 0x140af0ca6: add edx, dword ptr [rbp - 0x68]
    rdx = t74;

    // 0x140af0ca9: shl rdx, 0x34
    rdx = t75;

    // 0x140af0cb7: and rax, rcx
    rax = t76;

    // 0x140af0cba: or rax, rdx
    rax = t77;

    // 0x140af0cbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3252;

    // 0x140af0cc1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3185;

    // 0x140af0cc5: lea r11d, [rcx + rdx]
    r11 = t78;

    // 0x140af0cc9: add r11d, 0x10
    r11 = t79;

    // 0x140af0ccd: mov rcx, rsi
    rcx = v4092;

    // 0x140af0cd0: sub rcx, rax
    rcx = t80;

    // 0x140af0cd3: imul rcx, r13
    rcx = v4243;

    // 0x140af0cd7: and r11d, edi
    r11 = t81;

    // 0x140af0cdd: adc r10d, r15d
    r10 = t82;

    // 0x140af0ce0: mov edx, r10d
    rdx = t82;

    // 0x140af0ce3: shl r10, 0x1a
    r10 = t83;

    // 0x140af0ce7: or r11, r10
    r11 = t84;

    // 0x140af0cea: and edx, edi
    rdx = t85;

    // 0x140af0cf7: adc bx, word ptr [rbp - 0x98]
    rbx = t86;

    // 0x140af0d03: movzx eax, bx
    rax = t87;

    // 0x140af0d06: shl rax, 0x34
    rax = t88;

    // 0x140af0d14: and r11, rcx
    r11 = t89;

    // 0x140af0d17: or r11, rax
    r11 = t90;

    // 0x140af0d1a: mov rax, rsi
    rax = v4092;

    // 0x140af0d1d: sub rax, r11
    rax = t91;

    // 0x140af0d20: imul rax, r13
    rax = v4353;

    // 0x140af0d2a: mov rax, qword ptr [rbp - 0x48]
    rax = v3709;

    // 0x140af0d2e: shl rax, 0x1a
    rax = t92;

    // 0x140af0d32: or r14, rax
    r14 = t93;

    // 0x140af0d35: shl r12, 0x34
    r12 = t94;

    // 0x140af0d39: and r14, rcx
    r14 = t95;

    // 0x140af0d3c: or r14, r12
    r14 = t96;

    // 0x140af0d3f: mov rax, rsi
    rax = v4092;

    // 0x140af0d42: mov r11, rsi
    r11 = v4092;

    // 0x140af0d45: sub rax, r14
    rax = t97;

    // 0x140af0d48: imul rax, r13
    rax = v4425;

    // 0x140af0d5b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2944;

    // 0x140af0d62: mov r15, qword ptr [rbp - 0x10]
    r15 = v3520;

    // 0x140af0d66: mov rcx, r15
    rcx = v4467;

    // 0x140af0d79: imul rdx, r13
    rdx = v4481;

    // 0x140af0d7d: mov r8, r13
    r8 = v4110;

    // 0x140af0d80: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3589;

    // 0x140af0dec: mov rdx, r15
    rdx = v4467;

    // 0x140af0dff: mov rdx, rcx
    rdx = v4628;

    // 0x140af0e02: imul rdx, r13
    rdx = v4636;

    // 0x140af0e2f: mov r13, qword ptr [rbp - 0x80]
    r13 = v3493;

    // 0x140af0e37: sub rcx, rdi
    rcx = v4677;

    // 0x140af0e3a: add rax, rdi
    rax = v4693;

    // 0x140af0e3d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3463;

    // 0x140af0e45: add rax, rcx
    rax = v4715;

    // 0x140af0e5f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3118;

    // 0x140af0e63: sub rcx, rsi
    rcx = t98;

    // 0x140af0e70: add rdx, rcx
    rdx = t99;

    // 0x140af0e77: add rdx, rsi
    rdx = v4765;

    // 0x140af0e95: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3144;

    // 0x140af0e9c: mov rdx, r11
    rdx = v4423;

    // 0x140af0ea2: mov rcx, rdx
    rcx = v4823;

    // 0x140af0ea5: mov rdi, rdx
    rdi = v4823;

    // 0x140af0eb8: imul rdx, r8
    rdx = v4845;

    // 0x140af0ecc: mov rax, qword ptr [rcx + rax]
    rax = v4789;

    // 0x140af0ef1: imul rcx, r8
    rcx = v4907;

    // 0x140af0ef8: mov rdi, rsi
    rdi = v4819;

    // 0x140af0f08: mov rax, qword ptr [rcx + rax]
    rax = v4789;

    // 0x140af0f20: mov rax, r15
    rax = v4467;

    // 0x140af0f33: mov r14, qword ptr [rbp - 0x50]
    r14 = v3564;

    // 0x140af0f37: imul rdx, r14
    rdx = v4973;

    // 0x140af0f6b: mov r11, r15
    r11 = v4467;

    // 0x140af0f6e: mov rdx, r15
    rdx = v4467;

    // 0x140af0f81: imul rsi, r14
    rsi = v5059;

    // 0x140af0fb4: mov rdx, r15
    rdx = v4467;

    // 0x140af0fc7: imul rsi, r14
    rsi = v5134;

    // 0x140af0ffa: mov rax, qword ptr [rbp - 0x58]
    rax = v3011;

    // 0x140af100e: imul rdx, r8
    rdx = v5209;

    // 0x140af1012: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3060;

    // 0x140af1016: sub rsi, rdx
    rsi = t100;

    // 0x140af1019: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3031;

    // 0x140af1029: mov rdx, rsi
    rdx = v5223;

    // 0x140af1030: sub rcx, rdx
    rcx = v5241;

    // 0x140af1033: add rax, rdx
    rax = v5257;

    // 0x140af103a: add rax, rcx
    rax = v5279;

    // 0x140af1075: imul rax, r8
    rax = v5331;

    // 0x140af109d: mov rcx, r11
    rcx = v5045;

    // 0x140af10a3: sub rcx, rdx
    rcx = v5384;

    // 0x140af10a6: mov r11, rcx
    r11 = v5392;

    // 0x140af10b9: add rax, rdx
    rax = v5412;

    // 0x140af10c0: add rax, rcx
    rax = v5420;

    // 0x140af10e4: mov r10, r9
    r10 = v4458;

    // 0x140af10f7: imul rsi, r8
    rsi = v5481;

    // 0x140af10fb: mov r14, r8
    r14 = v4493;

    // 0x140af1104: mov rdx, r15
    rdx = v5301;

    // 0x140af1132: mov r13, qword ptr [rbp - 0x18]
    r13 = v3252;

    // 0x140af1136: mov r9, r13
    r9 = v5547;

    // 0x140af1139: xor r9, r8
    r9 = v5545;

    // 0x140af1140: mov rsi, r9
    rsi = v5558;

    // 0x140af114a: mov r12, r10
    r12 = v5469;

    // 0x140af1153: mov rbx, r9
    rbx = v5558;

    // 0x140af1160: add rax, rdi
    rax = v5533;

    // 0x140af1174: mov r11, r13
    r11 = v5547;

    // 0x140af1177: mov rax, r13
    rax = v5547;

    // 0x140af117a: xor r11, r10
    r11 = v5629;

    // 0x140af1181: mov rsi, r11
    rsi = v5642;

    // 0x140af1188: mov rdi, r11
    rdi = v5642;

    // 0x140af1192: shr rdi, cl
    rdi = v5659;

    // 0x140af11ad: mov r9, r13
    r9 = v5547;

    // 0x140af11b0: xor r9, r8
    r9 = v5697;

    // 0x140af11b7: mov rsi, r9
    rsi = v5708;

    // 0x140af11be: mov r10, r9
    r10 = v5708;

    // 0x140af11ec: mov r10, r13
    r10 = v5547;

    // 0x140af11ef: xor r10, r8
    r10 = v5768;

    // 0x140af11f6: mov rsi, r10
    rsi = v5779;

    // 0x140af11fd: mov r11, r10
    r11 = v5779;

    // 0x140af124a: xor rax, r9
    rax = v5883;

    // 0x140af1251: mov rsi, rax
    rsi = v5892;

    // 0x140af1258: mov r10, rax
    r10 = v5892;

    // 0x140af1286: mov rax, rcx
    rax = v5957;

    // 0x140af1297: mov r10, r15
    r10 = v5301;

    // 0x140af129a: xor r10, r9
    r10 = v5977;

    // 0x140af12a1: mov rsi, r10
    rsi = v5988;

    // 0x140af12a8: mov r13, r12
    r13 = v5573;

    // 0x140af12b4: mov rdi, r10
    rdi = v5988;

    // 0x140af12ce: mov rbx, r15
    rbx = v5301;

    // 0x140af12d1: xor rbx, r11
    rbx = v6047;

    // 0x140af12d8: mov rsi, rbx
    rsi = v6058;

    // 0x140af12df: mov r10, rbx
    r10 = v6058;

    // 0x140af12fe: mov r12, r14
    r12 = v5493;

    // 0x140af1312: sub r9, r8
    r9 = v6132;

    // 0x140af1315: imul r9, rax
    r9 = v6134;

    // 0x140af1339: mov r11, r15
    r11 = v5301;

    // 0x140af133c: xor r11, rdi
    r11 = v6169;

    // 0x140af1343: mov rsi, r11
    rsi = v6180;

    // 0x140af134a: mov rbx, r11
    rbx = v6180;

    // 0x140af1385: mov r11, r15
    r11 = v5301;

    // 0x140af1388: xor r11, rbx
    r11 = v6261;

    // 0x140af138f: mov rdi, r11
    rdi = v6272;

    // 0x140af1396: mov r14, r11
    r14 = v6272;

    // 0x140af13d7: mov r11, r15
    r11 = v5301;

    // 0x140af13da: xor r11, rsi
    r11 = v6365;

    // 0x140af13e1: mov rdi, r11
    rdi = v6376;

    // 0x140af13e8: mov r14, r11
    r14 = v6376;

    // 0x140af1406: add r9, r8
    r9 = v6142;

    // 0x140af1409: mov rcx, r14
    rcx = v6420;

    // 0x140af1429: add rdx, r9
    rdx = v6438;

    // 0x140af142c: mov rax, rdx
    rax = v6490;

    // 0x140af1439: mov rsi, r15
    rsi = v5301;

    // 0x140af143c: xor rsi, r9
    rsi = v6500;

    // 0x140af1443: mov rdx, rsi
    rdx = v6511;

    // 0x140af144a: mov r8, rsi
    r8 = v6511;

    // 0x140af1467: mov r11, r15
    r11 = v5301;

    // 0x140af146a: xor r11, r10
    r11 = v6553;

    // 0x140af1471: mov rdx, r11
    rdx = v6564;

    // 0x140af1478: mov rsi, r11
    rsi = v6564;

    // 0x140af1490: mov r14, qword ptr [rbp - 0x80]
    r14 = v3493;

    // 0x140af14a7: mov r12, rax
    r12 = v6498;

    // 0x140af14b9: mov r10, rdx
    r10 = v6659;

    // 0x140af14dc: mov r9, r15
    r9 = v5301;

    // 0x140af14df: xor r9, r8
    r9 = v6688;

    // 0x140af14e6: mov rdx, r9
    rdx = v6699;

    // 0x140af14ed: mov r11, r9
    r11 = v6699;

    // 0x140af1526: mov r9, r15
    r9 = v5301;

    // 0x140af152d: xor r9, r8
    r9 = v6776;

    // 0x140af1534: mov rdx, r9
    rdx = v6798;

    // 0x140af153b: mov r11, r9
    r11 = v6798;

    // 0x140af1576: xor r15, r8
    r15 = v6889;

    // 0x140af157d: mov rdx, r15
    rdx = v6898;

    // 0x140af1584: mov rax, r15
    rax = v6898;

    // 0x140af158e: shr rax, cl
    rax = v6915;

    // 0x140af15a2: mov r8, rax
    r8 = v6942;

    // 0x140af15a8: sub r8, r10
    r8 = v6962;

    // 0x140af15ab: mov r9, r10
    r9 = v6663;

    // 0x140af15bf: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3131;

    // 0x140af15c6: mov r11, rdi
    r11 = v6993;

    // 0x140af15c9: xor r11, r10
    r11 = t101;

    // 0x140af15cc: imul r11, r10
    r11 = t102;

    // 0x140af15d0: mov rdx, r11
    rdx = v7004;

    // 0x140af15d3: shr rdx, 0x3c
    rdx = t103;

    // 0x140af15de: mov r12, r11
    r12 = v7004;

    // 0x140af15e3: shr r12, cl
    r12 = t104;

    // 0x140af15e6: mov ecx, edx
    rcx = t105;

    // 0x140af15e8: shr r12, cl
    r12 = t106;

    // 0x140af1602: mov r14, rdi
    r14 = v6993;

    // 0x140af1605: xor r14, r8
    r14 = t107;

    // 0x140af1608: imul r14, r8
    r14 = t108;

    // 0x140af160c: mov rdx, r14
    rdx = v7076;

    // 0x140af160f: shr rdx, 0x3c
    rdx = t109;

    // 0x140af1613: mov r15, r14
    r15 = v7076;

    // 0x140af1618: shr r15, cl
    r15 = t110;

    // 0x140af161b: mov ecx, edx
    rcx = t111;

    // 0x140af161d: shr r15, cl
    r15 = t112;

    // 0x140af1620: xor r12, r11
    r12 = t113;

    // 0x140af1623: imul r12, r10
    r12 = t114;

    // 0x140af1627: xor r15, r14
    r15 = t115;

    // 0x140af162a: imul r15, r8
    r15 = t116;

    // 0x140af163f: mov r13, qword ptr [rbp - 0x78]
    r13 = v3463;

    // 0x140af164a: add r10, qword ptr [rbp - 0x10]
    r10 = v6498;

    // 0x140af1666: xor r15, r12
    r15 = t117;

    // 0x140af1678: sete dl
    rdx = t118;

    // 0x140af167b: mov r14d, edx
    r14 = t119;

    // 0x140af168e: mov r11, rdi
    r11 = v6993;

    // 0x140af1691: xor r11, r9
    r11 = t120;

    // 0x140af1694: imul r11, r9
    r11 = t121;

    // 0x140af1698: mov rdx, r11
    rdx = v7251;

    // 0x140af169b: shr rdx, 0x3c
    rdx = t122;

    // 0x140af169f: mov rbx, r11
    rbx = v7251;

    // 0x140af16a4: shr rbx, cl
    rbx = t123;

    // 0x140af16a7: mov ecx, edx
    rcx = t124;

    // 0x140af16a9: shr rbx, cl
    rbx = t125;

    // 0x140af16ac: xor rbx, r11
    rbx = t126;

    // 0x140af16af: imul rbx, r9
    rbx = t127;

    // 0x140af16b3: xor rbx, r12
    rbx = t128;

    // 0x140af16c3: sete r15b
    r15 = t129;

    // 0x140af16d5: mov r11, rdi
    r11 = v6993;

    // 0x140af16d8: xor r11, r9
    r11 = t130;

    // 0x140af16db: imul r11, r9
    r11 = t131;

    // 0x140af16df: mov rdx, r11
    rdx = v7330;

    // 0x140af16e2: shr rdx, 0x3c
    rdx = t132;

    // 0x140af16e6: mov rbx, r11
    rbx = v7330;

    // 0x140af16eb: shr rbx, cl
    rbx = t133;

    // 0x140af16ee: mov ecx, edx
    rcx = t134;

    // 0x140af16f0: shr rbx, cl
    rbx = t135;

    // 0x140af16f3: xor rbx, r11
    rbx = t136;

    // 0x140af16f6: imul rbx, r9
    rbx = t137;

    // 0x140af16fa: mov r9d, r14d
    r9 = t119;

    // 0x140af16fd: and r9b, r15b
    r9 = t138;

    // 0x140af1700: and r9b, r13b
    r9 = t139;

    // 0x140af1703: xor rbx, r12
    rbx = t140;

    // 0x140af1715: sete dl
    rdx = t141;

    // 0x140af1718: mov r14d, edx
    r14 = t142;

    // 0x140af172b: mov rcx, rdi
    rcx = v6993;

    // 0x140af172e: xor rcx, r11
    rcx = t143;

    // 0x140af1731: imul rcx, r11
    rcx = t144;

    // 0x140af1735: mov rdx, rcx
    rdx = v7438;

    // 0x140af1738: shr rdx, 0x3c
    rdx = t145;

    // 0x140af173c: mov rdi, rcx
    rdi = v7438;

    // 0x140af173f: mov rbx, rcx
    rbx = v7438;

    // 0x140af1744: shr rdi, cl
    rdi = t146;

    // 0x140af1747: mov ecx, edx
    rcx = t147;

    // 0x140af1749: shr rdi, cl
    rdi = t148;

    // 0x140af174c: xor rdi, rbx
    rdi = t149;

    // 0x140af174f: imul rdi, r11
    rdi = t150;

    // 0x140af1753: xor rdi, r12
    rdi = t151;

    // 0x140af175d: mov rax, rdi
    rax = v7485;

    // 0x140af1760: sub rax, qword ptr [rbp - 0x10]
    rax = t152;

    // 0x140af1764: sub rax, qword ptr [rbp - 0x88]
    rax = v7505;

    // 0x140af176b: sub rax, rsi
    rax = v7513;

    // 0x140af176e: sub rax, r8
    rax = v7521;

    // 0x140af177b: add rdx, rax
    rdx = t153;

    // 0x140af1785: add r10, r8
    r10 = v7547;

    // 0x140af1797: mov rax, qword ptr [rbp - 0x38]
    rax = v2944;

    // 0x140af17a3: mov r11, qword ptr [rbp - 0x68]
    r11 = v4875;

    // 0x140af17a7: shr r11, cl
    r11 = t154;

    // 0x140af17aa: add r10, rdx
    r10 = v7555;

    // 0x140af17b4: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3170;

    // 0x140af17bb: mov rcx, rsi
    rcx = v7634;

    // 0x140af17cc: mov rax, rcx
    rax = v7638;

    // 0x140af17d2: mov rdi, rax
    rdi = v7649;

    // 0x140af17dd: mov rax, qword ptr [rbp - 0xa8]
    rax = v3079;

    // 0x140af17e4: sub rax, r11
    rax = t155;

    // 0x140af17e7: mov r14, rax
    r14 = v7670;

    // 0x140af17ea: mov r13, rax
    r13 = v7670;

    // 0x140af180c: mov r12, rax
    r12 = v7697;

    // 0x140af180f: mov rsi, rdx
    rsi = v7698;

    // 0x140af1812: add r11, r14
    r11 = v7608;

    // 0x140af1815: add r12, rdi
    r12 = v7654;

    // 0x140af1843: mov rcx, r12
    rcx = v7714;

    // 0x140af184a: mov r8, r12
    r8 = v7714;

    // 0x140af188c: mov rax, r12
    rax = v7714;

    // 0x140af1901: sub rcx, r11
    rcx = t156;

    // 0x140af1904: add rcx, rax
    rcx = t157;

    // 0x140af1907: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6114;

    // 0x140af190b: imul rcx, rsi
    rcx = v8114;

    // 0x140af190f: add r14, rcx
    r14 = v8124;

    // 0x140af1912: sub r13, r14
    r13 = t158;

    // 0x140af1915: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3118;

    // 0x140af1919: sub rdx, r11
    rdx = t159;

    // 0x140af191c: lea rax, [r11 + rcx]
    rax = t160;

    // 0x140af1920: sub rdx, rcx
    rdx = t161;

    // 0x140af1923: mov r8, qword ptr [rbp - 0x50]
    r8 = v6468;

    // 0x140af1927: mov rcx, r8
    rcx = v8164;

    // 0x140af192e: add rax, rcx
    rax = v8154;

    // 0x140af1931: sub rdx, rcx
    rdx = v8156;

    // 0x140af1934: sub r13, rcx
    r13 = v8136;

    // 0x140af1937: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6646;

    // 0x140af193f: add rax, rdx
    rax = v8172;

    // 0x140af1942: sub r13, rdx
    r13 = v8188;

    // 0x140af1945: mov r12, qword ptr [rbp - 0x10]
    r12 = v7565;

    // 0x140af1949: mov rdx, r12
    rdx = v8218;

    // 0x140af194c: mov r15, qword ptr [rbp - 0x20]
    r15 = v7187;

    // 0x140af1950: or rdx, r15
    rdx = v8222;

    // 0x140af1957: mov r14, qword ptr [rbp - 0x40]
    r14 = v7134;

    // 0x140af195b: mov rdi, r14
    rdi = v8242;

    // 0x140af195e: or rdi, rdx
    rdi = v8224;

    // 0x140af1961: mov rdx, r13
    rdx = v8210;

    // 0x140af1968: mov r13, rdi
    r13 = v8246;

    // 0x140af1972: add rdx, rax
    rdx = v8202;

    // 0x140af1997: mov rax, qword ptr [rbp - 0xb0]
    rax = v3092;

    // 0x140af199e: mov r11, qword ptr [rbp - 0x48]
    r11 = v5301;

    // 0x140af19a2: sub rax, r11
    rax = v8310;

    // 0x140af19a5: mov rdx, rax
    rdx = v8314;

    // 0x140af19a8: mov r9, rax
    r9 = v8314;

    // 0x140af19ab: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5957;

    // 0x140af19b3: mov rax, r8
    rax = v8164;

    // 0x140af19b6: or rax, rsi
    rax = v8122;

    // 0x140af19bd: mov r10, qword ptr [rbp - 0x70]
    r10 = v3183;

    // 0x140af19c1: sub r10, rsi
    r10 = v8343;

    // 0x140af19c4: imul r10, rax
    r10 = v8345;

    // 0x140af19c8: add rsi, r10
    rsi = v8353;

    // 0x140af19cb: mov r8, rdi
    r8 = v8302;

    // 0x140af19ce: sub r8, r11
    r8 = v8365;

    // 0x140af19d1: sub r8, rdx
    r8 = v8367;

    // 0x140af19d4: sub r8, r10
    r8 = t162;

    // 0x140af19d7: add r10, rdx
    r10 = v8353;

    // 0x140af19da: mov rdx, r9
    rdx = v8324;

    // 0x140af19dd: sub rdx, r10
    rdx = t163;

    // 0x140af19e4: add rsi, r8
    rsi = v8357;

    // 0x140af19e7: sub rdx, r8
    rdx = v8401;

    // 0x140af19ee: add rdx, rsi
    rdx = v8413;

    // 0x140af19f8: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3105;

    // 0x140af19ff: sub rsi, r11
    rsi = v8452;

    // 0x140af1a02: mov rdx, rcx
    rdx = v8196;

    // 0x140af1a05: or rdx, r15
    rdx = v8222;

    // 0x140af1a08: or rdx, rbx
    rdx = v8326;

    // 0x140af1a0b: or rdx, r12
    rdx = v8218;

    // 0x140af1a0e: or rdx, r14
    rdx = v8242;

    // 0x140af1a11: or rdx, rax
    rdx = v8334;

    // 0x140af1a14: imul rdx, rsi
    rdx = v8454;

    // 0x140af1a22: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3589;

    // 0x140af1a32: add r8, rsi
    r8 = v8505;

    // 0x140af1a35: add rdx, r11
    rdx = v8499;

    // 0x140af1a38: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4875;

    // 0x140af1a3c: mov r11d, ebx
    r11 = t164;

    // 0x140af1a45: and r11d, r15d
    r11 = t165;

    // 0x140af1a48: mov r10, rbx
    r10 = v8531;

    // 0x140af1a4b: shr r10, 0x1a
    r10 = t166;

    // 0x140af1a54: mov r9d, r10d
    r9 = t167;

    // 0x140af1a57: or r9d, ecx
    r9 = t168;

    // 0x140af1a60: lea r14d, [rbx - 1]
    r14 = t169;

    // 0x140af1a64: mov rcx, rbx
    rcx = v8531;

    // 0x140af1a67: and r14d, r15d
    r14 = t170;

    // 0x140af1a75: setne bl
    rbx = t171;

    // 0x140af1a7e: seta r15b
    r15 = t172;

    // 0x140af1a8c: mov r14, qword ptr [rbp - 0x110]
    r14 = v5432;

    // 0x140af1a93: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5610;

    // 0x140af1a9e: add r10d, ebx
    r10 = t173;

    // 0x140af1aa1: lea r14d, [r10 + r13]
    r14 = t174;

    // 0x140af1aa5: mov r11d, r14d
    r11 = t174;

    // 0x140af1aa8: and r11d, r12d
    r11 = t175;

    // 0x140af1aab: sub r14d, r9d
    r14 = t176;

    // 0x140af1aae: sub r14d, r15d
    r14 = t177;

    // 0x140af1ab1: and r12d, r14d
    r12 = t178;

    // 0x140af1ab4: shl r14, 0x1a
    r14 = t179;

    // 0x140af1ab8: and ecx, 0x3ffffff
    rcx = t180;

    // 0x140af1abe: or rcx, r14
    rcx = t181;

    // 0x140af1acb: sete r14b
    r14 = t182;

    // 0x140af1acf: and r14d, ebx
    r14 = t183;

    // 0x140af1ad8: setb r10b
    r10 = t184;

    // 0x140af1adc: or r10d, r14d
    r10 = t185;

    // 0x140af1aee: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7615;

    // 0x140af1b01: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x140af1b0c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8272;

    // 0x140af1b18: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8433;

    // 0x140af1b31: seta bl
    rbx = t186;

    // 0x140af1b34: add r9d, r15d
    r9 = t187;

    // 0x140af1b37: neg r9d
    r9 = t188;

    // 0x140af1b43: sete dl
    rdx = t189;

    // 0x140af1b46: and edx, r15d
    rdx = t190;

    // 0x140af1b49: or edx, ebx
    rdx = t191;

    // 0x140af1b4b: sub r10d, edx
    r10 = t192;

    // 0x140af1b58: and rcx, rdx
    rcx = t193;

    // 0x140af1b5b: shl r10, 0x34
    r10 = t194;

    // 0x140af1b5f: or rcx, r10
    rcx = t195;

    // 0x140af1b6c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2944;

    // 0x140af1b73: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3170;

    // 0x140af1b8a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5957;

    // 0x140af1b8e: mov r10, r15
    r10 = v8963;

    // 0x140af1ba2: lea r9, [rbx + r10]
    r9 = v8936;

    // 0x140af1bb6: imul r8, rax
    r8 = v8992;

    // 0x140af1bba: or rax, r15
    rax = v8334;

    // 0x140af1bbd: mov r13, qword ptr [rbp - 0x150]
    r13 = v3157;

    // 0x140af1bc4: sub r13, rcx
    r13 = t196;

    // 0x140af1bc7: imul rax, r13
    rax = v9013;

    // 0x140af1bcb: mov r14, rdi
    r14 = v8302;

    // 0x140af1bce: sub r14, rcx
    r14 = t197;

    // 0x140af1bd1: lea r15, [rax + rcx]
    r15 = t198;

    // 0x140af1bd5: sub r14, rax
    r14 = t199;

    // 0x140af1bd8: sub r13, rax
    r13 = t200;

    // 0x140af1bdb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6646;

    // 0x140af1be3: add r15, r14
    r15 = v9035;

    // 0x140af1be6: sub r13, r14
    r13 = v9045;

    // 0x140af1be9: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8246;

    // 0x140af1bf4: add r13, r15
    r13 = v9059;

    // 0x140af1bff: mov rax, qword ptr [rbp - 0x128]
    rax = v4746;

    // 0x140af1c09: sub rax, r10
    rax = v9102;

    // 0x140af1c0f: mov rbx, rax
    rbx = v9118;

    // 0x140af1c1f: sub rdx, r10
    rdx = v8955;

    // 0x140af1c2c: sub rdx, rax
    rdx = v9146;

    // 0x140af1c2f: add r8, rax
    r8 = v9154;

    // 0x140af1c43: mov r13, r14
    r13 = v9075;

    // 0x140af1c46: add rax, rdx
    rax = v9184;

    // 0x140af1c51: mov r8, qword ptr [rbp - 0x158]
    r8 = v3200;

    // 0x140af1c69: mov r9, qword ptr [rbp - 0x160]
    r9 = v3187;

    // 0x140af1c89: mov r8, rsi
    r8 = v8934;

    // 0x140af1c90: mov rax, qword ptr [rbp - 0x80]
    rax = v3493;

    // 0x140af1c9b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2963;

    // 0x140af1cb3: mov rax, qword ptr [rbp - 0x78]
    rax = v3463;

    // 0x140af1cbd: mov ebx, dword ptr [rbp - 0xb4]
    rbx = t201;

    // 0x140af1cc3: and bl, byte ptr [rbp - 1]
    rbx = t202;

    // 0x140af1cc6: and bl, al
    rbx = t203;

    // 0x140af1ccb: mov ebx, dword ptr [rbp - 0xb8]
    rbx = t204;

    // 0x140af1ce2: mov r15, qword ptr [rbp - 0x18]
    r15 = v5957;

    // 0x140af1cf3: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6248;

    // 0x140af1cfe: imul r9, rbx
    r9 = v9249;

    // 0x140af1d02: mov rax, rbx
    rax = v9419;

    // 0x140af1d05: mul rdx
    rax = v9241;

    // 0x140af1d08: add rdx, r9
    rdx = v9426;

    // 0x140af1d29: mov rax, qword ptr [rbp - 0x168]
    rax = v3213;

    // 0x140af1d30: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4939;

    // 0x140af1d37: sub rax, rsi
    rax = t205;

    // 0x140af1d3a: mov rdx, rax
    rdx = v9487;

    // 0x140af1d3d: mov r9, rax
    r9 = v9487;

    // 0x140af1d44: lea rax, [rdx + rsi]
    rax = v9485;

    // 0x140af1d48: mov r10, qword ptr [rbp - 0x48]
    r10 = v5301;

    // 0x140af1d4c: sub r10, rax
    r10 = t206;

    // 0x140af1d4f: mov r14, qword ptr [rbp - 0x58]
    r14 = v6114;

    // 0x140af1d53: imul r10, r14
    r10 = v9507;

    // 0x140af1d57: sub r9, rdx
    r9 = v9497;

    // 0x140af1d5a: sub r9, r10
    r9 = t207;

    // 0x140af1d5d: sub rdi, rsi
    rdi = t208;

    // 0x140af1d60: sub rdi, rdx
    rdi = v9537;

    // 0x140af1d63: add rax, r10
    rax = t209;

    // 0x140af1d66: sub rdi, r10
    rdi = t210;

    // 0x140af1d69: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6468;

    // 0x140af1d6d: mov rdx, rsi
    rdx = v9569;

    // 0x140af1d70: mov r8, r9
    r8 = v9529;

    // 0x140af1d77: add rax, rdx
    rax = v9553;

    // 0x140af1d7a: sub rdi, rdx
    rdi = v9561;

    // 0x140af1d7d: sub r8, rdx
    r8 = v9573;

    // 0x140af1d80: mov r10, qword ptr [rbp - 0x30]
    r10 = v6646;

    // 0x140af1d88: add rax, rdi
    rax = v9579;

    // 0x140af1d8b: sub r8, rdi
    r8 = v9595;

    // 0x140af1d92: add r8, rax
    r8 = v9609;

    // 0x140af1d9f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3239;

    // 0x140af1da6: sub rdx, rcx
    rdx = v9641;

    // 0x140af1dae: mov rax, qword ptr [rbp - 0x178]
    rax = v3226;

    // 0x140af1db5: sbb rax, rdi
    rax = v9653;

    // 0x140af1dbc: mov r9, rax
    r9 = v9663;

    // 0x140af1dbf: mov rax, rbx
    rax = v9419;

    // 0x140af1dc5: add rdx, r9
    rdx = v9667;

    // 0x140af1dc8: add rax, rcx
    rax = v9639;

    // 0x140af1de6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5839;

    // 0x140af1ded: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6420;

    // 0x140af1e08: add rax, rcx
    rax = v9733;

    // 0x140af1e0b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6942;

    // 0x140af1e22: mov r9, qword ptr [rbp - 0x40]
    r9 = v7134;

    // 0x140af1e2a: lea rdx, [rax + rcx]
    rdx = v9759;

    // 0x140af1e40: mov r8, qword ptr [rbp - 0x90]
    r8 = v7485;

    // 0x140af1e47: sub r8, rax
    r8 = t211;

    // 0x140af1e4a: sub r8, rcx
    r8 = v9811;

    // 0x140af1e4d: sub r8, rdi
    r8 = v9819;

    // 0x140af1e5a: add rax, r8
    rax = t212;

    // 0x140af1e69: add rdx, rdi
    rdx = v9849;

    // 0x140af1e79: add rcx, rax
    rcx = v9867;

    // 0x140af1ea0: add rax, rcx
    rax = v9904;

    // 0x140af1ea3: imul rax, r14
    rax = v9906;

    // 0x140af1ebb: sub rcx, rdx
    rcx = v9918;

    // 0x140af1ecf: sub rcx, rdi
    rcx = v9940;

    // 0x140af1ee3: sub rcx, r8
    rcx = v9962;

    // 0x140af1ef8: add r11, qword ptr [rbp - 0xe0]
    r11 = v3144;

    // 0x140af1f02: add r11, rdx
    r11 = v10014;

    // 0x140af1f05: add r11, rdi
    r11 = v10022;

    // 0x140af1f08: add r11, r8
    r11 = v10030;

    // 0x140af1f0b: add r11, r9
    r11 = v10038;

    // 0x140af1f26: pop rbp
    rbp = v2057;

    // 0x14045fb07: mov rsp, r12
    rsp = v8787;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8800;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8813;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8523;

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
    r9 = v9081;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9198;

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
    rdx = v9629;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023d33: mov rsi, r8
    rsi = v10104;

    // 0x140023d36: mov rax, rcx
    rax = v10098;

    // 0x140023d39: movabs r8, 0x21093628ef1311a5
    r8 = 0x21093628ef1311a5;

    // 0x140023d43: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140023d4d: mov r10, rdx
    r10 = v10154;

    // 0x140023d50: imul r10, r9
    r10 = t213;

    // 0x140023d54: mov rbx, r10
    rbx = v10242;

    // 0x140023d57: shr rbx, 0x20
    rbx = t214;

    // 0x140023d5b: mov rcx, r10
    rcx = v10242;

    // 0x140023d5e: shr rcx, 0x3c
    rcx = t215;

    // 0x140023d62: shr rbx, cl
    rbx = t216;

    // 0x140023d65: xor rbx, r10
    rbx = t217;

    // 0x140023d68: imul rbx, r9
    rbx = t218;

    // 0x140023d6c: xor rbx, rdx
    rbx = t219;

    // 0x140023d72: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x140023d85: imul rax, rbx
    rax = t220;

    // 0x140023d93: xor rdi, rdx
    rdi = t221;

    // 0x140023d96: xor rdi, rax
    rdi = t222;

    // 0x140023d99: imul rbx, r8
    rbx = t223;

    // 0x140023da4: sub rax, rbx
    rax = t224;

    // 0x140023da7: mov rcx, rdi
    rcx = v10317;

    // 0x140023daa: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t225;
    *(uint8_t*)0x7fff001fee4e = t226;
    *(uint8_t*)0x7fff001fee4d = t227;
    *(uint8_t*)0x7fff001fee4c = t228;
    *(uint8_t*)0x7fff001fee4b = t229;
    *(uint8_t*)0x7fff001fee4a = t230;
    *(uint8_t*)0x7fff001fee49 = t231;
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
    *(uint8_t*)0x7fff001fee77 = t232;
    *(uint8_t*)0x7fff001fee76 = t233;
    *(uint8_t*)0x7fff001fee75 = t234;
    *(uint8_t*)0x7fff001fee74 = t235;
    *(uint8_t*)0x7fff001fee73 = t236;
    *(uint8_t*)0x7fff001fee72 = t237;
    *(uint8_t*)0x7fff001fee71 = t238;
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
    *(uint8_t*)0x7fff001fee97 = t239;
    *(uint8_t*)0x7fff001fee96 = t240;
    *(uint8_t*)0x7fff001fee95 = t241;
    *(uint8_t*)0x7fff001fee94 = t242;
    *(uint8_t*)0x7fff001fee93 = t243;
    *(uint8_t*)0x7fff001fee92 = t244;
    *(uint8_t*)0x7fff001fee91 = t245;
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
    *(uint8_t*)0x7fff001feecf = t246;
    *(uint8_t*)0x7fff001feece = t247;
    *(uint8_t*)0x7fff001feecd = t248;
    *(uint8_t*)0x7fff001feecc = t249;
    *(uint8_t*)0x7fff001feecb = t250;
    *(uint8_t*)0x7fff001feeca = t251;
    *(uint8_t*)0x7fff001feec9 = t252;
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
    *(uint8_t*)0x7fff001fee27 = t253;
    *(uint8_t*)0x7fff001fee26 = t254;
    *(uint8_t*)0x7fff001fee25 = t255;
    *(uint8_t*)0x7fff001fee24 = t256;
    *(uint8_t*)0x7fff001fee23 = t257;
    *(uint8_t*)0x7fff001fee22 = t258;
    *(uint8_t*)0x7fff001fee21 = t259;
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
    *(uint8_t*)0x7fff001fef2f = t260;
    *(uint8_t*)0x7fff001fef2e = t261;
    *(uint8_t*)0x7fff001fef2d = t262;
    *(uint8_t*)0x7fff001fef2c = t263;
    *(uint8_t*)0x7fff001fef2b = t264;
    *(uint8_t*)0x7fff001fef2a = t265;
    *(uint8_t*)0x7fff001fef29 = t266;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t267;
    *(uint8_t*)0x7fff001fef3e = t268;
    *(uint8_t*)0x7fff001fef3d = t269;
    *(uint8_t*)0x7fff001fef3c = t270;
    *(uint8_t*)0x7fff001fef3b = t271;
    *(uint8_t*)0x7fff001fef3a = t272;
    *(uint8_t*)0x7fff001fef39 = t273;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t274;
    *(uint8_t*)0x7fff001fef46 = t275;
    *(uint8_t*)0x7fff001fef45 = t276;
    *(uint8_t*)0x7fff001fef44 = t277;
    *(uint8_t*)0x7fff001fef43 = t278;
    *(uint8_t*)0x7fff001fef42 = t279;
    *(uint8_t*)0x7fff001fef41 = t280;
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
    *(uint8_t*)0x7fff001fef67 = t281;
    *(uint8_t*)0x7fff001fef66 = t282;
    *(uint8_t*)0x7fff001fef65 = t283;
    *(uint8_t*)0x7fff001fef64 = t284;
    *(uint8_t*)0x7fff001fef63 = t285;
    *(uint8_t*)0x7fff001fef62 = t286;
    *(uint8_t*)0x7fff001fef61 = t287;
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
    *(uint8_t*)0x7fff001fef97 = t288;
    *(uint8_t*)0x7fff001fef96 = t289;
    *(uint8_t*)0x7fff001fef95 = t290;
    *(uint8_t*)0x7fff001fef94 = t291;
    *(uint8_t*)0x7fff001fef93 = t292;
    *(uint8_t*)0x7fff001fef92 = t293;
    *(uint8_t*)0x7fff001fef91 = t294;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t295;
    *(uint8_t*)0x7fff001fef9e = t296;
    *(uint8_t*)0x7fff001fef9d = t297;
    *(uint8_t*)0x7fff001fef9c = t298;
    *(uint8_t*)0x7fff001fef9b = t299;
    *(uint8_t*)0x7fff001fef9a = t300;
    *(uint8_t*)0x7fff001fef99 = t301;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t302;
    *(uint8_t*)0x7fff001fefb6 = t303;
    *(uint8_t*)0x7fff001fefb5 = t304;
    *(uint8_t*)0x7fff001fefb4 = t305;
    *(uint8_t*)0x7fff001fefb3 = t306;
    *(uint8_t*)0x7fff001fefb2 = t307;
    *(uint8_t*)0x7fff001fefb1 = t308;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14040cb7a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418b56c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418b56d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140af087a: push rbp
    *(uint8_t*)0x7fff001fee37 = t281;
    *(uint8_t*)0x7fff001fee36 = t282;
    *(uint8_t*)0x7fff001fee35 = t283;
    *(uint8_t*)0x7fff001fee34 = t284;
    *(uint8_t*)0x7fff001fee33 = t285;
    *(uint8_t*)0x7fff001fee32 = t286;
    *(uint8_t*)0x7fff001fee31 = t287;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140af0889: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1b;
    *(uint8_t*)0x7fff001fed4e = 0x7a;
    *(uint8_t*)0x7fff001fed4d = 0x2b;
    *(uint8_t*)0x7fff001fed4c = 0x30;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0xb8;
    *(uint8_t*)0x7fff001fed49 = 0x1c;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x140af08a5: mov edx, ecx
    *(bytes<0>*)<sym> = t309;

    // 0x140af08a7: and edx, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x140af08a9: lea eax, [rcx + 0x6c]
    *(bytes<0>*)<sym> = t311;

    // 0x140af08ac: and eax, ebx
    *(bytes<0>*)<sym> = t312;

    // 0x140af08b5: mov edi, esi
    *(bytes<0>*)<sym> = t313;

    // 0x140af08b7: and edi, ebx
    *(bytes<0>*)<sym> = t314;

    // 0x140af08b9: cmp eax, edx
    *(bytes<0>*)<sym> = t315;

    // 0x140af08bb: adc esi, 0
    *(bytes<0>*)<sym> = t316;

    // 0x140af08c0: and edx, ebx
    *(bytes<0>*)<sym> = t317;

    // 0x140af08cd: cmp edx, edi
    *(bytes<0>*)<sym> = t318;

    // 0x140af08d3: movzx ecx, cx
    *(bytes<0>*)<sym> = t319;
    *(bytes<0>*)<sym> = t320;

    // 0x140af08fe: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3e915ed9454c7b5a;

    // 0x140af0908: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x140af0926: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2963;

    // 0x140af093a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3011;

    // 0x140af094b: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3031;

    // 0x140af095d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t321;
    *(uint8_t*)0x7fff001fedd6 = t322;
    *(uint8_t*)0x7fff001fedd5 = t323;
    *(uint8_t*)0x7fff001fedd4 = t324;
    *(uint8_t*)0x7fff001fedd3 = t325;
    *(uint8_t*)0x7fff001fedd2 = t326;
    *(uint8_t*)0x7fff001fedd1 = t327;
    *(uint64_t*)0x7fff001fedd0 = v3060;

    // 0x140af0966: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t328;
    *(uint8_t*)0x7fff001fed8e = t329;
    *(uint8_t*)0x7fff001fed8d = t330;
    *(uint8_t*)0x7fff001fed8c = t331;
    *(uint8_t*)0x7fff001fed8b = t332;
    *(uint8_t*)0x7fff001fed8a = t333;
    *(uint8_t*)0x7fff001fed89 = t334;
    *(uint64_t*)0x7fff001fed88 = v3079;

    // 0x140af0972: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t335;
    *(uint8_t*)0x7fff001fed86 = t336;
    *(uint8_t*)0x7fff001fed85 = t337;
    *(uint8_t*)0x7fff001fed84 = t338;
    *(uint8_t*)0x7fff001fed83 = t339;
    *(uint8_t*)0x7fff001fed82 = t340;
    *(uint8_t*)0x7fff001fed81 = t341;
    *(uint64_t*)0x7fff001fed80 = v3092;

    // 0x140af097e: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3105;

    // 0x140af098a: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t342;
    *(uint8_t*)0x7fff001fee0e = t343;
    *(uint8_t*)0x7fff001fee0d = t344;
    *(uint8_t*)0x7fff001fee0c = t345;
    *(uint8_t*)0x7fff001fee0b = t346;
    *(uint8_t*)0x7fff001fee0a = t347;
    *(uint8_t*)0x7fff001fee09 = t348;
    *(uint64_t*)0x7fff001fee08 = v3118;

    // 0x140af0996: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t349;
    *(uint8_t*)0x7fff001feda6 = t350;
    *(uint8_t*)0x7fff001feda5 = t351;
    *(uint8_t*)0x7fff001feda4 = t352;
    *(uint8_t*)0x7fff001feda3 = t353;
    *(uint8_t*)0x7fff001feda2 = t354;
    *(uint8_t*)0x7fff001feda1 = t355;
    *(uint64_t*)0x7fff001feda0 = v3131;

    // 0x140af09a5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3144;

    // 0x140af09b4: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t356;
    *(uint8_t*)0x7fff001fece6 = t357;
    *(uint8_t*)0x7fff001fece5 = t358;
    *(uint8_t*)0x7fff001fece4 = t359;
    *(uint8_t*)0x7fff001fece3 = t360;
    *(uint8_t*)0x7fff001fece2 = t361;
    *(uint8_t*)0x7fff001fece1 = t362;
    *(uint64_t*)0x7fff001fece0 = v3157;

    // 0x140af09c3: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3170;

    // 0x140af09e1: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3187;

    // 0x140af09ef: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3200;

    // 0x140af09fd: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t363;
    *(uint8_t*)0x7fff001fecce = t364;
    *(uint8_t*)0x7fff001feccd = t365;
    *(uint8_t*)0x7fff001feccc = t366;
    *(uint8_t*)0x7fff001feccb = t367;
    *(uint8_t*)0x7fff001fecca = t368;
    *(uint8_t*)0x7fff001fecc9 = t369;
    *(uint64_t*)0x7fff001fecc8 = v3213;

    // 0x140af0a0b: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3226;

    // 0x140af0a19: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3239;

    // 0x140af0a24: lea eax, [r9 + 0x20]
    *(bytes<0>*)<sym> = t370;

    // 0x140af0a28: and eax, ebx
    *(bytes<0>*)<sym> = t371;

    // 0x140af0a33: cmp eax, 0x20
    *(bytes<0>*)<sym> = t372;

    // 0x140af0a39: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t373;

    // 0x140af0a4d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t374;
    *(uint8_t*)0x7fff001fedc6 = t375;
    *(uint8_t*)0x7fff001fedc5 = t376;
    *(uint8_t*)0x7fff001fedc4 = t377;
    *(uint8_t*)0x7fff001fedc3 = t378;
    *(uint8_t*)0x7fff001fedc2 = t379;
    *(uint8_t*)0x7fff001fedc1 = t380;
    *(uint64_t*)0x7fff001fedc0 = v3183;

    // 0x140af0a58: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t381;
    *(uint8_t*)0x7fff001fedce = t382;
    *(uint8_t*)0x7fff001fedcd = t383;
    *(uint8_t*)0x7fff001fedcc = t384;
    *(uint8_t*)0x7fff001fedcb = t385;
    *(uint8_t*)0x7fff001fedca = t386;
    *(uint8_t*)0x7fff001fedc9 = t387;
    *(uint64_t*)0x7fff001fedc8 = v3325;

    // 0x140af0a5e: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t388;

    // 0x140af0a68: and esi, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x140af0a6a: add esi, r9d
    *(bytes<0>*)<sym> = t390;

    // 0x140af0a85: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3413;

    // 0x140af0a93: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xa9;
    *(uint8_t*)0x7fff001fedfe = 0x29;
    *(uint8_t*)0x7fff001fedfd = 0xdf;
    *(uint8_t*)0x7fff001fedfc = 0xad;
    *(uint8_t*)0x7fff001fedfb = 0x2a;
    *(uint8_t*)0x7fff001fedfa = 0xbc;
    *(uint8_t*)0x7fff001fedf9 = 0x89;
    *(uint64_t*)0x7fff001fedf8 = v2944;

    // 0x140af0aa6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xd37f342c2a3dd3a6;

    // 0x140af0aac: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3463;

    // 0x140af0abc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeb26d9d097cbabba;

    // 0x140af0ac2: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3493;

    // 0x140af0ad0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xeb26d9d097cbabb9;

    // 0x140af0adc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3520;

    // 0x140af0af5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3564;

    // 0x140af0b09: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3252;

    // 0x140af0b16: lea r14d, [r12 + r10]
    *(bytes<0>*)<sym> = t391;

    // 0x140af0b1a: and r14d, eax
    *(bytes<0>*)<sym> = t392;

    // 0x140af0b1d: lea edx, [r10 + r12]
    *(bytes<0>*)<sym> = t391;

    // 0x140af0b21: add edx, 0x20
    *(bytes<0>*)<sym> = t393;

    // 0x140af0b24: and edx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x140af0b29: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t395;
    *(uint8_t*)0x7fff001fedf6 = t396;
    *(uint8_t*)0x7fff001fedf5 = t397;
    *(uint8_t*)0x7fff001fedf4 = t398;
    *(uint8_t*)0x7fff001fedf3 = t399;
    *(uint8_t*)0x7fff001fedf2 = t400;
    *(uint8_t*)0x7fff001fedf1 = t401;
    *(uint64_t*)0x7fff001fedf0 = v3185;

    // 0x140af0b3a: cmp esi, r14d
    *(bytes<0>*)<sym> = t402;

    // 0x140af0b40: add r10d, eax
    *(bytes<0>*)<sym> = t403;

    // 0x140af0b47: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t404;
    *(uint8_t*)0x7fff001fedee = t405;
    *(uint8_t*)0x7fff001feded = t406;
    *(uint8_t*)0x7fff001fedec = t407;
    *(uint8_t*)0x7fff001fedeb = t408;
    *(uint8_t*)0x7fff001fedea = t409;
    *(uint8_t*)0x7fff001fede9 = t410;
    *(uint64_t*)0x7fff001fede8 = v3709;

    // 0x140af0b52: and edi, esi
    *(bytes<0>*)<sym> = t411;

    // 0x140af0b54: cmp edx, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x140af0b5a: adc r8d, r15d
    *(bytes<0>*)<sym> = t413;

    // 0x140af0b67: mov qword ptr [r9 + r13], rbx
    *(uint8_t*)0x7fff001feca7 = t414;
    *(uint8_t*)0x7fff001feca6 = t415;
    *(uint8_t*)0x7fff001feca5 = t416;
    *(uint8_t*)0x7fff001feca4 = t417;
    *(uint8_t*)0x7fff001feca3 = t418;
    *(uint8_t*)0x7fff001feca2 = t419;
    *(uint8_t*)0x7fff001feca1 = t420;
    *(uint64_t*)0x7fff001feca0 = v3312;

    // 0x140af0b75: and r9d, esi
    *(bytes<0>*)<sym> = t421;

    // 0x140af0b7f: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = t422;
    *(uint8_t*)0x7fff001fed92 = t423;
    *(uint8_t*)0x7fff001fed91 = t424;
    *(uint32_t*)0x7fff001fed90 = v3726;

    // 0x140af0b85: cmp r15d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x140af0b8e: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t411;

    // 0x140af0b98: and ebx, eax
    *(bytes<0>*)<sym> = t426;

    // 0x140af0b9a: or ebx, r13d
    *(bytes<0>*)<sym> = t427;

    // 0x140af0ba0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t428;
    *(uint8_t*)0x7fff001fed9e = t429;
    *(uint8_t*)0x7fff001fed9d = t430;
    *(uint8_t*)0x7fff001fed9c = t431;
    *(uint8_t*)0x7fff001fed9b = t432;
    *(uint8_t*)0x7fff001fed9a = t433;
    *(uint8_t*)0x7fff001fed99 = t434;
    *(uint64_t*)0x7fff001fed98 = v3790;

    // 0x140af0ba7: add r12d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x140af0baa: cmp r9d, edi
    *(bytes<0>*)<sym> = t436;

    // 0x140af0bb4: movzx r9d, r9w
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x140af0bf8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v3589;

    // 0x140af0c5a: mov qword ptr [r9 + rax], rdx
    *(uint64_t*)0x7fff001feca0 = v4069;

    // 0x140af0c76: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t439;

    // 0x140af0c81: and eax, edi
    *(bytes<0>*)<sym> = t440;

    // 0x140af0c85: cmp eax, 0x10
    *(bytes<0>*)<sym> = t441;

    // 0x140af0c8b: add r11d, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x140af0c9a: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t443;

    // 0x140af0ca4: and edx, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x140af0ca6: add edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t445;

    // 0x140af0cc5: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t446;

    // 0x140af0cc9: add r11d, 0x10
    *(bytes<0>*)<sym> = t447;

    // 0x140af0cd7: and r11d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x140af0cda: cmp r11d, r14d
    *(bytes<0>*)<sym> = t449;

    // 0x140af0cdd: adc r10d, r15d
    *(bytes<0>*)<sym> = t450;

    // 0x140af0cea: and edx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x140af0cec: cmp edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t452;

    // 0x140af0d03: movzx eax, bx
    *(bytes<0>*)<sym> = t453;
    *(bytes<0>*)<sym> = t454;

    // 0x140af0d9a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xd7;
    *(uint8_t*)0x7fff001fecfe = 0xfd;
    *(uint8_t*)0x7fff001fecfd = 0x23;
    *(uint8_t*)0x7fff001fecfc = 0x48;
    *(uint8_t*)0x7fff001fecfb = 0xf6;
    *(uint8_t*)0x7fff001fecfa = 0x2e;
    *(uint8_t*)0x7fff001fecf9 = 0xa7;
    *(uint64_t*)0x7fff001fecf8 = v4515;

    // 0x140af0db0: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x87;
    *(uint8_t*)0x7fff001fed9e = 0xca;
    *(uint8_t*)0x7fff001fed9d = 0x18;
    *(uint8_t*)0x7fff001fed9c = 0x16;
    *(uint8_t*)0x7fff001fed9b = 0x76;
    *(uint8_t*)0x7fff001fed9a = 0xdc;
    *(uint8_t*)0x7fff001fed99 = 0x6f;
    *(uint64_t*)0x7fff001fed98 = v4542;

    // 0x140af0dbb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4561;

    // 0x140af0dda: movdqu xmmword ptr [rcx + rax], xmm1
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint128_t*)0x7fff001feca0 = 0x87ca181676dc6f9a;

    // 0x140af0e58: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0xa9;
    *(uint8_t*)0x7fff001fed0e = 0x43;
    *(uint8_t*)0x7fff001fed0d = 0x71;
    *(uint8_t*)0x7fff001fed0c = 0x35;
    *(uint8_t*)0x7fff001fed0b = 0x23;
    *(uint8_t*)0x7fff001fed0a = 0xa2;
    *(uint8_t*)0x7fff001fed09 = 0x4d;
    *(uint64_t*)0x7fff001fed08 = v4746;

    // 0x140af0e84: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001feca7 = t455;
    *(uint8_t*)0x7fff001feca6 = t456;
    *(uint8_t*)0x7fff001feca5 = t457;
    *(uint8_t*)0x7fff001feca4 = t458;
    *(uint8_t*)0x7fff001feca3 = t459;
    *(uint8_t*)0x7fff001feca2 = t460;
    *(uint8_t*)0x7fff001feca1 = t461;
    *(uint64_t*)0x7fff001feca0 = v4789;

    // 0x140af0ed0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t462;
    *(uint8_t*)0x7fff001fedce = t463;
    *(uint8_t*)0x7fff001fedcd = t464;
    *(uint8_t*)0x7fff001fedcc = t465;
    *(uint8_t*)0x7fff001fedcb = t466;
    *(uint8_t*)0x7fff001fedca = t467;
    *(uint8_t*)0x7fff001fedc9 = t468;
    *(uint64_t*)0x7fff001fedc8 = v4875;

    // 0x140af0f0c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t469;
    *(uint8_t*)0x7fff001fed06 = t470;
    *(uint8_t*)0x7fff001fed05 = t471;
    *(uint8_t*)0x7fff001fed04 = t472;
    *(uint8_t*)0x7fff001fed03 = t473;
    *(uint8_t*)0x7fff001fed02 = t474;
    *(uint8_t*)0x7fff001fed01 = t475;
    *(uint64_t*)0x7fff001fed00 = v4939;

    // 0x140af0f4e: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x826054e0;

    // 0x140af0fea: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001feca3 = 0x7d;
    *(uint8_t*)0x7fff001feca2 = 0x69;
    *(uint8_t*)0x7fff001feca1 = 0x33;
    *(uint32_t*)0x7fff001feca0 = 0x7d6933b3;

    // 0x140af10c3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x67;
    *(uint8_t*)0x7fff001fed26 = 0xb5;
    *(uint8_t*)0x7fff001fed25 = 0xfd;
    *(uint8_t*)0x7fff001fed24 = 0xc2;
    *(uint8_t*)0x7fff001fed23 = 0xd1;
    *(uint8_t*)0x7fff001fed22 = 0x25;
    *(uint8_t*)0x7fff001fed21 = 0xe9;
    *(uint64_t*)0x7fff001fed20 = v5432;

    // 0x140af1163: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x2;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v5610;

    // 0x140af1224: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xb8;
    *(uint8_t*)0x7fff001fed16 = 0x3b;
    *(uint8_t*)0x7fff001fed15 = 0x61;
    *(uint8_t*)0x7fff001fed14 = 0x4d;
    *(uint8_t*)0x7fff001fed13 = 0x99;
    *(uint8_t*)0x7fff001fed12 = 0x20;
    *(uint8_t*)0x7fff001fed11 = 0x5f;
    *(uint64_t*)0x7fff001fed10 = v5839;

    // 0x140af1279: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x214e21ecd16d1f33;

    // 0x140af1289: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5957;

    // 0x140af1304: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6114;

    // 0x140af1326: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x63faa9c0d4974d54;

    // 0x140af132c: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140af136d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdfc1b8c5d613b117;

    // 0x140af1374: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6248;

    // 0x140af13c1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb21cb3d3ff54ea8b;

    // 0x140af13c7: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140af13ff: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0xd4;
    *(uint8_t*)0x7fff001fed1e = 0xb;
    *(uint8_t*)0x7fff001fed1d = 0x4;
    *(uint8_t*)0x7fff001fed1c = 0xee;
    *(uint8_t*)0x7fff001fed1b = 0xd;
    *(uint8_t*)0x7fff001fed1a = 0xef;
    *(uint8_t*)0x7fff001fed19 = 0x46;
    *(uint64_t*)0x7fff001fed18 = v6420;

    // 0x140af1421: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6468;

    // 0x140af14aa: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6498;

    // 0x140af14b1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6646;

    // 0x140af14c9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x344133cebdaa9644;

    // 0x140af14cf: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140af1510: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1781d8b7a40d8ba5;

    // 0x140af1516: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140af1529: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5301;

    // 0x140af1563: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f359665c92473b7;

    // 0x140af1569: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140af159b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x1d;
    *(uint8_t*)0x7fff001fed3e = 0x17;
    *(uint8_t*)0x7fff001fed3d = 0x55;
    *(uint8_t*)0x7fff001fed3c = 0x6e;
    *(uint8_t*)0x7fff001fed3b = 0x2a;
    *(uint8_t*)0x7fff001fed3a = 0x33;
    *(uint8_t*)0x7fff001fed39 = 0xe9;
    *(uint64_t*)0x7fff001fed38 = v6942;

    // 0x140af15ae: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v6663;

    // 0x140af15e6: mov ecx, edx
    *(bytes<0>*)<sym> = t476;

    // 0x140af161b: mov ecx, edx
    *(bytes<0>*)<sym> = t477;

    // 0x140af1634: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7134;

    // 0x140af165e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7187;

    // 0x140af1675: cmp r15, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x140af167b: mov r14d, edx
    *(bytes<0>*)<sym> = t479;

    // 0x140af167e: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t480;
    *(uint32_t*)0x7fff001fed78 = t479;

    // 0x140af16a7: mov ecx, edx
    *(bytes<0>*)<sym> = t481;

    // 0x140af16c0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t482;

    // 0x140af16c7: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t483;
    *(uint8_t*)0x7fff001fee2f = t483;

    // 0x140af16ee: mov ecx, edx
    *(bytes<0>*)<sym> = t484;

    // 0x140af1712: cmp rbx, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x140af1718: mov r14d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x140af171b: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t487;
    *(uint32_t*)0x7fff001fed7c = t486;

    // 0x140af1747: mov ecx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x140af1756: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t489;
    *(uint8_t*)0x7fff001feda6 = t490;
    *(uint8_t*)0x7fff001feda5 = t491;
    *(uint8_t*)0x7fff001feda4 = t492;
    *(uint8_t*)0x7fff001feda3 = t493;
    *(uint8_t*)0x7fff001feda2 = t494;
    *(uint8_t*)0x7fff001feda1 = t495;
    *(uint64_t*)0x7fff001feda0 = v7485;

    // 0x140af178f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7565;

    // 0x140af17ad: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x1c;
    *(uint8_t*)0x7fff001fedae = 0x2c;
    *(uint8_t*)0x7fff001fedad = 0xda;
    *(uint8_t*)0x7fff001fedac = 0x7;
    *(uint8_t*)0x7fff001fedab = 0x5c;
    *(uint8_t*)0x7fff001fedaa = 0xc5;
    *(uint8_t*)0x7fff001feda9 = 0x92;
    *(uint64_t*)0x7fff001feda8 = v7615;

    // 0x140af185b: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af1864: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af18ab: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af18b3: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af18ca: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af18da: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af1953: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8224;

    // 0x140af196b: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8246;

    // 0x140af1975: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t496;
    *(uint8_t*)0x7fff001fed8e = t497;
    *(uint8_t*)0x7fff001fed8d = t498;
    *(uint8_t*)0x7fff001fed8c = t499;
    *(uint8_t*)0x7fff001fed8b = t500;
    *(uint8_t*)0x7fff001fed8a = t501;
    *(uint8_t*)0x7fff001fed89 = t502;
    *(uint64_t*)0x7fff001fed88 = v8272;

    // 0x140af19f1: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t503;
    *(uint8_t*)0x7fff001fed86 = t504;
    *(uint8_t*)0x7fff001fed85 = t505;
    *(uint8_t*)0x7fff001fed84 = t506;
    *(uint8_t*)0x7fff001fed83 = t507;
    *(uint8_t*)0x7fff001fed82 = t508;
    *(uint8_t*)0x7fff001fed81 = t509;
    *(uint64_t*)0x7fff001fed80 = v8433;

    // 0x140af1a3c: mov r11d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x140af1a45: and r11d, r15d
    *(bytes<0>*)<sym> = t511;

    // 0x140af1a54: mov r9d, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x140af1a57: or r9d, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x140af1a60: lea r14d, [rbx - 1]
    *(bytes<0>*)<sym> = t514;

    // 0x140af1a67: and r14d, r15d
    *(bytes<0>*)<sym> = t515;

    // 0x140af1a6c: cmp r14d, r15d
    *(bytes<0>*)<sym> = t516;

    // 0x140af1a7b: cmp r11d, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x140af1a9a: mov qword ptr [r11 + r14], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x3d;
    *(uint64_t*)0x7fff001ff008 = v8623;

    // 0x140af1a9e: add r10d, ebx
    *(bytes<0>*)<sym> = t518;

    // 0x140af1aa1: lea r14d, [r10 + r13]
    *(bytes<0>*)<sym> = t519;

    // 0x140af1aa8: and r11d, r12d
    *(bytes<0>*)<sym> = t520;

    // 0x140af1aab: sub r14d, r9d
    *(bytes<0>*)<sym> = t521;

    // 0x140af1aae: sub r14d, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x140af1ab1: and r12d, r14d
    *(bytes<0>*)<sym> = t523;

    // 0x140af1ab8: and ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t524;

    // 0x140af1ac4: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t525;

    // 0x140af1acf: and r14d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x140af1ad5: cmp r11d, r13d
    *(bytes<0>*)<sym> = t527;

    // 0x140af1adc: or r10d, r14d
    *(bytes<0>*)<sym> = t528;

    // 0x140af1ae1: cmp r12d, r11d
    *(bytes<0>*)<sym> = t529;

    // 0x140af1afd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xfc;
    *(uint8_t*)0x7fff001fedc6 = 0xd1;
    *(uint8_t*)0x7fff001fedc5 = 0x41;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0xaf;
    *(uint8_t*)0x7fff001fedc2 = 0x4d;
    *(uint8_t*)0x7fff001fedc1 = 0xf9;
    *(uint64_t*)0x7fff001fedc0 = v8774;

    // 0x140af1b08: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x41;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0xaf;
    *(uint8_t*)0x7fff001fee42 = 0x4d;
    *(uint8_t*)0x7fff001fee41 = 0xf9;
    *(uint64_t*)0x7fff001fee40 = v8774;

    // 0x140af1b13: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t530;
    *(uint8_t*)0x7fff001fee4e = t531;
    *(uint8_t*)0x7fff001fee4d = t532;
    *(uint8_t*)0x7fff001fee4c = t533;
    *(uint8_t*)0x7fff001fee4b = t534;
    *(uint8_t*)0x7fff001fee4a = t535;
    *(uint8_t*)0x7fff001fee49 = t536;
    *(uint64_t*)0x7fff001fee48 = v8800;

    // 0x140af1b1f: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t537;
    *(uint8_t*)0x7fff001fee76 = t538;
    *(uint8_t*)0x7fff001fee75 = t539;
    *(uint8_t*)0x7fff001fee74 = t540;
    *(uint8_t*)0x7fff001fee73 = t541;
    *(uint8_t*)0x7fff001fee72 = t542;
    *(uint8_t*)0x7fff001fee71 = t543;
    *(uint64_t*)0x7fff001fee70 = v8813;

    // 0x140af1b24: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8523;

    // 0x140af1b29: mov qword ptr [r12 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8515;

    // 0x140af1b34: add r9d, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x140af1b37: neg r9d
    *(bytes<0>*)<sym> = t545;

    // 0x140af1b3c: test r9d, 0x3c00001
    *(bytes<0>*)<sym> = t546;

    // 0x140af1b46: and edx, r15d
    *(bytes<0>*)<sym> = t547;

    // 0x140af1b49: or edx, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x140af1b4b: sub r10d, edx
    *(bytes<0>*)<sym> = t549;

    // 0x140af1bf7: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v9081;

    // 0x140af1c49: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x9;
    *(uint8_t*)0x7fff001fef36 = 0xcb;
    *(uint8_t*)0x7fff001fef35 = 0xce;
    *(uint8_t*)0x7fff001fef34 = 0x99;
    *(uint8_t*)0x7fff001fef33 = 0x5a;
    *(uint8_t*)0x7fff001fef32 = 0x5c;
    *(uint8_t*)0x7fff001fef31 = 0x40;
    *(uint64_t*)0x7fff001fef30 = v9198;

    // 0x140af1cbd: mov ebx, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t486;

    // 0x140af1ccb: mov ebx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t479;

    // 0x140af1d19: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9445;

    // 0x140af1d21: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9453;

    // 0x140af1dce: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v9629;

    // 0x140af1dd6: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9684;

    // 0x140af1dde: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9692;

    // 0x140af1e7c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9875;

    // 0x14045fb0a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xfb;
    *(uint64_t*)0x7fff001fee38 = 0x14045fb0f;

    // 0x14045fb17: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xfb;
    *(uint64_t*)0x7fff001feff8 = 0x14045fb1b;

    // 0x140023d2a: push r14
    *(uint8_t*)0x7fff001feff7 = t564;
    *(uint8_t*)0x7fff001feff6 = t565;
    *(uint8_t*)0x7fff001feff5 = t566;
    *(uint8_t*)0x7fff001feff4 = t567;
    *(uint8_t*)0x7fff001feff3 = t568;
    *(uint8_t*)0x7fff001feff2 = t569;
    *(uint8_t*)0x7fff001feff1 = t570;
    *(uint64_t*)0x7fff001feff0 = v10110;

    // 0x140023d2c: push rsi
    *(uint8_t*)0x7fff001fefef = t571;
    *(uint8_t*)0x7fff001fefee = t572;
    *(uint8_t*)0x7fff001fefed = t573;
    *(uint8_t*)0x7fff001fefec = t574;
    *(uint8_t*)0x7fff001fefeb = t575;
    *(uint8_t*)0x7fff001fefea = t576;
    *(uint8_t*)0x7fff001fefe9 = t577;
    *(uint64_t*)0x7fff001fefe8 = v10118;

    // 0x140023d2d: push rdi
    *(uint8_t*)0x7fff001fefe7 = t578;
    *(uint8_t*)0x7fff001fefe6 = t579;
    *(uint8_t*)0x7fff001fefe5 = t580;
    *(uint8_t*)0x7fff001fefe4 = t581;
    *(uint8_t*)0x7fff001fefe3 = t582;
    *(uint8_t*)0x7fff001fefe2 = t583;
    *(uint8_t*)0x7fff001fefe1 = t584;
    *(uint64_t*)0x7fff001fefe0 = v10150;

    // 0x140023d2e: push rbx
    *(uint8_t*)0x7fff001fefdf = t585;
    *(uint8_t*)0x7fff001fefde = t586;
    *(uint8_t*)0x7fff001fefdd = t587;
    *(uint8_t*)0x7fff001fefdc = t588;
    *(uint8_t*)0x7fff001fefdb = t589;
    *(uint8_t*)0x7fff001fefda = t590;
    *(uint8_t*)0x7fff001fefd9 = t591;
    *(uint64_t*)0x7fff001fefd8 = v10148;

    // 0x140023d6f: mov qword ptr [rsi], rax
    *(uint8_t*)0x7 = t592;
    *(uint8_t*)0x6 = t593;
    *(uint8_t*)0x5 = t594;
    *(uint8_t*)0x4 = t595;
    *(uint8_t*)0x3 = t596;
    *(uint8_t*)0x2 = t597;
    *(uint8_t*)0x1 = t598;
    *(uint64_t*)0x0 = v10234;

    // 0x140023daa: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x3d;
    *(uint64_t*)0x7fff001fefa8 = 0x140023dac;

    // 0xa079e2f26edf2f30: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t599;
    *(uint8_t*)0xa079e2f26edf2f30 = t599;

    // 0xa079e2f26edf2f32: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t600;
    *(uint8_t*)0xa079e2f26edf2f30 = t600;

    // 0xa079e2f26edf2f34: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t601;
    *(uint8_t*)0xa079e2f26edf2f30 = t601;

    // 0xa079e2f26edf2f36: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t602;
    *(uint8_t*)0xa079e2f26edf2f30 = t602;

    // 0xa079e2f26edf2f38: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t603;
    *(uint8_t*)0xa079e2f26edf2f30 = t603;

    // 0xa079e2f26edf2f3a: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t604;
    *(uint8_t*)0xa079e2f26edf2f30 = t604;

    // 0xa079e2f26edf2f3c: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t605;
    *(uint8_t*)0xa079e2f26edf2f30 = t605;

    // 0xa079e2f26edf2f3e: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t606;
    *(uint8_t*)0xa079e2f26edf2f30 = t606;

    // 0xa079e2f26edf2f40: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t607;
    *(uint8_t*)0xa079e2f26edf2f30 = t607;

    // 0xa079e2f26edf2f42: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t608;
    *(uint8_t*)0xa079e2f26edf2f30 = t608;

    // 0xa079e2f26edf2f44: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t609;
    *(uint8_t*)0xa079e2f26edf2f30 = t609;

    // 0xa079e2f26edf2f46: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t610;
    *(uint8_t*)0xa079e2f26edf2f30 = t610;

    // 0xa079e2f26edf2f48: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t611;
    *(uint8_t*)0xa079e2f26edf2f30 = t611;

    // 0xa079e2f26edf2f4a: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t612;
    *(uint8_t*)0xa079e2f26edf2f30 = t612;

    // 0xa079e2f26edf2f4c: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t613;
    *(uint8_t*)0xa079e2f26edf2f30 = t613;

    // 0xa079e2f26edf2f4e: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t614;
    *(uint8_t*)0xa079e2f26edf2f30 = t614;

    // 0xa079e2f26edf2f50: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t615;
    *(uint8_t*)0xa079e2f26edf2f30 = t615;

    // 0xa079e2f26edf2f52: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t616;
    *(uint8_t*)0xa079e2f26edf2f30 = t616;

    // 0xa079e2f26edf2f54: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t617;
    *(uint8_t*)0xa079e2f26edf2f30 = t617;

    // 0xa079e2f26edf2f56: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t618;
    *(uint8_t*)0xa079e2f26edf2f30 = t618;

    // 0xa079e2f26edf2f58: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t619;
    *(uint8_t*)0xa079e2f26edf2f30 = t619;

    // 0xa079e2f26edf2f5a: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t620;
    *(uint8_t*)0xa079e2f26edf2f30 = t620;

    // 0xa079e2f26edf2f5c: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t621;
    *(uint8_t*)0xa079e2f26edf2f30 = t621;

    // 0xa079e2f26edf2f5e: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t622;
    *(uint8_t*)0xa079e2f26edf2f30 = t622;

    // 0xa079e2f26edf2f60: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t623;
    *(uint8_t*)0xa079e2f26edf2f30 = t623;

    // 0xa079e2f26edf2f62: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t624;
    *(uint8_t*)0xa079e2f26edf2f30 = t624;

    // 0xa079e2f26edf2f64: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t625;
    *(uint8_t*)0xa079e2f26edf2f30 = t625;

    // 0xa079e2f26edf2f66: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t626;
    *(uint8_t*)0xa079e2f26edf2f30 = t626;

    // 0xa079e2f26edf2f68: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t627;
    *(uint8_t*)0xa079e2f26edf2f30 = t627;

    // 0xa079e2f26edf2f6a: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t628;
    *(uint8_t*)0xa079e2f26edf2f30 = t628;

    // 0xa079e2f26edf2f6c: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t629;
    *(uint8_t*)0xa079e2f26edf2f30 = t629;

    // 0xa079e2f26edf2f6e: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t630;
    *(uint8_t*)0xa079e2f26edf2f30 = t630;

    // 0xa079e2f26edf2f70: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t631;
    *(uint8_t*)0xa079e2f26edf2f30 = t631;

    // 0xa079e2f26edf2f72: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t632;
    *(uint8_t*)0xa079e2f26edf2f30 = t632;

    // 0xa079e2f26edf2f74: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t633;
    *(uint8_t*)0xa079e2f26edf2f30 = t633;

    // 0xa079e2f26edf2f76: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t634;
    *(uint8_t*)0xa079e2f26edf2f30 = t634;

    // 0xa079e2f26edf2f78: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t635;
    *(uint8_t*)0xa079e2f26edf2f30 = t635;

    // 0xa079e2f26edf2f7a: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t636;
    *(uint8_t*)0xa079e2f26edf2f30 = t636;

    // 0xa079e2f26edf2f7c: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t637;
    *(uint8_t*)0xa079e2f26edf2f30 = t637;

    // 0xa079e2f26edf2f7e: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t638;
    *(uint8_t*)0xa079e2f26edf2f30 = t638;

    // 0xa079e2f26edf2f80: add byte ptr [rax], al
    *(uint8_t*)0xa079e2f26edf2f30 = t639;
    *(uint8_t*)0xa079e2f26edf2f30 = t639;
```
