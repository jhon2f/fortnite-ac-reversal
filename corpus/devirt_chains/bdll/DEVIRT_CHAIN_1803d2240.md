# Devirtualized pseudocode — chain bdll_1803d2240

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2240` |
| seed | `0xabcf2ee77220c774` |
| insns_emulated | `3234` |
| expected_insns | `622` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x889c5c78d2f26826` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 634 |
| raw mem_writes | 6040 |
| stmts after lifting | 1728 |
| constant-only writes before fold | 910 |
| constant-only writes after fold  | 910 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 431 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.78 |

## Final register state (meta.final_regs)

```
   rax = 0x6029de05e637948f
   rcx = 0xba0e0653fdcb1118
   rdx = 0x28
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x889c5c78d2f26828
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = (v2822 >> 0x1e)
    t4 = concat(0x0, ((v2842 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2850)
    t6 = (v2859 << 0x1e)
    t7 = (v2815 | v2861)
    t8 = (v2875 >> 0x3c)
    t9 = concat(extract<63:8>(v2851), ((v2889 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2842 == 1) ? 0x1 : 0x0) & ((v2889 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2842 == 1) ? 0x1 : 0x0) & ((v2889 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2877)))
   t12 = zext<?>(v2909)
   t13 = (v2910 << 0x3c)
   t14 = (v2919 & v2868)
   t15 = (v2921 | v2912)
   t16 = (v3015 - v2928)
   t17 = (v3044 ^ v3040)
   t18 = (v3046 * v3040)
   t19 = (v3057 >> 0x3c)
   t20 = (v3066 >> 0x20)
   t21 = (v3068 >> (zext<64>(extract<7:0>(v3059)) & 0x3f))
   t22 = (v3075 ^ v3053)
   t23 = (v3091 ^ v3089)
   t24 = (v3095 * v3089)
   t25 = (v3106 >> 0x3c)
   t26 = (v3115 >> 0x20)
   t27 = (v3117 >> (zext<64>(extract<7:0>(v3108)) & 0x3f))
   t28 = (v3082 * v3040)
   t29 = (v3124 ^ v3102)
   t30 = (v3135 * v3089)
   t31 = (v3131 ^ v3142)
   t32 = (v3155 ^ v3153)
   t33 = (v3168 * v3153)
   t34 = (v3179 >> 0x3c)
   t35 = (v3188 >> 0x20)
   t36 = (v3190 >> (zext<64>(extract<7:0>(v3181)) & 0x3f))
   t37 = (v3204 ^ v3146)
   t38 = (v3197 ^ v3175)
   t39 = (v3213 * v3153)
   t40 = (v3220 ^ v3142)
   t41 = (v3231 ^ v3224)
   t42 = (v3233 | v3206)
   t43 = (v3249 ^ v3247)
   t44 = (v3251 * v3247)
   t45 = (v3262 >> 0x3c)
   t46 = (v3271 >> 0x20)
   t47 = (v3273 >> (zext<64>(extract<7:0>(v3264)) & 0x3f))
   t48 = (v3280 ^ v3258)
   t49 = (v3287 * v3247)
   t50 = (v3314 ^ v3142)
   t51 = (v3325 ^ v3318)
   t52 = (v3327 | v3240)
   t53 = concat(0x0, ((v3339 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v3347)
   t55 = (v3368 ^ v3366)
   t56 = (v3370 * v3366)
   t57 = (v3381 >> 0x3c)
   t58 = (v3390 >> 0x20)
   t59 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t60 = (v3408 ^ v3406)
   t61 = (v3410 * v3406)
   t62 = (v3421 >> 0x3c)
   t63 = (v3443 >> 0x20)
   t64 = (v3445 >> (zext<64>(extract<7:0>(v3423)) & 0x3f))
   t65 = (v3399 ^ v3377)
   t66 = (v3459 * v3366)
   t67 = (v3452 ^ v3417)
   t68 = (v3470 * v3406)
   t69 = (v3466 ^ v3477)
   t70 = (v3488 ^ v3481)
   t71 = (v3510 ^ v3497)
   t72 = (v3512 * v3497)
   t73 = (v3523 >> 0x3c)
   t74 = (v3532 >> 0x20)
   t75 = (v3534 >> (zext<64>(extract<7:0>(v3525)) & 0x3f))
   t76 = (v3541 ^ v3519)
   t77 = (v3548 * v3497)
   t78 = (v3555 ^ v3477)
   t79 = (v3566 ^ v3559)
   t80 = (v3568 | v3490)
   t81 = concat(0xcdc744eb2ab4c4, ((v3589 == 1) ? 0x1 : 0x0))
   t82 = (v3595 ^ v3593)
   t83 = (v3597 * v3593)
   t84 = (v3608 >> 0x3c)
   t85 = (v3617 >> 0x20)
   t86 = (v3619 >> (zext<64>(extract<7:0>(v3610)) & 0x3f))
   t87 = (v3626 ^ v3604)
   t88 = (v3633 * v3593)
   t89 = (v3640 ^ v3477)
   t90 = concat(0x0, ((v3666 == 1) ? 0x1 : 0x0))
   t91 = (v4121 | v4123)
   t92 = (v4143 * v4125)
   t93 = (v4149 + v4145)
   t94 = (v4151 * v2398)
   t95 = (v4636 * v4634)
   t96 = (v4638 + v4642)
   t97 = (v4642 ^ v4663)
   t98 = (v4665 * v4663)
   t99 = (v4676 >> 0x3c)
  t100 = (v4685 >> 0x20)
  t101 = (v4687 >> (zext<64>(extract<7:0>(v4678)) & 0x3f))
  t102 = (v4694 ^ v4672)
  t103 = (v4701 * v4663)
  t104 = (v4708 ^ v3142)
  t105 = (v4712 - v4737)
  t106 = (v4760 + v4752)
  t107 = (v4762 * v3348)
  t108 = (v4737 + v4770)
  t109 = (v4782 - v4774)
  t110 = (v4794 ^ v4792)
  t111 = (v4796 * v4792)
  t112 = (v4807 >> 0x3c)
  t113 = (v4816 >> 0x20)
  t114 = (v4818 >> (zext<64>(extract<7:0>(v4809)) & 0x3f))
  t115 = (v4825 ^ v4803)
  t116 = (v4836 * v4792)
  t117 = (v4843 ^ v3477)
  t118 = (v4854 + v4847)
  t119 = (v4847 - v4774)
  t120 = (v4880 + v4872)
  t121 = (v4896 - v4774)
  t122 = (v4965 - v4774)
  t123 = (v5010 + v5002)
  t124 = (v5041 + v4770)
  t125 = (v5073 + v5065)
  t126 = (v5110 ^ v5165)
  t127 = (v5174 - v5167)
  t128 = (v5176 * v5207)
  t129 = (v5216 + v5167)
  t130 = (v5252 * v5254)
  t131 = (v5260 * v5254)
  t132 = (v5256 + v5275)
  t133 = (v5267 - v5275)
  t134 = (v5287 * v4103)
  t135 = (v5295 + v5279)
  t136 = (v5318 - v5120)
  t137 = (v5328 + v5320)
  t138 = (v5330 * v5207)
  t139 = (v5391 - v5165)
  t140 = (v5464 * v4125)
  t141 = (v5486 + v5472)
  t142 = (v5639 * v3348)
  t143 = (v5633 - v5647)
  t144 = (v5659 + v5651)
  t145 = (v5681 + v5673)
  t146 = (v5695 + v5647)
  t147 = (v5727 + v5719)
  t148 = (v5729 + v5089)
  t149 = zext<?>(v5955)
  t150 = (v5962 * v5960)
  t151 = (v5968 >> 0x20)
  t152 = (v5977 >> 0x3c)
  t153 = (v5970 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
  t154 = (v5986 ^ v5964)
  t155 = (v5993 * v5960)
  t156 = (v6000 ^ v5777)
  t157 = (0x28 + v5958)
  t158 = (v6013 * v6004)
  t159 = (v6019 ^ v5777)
  t160 = (v6021 ^ v6015)
  t161 = (v6035 * v6004)
  t162 = (v6041 - v6037)
  t163 = extract<63:56>(v2059)
  t164 = extract<55:48>(v2059)
  t165 = extract<47:40>(v2059)
  t166 = extract<39:32>(v2059)
  t167 = extract<31:24>(v2059)
  t168 = extract<23:16>(v2059)
  t169 = extract<15:8>(v2059)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2048)
  t185 = extract<55:48>(v2048)
  t186 = extract<47:40>(v2048)
  t187 = extract<39:32>(v2048)
  t188 = extract<31:24>(v2048)
  t189 = extract<23:16>(v2048)
  t190 = extract<15:8>(v2048)
  t191 = extract<63:56>(v2049)
  t192 = extract<55:48>(v2049)
  t193 = extract<47:40>(v2049)
  t194 = extract<39:32>(v2049)
  t195 = extract<31:24>(v2049)
  t196 = extract<23:16>(v2049)
  t197 = extract<15:8>(v2049)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2054)
  t206 = extract<55:48>(v2054)
  t207 = extract<47:40>(v2054)
  t208 = extract<39:32>(v2054)
  t209 = extract<31:24>(v2054)
  t210 = extract<23:16>(v2054)
  t211 = extract<15:8>(v2054)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2247)
  t220 = extract<55:48>(v2247)
  t221 = extract<47:40>(v2247)
  t222 = extract<39:32>(v2247)
  t223 = extract<31:24>(v2247)
  t224 = extract<23:16>(v2247)
  t225 = extract<15:8>(v2247)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2053)
  t234 = extract<55:48>(v2053)
  t235 = extract<47:40>(v2053)
  t236 = extract<39:32>(v2053)
  t237 = extract<31:24>(v2053)
  t238 = extract<23:16>(v2053)
  t239 = extract<15:8>(v2053)
  t240 = extract<63:56>(v2057)
  t241 = extract<55:48>(v2057)
  t242 = extract<47:40>(v2057)
  t243 = extract<39:32>(v2057)
  t244 = extract<31:24>(v2057)
  t245 = extract<23:16>(v2057)
  t246 = extract<15:8>(v2057)
  t247 = extract<31:0>((v2805 + v2809))
  t248 = (v2811 & 0x3fffffff)
  t249 = (v2814 - 0xe0)
  t250 = (extract<31:0>(v2826) + extract<31:0>(v2848))
  t251 = (v2850 & 0x3fffffff)
  t252 = ((((v2842 == 1) ? 0x1 : 0x0) & ((v2889 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2877))
  t253 = zext<?>(v2908)
  t254 = extract<63:56>(v2928)
  t255 = extract<55:48>(v2928)
  t256 = extract<47:40>(v2928)
  t257 = extract<39:32>(v2928)
  t258 = extract<31:24>(v2928)
  t259 = extract<23:16>(v2928)
  t260 = extract<15:8>(v2928)
  t261 = extract<63:56>(v3093)
  t262 = extract<55:48>(v3093)
  t263 = extract<47:40>(v3093)
  t264 = extract<39:32>(v3093)
  t265 = extract<31:24>(v3093)
  t266 = extract<23:16>(v3093)
  t267 = extract<15:8>(v3093)
  t268 = (extract<31:0>(v3345) & 0x1)
  t269 = extract<63:56>(v3348)
  t270 = extract<55:48>(v3348)
  t271 = extract<47:40>(v3348)
  t272 = extract<39:32>(v3348)
  t273 = extract<31:24>(v3347)
  t274 = extract<23:16>(v3347)
  t275 = extract<15:8>(v3347)
  t276 = extract<63:56>(v3341)
  t277 = extract<55:48>(v3341)
  t278 = extract<47:40>(v3341)
  t279 = extract<39:32>(v3341)
  t280 = extract<31:24>(v3341)
  t281 = extract<23:16>(v3341)
  t282 = extract<15:8>(v3341)
  t283 = (v3651 - v3658)
  t284 = extract<63:56>(v4103)
  t285 = extract<55:48>(v4103)
  t286 = extract<47:40>(v4103)
  t287 = extract<39:32>(v4103)
  t288 = extract<63:56>(v4125)
  t289 = extract<55:48>(v4125)
  t290 = extract<47:40>(v4125)
  t291 = extract<39:32>(v4125)
  t292 = extract<31:24>(v4125)
  t293 = extract<23:16>(v4125)
  t294 = extract<15:8>(v4125)
  t295 = extract<63:56>(v4161)
  t296 = extract<55:48>(v4161)
  t297 = extract<47:40>(v4161)
  t298 = extract<39:32>(v4161)
  t299 = extract<31:24>(v4161)
  t300 = extract<23:16>(v4161)
  t301 = extract<15:8>(v4161)
  t302 = extract<63:56>(v4189)
  t303 = extract<55:48>(v4189)
  t304 = extract<47:40>(v4189)
  t305 = extract<39:32>(v4189)
  t306 = extract<31:24>(v4189)
  t307 = extract<23:16>(v4189)
  t308 = extract<15:8>(v4189)
  t309 = extract<63:56>(v4215)
  t310 = extract<55:48>(v4215)
  t311 = extract<47:40>(v4215)
  t312 = extract<39:32>(v4215)
  t313 = extract<31:24>(v4215)
  t314 = extract<23:16>(v4215)
  t315 = extract<15:8>(v4215)
  t316 = extract<63:56>(v4230)
  t317 = extract<55:48>(v4230)
  t318 = extract<47:40>(v4230)
  t319 = extract<39:32>(v4230)
  t320 = extract<31:24>(v4230)
  t321 = extract<23:16>(v4230)
  t322 = extract<15:8>(v4230)
  t323 = extract<63:56>(v4228)
  t324 = extract<55:48>(v4228)
  t325 = extract<47:40>(v4228)
  t326 = extract<39:32>(v4228)
  t327 = extract<31:24>(v4228)
  t328 = extract<23:16>(v4228)
  t329 = extract<15:8>(v4228)
  t330 = extract<63:56>(v4644)
  t331 = extract<55:48>(v4644)
  t332 = extract<47:40>(v4644)
  t333 = extract<39:32>(v4644)
  t334 = extract<31:24>(v4644)
  t335 = extract<23:16>(v4644)
  t336 = extract<15:8>(v4644)
  t337 = extract<63:56>(v5089)
  t338 = extract<55:48>(v5089)
  t339 = extract<47:40>(v5089)
  t340 = extract<39:32>(v5089)
  t341 = extract<31:24>(v5089)
  t342 = extract<23:16>(v5089)
  t343 = extract<15:8>(v5089)
  t344 = extract<63:56>(v5220)
  t345 = extract<55:48>(v5220)
  t346 = extract<47:40>(v5220)
  t347 = extract<39:32>(v5220)
  t348 = extract<31:24>(v5220)
  t349 = extract<23:16>(v5220)
  t350 = extract<15:8>(v5220)
  t351 = extract<63:56>(v5299)
  t352 = extract<55:48>(v5299)
  t353 = extract<47:40>(v5299)
  t354 = extract<39:32>(v5299)
  t355 = extract<31:24>(v5299)
  t356 = extract<23:16>(v5299)
  t357 = extract<15:8>(v5299)
  t358 = extract<63:56>(v5352)
  t359 = extract<55:48>(v5352)
  t360 = extract<47:40>(v5352)
  t361 = extract<39:32>(v5352)
  t362 = extract<31:24>(v5352)
  t363 = extract<23:16>(v5352)
  t364 = extract<15:8>(v5352)
  t365 = extract<63:56>(v5371)
  t366 = extract<55:48>(v5371)
  t367 = extract<47:40>(v5371)
  t368 = extract<39:32>(v5371)
  t369 = extract<31:24>(v5371)
  t370 = extract<23:16>(v5371)
  t371 = extract<15:8>(v5371)
  t372 = extract<63:56>(v5407)
  t373 = extract<55:48>(v5407)
  t374 = extract<47:40>(v5407)
  t375 = extract<39:32>(v5407)
  t376 = extract<31:24>(v5407)
  t377 = extract<23:16>(v5407)
  t378 = extract<15:8>(v5407)
  t379 = extract<63:56>(v5494)
  t380 = extract<55:48>(v5494)
  t381 = extract<47:40>(v5494)
  t382 = extract<39:32>(v5494)
  t383 = extract<31:24>(v5494)
  t384 = extract<23:16>(v5494)
  t385 = extract<15:8>(v5494)
  t386 = extract<63:56>(v5793)
  t387 = extract<55:48>(v5793)
  t388 = extract<47:40>(v5793)
  t389 = extract<39:32>(v5793)
  t390 = extract<31:24>(v5793)
  t391 = extract<23:16>(v5793)
  t392 = extract<15:8>(v5793)
  t393 = extract<63:56>(v5797)
  t394 = extract<55:48>(v5797)
  t395 = extract<47:40>(v5797)
  t396 = extract<39:32>(v5797)
  t397 = extract<31:24>(v5797)
  t398 = extract<23:16>(v5797)
  t399 = extract<15:8>(v5797)
  t400 = extract<63:56>(v5817)
  t401 = extract<55:48>(v5817)
  t402 = extract<47:40>(v5817)
  t403 = extract<39:32>(v5817)
  t404 = extract<31:24>(v5817)
  t405 = extract<23:16>(v5817)
  t406 = extract<15:8>(v5817)
  t407 = extract<63:56>(v5813)
  t408 = extract<55:48>(v5813)
  t409 = extract<47:40>(v5813)
  t410 = extract<39:32>(v5813)
  t411 = extract<31:24>(v5813)
  t412 = extract<23:16>(v5813)
  t413 = extract<15:8>(v5813)
  t414 = extract<63:56>(v5771)
  t415 = extract<55:48>(v5771)
  t416 = extract<47:40>(v5771)
  t417 = extract<39:32>(v5771)
  t418 = extract<31:24>(v5771)
  t419 = extract<23:16>(v5771)
  t420 = extract<15:8>(v5771)
  t421 = extract<63:56>(v5827)
  t422 = extract<55:48>(v5827)
  t423 = extract<47:40>(v5827)
  t424 = extract<39:32>(v5827)
  t425 = extract<31:24>(v5827)
  t426 = extract<23:16>(v5827)
  t427 = extract<15:8>(v5827)
  t428 = extract<63:56>(v5805)
  t429 = extract<55:48>(v5805)
  t430 = extract<47:40>(v5805)
  t431 = extract<39:32>(v5805)
  t432 = extract<31:24>(v5805)
  t433 = extract<23:16>(v5805)
  t434 = extract<15:8>(v5805)
  t435 = extract<31:0>(v5787)
  t436 = extract<7:0>(v6037)
  t437 = (0x2 * extract<7:0>(v6037))
  t438 = (0x3 * extract<7:0>(v6037))
  t439 = (0x4 * extract<7:0>(v6037))
  t440 = (0x5 * extract<7:0>(v6037))
  t441 = (0x6 * extract<7:0>(v6037))
  t442 = (0x7 * extract<7:0>(v6037))
  t443 = (0x8 * extract<7:0>(v6037))
  t444 = (0x9 * extract<7:0>(v6037))
  t445 = (0xa * extract<7:0>(v6037))
  t446 = (0xb * extract<7:0>(v6037))
  t447 = (0xc * extract<7:0>(v6037))
  t448 = (0xd * extract<7:0>(v6037))
  t449 = (0xe * extract<7:0>(v6037))
  t450 = (0xf * extract<7:0>(v6037))
  t451 = (0x10 * extract<7:0>(v6037))
  t452 = (0x11 * extract<7:0>(v6037))
  t453 = (0x12 * extract<7:0>(v6037))
  t454 = (0x13 * extract<7:0>(v6037))
  t455 = (0x14 * extract<7:0>(v6037))
  t456 = (0x15 * extract<7:0>(v6037))
  t457 = (0x16 * extract<7:0>(v6037))
  t458 = (0x17 * extract<7:0>(v6037))
  t459 = (0x18 * extract<7:0>(v6037))
  t460 = (0x19 * extract<7:0>(v6037))
  t461 = (0x1a * extract<7:0>(v6037))
  t462 = (0x1b * extract<7:0>(v6037))
  t463 = (0x1c * extract<7:0>(v6037))
  t464 = (0x1d * extract<7:0>(v6037))
  t465 = (0x1e * extract<7:0>(v6037))
  t466 = (0x1f * extract<7:0>(v6037))
  t467 = (0x20 * extract<7:0>(v6037))
  t468 = (0x21 * extract<7:0>(v6037))
  t469 = (0x22 * extract<7:0>(v6037))
  t470 = (0x23 * extract<7:0>(v6037))
  t471 = (0x24 * extract<7:0>(v6037))
  t472 = (0x25 * extract<7:0>(v6037))
  t473 = (0x26 * extract<7:0>(v6037))
  t474 = (0x27 * extract<7:0>(v6037))
  t475 = (0x28 * extract<7:0>(v6037))
  t476 = (0x29 * extract<7:0>(v6037))
  t477 = (0x2a * extract<7:0>(v6037))
  t478 = (0x2b * extract<7:0>(v6037))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1811b8dae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e6a04f: mov rbp, rsp
    rbp = v2783;

    // 0x180e6a059: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180e6a05e: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x180e6a06b: lea ecx, [rsi + rax]
    rcx = t1;

    // 0x180e6a06e: and ecx, 0x3fffffff
    rcx = t2;

    // 0x180e6a074: mov rdx, rsi
    rdx = v2805;

    // 0x180e6a077: mov r8, rsi
    r8 = v2805;

    // 0x180e6a07a: shr rdx, 0x1e
    rdx = t3;

    // 0x180e6a082: setb sil
    rsi = t4;

    // 0x180e6a086: add edx, esi
    rdx = t5;

    // 0x180e6a088: mov rax, rdx
    rax = v2851;

    // 0x180e6a08b: shl rax, 0x1e
    rax = t6;

    // 0x180e6a08f: or rcx, rax
    rcx = t7;

    // 0x180e6a092: mov rax, r8
    rax = v2824;

    // 0x180e6a095: shr rax, 0x3c
    rax = t8;

    // 0x180e6a09f: sete dl
    rdx = t9;

    // 0x180e6a0a2: and sil, dl
    rsi = t10;

    // 0x180e6a0a5: add sil, al
    rsi = t11;

    // 0x180e6a0a8: movzx edx, sil
    rdx = t12;

    // 0x180e6a0ac: shl rdx, 0x3c
    rdx = t13;

    // 0x180e6a0ba: and rax, rcx
    rax = t14;

    // 0x180e6a0bd: or rax, rdx
    rax = t15;

    // 0x180e6a0ce: mov rdx, rdi
    rdx = v2807;

    // 0x180e6a0f8: mov r15, rdx
    r15 = v2948;

    // 0x180e6a117: sub rdx, rax
    rdx = t16;

    // 0x180e6a12c: mov rbx, r8
    rbx = v2824;

    // 0x180e6a12f: mov r10, r8
    r10 = v2824;

    // 0x180e6a132: xor r10, r9
    r10 = t17;

    // 0x180e6a135: imul r10, r9
    r10 = t18;

    // 0x180e6a139: mov rcx, r10
    rcx = v3053;

    // 0x180e6a13c: shr rcx, 0x3c
    rcx = t19;

    // 0x180e6a140: mov r8, r10
    r8 = v3053;

    // 0x180e6a143: shr r8, 0x20
    r8 = t20;

    // 0x180e6a147: shr r8, cl
    r8 = t21;

    // 0x180e6a14a: xor r8, r10
    r8 = t22;

    // 0x180e6a157: mov r11, rbx
    r11 = v3042;

    // 0x180e6a15a: mov rax, rbx
    rax = v3042;

    // 0x180e6a15d: xor r11, r10
    r11 = t23;

    // 0x180e6a160: imul r11, r10
    r11 = t24;

    // 0x180e6a164: mov rcx, r11
    rcx = v3102;

    // 0x180e6a167: shr rcx, 0x3c
    rcx = t25;

    // 0x180e6a16b: mov rbx, r11
    rbx = v3102;

    // 0x180e6a16e: shr rbx, 0x20
    rbx = t26;

    // 0x180e6a172: shr rbx, cl
    rbx = t27;

    // 0x180e6a175: imul r8, r9
    r8 = t28;

    // 0x180e6a179: xor rbx, r11
    rbx = t29;

    // 0x180e6a17c: imul rbx, r10
    rbx = t30;

    // 0x180e6a180: xor r8, rbx
    r8 = t31;

    // 0x180e6a18d: mov r10, rax
    r10 = v3093;

    // 0x180e6a194: xor r10, r9
    r10 = t32;

    // 0x180e6a197: imul r10, r9
    r10 = t33;

    // 0x180e6a19b: mov rcx, r10
    rcx = v3175;

    // 0x180e6a19e: shr rcx, 0x3c
    rcx = t34;

    // 0x180e6a1a2: mov r11, r10
    r11 = v3175;

    // 0x180e6a1a5: shr r11, 0x20
    r11 = t35;

    // 0x180e6a1a9: shr r11, cl
    r11 = t36;

    // 0x180e6a1b6: xor rcx, r8
    rcx = t37;

    // 0x180e6a1b9: xor r11, r10
    r11 = t38;

    // 0x180e6a1bc: imul r11, r9
    r11 = t39;

    // 0x180e6a1c0: xor r11, rbx
    r11 = t40;

    // 0x180e6a1cd: xor r8, r11
    r8 = t41;

    // 0x180e6a1d0: or r8, rcx
    r8 = t42;

    // 0x180e6a1dd: mov r10, rax
    r10 = v3093;

    // 0x180e6a1e0: xor r10, r9
    r10 = t43;

    // 0x180e6a1e3: imul r10, r9
    r10 = t44;

    // 0x180e6a1e7: mov rcx, r10
    rcx = v3258;

    // 0x180e6a1ea: shr rcx, 0x3c
    rcx = t45;

    // 0x180e6a1ee: mov r11, r10
    r11 = v3258;

    // 0x180e6a1f1: shr r11, 0x20
    r11 = t46;

    // 0x180e6a1f5: shr r11, cl
    r11 = t47;

    // 0x180e6a1f8: xor r11, r10
    r11 = t48;

    // 0x180e6a204: imul r11, r9
    r11 = t49;

    // 0x180e6a208: xor r11, rbx
    r11 = t50;

    // 0x180e6a215: xor rcx, r11
    rcx = t51;

    // 0x180e6a218: or rcx, r8
    rcx = t52;

    // 0x180e6a21b: mov r10, qword ptr [r12 + 0x80]
    r10 = v2049;

    // 0x180e6a228: sete cl
    rcx = t53;

    // 0x180e6a22b: and ecx, edi
    rcx = t54;

    // 0x180e6a23b: mov r9, r10
    r9 = v3341;

    // 0x180e6a23e: xor r9, r8
    r9 = t55;

    // 0x180e6a241: imul r9, r8
    r9 = t56;

    // 0x180e6a245: mov rcx, r9
    rcx = v3377;

    // 0x180e6a248: shr rcx, 0x3c
    rcx = t57;

    // 0x180e6a24c: mov rdi, r9
    rdi = v3377;

    // 0x180e6a24f: shr rdi, 0x20
    rdi = t58;

    // 0x180e6a253: shr rdi, cl
    rdi = t59;

    // 0x180e6a260: mov r14, r10
    r14 = v3341;

    // 0x180e6a263: xor r14, r11
    r14 = t60;

    // 0x180e6a266: imul r14, r11
    r14 = t61;

    // 0x180e6a26a: mov rcx, r14
    rcx = v3417;

    // 0x180e6a26d: shr rcx, 0x3c
    rcx = t62;

    // 0x180e6a271: mov rax, r12
    rax = v2673;

    // 0x180e6a278: mov r12, r14
    r12 = v3417;

    // 0x180e6a27b: shr r12, 0x20
    r12 = t63;

    // 0x180e6a27f: shr r12, cl
    r12 = t64;

    // 0x180e6a282: xor rdi, r9
    rdi = t65;

    // 0x180e6a285: imul rdi, r8
    rdi = t66;

    // 0x180e6a289: xor r12, r14
    r12 = t67;

    // 0x180e6a28c: imul r12, r11
    r12 = t68;

    // 0x180e6a290: xor rdi, r12
    rdi = t69;

    // 0x180e6a29d: xor r8, rdi
    r8 = t70;

    // 0x180e6a2ae: mov r9, r10
    r9 = v3341;

    // 0x180e6a2b1: xor r9, rdi
    r9 = t71;

    // 0x180e6a2b4: imul r9, rdi
    r9 = t72;

    // 0x180e6a2b8: mov rcx, r9
    rcx = v3519;

    // 0x180e6a2bb: shr rcx, 0x3c
    rcx = t73;

    // 0x180e6a2bf: mov r11, r9
    r11 = v3519;

    // 0x180e6a2c2: shr r11, 0x20
    r11 = t74;

    // 0x180e6a2c6: shr r11, cl
    r11 = t75;

    // 0x180e6a2c9: xor r11, r9
    r11 = t76;

    // 0x180e6a2cc: imul r11, rdi
    r11 = t77;

    // 0x180e6a2d0: xor r11, r12
    r11 = t78;

    // 0x180e6a2dd: xor rcx, r11
    rcx = t79;

    // 0x180e6a2e6: or rcx, r8
    rcx = t80;

    // 0x180e6a2e9: sete dil
    rdi = t81;

    // 0x180e6a2f7: mov r11, r10
    r11 = v3341;

    // 0x180e6a2fa: xor r11, r8
    r11 = t82;

    // 0x180e6a2fd: imul r11, r8
    r11 = t83;

    // 0x180e6a301: mov rcx, r11
    rcx = v3604;

    // 0x180e6a304: shr rcx, 0x3c
    rcx = t84;

    // 0x180e6a308: mov r14, r11
    r14 = v3604;

    // 0x180e6a30b: shr r14, 0x20
    r14 = t85;

    // 0x180e6a30f: shr r14, cl
    r14 = t86;

    // 0x180e6a312: xor r14, r11
    r14 = t87;

    // 0x180e6a315: imul r14, r8
    r14 = t88;

    // 0x180e6a31c: xor r14, r12
    r14 = t89;

    // 0x180e6a331: sete sil
    rsi = t90;

    // 0x180e6a33b: mov r14, rsi
    r14 = v3674;

    // 0x180e6a34c: mov r10, r15
    r10 = v2989;

    // 0x180e6a35d: mov rdx, qword ptr [rax + 0x198]
    rdx = v2729;

    // 0x180e6a36e: mov r8, rdx
    r8 = v3719;

    // 0x180e6a378: mov rcx, r8
    rcx = v3732;

    // 0x180e6a37f: mov rax, r8
    rax = v3732;

    // 0x180e6a393: mov r15, rdx
    r15 = v3719;

    // 0x180e6a39d: mov rcx, r15
    rcx = v3772;

    // 0x180e6a3a4: mov r13, r15
    r13 = v3772;

    // 0x180e6a3d6: mov r11, rdx
    r11 = v3719;

    // 0x180e6a3e4: mov rcx, r11
    rcx = v3861;

    // 0x180e6a3eb: mov r15, r11
    r15 = v3861;

    // 0x180e6a431: mov rcx, rdx
    rcx = v3955;

    // 0x180e6a438: mov r15, rdx
    r15 = v3955;

    // 0x180e6a43f: shr r15, cl
    r15 = v3970;

    // 0x180e6a476: or r14, rcx
    r14 = v4043;

    // 0x180e6a488: mov rsi, rcx
    rsi = v4074;

    // 0x180e6a48b: or rsi, qword ptr [rbp - 8]
    rsi = v3348;

    // 0x180e6a48f: or rsi, r14
    rsi = v4089;

    // 0x180e6a492: or rsi, rax
    rsi = v4096;

    // 0x180e6a49c: mov rax, rsi
    rax = v4103;

    // 0x180e6a49f: mov r10, qword ptr [rbp - 0x28]
    r10 = v3296;

    // 0x180e6a4a3: or rax, r10
    rax = t91;

    // 0x180e6a4b7: imul rcx, rax
    rcx = t92;

    // 0x180e6a4c5: add rax, rcx
    rax = t93;

    // 0x180e6a4c8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2673;

    // 0x180e6a4cc: imul rax, qword ptr [rdx + 0xc0]
    rax = t94;

    // 0x180e6a4db: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x180e6a4e2: mov rax, qword ptr [rdx + 0x38]
    rax = v2050;

    // 0x180e6a4ed: mov rax, qword ptr [rdx + 0x50]
    rax = v2234;

    // 0x180e6a4f8: mov r14, qword ptr [rdx + 0x78]
    r14 = v2048;

    // 0x180e6a500: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x180e6a507: mov rax, qword ptr [rdx + 0x120]
    rax = v2058;

    // 0x180e6a515: mov rax, qword ptr [rdx + 0x170]
    rax = v2411;

    // 0x180e6a51c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2928;

    // 0x180e6a520: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3025;

    // 0x180e6a532: mov rdi, rax
    rdi = v4243;

    // 0x180e6a535: mov r11, rax
    r11 = v4243;

    // 0x180e6a538: xor rdi, rsi
    rdi = v4260;

    // 0x180e6a53f: mov rcx, rdi
    rcx = v4273;

    // 0x180e6a546: mov rdx, rdi
    rdx = v4273;

    // 0x180e6a55a: mov r9, rax
    r9 = v4243;

    // 0x180e6a55d: xor r9, r8
    r9 = v4302;

    // 0x180e6a564: mov rcx, r9
    rcx = v4313;

    // 0x180e6a56b: mov rax, r9
    rax = v4313;

    // 0x180e6a59d: mov rsi, r11
    rsi = v4264;

    // 0x180e6a5a0: xor rsi, rdx
    rsi = v4381;

    // 0x180e6a5a7: mov rcx, rsi
    rcx = v4392;

    // 0x180e6a5ae: mov rdi, rsi
    rdi = v4392;

    // 0x180e6a5d9: mov rdi, r11
    rdi = v4264;

    // 0x180e6a5e0: xor rdi, rdx
    rdi = v4448;

    // 0x180e6a5e7: mov rcx, rdi
    rcx = v4470;

    // 0x180e6a5ee: mov r8, rdi
    r8 = v4470;

    // 0x180e6a621: mov rdi, r11
    rdi = v4264;

    // 0x180e6a624: xor rdi, rsi
    rdi = v4542;

    // 0x180e6a62b: mov rcx, rdi
    rcx = v4553;

    // 0x180e6a632: mov r8, rdi
    r8 = v4553;

    // 0x180e6a65d: mov rdx, rax
    rdx = v4614;

    // 0x180e6a66e: mov rcx, r14
    rcx = v4215;

    // 0x180e6a671: imul rcx, r8
    rcx = t95;

    // 0x180e6a675: mov rax, qword ptr [rbp - 0x20]
    rax = v3093;

    // 0x180e6a679: add rcx, rax
    rcx = t96;

    // 0x180e6a68a: xor rax, rsi
    rax = t97;

    // 0x180e6a68d: imul rax, rsi
    rax = t98;

    // 0x180e6a691: mov rcx, rax
    rcx = v4672;

    // 0x180e6a694: shr rcx, 0x3c
    rcx = t99;

    // 0x180e6a698: mov r15, rax
    r15 = v4672;

    // 0x180e6a69b: shr r15, 0x20
    r15 = t100;

    // 0x180e6a69f: shr r15, cl
    r15 = t101;

    // 0x180e6a6a2: xor r15, rax
    r15 = t102;

    // 0x180e6a6a5: imul r15, rsi
    r15 = t103;

    // 0x180e6a6a9: xor r15, rbx
    r15 = t104;

    // 0x180e6a6ba: sub rbx, r9
    rbx = v4723;

    // 0x180e6a6bd: imul rbx, r10
    rbx = v4725;

    // 0x180e6a6c1: lea r11, [r9 + rbx]
    r11 = v4733;

    // 0x180e6a6c5: mov r14, r9
    r14 = v4719;

    // 0x180e6a6cc: sub r15, r11
    r15 = t105;

    // 0x180e6a6d9: add r13, r15
    r13 = t106;

    // 0x180e6a6dc: imul r13, qword ptr [rbp - 8]
    r13 = t107;

    // 0x180e6a6e1: add r11, r13
    r11 = t108;

    // 0x180e6a6ee: sub r10, r11
    r10 = t109;

    // 0x180e6a6fb: mov rax, qword ptr [rbp - 0x58]
    rax = v3341;

    // 0x180e6a6ff: xor rax, r15
    rax = t110;

    // 0x180e6a702: imul rax, r15
    rax = t111;

    // 0x180e6a706: mov rcx, rax
    rcx = v4803;

    // 0x180e6a709: shr rcx, 0x3c
    rcx = t112;

    // 0x180e6a70d: mov rdx, rax
    rdx = v4803;

    // 0x180e6a710: shr rdx, 0x20
    rdx = t113;

    // 0x180e6a714: shr rdx, cl
    rdx = t114;

    // 0x180e6a71c: xor rdx, rax
    rdx = t115;

    // 0x180e6a71f: imul rdx, r15
    rdx = t116;

    // 0x180e6a723: xor rdx, r12
    rdx = t117;

    // 0x180e6a730: add r15, rdx
    r15 = t118;

    // 0x180e6a733: sub rdx, r11
    rdx = t119;

    // 0x180e6a736: sub rdx, r10
    rdx = v4864;

    // 0x180e6a743: add rsi, rdx
    rsi = t120;

    // 0x180e6a759: sub r12, r11
    r12 = t121;

    // 0x180e6a75c: sub r12, rdi
    r12 = v4898;

    // 0x180e6a769: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3719;

    // 0x180e6a774: mov rcx, rdx
    rcx = v4925;

    // 0x180e6a77b: mov rax, rdx
    rax = v4925;

    // 0x180e6a793: sub rax, r11
    rax = t122;

    // 0x180e6a796: sub rax, r10
    rax = v4972;

    // 0x180e6a799: sub rax, rsi
    rax = v4980;

    // 0x180e6a79c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4074;

    // 0x180e6a7a4: sub rax, r12
    rax = v4988;

    // 0x180e6a7b1: add rdx, rax
    rdx = t123;

    // 0x180e6a7b4: mov rax, qword ptr [rbp - 0x40]
    rax = v4176;

    // 0x180e6a7b8: add rax, r14
    rax = v5020;

    // 0x180e6a7c2: add rbx, r13
    rbx = t124;

    // 0x180e6a7c5: add rbx, rdi
    rbx = v5049;

    // 0x180e6a7c8: add rbx, r12
    rbx = v5057;

    // 0x180e6a7d5: add r14, rbx
    r14 = t125;

    // 0x180e6a7d8: mov rax, qword ptr [rbp - 0x80]
    rax = v4025;

    // 0x180e6a7e0: add r14, rdx
    r14 = v5075;

    // 0x180e6a7ed: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2989;

    // 0x180e6a836: or rdx, qword ptr [rbp - 0xd0]
    rdx = v2993;

    // 0x180e6a83d: mov r11, qword ptr [rbp - 0x88]
    r11 = v4230;

    // 0x180e6a844: xor r10, r11
    r10 = t126;

    // 0x180e6a847: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4189;

    // 0x180e6a84e: sub rbx, r10
    rbx = t127;

    // 0x180e6a851: or rdx, rcx
    rdx = v4996;

    // 0x180e6a854: or rdx, qword ptr [rbp - 8]
    rdx = v3348;

    // 0x180e6a858: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4056;

    // 0x180e6a85f: or rdx, r13
    rdx = v5191;

    // 0x180e6a862: or rdx, rax
    rdx = v5200;

    // 0x180e6a865: mov rcx, rax
    rcx = v5083;

    // 0x180e6a868: imul rbx, rdx
    rbx = t128;

    // 0x180e6a86c: add rbx, r10
    rbx = t129;

    // 0x180e6a86f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2673;

    // 0x180e6a886: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4215;

    // 0x180e6a88a: imul r10, rbx
    r10 = t130;

    // 0x180e6a891: imul r8, rbx
    r8 = t131;

    // 0x180e6a895: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3296;

    // 0x180e6a899: mov rax, qword ptr [rbp - 0x10]
    rax = v4644;

    // 0x180e6a89d: imul rax, rbx
    rax = v5273;

    // 0x180e6a8a1: add r10, rax
    r10 = t132;

    // 0x180e6a8a4: sub r8, rax
    r8 = t133;

    // 0x180e6a8a7: imul r8, qword ptr [rbp - 0xa8]
    r8 = t134;

    // 0x180e6a8af: add r8, r10
    r8 = t135;

    // 0x180e6a8b7: mov r10, qword ptr [rbp - 0x58]
    r10 = v3341;

    // 0x180e6a8bb: sub r10, r9
    r10 = t136;

    // 0x180e6a8c8: add r8, r10
    r8 = t137;

    // 0x180e6a8cb: imul r8, rdx
    r8 = t138;

    // 0x180e6a8dc: add rdx, r8
    rdx = v5338;

    // 0x180e6a8e7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4161;

    // 0x180e6a8f6: or rcx, qword ptr [rbp - 0x30]
    rcx = v4074;

    // 0x180e6a8fa: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3719;

    // 0x180e6a8fe: sub rdx, r11
    rdx = t139;

    // 0x180e6a905: mov r9, rcx
    r9 = v5384;

    // 0x180e6a908: add rdx, r11
    rdx = v5165;

    // 0x180e6a91d: mov rax, qword ptr [rbp - 0x78]
    rax = v4264;

    // 0x180e6a932: add rdx, r8
    rdx = v5436;

    // 0x180e6a93a: add r8, rax
    r8 = v5436;

    // 0x180e6a93d: sub r8, rdx
    r8 = v5456;

    // 0x180e6a940: imul r8, qword ptr [rbp - 0xc0]
    r8 = t140;

    // 0x180e6a948: add rdx, rdi
    rdx = v5129;

    // 0x180e6a958: add rdi, r8
    rdi = t141;

    // 0x180e6a963: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4176;

    // 0x180e6a96a: sub rsi, qword ptr [rbp - 0x60]
    rsi = v5515;

    // 0x180e6a98d: add rsi, rdx
    rsi = v5543;

    // 0x180e6a99d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4202;

    // 0x180e6a9b4: add rax, r15
    rax = v5590;

    // 0x180e6a9c9: imul rax, rbx
    rax = v5617;

    // 0x180e6a9de: imul rcx, rbx
    rcx = v5625;

    // 0x180e6a9ef: imul rdx, qword ptr [rbp - 8]
    rdx = t142;

    // 0x180e6a9f4: sub rcx, rdx
    rcx = t143;

    // 0x180e6aa01: add rsi, rcx
    rsi = t144;

    // 0x180e6aa08: sub rcx, rsi
    rcx = v5651;

    // 0x180e6aa15: add rdi, rcx
    rdi = t145;

    // 0x180e6aa1f: add rax, rdx
    rax = t146;

    // 0x180e6aa22: add rax, rsi
    rax = v5703;

    // 0x180e6aa25: add rax, rdi
    rax = v5711;

    // 0x180e6aa32: add rdx, rax
    rdx = t147;

    // 0x180e6aa35: add rdx, r14
    rdx = t148;

    // 0x180e6aa3f: pop rbp
    rbp = v2057;

    // 0x1803aa115: mov rsp, r12
    rsp = v5228;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5220;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5299;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5352;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5407;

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
    rax = v5494;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180043fc2: mov rsi, r8
    rsi = v5777;

    // 0x180043fc5: mov ebp, edx
    rbp = t149;

    // 0x180043fc7: mov rbx, rcx
    rbx = v5785;

    // 0x180043fd4: mov rdx, r8
    rdx = v5777;

    // 0x180043fd7: imul rdx, rax
    rdx = t150;

    // 0x180043fdb: mov r15, rdx
    r15 = v5964;

    // 0x180043fde: shr r15, 0x20
    r15 = t151;

    // 0x180043fe2: mov rcx, rdx
    rcx = v5964;

    // 0x180043fe5: shr rcx, 0x3c
    rcx = t152;

    // 0x180043fe9: shr r15, cl
    r15 = t153;

    // 0x180043fec: xor r15, rdx
    r15 = t154;

    // 0x180043fef: imul r15, rax
    r15 = t155;

    // 0x180043ff3: xor r15, r8
    r15 = t156;

    // 0x180043ff6: lea rdi, [rbx + 0x28]
    rdi = t157;

    // 0x180044004: imul rax, r15
    rax = t158;

    // 0x180044012: xor rcx, r8
    rcx = t159;

    // 0x180044015: xor rcx, rax
    rcx = t160;

    // 0x180044022: imul rax, r15
    rax = t161;

    // 0x18004402d: sub r8, rax
    r8 = t162;

    // 0x180044030: mov rdx, rdi
    rdx = v6011;

    // 0x180044033: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee7f = t170;
    *(uint8_t*)0x7fff001fee7e = t171;
    *(uint8_t*)0x7fff001fee7d = t172;
    *(uint8_t*)0x7fff001fee7c = t173;
    *(uint8_t*)0x7fff001fee7b = t174;
    *(uint8_t*)0x7fff001fee7a = t175;
    *(uint8_t*)0x7fff001fee79 = t176;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001feebf = t184;
    *(uint8_t*)0x7fff001feebe = t185;
    *(uint8_t*)0x7fff001feebd = t186;
    *(uint8_t*)0x7fff001feebc = t187;
    *(uint8_t*)0x7fff001feebb = t188;
    *(uint8_t*)0x7fff001feeba = t189;
    *(uint8_t*)0x7fff001feeb9 = t190;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t191;
    *(uint8_t*)0x7fff001feec6 = t192;
    *(uint8_t*)0x7fff001feec5 = t193;
    *(uint8_t*)0x7fff001feec4 = t194;
    *(uint8_t*)0x7fff001feec3 = t195;
    *(uint8_t*)0x7fff001feec2 = t196;
    *(uint8_t*)0x7fff001feec1 = t197;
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
    *(uint8_t*)0x7fff001feee7 = t198;
    *(uint8_t*)0x7fff001feee6 = t199;
    *(uint8_t*)0x7fff001feee5 = t200;
    *(uint8_t*)0x7fff001feee4 = t201;
    *(uint8_t*)0x7fff001feee3 = t202;
    *(uint8_t*)0x7fff001feee2 = t203;
    *(uint8_t*)0x7fff001feee1 = t204;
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
    *(uint8_t*)0x7fff001feeff = t205;
    *(uint8_t*)0x7fff001feefe = t206;
    *(uint8_t*)0x7fff001feefd = t207;
    *(uint8_t*)0x7fff001feefc = t208;
    *(uint8_t*)0x7fff001feefb = t209;
    *(uint8_t*)0x7fff001feefa = t210;
    *(uint8_t*)0x7fff001feef9 = t211;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t212;
    *(uint8_t*)0x7fff001fef0e = t213;
    *(uint8_t*)0x7fff001fef0d = t214;
    *(uint8_t*)0x7fff001fef0c = t215;
    *(uint8_t*)0x7fff001fef0b = t216;
    *(uint8_t*)0x7fff001fef0a = t217;
    *(uint8_t*)0x7fff001fef09 = t218;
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
    *(uint8_t*)0x7fff001fef37 = t219;
    *(uint8_t*)0x7fff001fef36 = t220;
    *(uint8_t*)0x7fff001fef35 = t221;
    *(uint8_t*)0x7fff001fef34 = t222;
    *(uint8_t*)0x7fff001fef33 = t223;
    *(uint8_t*)0x7fff001fef32 = t224;
    *(uint8_t*)0x7fff001fef31 = t225;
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
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t226;
    *(uint8_t*)0x7fff001fef66 = t227;
    *(uint8_t*)0x7fff001fef65 = t228;
    *(uint8_t*)0x7fff001fef64 = t229;
    *(uint8_t*)0x7fff001fef63 = t230;
    *(uint8_t*)0x7fff001fef62 = t231;
    *(uint8_t*)0x7fff001fef61 = t232;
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
    *(uint8_t*)0x7fff001fef7f = t233;
    *(uint8_t*)0x7fff001fef7e = t234;
    *(uint8_t*)0x7fff001fef7d = t235;
    *(uint8_t*)0x7fff001fef7c = t236;
    *(uint8_t*)0x7fff001fef7b = t237;
    *(uint8_t*)0x7fff001fef7a = t238;
    *(uint8_t*)0x7fff001fef79 = t239;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t240;
    *(uint8_t*)0x7fff001fefbe = t241;
    *(uint8_t*)0x7fff001fefbd = t242;
    *(uint8_t*)0x7fff001fefbc = t243;
    *(uint8_t*)0x7fff001fefbb = t244;
    *(uint8_t*)0x7fff001fefba = t245;
    *(uint8_t*)0x7fff001fefb9 = t246;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d2257: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1811b8dbf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1811b8dcd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1811b8de2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180e6a04e: push rbp
    *(uint8_t*)0x7fff001fee37 = t240;
    *(uint8_t*)0x7fff001fee36 = t241;
    *(uint8_t*)0x7fff001fee35 = t242;
    *(uint8_t*)0x7fff001fee34 = t243;
    *(uint8_t*)0x7fff001fee33 = t244;
    *(uint8_t*)0x7fff001fee32 = t245;
    *(uint8_t*)0x7fff001fee31 = t246;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e6a06b: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t247;

    // 0x180e6a06e: and ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t248;

    // 0x180e6a080: cmp ecx, eax
    *(bytes<0>*)<sym> = t249;

    // 0x180e6a086: add edx, esi
    *(bytes<0>*)<sym> = t250;

    // 0x180e6a099: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t251;

    // 0x180e6a0a8: movzx edx, sil
    *(bytes<0>*)<sym> = t252;
    *(bytes<0>*)<sym> = t253;

    // 0x180e6a0c0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t254;
    *(uint8_t*)0x7fff001fee1e = t255;
    *(uint8_t*)0x7fff001fee1d = t256;
    *(uint8_t*)0x7fff001fee1c = t257;
    *(uint8_t*)0x7fff001fee1b = t258;
    *(uint8_t*)0x7fff001fee1a = t259;
    *(uint8_t*)0x7fff001fee19 = t260;
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x180e6a0d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf7d0bceecb21f376;

    // 0x180e6a0e4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9aff168aa17d43a;

    // 0x180e6a0f5: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x9aff168aa17d439;

    // 0x180e6a103: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2993;

    // 0x180e6a11e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3025;

    // 0x180e6a190: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t261;
    *(uint8_t*)0x7fff001fee16 = t262;
    *(uint8_t*)0x7fff001fee15 = t263;
    *(uint8_t*)0x7fff001fee14 = t264;
    *(uint8_t*)0x7fff001fee13 = t265;
    *(uint8_t*)0x7fff001fee12 = t266;
    *(uint8_t*)0x7fff001fee11 = t267;
    *(uint64_t*)0x7fff001fee10 = v3093;

    // 0x180e6a200: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3296;

    // 0x180e6a22b: and ecx, edi
    *(bytes<0>*)<sym> = t268;

    // 0x180e6a22d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t269;
    *(uint8_t*)0x7fff001fee2e = t270;
    *(uint8_t*)0x7fff001fee2d = t271;
    *(uint8_t*)0x7fff001fee2c = t272;
    *(uint8_t*)0x7fff001fee2b = t273;
    *(uint8_t*)0x7fff001fee2a = t274;
    *(uint8_t*)0x7fff001fee29 = t275;
    *(uint64_t*)0x7fff001fee28 = v3348;

    // 0x180e6a274: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x180e6a2aa: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t276;
    *(uint8_t*)0x7fff001fedde = t277;
    *(uint8_t*)0x7fff001feddd = t278;
    *(uint8_t*)0x7fff001feddc = t279;
    *(uint8_t*)0x7fff001feddb = t280;
    *(uint8_t*)0x7fff001fedda = t281;
    *(uint8_t*)0x7fff001fedd9 = t282;
    *(uint64_t*)0x7fff001fedd8 = v3341;

    // 0x180e6a329: cmp r14, rcx
    *(bytes<0>*)<sym> = t283;

    // 0x180e6a33e: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3674;

    // 0x180e6a34f: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7d;
    *(uint8_t*)0x7fff001fed7c = 0xa9;
    *(uint8_t*)0x7fff001fed7b = 0x72;
    *(uint8_t*)0x7fff001fed7a = 0x95;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2989;

    // 0x180e6a356: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8ad08f23d3ed78bc;

    // 0x180e6a3d9: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xe7;
    *(uint8_t*)0x7fff001fede6 = 0xbc;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0x71;
    *(uint8_t*)0x7fff001fede3 = 0x19;
    *(uint8_t*)0x7fff001fede2 = 0xd6;
    *(uint8_t*)0x7fff001fede1 = 0x5e;
    *(uint64_t*)0x7fff001fede0 = v3719;

    // 0x180e6a3fc: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xbd;
    *(uint8_t*)0x7fff001feda6 = 0x8b;
    *(uint8_t*)0x7fff001feda5 = 0x36;
    *(uint8_t*)0x7fff001feda4 = 0xbe;
    *(uint8_t*)0x7fff001feda3 = 0x97;
    *(uint8_t*)0x7fff001feda2 = 0x92;
    *(uint8_t*)0x7fff001feda1 = 0x4c;
    *(uint64_t*)0x7fff001feda0 = v3808;

    // 0x180e6a459: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2636097d4b35ff59;

    // 0x180e6a46a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4025;

    // 0x180e6a472: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4043;

    // 0x180e6a479: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4056;

    // 0x180e6a484: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4074;

    // 0x180e6a495: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t284;
    *(uint8_t*)0x7fff001fed8e = t285;
    *(uint8_t*)0x7fff001fed8d = t286;
    *(uint8_t*)0x7fff001fed8c = t287;
    *(uint8_t*)0x7fff001fed8b = t273;
    *(uint8_t*)0x7fff001fed8a = t274;
    *(uint8_t*)0x7fff001fed89 = t275;
    *(uint64_t*)0x7fff001fed88 = v4103;

    // 0x180e6a4a6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t288;
    *(uint8_t*)0x7fff001fed76 = t289;
    *(uint8_t*)0x7fff001fed75 = t290;
    *(uint8_t*)0x7fff001fed74 = t291;
    *(uint8_t*)0x7fff001fed73 = t292;
    *(uint8_t*)0x7fff001fed72 = t293;
    *(uint8_t*)0x7fff001fed71 = t294;
    *(uint64_t*)0x7fff001fed70 = v4125;

    // 0x180e6a4d4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t295;
    *(uint8_t*)0x7fff001fed86 = t296;
    *(uint8_t*)0x7fff001fed85 = t297;
    *(uint8_t*)0x7fff001fed84 = t298;
    *(uint8_t*)0x7fff001fed83 = t299;
    *(uint8_t*)0x7fff001fed82 = t300;
    *(uint8_t*)0x7fff001fed81 = t301;
    *(uint64_t*)0x7fff001fed80 = v4161;

    // 0x180e6a4de: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xb3;
    *(uint8_t*)0x7fff001fedf6 = 0xb7;
    *(uint8_t*)0x7fff001fedf5 = 0x1b;
    *(uint8_t*)0x7fff001fedf4 = 0x9d;
    *(uint8_t*)0x7fff001fedf3 = 0x6d;
    *(uint8_t*)0x7fff001fedf2 = 0x38;
    *(uint8_t*)0x7fff001fedf1 = 0x59;
    *(uint64_t*)0x7fff001fedf0 = v4176;

    // 0x180e6a4e6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t302;
    *(uint8_t*)0x7fff001fed9e = t303;
    *(uint8_t*)0x7fff001fed9d = t304;
    *(uint8_t*)0x7fff001fed9c = t305;
    *(uint8_t*)0x7fff001fed9b = t306;
    *(uint8_t*)0x7fff001fed9a = t307;
    *(uint8_t*)0x7fff001fed99 = t308;
    *(uint64_t*)0x7fff001fed98 = v4189;

    // 0x180e6a4f1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v4202;

    // 0x180e6a4fc: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t309;
    *(uint8_t*)0x7fff001fedce = t310;
    *(uint8_t*)0x7fff001fedcd = t311;
    *(uint8_t*)0x7fff001fedcc = t312;
    *(uint8_t*)0x7fff001fedcb = t313;
    *(uint8_t*)0x7fff001fedca = t314;
    *(uint8_t*)0x7fff001fedc9 = t315;
    *(uint64_t*)0x7fff001fedc8 = v4215;

    // 0x180e6a50e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t316;
    *(uint8_t*)0x7fff001fedae = t317;
    *(uint8_t*)0x7fff001fedad = t318;
    *(uint8_t*)0x7fff001fedac = t319;
    *(uint8_t*)0x7fff001fedab = t320;
    *(uint8_t*)0x7fff001fedaa = t321;
    *(uint8_t*)0x7fff001feda9 = t322;
    *(uint64_t*)0x7fff001feda8 = v4230;

    // 0x180e6a524: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0xe7 = t323;
    *(uint8_t*)0xe6 = t324;
    *(uint8_t*)0xe5 = t325;
    *(uint8_t*)0xe4 = t326;
    *(uint8_t*)0xe3 = t327;
    *(uint8_t*)0xe2 = t328;
    *(uint8_t*)0xe1 = t329;
    *(uint64_t*)0xe0 = v4228;

    // 0x180e6a5dc: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4264;

    // 0x180e6a650: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6e8bbbdb117f1e83;

    // 0x180e6a660: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4614;

    // 0x180e6a67c: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v4644;

    // 0x180e6a6c8: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4719;

    // 0x180e6a7bb: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xb3;
    *(uint8_t*)0x7fff001fee16 = 0xb7;
    *(uint8_t*)0x7fff001fee15 = 0x1b;
    *(uint8_t*)0x7fff001fee14 = 0x9d;
    *(uint8_t*)0x7fff001fee13 = 0x6d;
    *(uint8_t*)0x7fff001fee12 = 0x38;
    *(uint8_t*)0x7fff001fee11 = 0x59;
    *(uint64_t*)0x7fff001fee10 = v5022;

    // 0x180e6a873: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t337;
    *(uint8_t*)0x7fff001fee46 = t338;
    *(uint8_t*)0x7fff001fee45 = t339;
    *(uint8_t*)0x7fff001fee44 = t340;
    *(uint8_t*)0x7fff001fee43 = t341;
    *(uint8_t*)0x7fff001fee42 = t342;
    *(uint8_t*)0x7fff001fee41 = t343;
    *(uint64_t*)0x7fff001fee40 = v5089;

    // 0x180e6a877: mov qword ptr [r12 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t344;
    *(uint8_t*)0x7fff001fee7e = t345;
    *(uint8_t*)0x7fff001fee7d = t346;
    *(uint8_t*)0x7fff001fee7c = t347;
    *(uint8_t*)0x7fff001fee7b = t348;
    *(uint8_t*)0x7fff001fee7a = t349;
    *(uint8_t*)0x7fff001fee79 = t350;
    *(uint64_t*)0x7fff001fee78 = v5220;

    // 0x180e6a8b2: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t351;
    *(uint8_t*)0x7fff001feebe = t352;
    *(uint8_t*)0x7fff001feebd = t353;
    *(uint8_t*)0x7fff001feebc = t354;
    *(uint8_t*)0x7fff001feebb = t355;
    *(uint8_t*)0x7fff001feeba = t356;
    *(uint8_t*)0x7fff001feeb9 = t357;
    *(uint64_t*)0x7fff001feeb8 = v5299;

    // 0x180e6a8df: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t358;
    *(uint8_t*)0x7fff001feec6 = t359;
    *(uint8_t*)0x7fff001feec5 = t360;
    *(uint8_t*)0x7fff001feec4 = t361;
    *(uint8_t*)0x7fff001feec3 = t362;
    *(uint8_t*)0x7fff001feec2 = t363;
    *(uint8_t*)0x7fff001feec1 = t364;
    *(uint64_t*)0x7fff001feec0 = v5352;

    // 0x180e6a8ee: mov qword ptr [r12 + 0xc0], rdx
    *(uint8_t*)0x7fff001fef07 = t365;
    *(uint8_t*)0x7fff001fef06 = t366;
    *(uint8_t*)0x7fff001fef05 = t367;
    *(uint8_t*)0x7fff001fef04 = t368;
    *(uint8_t*)0x7fff001fef03 = t369;
    *(uint8_t*)0x7fff001fef02 = t370;
    *(uint8_t*)0x7fff001fef01 = t371;
    *(uint64_t*)0x7fff001fef00 = v5371;

    // 0x180e6a90b: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
    *(uint64_t*)0x7fff001fef60 = v5407;

    // 0x180e6a95b: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
    *(uint64_t*)0x7fff001fefb0 = v5494;

    // 0x180e6a990: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v5555;

    // 0x180e6a9b7: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v5598;

    // 0x1803aa118: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x1803aa11d;

    // 0x1803aa125: call 0x180043fb2
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x1803aa12a;

    // 0x180043fb2: push r15
    *(uint8_t*)0x7fff001feff7 = t386;
    *(uint8_t*)0x7fff001feff6 = t387;
    *(uint8_t*)0x7fff001feff5 = t388;
    *(uint8_t*)0x7fff001feff4 = t389;
    *(uint8_t*)0x7fff001feff3 = t390;
    *(uint8_t*)0x7fff001feff2 = t391;
    *(uint8_t*)0x7fff001feff1 = t392;
    *(uint64_t*)0x7fff001feff0 = v5793;

    // 0x180043fb4: push r14
    *(uint8_t*)0x7fff001fefef = t393;
    *(uint8_t*)0x7fff001fefee = t394;
    *(uint8_t*)0x7fff001fefed = t395;
    *(uint8_t*)0x7fff001fefec = t396;
    *(uint8_t*)0x7fff001fefeb = t397;
    *(uint8_t*)0x7fff001fefea = t398;
    *(uint8_t*)0x7fff001fefe9 = t399;
    *(uint64_t*)0x7fff001fefe8 = v5797;

    // 0x180043fb6: push r13
    *(uint8_t*)0x7fff001fefe7 = t400;
    *(uint8_t*)0x7fff001fefe6 = t401;
    *(uint8_t*)0x7fff001fefe5 = t402;
    *(uint8_t*)0x7fff001fefe4 = t403;
    *(uint8_t*)0x7fff001fefe3 = t404;
    *(uint8_t*)0x7fff001fefe2 = t405;
    *(uint8_t*)0x7fff001fefe1 = t406;
    *(uint64_t*)0x7fff001fefe0 = v5817;

    // 0x180043fb8: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5807;

    // 0x180043fba: push rsi
    *(uint8_t*)0x7fff001fefd7 = t407;
    *(uint8_t*)0x7fff001fefd6 = t408;
    *(uint8_t*)0x7fff001fefd5 = t409;
    *(uint8_t*)0x7fff001fefd4 = t410;
    *(uint8_t*)0x7fff001fefd3 = t411;
    *(uint8_t*)0x7fff001fefd2 = t412;
    *(uint8_t*)0x7fff001fefd1 = t413;
    *(uint64_t*)0x7fff001fefd0 = v5813;

    // 0x180043fbb: push rdi
    *(uint8_t*)0x7fff001fefcf = t414;
    *(uint8_t*)0x7fff001fefce = t415;
    *(uint8_t*)0x7fff001fefcd = t416;
    *(uint8_t*)0x7fff001fefcc = t417;
    *(uint8_t*)0x7fff001fefcb = t418;
    *(uint8_t*)0x7fff001fefca = t419;
    *(uint8_t*)0x7fff001fefc9 = t420;
    *(uint64_t*)0x7fff001fefc8 = v5771;

    // 0x180043fbc: push rbp
    *(uint8_t*)0x7fff001fefc7 = t421;
    *(uint8_t*)0x7fff001fefc6 = t422;
    *(uint8_t*)0x7fff001fefc5 = t423;
    *(uint8_t*)0x7fff001fefc4 = t424;
    *(uint8_t*)0x7fff001fefc3 = t425;
    *(uint8_t*)0x7fff001fefc2 = t426;
    *(uint8_t*)0x7fff001fefc1 = t427;
    *(uint64_t*)0x7fff001fefc0 = v5827;

    // 0x180043fbd: push rbx
    *(uint8_t*)0x7fff001fefbf = t428;
    *(uint8_t*)0x7fff001fefbe = t429;
    *(uint8_t*)0x7fff001fefbd = t430;
    *(uint8_t*)0x7fff001fefbc = t431;
    *(uint8_t*)0x7fff001fefbb = t432;
    *(uint8_t*)0x7fff001fefba = t433;
    *(uint8_t*)0x7fff001fefb9 = t434;
    *(uint64_t*)0x7fff001fefb8 = v5805;

    // 0x180043fc5: mov ebp, edx
    *(bytes<0>*)<sym> = t435;

    // 0x180044033: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x4;
    *(uint8_t*)0x7fff001fef89 = 0x40;
    *(uint64_t*)0x7fff001fef88 = 0x180044036;

    // 0x889c5c78d2f25480: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t436;
    *(uint8_t*)0x6029de05e637948f = t436;

    // 0x889c5c78d2f25482: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t437;
    *(uint8_t*)0x6029de05e637948f = t437;

    // 0x889c5c78d2f25484: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t438;
    *(uint8_t*)0x6029de05e637948f = t438;

    // 0x889c5c78d2f25486: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t439;
    *(uint8_t*)0x6029de05e637948f = t439;

    // 0x889c5c78d2f25488: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t440;
    *(uint8_t*)0x6029de05e637948f = t440;

    // 0x889c5c78d2f2548a: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t441;
    *(uint8_t*)0x6029de05e637948f = t441;

    // 0x889c5c78d2f2548c: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t442;
    *(uint8_t*)0x6029de05e637948f = t442;

    // 0x889c5c78d2f2548e: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t443;
    *(uint8_t*)0x6029de05e637948f = t443;

    // 0x889c5c78d2f25490: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t444;
    *(uint8_t*)0x6029de05e637948f = t444;

    // 0x889c5c78d2f25492: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t445;
    *(uint8_t*)0x6029de05e637948f = t445;

    // 0x889c5c78d2f25494: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t446;
    *(uint8_t*)0x6029de05e637948f = t446;

    // 0x889c5c78d2f25496: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t447;
    *(uint8_t*)0x6029de05e637948f = t447;

    // 0x889c5c78d2f25498: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t448;
    *(uint8_t*)0x6029de05e637948f = t448;

    // 0x889c5c78d2f2549a: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t449;
    *(uint8_t*)0x6029de05e637948f = t449;

    // 0x889c5c78d2f2549c: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t450;
    *(uint8_t*)0x6029de05e637948f = t450;

    // 0x889c5c78d2f2549e: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t451;
    *(uint8_t*)0x6029de05e637948f = t451;

    // 0x889c5c78d2f254a0: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t452;
    *(uint8_t*)0x6029de05e637948f = t452;

    // 0x889c5c78d2f254a2: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t453;
    *(uint8_t*)0x6029de05e637948f = t453;

    // 0x889c5c78d2f254a4: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t454;
    *(uint8_t*)0x6029de05e637948f = t454;

    // 0x889c5c78d2f254a6: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t455;
    *(uint8_t*)0x6029de05e637948f = t455;

    // 0x889c5c78d2f254a8: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t456;
    *(uint8_t*)0x6029de05e637948f = t456;

    // 0x889c5c78d2f254aa: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t457;
    *(uint8_t*)0x6029de05e637948f = t457;

    // 0x889c5c78d2f254ac: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t458;
    *(uint8_t*)0x6029de05e637948f = t458;

    // 0x889c5c78d2f254ae: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t459;
    *(uint8_t*)0x6029de05e637948f = t459;

    // 0x889c5c78d2f254b0: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t460;
    *(uint8_t*)0x6029de05e637948f = t460;

    // 0x889c5c78d2f254b2: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t461;
    *(uint8_t*)0x6029de05e637948f = t461;

    // 0x889c5c78d2f254b4: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t462;
    *(uint8_t*)0x6029de05e637948f = t462;

    // 0x889c5c78d2f254b6: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t463;
    *(uint8_t*)0x6029de05e637948f = t463;

    // 0x889c5c78d2f254b8: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t464;
    *(uint8_t*)0x6029de05e637948f = t464;

    // 0x889c5c78d2f254ba: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t465;
    *(uint8_t*)0x6029de05e637948f = t465;

    // 0x889c5c78d2f254bc: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t466;
    *(uint8_t*)0x6029de05e637948f = t466;

    // 0x889c5c78d2f254be: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t467;
    *(uint8_t*)0x6029de05e637948f = t467;

    // 0x889c5c78d2f254c0: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t468;
    *(uint8_t*)0x6029de05e637948f = t468;

    // 0x889c5c78d2f254c2: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t469;
    *(uint8_t*)0x6029de05e637948f = t469;

    // 0x889c5c78d2f254c4: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t470;
    *(uint8_t*)0x6029de05e637948f = t470;

    // 0x889c5c78d2f254c6: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t471;
    *(uint8_t*)0x6029de05e637948f = t471;

    // 0x889c5c78d2f254c8: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t472;
    *(uint8_t*)0x6029de05e637948f = t472;

    // 0x889c5c78d2f254ca: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t473;
    *(uint8_t*)0x6029de05e637948f = t473;

    // 0x889c5c78d2f254cc: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t474;
    *(uint8_t*)0x6029de05e637948f = t474;

    // 0x889c5c78d2f254ce: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t475;
    *(uint8_t*)0x6029de05e637948f = t475;

    // 0x889c5c78d2f254d0: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t476;
    *(uint8_t*)0x6029de05e637948f = t476;

    // 0x889c5c78d2f254d2: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t477;
    *(uint8_t*)0x6029de05e637948f = t477;

    // 0x889c5c78d2f254d4: add byte ptr [rax], al
    *(uint8_t*)0x6029de05e637948f = t478;
    *(uint8_t*)0x6029de05e637948f = t478;
```
