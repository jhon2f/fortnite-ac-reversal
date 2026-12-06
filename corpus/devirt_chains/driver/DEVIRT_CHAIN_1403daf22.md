# Devirtualized pseudocode — chain driver_1403daf22

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403daf22` |
| seed | `0xde50e95dcb27f8b` |
| insns_emulated | `4000` |
| expected_insns | `1431` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2595e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1365 |
| raw mem_writes | 6436 |
| stmts after lifting | 7801 |
| constant-only writes before fold | 6760 |
| constant-only writes after fold  | 6760 |
| byte-stores coalesced | 5083 |
| stmts killed by DCE | 5907 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25960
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
   t61 = (v3986 + v3978)
   t62 = (v4094 - v4096)
   t63 = zext<?>(v4112)
   t64 = zext<?>(v4119)
   t65 = concat(0x0, ((v4136 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4144)
   t67 = (v4153 << 0x1a)
   t68 = (v4120 | v4155)
   t69 = concat(0x0, ((v4181 == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v4185)
   t71 = zext<?>(v4193)
   t72 = (v4194 << 0x34)
   t73 = (v4162 & v4209)
   t74 = (v4211 | v4202)
   t75 = zext<?>(v4229)
   t76 = zext<?>(v4232)
   t77 = (v4241 - v4218)
   t78 = zext<?>(v4255)
   t79 = zext<?>(v4271)
   t80 = (v4272 << 0x1a)
   t81 = (v4256 | v4282)
   t82 = zext<?>(v4296)
   t83 = concat(extract<63:16>(v3846), ((extract<15:0>(v3845) + extract<15:0>(v3790)) + zext<?>(v4306)))
   t84 = zext<?>(v4325)
   t85 = (v4326 << 0x34)
   t86 = (v4289 & v4335)
   t87 = (v4337 | v4328)
   t88 = (v4351 - v4344)
   t89 = (v4384 << 0x1a)
   t90 = (v3627 | v4386)
   t91 = (v3867 << 0x34)
   t92 = (v4393 & v4335)
   t93 = (v4407 | v4400)
   t94 = (v4421 - v4414)
   t95 = (v4746 - v4765)
   t96 = (v4775 + v4767)
   t97 = (v6995 ^ v6991)
   t98 = (v6997 * v6991)
   t99 = (v7008 >> 0x3c)
  t100 = (v7034 >> 0x4)
  t101 = zext<?>(v7045)
  t102 = (v7038 >> (zext<64>(extract<7:0>(v7010)) & 0x3f))
  t103 = (v7067 ^ v7065)
  t104 = (v7069 * v7065)
  t105 = (v7080 >> 0x3c)
  t106 = (v7089 >> 0x4)
  t107 = zext<?>(v7100)
  t108 = (v7093 >> (zext<64>(extract<7:0>(v7082)) & 0x3f))
  t109 = (v7048 ^ v7004)
  t110 = (v7110 * v6991)
  t111 = (v7103 ^ v7076)
  t112 = (v7121 * v7065)
  t113 = (v7128 ^ v7117)
  t114 = concat(0x0, ((v7226 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v7230)
  t116 = (v7242 ^ v7240)
  t117 = (v7244 * v7240)
  t118 = (v7255 >> 0x3c)
  t119 = (v7264 >> 0x4)
  t120 = zext<?>(v7275)
  t121 = (v7268 >> (zext<64>(extract<7:0>(v7257)) & 0x3f))
  t122 = (v7278 ^ v7251)
  t123 = (v7285 * v7240)
  t124 = (v7292 ^ v7117)
  t125 = concat(extract<63:8>(v7204), ((v7311 == 1) ? 0x1 : 0x0))
  t126 = (v7321 ^ v7319)
  t127 = (v7323 * v7319)
  t128 = (v7334 >> 0x3c)
  t129 = (v7343 >> 0x4)
  t130 = zext<?>(v7354)
  t131 = (v7347 >> (zext<64>(extract<7:0>(v7336)) & 0x3f))
  t132 = (v7357 ^ v7330)
  t133 = (v7364 * v7319)
  t134 = concat(extract<63:8>(v7375), (((v7226 == 1) ? 0x1 : 0x0) & ((v7311 == 1) ? 0x1 : 0x0)))
  t135 = concat(extract<63:8>(v7375), 0x0)
  t136 = (v7371 ^ v7117)
  t137 = concat(0x0, ((v7413 == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v7417)
  t139 = (v7429 ^ v7427)
  t140 = (v7431 * v7427)
  t141 = (v7442 >> 0x3c)
  t142 = (v7451 >> 0x4)
  t143 = zext<?>(v7464)
  t144 = (v7457 >> (zext<64>(extract<7:0>(v7444)) & 0x3f))
  t145 = (v7467 ^ v7453)
  t146 = (v7474 * v7427)
  t147 = (v7481 ^ v7117)
  t148 = (v7537 + v7529)
  t149 = zext<?>(v9316)
  t150 = concat(extract<63:8>(v9317), (((v7413 == 1) ? 0x1 : 0x0) & ((v7311 == 1) ? 0x1 : 0x0)))
  t151 = concat(extract<63:8>(v9317), 0x0)
  t152 = zext<?>(v9335)
  t153 = (v9789 - v9739)
  t154 = (v9815 + v9807)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<31:0>(v2807)
  t240 = (v2811 & 0x3ffffff)
  t241 = extract<31:0>((0x6c + v2807))
  t242 = (v2822 & 0x3ffffff)
  t243 = extract<31:0>(v2835)
  t244 = (v2842 & 0x3ffffff)
  t245 = (v2825 - v2814)
  t246 = (extract<31:0>(v2835) + zext<?>(v2855))
  t247 = (v2861 & 0x3ffffff)
  t248 = (v2872 - v2845)
  t249 = (extract<15:0>(v2894) + zext<?>(v2903))
  t250 = zext<?>(v2917)
  t251 = extract<63:56>(v3060)
  t252 = extract<55:48>(v3060)
  t253 = extract<47:40>(v3060)
  t254 = extract<39:32>(v3060)
  t255 = extract<31:24>(v3060)
  t256 = extract<23:16>(v3060)
  t257 = extract<15:8>(v3060)
  t258 = extract<63:56>(v3079)
  t259 = extract<55:48>(v3079)
  t260 = extract<47:40>(v3079)
  t261 = extract<39:32>(v3079)
  t262 = extract<31:24>(v3079)
  t263 = extract<23:16>(v3079)
  t264 = extract<15:8>(v3079)
  t265 = extract<63:56>(v3092)
  t266 = extract<55:48>(v3092)
  t267 = extract<47:40>(v3092)
  t268 = extract<39:32>(v3092)
  t269 = extract<31:24>(v3092)
  t270 = extract<23:16>(v3092)
  t271 = extract<15:8>(v3092)
  t272 = extract<63:56>(v3118)
  t273 = extract<55:48>(v3118)
  t274 = extract<47:40>(v3118)
  t275 = extract<39:32>(v3118)
  t276 = extract<31:24>(v3118)
  t277 = extract<23:16>(v3118)
  t278 = extract<15:8>(v3118)
  t279 = extract<63:56>(v3131)
  t280 = extract<55:48>(v3131)
  t281 = extract<47:40>(v3131)
  t282 = extract<39:32>(v3131)
  t283 = extract<31:24>(v3131)
  t284 = extract<23:16>(v3131)
  t285 = extract<15:8>(v3131)
  t286 = extract<63:56>(v3157)
  t287 = extract<55:48>(v3157)
  t288 = extract<47:40>(v3157)
  t289 = extract<39:32>(v3157)
  t290 = extract<31:24>(v3157)
  t291 = extract<23:16>(v3157)
  t292 = extract<15:8>(v3157)
  t293 = extract<63:56>(v3213)
  t294 = extract<55:48>(v3213)
  t295 = extract<47:40>(v3213)
  t296 = extract<39:32>(v3213)
  t297 = extract<31:24>(v3213)
  t298 = extract<23:16>(v3213)
  t299 = extract<15:8>(v3213)
  t300 = extract<31:0>((0x20 + v3183))
  t301 = (v3254 & 0x3ffffff)
  t302 = (v3257 - 0x20)
  t303 = extract<31:0>((v3289 + v3267))
  t304 = extract<63:56>(v3183)
  t305 = extract<55:48>(v3183)
  t306 = extract<47:40>(v3183)
  t307 = extract<39:32>(v3183)
  t308 = extract<31:24>(v3183)
  t309 = extract<23:16>(v3183)
  t310 = extract<15:8>(v3183)
  t311 = extract<63:56>(v3325)
  t312 = extract<55:48>(v3325)
  t313 = extract<47:40>(v3325)
  t314 = extract<39:32>(v3325)
  t315 = extract<31:24>(v3325)
  t316 = extract<23:16>(v3325)
  t317 = extract<15:8>(v3325)
  t318 = (v3291 & 0x3ffffff)
  t319 = (extract<31:0>(v3359) & extract<31:0>(v3289))
  t320 = (v3361 + extract<31:0>(v3332))
  t321 = extract<31:0>(v3185)
  t322 = (v3623 & 0x3ffffff)
  t323 = (v3634 + 0x20)
  t324 = (v3637 & 0x3ffffff)
  t325 = extract<63:56>(v3185)
  t326 = extract<55:48>(v3185)
  t327 = extract<47:40>(v3185)
  t328 = extract<39:32>(v3185)
  t329 = extract<31:24>(v3185)
  t330 = extract<23:16>(v3185)
  t331 = extract<15:8>(v3185)
  t332 = -(v3626)
  t333 = (extract<31:0>(v3667) + extract<31:0>(v3698))
  t334 = extract<63:56>(v3709)
  t335 = extract<55:48>(v3709)
  t336 = extract<47:40>(v3709)
  t337 = extract<39:32>(v3709)
  t338 = extract<31:24>(v3700)
  t339 = extract<23:16>(v3700)
  t340 = extract<15:8>(v3700)
  t341 = (v3700 & 0x3ffffff)
  t342 = (v3646 - v3626)
  t343 = (v3700 + zext<?>(v3736))
  t344 = extract<63:56>(v3312)
  t345 = extract<55:48>(v3312)
  t346 = extract<47:40>(v3312)
  t347 = extract<39:32>(v3312)
  t348 = extract<31:24>(v3312)
  t349 = extract<23:16>(v3312)
  t350 = extract<15:8>(v3312)
  t351 = (v3744 & 0x3ffffff)
  t352 = extract<31:24>(v3726)
  t353 = extract<23:16>(v3726)
  t354 = extract<15:8>(v3726)
  t355 = -(v3726)
  t356 = (extract<31:0>(v3835) & extract<31:0>(v3698))
  t357 = (v3837 | extract<31:0>(v3819))
  t358 = extract<63:56>(v3790)
  t359 = extract<55:48>(v3790)
  t360 = extract<47:40>(v3790)
  t361 = extract<39:32>(v3790)
  t362 = extract<31:24>(v3790)
  t363 = extract<23:16>(v3790)
  t364 = extract<15:8>(v3790)
  t365 = (extract<31:0>(v3790) + v3845)
  t366 = (v3782 - v3726)
  t367 = ((extract<15:0>(v3845) + extract<15:0>(v3853)) + zext<?>(v3877))
  t368 = zext<?>(v3893)
  t369 = extract<31:0>((0x10 + v4096))
  t370 = (v4112 & 0x3ffffff)
  t371 = (v4119 - 0x10)
  t372 = (extract<31:0>(v3267) + extract<31:0>(v4142))
  t373 = (v4144 & 0x3ffffff)
  t374 = (extract<31:0>(v4183) & extract<31:0>(v4142))
  t375 = (v4185 + extract<31:0>(v3325))
  t376 = extract<31:0>(v4227)
  t377 = (v4229 + 0x10)
  t378 = (v4232 & 0x3ffffff)
  t379 = (v4255 - v3626)
  t380 = (v3700 + zext<?>(v4265))
  t381 = (v4271 & 0x3ffffff)
  t382 = (v4296 - v3726)
  t383 = ((extract<15:0>(v3845) + extract<15:0>(v3790)) + zext<?>(v4306))
  t384 = zext<?>(v4324)
  t385 = extract<63:56>(v4789)
  t386 = extract<55:48>(v4789)
  t387 = extract<47:40>(v4789)
  t388 = extract<39:32>(v4789)
  t389 = extract<31:24>(v4789)
  t390 = extract<23:16>(v4789)
  t391 = extract<15:8>(v4789)
  t392 = extract<31:0>(v7010)
  t393 = extract<31:0>(v7082)
  t394 = (v7204 - v7211)
  t395 = extract<31:0>(v7228)
  t396 = ((v7226 == 1) ? 0x1 : 0x0)
  t397 = extract<31:0>(v7257)
  t398 = (v7296 - v7303)
  t399 = ((v7311 == 1) ? 0x1 : 0x0)
  t400 = extract<31:0>(v7336)
  t401 = (v7391 - v7398)
  t402 = extract<31:0>(v7415)
  t403 = ((v7413 == 1) ? 0x1 : 0x0)
  t404 = extract<31:0>(v7444)
  t405 = extract<63:56>(v7485)
  t406 = extract<55:48>(v7485)
  t407 = extract<47:40>(v7485)
  t408 = extract<39:32>(v7485)
  t409 = extract<31:24>(v7485)
  t410 = extract<23:16>(v7485)
  t411 = extract<15:8>(v7485)
  t412 = extract<63:56>(v10090)
  t413 = extract<55:48>(v10090)
  t414 = extract<47:40>(v10090)
  t415 = extract<39:32>(v10090)
  t416 = extract<31:24>(v10090)
  t417 = extract<23:16>(v10090)
  t418 = extract<15:8>(v10090)
  t419 = extract<63:56>(v10098)
  t420 = extract<55:48>(v10098)
  t421 = extract<47:40>(v10098)
  t422 = extract<39:32>(v10098)
  t423 = extract<31:24>(v10098)
  t424 = extract<23:16>(v10098)
  t425 = extract<15:8>(v10098)
  t426 = extract<63:56>(v10130)
  t427 = extract<55:48>(v10130)
  t428 = extract<47:40>(v10130)
  t429 = extract<39:32>(v10130)
  t430 = extract<31:24>(v10130)
  t431 = extract<23:16>(v10130)
  t432 = extract<15:8>(v10130)
  t433 = extract<63:56>(v10128)
  t434 = extract<55:48>(v10128)
  t435 = extract<47:40>(v10128)
  t436 = extract<39:32>(v10128)
  t437 = extract<31:24>(v10128)
  t438 = extract<23:16>(v10128)
  t439 = extract<15:8>(v10128)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1411200dc: mov rax, qword ptr [r12]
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

    // 0x140af0bee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2944;

    // 0x140af0bf5: mov rsi, rcx
    rsi = v3589;

    // 0x140af0c02: sub rax, rdx
    rax = t60;

    // 0x140af0c05: sub rax, r13
    rax = v3970;

    // 0x140af0c12: add rcx, rax
    rcx = t61;

    // 0x140af0c15: lea rax, [rdx + r13]
    rax = v3913;

    // 0x140af0c19: sub r9, r13
    r9 = v3922;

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
    r9 = t62;

    // 0x140af0c73: mov r13, r8
    r13 = v3932;

    // 0x140af0c76: lea eax, [rcx + 0x10]
    rax = t63;

    // 0x140af0c79: mov r8, rcx
    r8 = v4096;

    // 0x140af0c81: and eax, edi
    rax = t64;

    // 0x140af0c88: setb cl
    rcx = t65;

    // 0x140af0c8b: add r11d, ecx
    r11 = t66;

    // 0x140af0c8e: mov rdx, r11
    rdx = v4145;

    // 0x140af0c91: shl rdx, 0x1a
    rdx = t67;

    // 0x140af0c95: or rax, rdx
    rax = t68;

    // 0x140af0ca1: sete dl
    rdx = t69;

    // 0x140af0ca4: and edx, ecx
    rdx = t70;

    // 0x140af0ca6: add edx, dword ptr [rbp - 0x68]
    rdx = t71;

    // 0x140af0ca9: shl rdx, 0x34
    rdx = t72;

    // 0x140af0cb7: and rax, rcx
    rax = t73;

    // 0x140af0cba: or rax, rdx
    rax = t74;

    // 0x140af0cbd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3252;

    // 0x140af0cc1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3185;

    // 0x140af0cc5: lea r11d, [rcx + rdx]
    r11 = t75;

    // 0x140af0cc9: add r11d, 0x10
    r11 = t76;

    // 0x140af0ccd: mov rcx, rsi
    rcx = v4092;

    // 0x140af0cd0: sub rcx, rax
    rcx = t77;

    // 0x140af0cd7: and r11d, edi
    r11 = t78;

    // 0x140af0cdd: adc r10d, r15d
    r10 = t79;

    // 0x140af0ce0: mov edx, r10d
    rdx = t79;

    // 0x140af0ce3: shl r10, 0x1a
    r10 = t80;

    // 0x140af0ce7: or r11, r10
    r11 = t81;

    // 0x140af0cea: and edx, edi
    rdx = t82;

    // 0x140af0cf7: adc bx, word ptr [rbp - 0x98]
    rbx = t83;

    // 0x140af0d03: movzx eax, bx
    rax = t84;

    // 0x140af0d06: shl rax, 0x34
    rax = t85;

    // 0x140af0d14: and r11, rcx
    r11 = t86;

    // 0x140af0d17: or r11, rax
    r11 = t87;

    // 0x140af0d1a: mov rax, rsi
    rax = v4092;

    // 0x140af0d1d: sub rax, r11
    rax = t88;

    // 0x140af0d2a: mov rax, qword ptr [rbp - 0x48]
    rax = v3709;

    // 0x140af0d2e: shl rax, 0x1a
    rax = t89;

    // 0x140af0d32: or r14, rax
    r14 = t90;

    // 0x140af0d35: shl r12, 0x34
    r12 = t91;

    // 0x140af0d39: and r14, rcx
    r14 = t92;

    // 0x140af0d3c: or r14, r12
    r14 = t93;

    // 0x140af0d3f: mov rax, rsi
    rax = v4092;

    // 0x140af0d42: mov r11, rsi
    r11 = v4092;

    // 0x140af0d45: sub rax, r14
    rax = t94;

    // 0x140af0d5b: mov r9, qword ptr [rbp - 0x38]
    r9 = v2944;

    // 0x140af0d62: mov r15, qword ptr [rbp - 0x10]
    r15 = v3520;

    // 0x140af0d66: mov rcx, r15
    rcx = v4467;

    // 0x140af0d7d: mov r8, r13
    r8 = v4110;

    // 0x140af0d80: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3589;

    // 0x140af0d8a: add rax, rdx
    rax = v4497;

    // 0x140af0dec: mov rdx, r15
    rdx = v4467;

    // 0x140af0dff: mov rdx, rcx
    rdx = v4628;

    // 0x140af0e16: sub rsi, rdx
    rsi = v4651;

    // 0x140af0e26: sub rcx, rdx
    rcx = v4628;

    // 0x140af0e2c: add rax, rdx
    rax = v4685;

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
    rcx = t95;

    // 0x140af0e70: add rdx, rcx
    rdx = t96;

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

    // 0x140af0ebf: add rax, rdx
    rax = v4857;

    // 0x140af0ef8: mov rdi, rsi
    rdi = v4819;

    // 0x140af0efb: add rax, rcx
    rax = v4919;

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

    // 0x140af1012: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3060;

    // 0x140af1016: sub rsi, rdx
    rsi = v5221;

    // 0x140af1019: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3031;

    // 0x140af1020: sub rcx, rdx
    rcx = v5233;

    // 0x140af1026: add rax, rdx
    rax = v5249;

    // 0x140af1029: mov rdx, rsi
    rdx = v5223;

    // 0x140af1030: sub rcx, rdx
    rcx = v5241;

    // 0x140af1033: add rax, rdx
    rax = v5257;

    // 0x140af103a: add rax, rcx
    rax = v5279;

    // 0x140af1079: add rax, rcx
    rax = v5305;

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

    // 0x140af10fb: mov r14, r8
    r14 = v4493;

    // 0x140af1101: add rcx, rsi
    rcx = v5495;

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

    // 0x140af12c1: xor rdi, r10
    rdi = v5988;

    // 0x140af12ce: mov rbx, r15
    rbx = v5301;

    // 0x140af12d1: xor rbx, r11
    rbx = v6047;

    // 0x140af12d8: mov rsi, rbx
    rsi = v6058;

    // 0x140af12df: mov r10, rbx
    r10 = v6058;

    // 0x140af12f0: xor r10, rbx
    r10 = v6058;

    // 0x140af12fe: mov r12, r14
    r12 = v5493;

    // 0x140af1312: sub r9, r8
    r9 = v6132;

    // 0x140af1339: mov r11, r15
    r11 = v5301;

    // 0x140af133c: xor r11, rdi
    r11 = v6169;

    // 0x140af1343: mov rsi, r11
    rsi = v6180;

    // 0x140af134a: mov rbx, r11
    rbx = v6180;

    // 0x140af1357: xor rbx, r11
    rbx = v6180;

    // 0x140af1385: mov r11, r15
    r11 = v5301;

    // 0x140af1388: xor r11, rbx
    r11 = v6261;

    // 0x140af138f: mov rdi, r11
    rdi = v6272;

    // 0x140af1396: mov r14, r11
    r14 = v6272;

    // 0x140af13a3: xor r14, r11
    r14 = v6272;

    // 0x140af13d7: mov r11, r15
    r11 = v5301;

    // 0x140af13da: xor r11, rsi
    r11 = v6365;

    // 0x140af13e1: mov rdi, r11
    rdi = v6376;

    // 0x140af13e8: mov r14, r11
    r14 = v6376;

    // 0x140af13f5: xor r14, r11
    r14 = v6376;

    // 0x140af1406: add r9, r8
    r9 = v6106;

    // 0x140af1409: mov rcx, r14
    rcx = v6420;

    // 0x140af140c: sub rcx, r9
    rcx = v6446;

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

    // 0x140af145a: xor r8, rsi
    r8 = v6511;

    // 0x140af1467: mov r11, r15
    r11 = v5301;

    // 0x140af146a: xor r11, r10
    r11 = v6553;

    // 0x140af1471: mov rdx, r11
    rdx = v6564;

    // 0x140af1478: mov rsi, r11
    rsi = v6564;

    // 0x140af1489: xor rsi, r11
    rsi = v6564;

    // 0x140af1490: mov r14, qword ptr [rbp - 0x80]
    r14 = v3493;

    // 0x140af14a4: sub rdx, rax
    rdx = v6623;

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

    // 0x140af14fa: xor r11, r9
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

    // 0x140af15a5: sub r8, r12
    r8 = v6960;

    // 0x140af15a8: sub r8, r10
    r8 = v6962;

    // 0x140af15ab: mov r9, r10
    r9 = v6663;

    // 0x140af15bf: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3131;

    // 0x140af15c6: mov r11, rdi
    r11 = v6993;

    // 0x140af15c9: xor r11, r10
    r11 = t97;

    // 0x140af15cc: imul r11, r10
    r11 = t98;

    // 0x140af15d0: mov rdx, r11
    rdx = v7004;

    // 0x140af15d3: shr rdx, 0x3c
    rdx = t99;

    // 0x140af15de: mov r12, r11
    r12 = v7004;

    // 0x140af15e3: shr r12, cl
    r12 = t100;

    // 0x140af15e6: mov ecx, edx
    rcx = t101;

    // 0x140af15e8: shr r12, cl
    r12 = t102;

    // 0x140af1602: mov r14, rdi
    r14 = v6993;

    // 0x140af1605: xor r14, r8
    r14 = t103;

    // 0x140af1608: imul r14, r8
    r14 = t104;

    // 0x140af160c: mov rdx, r14
    rdx = v7076;

    // 0x140af160f: shr rdx, 0x3c
    rdx = t105;

    // 0x140af1613: mov r15, r14
    r15 = v7076;

    // 0x140af1618: shr r15, cl
    r15 = t106;

    // 0x140af161b: mov ecx, edx
    rcx = t107;

    // 0x140af161d: shr r15, cl
    r15 = t108;

    // 0x140af1620: xor r12, r11
    r12 = t109;

    // 0x140af1623: imul r12, r10
    r12 = t110;

    // 0x140af1627: xor r15, r14
    r15 = t111;

    // 0x140af162a: imul r15, r8
    r15 = t112;

    // 0x140af163f: mov r13, qword ptr [rbp - 0x78]
    r13 = v3463;

    // 0x140af164a: add r10, qword ptr [rbp - 0x10]
    r10 = v6498;

    // 0x140af1658: sub r8, r10
    r8 = v7177;

    // 0x140af1666: xor r15, r12
    r15 = t113;

    // 0x140af1678: sete dl
    rdx = t114;

    // 0x140af167b: mov r14d, edx
    r14 = t115;

    // 0x140af168e: mov r11, rdi
    r11 = v6993;

    // 0x140af1691: xor r11, r9
    r11 = t116;

    // 0x140af1694: imul r11, r9
    r11 = t117;

    // 0x140af1698: mov rdx, r11
    rdx = v7251;

    // 0x140af169b: shr rdx, 0x3c
    rdx = t118;

    // 0x140af169f: mov rbx, r11
    rbx = v7251;

    // 0x140af16a4: shr rbx, cl
    rbx = t119;

    // 0x140af16a7: mov ecx, edx
    rcx = t120;

    // 0x140af16a9: shr rbx, cl
    rbx = t121;

    // 0x140af16ac: xor rbx, r11
    rbx = t122;

    // 0x140af16af: imul rbx, r9
    rbx = t123;

    // 0x140af16b3: xor rbx, r12
    rbx = t124;

    // 0x140af16c3: sete r15b
    r15 = t125;

    // 0x140af16d5: mov r11, rdi
    r11 = v6993;

    // 0x140af16d8: xor r11, r9
    r11 = t126;

    // 0x140af16db: imul r11, r9
    r11 = t127;

    // 0x140af16df: mov rdx, r11
    rdx = v7330;

    // 0x140af16e2: shr rdx, 0x3c
    rdx = t128;

    // 0x140af16e6: mov rbx, r11
    rbx = v7330;

    // 0x140af16eb: shr rbx, cl
    rbx = t129;

    // 0x140af16ee: mov ecx, edx
    rcx = t130;

    // 0x140af16f0: shr rbx, cl
    rbx = t131;

    // 0x140af16f3: xor rbx, r11
    rbx = t132;

    // 0x140af16f6: imul rbx, r9
    rbx = t133;

    // 0x140af16fa: mov r9d, r14d
    r9 = t115;

    // 0x140af16fd: and r9b, r15b
    r9 = t134;

    // 0x140af1700: and r9b, r13b
    r9 = t135;

    // 0x140af1703: xor rbx, r12
    rbx = t136;

    // 0x140af1715: sete dl
    rdx = t137;

    // 0x140af1718: mov r14d, edx
    r14 = t138;

    // 0x140af172b: mov rcx, rdi
    rcx = v6993;

    // 0x140af172e: xor rcx, r11
    rcx = t139;

    // 0x140af1731: imul rcx, r11
    rcx = t140;

    // 0x140af1735: mov rdx, rcx
    rdx = v7438;

    // 0x140af1738: shr rdx, 0x3c
    rdx = t141;

    // 0x140af173c: mov rdi, rcx
    rdi = v7438;

    // 0x140af173f: mov rbx, rcx
    rbx = v7438;

    // 0x140af1744: shr rdi, cl
    rdi = t142;

    // 0x140af1747: mov ecx, edx
    rcx = t143;

    // 0x140af1749: shr rdi, cl
    rdi = t144;

    // 0x140af174c: xor rdi, rbx
    rdi = t145;

    // 0x140af174f: imul rdi, r11
    rdi = t146;

    // 0x140af1753: xor rdi, r12
    rdi = t147;

    // 0x140af175d: mov rax, rdi
    rax = v7485;

    // 0x140af1760: sub rax, qword ptr [rbp - 0x10]
    rax = v7503;

    // 0x140af1764: sub rax, qword ptr [rbp - 0x88]
    rax = v7505;

    // 0x140af176b: sub rax, rsi
    rax = v7513;

    // 0x140af176e: sub rax, r8
    rax = v7521;

    // 0x140af177b: add rdx, rax
    rdx = t148;

    // 0x140af177e: add r10, qword ptr [rbp - 0xe8]
    r10 = v2792;

    // 0x140af1785: add r10, r8
    r10 = v7547;

    // 0x140af1797: mov rax, qword ptr [rbp - 0x38]
    rax = v2944;

    // 0x140af17a3: mov r11, qword ptr [rbp - 0x68]
    r11 = v4875;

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
    rax = v7668;

    // 0x140af17e7: mov r14, rax
    r14 = v7670;

    // 0x140af17ea: mov r13, rax
    r13 = v7670;

    // 0x140af180c: mov r12, rax
    r12 = v7697;

    // 0x140af180f: mov rsi, rdx
    rsi = v7698;

    // 0x140af1812: add r11, r14
    r11 = v7682;

    // 0x140af1815: add r12, rdi
    r12 = v7654;

    // 0x140af1843: mov rcx, r12
    rcx = v7714;

    // 0x140af184a: mov r8, r12
    r8 = v7714;

    // 0x140af188c: mov rax, r12
    rax = v7714;

    // 0x140af1901: sub rcx, r11
    rcx = v8084;

    // 0x140af1907: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6114;

    // 0x140af190f: add r14, rcx
    r14 = v8124;

    // 0x140af1912: sub r13, r14
    r13 = v7680;

    // 0x140af1915: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3118;

    // 0x140af1919: sub rdx, r11
    rdx = v8144;

    // 0x140af1920: sub rdx, rcx
    rdx = v8146;

    // 0x140af1923: mov r8, qword ptr [rbp - 0x50]
    r8 = v6468;

    // 0x140af1927: mov rcx, r8
    rcx = v8164;

    // 0x140af192e: add rax, rcx
    rax = v8168;

    // 0x140af1931: sub rdx, rcx
    rdx = v8156;

    // 0x140af1934: sub r13, rcx
    r13 = v8136;

    // 0x140af1937: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6646;

    // 0x140af193f: add rax, rdx
    rax = v8198;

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

    // 0x140af19c8: add rsi, r10
    rsi = v8353;

    // 0x140af19cb: mov r8, rdi
    r8 = v8302;

    // 0x140af19ce: sub r8, r11
    r8 = v8365;

    // 0x140af19d1: sub r8, rdx
    r8 = v8367;

    // 0x140af19d4: sub r8, r10
    r8 = v8375;

    // 0x140af19d7: add r10, rdx
    r10 = v8328;

    // 0x140af19da: mov rdx, r9
    rdx = v8324;

    // 0x140af19dd: sub rdx, r10
    rdx = v8399;

    // 0x140af19e4: add rsi, r8
    rsi = v8409;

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

    // 0x140af1a22: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3589;

    // 0x140af1a32: add r8, rsi
    r8 = v8505;

    // 0x140af1a35: add rdx, r11
    rdx = v8312;

    // 0x140af1a38: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4875;

    // 0x140af1a48: mov r10, rbx
    r10 = v8531;

    // 0x140af1a64: mov rcx, rbx
    rcx = v8531;

    // 0x140af1a8c: mov r14, qword ptr [rbp - 0x110]
    r14 = v5432;

    // 0x140af1a93: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5610;

    // 0x140af1abe: or rcx, r14
    rcx = v8672;

    // 0x140af1aee: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7615;

    // 0x140af1b01: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x140af1b0c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8272;

    // 0x140af1b18: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8433;

    // 0x140af1b5f: or rcx, r10
    rcx = v8898;

    // 0x140af1b6c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2944;

    // 0x140af1b73: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3170;

    // 0x140af1b8a: mov r15, qword ptr [rbp - 0x18]
    r15 = v5957;

    // 0x140af1b8e: mov r10, r15
    r10 = v8943;

    // 0x140af1ba2: lea r9, [rbx + r10]
    r9 = v8916;

    // 0x140af1bba: or rax, r15
    rax = v8943;

    // 0x140af1bbd: mov r13, qword ptr [rbp - 0x150]
    r13 = v3157;

    // 0x140af1bc4: sub r13, rcx
    r13 = v8991;

    // 0x140af1bcb: mov r14, rdi
    r14 = v8302;

    // 0x140af1bce: sub r14, rcx
    r14 = v9005;

    // 0x140af1bd5: sub r14, rax
    r14 = v9007;

    // 0x140af1bd8: sub r13, rax
    r13 = v8993;

    // 0x140af1bdb: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6646;

    // 0x140af1be3: add r15, r14
    r15 = v9035;

    // 0x140af1be6: sub r13, r14
    r13 = v9025;

    // 0x140af1be9: mov r14, qword ptr [rbp - 0xf0]
    r14 = v8246;

    // 0x140af1bf4: add r13, r15
    r13 = v9039;

    // 0x140af1bff: mov rax, qword ptr [rbp - 0x128]
    rax = v4746;

    // 0x140af1c09: sub rax, r10
    rax = v9082;

    // 0x140af1c0c: sub rax, r8
    rax = v9090;

    // 0x140af1c0f: mov rbx, rax
    rbx = v9098;

    // 0x140af1c1f: sub rdx, r10
    rdx = v8935;

    // 0x140af1c22: sub rdx, r8
    rdx = v9118;

    // 0x140af1c25: add r8, r9
    r8 = v8960;

    // 0x140af1c2c: sub rdx, rax
    rdx = v9126;

    // 0x140af1c2f: add r8, rax
    r8 = v9134;

    // 0x140af1c43: mov r13, r14
    r13 = v9055;

    // 0x140af1c46: add rax, rdx
    rax = v9164;

    // 0x140af1c51: mov r8, qword ptr [rbp - 0x158]
    r8 = v3200;

    // 0x140af1c69: mov r9, qword ptr [rbp - 0x160]
    r9 = v3187;

    // 0x140af1c89: mov r8, rsi
    r8 = v8914;

    // 0x140af1c90: mov rax, qword ptr [rbp - 0x80]
    rax = v3493;

    // 0x140af1c9b: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2963;

    // 0x140af1cb3: mov rax, qword ptr [rbp - 0x78]
    rax = v3463;

    // 0x140af1cbd: mov ebx, dword ptr [rbp - 0xb4]
    rbx = t149;

    // 0x140af1cc3: and bl, byte ptr [rbp - 1]
    rbx = t150;

    // 0x140af1cc6: and bl, al
    rbx = t151;

    // 0x140af1ccb: mov ebx, dword ptr [rbp - 0xb8]
    rbx = t152;

    // 0x140af1ce2: mov r15, qword ptr [rbp - 0x18]
    r15 = v5957;

    // 0x140af1cf3: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6248;

    // 0x140af1d02: mov rax, rbx
    rax = v9399;

    // 0x140af1d08: add rdx, r9
    rdx = v9406;

    // 0x140af1d0b: add rax, qword ptr [rbp - 0x98]
    rax = v4542;

    // 0x140af1d29: mov rax, qword ptr [rbp - 0x168]
    rax = v3213;

    // 0x140af1d30: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4939;

    // 0x140af1d37: sub rax, rsi
    rax = v9463;

    // 0x140af1d3a: mov rdx, rax
    rdx = v9467;

    // 0x140af1d3d: mov r9, rax
    r9 = v9467;

    // 0x140af1d48: mov r10, qword ptr [rbp - 0x48]
    r10 = v5301;

    // 0x140af1d4c: sub r10, rax
    r10 = v9485;

    // 0x140af1d4f: mov r14, qword ptr [rbp - 0x58]
    r14 = v6114;

    // 0x140af1d57: sub r9, rdx
    r9 = v9477;

    // 0x140af1d5a: sub r9, r10
    r9 = v9501;

    // 0x140af1d5d: sub rdi, rsi
    rdi = v8302;

    // 0x140af1d60: sub rdi, rdx
    rdi = v9517;

    // 0x140af1d63: add rax, r10
    rax = v9497;

    // 0x140af1d66: sub rdi, r10
    rdi = v9525;

    // 0x140af1d69: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6468;

    // 0x140af1d6d: mov rdx, rsi
    rdx = v9549;

    // 0x140af1d70: mov r8, r9
    r8 = v9509;

    // 0x140af1d77: add rax, rdx
    rax = v9555;

    // 0x140af1d7a: sub rdi, rdx
    rdi = v9541;

    // 0x140af1d7d: sub r8, rdx
    r8 = v9553;

    // 0x140af1d80: mov r10, qword ptr [rbp - 0x30]
    r10 = v6646;

    // 0x140af1d88: add rax, rdi
    rax = v9585;

    // 0x140af1d8b: sub r8, rdi
    r8 = v9575;

    // 0x140af1d92: add r8, rax
    r8 = v9589;

    // 0x140af1d9f: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3239;

    // 0x140af1da6: sub rdx, rcx
    rdx = v9621;

    // 0x140af1dae: mov rax, qword ptr [rbp - 0x178]
    rax = v3226;

    // 0x140af1db5: sbb rax, rdi
    rax = v9633;

    // 0x140af1dbc: mov r9, rax
    r9 = v9643;

    // 0x140af1dbf: mov rax, rbx
    rax = v9399;

    // 0x140af1dc5: add rdx, r9
    rdx = v9647;

    // 0x140af1dc8: add rax, rcx
    rax = v9619;

    // 0x140af1de6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5839;

    // 0x140af1ded: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6420;

    // 0x140af1e08: add rax, rcx
    rax = v9713;

    // 0x140af1e0b: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v6942;

    // 0x140af1e22: mov r9, qword ptr [rbp - 0x40]
    r9 = v7134;

    // 0x140af1e2a: lea rdx, [rax + rcx]
    rdx = v9739;

    // 0x140af1e40: mov r8, qword ptr [rbp - 0x90]
    r8 = v7485;

    // 0x140af1e47: sub r8, rax
    r8 = t153;

    // 0x140af1e4a: sub r8, rcx
    r8 = v9791;

    // 0x140af1e4d: sub r8, rdi
    r8 = v9799;

    // 0x140af1e5a: add rax, r8
    rax = t154;

    // 0x140af1e69: add rdx, rdi
    rdx = v9829;

    // 0x140af1e79: add rcx, rax
    rcx = v9847;

    // 0x140af1ea0: add rax, rcx
    rax = v9884;

    // 0x140af1ea7: sub rcx, rax
    rcx = v9880;

    // 0x140af1eb4: add rdx, rcx
    rdx = v9906;

    // 0x140af1ebb: sub rcx, rdx
    rcx = v9898;

    // 0x140af1ec8: add rdi, rcx
    rdi = v9928;

    // 0x140af1ecf: sub rcx, rdi
    rcx = v9920;

    // 0x140af1edc: add r8, rcx
    r8 = v9950;

    // 0x140af1ee3: sub rcx, r8
    rcx = v9942;

    // 0x140af1ef0: add r9, rcx
    r9 = v9972;

    // 0x140af1ef8: add r11, qword ptr [rbp - 0xe0]
    r11 = v3144;

    // 0x140af1eff: add r11, rax
    r11 = v9986;

    // 0x140af1f02: add r11, rdx
    r11 = v9994;

    // 0x140af1f05: add r11, rdi
    r11 = v10002;

    // 0x140af1f08: add r11, r8
    r11 = v10010;

    // 0x140af1f0b: add r11, r9
    r11 = v10018;

    // 0x140af1f26: pop rbp
    rbp = v2057;

    // 0x14040cb4f: mov rsp, r12
    rsp = v8772;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8785;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8798;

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
    r9 = v9061;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9178;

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
    rdx = v9609;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10084;

    // 0x14014ff7b: mov rax, rcx
    rax = v10078;

    // 0x14014ff88: mov r10, rsi
    r10 = v10212;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10220;

    // 0x14014ff96: mov rcx, r10
    rcx = v10220;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10134;

    // 0x14014ffa3: xor rbx, r10
    rbx = v10242;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v10258;

    // 0x14014ffb1: or rax, r9
    rax = v10108;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v10307;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v10309;

    // 0x140150003: sub r9, rdx
    r9 = v10329;

    // 0x140150006: mov rdx, rax
    rdx = v10276;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x1403daf39: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1411200ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1411200fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140af087a: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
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
    *(bytes<0>*)<sym> = t239;

    // 0x140af08a7: and edx, ebx
    *(bytes<0>*)<sym> = t240;

    // 0x140af08a9: lea eax, [rcx + 0x6c]
    *(bytes<0>*)<sym> = t241;

    // 0x140af08ac: and eax, ebx
    *(bytes<0>*)<sym> = t242;

    // 0x140af08b5: mov edi, esi
    *(bytes<0>*)<sym> = t243;

    // 0x140af08b7: and edi, ebx
    *(bytes<0>*)<sym> = t244;

    // 0x140af08b9: cmp eax, edx
    *(bytes<0>*)<sym> = t245;

    // 0x140af08bb: adc esi, 0
    *(bytes<0>*)<sym> = t246;

    // 0x140af08c0: and edx, ebx
    *(bytes<0>*)<sym> = t247;

    // 0x140af08cd: cmp edx, edi
    *(bytes<0>*)<sym> = t248;

    // 0x140af08d3: movzx ecx, cx
    *(bytes<0>*)<sym> = t249;
    *(bytes<0>*)<sym> = t250;

    // 0x140af08fe: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc44f7703be500bb4;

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
    *(uint8_t*)0x7fff001fedd7 = t251;
    *(uint8_t*)0x7fff001fedd6 = t252;
    *(uint8_t*)0x7fff001fedd5 = t253;
    *(uint8_t*)0x7fff001fedd4 = t254;
    *(uint8_t*)0x7fff001fedd3 = t255;
    *(uint8_t*)0x7fff001fedd2 = t256;
    *(uint8_t*)0x7fff001fedd1 = t257;
    *(uint64_t*)0x7fff001fedd0 = v3060;

    // 0x140af0966: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t258;
    *(uint8_t*)0x7fff001fed8e = t259;
    *(uint8_t*)0x7fff001fed8d = t260;
    *(uint8_t*)0x7fff001fed8c = t261;
    *(uint8_t*)0x7fff001fed8b = t262;
    *(uint8_t*)0x7fff001fed8a = t263;
    *(uint8_t*)0x7fff001fed89 = t264;
    *(uint64_t*)0x7fff001fed88 = v3079;

    // 0x140af0972: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t265;
    *(uint8_t*)0x7fff001fed86 = t266;
    *(uint8_t*)0x7fff001fed85 = t267;
    *(uint8_t*)0x7fff001fed84 = t268;
    *(uint8_t*)0x7fff001fed83 = t269;
    *(uint8_t*)0x7fff001fed82 = t270;
    *(uint8_t*)0x7fff001fed81 = t271;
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
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = v3118;

    // 0x140af0996: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t279;
    *(uint8_t*)0x7fff001feda6 = t280;
    *(uint8_t*)0x7fff001feda5 = t281;
    *(uint8_t*)0x7fff001feda4 = t282;
    *(uint8_t*)0x7fff001feda3 = t283;
    *(uint8_t*)0x7fff001feda2 = t284;
    *(uint8_t*)0x7fff001feda1 = t285;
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
    *(uint8_t*)0x7fff001fece7 = t286;
    *(uint8_t*)0x7fff001fece6 = t287;
    *(uint8_t*)0x7fff001fece5 = t288;
    *(uint8_t*)0x7fff001fece4 = t289;
    *(uint8_t*)0x7fff001fece3 = t290;
    *(uint8_t*)0x7fff001fece2 = t291;
    *(uint8_t*)0x7fff001fece1 = t292;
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
    *(uint8_t*)0x7fff001feccf = t293;
    *(uint8_t*)0x7fff001fecce = t294;
    *(uint8_t*)0x7fff001feccd = t295;
    *(uint8_t*)0x7fff001feccc = t296;
    *(uint8_t*)0x7fff001feccb = t297;
    *(uint8_t*)0x7fff001fecca = t298;
    *(uint8_t*)0x7fff001fecc9 = t299;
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
    *(bytes<0>*)<sym> = t300;

    // 0x140af0a28: and eax, ebx
    *(bytes<0>*)<sym> = t301;

    // 0x140af0a33: cmp eax, 0x20
    *(bytes<0>*)<sym> = t302;

    // 0x140af0a39: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t303;

    // 0x140af0a4d: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t304;
    *(uint8_t*)0x7fff001fedc6 = t305;
    *(uint8_t*)0x7fff001fedc5 = t306;
    *(uint8_t*)0x7fff001fedc4 = t307;
    *(uint8_t*)0x7fff001fedc3 = t308;
    *(uint8_t*)0x7fff001fedc2 = t309;
    *(uint8_t*)0x7fff001fedc1 = t310;
    *(uint64_t*)0x7fff001fedc0 = v3183;

    // 0x140af0a58: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
    *(uint64_t*)0x7fff001fedc8 = v3325;

    // 0x140af0a5e: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t318;

    // 0x140af0a68: and esi, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x140af0a6a: add esi, r9d
    *(bytes<0>*)<sym> = t320;

    // 0x140af0a85: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3413;

    // 0x140af0a93: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x2e;
    *(uint8_t*)0x7fff001fedfe = 0xe7;
    *(uint8_t*)0x7fff001fedfd = 0xf7;
    *(uint8_t*)0x7fff001fedfc = 0xd7;
    *(uint8_t*)0x7fff001fedfb = 0xa3;
    *(uint8_t*)0x7fff001fedfa = 0xc0;
    *(uint8_t*)0x7fff001fedf9 = 0x19;
    *(uint64_t*)0x7fff001fedf8 = v2944;

    // 0x140af0aa6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x593d4c56a3416400;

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
    *(bytes<0>*)<sym> = 0x70e4f1fb10cf3c14;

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
    *(bytes<0>*)<sym> = 0x70e4f1fb10cf3c13;

    // 0x140af0adc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3520;

    // 0x140af0af5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3564;

    // 0x140af0b09: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3252;

    // 0x140af0b16: lea r14d, [r12 + r10]
    *(bytes<0>*)<sym> = t321;

    // 0x140af0b1a: and r14d, eax
    *(bytes<0>*)<sym> = t322;

    // 0x140af0b1d: lea edx, [r10 + r12]
    *(bytes<0>*)<sym> = t321;

    // 0x140af0b21: add edx, 0x20
    *(bytes<0>*)<sym> = t323;

    // 0x140af0b24: and edx, eax
    *(bytes<0>*)<sym> = t324;

    // 0x140af0b29: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v3185;

    // 0x140af0b3a: cmp esi, r14d
    *(bytes<0>*)<sym> = t332;

    // 0x140af0b40: add r10d, eax
    *(bytes<0>*)<sym> = t333;

    // 0x140af0b47: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t334;
    *(uint8_t*)0x7fff001fedee = t335;
    *(uint8_t*)0x7fff001feded = t336;
    *(uint8_t*)0x7fff001fedec = t337;
    *(uint8_t*)0x7fff001fedeb = t338;
    *(uint8_t*)0x7fff001fedea = t339;
    *(uint8_t*)0x7fff001fede9 = t340;
    *(uint64_t*)0x7fff001fede8 = v3709;

    // 0x140af0b52: and edi, esi
    *(bytes<0>*)<sym> = t341;

    // 0x140af0b54: cmp edx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x140af0b5a: adc r8d, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x140af0b67: mov qword ptr [r9 + r13], rbx
    *(uint8_t*)0x7fff001feca7 = t344;
    *(uint8_t*)0x7fff001feca6 = t345;
    *(uint8_t*)0x7fff001feca5 = t346;
    *(uint8_t*)0x7fff001feca4 = t347;
    *(uint8_t*)0x7fff001feca3 = t348;
    *(uint8_t*)0x7fff001feca2 = t349;
    *(uint8_t*)0x7fff001feca1 = t350;
    *(uint64_t*)0x7fff001feca0 = v3312;

    // 0x140af0b75: and r9d, esi
    *(bytes<0>*)<sym> = t351;

    // 0x140af0b7f: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = t352;
    *(uint8_t*)0x7fff001fed92 = t353;
    *(uint8_t*)0x7fff001fed91 = t354;
    *(uint32_t*)0x7fff001fed90 = v3726;

    // 0x140af0b85: cmp r15d, edi
    *(bytes<0>*)<sym> = t355;

    // 0x140af0b8e: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = t341;

    // 0x140af0b98: and ebx, eax
    *(bytes<0>*)<sym> = t356;

    // 0x140af0b9a: or ebx, r13d
    *(bytes<0>*)<sym> = t357;

    // 0x140af0ba0: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = t358;
    *(uint8_t*)0x7fff001fed9e = t359;
    *(uint8_t*)0x7fff001fed9d = t360;
    *(uint8_t*)0x7fff001fed9c = t361;
    *(uint8_t*)0x7fff001fed9b = t362;
    *(uint8_t*)0x7fff001fed9a = t363;
    *(uint8_t*)0x7fff001fed99 = t364;
    *(uint64_t*)0x7fff001fed98 = v3790;

    // 0x140af0ba7: add r12d, ebx
    *(bytes<0>*)<sym> = t365;

    // 0x140af0baa: cmp r9d, edi
    *(bytes<0>*)<sym> = t366;

    // 0x140af0bb4: movzx r9d, r9w
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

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
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v4069;

    // 0x140af0c76: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t369;

    // 0x140af0c81: and eax, edi
    *(bytes<0>*)<sym> = t370;

    // 0x140af0c85: cmp eax, 0x10
    *(bytes<0>*)<sym> = t371;

    // 0x140af0c8b: add r11d, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x140af0c9a: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t373;

    // 0x140af0ca4: and edx, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x140af0ca6: add edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t375;

    // 0x140af0cc5: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t376;

    // 0x140af0cc9: add r11d, 0x10
    *(bytes<0>*)<sym> = t377;

    // 0x140af0cd7: and r11d, edi
    *(bytes<0>*)<sym> = t378;

    // 0x140af0cda: cmp r11d, r14d
    *(bytes<0>*)<sym> = t379;

    // 0x140af0cdd: adc r10d, r15d
    *(bytes<0>*)<sym> = t380;

    // 0x140af0cea: and edx, edi
    *(bytes<0>*)<sym> = t381;

    // 0x140af0cec: cmp edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t382;

    // 0x140af0d03: movzx eax, bx
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x140af0d24: movdqu xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x0;
    *(uint8_t*)0x1b = 0x0;
    *(uint8_t*)0x1a = 0x0;
    *(uint8_t*)0x19 = 0x0;
    *(uint8_t*)0x18 = 0x0;
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint128_t*)0x10 = 0x0;

    // 0x140af0d4c: movups xmmword ptr [rax + r14], xmm1
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint128_t*)0x0 = 0x0;

    // 0x140af0d9a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x50;
    *(uint8_t*)0x7fff001fecfe = 0x33;
    *(uint8_t*)0x7fff001fecfd = 0xb;
    *(uint8_t*)0x7fff001fecfc = 0x32;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0x52;
    *(uint8_t*)0x7fff001fecf9 = 0x37;
    *(uint64_t*)0x7fff001fecf8 = v4515;

    // 0x140af0db0: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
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
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x140af0e58: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x2e;
    *(uint8_t*)0x7fff001fed0e = 0x8d;
    *(uint8_t*)0x7fff001fed0d = 0x59;
    *(uint8_t*)0x7fff001fed0c = 0x4b;
    *(uint8_t*)0x7fff001fed0b = 0xab;
    *(uint8_t*)0x7fff001fed0a = 0x1e;
    *(uint8_t*)0x7fff001fed09 = 0xbd;
    *(uint64_t*)0x7fff001fed08 = v4746;

    // 0x140af0e84: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff077 = t385;
    *(uint8_t*)0x7fff001ff076 = t386;
    *(uint8_t*)0x7fff001ff075 = t387;
    *(uint8_t*)0x7fff001ff074 = t388;
    *(uint8_t*)0x7fff001ff073 = t389;
    *(uint8_t*)0x7fff001ff072 = t390;
    *(uint8_t*)0x7fff001ff071 = t391;
    *(uint64_t*)0x7fff001ff070 = v4789;

    // 0x140af0ed0: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4875;

    // 0x140af0f0c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4939;

    // 0x140af0f4e: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x9d3c43a;

    // 0x140af0fea: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001feca3 = 0x6;
    *(uint8_t*)0x7fff001feca2 = 0xc5;
    *(uint8_t*)0x7fff001feca1 = 0xc4;
    *(uint32_t*)0x7fff001feca0 = 0x6c5c411;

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
    *(uint8_t*)0x7fff001fed32 = 0x14;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5610;

    // 0x140af1224: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x29;
    *(uint8_t*)0x7fff001fed16 = 0x6f;
    *(uint8_t*)0x7fff001fed15 = 0x4f;
    *(uint8_t*)0x7fff001fed14 = 0xba;
    *(uint8_t*)0x7fff001fed13 = 0x3;
    *(uint8_t*)0x7fff001fed12 = 0x1c;
    *(uint8_t*)0x7fff001fed11 = 0x2e;
    *(uint64_t*)0x7fff001fed10 = v5839;

    // 0x140af1279: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x743a9a2b14592507;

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
    *(bytes<0>*)<sym> = 0xf5c720812ebc43fc;

    // 0x140af132c: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140af136d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe37b12fa31e632fb;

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
    *(bytes<0>*)<sym> = 0xd194d1c56433d5e2;

    // 0x140af13c7: mov dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140af13ff: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0xc;
    *(uint8_t*)0x7fff001fed1e = 0x56;
    *(uint8_t*)0x7fff001fed1d = 0x63;
    *(uint8_t*)0x7fff001fed1c = 0xa;
    *(uint8_t*)0x7fff001fed1b = 0x91;
    *(uint8_t*)0x7fff001fed1a = 0x89;
    *(uint8_t*)0x7fff001fed19 = 0x9a;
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
    *(bytes<0>*)<sym> = 0xac6755481151a5fa;

    // 0x140af14cf: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140af1510: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2e1e61c55e3c4d;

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
    *(bytes<0>*)<sym> = 0x558c13913e5434ce;

    // 0x140af1569: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140af159b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xb5;
    *(uint8_t*)0x7fff001fed3e = 0xa8;
    *(uint8_t*)0x7fff001fed3d = 0xb9;
    *(uint8_t*)0x7fff001fed3c = 0xf2;
    *(uint8_t*)0x7fff001fed3b = 0x65;
    *(uint8_t*)0x7fff001fed3a = 0x25;
    *(uint8_t*)0x7fff001fed39 = 0x22;
    *(uint64_t*)0x7fff001fed38 = v6942;

    // 0x140af15ae: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v6663;

    // 0x140af15e6: mov ecx, edx
    *(bytes<0>*)<sym> = t392;

    // 0x140af161b: mov ecx, edx
    *(bytes<0>*)<sym> = t393;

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
    *(bytes<0>*)<sym> = t394;

    // 0x140af167b: mov r14d, edx
    *(bytes<0>*)<sym> = t395;

    // 0x140af167e: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t396;
    *(uint32_t*)0x7fff001fed78 = t395;

    // 0x140af16a7: mov ecx, edx
    *(bytes<0>*)<sym> = t397;

    // 0x140af16c0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x140af16c7: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t399;
    *(uint8_t*)0x7fff001fee2f = t399;

    // 0x140af16ee: mov ecx, edx
    *(bytes<0>*)<sym> = t400;

    // 0x140af1712: cmp rbx, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x140af1718: mov r14d, edx
    *(bytes<0>*)<sym> = t402;

    // 0x140af171b: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t403;
    *(uint32_t*)0x7fff001fed7c = t402;

    // 0x140af1747: mov ecx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x140af1756: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t405;
    *(uint8_t*)0x7fff001feda6 = t406;
    *(uint8_t*)0x7fff001feda5 = t407;
    *(uint8_t*)0x7fff001feda4 = t408;
    *(uint8_t*)0x7fff001feda3 = t409;
    *(uint8_t*)0x7fff001feda2 = t410;
    *(uint8_t*)0x7fff001feda1 = t411;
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
    *(uint8_t*)0x7fff001fedaf = 0x1b;
    *(uint8_t*)0x7fff001fedae = 0x7a;
    *(uint8_t*)0x7fff001fedad = 0x2b;
    *(uint8_t*)0x7fff001fedac = 0x30;
    *(uint8_t*)0x7fff001fedab = 0xf4;
    *(uint8_t*)0x7fff001fedaa = 0xb8;
    *(uint8_t*)0x7fff001feda9 = 0x1c;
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
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8272;

    // 0x140af19f1: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8433;

    // 0x140af1a6c: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af1a7b: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x140af1a9a: mov qword ptr [r11 + r14], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8617;

    // 0x140af1ac4: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af1ad5: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140af1ae1: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x140af1afd: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xfc;
    *(uint8_t*)0x7fff001fedc6 = 0x1e;
    *(uint8_t*)0x7fff001fedc5 = 0x93;
    *(uint8_t*)0x7fff001fedc4 = 0x29;
    *(uint8_t*)0x7fff001fedc3 = 0x47;
    *(uint8_t*)0x7fff001fedc2 = 0x40;
    *(uint8_t*)0x7fff001fedc1 = 0x83;
    *(uint64_t*)0x7fff001fedc0 = v8759;

    // 0x140af1b08: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x1e;
    *(uint8_t*)0x7fff001fee45 = 0x93;
    *(uint8_t*)0x7fff001fee44 = 0x29;
    *(uint8_t*)0x7fff001fee43 = 0x47;
    *(uint8_t*)0x7fff001fee42 = 0x40;
    *(uint8_t*)0x7fff001fee41 = 0x83;
    *(uint64_t*)0x7fff001fee40 = v8759;

    // 0x140af1b13: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8785;

    // 0x140af1b1f: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8798;

    // 0x140af1b24: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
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

    // 0x140af1b3c: test r9d, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x140af1bf7: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v9061;

    // 0x140af1c49: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v9178;

    // 0x140af1cbd: mov ebx, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = t402;

    // 0x140af1ccb: mov ebx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t395;

    // 0x140af1d19: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9425;

    // 0x140af1d21: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v9433;

    // 0x140af1dce: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9609;

    // 0x140af1dd6: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v9664;

    // 0x140af1dde: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v9672;

    // 0x140af1e7c: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9855;

    // 0x14040cb52: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x14040cb57;

    // 0x14040cb5f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x14040cb63;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t412;
    *(uint8_t*)0x7fff001feff6 = t413;
    *(uint8_t*)0x7fff001feff5 = t414;
    *(uint8_t*)0x7fff001feff4 = t415;
    *(uint8_t*)0x7fff001feff3 = t416;
    *(uint8_t*)0x7fff001feff2 = t417;
    *(uint8_t*)0x7fff001feff1 = t418;
    *(uint64_t*)0x7fff001feff0 = v10090;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t419;
    *(uint8_t*)0x7fff001fefee = t420;
    *(uint8_t*)0x7fff001fefed = t421;
    *(uint8_t*)0x7fff001fefec = t422;
    *(uint8_t*)0x7fff001fefeb = t423;
    *(uint8_t*)0x7fff001fefea = t424;
    *(uint8_t*)0x7fff001fefe9 = t425;
    *(uint64_t*)0x7fff001fefe8 = v10098;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t426;
    *(uint8_t*)0x7fff001fefe6 = t427;
    *(uint8_t*)0x7fff001fefe5 = t428;
    *(uint8_t*)0x7fff001fefe4 = t429;
    *(uint8_t*)0x7fff001fefe3 = t430;
    *(uint8_t*)0x7fff001fefe2 = t431;
    *(uint8_t*)0x7fff001fefe1 = t432;
    *(uint64_t*)0x7fff001fefe0 = v10130;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t433;
    *(uint8_t*)0x7fff001fefde = t434;
    *(uint8_t*)0x7fff001fefdd = t435;
    *(uint8_t*)0x7fff001fefdc = t436;
    *(uint8_t*)0x7fff001fefdb = t437;
    *(uint8_t*)0x7fff001fefda = t438;
    *(uint8_t*)0x7fff001fefd9 = t439;
    *(uint64_t*)0x7fff001fefd8 = v10128;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
