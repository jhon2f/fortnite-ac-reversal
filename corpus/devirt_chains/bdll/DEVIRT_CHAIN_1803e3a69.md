# Devirtualized pseudocode — chain bdll_1803e3a69

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e3a69` |
| seed | `0xed6e907eb9318f98` |
| insns_emulated | `3641` |
| expected_insns | `911` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681b25` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 6440 |
| stmts after lifting | 2246 |
| constant-only writes before fold | 1300 |
| constant-only writes after fold  | 1300 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x2
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681b27
```

## CSE common sub-expressions

```
    t1 = (v2919 - v2881)
    t2 = (v2942 - v2798)
    t3 = (v2952 + v2944)
    t4 = (v2798 + v2921)
    t5 = (v2976 ^ v2974)
    t6 = (v2978 * v2974)
    t7 = (v2989 >> 0x3c)
    t8 = (v2998 >> 0x20)
    t9 = (v3000 >> (zext<64>(extract<7:0>(v2991)) & 0x3f))
   t10 = (v3007 ^ v2985)
   t11 = (v3022 * v2974)
   t12 = (v3035 ^ v3033)
   t13 = (v3037 * v3033)
   t14 = (v3048 >> 0x3c)
   t15 = (v3057 >> 0x20)
   t16 = (v3059 >> (zext<64>(extract<7:0>(v3050)) & 0x3f))
   t17 = (v3066 ^ v3044)
   t18 = (v3073 * v3033)
   t19 = (v3080 ^ v3029)
   t20 = (v3091 ^ v3084)
   t21 = (v3102 ^ v3100)
   t22 = (v3115 * v3100)
   t23 = (v3126 >> 0x3c)
   t24 = (v3135 >> 0x20)
   t25 = (v3137 >> (zext<64>(extract<7:0>(v3128)) & 0x3f))
   t26 = (v3144 ^ v3122)
   t27 = (v3151 * v3100)
   t28 = (v3158 ^ v3029)
   t29 = (v3180 ^ v3162)
   t30 = (v3182 | v3093)
   t31 = concat(0x0, ((v3233 == 1) ? 0x1 : 0x0))
   t32 = (v3239 ^ v3237)
   t33 = (v3241 * v3237)
   t34 = (v3252 >> 0x3c)
   t35 = (v3261 >> 0x20)
   t36 = (v3263 >> (zext<64>(extract<7:0>(v3254)) & 0x3f))
   t37 = (v3270 ^ v3248)
   t38 = (v3277 * v3237)
   t39 = (v3284 ^ v3029)
   t40 = concat(0x0, ((v3303 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v3309)
   t42 = (v3328 * v3310)
   t43 = (v3330 + v2234)
   t44 = (v2934 - v3469)
   t45 = (v3486 + v3478)
   t46 = (v3469 + v2881)
   t47 = (v3461 + v3213)
   t48 = (v3590 - v3392)
   t49 = (v3773 + v3764)
   t50 = (v3789 + v3781)
   t51 = (v3820 + v3771)
   t52 = (v3836 - v3824)
   t53 = (v3812 + v3838)
   t54 = (v4024 - v3824)
   t55 = zext<?>(v4057)
   t56 = zext<?>(v4060)
   t57 = zext<?>(v4068)
   t58 = zext<?>(v4071)
   t59 = (v4079 >> 0x1a)
   t60 = zext<?>(v4099)
   t61 = zext<?>(v4102)
   t62 = zext<?>(v4118)
   t63 = (v4119 << 0x1a)
   t64 = (v4072 | v4136)
   t65 = zext<?>(v4150)
   t66 = (v4158 >> 0x34)
   t67 = concat(extract<63:16>(v4160), (extract<15:0>(v4160) + zext<?>(v4169)))
   t68 = zext<?>(v4188)
   t69 = (v4189 << 0x34)
   t70 = (v4143 & v4198)
   t71 = (v4200 | v4191)
   t72 = (v4312 - v4207)
   t73 = (v4346 + v4207)
   t74 = (v4377 - v4350)
   t75 = (v4369 + v4379)
   t76 = (v4419 - v4350)
   t77 = (v4421 + v4401)
   t78 = (v4445 + v4437)
   t79 = (v4642 ^ v4640)
   t80 = (v4644 * v4640)
   t81 = (v4655 >> 0x3c)
   t82 = (v4664 >> 0x20)
   t83 = (v4666 >> (zext<64>(extract<7:0>(v4657)) & 0x3f))
   t84 = (v4673 ^ v4651)
   t85 = (v4680 * v4640)
   t86 = (v4687 ^ v3029)
   t87 = (v4698 + v4691)
   t88 = (v4700 * v3310)
   t89 = (v4919 - v4893)
   t90 = (v4929 + v4893)
   t91 = (v5157 - v5149)
   t92 = (v5167 + v5159)
   t93 = (v5426 - v5181)
   t94 = (v5651 - v5181)
   t95 = (v5709 + v5661)
   t96 = (v5889 - v5881)
   t97 = (v6080 - v5181)
   t98 = (v6119 + v6111)
   t99 = (v5881 + v3353)
  t100 = (v6145 + v6137)
  t101 = -(v6193)
  t102 = concat(extract<63:8>(v6111), 0x0)
  t103 = zext<?>(v6311)
  t104 = concat(extract<63:8>(v6312), 0xf6)
  t105 = -(v6410)
  t106 = concat(extract<63:8>(v6487), 0x1)
  t107 = (v6547 + v6410)
  t108 = (v6570 - v3394)
  t109 = (v6580 - v3592)
  t110 = (v6582 + v4401)
  t111 = (v6612 + v6610)
  t112 = (v6691 | v3310)
  t113 = (v6702 * v6667)
  t114 = -(v6709)
  t115 = (v6667 - v6709)
  t116 = (v6817 * v6784)
  t117 = (v6849 - v6847)
  t118 = (v6859 + v6847)
  t119 = (v7190 * v3310)
  t120 = (v7196 + v7192)
  t121 = (v7192 - v7206)
  t122 = (v7218 + v7210)
  t123 = (v7240 + v7232)
  t124 = (v7262 + v7254)
  t125 = (v7284 + v7276)
  t126 = (v7206 + v3334)
  t127 = (v7338 + v7330)
  t128 = (v7340 + v6170)
  t129 = (v7574 * v7572)
  t130 = (v7580 >> 0x20)
  t131 = (v7589 >> 0x3c)
  t132 = (v7582 >> (zext<64>(extract<7:0>(v7591)) & 0x3f))
  t133 = (v7576 ^ v7598)
  t134 = (v7636 * v7572)
  t135 = (v7643 ^ v7410)
  t136 = (v7698 * v7647)
  t137 = (v7704 ^ v7700)
  t138 = zext<?>(v7726)
  t139 = (v7736 * v7647)
  t140 = (v7742 ^ v7738)
  t141 = (((~(v7791) & ~(v7795)) == 1) ? v7744 : v7787)
  t142 = (v7799 * v7647)
  t143 = (v7805 ^ v7410)
  t144 = (v7818 ^ v7801)
  t145 = (v7832 * v7647)
  t146 = (v7838 - v7834)
  t147 = extract<63:56>(v2059)
  t148 = extract<55:48>(v2059)
  t149 = extract<47:40>(v2059)
  t150 = extract<39:32>(v2059)
  t151 = extract<31:24>(v2059)
  t152 = extract<23:16>(v2059)
  t153 = extract<15:8>(v2059)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2056)
  t162 = extract<55:48>(v2056)
  t163 = extract<47:40>(v2056)
  t164 = extract<39:32>(v2056)
  t165 = extract<31:24>(v2056)
  t166 = extract<23:16>(v2056)
  t167 = extract<15:8>(v2056)
  t168 = extract<63:56>(v2048)
  t169 = extract<55:48>(v2048)
  t170 = extract<47:40>(v2048)
  t171 = extract<39:32>(v2048)
  t172 = extract<31:24>(v2048)
  t173 = extract<23:16>(v2048)
  t174 = extract<15:8>(v2048)
  t175 = extract<63:56>(v2049)
  t176 = extract<55:48>(v2049)
  t177 = extract<47:40>(v2049)
  t178 = extract<39:32>(v2049)
  t179 = extract<31:24>(v2049)
  t180 = extract<23:16>(v2049)
  t181 = extract<15:8>(v2049)
  t182 = extract<63:56>(v2055)
  t183 = extract<55:48>(v2055)
  t184 = extract<47:40>(v2055)
  t185 = extract<39:32>(v2055)
  t186 = extract<31:24>(v2055)
  t187 = extract<23:16>(v2055)
  t188 = extract<15:8>(v2055)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2051)
  t197 = extract<55:48>(v2051)
  t198 = extract<47:40>(v2051)
  t199 = extract<39:32>(v2051)
  t200 = extract<31:24>(v2051)
  t201 = extract<23:16>(v2051)
  t202 = extract<15:8>(v2051)
  t203 = extract<63:56>(v2247)
  t204 = extract<55:48>(v2247)
  t205 = extract<47:40>(v2247)
  t206 = extract<39:32>(v2247)
  t207 = extract<31:24>(v2247)
  t208 = extract<23:16>(v2247)
  t209 = extract<15:8>(v2247)
  t210 = extract<63:56>(v2058)
  t211 = extract<55:48>(v2058)
  t212 = extract<47:40>(v2058)
  t213 = extract<39:32>(v2058)
  t214 = extract<31:24>(v2058)
  t215 = extract<23:16>(v2058)
  t216 = extract<15:8>(v2058)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2057)
  t225 = extract<55:48>(v2057)
  t226 = extract<47:40>(v2057)
  t227 = extract<39:32>(v2057)
  t228 = extract<31:24>(v2057)
  t229 = extract<23:16>(v2057)
  t230 = extract<15:8>(v2057)
  t231 = extract<63:56>(v2881)
  t232 = extract<55:48>(v2881)
  t233 = extract<47:40>(v2881)
  t234 = extract<39:32>(v2881)
  t235 = extract<31:24>(v2881)
  t236 = extract<23:16>(v2881)
  t237 = extract<15:8>(v2881)
  t238 = extract<63:56>(v2792)
  t239 = extract<55:48>(v2792)
  t240 = extract<47:40>(v2792)
  t241 = extract<39:32>(v2792)
  t242 = extract<31:24>(v2792)
  t243 = extract<23:16>(v2792)
  t244 = extract<15:8>(v2792)
  t245 = extract<63:56>(v3029)
  t246 = extract<55:48>(v3029)
  t247 = extract<47:40>(v3029)
  t248 = extract<39:32>(v3029)
  t249 = extract<31:24>(v3029)
  t250 = extract<23:16>(v3029)
  t251 = extract<15:8>(v3029)
  t252 = (v3288 - v3295)
  t253 = (extract<31:0>(v3307) & extract<31:0>(v3235))
  t254 = extract<63:56>(v3310)
  t255 = extract<55:48>(v3310)
  t256 = extract<47:40>(v3310)
  t257 = extract<39:32>(v3310)
  t258 = extract<31:24>(v3309)
  t259 = extract<23:16>(v3309)
  t260 = extract<15:8>(v3309)
  t261 = extract<63:56>(v3334)
  t262 = extract<55:48>(v3334)
  t263 = extract<47:40>(v3334)
  t264 = extract<39:32>(v3334)
  t265 = extract<31:24>(v3334)
  t266 = extract<23:16>(v3334)
  t267 = extract<15:8>(v3334)
  t268 = extract<63:56>(v3366)
  t269 = extract<55:48>(v3366)
  t270 = extract<47:40>(v3366)
  t271 = extract<39:32>(v3366)
  t272 = extract<31:24>(v3366)
  t273 = extract<23:16>(v3366)
  t274 = extract<15:8>(v3366)
  t275 = extract<63:56>(v3379)
  t276 = extract<55:48>(v3379)
  t277 = extract<47:40>(v3379)
  t278 = extract<39:32>(v3379)
  t279 = extract<31:24>(v3379)
  t280 = extract<23:16>(v3379)
  t281 = extract<15:8>(v3379)
  t282 = extract<63:56>(v3396)
  t283 = extract<55:48>(v3396)
  t284 = extract<47:40>(v3396)
  t285 = extract<39:32>(v3396)
  t286 = extract<31:24>(v3396)
  t287 = extract<23:16>(v3396)
  t288 = extract<15:8>(v3396)
  t289 = extract<63:56>(v3409)
  t290 = extract<55:48>(v3409)
  t291 = extract<47:40>(v3409)
  t292 = extract<39:32>(v3409)
  t293 = extract<31:24>(v3409)
  t294 = extract<23:16>(v3409)
  t295 = extract<15:8>(v3409)
  t296 = extract<63:56>(v3422)
  t297 = extract<55:48>(v3422)
  t298 = extract<47:40>(v3422)
  t299 = extract<39:32>(v3422)
  t300 = extract<31:24>(v3422)
  t301 = extract<23:16>(v3422)
  t302 = extract<15:8>(v3422)
  t303 = extract<63:56>(v3448)
  t304 = extract<55:48>(v3448)
  t305 = extract<47:40>(v3448)
  t306 = extract<39:32>(v3448)
  t307 = extract<31:24>(v3448)
  t308 = extract<23:16>(v3448)
  t309 = extract<15:8>(v3448)
  t310 = extract<63:56>(v3569)
  t311 = extract<55:48>(v3569)
  t312 = extract<47:40>(v3569)
  t313 = extract<39:32>(v3569)
  t314 = extract<31:24>(v3569)
  t315 = extract<23:16>(v3569)
  t316 = extract<15:8>(v3569)
  t317 = extract<31:0>(v3832)
  t318 = (v4057 & 0x3ffffff)
  t319 = extract<31:0>((0x8 + v3832))
  t320 = (v4068 & 0x3ffffff)
  t321 = extract<63:56>(v3832)
  t322 = extract<55:48>(v3832)
  t323 = extract<47:40>(v3832)
  t324 = extract<39:32>(v3832)
  t325 = extract<31:24>(v3832)
  t326 = extract<23:16>(v3832)
  t327 = extract<15:8>(v3832)
  t328 = extract<31:0>(v4092)
  t329 = (v4099 & 0x3ffffff)
  t330 = (v4071 - v4060)
  t331 = (extract<31:0>(v4092) + zext<?>(v4112))
  t332 = (v4118 & 0x3ffffff)
  t333 = (v4150 - v4102)
  t334 = (extract<15:0>(v4160) + zext<?>(v4169))
  t335 = zext<?>(v4187)
  t336 = extract<63:56>(v6170)
  t337 = extract<55:48>(v6170)
  t338 = extract<47:40>(v6170)
  t339 = extract<39:32>(v6170)
  t340 = extract<31:24>(v6170)
  t341 = extract<23:16>(v6170)
  t342 = extract<15:8>(v6170)
  t343 = extract<31:0>(v6309)
  t344 = extract<63:56>(v6487)
  t345 = extract<55:48>(v6487)
  t346 = extract<47:40>(v6487)
  t347 = extract<39:32>(v6487)
  t348 = extract<31:24>(v6487)
  t349 = extract<23:16>(v6487)
  t350 = extract<15:8>(v6487)
  t351 = extract<63:56>(v6289)
  t352 = extract<55:48>(v6289)
  t353 = extract<47:40>(v6289)
  t354 = extract<39:32>(v6289)
  t355 = extract<31:24>(v6289)
  t356 = extract<23:16>(v6289)
  t357 = extract<15:8>(v6289)
  t358 = extract<63:56>(v6551)
  t359 = extract<55:48>(v6551)
  t360 = extract<47:40>(v6551)
  t361 = extract<39:32>(v6551)
  t362 = extract<31:24>(v6551)
  t363 = extract<23:16>(v6551)
  t364 = extract<15:8>(v6551)
  t365 = extract<63:56>(v6763)
  t366 = extract<55:48>(v6763)
  t367 = extract<47:40>(v6763)
  t368 = extract<39:32>(v6763)
  t369 = extract<31:24>(v6763)
  t370 = extract<23:16>(v6763)
  t371 = extract<15:8>(v6763)
  t372 = extract<63:56>(v6828)
  t373 = extract<55:48>(v6828)
  t374 = extract<47:40>(v6828)
  t375 = extract<39:32>(v6828)
  t376 = extract<31:24>(v6828)
  t377 = extract<23:16>(v6828)
  t378 = extract<15:8>(v6828)
  t379 = extract<63:56>(v6863)
  t380 = extract<55:48>(v6863)
  t381 = extract<47:40>(v6863)
  t382 = extract<39:32>(v6863)
  t383 = extract<31:24>(v6863)
  t384 = extract<23:16>(v6863)
  t385 = extract<15:8>(v6863)
  t386 = extract<63:56>(v7404)
  t387 = extract<55:48>(v7404)
  t388 = extract<47:40>(v7404)
  t389 = extract<39:32>(v7404)
  t390 = extract<31:24>(v7404)
  t391 = extract<23:16>(v7404)
  t392 = extract<15:8>(v7404)
  t393 = extract<63:56>(v7408)
  t394 = extract<55:48>(v7408)
  t395 = extract<47:40>(v7408)
  t396 = extract<39:32>(v7408)
  t397 = extract<31:24>(v7408)
  t398 = extract<23:16>(v7408)
  t399 = extract<15:8>(v7408)
  t400 = extract<63:56>(v7428)
  t401 = extract<55:48>(v7428)
  t402 = extract<47:40>(v7428)
  t403 = extract<39:32>(v7428)
  t404 = extract<31:24>(v7428)
  t405 = extract<23:16>(v7428)
  t406 = extract<15:8>(v7428)
  t407 = extract<63:56>(v7424)
  t408 = extract<55:48>(v7424)
  t409 = extract<47:40>(v7424)
  t410 = extract<39:32>(v7424)
  t411 = extract<31:24>(v7424)
  t412 = extract<23:16>(v7424)
  t413 = extract<15:8>(v7424)
  t414 = extract<63:56>(v7382)
  t415 = extract<55:48>(v7382)
  t416 = extract<47:40>(v7382)
  t417 = extract<39:32>(v7382)
  t418 = extract<31:24>(v7382)
  t419 = extract<23:16>(v7382)
  t420 = extract<15:8>(v7382)
  t421 = extract<63:56>(v7438)
  t422 = extract<55:48>(v7438)
  t423 = extract<47:40>(v7438)
  t424 = extract<39:32>(v7438)
  t425 = extract<31:24>(v7438)
  t426 = extract<23:16>(v7438)
  t427 = extract<15:8>(v7438)
  t428 = extract<63:56>(v7416)
  t429 = extract<55:48>(v7416)
  t430 = extract<47:40>(v7416)
  t431 = extract<39:32>(v7416)
  t432 = extract<31:24>(v7416)
  t433 = extract<23:16>(v7416)
  t434 = extract<15:8>(v7416)
  t435 = extract<31:0>(v7706)
  t436 = -(v7753)
  t437 = extract<63:56>(v7410)
  t438 = extract<55:48>(v7410)
  t439 = extract<47:40>(v7410)
  t440 = extract<39:32>(v7410)
  t441 = extract<31:24>(v7410)
  t442 = extract<23:16>(v7410)
  t443 = extract<15:8>(v7410)
  t444 = extract<7:0>(v7834)
  t445 = (0x2 * extract<7:0>(v7834))
  t446 = (0x3 * extract<7:0>(v7834))
  t447 = (0x4 * extract<7:0>(v7834))
  t448 = (0x5 * extract<7:0>(v7834))
  t449 = (0x6 * extract<7:0>(v7834))
  t450 = (0x7 * extract<7:0>(v7834))
  t451 = (0x8 * extract<7:0>(v7834))
  t452 = (0x9 * extract<7:0>(v7834))
  t453 = (0xa * extract<7:0>(v7834))
  t454 = (0xb * extract<7:0>(v7834))
  t455 = (0xc * extract<7:0>(v7834))
  t456 = (0xd * extract<7:0>(v7834))
  t457 = (0xe * extract<7:0>(v7834))
  t458 = (0xf * extract<7:0>(v7834))
  t459 = (0x10 * extract<7:0>(v7834))
  t460 = (0x11 * extract<7:0>(v7834))
  t461 = (0x12 * extract<7:0>(v7834))
  t462 = (0x13 * extract<7:0>(v7834))
  t463 = (0x14 * extract<7:0>(v7834))
  t464 = (0x15 * extract<7:0>(v7834))
  t465 = (0x16 * extract<7:0>(v7834))
  t466 = (0x17 * extract<7:0>(v7834))
  t467 = (0x18 * extract<7:0>(v7834))
  t468 = (0x19 * extract<7:0>(v7834))
  t469 = (0x1a * extract<7:0>(v7834))
  t470 = (0x1b * extract<7:0>(v7834))
  t471 = (0x1c * extract<7:0>(v7834))
  t472 = (0x1d * extract<7:0>(v7834))
  t473 = (0x1e * extract<7:0>(v7834))
  t474 = (0x1f * extract<7:0>(v7834))
  t475 = (0x20 * extract<7:0>(v7834))
  t476 = (0x21 * extract<7:0>(v7834))
  t477 = (0x22 * extract<7:0>(v7834))
  t478 = (0x23 * extract<7:0>(v7834))
  t479 = (0x24 * extract<7:0>(v7834))
  t480 = (0x25 * extract<7:0>(v7834))
  t481 = (0x26 * extract<7:0>(v7834))
  t482 = (0x27 * extract<7:0>(v7834))
  t483 = (0x28 * extract<7:0>(v7834))
  t484 = (0x29 * extract<7:0>(v7834))
  t485 = (0x2a * extract<7:0>(v7834))
  t486 = (0x2b * extract<7:0>(v7834))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801316ca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180aa4801: mov rbp, rsp
    rbp = v2770;

    // 0x180aa480b: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x180aa4810: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180aa4848: mov r8, rcx
    r8 = v2836;

    // 0x180aa4865: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180aa4892: mov rax, rcx
    rax = v2881;

    // 0x180aa489c: sub r10, rcx
    r10 = t1;

    // 0x180aa489f: mov rcx, r10
    rcx = v2934;

    // 0x180aa48a2: sub rcx, rsi
    rcx = t2;

    // 0x180aa48af: add r8, rcx
    r8 = t3;

    // 0x180aa48b6: add rsi, rax
    rsi = t4;

    // 0x180aa48c3: mov rbx, rdx
    rbx = v2792;

    // 0x180aa48c6: xor rbx, r11
    rbx = t5;

    // 0x180aa48c9: imul rbx, r11
    rbx = t6;

    // 0x180aa48cd: mov rcx, rbx
    rcx = v2985;

    // 0x180aa48d0: shr rcx, 0x3c
    rcx = t7;

    // 0x180aa48d4: mov r9, rbx
    r9 = v2985;

    // 0x180aa48d7: shr r9, 0x20
    r9 = t8;

    // 0x180aa48db: shr r9, cl
    r9 = t9;

    // 0x180aa48de: add rsi, r8
    rsi = v2966;

    // 0x180aa48e1: xor r9, rbx
    r9 = t10;

    // 0x180aa48e4: imul r9, r11
    r9 = t11;

    // 0x180aa48f2: mov r11, rdx
    r11 = v2792;

    // 0x180aa48f5: xor r11, r8
    r11 = t12;

    // 0x180aa48f8: imul r11, r8
    r11 = t13;

    // 0x180aa48fc: mov rcx, r11
    rcx = v3044;

    // 0x180aa48ff: shr rcx, 0x3c
    rcx = t14;

    // 0x180aa4903: mov rbx, r11
    rbx = v3044;

    // 0x180aa4906: shr rbx, 0x20
    rbx = t15;

    // 0x180aa490a: shr rbx, cl
    rbx = t16;

    // 0x180aa490d: xor rbx, r11
    rbx = t17;

    // 0x180aa4910: imul rbx, r8
    rbx = t18;

    // 0x180aa4914: xor rbx, r9
    rbx = t19;

    // 0x180aa4921: xor r11, rbx
    r11 = t20;

    // 0x180aa492e: mov rbx, rdx
    rbx = v2792;

    // 0x180aa4935: xor rbx, r8
    rbx = t21;

    // 0x180aa4938: imul rbx, r8
    rbx = t22;

    // 0x180aa493c: mov rcx, rbx
    rcx = v3122;

    // 0x180aa493f: shr rcx, 0x3c
    rcx = t23;

    // 0x180aa4943: mov r14, rbx
    r14 = v3122;

    // 0x180aa4946: shr r14, 0x20
    r14 = t24;

    // 0x180aa494a: shr r14, cl
    r14 = t25;

    // 0x180aa494d: xor r14, rbx
    r14 = t26;

    // 0x180aa4950: imul r14, r8
    r14 = t27;

    // 0x180aa4954: xor r14, r9
    r14 = t28;

    // 0x180aa4965: xor rcx, r14
    rcx = t29;

    // 0x180aa4979: mov r8, rdi
    r8 = v2794;

    // 0x180aa498b: or rcx, r11
    rcx = t30;

    // 0x180aa498e: sete bl
    rbx = t31;

    // 0x180aa499b: mov r14, rdx
    r14 = v2792;

    // 0x180aa499e: xor r14, r11
    r14 = t32;

    // 0x180aa49a1: imul r14, r11
    r14 = t33;

    // 0x180aa49a5: mov rcx, r14
    rcx = v3248;

    // 0x180aa49a8: shr rcx, 0x3c
    rcx = t34;

    // 0x180aa49ac: mov r15, r14
    r15 = v3248;

    // 0x180aa49af: shr r15, 0x20
    r15 = t35;

    // 0x180aa49b3: shr r15, cl
    r15 = t36;

    // 0x180aa49b6: xor r15, r14
    r15 = t37;

    // 0x180aa49b9: imul r15, r11
    r15 = t38;

    // 0x180aa49bd: xor r15, r9
    r15 = t39;

    // 0x180aa49d2: sete cl
    rcx = t40;

    // 0x180aa49d5: and ecx, ebx
    rcx = t41;

    // 0x180aa49e5: imul rax, rcx
    rax = t42;

    // 0x180aa49e9: add rax, qword ptr [r12 + 0x50]
    rax = t43;

    // 0x180aa49f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180aa4a00: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180aa4a0c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180aa4a18: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x180aa4a20: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180aa4a28: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180aa4a37: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180aa4a46: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180aa4a55: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180aa4a64: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180aa4a73: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x180aa4a95: mov r15, r8
    r15 = v3209;

    // 0x180aa4a98: sub r10, rcx
    r10 = t44;

    // 0x180aa4aa5: add rsi, r10
    rsi = t45;

    // 0x180aa4aa8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2906;

    // 0x180aa4ab0: add rcx, qword ptr [rbp - 0xa8]
    rcx = t46;

    // 0x180aa4ab7: add rcx, rsi
    rcx = v3502;

    // 0x180aa4ae2: mov r8, r13
    r8 = v3213;

    // 0x180aa4ae5: add rdi, r13
    rdi = t47;

    // 0x180aa4aef: mov r13, qword ptr [rbp - 0x40]
    r13 = v3191;

    // 0x180aa4af3: mov rdi, r14
    rdi = v3394;

    // 0x180aa4b5e: mov rcx, r15
    rcx = v3476;

    // 0x180aa4b64: mov r15, r9
    r15 = v3392;

    // 0x180aa4b67: sub rdi, r9
    rdi = t48;

    // 0x180aa4b6a: add rdi, rsi
    rdi = t49;

    // 0x180aa4b77: add r10, rdi
    r10 = t50;

    // 0x180aa4b87: mov r9, rcx
    r9 = v3762;

    // 0x180aa4b97: imul r10, qword ptr [rbp - 0x18]
    r10 = v3791;

    // 0x180aa4b9c: add r10, r15
    r10 = t51;

    // 0x180aa4b9f: mov r13, r15
    r13 = v3771;

    // 0x180aa4ba2: mov r11, qword ptr [rbp - 0x88]
    r11 = v3448;

    // 0x180aa4ba9: mov rsi, r11
    rsi = v3834;

    // 0x180aa4bac: sub rsi, r10
    rsi = t52;

    // 0x180aa4baf: add rbx, rsi
    rbx = t53;

    // 0x180aa4c05: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2836;

    // 0x180aa4c2d: sub rdi, r10
    rdi = t54;

    // 0x180aa4c30: sub rdi, rbx
    rdi = v4026;

    // 0x180aa4c3e: mov r12d, r13d
    r12 = t55;

    // 0x180aa4c41: and r12d, esi
    r12 = t56;

    // 0x180aa4c44: lea r14d, [r13 + 8]
    r14 = t57;

    // 0x180aa4c48: and r14d, esi
    r14 = t58;

    // 0x180aa4c4b: mov rax, r13
    rax = v3832;

    // 0x180aa4c55: shr rax, 0x1a
    rax = t59;

    // 0x180aa4c59: mov ecx, eax
    rcx = t60;

    // 0x180aa4c5b: and ecx, esi
    rcx = t61;

    // 0x180aa4c60: adc eax, 0
    rax = t62;

    // 0x180aa4c63: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3657;

    // 0x180aa4c6f: mov r8d, eax
    r8 = t62;

    // 0x180aa4c72: shl rax, 0x1a
    rax = t63;

    // 0x180aa4c76: or r14, rax
    r14 = t64;

    // 0x180aa4c79: and r8d, esi
    r8 = t65;

    // 0x180aa4c7c: mov rax, r13
    rax = v3832;

    // 0x180aa4c7f: shr rax, 0x34
    rax = t66;

    // 0x180aa4c86: lea rcx, [r10 + rbx]
    rcx = v3824;

    // 0x180aa4c8e: adc ax, 0
    rax = t67;

    // 0x180aa4c92: movzx eax, ax
    rax = t68;

    // 0x180aa4c95: shl rax, 0x34
    rax = t69;

    // 0x180aa4ca3: and r14, r8
    r14 = t70;

    // 0x180aa4ca6: or r14, rax
    r14 = t71;

    // 0x180aa4cb4: mov rcx, r10
    rcx = v4177;

    // 0x180aa4cca: or rdi, rcx
    rdi = v4225;

    // 0x180aa4ccd: mov rax, r10
    rax = v4177;

    // 0x180aa4ce4: sub rdi, r14
    rdi = t72;

    // 0x180aa4ce7: add rdi, rax
    rdi = v4328;

    // 0x180aa4cea: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2868;

    // 0x180aa4cee: imul rdi, rbx
    rdi = v4336;

    // 0x180aa4cf2: add rdi, r14
    rdi = t73;

    // 0x180aa4d0f: mov rax, r11
    rax = v3834;

    // 0x180aa4d12: sub rax, rdi
    rax = t74;

    // 0x180aa4d15: add rcx, rax
    rcx = t75;

    // 0x180aa4d30: mov rax, qword ptr [rbp - 0x98]
    rax = v3422;

    // 0x180aa4d37: sub rax, rdi
    rax = t76;

    // 0x180aa4d3a: add rax, rdx
    rax = t77;

    // 0x180aa4d3d: sub rax, rcx
    rax = v4429;

    // 0x180aa4d4a: add rsi, rax
    rsi = t78;

    // 0x180aa4d4d: add rcx, rdi
    rcx = v4350;

    // 0x180aa4d50: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4011;

    // 0x180aa4d6c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3613;

    // 0x180aa4d95: sub rcx, rax
    rcx = v4513;

    // 0x180aa4dac: add rsi, rax
    rsi = v4539;

    // 0x180aa4db3: add rsi, rdi
    rsi = v4547;

    // 0x180aa4dd0: mov r14, r9
    r14 = v3808;

    // 0x180aa4df4: add rcx, rdi
    rcx = v4607;

    // 0x180aa4e0f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x180aa4e13: xor rsi, rax
    rsi = t79;

    // 0x180aa4e16: imul rsi, rax
    rsi = t80;

    // 0x180aa4e1a: mov rcx, rsi
    rcx = v4651;

    // 0x180aa4e1d: shr rcx, 0x3c
    rcx = t81;

    // 0x180aa4e21: mov rdi, rsi
    rdi = v4651;

    // 0x180aa4e24: shr rdi, 0x20
    rdi = t82;

    // 0x180aa4e28: shr rdi, cl
    rdi = t83;

    // 0x180aa4e2b: xor rdi, rsi
    rdi = t84;

    // 0x180aa4e2e: imul rdi, rax
    rdi = t85;

    // 0x180aa4e32: xor rdi, qword ptr [rbp - 0x28]
    rdi = t86;

    // 0x180aa4e40: add rax, rdi
    rax = t87;

    // 0x180aa4e4d: mov r8, r10
    r8 = v4177;

    // 0x180aa4e50: xor r8, rdi
    r8 = v4708;

    // 0x180aa4e57: mov rcx, r8
    rcx = v4719;

    // 0x180aa4e5e: mov rsi, r8
    rsi = v4719;

    // 0x180aa4e72: mov r11, r10
    r11 = v4177;

    // 0x180aa4e75: xor r10, r9
    r10 = v4748;

    // 0x180aa4e7c: mov rcx, r10
    rcx = v4759;

    // 0x180aa4e83: mov rdx, r10
    rdx = v4759;

    // 0x180aa4eb5: mov r8, r11
    r8 = v4750;

    // 0x180aa4eb8: xor r8, rsi
    r8 = v4826;

    // 0x180aa4ebf: mov rcx, r8
    rcx = v4837;

    // 0x180aa4ec6: mov r9, r8
    r9 = v4837;

    // 0x180aa4ee7: imul rax, qword ptr [rbp - 0x48]
    rax = t88;

    // 0x180aa4eef: mov r10, rbx
    r10 = v4344;

    // 0x180aa4f03: sub rsi, rax
    rsi = t89;

    // 0x180aa4f06: imul rsi, rcx
    rsi = v4921;

    // 0x180aa4f21: mov r8, r11
    r8 = v4750;

    // 0x180aa4f2b: xor r8, rdi
    r8 = v4953;

    // 0x180aa4f32: mov rcx, r8
    rcx = v4975;

    // 0x180aa4f39: mov r9, r8
    r9 = v4975;

    // 0x180aa4f69: mov r9, rcx
    r9 = v5056;

    // 0x180aa4f76: mov r8, r11
    r8 = v4750;

    // 0x180aa4f79: xor r8, rdi
    r8 = v5060;

    // 0x180aa4f80: mov rcx, r8
    rcx = v5071;

    // 0x180aa4f87: mov rbx, r8
    rbx = v5071;

    // 0x180aa4fad: add rsi, rax
    rsi = t90;

    // 0x180aa4fb0: mov rax, rbx
    rax = v5131;

    // 0x180aa4fb3: sub rax, rsi
    rax = t91;

    // 0x180aa4fc0: add r10, rax
    r10 = t92;

    // 0x180aa4fc7: add r10, rsi
    r10 = v5149;

    // 0x180aa4fd4: mov rdx, r12
    rdx = v4469;

    // 0x180aa4fd7: xor rdx, rax
    rdx = v5189;

    // 0x180aa4fde: mov rcx, rdx
    rcx = v5200;

    // 0x180aa4fe5: mov r13, rdx
    r13 = v5200;

    // 0x180aa4ff9: mov r8, r12
    r8 = v4469;

    // 0x180aa4ffc: xor r8, rsi
    r8 = v5229;

    // 0x180aa5003: mov rcx, r8
    rcx = v5240;

    // 0x180aa500a: mov r9, r8
    r9 = v5240;

    // 0x180aa5032: mov r11, rax
    r11 = v5300;

    // 0x180aa5046: mov r9, r12
    r9 = v4469;

    // 0x180aa5049: mov rdx, r12
    rdx = v4469;

    // 0x180aa504c: xor rdx, rax
    rdx = v5320;

    // 0x180aa5053: mov rcx, rdx
    rcx = v5333;

    // 0x180aa505a: mov rsi, rdx
    rsi = v5333;

    // 0x180aa5082: mov rdi, r14
    rdi = v4585;

    // 0x180aa508e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2836;

    // 0x180aa509e: sub r12, r10
    r12 = t93;

    // 0x180aa50ac: mov rax, r11
    rax = v5307;

    // 0x180aa50c1: mov rsi, r9
    rsi = v5322;

    // 0x180aa50c4: mov rbx, r9
    rbx = v5322;

    // 0x180aa50c7: xor rsi, rdx
    rsi = v5471;

    // 0x180aa50ce: mov rcx, rsi
    rcx = v5484;

    // 0x180aa50d5: mov r9, rsi
    r9 = v5484;

    // 0x180aa5102: mov r11, rcx
    r11 = v5558;

    // 0x180aa510f: mov r9, rbx
    r9 = v5475;

    // 0x180aa5112: xor r9, rdx
    r9 = v5562;

    // 0x180aa5119: mov rcx, r9
    rcx = v5573;

    // 0x180aa5120: mov rsi, r9
    rsi = v5573;

    // 0x180aa5145: mov rax, rsi
    rax = v5633;

    // 0x180aa5148: sub rax, r10
    rax = t94;

    // 0x180aa514b: sub rax, r12
    rax = v5653;

    // 0x180aa5158: mov rsi, rbx
    rsi = v5475;

    // 0x180aa515b: xor rbx, r9
    rbx = v5669;

    // 0x180aa5162: mov rcx, rbx
    rcx = v5680;

    // 0x180aa5169: mov rdx, rbx
    rdx = v5680;

    // 0x180aa517d: add r13, rax
    r13 = t95;

    // 0x180aa5191: mov rbx, rsi
    rbx = v5671;

    // 0x180aa5194: mov r14, rsi
    r14 = v5671;

    // 0x180aa5197: xor rbx, r9
    rbx = v5730;

    // 0x180aa519e: mov rcx, rbx
    rcx = v5743;

    // 0x180aa51a5: mov rsi, rbx
    rsi = v5743;

    // 0x180aa51d0: mov rax, r14
    rax = v5734;

    // 0x180aa51d3: xor rax, rdx
    rax = v5799;

    // 0x180aa51da: mov rcx, rax
    rcx = v5810;

    // 0x180aa51e1: mov r9, rax
    r9 = v5810;

    // 0x180aa5211: add rdx, r10
    rdx = v5181;

    // 0x180aa521e: sub r9, rdx
    r9 = t96;

    // 0x180aa523c: mov r15, r14
    r15 = v5734;

    // 0x180aa523f: mov rdi, r14
    rdi = v5734;

    // 0x180aa5246: xor r15, rax
    r15 = v5930;

    // 0x180aa524d: mov rcx, r15
    rcx = v5954;

    // 0x180aa5254: mov r14, r15
    r14 = v5954;

    // 0x180aa527a: mov r15, rcx
    r15 = v6018;

    // 0x180aa5287: xor rdi, r8
    rdi = v6022;

    // 0x180aa528e: mov rcx, rdi
    rcx = v6031;

    // 0x180aa5295: mov r14, rdi
    r14 = v6031;

    // 0x180aa52af: sub r14, r10
    r14 = t97;

    // 0x180aa52b2: sub r14, r12
    r14 = v6087;

    // 0x180aa52b5: sub r14, r13
    r14 = v6095;

    // 0x180aa52b8: sub r14, r9
    r14 = v6103;

    // 0x180aa52c5: add rax, r14
    rax = t98;

    // 0x180aa52c8: add rdx, qword ptr [rbp - 0xb0]
    rdx = t99;

    // 0x180aa52cf: add rdx, r9
    rdx = v6129;

    // 0x180aa52dc: add rcx, rdx
    rcx = t100;

    // 0x180aa52e7: add rcx, rax
    rcx = v6147;

    // 0x180aa52ee: mov r8, qword ptr [rbp - 0x18]
    r8 = v5102;

    // 0x180aa52f2: mov rcx, r8
    rcx = v6189;

    // 0x180aa52f5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x180aa530b: add rax, rsi
    rax = v6193;

    // 0x180aa5318: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4750;

    // 0x180aa5323: sub rdx, rsi
    rdx = t101;

    // 0x180aa5334: add rdx, rdi
    rdx = v6221;

    // 0x180aa5337: mov r10, qword ptr [rbp - 0x10]
    r10 = v5436;

    // 0x180aa533f: add rax, rdx
    rax = v6205;

    // 0x180aa5342: sub rdi, rdx
    rdi = v6231;

    // 0x180aa5345: mov rdx, r15
    rdx = v6062;

    // 0x180aa5348: or rdx, r11
    rdx = v5877;

    // 0x180aa534b: mov r13, rdx
    r13 = v6267;

    // 0x180aa534e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5604;

    // 0x180aa5352: or r13, rsi
    r13 = v6276;

    // 0x180aa5359: add rdi, rax
    rdi = v6249;

    // 0x180aa535c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3366;

    // 0x180aa5363: sub rcx, r9
    rcx = v6297;

    // 0x180aa5366: mov r15, r9
    r15 = v6215;

    // 0x180aa5369: mov r14b, byte ptr [rbp - 2]
    r14 = t102;

    // 0x180aa536d: mov eax, r14d
    rax = t103;

    // 0x180aa5373: or al, bl
    rax = t104;

    // 0x180aa537d: or r8, r10
    r8 = v6243;

    // 0x180aa5384: or r11, r8
    r11 = v6332;

    // 0x180aa5387: or r11, rsi
    r11 = v6276;

    // 0x180aa538e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3422;

    // 0x180aa5395: sub rsi, r9
    rsi = v6368;

    // 0x180aa5398: sub rsi, rcx
    rsi = v6370;

    // 0x180aa539b: add rcx, r9
    rcx = v6215;

    // 0x180aa53a2: add rsi, rcx
    rsi = v6386;

    // 0x180aa53a5: mov rcx, rsi
    rcx = v6398;

    // 0x180aa53a8: mov r8, qword ptr [rbp - 0x80]
    r8 = v5734;

    // 0x180aa53ac: mov r9, qword ptr [rbp - 0x130]
    r9 = v3379;

    // 0x180aa53b3: sub r8, r9
    r8 = t105;

    // 0x180aa53c2: mov rax, qword ptr [rbp - 0x30]
    rax = v4901;

    // 0x180aa53c8: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5038;

    // 0x180aa53e1: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5540;

    // 0x180aa53f6: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x180aa53fd: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6170;

    // 0x180aa540f: setne sil
    rsi = t106;

    // 0x180aa5413: or sil, r10b
    rsi = t106;

    // 0x180aa541c: or rdi, rdx
    rdi = v6533;

    // 0x180aa541f: imul r8, rdi
    r8 = v6412;

    // 0x180aa5423: add r8, r9
    r8 = t107;

    // 0x180aa542b: mov r8, qword ptr [rbp - 0x128]
    r8 = v3569;

    // 0x180aa5432: sub r8, qword ptr [rbp - 0x90]
    r8 = t108;

    // 0x180aa5439: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3448;

    // 0x180aa5440: sub rsi, qword ptr [rbp - 0x40]
    rsi = t109;

    // 0x180aa5444: add rsi, qword ptr [rbp - 0x108]
    rsi = t110;

    // 0x180aa544f: sub rsi, r8
    rsi = v6590;

    // 0x180aa5452: mov r9, rsi
    r9 = v6602;

    // 0x180aa545f: add rsi, r9
    rsi = t111;

    // 0x180aa5462: add r8, qword ptr [rbp - 0xa0]
    r8 = v3657;

    // 0x180aa546d: add r8, rsi
    r8 = v6622;

    // 0x180aa5494: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2881;

    // 0x180aa549b: add r14, rsi
    r14 = v6665;

    // 0x180aa54a8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5734;

    // 0x180aa54b0: add rbx, rsi
    rbx = v6661;

    // 0x180aa54b3: mov r10, rax
    r10 = v6433;

    // 0x180aa54b6: or r10, qword ptr [rbp - 0x48]
    r10 = t112;

    // 0x180aa54ba: mov rsi, r10
    rsi = v6693;

    // 0x180aa54bd: or rsi, qword ptr [rbp - 0x18]
    rsi = v6700;

    // 0x180aa54c1: imul rsi, r14
    rsi = t113;

    // 0x180aa54c5: add r8, rsi
    r8 = v6709;

    // 0x180aa54c8: sub rbx, rsi
    rbx = t114;

    // 0x180aa54cb: sub r14, rsi
    r14 = t115;

    // 0x180aa54ce: mov rsi, r14
    rsi = v6729;

    // 0x180aa54d6: add r8, rbx
    r8 = v6713;

    // 0x180aa54d9: sub rsi, rbx
    rsi = v6737;

    // 0x180aa54e0: add rsi, r8
    rsi = v6743;

    // 0x180aa54eb: mov rax, qword ptr [rbp - 0x118]
    rax = v3832;

    // 0x180aa54f2: sub rax, rcx
    rax = v6782;

    // 0x180aa54f5: or r10, qword ptr [rbp - 0x78]
    r10 = v6693;

    // 0x180aa54f9: mov r13, qword ptr [rbp - 0x38]
    r13 = v6332;

    // 0x180aa54fd: or r10, r13
    r10 = v6792;

    // 0x180aa5500: mov r9, qword ptr [rbp - 0x70]
    r9 = v5604;

    // 0x180aa5504: or r10, r9
    r10 = v6801;

    // 0x180aa5507: or r10, qword ptr [rbp - 0x28]
    r10 = v6810;

    // 0x180aa550b: imul r10, rax
    r10 = t116;

    // 0x180aa550f: add r10, rcx
    r10 = v6824;

    // 0x180aa551a: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3396;

    // 0x180aa5521: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3409;

    // 0x180aa5528: sub rsi, rcx
    rsi = t117;

    // 0x180aa552b: imul rsi, rdi
    rsi = v6851;

    // 0x180aa552f: add rsi, rcx
    rsi = t118;

    // 0x180aa5598: or r11, rdx
    r11 = v6267;

    // 0x180aa559b: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3435;

    // 0x180aa55a2: sub rdx, rcx
    rdx = v7050;

    // 0x180aa55a9: add rdx, rcx
    rdx = v7036;

    // 0x180aa55d4: sub rcx, rax
    rcx = v7097;

    // 0x180aa55dc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5633;

    // 0x180aa55e3: sub rdx, rax
    rdx = v7111;

    // 0x180aa55e6: sub rdx, rcx
    rdx = v7113;

    // 0x180aa55e9: mov rsi, rdx
    rsi = v7121;

    // 0x180aa55f9: add rax, qword ptr [rbp - 0xb0]
    rax = v3353;

    // 0x180aa5600: add rax, rcx
    rax = v7141;

    // 0x180aa5614: add rcx, rdx
    rcx = v7159;

    // 0x180aa5629: imul rcx, qword ptr [rbp - 0x48]
    rcx = t119;

    // 0x180aa5638: add rax, rcx
    rax = t120;

    // 0x180aa563b: imul rax, qword ptr [rbp - 0x30]
    rax = v7198;

    // 0x180aa5640: sub rcx, rax
    rcx = t121;

    // 0x180aa564d: add rdx, rcx
    rdx = t122;

    // 0x180aa5654: sub rcx, rdx
    rcx = v7210;

    // 0x180aa5661: add rsi, rcx
    rsi = t123;

    // 0x180aa5668: sub rcx, rsi
    rcx = v7232;

    // 0x180aa5675: add rdi, rcx
    rdi = t124;

    // 0x180aa567d: sub rcx, rdi
    rcx = v7254;

    // 0x180aa568a: add r8, rcx
    r8 = t125;

    // 0x180aa5692: add rax, qword ptr [rbp - 0x150]
    rax = t126;

    // 0x180aa5699: add rax, rdx
    rax = v7298;

    // 0x180aa569c: add rax, rsi
    rax = v7306;

    // 0x180aa569f: add rax, rdi
    rax = v7314;

    // 0x180aa56a2: add rax, r8
    rax = v7322;

    // 0x180aa56af: add rcx, rax
    rcx = t127;

    // 0x180aa56b2: add rcx, qword ptr [rbp - 0x20]
    rcx = t128;

    // 0x180aa56bd: pop rbp
    rbp = v2057;

    // 0x1803d0d53: mov rsp, r12
    rsp = v6485;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6289;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6406;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6551;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6634;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6763;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6828;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6863;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7064;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180019c50: mov r15, r8
    r15 = v7388;

    // 0x180019c53: mov rbp, rdx
    rbp = v7398;

    // 0x180019c56: mov rsi, rcx
    rsi = v7396;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v4619;

    // 0x180019c6b: mov rdi, r9
    rdi = v7410;

    // 0x180019c6e: imul rdi, rdx
    rdi = t129;

    // 0x180019c72: mov r8, rdi
    r8 = v7576;

    // 0x180019c75: shr r8, 0x20
    r8 = t130;

    // 0x180019c79: mov rcx, rdi
    rcx = v7576;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t131;

    // 0x180019c80: shr r8, cl
    r8 = t132;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v7615;

    // 0x180019c97: sub rcx, r12
    rcx = v7617;

    // 0x180019ca3: xor rdi, r8
    rdi = t133;

    // 0x180019ca6: imul rdi, rdx
    rdi = t134;

    // 0x180019caa: xor rdi, r9
    rdi = t135;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v7613;

    // 0x180019cb8: sub rcx, r13
    rcx = v7667;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v7570;

    // 0x180019cc4: sub rax, r13
    rax = v7615;

    // 0x180019cd1: imul rcx, rdi
    rcx = t136;

    // 0x180019cdf: xor r15, rcx
    r15 = t137;

    // 0x180019ce7: mov rbp, rax
    rbp = v7690;

    // 0x180019cea: mov ecx, r15d
    rcx = t138;

    // 0x180019cfa: imul rcx, rdi
    rcx = t139;

    // 0x180019d08: xor rdx, rcx
    rdx = t140;

    // 0x180019d0b: mov rcx, rdx
    rcx = v7744;

    // 0x180019d0e: xor rcx, rbp
    rcx = v7751;

    // 0x180019d11: add rbp, rax
    rbp = v7690;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v7688;

    // 0x180019d23: cmova rbp, rdx
    rbp = t141;

    // 0x180019d31: imul rax, rdi
    rax = t142;

    // 0x180019d44: xor rcx, r9
    rcx = t143;

    // 0x180019d47: xor rcx, rax
    rcx = t144;

    // 0x180019d54: imul rax, rdi
    rax = t145;

    // 0x180019d5f: sub r8, rax
    r8 = t146;

    // 0x180019d62: mov rdx, rbp
    rdx = v7797;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t154;
    *(uint8_t*)0x7fff001fee7e = t155;
    *(uint8_t*)0x7fff001fee7d = t156;
    *(uint8_t*)0x7fff001fee7c = t157;
    *(uint8_t*)0x7fff001fee7b = t158;
    *(uint8_t*)0x7fff001fee7a = t159;
    *(uint8_t*)0x7fff001fee79 = t160;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t161;
    *(uint8_t*)0x7fff001fee26 = t162;
    *(uint8_t*)0x7fff001fee25 = t163;
    *(uint8_t*)0x7fff001fee24 = t164;
    *(uint8_t*)0x7fff001fee23 = t165;
    *(uint8_t*)0x7fff001fee22 = t166;
    *(uint8_t*)0x7fff001fee21 = t167;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t168;
    *(uint8_t*)0x7fff001feebe = t169;
    *(uint8_t*)0x7fff001feebd = t170;
    *(uint8_t*)0x7fff001feebc = t171;
    *(uint8_t*)0x7fff001feebb = t172;
    *(uint8_t*)0x7fff001feeba = t173;
    *(uint8_t*)0x7fff001feeb9 = t174;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t175;
    *(uint8_t*)0x7fff001feec6 = t176;
    *(uint8_t*)0x7fff001feec5 = t177;
    *(uint8_t*)0x7fff001feec4 = t178;
    *(uint8_t*)0x7fff001feec3 = t179;
    *(uint8_t*)0x7fff001feec2 = t180;
    *(uint8_t*)0x7fff001feec1 = t181;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t182;
    *(uint8_t*)0x7fff001feee6 = t183;
    *(uint8_t*)0x7fff001feee5 = t184;
    *(uint8_t*)0x7fff001feee4 = t185;
    *(uint8_t*)0x7fff001feee3 = t186;
    *(uint8_t*)0x7fff001feee2 = t187;
    *(uint8_t*)0x7fff001feee1 = t188;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t189;
    *(uint8_t*)0x7fff001feefe = t190;
    *(uint8_t*)0x7fff001feefd = t191;
    *(uint8_t*)0x7fff001feefc = t192;
    *(uint8_t*)0x7fff001feefb = t193;
    *(uint8_t*)0x7fff001feefa = t194;
    *(uint8_t*)0x7fff001feef9 = t195;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t196;
    *(uint8_t*)0x7fff001fef0e = t197;
    *(uint8_t*)0x7fff001fef0d = t198;
    *(uint8_t*)0x7fff001fef0c = t199;
    *(uint8_t*)0x7fff001fef0b = t200;
    *(uint8_t*)0x7fff001fef0a = t201;
    *(uint8_t*)0x7fff001fef09 = t202;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t203;
    *(uint8_t*)0x7fff001fef36 = t204;
    *(uint8_t*)0x7fff001fef35 = t205;
    *(uint8_t*)0x7fff001fef34 = t206;
    *(uint8_t*)0x7fff001fef33 = t207;
    *(uint8_t*)0x7fff001fef32 = t208;
    *(uint8_t*)0x7fff001fef31 = t209;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t210;
    *(uint8_t*)0x7fff001fef66 = t211;
    *(uint8_t*)0x7fff001fef65 = t212;
    *(uint8_t*)0x7fff001fef64 = t213;
    *(uint8_t*)0x7fff001fef63 = t214;
    *(uint8_t*)0x7fff001fef62 = t215;
    *(uint8_t*)0x7fff001fef61 = t216;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t217;
    *(uint8_t*)0x7fff001fef7e = t218;
    *(uint8_t*)0x7fff001fef7d = t219;
    *(uint8_t*)0x7fff001fef7c = t220;
    *(uint8_t*)0x7fff001fef7b = t221;
    *(uint8_t*)0x7fff001fef7a = t222;
    *(uint8_t*)0x7fff001fef79 = t223;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t224;
    *(uint8_t*)0x7fff001fefbe = t225;
    *(uint8_t*)0x7fff001fefbd = t226;
    *(uint8_t*)0x7fff001fefbc = t227;
    *(uint8_t*)0x7fff001fefbb = t228;
    *(uint8_t*)0x7fff001fefba = t229;
    *(uint8_t*)0x7fff001fefb9 = t230;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e3a80: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801316db: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801316ec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180aa4800: push rbp
    *(uint8_t*)0x7fff001fee37 = t224;
    *(uint8_t*)0x7fff001fee36 = t225;
    *(uint8_t*)0x7fff001fee35 = t226;
    *(uint8_t*)0x7fff001fee34 = t227;
    *(uint8_t*)0x7fff001fee33 = t228;
    *(uint8_t*)0x7fff001fee32 = t229;
    *(uint8_t*)0x7fff001fee31 = t230;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180aa482f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb51608c02b579f1;

    // 0x180aa4832: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180aa4842: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfb51608c02b579f2;

    // 0x180aa484b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x180aa485b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6d03ab04b445fd58;

    // 0x180aa4861: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2868;

    // 0x180aa4877: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6d03ab04b445fd57;

    // 0x180aa487d: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180aa4887: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2906;

    // 0x180aa4895: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t231;
    *(uint8_t*)0x7fff001fed8e = t232;
    *(uint8_t*)0x7fff001fed8d = t233;
    *(uint8_t*)0x7fff001fed8c = t234;
    *(uint8_t*)0x7fff001fed8b = t235;
    *(uint8_t*)0x7fff001fed8a = t236;
    *(uint8_t*)0x7fff001fed89 = t237;
    *(uint64_t*)0x7fff001fed88 = v2881;

    // 0x180aa4931: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t238;
    *(uint8_t*)0x7fff001fedfe = t239;
    *(uint8_t*)0x7fff001fedfd = t240;
    *(uint8_t*)0x7fff001fedfc = t241;
    *(uint8_t*)0x7fff001fedfb = t242;
    *(uint8_t*)0x7fff001fedfa = t243;
    *(uint8_t*)0x7fff001fedf9 = t244;
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180aa4957: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t245;
    *(uint8_t*)0x7fff001fee0e = t246;
    *(uint8_t*)0x7fff001fee0d = t247;
    *(uint8_t*)0x7fff001fee0c = t248;
    *(uint8_t*)0x7fff001fee0b = t249;
    *(uint8_t*)0x7fff001fee0a = t250;
    *(uint8_t*)0x7fff001fee09 = t251;
    *(uint64_t*)0x7fff001fee08 = v3029;

    // 0x180aa4975: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3191;

    // 0x180aa49ca: cmp r15, rcx
    *(bytes<0>*)<sym> = t252;

    // 0x180aa49d5: and ecx, ebx
    *(bytes<0>*)<sym> = t253;

    // 0x180aa49d7: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t254;
    *(uint8_t*)0x7fff001fedee = t255;
    *(uint8_t*)0x7fff001feded = t256;
    *(uint8_t*)0x7fff001fedec = t257;
    *(uint8_t*)0x7fff001fedeb = t258;
    *(uint8_t*)0x7fff001fedea = t259;
    *(uint8_t*)0x7fff001fede9 = t260;
    *(uint64_t*)0x7fff001fede8 = v3310;

    // 0x180aa49ee: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t261;
    *(uint8_t*)0x7fff001fece6 = t262;
    *(uint8_t*)0x7fff001fece5 = t263;
    *(uint8_t*)0x7fff001fece4 = t264;
    *(uint8_t*)0x7fff001fece3 = t265;
    *(uint8_t*)0x7fff001fece2 = t266;
    *(uint8_t*)0x7fff001fece1 = t267;
    *(uint64_t*)0x7fff001fece0 = v3334;

    // 0x180aa49f9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd1;
    *(uint8_t*)0x7fff001fed86 = 0xc8;
    *(uint8_t*)0x7fff001fed85 = 0x57;
    *(uint8_t*)0x7fff001fed84 = 0x42;
    *(uint8_t*)0x7fff001fed83 = 0x9e;
    *(uint8_t*)0x7fff001fed82 = 0xea;
    *(uint8_t*)0x7fff001fed81 = 0x2;
    *(uint64_t*)0x7fff001fed80 = v3353;

    // 0x180aa4a05: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t268;
    *(uint8_t*)0x7fff001fed16 = t269;
    *(uint8_t*)0x7fff001fed15 = t270;
    *(uint8_t*)0x7fff001fed14 = t271;
    *(uint8_t*)0x7fff001fed13 = t272;
    *(uint8_t*)0x7fff001fed12 = t273;
    *(uint8_t*)0x7fff001fed11 = t274;
    *(uint64_t*)0x7fff001fed10 = v3366;

    // 0x180aa4a11: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t275;
    *(uint8_t*)0x7fff001fed06 = t276;
    *(uint8_t*)0x7fff001fed05 = t277;
    *(uint8_t*)0x7fff001fed04 = t278;
    *(uint8_t*)0x7fff001fed03 = t279;
    *(uint8_t*)0x7fff001fed02 = t280;
    *(uint8_t*)0x7fff001fed01 = t281;
    *(uint64_t*)0x7fff001fed00 = v3379;

    // 0x180aa4a30: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t282;
    *(uint8_t*)0x7fff001fecf6 = t283;
    *(uint8_t*)0x7fff001fecf5 = t284;
    *(uint8_t*)0x7fff001fecf4 = t285;
    *(uint8_t*)0x7fff001fecf3 = t286;
    *(uint8_t*)0x7fff001fecf2 = t287;
    *(uint8_t*)0x7fff001fecf1 = t288;
    *(uint64_t*)0x7fff001fecf0 = v3396;

    // 0x180aa4a3f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t289;
    *(uint8_t*)0x7fff001fecfe = t290;
    *(uint8_t*)0x7fff001fecfd = t291;
    *(uint8_t*)0x7fff001fecfc = t292;
    *(uint8_t*)0x7fff001fecfb = t293;
    *(uint8_t*)0x7fff001fecfa = t294;
    *(uint8_t*)0x7fff001fecf9 = t295;
    *(uint64_t*)0x7fff001fecf8 = v3409;

    // 0x180aa4a4e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t296;
    *(uint8_t*)0x7fff001fed9e = t297;
    *(uint8_t*)0x7fff001fed9d = t298;
    *(uint8_t*)0x7fff001fed9c = t299;
    *(uint8_t*)0x7fff001fed9b = t300;
    *(uint8_t*)0x7fff001fed9a = t301;
    *(uint8_t*)0x7fff001fed99 = t302;
    *(uint64_t*)0x7fff001fed98 = v3422;

    // 0x180aa4a5d: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3435;

    // 0x180aa4a6c: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t303;
    *(uint8_t*)0x7fff001fedae = t304;
    *(uint8_t*)0x7fff001fedad = t305;
    *(uint8_t*)0x7fff001fedac = t306;
    *(uint8_t*)0x7fff001fedab = t307;
    *(uint8_t*)0x7fff001fedaa = t308;
    *(uint8_t*)0x7fff001feda9 = t309;
    *(uint64_t*)0x7fff001feda8 = v3448;

    // 0x180aa4ae8: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t310;
    *(uint8_t*)0x7fff001fed0e = t311;
    *(uint8_t*)0x7fff001fed0d = t312;
    *(uint8_t*)0x7fff001fed0c = t313;
    *(uint8_t*)0x7fff001fed0b = t314;
    *(uint8_t*)0x7fff001fed0a = t315;
    *(uint8_t*)0x7fff001fed09 = t316;
    *(uint64_t*)0x7fff001fed08 = v3569;

    // 0x180aa4af9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xae;
    *(uint8_t*)0x7fff001fedf6 = 0x3d;
    *(uint8_t*)0x7fff001fedf5 = 0x78;
    *(uint8_t*)0x7fff001fedf4 = 0x28;
    *(uint8_t*)0x7fff001fedf3 = 0x38;
    *(uint8_t*)0x7fff001fedf2 = 0x68;
    *(uint8_t*)0x7fff001fedf1 = 0xb0;
    *(uint64_t*)0x7fff001fedf0 = v3592;

    // 0x180aa4b07: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3613;

    // 0x180aa4b0b: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3394;

    // 0x180aa4b26: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v3657;

    // 0x180aa4b3a: cmp r10d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x180aa4b42: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa4b4b: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x180aa4bbf: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x180aa4bc8: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180aa4bd4: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x180aa4bdc: mov dword ptr [rbp - 0x50], edx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180aa4be6: mov dword ptr [rbp - 0x58], r15d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180aa4bfa: mov dword ptr [rbp - 0x54], eax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x180aa4c02: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x180aa4c19: cmp r9, r14
    *(bytes<0>*)<sym> = 0xee9c66c5ea37b72c;

    // 0x180aa4c1f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4011;

    // 0x180aa4c37: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x180aa4c3e: mov r12d, r13d
    *(bytes<0>*)<sym> = t317;

    // 0x180aa4c41: and r12d, esi
    *(bytes<0>*)<sym> = t318;

    // 0x180aa4c44: lea r14d, [r13 + 8]
    *(bytes<0>*)<sym> = t319;

    // 0x180aa4c48: and r14d, esi
    *(bytes<0>*)<sym> = t320;

    // 0x180aa4c4e: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t321;
    *(uint8_t*)0x7fff001fed1e = t322;
    *(uint8_t*)0x7fff001fed1d = t323;
    *(uint8_t*)0x7fff001fed1c = t324;
    *(uint8_t*)0x7fff001fed1b = t325;
    *(uint8_t*)0x7fff001fed1a = t326;
    *(uint8_t*)0x7fff001fed19 = t327;
    *(uint64_t*)0x7fff001fed18 = v3832;

    // 0x180aa4c59: mov ecx, eax
    *(bytes<0>*)<sym> = t328;

    // 0x180aa4c5b: and ecx, esi
    *(bytes<0>*)<sym> = t329;

    // 0x180aa4c5d: cmp r14d, r12d
    *(bytes<0>*)<sym> = t330;

    // 0x180aa4c60: adc eax, 0
    *(bytes<0>*)<sym> = t331;

    // 0x180aa4c6a: mov word ptr [r8 + r12], r15w
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint16_t*)0x7fff001ff036 = 0x0;

    // 0x180aa4c79: and r8d, esi
    *(bytes<0>*)<sym> = t332;

    // 0x180aa4c83: cmp r8d, ecx
    *(bytes<0>*)<sym> = t333;

    // 0x180aa4c92: movzx eax, ax
    *(bytes<0>*)<sym> = t334;
    *(bytes<0>*)<sym> = t335;

    // 0x180aa4cbf: cmp edi, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x180aa4cd4: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa4d29: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xe8;
    *(uint8_t*)0x7fff001fed2e = 0x63;
    *(uint8_t*)0x7fff001fed2d = 0x3f;
    *(uint8_t*)0x7fff001fed2c = 0xde;
    *(uint8_t*)0x7fff001fed2b = 0xc5;
    *(uint8_t*)0x7fff001fed2a = 0x6e;
    *(uint8_t*)0x7fff001fed29 = 0xae;
    *(uint64_t*)0x7fff001fed28 = v4401;

    // 0x180aa4e01: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v4619;

    // 0x180aa4ef5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4901;

    // 0x180aa4f0d: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0xde;
    *(uint8_t*)0x7fff001fed3e = 0x7e;
    *(uint8_t*)0x7fff001fed3d = 0x9a;
    *(uint8_t*)0x7fff001fed3c = 0xfb;
    *(uint8_t*)0x7fff001fed3b = 0xf7;
    *(uint8_t*)0x7fff001fed3a = 0xdf;
    *(uint8_t*)0x7fff001fed39 = 0xfb;
    *(uint64_t*)0x7fff001fed38 = v4933;

    // 0x180aa4f24: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4750;

    // 0x180aa4f5f: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x4d;
    *(uint8_t*)0x7fff001fed46 = 0x46;
    *(uint8_t*)0x7fff001fed45 = 0x6;
    *(uint8_t*)0x7fff001fed44 = 0xa2;
    *(uint8_t*)0x7fff001fed43 = 0x52;
    *(uint8_t*)0x7fff001fed42 = 0x98;
    *(uint8_t*)0x7fff001fed41 = 0x9a;
    *(uint64_t*)0x7fff001fed40 = v5038;

    // 0x180aa4f98: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5102;

    // 0x180aa4fa6: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x8e;
    *(uint8_t*)0x7fff001fed36 = 0xa3;
    *(uint8_t*)0x7fff001fed35 = 0x8;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0xab;
    *(uint8_t*)0x7fff001fed32 = 0xd0;
    *(uint8_t*)0x7fff001fed31 = 0x37;
    *(uint64_t*)0x7fff001fed30 = v5131;

    // 0x180aa5035: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x95;
    *(uint8_t*)0x7fff001fed5e = 0x10;
    *(uint8_t*)0x7fff001fed5d = 0x30;
    *(uint8_t*)0x7fff001fed5c = 0x8c;
    *(uint8_t*)0x7fff001fed5b = 0xb1;
    *(uint8_t*)0x7fff001fed5a = 0xa1;
    *(uint8_t*)0x7fff001fed59 = 0x5c;
    *(uint64_t*)0x7fff001fed58 = v5300;

    // 0x180aa507b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x5e;
    *(uint8_t*)0x7fff001fed66 = 0xeb;
    *(uint8_t*)0x7fff001fed65 = 0xc7;
    *(uint8_t*)0x7fff001fed64 = 0x26;
    *(uint8_t*)0x7fff001fed63 = 0x30;
    *(uint8_t*)0x7fff001fed62 = 0x67;
    *(uint8_t*)0x7fff001fed61 = 0x34;
    *(uint64_t*)0x7fff001fed60 = v5382;

    // 0x180aa5089: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xf6;

    // 0x180aa50a4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5436;

    // 0x180aa50f8: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x59;
    *(uint8_t*)0x7fff001fed6e = 0x2b;
    *(uint8_t*)0x7fff001fed6d = 0xfa;
    *(uint8_t*)0x7fff001fed6c = 0xc1;
    *(uint8_t*)0x7fff001fed6b = 0xb6;
    *(uint8_t*)0x7fff001fed6a = 0x56;
    *(uint8_t*)0x7fff001fed69 = 0x6b;
    *(uint64_t*)0x7fff001fed68 = v5540;

    // 0x180aa5130: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5604;

    // 0x180aa513e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0xfc;
    *(uint8_t*)0x7fff001fed4e = 0x19;
    *(uint8_t*)0x7fff001fed4d = 0xe6;
    *(uint8_t*)0x7fff001fed4c = 0x1f;
    *(uint8_t*)0x7fff001fed4b = 0x3b;
    *(uint8_t*)0x7fff001fed4a = 0x72;
    *(uint8_t*)0x7fff001fed49 = 0x39;
    *(uint64_t*)0x7fff001fed48 = v5633;

    // 0x180aa5225: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5877;

    // 0x180aa5242: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5734;

    // 0x180aa5274: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4dfc715ea407ed0;

    // 0x180aa52e3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6062;

    // 0x180aa52ea: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t336;
    *(uint8_t*)0x7fff001fee16 = t337;
    *(uint8_t*)0x7fff001fee15 = t338;
    *(uint8_t*)0x7fff001fee14 = t339;
    *(uint8_t*)0x7fff001fee13 = t340;
    *(uint8_t*)0x7fff001fee12 = t341;
    *(uint8_t*)0x7fff001fee11 = t342;
    *(uint64_t*)0x7fff001fee10 = v6170;

    // 0x180aa536d: mov eax, r14d
    *(bytes<0>*)<sym> = t343;

    // 0x180aa5380: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6332;

    // 0x180aa5401: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t344;
    *(uint8_t*)0x7fff001fee46 = t345;
    *(uint8_t*)0x7fff001fee45 = t346;
    *(uint8_t*)0x7fff001fee44 = t347;
    *(uint8_t*)0x7fff001fee43 = t348;
    *(uint8_t*)0x7fff001fee42 = t349;
    *(uint8_t*)0x7fff001fee41 = t350;
    *(uint64_t*)0x7fff001fee40 = v6487;

    // 0x180aa5405: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v6289;

    // 0x180aa540a: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v6406;

    // 0x180aa5426: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t358;
    *(uint8_t*)0x7fff001feebe = t359;
    *(uint8_t*)0x7fff001feebd = t360;
    *(uint8_t*)0x7fff001feebc = t361;
    *(uint8_t*)0x7fff001feebb = t362;
    *(uint8_t*)0x7fff001feeba = t363;
    *(uint8_t*)0x7fff001feeb9 = t364;
    *(uint64_t*)0x7fff001feeb8 = v6551;

    // 0x180aa5470: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v6634;

    // 0x180aa54e3: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t365;
    *(uint8_t*)0x7fff001feee6 = t366;
    *(uint8_t*)0x7fff001feee5 = t367;
    *(uint8_t*)0x7fff001feee4 = t368;
    *(uint8_t*)0x7fff001feee3 = t369;
    *(uint8_t*)0x7fff001feee2 = t370;
    *(uint8_t*)0x7fff001feee1 = t371;
    *(uint64_t*)0x7fff001feee0 = v6763;

    // 0x180aa5512: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t372;
    *(uint8_t*)0x7fff001feefe = t373;
    *(uint8_t*)0x7fff001feefd = t374;
    *(uint8_t*)0x7fff001feefc = t375;
    *(uint8_t*)0x7fff001feefb = t376;
    *(uint8_t*)0x7fff001feefa = t377;
    *(uint8_t*)0x7fff001feef9 = t378;
    *(uint64_t*)0x7fff001feef8 = v6828;

    // 0x180aa5532: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t379;
    *(uint8_t*)0x7fff001fef0e = t380;
    *(uint8_t*)0x7fff001fef0d = t381;
    *(uint8_t*)0x7fff001fef0c = t382;
    *(uint8_t*)0x7fff001fef0b = t383;
    *(uint8_t*)0x7fff001fef0a = t384;
    *(uint8_t*)0x7fff001fef09 = t385;
    *(uint64_t*)0x7fff001fef08 = v6863;

    // 0x180aa556f: cmp dword ptr [rbp - 0x64], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa557c: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180aa55ac: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7064;

    // 0x180aa5617: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7171;

    // 0x1803d0d56: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0d5b;

    // 0x1803d0d63: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1803d0d68;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t386;
    *(uint8_t*)0x7fff001feff6 = t387;
    *(uint8_t*)0x7fff001feff5 = t388;
    *(uint8_t*)0x7fff001feff4 = t389;
    *(uint8_t*)0x7fff001feff3 = t390;
    *(uint8_t*)0x7fff001feff2 = t391;
    *(uint8_t*)0x7fff001feff1 = t392;
    *(uint64_t*)0x7fff001feff0 = v7404;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t393;
    *(uint8_t*)0x7fff001fefee = t394;
    *(uint8_t*)0x7fff001fefed = t395;
    *(uint8_t*)0x7fff001fefec = t396;
    *(uint8_t*)0x7fff001fefeb = t397;
    *(uint8_t*)0x7fff001fefea = t398;
    *(uint8_t*)0x7fff001fefe9 = t399;
    *(uint64_t*)0x7fff001fefe8 = v7408;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t400;
    *(uint8_t*)0x7fff001fefe6 = t401;
    *(uint8_t*)0x7fff001fefe5 = t402;
    *(uint8_t*)0x7fff001fefe4 = t403;
    *(uint8_t*)0x7fff001fefe3 = t404;
    *(uint8_t*)0x7fff001fefe2 = t405;
    *(uint8_t*)0x7fff001fefe1 = t406;
    *(uint64_t*)0x7fff001fefe0 = v7428;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7418;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = t407;
    *(uint8_t*)0x7fff001fefd6 = t408;
    *(uint8_t*)0x7fff001fefd5 = t409;
    *(uint8_t*)0x7fff001fefd4 = t410;
    *(uint8_t*)0x7fff001fefd3 = t411;
    *(uint8_t*)0x7fff001fefd2 = t412;
    *(uint8_t*)0x7fff001fefd1 = t413;
    *(uint64_t*)0x7fff001fefd0 = v7424;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t414;
    *(uint8_t*)0x7fff001fefce = t415;
    *(uint8_t*)0x7fff001fefcd = t416;
    *(uint8_t*)0x7fff001fefcc = t417;
    *(uint8_t*)0x7fff001fefcb = t418;
    *(uint8_t*)0x7fff001fefca = t419;
    *(uint8_t*)0x7fff001fefc9 = t420;
    *(uint64_t*)0x7fff001fefc8 = v7382;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t421;
    *(uint8_t*)0x7fff001fefc6 = t422;
    *(uint8_t*)0x7fff001fefc5 = t423;
    *(uint8_t*)0x7fff001fefc4 = t424;
    *(uint8_t*)0x7fff001fefc3 = t425;
    *(uint8_t*)0x7fff001fefc2 = t426;
    *(uint8_t*)0x7fff001fefc1 = t427;
    *(uint64_t*)0x7fff001fefc0 = v7438;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
    *(uint64_t*)0x7fff001fefb8 = v7416;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v7570;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v7570;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7564;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7669;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v7566;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffe;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7688;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t437;
    *(uint8_t*)0x7fff001fefa6 = t438;
    *(uint8_t*)0x7fff001fefa5 = t439;
    *(uint8_t*)0x7fff001fefa4 = t440;
    *(uint8_t*)0x7fff001fefa3 = t441;
    *(uint8_t*)0x7fff001fefa2 = t442;
    *(uint8_t*)0x7fff001fefa1 = t443;
    *(uint64_t*)0x7fff001fefa0 = v7410;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xb0298e54db68072d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0xb0298e54db68072f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;
```
