# Devirtualized pseudocode — chain driver_1403bc0cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bc0cb` |
| seed | `0x4b3a211e60be233a` |
| insns_emulated | `3689` |
| expected_insns | `1177` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cee16` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1134 |
| raw mem_writes | 6233 |
| stmts after lifting | 2615 |
| constant-only writes before fold | 1458 |
| constant-only writes after fold  | 1458 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 839 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cee18
```

## CSE common sub-expressions

```
    t1 = (v2798 & v2796)
    t2 = (0x18 + v2792)
    t3 = (v2807 & v2796)
    t4 = (v2816 >> 0x27)
    t5 = zext<?>(v2833)
    t6 = zext<?>(v2836)
    t7 = (v2837 << 0x27)
    t8 = (v2845 | v2809)
    t9 = (v2981 - v2852)
   t10 = (v2971 ^ v2059)
   t11 = (v3067 + v3048)
   t12 = (0x20 + v2792)
   t13 = (v3088 & v2796)
   t14 = zext<?>(v3105)
   t15 = zext<?>(v3108)
   t16 = (v3109 << 0x27)
   t17 = (v3117 | v3090)
   t18 = (v2979 - v3124)
   t19 = zext<?>(v3145)
   t20 = zext<?>(v3148)
   t21 = zext<?>(v3156)
   t22 = zext<?>(v3159)
   t23 = (v3167 >> 0x19)
   t24 = zext<?>(v3178)
   t25 = zext<?>(v3181)
   t26 = zext<?>(v3197)
   t27 = zext<?>(v3206)
   t28 = (v3198 << 0x19)
   t29 = (v3160 | v3214)
   t30 = (v3228 >> 0x32)
   t31 = concat(extract<63:16>(v3230), (extract<15:0>(v3230) + zext<?>(v3239)))
   t32 = (v3359 & v3221)
   t33 = zext<?>(v3369)
   t34 = (v3370 << 0x32)
   t35 = (v3361 | v3372)
   t36 = (v3432 - v3379)
   t37 = (v3442 + v3379)
   t38 = (0x28 + v2792)
   t39 = (v3454 & v3456)
   t40 = zext<?>(v3473)
   t41 = (v3474 << 0x27)
   t42 = (v3458 - v3446)
   t43 = (v3489 + v3482)
   t44 = zext<?>(v3522)
   t45 = zext<?>(v3525)
   t46 = zext<?>(v3533)
   t47 = zext<?>(v3536)
   t48 = (v3544 >> 0x1e)
   t49 = zext<?>(v3553)
   t50 = zext<?>(v3556)
   t51 = zext<?>(v3572)
   t52 = zext<?>(v3592)
   t53 = (v3573 << 0x1e)
   t54 = (v3537 | v3600)
   t55 = (v2792 >> 0x3c)
   t56 = concat(extract<63:8>(v3614), (extract<7:0>(v3614) + zext<?>(v3623)))
   t57 = (v3637 & v3607)
   t58 = zext<?>(v3647)
   t59 = (v3648 << 0x3c)
   t60 = (v3639 - v3446)
   t61 = (v3657 + v3650)
   t62 = (v3665 - v3516)
   t63 = (v5215 + v3516)
   t64 = (v5550 ^ v5546)
   t65 = (v5552 * v5546)
   t66 = (v5563 >> 0x3c)
   t67 = (v5572 >> 0x20)
   t68 = (v5574 >> (zext<64>(extract<7:0>(v5565)) & 0x3f))
   t69 = (v5590 ^ v5588)
   t70 = (v5592 * v5588)
   t71 = (v5603 >> 0x3c)
   t72 = (v5612 >> 0x20)
   t73 = (v5614 >> (zext<64>(extract<7:0>(v5605)) & 0x3f))
   t74 = (v5581 ^ v5559)
   t75 = (v5628 * v5546)
   t76 = (v5621 ^ v5599)
   t77 = (v5639 * v5588)
   t78 = (v5646 ^ v5635)
   t79 = (v5657 ^ v5650)
   t80 = (v5668 ^ v5666)
   t81 = (v5670 * v5666)
   t82 = (v5681 >> 0x3c)
   t83 = (v5690 >> 0x20)
   t84 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t85 = (v5699 ^ v5677)
   t86 = (v5706 * v5666)
   t87 = (v5713 ^ v5635)
   t88 = (v5724 ^ v5717)
   t89 = (v5735 ^ v5733)
   t90 = (v5739 * v5733)
   t91 = (v5750 >> 0x3c)
   t92 = (v5759 >> 0x20)
   t93 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t94 = (v5726 | v5659)
   t95 = (v5768 ^ v5746)
   t96 = (v5782 * v5733)
   t97 = (v5789 ^ v5635)
   t98 = (v5800 ^ v5793)
   t99 = (v5802 | v5775)
  t100 = concat(0x0, ((v5847 == 1) ? 0x1 : 0x0))
  t101 = (v5853 ^ v5851)
  t102 = (v5855 * v5851)
  t103 = (v5866 >> 0x3c)
  t104 = (v5875 >> 0x20)
  t105 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
  t106 = zext<?>(v5906)
  t107 = (v5884 ^ v5862)
  t108 = (v5927 * v5851)
  t109 = (v5934 ^ v5635)
  t110 = (v5956 - v5405)
  t111 = (v5958 - v5516)
  t112 = (v5968 - v5831)
  t113 = (v5984 + v5976)
  t114 = (v5986 * v5914)
  t115 = (v6241 + v6183)
  t116 = (v6251 - v6243)
  t117 = (v6465 - v6183)
  t118 = (v6473 - v6274)
  t119 = (v6489 + v6481)
  t120 = (v6243 + v6503)
  t121 = (v6513 - v6505)
  t122 = (v6900 - v6183)
  t123 = (v6908 - v6274)
  t124 = (v6940 + v6932)
  t125 = (v6958 + v6183)
  t126 = (v6966 + v6503)
  t127 = (v6990 + v6982)
  t128 = -(v7038)
  t129 = concat(extract<63:8>(v6503), 0x0)
  t130 = (v7120 * v7040)
  t131 = (v7038 + v7127)
  t132 = (v7178 - v7170)
  t133 = (v7127 + v7188)
  t134 = (v7162 & v3008)
  t135 = (v7200 - v7170)
  t136 = (v7207 - v7188)
  t137 = (v7188 + v7170)
  t138 = -(v7192)
  t139 = (v7304 - v7297)
  t140 = (v7306 + v7338)
  t141 = (v7366 - v7342)
  t142 = (v7382 + v7374)
  t143 = (v7418 - v7342)
  t144 = (v7420 - v7403)
  t145 = (v7428 + v7338)
  t146 = (v7490 * v7486)
  t147 = (v7492 + v3048)
  t148 = (v7519 + v7504)
  t149 = (v7488 - v7521)
  t150 = (v7523 + v7531)
  t151 = (v7668 - v7521)
  t152 = (v7818 - v7799)
  t153 = (v7820 + v7828)
  t154 = (v7857 - v7842)
  t155 = (v7873 + v7865)
  t156 = (v7789 - v7898)
  t157 = (v7902 + v7828)
  t158 = (v7898 + v7920)
  t159 = (v7894 - v7924)
  t160 = (v7920 + v7944)
  t161 = (v7910 - v7948)
  t162 = (v7956 * v7964)
  t163 = (v7972 - v7924)
  t164 = (v7981 - v7787)
  t165 = (v8000 - v7944)
  t166 = (v8008 - v7966)
  t167 = (v8024 + v8016)
  t168 = (v7944 + v7966)
  t169 = (v7942 - v8065)
  t170 = (v8078 - v8036)
  t171 = (v8126 >> 0x38)
  t172 = (v8135 - v7924)
  t173 = (v8137 + v8128)
  t174 = (v8145 - v7944)
  t175 = (v8153 - v7966)
  t176 = (v8247 | v7964)
  t177 = (v8299 * v8282)
  t178 = (v8291 - v8307)
  t179 = (v8319 + v8311)
  t180 = (v8311 - v8329)
  t181 = (v8341 + v8333)
  t182 = (v8161 - v8036)
  t183 = (v8406 + v7297)
  t184 = (v8416 - v8418)
  t185 = (v8408 + v8418)
  t186 = (v8420 - v8249)
  t187 = (v8444 - v8249)
  t188 = (v8428 + v8249)
  t189 = (v8436 * v8289)
  t190 = (v8446 - v8462)
  t191 = (v8454 + v8462)
  t192 = (v8482 + v8474)
  t193 = (v8484 + v8492)
  t194 = (v7830 - v8552)
  t195 = (v8554 - v8562)
  t196 = (v8564 * v8289)
  t197 = (v8544 - v8552)
  t198 = (v8576 - v8562)
  t199 = (v8584 - v8572)
  t200 = (v8614 + v8606)
  t201 = (v8616 + v8552)
  t202 = (v8624 + v8562)
  t203 = (v8632 + v8572)
  t204 = (v8640 + v8600)
  t205 = (v8667 + v8606)
  t206 = (v8669 + v8065)
  t207 = (v8677 + v8036)
  t208 = (v8722 - v8171)
  t209 = (v8742 + v8740)
  t210 = (v8744 * v8289)
  t211 = (v8778 + v8752)
  t212 = (v8850 + v8307)
  t213 = (v8858 + v8329)
  t214 = (v8882 + v8874)
  t215 = (v8884 + v7004)
  t216 = (v9054 * v9052)
  t217 = (v9060 >> 0x20)
  t218 = (v9069 >> 0x3c)
  t219 = (v9062 >> (zext<64>(extract<7:0>(v9071)) & 0x3f))
  t220 = (v9078 ^ v9056)
  t221 = (v9085 * v9052)
  t222 = (v9092 ^ v9050)
  t223 = (v9103 * v9096)
  t224 = (v9109 ^ v9050)
  t225 = (v9111 ^ v9105)
  t226 = (v9125 * v9096)
  t227 = (v9131 ^ v9127)
  t228 = (v9140 * v9096)
  t229 = (v9146 - v9142)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = (v2809 - v2800)
  t315 = extract<31:0>(v2818)
  t316 = (v2833 + zext<?>(v2827))
  t317 = extract<63:56>(v3008)
  t318 = extract<55:48>(v3008)
  t319 = extract<47:40>(v3008)
  t320 = extract<39:32>(v3008)
  t321 = extract<31:24>(v3008)
  t322 = extract<23:16>(v3008)
  t323 = extract<15:8>(v3008)
  t324 = extract<63:56>(v3069)
  t325 = extract<55:48>(v3069)
  t326 = extract<47:40>(v3069)
  t327 = extract<39:32>(v3069)
  t328 = extract<31:24>(v3069)
  t329 = extract<23:16>(v3069)
  t330 = extract<15:8>(v3069)
  t331 = (v3090 - 0x20)
  t332 = (v3105 + zext<?>(v3099))
  t333 = extract<31:0>(v2792)
  t334 = (v3145 & 0x1ffffff)
  t335 = extract<31:0>((0x30 + v2792))
  t336 = (v3156 & 0x1ffffff)
  t337 = extract<31:0>(v3169)
  t338 = (v3178 & 0x1ffffff)
  t339 = (v3159 - v3148)
  t340 = (extract<31:0>(v3169) + zext<?>(v3191))
  t341 = (0x1ffffff & v3197)
  t342 = (v3206 - v3181)
  t343 = extract<63:56>(v3269)
  t344 = extract<55:48>(v3269)
  t345 = extract<47:40>(v3269)
  t346 = extract<39:32>(v3269)
  t347 = extract<31:24>(v3269)
  t348 = extract<23:16>(v3269)
  t349 = extract<15:8>(v3269)
  t350 = extract<63:56>(v3282)
  t351 = extract<55:48>(v3282)
  t352 = extract<47:40>(v3282)
  t353 = extract<39:32>(v3282)
  t354 = extract<31:24>(v3282)
  t355 = extract<23:16>(v3282)
  t356 = extract<15:8>(v3282)
  t357 = extract<63:56>(v3295)
  t358 = extract<55:48>(v3295)
  t359 = extract<47:40>(v3295)
  t360 = extract<39:32>(v3295)
  t361 = extract<31:24>(v3295)
  t362 = extract<23:16>(v3295)
  t363 = extract<15:8>(v3295)
  t364 = extract<63:56>(v3336)
  t365 = extract<55:48>(v3336)
  t366 = extract<47:40>(v3336)
  t367 = extract<39:32>(v3336)
  t368 = extract<31:24>(v3336)
  t369 = extract<23:16>(v3336)
  t370 = extract<15:8>(v3336)
  t371 = (extract<15:0>(v3230) + zext<?>(v3239))
  t372 = zext<?>(v3368)
  t373 = (v3458 - v2800)
  t374 = (extract<31:0>(v2818) + zext<?>(v3467))
  t375 = extract<63:56>(v3446)
  t376 = extract<55:48>(v3446)
  t377 = extract<47:40>(v3446)
  t378 = extract<39:32>(v3446)
  t379 = extract<31:24>(v3446)
  t380 = extract<23:16>(v3446)
  t381 = extract<15:8>(v3446)
  t382 = (v3522 & 0x3fffffff)
  t383 = extract<31:0>((0x68 + v2792))
  t384 = (v3533 & 0x3fffffff)
  t385 = extract<31:0>(v3546)
  t386 = (v3553 & 0x3fffffff)
  t387 = (v3536 - v3525)
  t388 = (extract<31:0>(v3546) + zext<?>(v3566))
  t389 = (0x3fffffff & v3572)
  t390 = (v3592 - v3556)
  t391 = (extract<7:0>(v3614) + zext<?>(v3623))
  t392 = zext<?>(v3646)
  t393 = (extract<31:0>(v5849) & 0x1)
  t394 = extract<63:56>(v5907)
  t395 = extract<55:48>(v5907)
  t396 = extract<47:40>(v5907)
  t397 = extract<39:32>(v5907)
  t398 = extract<31:24>(v5906)
  t399 = extract<23:16>(v5906)
  t400 = extract<15:8>(v5906)
  t401 = extract<63:56>(v5938)
  t402 = extract<55:48>(v5938)
  t403 = extract<47:40>(v5938)
  t404 = extract<39:32>(v5938)
  t405 = extract<31:24>(v5938)
  t406 = extract<23:16>(v5938)
  t407 = extract<15:8>(v5938)
  t408 = extract<63:56>(v7004)
  t409 = extract<55:48>(v7004)
  t410 = extract<47:40>(v7004)
  t411 = extract<39:32>(v7004)
  t412 = extract<31:24>(v7004)
  t413 = extract<23:16>(v7004)
  t414 = extract<15:8>(v7004)
  t415 = extract<63:56>(v7012)
  t416 = extract<55:48>(v7012)
  t417 = extract<47:40>(v7012)
  t418 = extract<39:32>(v7012)
  t419 = extract<31:24>(v7012)
  t420 = extract<23:16>(v7012)
  t421 = extract<15:8>(v7012)
  t422 = extract<63:56>(v7263)
  t423 = extract<55:48>(v7263)
  t424 = extract<47:40>(v7263)
  t425 = extract<39:32>(v7263)
  t426 = extract<31:24>(v7263)
  t427 = extract<23:16>(v7263)
  t428 = extract<15:8>(v7263)
  t429 = extract<63:56>(v7342)
  t430 = extract<55:48>(v7342)
  t431 = extract<47:40>(v7342)
  t432 = extract<39:32>(v7342)
  t433 = extract<31:24>(v7342)
  t434 = extract<23:16>(v7342)
  t435 = extract<15:8>(v7342)
  t436 = extract<63:56>(v7384)
  t437 = extract<55:48>(v7384)
  t438 = extract<47:40>(v7384)
  t439 = extract<39:32>(v7384)
  t440 = extract<31:24>(v7384)
  t441 = extract<23:16>(v7384)
  t442 = extract<15:8>(v7384)
  t443 = extract<63:56>(v7403)
  t444 = extract<55:48>(v7403)
  t445 = extract<47:40>(v7403)
  t446 = extract<39:32>(v7403)
  t447 = extract<31:24>(v7403)
  t448 = extract<23:16>(v7403)
  t449 = extract<15:8>(v7403)
  t450 = extract<63:56>(v7436)
  t451 = extract<55:48>(v7436)
  t452 = extract<47:40>(v7436)
  t453 = extract<39:32>(v7436)
  t454 = extract<31:24>(v7436)
  t455 = extract<23:16>(v7436)
  t456 = extract<15:8>(v7436)
  t457 = extract<63:56>(v7504)
  t458 = extract<55:48>(v7504)
  t459 = extract<47:40>(v7504)
  t460 = extract<39:32>(v7504)
  t461 = extract<31:24>(v7504)
  t462 = extract<23:16>(v7504)
  t463 = extract<15:8>(v7504)
  t464 = extract<63:56>(v7533)
  t465 = extract<55:48>(v7533)
  t466 = extract<47:40>(v7533)
  t467 = extract<39:32>(v7533)
  t468 = extract<31:24>(v7533)
  t469 = extract<23:16>(v7533)
  t470 = extract<15:8>(v7533)
  t471 = extract<63:56>(v7799)
  t472 = extract<55:48>(v7799)
  t473 = extract<47:40>(v7799)
  t474 = extract<39:32>(v7799)
  t475 = extract<31:24>(v7799)
  t476 = extract<23:16>(v7799)
  t477 = extract<15:8>(v7799)
  t478 = extract<63:56>(v7842)
  t479 = extract<55:48>(v7842)
  t480 = extract<47:40>(v7842)
  t481 = extract<39:32>(v7842)
  t482 = extract<31:24>(v7842)
  t483 = extract<23:16>(v7842)
  t484 = extract<15:8>(v7842)
  t485 = extract<63:56>(v7875)
  t486 = extract<55:48>(v7875)
  t487 = extract<47:40>(v7875)
  t488 = extract<39:32>(v7875)
  t489 = extract<31:24>(v7875)
  t490 = extract<23:16>(v7875)
  t491 = extract<15:8>(v7875)
  t492 = extract<63:56>(v7924)
  t493 = extract<55:48>(v7924)
  t494 = extract<47:40>(v7924)
  t495 = extract<39:32>(v7924)
  t496 = extract<31:24>(v7924)
  t497 = extract<23:16>(v7924)
  t498 = extract<15:8>(v7924)
  t499 = extract<63:56>(v8065)
  t500 = extract<55:48>(v8065)
  t501 = extract<47:40>(v8065)
  t502 = extract<39:32>(v8065)
  t503 = extract<31:24>(v8065)
  t504 = extract<23:16>(v8065)
  t505 = extract<15:8>(v8065)
  t506 = extract<63:56>(v8255)
  t507 = extract<55:48>(v8255)
  t508 = extract<47:40>(v8255)
  t509 = extract<39:32>(v8255)
  t510 = extract<31:24>(v8255)
  t511 = extract<23:16>(v8255)
  t512 = extract<15:8>(v8255)
  t513 = extract<63:56>(v8496)
  t514 = extract<55:48>(v8496)
  t515 = extract<47:40>(v8496)
  t516 = extract<39:32>(v8496)
  t517 = extract<31:24>(v8496)
  t518 = extract<23:16>(v8496)
  t519 = extract<15:8>(v8496)
  t520 = extract<63:56>(v8648)
  t521 = extract<55:48>(v8648)
  t522 = extract<47:40>(v8648)
  t523 = extract<39:32>(v8648)
  t524 = extract<31:24>(v8648)
  t525 = extract<23:16>(v8648)
  t526 = extract<15:8>(v8648)
  t527 = extract<63:56>(v8701)
  t528 = extract<55:48>(v8701)
  t529 = extract<47:40>(v8701)
  t530 = extract<39:32>(v8701)
  t531 = extract<31:24>(v8701)
  t532 = extract<23:16>(v8701)
  t533 = extract<15:8>(v8701)
  t534 = extract<63:56>(v8786)
  t535 = extract<55:48>(v8786)
  t536 = extract<47:40>(v8786)
  t537 = extract<39:32>(v8786)
  t538 = extract<31:24>(v8786)
  t539 = extract<23:16>(v8786)
  t540 = extract<15:8>(v8786)
  t541 = extract<63:56>(v8946)
  t542 = extract<55:48>(v8946)
  t543 = extract<47:40>(v8946)
  t544 = extract<39:32>(v8946)
  t545 = extract<31:24>(v8946)
  t546 = extract<23:16>(v8946)
  t547 = extract<15:8>(v8946)
  t548 = extract<63:56>(v8978)
  t549 = extract<55:48>(v8978)
  t550 = extract<47:40>(v8978)
  t551 = extract<39:32>(v8978)
  t552 = extract<31:24>(v8978)
  t553 = extract<23:16>(v8978)
  t554 = extract<15:8>(v8978)
  t555 = extract<63:56>(v8976)
  t556 = extract<55:48>(v8976)
  t557 = extract<47:40>(v8976)
  t558 = extract<39:32>(v8976)
  t559 = extract<31:24>(v8976)
  t560 = extract<23:16>(v8976)
  t561 = extract<15:8>(v8976)
  t562 = extract<7:0>(v9142)
  t563 = (0x2 * extract<7:0>(v9142))
  t564 = (0x3 * extract<7:0>(v9142))
  t565 = (0x4 * extract<7:0>(v9142))
  t566 = (0x5 * extract<7:0>(v9142))
  t567 = (0x6 * extract<7:0>(v9142))
  t568 = (0x7 * extract<7:0>(v9142))
  t569 = (0x8 * extract<7:0>(v9142))
  t570 = (0x9 * extract<7:0>(v9142))
  t571 = (0xa * extract<7:0>(v9142))
  t572 = (0xb * extract<7:0>(v9142))
  t573 = (0xc * extract<7:0>(v9142))
  t574 = (0xd * extract<7:0>(v9142))
  t575 = (0xe * extract<7:0>(v9142))
  t576 = (0xf * extract<7:0>(v9142))
  t577 = (0x10 * extract<7:0>(v9142))
  t578 = (0x11 * extract<7:0>(v9142))
  t579 = (0x12 * extract<7:0>(v9142))
  t580 = (0x13 * extract<7:0>(v9142))
  t581 = (0x14 * extract<7:0>(v9142))
  t582 = (0x15 * extract<7:0>(v9142))
  t583 = (0x16 * extract<7:0>(v9142))
  t584 = (0x17 * extract<7:0>(v9142))
  t585 = (0x18 * extract<7:0>(v9142))
  t586 = (0x19 * extract<7:0>(v9142))
  t587 = (0x1a * extract<7:0>(v9142))
  t588 = (0x1b * extract<7:0>(v9142))
  t589 = (0x1c * extract<7:0>(v9142))
  t590 = (0x1d * extract<7:0>(v9142))
  t591 = (0x1e * extract<7:0>(v9142))
  t592 = (0x1f * extract<7:0>(v9142))
  t593 = (0x20 * extract<7:0>(v9142))
  t594 = (0x21 * extract<7:0>(v9142))
  t595 = (0x22 * extract<7:0>(v9142))
  t596 = (0x23 * extract<7:0>(v9142))
  t597 = (0x24 * extract<7:0>(v9142))
  t598 = (0x25 * extract<7:0>(v9142))
  t599 = (0x26 * extract<7:0>(v9142))
  t600 = (0x27 * extract<7:0>(v9142))
  t601 = (0x28 * extract<7:0>(v9142))
  t602 = (0x29 * extract<7:0>(v9142))
  t603 = (0x2a * extract<7:0>(v9142))
  t604 = (0x2b * extract<7:0>(v9142))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14150bdd7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140946cb8: mov rbp, rsp
    rbp = v2770;

    // 0x140946cc2: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140946cca: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140946cdc: mov r11, rdx
    r11 = v2792;

    // 0x140946cdf: and r11, r15
    r11 = t1;

    // 0x140946ce2: lea rax, [rdx + 0x18]
    rax = t2;

    // 0x140946ce6: and rax, r15
    rax = t3;

    // 0x140946ce9: mov rsi, rdx
    rsi = v2792;

    // 0x140946cec: shr rsi, 0x27
    rsi = t4;

    // 0x140946cf3: mov r8d, esi
    r8 = t5;

    // 0x140946cf6: adc r8d, 0
    r8 = t6;

    // 0x140946cfa: shl r8, 0x27
    r8 = t7;

    // 0x140946cfe: or r8, rax
    r8 = t8;

    // 0x140946d14: mov r9, rdi
    r9 = v2876;

    // 0x140946d49: or rdi, r9
    rdi = v2878;

    // 0x140946d4c: mov rbx, rdi
    rbx = v2951;

    // 0x140946d70: mov r9, r10
    r9 = v2979;

    // 0x140946d73: sub r9, r8
    r9 = t9;

    // 0x140946d7a: mov r14, rbx
    r14 = v2958;

    // 0x140946d81: xor rdi, qword ptr [r12 + 0x158]
    rdi = t10;

    // 0x140946db8: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140946dc0: add rax, rdi
    rax = t11;

    // 0x140946dc7: lea rax, [rdx + 0x20]
    rax = t12;

    // 0x140946dcb: and rax, r15
    rax = t13;

    // 0x140946dd2: mov ebx, esi
    rbx = t14;

    // 0x140946dd4: adc ebx, 0
    rbx = t15;

    // 0x140946dd7: shl rbx, 0x27
    rbx = t16;

    // 0x140946ddb: or rbx, rax
    rbx = t17;

    // 0x140946dde: sub r10, rbx
    r10 = t18;

    // 0x140946dea: mov edi, edx
    rdi = t19;

    // 0x140946dec: and edi, eax
    rdi = t20;

    // 0x140946dee: lea r14d, [rdx + 0x30]
    r14 = t21;

    // 0x140946df2: and r14d, eax
    r14 = t22;

    // 0x140946df5: mov r15, rdx
    r15 = v2792;

    // 0x140946df8: shr r15, 0x19
    r15 = t23;

    // 0x140946dfc: mov r13, r12
    r13 = v2673;

    // 0x140946dff: mov r12d, r15d
    r12 = t24;

    // 0x140946e02: and r12d, eax
    r12 = t25;

    // 0x140946e08: adc r15d, 0
    r15 = t26;

    // 0x140946e0c: and eax, r15d
    rax = t27;

    // 0x140946e0f: shl r15, 0x19
    r15 = t28;

    // 0x140946e13: or r14, r15
    r14 = t29;

    // 0x140946e16: mov r15, rdx
    r15 = v2792;

    // 0x140946e19: shr r15, 0x32
    r15 = t30;

    // 0x140946e27: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x140946e32: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x140946e3d: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x140946e45: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x140946e4d: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x140946e58: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x140946e66: mov r12, qword ptr [r13 + 0xf0]
    r12 = v2406;

    // 0x140946e6d: mov rax, qword ptr [r13 + 0x150]
    rax = v2403;

    // 0x140946e7f: adc r15w, 0
    r15 = t31;

    // 0x140946e8e: and rax, r14
    rax = t32;

    // 0x140946e91: movzx r8d, r15w
    r8 = t33;

    // 0x140946e95: shl r8, 0x32
    r8 = t34;

    // 0x140946e99: or rax, r8
    rax = t35;

    // 0x140946ec0: mov r13, rcx
    r13 = v2794;

    // 0x140946ecb: mov r8, rdx
    r8 = v2792;

    // 0x140946ece: sub r8, rax
    r8 = t36;

    // 0x140946ed1: imul r8, r9
    r8 = v3434;

    // 0x140946ed5: add r8, rax
    r8 = t37;

    // 0x140946ed8: lea r9, [rdx + 0x28]
    r9 = t38;

    // 0x140946ee6: and r9, rax
    r9 = t39;

    // 0x140946eec: adc esi, 0
    rsi = t40;

    // 0x140946eef: shl rsi, 0x27
    rsi = t41;

    // 0x140946ef3: sub r9, r8
    r9 = t42;

    // 0x140946efa: add r9, rsi
    r9 = t43;

    // 0x140946efd: imul r9, qword ptr [rbp - 0x10]
    r9 = v3508;

    // 0x140946f07: mov esi, edx
    rsi = t44;

    // 0x140946f09: and esi, eax
    rsi = t45;

    // 0x140946f0b: lea r11d, [rdx + 0x68]
    r11 = t46;

    // 0x140946f0f: and r11d, eax
    r11 = t47;

    // 0x140946f12: mov r14, rdx
    r14 = v2792;

    // 0x140946f15: shr r14, 0x1e
    r14 = t48;

    // 0x140946f19: mov r15d, r14d
    r15 = t49;

    // 0x140946f1c: and r15d, eax
    r15 = t50;

    // 0x140946f22: adc r14d, 0
    r14 = t51;

    // 0x140946f2a: and eax, r14d
    rax = t52;

    // 0x140946f2d: shl r14, 0x1e
    r14 = t53;

    // 0x140946f31: or r11, r14
    r11 = t54;

    // 0x140946f34: shr rdx, 0x3c
    rdx = t55;

    // 0x140946f3b: adc dl, 0
    rdx = t56;

    // 0x140946f48: and rcx, r11
    rcx = t57;

    // 0x140946f4b: movzx eax, dl
    rax = t58;

    // 0x140946f4e: shl rax, 0x3c
    rax = t59;

    // 0x140946f52: sub rcx, r8
    rcx = t60;

    // 0x140946f55: add rcx, rax
    rcx = t61;

    // 0x140946f5d: lea rdx, [rdi + rax]
    rdx = v3673;

    // 0x140946f6e: sub rcx, r9
    rcx = t62;

    // 0x140946f88: or rdi, rdx
    rdi = v3679;

    // 0x140946f8b: mov rdx, rdi
    rdx = v3739;

    // 0x140946f9f: mov r15, r13
    r15 = v3417;

    // 0x140946fb1: mov rax, r11
    rax = v3783;

    // 0x140946fc1: mov r14, r12
    r14 = v3334;

    // 0x140946fc4: xor r14, rbx
    r14 = v3801;

    // 0x140946fcb: mov rcx, r14
    rcx = v3812;

    // 0x140946fd2: mov r10, r14
    r10 = v3812;

    // 0x140946ffa: mov r14, r12
    r14 = v3334;

    // 0x140946ffd: xor r14, rax
    r14 = v3862;

    // 0x140947004: mov rcx, r14
    rcx = v3873;

    // 0x14094700b: mov rbx, r14
    rbx = v3873;

    // 0x140947036: mov r10, r12
    r10 = v3334;

    // 0x140947039: xor r10, rax
    r10 = v3929;

    // 0x140947040: mov rcx, r10
    rcx = v3940;

    // 0x140947047: mov r13, r10
    r13 = v3940;

    // 0x140947068: mov r8, r12
    r8 = v3334;

    // 0x14094706b: mov rax, r12
    rax = v3334;

    // 0x14094707f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2958;

    // 0x140947087: add rsi, rdx
    rsi = v3746;

    // 0x140947091: or rcx, r14
    rcx = v3922;

    // 0x1409470a9: mov r14, r12
    r14 = v3334;

    // 0x1409470ac: xor r14, rax
    r14 = v4082;

    // 0x1409470b3: mov rcx, r14
    rcx = v4093;

    // 0x1409470ba: mov r13, r14
    r13 = v4093;

    // 0x140947119: mov rax, r12
    rax = v3334;

    // 0x14094711c: xor rax, r11
    rax = v4209;

    // 0x140947123: mov rcx, rax
    rcx = v4220;

    // 0x14094712a: mov r14, rax
    r14 = v4220;

    // 0x140947141: xor r12, rdx
    r12 = v4256;

    // 0x140947148: mov rcx, r12
    rcx = v4265;

    // 0x14094714f: mov rax, r12
    rax = v4265;

    // 0x140947171: mov r11, r8
    r11 = v3996;

    // 0x140947174: xor r11, rdx
    r11 = v4316;

    // 0x14094717b: mov rcx, r11
    rcx = v4327;

    // 0x140947182: mov r12, r11
    r12 = v4327;

    // 0x1409471be: imul rdi, rsi
    rdi = v3843;

    // 0x1409471c5: or rax, rcx
    rax = v4358;

    // 0x1409471d6: mov rdx, r8
    rdx = v3996;

    // 0x1409471d9: xor rdx, rax
    rdx = v4434;

    // 0x1409471e0: mov rcx, rdx
    rcx = v4445;

    // 0x1409471e7: mov r12, rdx
    r12 = v4445;

    // 0x140947222: imul r13, rax
    r13 = v4201;

    // 0x140947239: mov r15, qword ptr [rbp - 0x58]
    r15 = v3419;

    // 0x14094724b: mov r11, qword ptr [rbp - 8]
    r11 = v3417;

    // 0x140947255: sub rax, rcx
    rax = v4589;

    // 0x140947265: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2908;

    // 0x140947269: imul rdx, rsi
    rdx = v4607;

    // 0x14094727d: sub rax, rcx
    rax = v4630;

    // 0x140947294: add rdi, rcx
    rdi = v4664;

    // 0x14094729a: mov r12, qword ptr [rbp - 0x20]
    r12 = v2876;

    // 0x1409472a2: add rdi, r10
    rdi = v4680;

    // 0x1409472cf: imul rcx, r15
    rcx = v4730;

    // 0x1409472f3: imul rdx, rsi
    rdx = v4769;

    // 0x140947338: mov r11, r8
    r11 = v3996;

    // 0x14094733b: xor r11, r10
    r11 = v4842;

    // 0x140947342: mov rcx, r11
    rcx = v4853;

    // 0x140947349: mov r15, r11
    r15 = v4853;

    // 0x140947357: add r13, rax
    r13 = v4834;

    // 0x14094736f: mov r10, r8
    r10 = v3996;

    // 0x140947372: xor r10, rax
    r10 = v4916;

    // 0x140947379: mov rcx, r10
    rcx = v4927;

    // 0x140947380: mov r11, r10
    r11 = v4927;

    // 0x1409473a2: mov rbx, r8
    rbx = v3996;

    // 0x1409473a5: xor rbx, rax
    rbx = v4985;

    // 0x1409473ac: mov rcx, rbx
    rcx = v4996;

    // 0x1409473b3: mov r10, rbx
    r10 = v4996;

    // 0x1409473d4: mov rsi, rax
    rsi = v5045;

    // 0x1409473e8: mov r11, r8
    r11 = v3996;

    // 0x1409473eb: xor r11, rax
    r11 = v5065;

    // 0x1409473f2: mov rcx, r11
    rcx = v5076;

    // 0x1409473f9: mov rbx, r11
    rbx = v5076;

    // 0x14094742e: imul r11, qword ptr [rbp - 0x48]
    r11 = v5145;

    // 0x140947445: mov r15, r8
    r15 = v3996;

    // 0x140947448: mov rdx, r8
    rdx = v3996;

    // 0x14094744b: xor r15, rax
    r15 = v5173;

    // 0x140947452: mov rcx, r15
    rcx = v5186;

    // 0x140947459: mov r12, r15
    r12 = v5186;

    // 0x140947463: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3446;

    // 0x140947467: lea r8, [rcx + r9]
    r8 = t63;

    // 0x14094748e: mov rsi, rax
    rsi = v5264;

    // 0x14094749b: mov r9, rdx
    r9 = v5177;

    // 0x1409474a5: xor r9, rax
    r9 = v5268;

    // 0x1409474ac: mov rcx, r9
    rcx = v5290;

    // 0x1409474b3: mov r15, r9
    r15 = v5290;

    // 0x1409474ba: shr r15, cl
    r15 = v5305;

    // 0x1409474bd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3694;

    // 0x1409474c1: mov r12, qword ptr [rbp - 0x18]
    r12 = v4036;

    // 0x1409474e0: mov rcx, r15
    rcx = v5363;

    // 0x1409474f7: add r9, r11
    r9 = v5153;

    // 0x140947504: mov r8, rdx
    r8 = v5177;

    // 0x140947507: xor r8, rsi
    r8 = v5413;

    // 0x14094750e: mov rcx, r8
    rcx = v5424;

    // 0x140947515: mov rax, r8
    rax = v5424;

    // 0x140947529: mov rcx, rax
    rcx = v5464;

    // 0x140947533: mov rax, qword ptr [rbp - 8]
    rax = v3417;

    // 0x140947537: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3419;

    // 0x14094754e: imul r13, rax
    r13 = v5508;

    // 0x14094756f: mov rax, qword ptr [rbp - 0x50]
    rax = v3295;

    // 0x140947573: mov r10, rax
    r10 = v5548;

    // 0x140947576: xor r10, r8
    r10 = t64;

    // 0x140947579: imul r10, r8
    r10 = t65;

    // 0x14094757d: mov rcx, r10
    rcx = v5559;

    // 0x140947580: shr rcx, 0x3c
    rcx = t66;

    // 0x140947584: mov rsi, r10
    rsi = v5559;

    // 0x140947587: shr rsi, 0x20
    rsi = t67;

    // 0x14094758b: shr rsi, cl
    rsi = t68;

    // 0x140947598: mov rbx, rax
    rbx = v5548;

    // 0x14094759b: xor rbx, r11
    rbx = t69;

    // 0x14094759e: imul rbx, r11
    rbx = t70;

    // 0x1409475a2: mov rcx, rbx
    rcx = v5599;

    // 0x1409475a5: shr rcx, 0x3c
    rcx = t71;

    // 0x1409475a9: mov r14, rbx
    r14 = v5599;

    // 0x1409475ac: shr r14, 0x20
    r14 = t72;

    // 0x1409475b0: shr r14, cl
    r14 = t73;

    // 0x1409475b3: xor rsi, r10
    rsi = t74;

    // 0x1409475b6: imul rsi, r8
    rsi = t75;

    // 0x1409475ba: xor r14, rbx
    r14 = t76;

    // 0x1409475bd: imul r14, r11
    r14 = t77;

    // 0x1409475c1: xor r14, rsi
    r14 = t78;

    // 0x1409475ce: xor r8, r14
    r8 = t79;

    // 0x1409475db: mov r11, rax
    r11 = v5548;

    // 0x1409475de: xor r11, r10
    r11 = t80;

    // 0x1409475e1: imul r11, r10
    r11 = t81;

    // 0x1409475e5: mov rcx, r11
    rcx = v5677;

    // 0x1409475e8: shr rcx, 0x3c
    rcx = t82;

    // 0x1409475ec: mov rbx, r11
    rbx = v5677;

    // 0x1409475ef: shr rbx, 0x20
    rbx = t83;

    // 0x1409475f3: shr rbx, cl
    rbx = t84;

    // 0x1409475f6: xor rbx, r11
    rbx = t85;

    // 0x1409475f9: imul rbx, r10
    rbx = t86;

    // 0x1409475fd: xor rbx, rsi
    rbx = t87;

    // 0x14094760a: xor r10, rbx
    r10 = t88;

    // 0x140947617: mov rbx, rax
    rbx = v5548;

    // 0x14094761a: mov r12, rax
    r12 = v5548;

    // 0x14094761d: xor rbx, r11
    rbx = t89;

    // 0x140947620: imul rbx, r11
    rbx = t90;

    // 0x140947624: mov rcx, rbx
    rcx = v5746;

    // 0x140947627: shr rcx, 0x3c
    rcx = t91;

    // 0x14094762b: mov r14, rbx
    r14 = v5746;

    // 0x14094762e: shr r14, 0x20
    r14 = t92;

    // 0x140947632: shr r14, cl
    r14 = t93;

    // 0x140947635: or r10, r8
    r10 = t94;

    // 0x140947638: xor r14, rbx
    r14 = t95;

    // 0x14094763b: imul r14, r11
    r14 = t96;

    // 0x14094763f: xor r14, rsi
    r14 = t97;

    // 0x14094764c: xor rcx, r14
    rcx = t98;

    // 0x14094764f: mov rax, qword ptr [rbp - 0x68]
    rax = v4516;

    // 0x140947653: mov rbx, rdx
    rbx = v5486;

    // 0x14094765c: imul r15, rax
    r15 = v5538;

    // 0x140947662: or rcx, r10
    rcx = t99;

    // 0x140947665: sete al
    rax = t100;

    // 0x140947672: mov r10, r12
    r10 = v5737;

    // 0x140947675: xor r10, r8
    r10 = t101;

    // 0x140947678: imul r10, r8
    r10 = t102;

    // 0x14094767c: mov rcx, r10
    rcx = v5862;

    // 0x14094767f: shr rcx, 0x3c
    rcx = t103;

    // 0x140947683: mov r11, r10
    r11 = v5862;

    // 0x140947686: shr r11, 0x20
    r11 = t104;

    // 0x14094768a: shr r11, cl
    r11 = t105;

    // 0x140947697: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4886;

    // 0x14094769f: and eax, ebx
    rax = t106;

    // 0x1409476a1: mov rbx, rax
    rbx = v5907;

    // 0x1409476a8: xor r11, r10
    r11 = t107;

    // 0x1409476ab: imul r11, r8
    r11 = t108;

    // 0x1409476af: xor r11, rsi
    r11 = t109;

    // 0x1409476b9: mov rcx, r11
    rcx = v5938;

    // 0x1409476bc: sub rcx, r9
    rcx = t110;

    // 0x1409476bf: mov r8, r13
    r8 = v5516;

    // 0x1409476c2: sub rcx, r13
    rcx = t111;

    // 0x1409476c5: sub rcx, r15
    rcx = t112;

    // 0x1409476d2: add r13, rcx
    r13 = t113;

    // 0x1409476df: mov rax, qword ptr [rbp - 0x118]
    rax = v5177;

    // 0x1409476e6: mov rdi, rax
    rdi = v5996;

    // 0x1409476e9: xor rdi, rsi
    rdi = v5994;

    // 0x1409476f0: mov rcx, rdi
    rcx = v6007;

    // 0x1409476f7: mov rdx, rdi
    rdx = v6007;

    // 0x14094770e: mov r11, rax
    r11 = v5996;

    // 0x140947711: mov r12, rax
    r12 = v5996;

    // 0x140947714: xor r11, r10
    r11 = v6043;

    // 0x14094771b: mov rcx, r11
    rcx = v6056;

    // 0x140947722: mov rdi, r11
    rdi = v6056;

    // 0x140947744: mov r10, rax
    r10 = v5996;

    // 0x140947747: xor r10, rsi
    r10 = v6107;

    // 0x14094774e: mov rcx, r10
    rcx = v6118;

    // 0x140947755: mov r11, r10
    r11 = v6118;

    // 0x140947783: imul r13, rbx
    r13 = t114;

    // 0x140947787: mov rax, qword ptr [rbp - 0x10]
    rax = v2908;

    // 0x140947790: mov rdi, r8
    rdi = v5966;

    // 0x1409477a8: lea r10, [r8 + r9]
    r10 = v5405;

    // 0x1409477ac: add r10, r13
    r10 = t115;

    // 0x1409477b9: sub r8, r10
    r8 = t116;

    // 0x1409477c4: imul r8, r11
    r8 = v6253;

    // 0x1409477da: mov r11, r12
    r11 = v6047;

    // 0x1409477dd: xor r11, rsi
    r11 = v6294;

    // 0x1409477e4: mov rcx, r11
    rcx = v6305;

    // 0x1409477eb: mov r14, r11
    r14 = v6305;

    // 0x14094781b: mov r11, r12
    r11 = v6047;

    // 0x14094781e: xor r11, rsi
    r11 = v6371;

    // 0x140947825: mov rcx, r11
    rcx = v6382;

    // 0x14094782c: mov r14, r11
    r14 = v6382;

    // 0x140947852: sub r14, r13
    r14 = t117;

    // 0x140947855: sub r14, r8
    r14 = t118;

    // 0x140947862: add rdx, r14
    rdx = t119;

    // 0x140947869: lea rbx, [r8 + rdx]
    rbx = v6274;

    // 0x14094786d: add r10, rbx
    r10 = t120;

    // 0x14094787a: sub rsi, r10
    rsi = t121;

    // 0x140947887: mov rdi, r12
    rdi = v6047;

    // 0x14094788a: mov r15, r12
    r15 = v6047;

    // 0x14094788d: xor r15, r14
    r15 = v6523;

    // 0x140947894: mov rcx, r15
    rcx = v6536;

    // 0x14094789b: mov r11, r15
    r11 = v6536;

    // 0x1409478af: mov r10, rdi
    r10 = v6525;

    // 0x1409478b2: xor r10, r12
    r10 = v6565;

    // 0x1409478b9: mov rcx, r10
    rcx = v6576;

    // 0x1409478c0: mov rax, r10
    rax = v6576;

    // 0x1409478f2: mov r11, rdi
    r11 = v6525;

    // 0x1409478f5: xor r11, r10
    r11 = v6643;

    // 0x1409478fc: mov rcx, r11
    rcx = v6654;

    // 0x140947903: mov r15, r11
    r15 = v6654;

    // 0x140947924: mov r10, qword ptr [rbp - 8]
    r10 = v3417;

    // 0x140947928: mov r15, qword ptr [rbp - 0x20]
    r15 = v2876;

    // 0x14094794b: mov r15, rdi
    r15 = v6525;

    // 0x14094794e: xor r15, r14
    r15 = v6743;

    // 0x140947955: mov rcx, r15
    rcx = v6754;

    // 0x14094795c: mov r12, r15
    r12 = v6754;

    // 0x14094798e: mov r12, r14
    r12 = v6817;

    // 0x14094799b: mov r14, rdi
    r14 = v6525;

    // 0x14094799e: xor r14, r10
    r14 = v6826;

    // 0x1409479a5: mov rcx, r14
    rcx = v6837;

    // 0x1409479ac: mov r15, r14
    r15 = v6837;

    // 0x1409479d1: sub r15, r13
    r15 = t122;

    // 0x1409479d4: sub r15, r8
    r15 = t123;

    // 0x1409479d7: sub r15, rdx
    r15 = v6916;

    // 0x1409479da: sub r15, rsi
    r15 = v6924;

    // 0x1409479e7: add rax, r15
    rax = t124;

    // 0x1409479f1: add r9, qword ptr [rbp - 0x80]
    r9 = v6950;

    // 0x1409479f5: add r9, r13
    r9 = t125;

    // 0x1409479f8: add r9, rbx
    r9 = t126;

    // 0x1409479fb: add r9, rsi
    r9 = v6974;

    // 0x140947a08: add rcx, r9
    rcx = t127;

    // 0x140947a0f: add rcx, rax
    rcx = v6992;

    // 0x140947a12: mov r8, rcx
    r8 = v7004;

    // 0x140947a19: mov rax, qword ptr [rbp - 0x98]
    rax = v4494;

    // 0x140947a20: or rax, qword ptr [rbp - 0xa0]
    rax = v4396;

    // 0x140947a27: mov rcx, rdi
    rcx = v6525;

    // 0x140947a2a: mov r15, rdi
    r15 = v6525;

    // 0x140947a2d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3269;

    // 0x140947a34: sub rcx, rsi
    rcx = t128;

    // 0x140947a37: or rax, qword ptr [rbp - 0xa8]
    rax = v4358;

    // 0x140947a41: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5246;

    // 0x140947a5f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4142;

    // 0x140947a66: or rdi, qword ptr [rbp - 0xb8]
    rdi = v4062;

    // 0x140947a6d: setne bl
    rbx = t129;

    // 0x140947a70: and bl, dl
    rbx = t129;

    // 0x140947a75: mov r9, qword ptr [rbp - 0x18]
    r9 = v5488;

    // 0x140947a81: or eax, dword ptr [rbp - 0x58]
    rax = t106;

    // 0x140947a84: imul rax, rcx
    rax = t130;

    // 0x140947a88: or r12, r11
    r12 = v6721;

    // 0x140947a9c: mov r10, qword ptr [rbp - 8]
    r10 = v3417;

    // 0x140947ab0: add rsi, rax
    rsi = t131;

    // 0x140947ab3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3295;

    // 0x140947ab7: sub rcx, rsi
    rcx = t132;

    // 0x140947aba: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7180;

    // 0x140947abf: add rax, rcx
    rax = t133;

    // 0x140947ac2: and rdx, qword ptr [rbp - 0xe8]
    rdx = t134;

    // 0x140947ac9: sub rdx, rsi
    rdx = t135;

    // 0x140947acc: sub rdx, rcx
    rdx = t136;

    // 0x140947acf: add rcx, rsi
    rcx = t137;

    // 0x140947ad2: neg rax
    rax = t138;

    // 0x140947ada: sub rdx, rax
    rdx = v7215;

    // 0x140947add: add rcx, rax
    rcx = v7223;

    // 0x140947ae4: add rcx, rdx
    rcx = v7251;

    // 0x140947ae7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3176;

    // 0x140947b02: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3282;

    // 0x140947b06: sub rsi, rax
    rsi = t139;

    // 0x140947b09: mov rdi, rax
    rdi = v7297;

    // 0x140947b13: mov r11, qword ptr [rbp - 0x40]
    r11 = v5334;

    // 0x140947b17: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4164;

    // 0x140947b1b: or r11, rdx
    r11 = v7329;

    // 0x140947b28: lea r8, [rsi + rax]
    r8 = t140;

    // 0x140947b2c: imul r8, r11
    r8 = v7340;

    // 0x140947b47: sub rcx, r8
    rcx = t141;

    // 0x140947b54: add rdi, rcx
    rdi = t142;

    // 0x140947b5e: imul rdi, r9
    rdi = v7384;

    // 0x140947b69: mov rcx, rsi
    rcx = v7306;

    // 0x140947b6c: sub rcx, r8
    rcx = t143;

    // 0x140947b6f: sub rcx, rdi
    rcx = t144;

    // 0x140947b72: add rcx, rax
    rcx = t145;

    // 0x140947b84: or rax, qword ptr [rbp - 0x60]
    rax = v2938;

    // 0x140947b96: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3336;

    // 0x140947b9d: mov rsi, rbx
    rsi = v7488;

    // 0x140947ba0: imul rsi, rax
    rsi = t146;

    // 0x140947ba4: add rsi, qword ptr [rbp - 0xf0]
    rsi = t147;

    // 0x140947bab: imul rsi, rdx
    rsi = v7496;

    // 0x140947bb3: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3028;

    // 0x140947bba: lea rdx, [r14 + rsi]
    rdx = t148;

    // 0x140947bbe: sub rbx, rdx
    rbx = t149;

    // 0x140947bcb: add rbx, rsi
    rbx = t150;

    // 0x140947bdf: mov r8, r15
    r8 = v7036;

    // 0x140947be2: xor r8, rsi
    r8 = v7552;

    // 0x140947be9: mov rcx, r8
    rcx = v7563;

    // 0x140947bf0: mov rdi, r8
    rdi = v7563;

    // 0x140947c07: xor r15, r8
    r15 = v7599;

    // 0x140947c0e: mov rcx, r15
    rcx = v7608;

    // 0x140947c15: mov r9, r15
    r9 = v7608;

    // 0x140947c3e: sub rcx, rdx
    rcx = t151;

    // 0x140947c41: mov rax, qword ptr [rbp - 0xd0]
    rax = v3256;

    // 0x140947c48: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4956;

    // 0x140947c63: mov r15, qword ptr [rbp - 0x40]
    r15 = v5334;

    // 0x140947c7c: imul rax, qword ptr [rbp - 0x48]
    rax = v7730;

    // 0x140947ca8: mov rbx, qword ptr [rbp - 8]
    rbx = v3417;

    // 0x140947caf: mov rdi, r14
    rdi = v7519;

    // 0x140947cb5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7504;

    // 0x140947cb9: add rsi, r15
    rsi = v7797;

    // 0x140947cc0: mov r8, rdx
    r8 = v7789;

    // 0x140947cc3: sub r8, rsi
    r8 = t152;

    // 0x140947cd0: add r8, rsi
    r8 = t153;

    // 0x140947cd3: mov r9, r8
    r9 = v7830;

    // 0x140947cd6: mov r10, qword ptr [rbp - 0x18]
    r10 = v5488;

    // 0x140947cda: imul r9, r10
    r9 = v7838;

    // 0x140947ce5: sub rcx, r15
    rcx = v7672;

    // 0x140947ce8: sub rcx, r9
    rcx = t154;

    // 0x140947cf5: add r9, rcx
    r9 = t155;

    // 0x140947cfc: mov r9, qword ptr [rbp - 0x78]
    r9 = v3069;

    // 0x140947d00: mov r15, r11
    r15 = v7331;

    // 0x140947d03: imul r15, r9
    r15 = v7894;

    // 0x140947d07: sub rdx, r15
    rdx = t156;

    // 0x140947d0a: add rdx, rsi
    rdx = t157;

    // 0x140947d0d: mov rcx, rdx
    rcx = v7910;

    // 0x140947d10: imul rcx, r10
    rcx = v7918;

    // 0x140947d14: add r15, rcx
    r15 = t158;

    // 0x140947d17: sub r9, r15
    r9 = t159;

    // 0x140947d1a: mov rsi, r9
    rsi = v7932;

    // 0x140947d1d: mov r10, r9
    r10 = v7932;

    // 0x140947d20: imul rsi, qword ptr [rbp - 0x68]
    rsi = v7940;

    // 0x140947d25: add rcx, rsi
    rcx = t160;

    // 0x140947d28: sub rdx, rcx
    rdx = t161;

    // 0x140947d2b: mov r14, qword ptr [rbp - 0x58]
    r14 = v5907;

    // 0x140947d2f: imul rdx, r14
    rdx = t162;

    // 0x140947d40: mov r11, rbx
    r11 = v7778;

    // 0x140947d43: sub rcx, r15
    rcx = t163;

    // 0x140947d4d: sub rcx, rdi
    rcx = t164;

    // 0x140947d50: sub rcx, rsi
    rcx = t165;

    // 0x140947d53: sub rcx, rdx
    rcx = t166;

    // 0x140947d60: add r12, rcx
    r12 = t167;

    // 0x140947d63: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6261;

    // 0x140947d67: imul r12, rbx
    r12 = v8026;

    // 0x140947d6b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6413;

    // 0x140947d6f: or rbx, r9
    rbx = v8034;

    // 0x140947d76: lea rdi, [rsi + rdx]
    rdi = t168;

    // 0x140947d7e: sub r10, rdi
    r10 = t169;

    // 0x140947d81: sub r10, r12
    r10 = t170;

    // 0x140947d8c: mov rcx, r11
    rcx = v7979;

    // 0x140947d95: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3008;

    // 0x140947d9c: shr rdi, cl
    rdi = t171;

    // 0x140947d9f: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3048;

    // 0x140947da6: sub r10, r15
    r10 = t172;

    // 0x140947da9: add r10, rdi
    r10 = t173;

    // 0x140947dac: sub r10, rsi
    r10 = t174;

    // 0x140947daf: sub r10, rdx
    r10 = t175;

    // 0x140947db2: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4956;

    // 0x140947db6: add rcx, r13
    rcx = v8169;

    // 0x140947dbd: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5464;

    // 0x140947dd4: sub rax, qword ptr [rbp - 0x60]
    rax = v7732;

    // 0x140947de5: imul rcx, qword ptr [rbp - 0x18]
    rcx = v8220;

    // 0x140947dea: mov rsi, rcx
    rsi = v8228;

    // 0x140947df1: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7436;

    // 0x140947df5: mov r9, qword ptr [rbp - 0x68]
    r9 = v5813;

    // 0x140947df9: imul rdx, r9
    rdx = v8245;

    // 0x140947dfd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7875;

    // 0x140947e01: imul rdi, r9
    rdi = v8253;

    // 0x140947e0d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4164;

    // 0x140947e1b: imul rcx, r11
    rcx = v8276;

    // 0x140947e1f: or r9, r14
    r9 = t176;

    // 0x140947e22: mov r15, r14
    r15 = v7964;

    // 0x140947e2b: imul r11, r9
    r11 = t177;

    // 0x140947e2f: sub rax, r11
    rax = t178;

    // 0x140947e3c: add r14, rax
    r14 = t179;

    // 0x140947e3f: imul r14, rbx
    r14 = v8321;

    // 0x140947e43: sub rax, r14
    rax = t180;

    // 0x140947e50: add rsi, rax
    rsi = t181;

    // 0x140947e53: mov rax, qword ptr [rbp - 0xc0]
    rax = v7131;

    // 0x140947e5a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8040;

    // 0x140947e5e: or rdi, rax
    rdi = v8351;

    // 0x140947e61: sub r10, r12
    r10 = t182;

    // 0x140947e64: sub r10, qword ptr [rbp - 0x78]
    r10 = v8362;

    // 0x140947e74: mov rsi, rax
    rsi = v8351;

    // 0x140947e77: or rsi, rbx
    rsi = v8042;

    // 0x140947e7a: mov rax, qword ptr [rbp - 0xb0]
    rax = v7342;

    // 0x140947e81: add rax, qword ptr [rbp - 0xc8]
    rax = t183;

    // 0x140947e88: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7384;

    // 0x140947e8f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7403;

    // 0x140947e96: sub rbx, r9
    rbx = t184;

    // 0x140947e99: add rax, r9
    rax = t185;

    // 0x140947e9c: sub rbx, rdx
    rbx = t186;

    // 0x140947e9f: mov r9, qword ptr [rbp - 0x70]
    r9 = v7436;

    // 0x140947ea3: sub r9, rdx
    r9 = t187;

    // 0x140947ea6: add rax, rdx
    rax = t188;

    // 0x140947ea9: imul rbx, r15
    rbx = t189;

    // 0x140947ead: sub r9, rbx
    r9 = t190;

    // 0x140947eb0: add rax, rbx
    rax = t191;

    // 0x140947ebd: add rdx, rax
    rdx = t192;

    // 0x140947ec0: imul r9, rsi
    r9 = v8466;

    // 0x140947ec4: add rdx, r9
    rdx = t193;

    // 0x140947ec7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3176;

    // 0x140947eda: add rdi, qword ptr [rbp - 0x148]
    rdi = v3746;

    // 0x140947ee8: mov rdi, rax
    rdi = v8504;

    // 0x140947eeb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7533;

    // 0x140947ef2: sub rdx, qword ptr [rbp - 0x40]
    rdx = v8542;

    // 0x140947ef6: mov r9, qword ptr [rbp - 0x98]
    r9 = v7842;

    // 0x140947efd: sub r8, r9
    r8 = t194;

    // 0x140947f00: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8255;

    // 0x140947f04: sub r8, rbx
    r8 = t195;

    // 0x140947f07: imul r8, r15
    r8 = t196;

    // 0x140947f0b: sub rdx, r9
    rdx = t197;

    // 0x140947f0e: sub rdx, rbx
    rdx = t198;

    // 0x140947f11: sub rdx, r8
    rdx = t199;

    // 0x140947f14: imul rdx, rsi
    rdx = v8592;

    // 0x140947f29: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7799;

    // 0x140947f2d: add rsi, rax
    rsi = t200;

    // 0x140947f30: add rsi, r9
    rsi = t201;

    // 0x140947f33: add rsi, rbx
    rsi = t202;

    // 0x140947f36: add rsi, r8
    rsi = t203;

    // 0x140947f39: add rsi, rdx
    rsi = t204;

    // 0x140947f43: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7924;

    // 0x140947f4a: add rsi, rax
    rsi = t205;

    // 0x140947f4d: add rsi, qword ptr [rbp - 0x38]
    rsi = t206;

    // 0x140947f51: add rsi, r12
    rsi = t207;

    // 0x140947f54: add rsi, qword ptr [rbp - 0x78]
    rsi = v8685;

    // 0x140947f58: add rsi, r10
    rsi = v8693;

    // 0x140947f62: mov r12, rdi
    r12 = v8540;

    // 0x140947f65: mov rax, qword ptr [rbp - 0x128]
    rax = v5938;

    // 0x140947f6c: sub rax, qword ptr [rbp - 0x28]
    rax = t208;

    // 0x140947f70: sub rax, r13
    rax = v8724;

    // 0x140947f73: mov rdx, rax
    rdx = v8732;

    // 0x140947f80: add rax, rdx
    rax = t209;

    // 0x140947f83: imul rax, r15
    rax = t210;

    // 0x140947f87: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7715;

    // 0x140947f8e: add rdx, qword ptr [rbp - 0xa0]
    rdx = v7684;

    // 0x140947f95: add rdx, r13
    rdx = v8758;

    // 0x140947f98: mov rsi, rdx
    rsi = v8766;

    // 0x140947fa8: add rdx, rax
    rdx = t211;

    // 0x140947fd8: add rcx, qword ptr [rbp - 0x60]
    rcx = v8834;

    // 0x140947fe0: add rcx, r11
    rcx = t212;

    // 0x140947fe3: add rcx, r14
    rcx = t213;

    // 0x140947fe6: add rcx, qword ptr [rbp - 0x48]
    rcx = v8866;

    // 0x140947ff4: add rax, rcx
    rax = t214;

    // 0x140947ff7: add rax, qword ptr [rbp - 0x80]
    rax = t215;

    // 0x140948002: pop rbp
    rbp = v2057;

    // 0x1403cca7d: mov rsp, r12
    rsp = v8720;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7263;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8496;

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
    rax = v8521;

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
    rbx = v8648;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8701;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v8982;

    // 0x1401b0888: mov rdi, rcx
    rdi = v8926;

    // 0x1401b0895: mov rdx, rcx
    rdx = v8926;

    // 0x1401b0898: imul rdx, rax
    rdx = t216;

    // 0x1401b089c: mov rbx, rdx
    rbx = v9056;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t217;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v9056;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t218;

    // 0x1401b08aa: shr rbx, cl
    rbx = t219;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t220;

    // 0x1401b08b0: imul rbx, rax
    rbx = t221;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t222;

    // 0x1401b08c1: imul rax, rbx
    rax = t223;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t224;

    // 0x1401b08d2: xor rcx, rax
    rcx = t225;

    // 0x1401b08df: imul rax, rbx
    rax = t226;

    // 0x1401b08ed: xor r8, rax
    r8 = t227;

    // 0x1401b08fa: imul rax, rbx
    rax = t228;

    // 0x1401b0905: sub r9, rax
    r9 = t229;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x1403bc0e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14150bde8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14150bdf9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140946cb7: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140946cf0: cmp rax, r11
    *(bytes<0>*)<sym> = t314;

    // 0x140946cf3: mov r8d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x140946cf6: adc r8d, 0
    *(bytes<0>*)<sym> = t316;

    // 0x140946d0d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe800a532cbc006a6;

    // 0x140946d17: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x140946d27: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x91e5849172c6acc;

    // 0x140946d2e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x140946d3e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x91e5849172c6acb;

    // 0x140946d45: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2938;

    // 0x140946d7d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x140946d89: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t317;
    *(uint8_t*)0x7fff001fed4e = t318;
    *(uint8_t*)0x7fff001fed4d = t319;
    *(uint8_t*)0x7fff001fed4c = t320;
    *(uint8_t*)0x7fff001fed4b = t321;
    *(uint8_t*)0x7fff001fed4a = t322;
    *(uint8_t*)0x7fff001fed49 = t323;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x140946d9d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x8d;
    *(uint8_t*)0x7fff001fed3e = 0x62;
    *(uint8_t*)0x7fff001fed3d = 0x98;
    *(uint8_t*)0x7fff001fed3c = 0xe7;
    *(uint8_t*)0x7fff001fed3b = 0xfb;
    *(uint8_t*)0x7fff001fed3a = 0x7e;
    *(uint8_t*)0x7fff001fed39 = 0xd4;
    *(uint64_t*)0x7fff001fed38 = v3028;

    // 0x140946db1: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x83;
    *(uint8_t*)0x7fff001fed46 = 0x62;
    *(uint8_t*)0x7fff001fed45 = 0xea;
    *(uint8_t*)0x7fff001fed44 = 0x94;
    *(uint8_t*)0x7fff001fed43 = 0x11;
    *(uint8_t*)0x7fff001fed42 = 0xfa;
    *(uint8_t*)0x7fff001fed41 = 0x9c;
    *(uint64_t*)0x7fff001fed40 = v3048;

    // 0x140946dc3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t324;
    *(uint8_t*)0x7fff001fedbe = t325;
    *(uint8_t*)0x7fff001fedbd = t326;
    *(uint8_t*)0x7fff001fedbc = t327;
    *(uint8_t*)0x7fff001fedbb = t328;
    *(uint8_t*)0x7fff001fedba = t329;
    *(uint8_t*)0x7fff001fedb9 = t330;
    *(uint64_t*)0x7fff001fedb8 = v3069;

    // 0x140946dce: cmp rax, 0x20
    *(bytes<0>*)<sym> = t331;

    // 0x140946dd2: mov ebx, esi
    *(bytes<0>*)<sym> = t315;

    // 0x140946dd4: adc ebx, 0
    *(bytes<0>*)<sym> = t332;

    // 0x140946dea: mov edi, edx
    *(bytes<0>*)<sym> = t333;

    // 0x140946dec: and edi, eax
    *(bytes<0>*)<sym> = t334;

    // 0x140946dee: lea r14d, [rdx + 0x30]
    *(bytes<0>*)<sym> = t335;

    // 0x140946df2: and r14d, eax
    *(bytes<0>*)<sym> = t336;

    // 0x140946dff: mov r12d, r15d
    *(bytes<0>*)<sym> = t337;

    // 0x140946e02: and r12d, eax
    *(bytes<0>*)<sym> = t338;

    // 0x140946e05: cmp r14d, edi
    *(bytes<0>*)<sym> = t339;

    // 0x140946e08: adc r15d, 0
    *(bytes<0>*)<sym> = t340;

    // 0x140946e0c: and eax, r15d
    *(bytes<0>*)<sym> = t341;

    // 0x140946e1d: cmp eax, r12d
    *(bytes<0>*)<sym> = t342;

    // 0x140946e20: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v3176;

    // 0x140946e2b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd0;
    *(uint8_t*)0x7fff001fed66 = 0x97;
    *(uint8_t*)0x7fff001fed65 = 0xbd;
    *(uint8_t*)0x7fff001fed64 = 0x15;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x7b;
    *(uint8_t*)0x7fff001fed61 = 0x75;
    *(uint64_t*)0x7fff001fed60 = v3256;

    // 0x140946e36: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t343;
    *(uint8_t*)0x7fff001fed6e = t344;
    *(uint8_t*)0x7fff001fed6d = t345;
    *(uint8_t*)0x7fff001fed6c = t346;
    *(uint8_t*)0x7fff001fed6b = t347;
    *(uint8_t*)0x7fff001fed6a = t348;
    *(uint8_t*)0x7fff001fed69 = t349;
    *(uint64_t*)0x7fff001fed68 = v3269;

    // 0x140946e41: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t350;
    *(uint8_t*)0x7fff001fedc6 = t351;
    *(uint8_t*)0x7fff001fedc5 = t352;
    *(uint8_t*)0x7fff001fedc4 = t353;
    *(uint8_t*)0x7fff001fedc3 = t354;
    *(uint8_t*)0x7fff001fedc2 = t355;
    *(uint8_t*)0x7fff001fedc1 = t356;
    *(uint64_t*)0x7fff001fedc0 = v3282;

    // 0x140946e49: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t357;
    *(uint8_t*)0x7fff001fede6 = t358;
    *(uint8_t*)0x7fff001fede5 = t359;
    *(uint8_t*)0x7fff001fede4 = t360;
    *(uint8_t*)0x7fff001fede3 = t361;
    *(uint8_t*)0x7fff001fede2 = t362;
    *(uint8_t*)0x7fff001fede1 = t363;
    *(uint64_t*)0x7fff001fede0 = v3295;

    // 0x140946e54: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3308;

    // 0x140946e5f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3321;

    // 0x140946e74: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t364;
    *(uint8_t*)0x7fff001fed5e = t365;
    *(uint8_t*)0x7fff001fed5d = t366;
    *(uint8_t*)0x7fff001fed5c = t367;
    *(uint8_t*)0x7fff001fed5b = t368;
    *(uint8_t*)0x7fff001fed5a = t369;
    *(uint8_t*)0x7fff001fed59 = t370;
    *(uint64_t*)0x7fff001fed58 = v3336;

    // 0x140946e91: movzx r8d, r15w
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x140946ea6: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x8285912e8231f0ed;

    // 0x140946ebd: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x8285912e8231f0ee;

    // 0x140946ec7: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3419;

    // 0x140946ee9: cmp r9, r11
    *(bytes<0>*)<sym> = t373;

    // 0x140946eec: adc esi, 0
    *(bytes<0>*)<sym> = t374;

    // 0x140946ef6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t375;
    *(uint8_t*)0x7fff001fedfe = t376;
    *(uint8_t*)0x7fff001fedfd = t377;
    *(uint8_t*)0x7fff001fedfc = t378;
    *(uint8_t*)0x7fff001fedfb = t379;
    *(uint8_t*)0x7fff001fedfa = t380;
    *(uint8_t*)0x7fff001fedf9 = t381;
    *(uint64_t*)0x7fff001fedf8 = v3446;

    // 0x140946f07: mov esi, edx
    *(bytes<0>*)<sym> = t333;

    // 0x140946f09: and esi, eax
    *(bytes<0>*)<sym> = t382;

    // 0x140946f0b: lea r11d, [rdx + 0x68]
    *(bytes<0>*)<sym> = t383;

    // 0x140946f0f: and r11d, eax
    *(bytes<0>*)<sym> = t384;

    // 0x140946f19: mov r15d, r14d
    *(bytes<0>*)<sym> = t385;

    // 0x140946f1c: and r15d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x140946f1f: cmp r11d, esi
    *(bytes<0>*)<sym> = t387;

    // 0x140946f22: adc r14d, 0
    *(bytes<0>*)<sym> = t388;

    // 0x140946f26: mov qword ptr [r10 + rbx], rdi
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v3349;

    // 0x140946f2a: and eax, r14d
    *(bytes<0>*)<sym> = t389;

    // 0x140946f38: cmp eax, r15d
    *(bytes<0>*)<sym> = t390;

    // 0x140946f4b: movzx eax, dl
    *(bytes<0>*)<sym> = t391;
    *(bytes<0>*)<sym> = t392;

    // 0x140946f76: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3694;

    // 0x140946f7e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140946f9b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3750;

    // 0x140946fa2: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3417;

    // 0x14094706e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0xaa;
    *(uint64_t*)0x7fff001fece8 = v3746;

    // 0x140947078: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0x55;
    *(uint64_t*)0x7fff001fecf0 = v4011;

    // 0x14094708a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4036;

    // 0x140947094: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4062;

    // 0x1409470db: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4142;

    // 0x1409470ee: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4164;

    // 0x140947199: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4358;

    // 0x1409471b7: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4396;

    // 0x140947208: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4494;

    // 0x14094721a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4516;

    // 0x14094735a: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v4886;

    // 0x14094738d: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v4956;

    // 0x1409473d7: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5045;

    // 0x14094741a: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5125;

    // 0x140947484: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x43;
    *(uint8_t*)0x7fff001fed16 = 0xfb;
    *(uint8_t*)0x7fff001fed15 = 0x6b;
    *(uint8_t*)0x7fff001fed14 = 0x6b;
    *(uint8_t*)0x7fff001fed13 = 0x3f;
    *(uint8_t*)0x7fff001fed12 = 0x30;
    *(uint8_t*)0x7fff001fed11 = 0x1a;
    *(uint64_t*)0x7fff001fed10 = v5246;

    // 0x14094749e: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5177;

    // 0x1409474c5: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0xaa;
    *(uint64_t*)0x28 = v5321;

    // 0x1409474cb: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5334;

    // 0x1409474d9: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x26;
    *(uint8_t*)0x7fff001fecfd = 0xc3;
    *(uint8_t*)0x7fff001fecfc = 0x5f;
    *(uint8_t*)0x7fff001fecfb = 0xfc;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xa;
    *(uint64_t*)0x7fff001fecf8 = v5363;

    // 0x14094752c: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x4d;
    *(uint8_t*)0x7fff001fed06 = 0xa;
    *(uint8_t*)0x7fff001fed05 = 0xfd;
    *(uint8_t*)0x7fff001fed04 = 0x3d;
    *(uint8_t*)0x7fff001fed03 = 0x19;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xbc;
    *(uint64_t*)0x7fff001fed00 = v5464;

    // 0x14094753d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5488;

    // 0x140947658: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5813;

    // 0x14094769b: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5893;

    // 0x14094769f: and eax, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x1409476a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t394;
    *(uint8_t*)0x7fff001fedde = t395;
    *(uint8_t*)0x7fff001feddd = t396;
    *(uint8_t*)0x7fff001feddc = t397;
    *(uint8_t*)0x7fff001feddb = t398;
    *(uint8_t*)0x7fff001fedda = t399;
    *(uint8_t*)0x7fff001fedd9 = t400;
    *(uint64_t*)0x7fff001fedd8 = v5907;

    // 0x1409476b2: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t401;
    *(uint8_t*)0x7fff001fed0e = t402;
    *(uint8_t*)0x7fff001fed0d = t403;
    *(uint8_t*)0x7fff001fed0c = t404;
    *(uint8_t*)0x7fff001fed0b = t405;
    *(uint8_t*)0x7fff001fed0a = t406;
    *(uint8_t*)0x7fff001fed09 = t407;
    *(uint64_t*)0x7fff001fed08 = v5938;

    // 0x140947793: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xfc;
    *(uint8_t*)0x7fff001fed26 = 0xf5;
    *(uint8_t*)0x7fff001fed25 = 0x42;
    *(uint8_t*)0x7fff001fed24 = 0x1a;
    *(uint8_t*)0x7fff001fed23 = 0xa5;
    *(uint8_t*)0x7fff001fed22 = 0x6c;
    *(uint8_t*)0x7fff001fed21 = 0x31;
    *(uint64_t*)0x7fff001fed20 = v5966;

    // 0x14094779d: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6211;

    // 0x1409477a1: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x3;
    *(uint8_t*)0x7fff001fed2e = 0xa;
    *(uint8_t*)0x7fff001fed2d = 0xbd;
    *(uint8_t*)0x7fff001fed2c = 0xe5;
    *(uint8_t*)0x7fff001fed2b = 0x5a;
    *(uint8_t*)0x7fff001fed2a = 0x93;
    *(uint8_t*)0x7fff001fed29 = 0xce;
    *(uint64_t*)0x7fff001fed28 = v5831;

    // 0x1409477c0: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6261;

    // 0x14094780b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa89c1949242776af;

    // 0x14094783b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6413;

    // 0x14094797a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x16f35fa83557e661;

    // 0x140947a15: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t408;
    *(uint8_t*)0x7fff001fedb6 = t409;
    *(uint8_t*)0x7fff001fedb5 = t410;
    *(uint8_t*)0x7fff001fedb4 = t411;
    *(uint8_t*)0x7fff001fedb3 = t412;
    *(uint8_t*)0x7fff001fedb2 = t413;
    *(uint8_t*)0x7fff001fedb1 = t414;
    *(uint64_t*)0x7fff001fedb0 = v7004;

    // 0x140947a8b: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7131;

    // 0x140947aee: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v7012;

    // 0x140947af1: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
    *(uint64_t*)0x7fff001fee48 = v7263;

    // 0x140947b0c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xf9;
    *(uint8_t*)0x7fff001fed6e = 0xa4;
    *(uint8_t*)0x7fff001fed6d = 0x20;
    *(uint8_t*)0x7fff001fed6c = 0xe8;
    *(uint8_t*)0x7fff001fed6b = 0x1b;
    *(uint8_t*)0x7fff001fed6a = 0x96;
    *(uint8_t*)0x7fff001fed69 = 0xc6;
    *(uint64_t*)0x7fff001fed68 = v7297;

    // 0x140947b30: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t429;
    *(uint8_t*)0x7fff001fed86 = t430;
    *(uint8_t*)0x7fff001fed85 = t431;
    *(uint8_t*)0x7fff001fed84 = t432;
    *(uint8_t*)0x7fff001fed83 = t433;
    *(uint8_t*)0x7fff001fed82 = t434;
    *(uint8_t*)0x7fff001fed81 = t435;
    *(uint64_t*)0x7fff001fed80 = v7342;

    // 0x140947b57: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t436;
    *(uint8_t*)0x7fff001fed7e = t437;
    *(uint8_t*)0x7fff001fed7d = t438;
    *(uint8_t*)0x7fff001fed7c = t439;
    *(uint8_t*)0x7fff001fed7b = t440;
    *(uint8_t*)0x7fff001fed7a = t441;
    *(uint8_t*)0x7fff001fed79 = t442;
    *(uint64_t*)0x7fff001fed78 = v7384;

    // 0x140947b62: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t443;
    *(uint8_t*)0x7fff001fed8e = t444;
    *(uint8_t*)0x7fff001fed8d = t445;
    *(uint8_t*)0x7fff001fed8c = t446;
    *(uint8_t*)0x7fff001fed8b = t447;
    *(uint8_t*)0x7fff001fed8a = t448;
    *(uint8_t*)0x7fff001fed89 = t449;
    *(uint64_t*)0x7fff001fed88 = v7403;

    // 0x140947b75: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t450;
    *(uint8_t*)0x7fff001fedc6 = t451;
    *(uint8_t*)0x7fff001fedc5 = t452;
    *(uint8_t*)0x7fff001fedc4 = t453;
    *(uint8_t*)0x7fff001fedc3 = t454;
    *(uint8_t*)0x7fff001fedc2 = t455;
    *(uint8_t*)0x7fff001fedc1 = t456;
    *(uint64_t*)0x7fff001fedc0 = v7436;

    // 0x140947b88: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7468;

    // 0x140947baf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t457;
    *(uint8_t*)0x7fff001fee16 = t458;
    *(uint8_t*)0x7fff001fee15 = t459;
    *(uint8_t*)0x7fff001fee14 = t460;
    *(uint8_t*)0x7fff001fee13 = t461;
    *(uint8_t*)0x7fff001fee12 = t462;
    *(uint8_t*)0x7fff001fee11 = t463;
    *(uint64_t*)0x7fff001fee10 = v7504;

    // 0x140947bce: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t464;
    *(uint8_t*)0x7fff001fed5e = t465;
    *(uint8_t*)0x7fff001fed5d = t466;
    *(uint8_t*)0x7fff001fed5c = t467;
    *(uint8_t*)0x7fff001fed5b = t468;
    *(uint8_t*)0x7fff001fed5a = t469;
    *(uint8_t*)0x7fff001fed59 = t470;
    *(uint64_t*)0x7fff001fed58 = v7533;

    // 0x140947c4f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x14;
    *(uint8_t*)0x7fff001fed96 = 0x15;
    *(uint8_t*)0x7fff001fed95 = 0xea;
    *(uint8_t*)0x7fff001fed94 = 0xf6;
    *(uint8_t*)0x7fff001fed93 = 0xc6;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0x30;
    *(uint64_t*)0x7fff001fed90 = v7684;

    // 0x140947c6b: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7715;

    // 0x140947c92: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7746;

    // 0x140947c9a: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7761;

    // 0x140947cbc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t471;
    *(uint8_t*)0x7fff001fee16 = t472;
    *(uint8_t*)0x7fff001fee15 = t473;
    *(uint8_t*)0x7fff001fee14 = t474;
    *(uint8_t*)0x7fff001fee13 = t475;
    *(uint8_t*)0x7fff001fee12 = t476;
    *(uint8_t*)0x7fff001fee11 = t477;
    *(uint64_t*)0x7fff001fee10 = v7799;

    // 0x140947cde: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t478;
    *(uint8_t*)0x7fff001fed9e = t479;
    *(uint8_t*)0x7fff001fed9d = t480;
    *(uint8_t*)0x7fff001fed9c = t481;
    *(uint8_t*)0x7fff001fed9b = t482;
    *(uint8_t*)0x7fff001fed9a = t483;
    *(uint8_t*)0x7fff001fed99 = t484;
    *(uint64_t*)0x7fff001fed98 = v7842;

    // 0x140947cf8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
    *(uint64_t*)0x7fff001fee20 = v7875;

    // 0x140947d46: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t492;
    *(uint8_t*)0x7fff001fedae = t493;
    *(uint8_t*)0x7fff001fedad = t494;
    *(uint8_t*)0x7fff001fedac = t495;
    *(uint8_t*)0x7fff001fedab = t496;
    *(uint8_t*)0x7fff001fedaa = t497;
    *(uint8_t*)0x7fff001feda9 = t498;
    *(uint64_t*)0x7fff001feda8 = v7924;

    // 0x140947d72: or qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8040;

    // 0x140947d7a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t499;
    *(uint8_t*)0x7fff001fedfe = t500;
    *(uint8_t*)0x7fff001fedfd = t501;
    *(uint8_t*)0x7fff001fedfc = t502;
    *(uint8_t*)0x7fff001fedfb = t503;
    *(uint8_t*)0x7fff001fedfa = t504;
    *(uint8_t*)0x7fff001fedf9 = t505;
    *(uint64_t*)0x7fff001fedf8 = v8065;

    // 0x140947d88: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8094;

    // 0x140947db9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x43;
    *(uint8_t*)0x7fff001fee0e = 0x7e;
    *(uint8_t*)0x7fff001fee0d = 0x2d;
    *(uint8_t*)0x7fff001fee0c = 0xe1;
    *(uint8_t*)0x7fff001fee0b = 0xc6;
    *(uint8_t*)0x7fff001fee0a = 0x34;
    *(uint8_t*)0x7fff001fee09 = 0xbb;
    *(uint64_t*)0x7fff001fee08 = v8171;

    // 0x140947ded: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x3;
    *(uint8_t*)0x7fff001fee2e = 0xa;
    *(uint8_t*)0x7fff001fee2d = 0xbd;
    *(uint8_t*)0x7fff001fee2c = 0xe5;
    *(uint8_t*)0x7fff001fee2b = 0x5a;
    *(uint8_t*)0x7fff001fee2a = 0xa2;
    *(uint8_t*)0x7fff001fee29 = 0x59;
    *(uint64_t*)0x7fff001fee28 = v8228;

    // 0x140947e05: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
    *(uint64_t*)0x7fff001fee20 = v8255;

    // 0x140947e70: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8382;

    // 0x140947ece: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t513;
    *(uint8_t*)0x7fff001fee76 = t514;
    *(uint8_t*)0x7fff001fee75 = t515;
    *(uint8_t*)0x7fff001fee74 = t516;
    *(uint8_t*)0x7fff001fee73 = t517;
    *(uint8_t*)0x7fff001fee72 = t518;
    *(uint8_t*)0x7fff001fee71 = t519;
    *(uint64_t*)0x7fff001fee70 = v8496;

    // 0x140947ee1: mov qword ptr [rax + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0xaa;
    *(uint64_t*)0x7fff001fef30 = v8521;

    // 0x140947f3c: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v8648;

    // 0x140947f5b: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v8701;

    // 0x140947fab: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t534;
    *(uint8_t*)0x7fff001fefde = t535;
    *(uint8_t*)0x7fff001fefdd = t536;
    *(uint8_t*)0x7fff001fefdc = t537;
    *(uint8_t*)0x7fff001fefdb = t538;
    *(uint8_t*)0x7fff001fefda = t539;
    *(uint8_t*)0x7fff001fefd9 = t540;
    *(uint64_t*)0x7fff001fefd8 = v8786;

    // 0x140947fca: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8815;

    // 0x1403cca80: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xca;
    *(uint64_t*)0x7fff001fee38 = 0x1403cca85;

    // 0x1403cca8d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xca;
    *(uint64_t*)0x7fff001feff8 = 0x1403cca91;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t541;
    *(uint8_t*)0x7fff001feff6 = t542;
    *(uint8_t*)0x7fff001feff5 = t543;
    *(uint8_t*)0x7fff001feff4 = t544;
    *(uint8_t*)0x7fff001feff3 = t545;
    *(uint8_t*)0x7fff001feff2 = t546;
    *(uint8_t*)0x7fff001feff1 = t547;
    *(uint64_t*)0x7fff001feff0 = v8946;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t548;
    *(uint8_t*)0x7fff001fefee = t549;
    *(uint8_t*)0x7fff001fefed = t550;
    *(uint8_t*)0x7fff001fefec = t551;
    *(uint8_t*)0x7fff001fefeb = t552;
    *(uint8_t*)0x7fff001fefea = t553;
    *(uint8_t*)0x7fff001fefe9 = t554;
    *(uint64_t*)0x7fff001fefe8 = v8978;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t555;
    *(uint8_t*)0x7fff001fefe6 = t556;
    *(uint8_t*)0x7fff001fefe5 = t557;
    *(uint8_t*)0x7fff001fefe4 = t558;
    *(uint8_t*)0x7fff001fefe3 = t559;
    *(uint8_t*)0x7fff001fefe2 = t560;
    *(uint8_t*)0x7fff001fefe1 = t561;
    *(uint64_t*)0x7fff001fefe0 = v8976;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;
```
