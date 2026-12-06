# Devirtualized pseudocode — chain driver_14047c7ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c7ba` |
| seed | `0xf79e7280b1b4bc07` |
| insns_emulated | `4000` |
| expected_insns | `1177` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7b430c4271eee0c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1423 |
| raw mem_writes | 8025 |
| stmts after lifting | 5164 |
| constant-only writes before fold | 3345 |
| constant-only writes after fold  | 3345 |
| byte-stores coalesced | 405 |
| stmts killed by DCE | 2576 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.94 |

## Final register state (meta.final_regs)

```
   rax = 0x142d3816341e0b7c
   rcx = 0x665b161530676061
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee88
   rip = 0x7b430c4271eee0c4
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
  t124 = (v6924 - v6723)
  t125 = (v6940 + v6932)
  t126 = (v6958 + v6183)
  t127 = (v6966 + v6503)
  t128 = (v6974 + v6723)
  t129 = (v6990 + v6982)
  t130 = -(v7038)
  t131 = concat(extract<63:8>(v6503), 0x0)
  t132 = (v7120 * v7040)
  t133 = (v7038 + v7127)
  t134 = (v7178 - v7170)
  t135 = (v7127 + v7188)
  t136 = (v7162 & v3008)
  t137 = (v7200 - v7170)
  t138 = (v7207 - v7188)
  t139 = (v7188 + v7170)
  t140 = -(v7192)
  t141 = (v7251 + v7259)
  t142 = (v7304 - v7297)
  t143 = (v7306 + v7338)
  t144 = (v7366 - v7342)
  t145 = (v7382 + v7374)
  t146 = (v7418 - v7342)
  t147 = (v7420 - v7403)
  t148 = (v7428 + v7338)
  t149 = (v7490 * v7486)
  t150 = (v7492 + v3048)
  t151 = (v7519 + v7504)
  t152 = (v7488 - v7521)
  t153 = (v7523 + v7531)
  t154 = (v7668 - v7521)
  t155 = (v7818 - v7799)
  t156 = (v7820 + v7828)
  t157 = (v7857 - v7842)
  t158 = (v7873 + v7865)
  t159 = (v7789 - v7898)
  t160 = (v7902 + v7828)
  t161 = (v7898 + v7920)
  t162 = (v7894 - v7924)
  t163 = (v7920 + v7944)
  t164 = (v7910 - v7948)
  t165 = (v7956 * v7964)
  t166 = (v7972 - v7924)
  t167 = (v7981 - v7787)
  t168 = (v8000 - v7944)
  t169 = (v8008 - v7966)
  t170 = (v8024 + v8016)
  t171 = (v7944 + v7966)
  t172 = (v7942 - v8065)
  t173 = (v8078 - v8036)
  t174 = (v8126 >> 0x2a)
  t175 = (v8135 - v7924)
  t176 = (v8137 + v8128)
  t177 = (v8145 - v7944)
  t178 = (v8153 - v7966)
  t179 = (v8247 | v7964)
  t180 = (v8299 * v8282)
  t181 = (v8291 - v8307)
  t182 = (v8319 + v8311)
  t183 = (v8311 - v8329)
  t184 = (v8341 + v8333)
  t185 = (v8161 - v8036)
  t186 = (v8406 + v7297)
  t187 = (v8416 - v8418)
  t188 = (v8408 + v8418)
  t189 = (v8420 - v8249)
  t190 = (v8444 - v8249)
  t191 = (v8428 + v8249)
  t192 = (v8436 * v8289)
  t193 = (v8446 - v8462)
  t194 = (v8454 + v8462)
  t195 = (v8482 + v8474)
  t196 = (v8484 + v8492)
  t197 = (v7830 - v8552)
  t198 = (v8554 - v8562)
  t199 = (v8564 * v8289)
  t200 = (v8544 - v8552)
  t201 = (v8576 - v8562)
  t202 = (v8584 - v8572)
  t203 = (v8614 + v8606)
  t204 = (v8616 + v8552)
  t205 = (v8624 + v8562)
  t206 = (v8632 + v8572)
  t207 = (v8640 + v8600)
  t208 = (v8667 + v8606)
  t209 = (v8669 + v8065)
  t210 = (v8677 + v8036)
  t211 = (v8693 + v8378)
  t212 = (v8722 - v8171)
  t213 = (v8742 + v8740)
  t214 = (v8744 * v8289)
  t215 = (v8778 + v8752)
  t216 = (v8850 + v8307)
  t217 = (v8858 + v8329)
  t218 = (v8866 + v8382)
  t219 = (v8882 + v8874)
  t220 = (v8884 + v7004)
  t221 = zext<?>(v9706)
  t222 = zext<?>(v9783)
  t223 = zext<?>(v9860)
  t224 = zext<?>(v10013)
  t225 = zext<?>(v10242)
  t226 = zext<?>(v10281)
  t227 = zext<?>(v10358)
  t228 = zext<?>(v10473)
  t229 = zext<?>(v10512)
  t230 = zext<?>(v10551)
  t231 = (v10693 << 0x2a)
  t232 = (v10695 | v8926)
  t233 = (v10799 ^ v10702)
  t234 = zext<?>(v11761)
  t235 = zext<?>(v11838)
  t236 = zext<?>(v12257)
  t237 = zext<?>(v12334)
  t238 = zext<?>(v12449)
  t239 = (v12839 ^ v12673)
  t240 = (v13057 * v13055)
  t241 = (v13063 >> 0x20)
  t242 = (v13072 >> 0x3c)
  t243 = (v13065 >> (zext<64>(extract<7:0>(v13074)) & 0x3f))
  t244 = (v13081 ^ v13059)
  t245 = (v13088 * v13055)
  t246 = (v13095 ^ v13053)
  t247 = (v13106 * v13099)
  t248 = (v13112 ^ v13053)
  t249 = (v13114 ^ v13108)
  t250 = (v13128 * v13099)
  t251 = (v13134 ^ v13130)
  t252 = (v13143 * v13099)
  t253 = (v13149 - v13145)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = (v2809 - v2800)
  t339 = extract<31:0>(v2818)
  t340 = (v2833 + zext<?>(v2827))
  t341 = extract<63:56>(v3008)
  t342 = extract<55:48>(v3008)
  t343 = extract<47:40>(v3008)
  t344 = extract<39:32>(v3008)
  t345 = extract<31:24>(v3008)
  t346 = extract<23:16>(v3008)
  t347 = extract<15:8>(v3008)
  t348 = extract<63:56>(v3069)
  t349 = extract<55:48>(v3069)
  t350 = extract<47:40>(v3069)
  t351 = extract<39:32>(v3069)
  t352 = extract<31:24>(v3069)
  t353 = extract<23:16>(v3069)
  t354 = extract<15:8>(v3069)
  t355 = (v3090 - 0x20)
  t356 = (v3105 + zext<?>(v3099))
  t357 = extract<31:0>(v2792)
  t358 = (v3145 & 0x1ffffff)
  t359 = extract<31:0>((0x30 + v2792))
  t360 = (v3156 & 0x1ffffff)
  t361 = extract<31:0>(v3169)
  t362 = (v3178 & 0x1ffffff)
  t363 = (v3159 - v3148)
  t364 = (extract<31:0>(v3169) + zext<?>(v3191))
  t365 = (0x1ffffff & v3197)
  t366 = (v3206 - v3181)
  t367 = extract<63:56>(v3269)
  t368 = extract<55:48>(v3269)
  t369 = extract<47:40>(v3269)
  t370 = extract<39:32>(v3269)
  t371 = extract<31:24>(v3269)
  t372 = extract<23:16>(v3269)
  t373 = extract<15:8>(v3269)
  t374 = extract<63:56>(v3282)
  t375 = extract<55:48>(v3282)
  t376 = extract<47:40>(v3282)
  t377 = extract<39:32>(v3282)
  t378 = extract<31:24>(v3282)
  t379 = extract<23:16>(v3282)
  t380 = extract<15:8>(v3282)
  t381 = extract<63:56>(v3295)
  t382 = extract<55:48>(v3295)
  t383 = extract<47:40>(v3295)
  t384 = extract<39:32>(v3295)
  t385 = extract<31:24>(v3295)
  t386 = extract<23:16>(v3295)
  t387 = extract<15:8>(v3295)
  t388 = extract<63:56>(v3336)
  t389 = extract<55:48>(v3336)
  t390 = extract<47:40>(v3336)
  t391 = extract<39:32>(v3336)
  t392 = extract<31:24>(v3336)
  t393 = extract<23:16>(v3336)
  t394 = extract<15:8>(v3336)
  t395 = (extract<15:0>(v3230) + zext<?>(v3239))
  t396 = zext<?>(v3368)
  t397 = (v3458 - v2800)
  t398 = (extract<31:0>(v2818) + zext<?>(v3467))
  t399 = extract<63:56>(v3446)
  t400 = extract<55:48>(v3446)
  t401 = extract<47:40>(v3446)
  t402 = extract<39:32>(v3446)
  t403 = extract<31:24>(v3446)
  t404 = extract<23:16>(v3446)
  t405 = extract<15:8>(v3446)
  t406 = (v3522 & 0x3fffffff)
  t407 = extract<31:0>((0x68 + v2792))
  t408 = (v3533 & 0x3fffffff)
  t409 = extract<31:0>(v3546)
  t410 = (v3553 & 0x3fffffff)
  t411 = (v3536 - v3525)
  t412 = (extract<31:0>(v3546) + zext<?>(v3566))
  t413 = (0x3fffffff & v3572)
  t414 = (v3592 - v3556)
  t415 = (extract<7:0>(v3614) + zext<?>(v3623))
  t416 = zext<?>(v3646)
  t417 = extract<63:56>(v3694)
  t418 = extract<55:48>(v3694)
  t419 = extract<47:40>(v3694)
  t420 = extract<39:32>(v3694)
  t421 = extract<31:24>(v3694)
  t422 = extract<23:16>(v3694)
  t423 = extract<15:8>(v3694)
  t424 = (extract<31:0>(v5849) & 0x1)
  t425 = extract<63:56>(v5907)
  t426 = extract<55:48>(v5907)
  t427 = extract<47:40>(v5907)
  t428 = extract<39:32>(v5907)
  t429 = extract<31:24>(v5906)
  t430 = extract<23:16>(v5906)
  t431 = extract<15:8>(v5906)
  t432 = extract<63:56>(v5938)
  t433 = extract<55:48>(v5938)
  t434 = extract<47:40>(v5938)
  t435 = extract<39:32>(v5938)
  t436 = extract<31:24>(v5938)
  t437 = extract<23:16>(v5938)
  t438 = extract<15:8>(v5938)
  t439 = extract<63:56>(v7004)
  t440 = extract<55:48>(v7004)
  t441 = extract<47:40>(v7004)
  t442 = extract<39:32>(v7004)
  t443 = extract<31:24>(v7004)
  t444 = extract<23:16>(v7004)
  t445 = extract<15:8>(v7004)
  t446 = extract<63:56>(v7012)
  t447 = extract<55:48>(v7012)
  t448 = extract<47:40>(v7012)
  t449 = extract<39:32>(v7012)
  t450 = extract<31:24>(v7012)
  t451 = extract<23:16>(v7012)
  t452 = extract<15:8>(v7012)
  t453 = extract<63:56>(v7263)
  t454 = extract<55:48>(v7263)
  t455 = extract<47:40>(v7263)
  t456 = extract<39:32>(v7263)
  t457 = extract<31:24>(v7263)
  t458 = extract<23:16>(v7263)
  t459 = extract<15:8>(v7263)
  t460 = extract<63:56>(v7342)
  t461 = extract<55:48>(v7342)
  t462 = extract<47:40>(v7342)
  t463 = extract<39:32>(v7342)
  t464 = extract<31:24>(v7342)
  t465 = extract<23:16>(v7342)
  t466 = extract<15:8>(v7342)
  t467 = extract<63:56>(v7384)
  t468 = extract<55:48>(v7384)
  t469 = extract<47:40>(v7384)
  t470 = extract<39:32>(v7384)
  t471 = extract<31:24>(v7384)
  t472 = extract<23:16>(v7384)
  t473 = extract<15:8>(v7384)
  t474 = extract<63:56>(v7403)
  t475 = extract<55:48>(v7403)
  t476 = extract<47:40>(v7403)
  t477 = extract<39:32>(v7403)
  t478 = extract<31:24>(v7403)
  t479 = extract<23:16>(v7403)
  t480 = extract<15:8>(v7403)
  t481 = extract<63:56>(v7436)
  t482 = extract<55:48>(v7436)
  t483 = extract<47:40>(v7436)
  t484 = extract<39:32>(v7436)
  t485 = extract<31:24>(v7436)
  t486 = extract<23:16>(v7436)
  t487 = extract<15:8>(v7436)
  t488 = extract<63:56>(v7504)
  t489 = extract<55:48>(v7504)
  t490 = extract<47:40>(v7504)
  t491 = extract<39:32>(v7504)
  t492 = extract<31:24>(v7504)
  t493 = extract<23:16>(v7504)
  t494 = extract<15:8>(v7504)
  t495 = extract<63:56>(v7533)
  t496 = extract<55:48>(v7533)
  t497 = extract<47:40>(v7533)
  t498 = extract<39:32>(v7533)
  t499 = extract<31:24>(v7533)
  t500 = extract<23:16>(v7533)
  t501 = extract<15:8>(v7533)
  t502 = extract<63:56>(v7799)
  t503 = extract<55:48>(v7799)
  t504 = extract<47:40>(v7799)
  t505 = extract<39:32>(v7799)
  t506 = extract<31:24>(v7799)
  t507 = extract<23:16>(v7799)
  t508 = extract<15:8>(v7799)
  t509 = extract<63:56>(v7842)
  t510 = extract<55:48>(v7842)
  t511 = extract<47:40>(v7842)
  t512 = extract<39:32>(v7842)
  t513 = extract<31:24>(v7842)
  t514 = extract<23:16>(v7842)
  t515 = extract<15:8>(v7842)
  t516 = extract<63:56>(v7875)
  t517 = extract<55:48>(v7875)
  t518 = extract<47:40>(v7875)
  t519 = extract<39:32>(v7875)
  t520 = extract<31:24>(v7875)
  t521 = extract<23:16>(v7875)
  t522 = extract<15:8>(v7875)
  t523 = extract<63:56>(v7924)
  t524 = extract<55:48>(v7924)
  t525 = extract<47:40>(v7924)
  t526 = extract<39:32>(v7924)
  t527 = extract<31:24>(v7924)
  t528 = extract<23:16>(v7924)
  t529 = extract<15:8>(v7924)
  t530 = extract<63:56>(v8065)
  t531 = extract<55:48>(v8065)
  t532 = extract<47:40>(v8065)
  t533 = extract<39:32>(v8065)
  t534 = extract<31:24>(v8065)
  t535 = extract<23:16>(v8065)
  t536 = extract<15:8>(v8065)
  t537 = extract<63:56>(v8255)
  t538 = extract<55:48>(v8255)
  t539 = extract<47:40>(v8255)
  t540 = extract<39:32>(v8255)
  t541 = extract<31:24>(v8255)
  t542 = extract<23:16>(v8255)
  t543 = extract<15:8>(v8255)
  t544 = extract<63:56>(v8382)
  t545 = extract<55:48>(v8382)
  t546 = extract<47:40>(v8382)
  t547 = extract<39:32>(v8382)
  t548 = extract<31:24>(v8382)
  t549 = extract<23:16>(v8382)
  t550 = extract<15:8>(v8382)
  t551 = extract<63:56>(v8496)
  t552 = extract<55:48>(v8496)
  t553 = extract<47:40>(v8496)
  t554 = extract<39:32>(v8496)
  t555 = extract<31:24>(v8496)
  t556 = extract<23:16>(v8496)
  t557 = extract<15:8>(v8496)
  t558 = extract<63:56>(v8648)
  t559 = extract<55:48>(v8648)
  t560 = extract<47:40>(v8648)
  t561 = extract<39:32>(v8648)
  t562 = extract<31:24>(v8648)
  t563 = extract<23:16>(v8648)
  t564 = extract<15:8>(v8648)
  t565 = extract<63:56>(v8701)
  t566 = extract<55:48>(v8701)
  t567 = extract<47:40>(v8701)
  t568 = extract<39:32>(v8701)
  t569 = extract<31:24>(v8701)
  t570 = extract<23:16>(v8701)
  t571 = extract<15:8>(v8701)
  t572 = extract<63:56>(v8786)
  t573 = extract<55:48>(v8786)
  t574 = extract<47:40>(v8786)
  t575 = extract<39:32>(v8786)
  t576 = extract<31:24>(v8786)
  t577 = extract<23:16>(v8786)
  t578 = extract<15:8>(v8786)
  t579 = extract<63:56>(v8926)
  t580 = extract<55:48>(v8926)
  t581 = extract<47:40>(v8926)
  t582 = extract<39:32>(v8926)
  t583 = extract<31:24>(v8926)
  t584 = extract<23:16>(v8926)
  t585 = extract<15:8>(v8926)
  t586 = extract<63:56>(v8932)
  t587 = extract<55:48>(v8932)
  t588 = extract<47:40>(v8932)
  t589 = extract<39:32>(v8932)
  t590 = extract<31:24>(v8932)
  t591 = extract<23:16>(v8932)
  t592 = extract<15:8>(v8932)
  t593 = extract<63:56>(v8938)
  t594 = extract<55:48>(v8938)
  t595 = extract<47:40>(v8938)
  t596 = extract<39:32>(v8938)
  t597 = extract<31:24>(v8938)
  t598 = extract<23:16>(v8938)
  t599 = extract<15:8>(v8938)
  t600 = extract<63:56>(v8946)
  t601 = extract<55:48>(v8946)
  t602 = extract<47:40>(v8946)
  t603 = extract<39:32>(v8946)
  t604 = extract<31:24>(v8946)
  t605 = extract<23:16>(v8946)
  t606 = extract<15:8>(v8946)
  t607 = extract<63:56>(v8976)
  t608 = extract<55:48>(v8976)
  t609 = extract<47:40>(v8976)
  t610 = extract<39:32>(v8976)
  t611 = extract<31:24>(v8976)
  t612 = extract<23:16>(v8976)
  t613 = extract<15:8>(v8976)
  t614 = extract<63:56>(v8956)
  t615 = extract<55:48>(v8956)
  t616 = extract<47:40>(v8956)
  t617 = extract<39:32>(v8956)
  t618 = extract<31:24>(v8956)
  t619 = extract<23:16>(v8956)
  t620 = extract<15:8>(v8956)
  t621 = extract<63:56>(v8960)
  t622 = extract<55:48>(v8960)
  t623 = extract<47:40>(v8960)
  t624 = extract<39:32>(v8960)
  t625 = extract<31:24>(v8960)
  t626 = extract<23:16>(v8960)
  t627 = extract<15:8>(v8960)
  t628 = extract<63:56>(v8962)
  t629 = extract<55:48>(v8962)
  t630 = extract<47:40>(v8962)
  t631 = extract<39:32>(v8962)
  t632 = extract<31:24>(v8962)
  t633 = extract<23:16>(v8962)
  t634 = extract<15:8>(v8962)
  t635 = extract<63:56>(v8968)
  t636 = extract<55:48>(v8968)
  t637 = extract<47:40>(v8968)
  t638 = extract<39:32>(v8968)
  t639 = extract<31:24>(v8968)
  t640 = extract<23:16>(v8968)
  t641 = extract<15:8>(v8968)
  t642 = extract<63:56>(v9348)
  t643 = extract<55:48>(v9348)
  t644 = extract<47:40>(v9348)
  t645 = extract<39:32>(v9348)
  t646 = extract<31:24>(v9348)
  t647 = extract<23:16>(v9348)
  t648 = extract<15:8>(v9348)
  t649 = extract<63:56>(v8978)
  t650 = extract<55:48>(v8978)
  t651 = extract<47:40>(v8978)
  t652 = extract<39:32>(v8978)
  t653 = extract<31:24>(v8978)
  t654 = extract<23:16>(v8978)
  t655 = extract<15:8>(v8978)
  t656 = extract<63:56>(v8982)
  t657 = extract<55:48>(v8982)
  t658 = extract<47:40>(v8982)
  t659 = extract<39:32>(v8982)
  t660 = extract<31:24>(v8982)
  t661 = extract<23:16>(v8982)
  t662 = extract<15:8>(v8982)
  t663 = concat(v9039, v9040, v9041, v9042, v9043, v9044, v9045, v9046, v9020, v9021, v9022, v9023, v9024, v9025, v9026, v9027)
  t664 = concat(v9069, v9070, v9071, v9072, v9073, v9074, v9075, v9076, v9050, v9051, v9052, v9053, v9054, v9055, v9056, v9057)
  t665 = concat(v9110, v9111, v9112, v9113, v9114, v9115, v9116, v9117, v9099, v9100, v9101, v9102, v9103, v9104, v9105, v9106)
  t666 = concat(v9216, v9217, v9218, v9219, v9220, v9221, v9222, v9223, v9178, v9179, v9180, v9181, v9182, v9183, v9184, v9185)
  t667 = concat(v9406, v9407, v9408, v9409, v9410, v9411, v9412, v9413, v9395, v9396, v9397, v9398, v9399, v9400, v9401, v9402)
  t668 = concat(v9428, v9429, v9430, v9431, v9432, v9433, v9434, v9435, v9417, v9418, v9419, v9420, v9421, v9422, v9423, v9424)
  t669 = concat(v9469, v9470, v9471, v9472, v9473, v9474, v9475, v9476, v9450, v9451, v9452, v9453, v9454, v9455, v9456, v9457)
  t670 = concat(v9529, v9530, v9531, v9532, v9533, v9534, v9535, v9536, v9510, v9511, v9512, v9513, v9514, v9515, v9516, v9517)
  t671 = concat(v9559, v9560, v9561, v9562, v9563, v9564, v9565, v9566, v9540, v9541, v9542, v9543, v9544, v9545, v9546, v9547)
  t672 = concat(v9570, v9571, v9572, v9573, v9574, v9575, v9576, v9577, v9551, v9552, v9553, v9554, v9555, v9556, v9557, v9558)
  t673 = extract<63:56>(v10685)
  t674 = extract<55:48>(v10685)
  t675 = extract<47:40>(v10685)
  t676 = extract<39:32>(v10685)
  t677 = extract<31:24>(v10685)
  t678 = extract<23:16>(v10685)
  t679 = extract<15:8>(v10685)
  t680 = extract<63:56>(v10691)
  t681 = extract<55:48>(v10691)
  t682 = extract<47:40>(v10691)
  t683 = extract<39:32>(v10691)
  t684 = extract<31:24>(v10691)
  t685 = extract<23:16>(v10691)
  t686 = extract<15:8>(v10691)
  t687 = extract<63:56>(v10801)
  t688 = extract<55:48>(v10801)
  t689 = extract<47:40>(v10801)
  t690 = extract<39:32>(v10801)
  t691 = extract<31:24>(v10801)
  t692 = extract<23:16>(v10801)
  t693 = extract<15:8>(v10801)
  t694 = extract<63:56>(v10911)
  t695 = extract<55:48>(v10911)
  t696 = extract<47:40>(v10911)
  t697 = extract<39:32>(v10911)
  t698 = extract<31:24>(v10911)
  t699 = extract<23:16>(v10911)
  t700 = extract<15:8>(v10911)
  t701 = extract<63:56>(v10917)
  t702 = extract<55:48>(v10917)
  t703 = extract<47:40>(v10917)
  t704 = extract<39:32>(v10917)
  t705 = extract<31:24>(v10917)
  t706 = extract<23:16>(v10917)
  t707 = extract<15:8>(v10917)
  t708 = extract<63:56>(v10955)
  t709 = extract<55:48>(v10955)
  t710 = extract<47:40>(v10955)
  t711 = extract<39:32>(v10955)
  t712 = extract<31:24>(v10955)
  t713 = extract<23:16>(v10955)
  t714 = extract<15:8>(v10955)
  t715 = extract<63:56>(v10939)
  t716 = extract<55:48>(v10939)
  t717 = extract<47:40>(v10939)
  t718 = extract<39:32>(v10939)
  t719 = extract<31:24>(v10939)
  t720 = extract<23:16>(v10939)
  t721 = extract<15:8>(v10939)
  t722 = extract<63:56>(v10941)
  t723 = extract<55:48>(v10941)
  t724 = extract<47:40>(v10941)
  t725 = extract<39:32>(v10941)
  t726 = extract<31:24>(v10941)
  t727 = extract<23:16>(v10941)
  t728 = extract<15:8>(v10941)
  t729 = extract<63:56>(v10947)
  t730 = extract<55:48>(v10947)
  t731 = extract<47:40>(v10947)
  t732 = extract<39:32>(v10947)
  t733 = extract<31:24>(v10947)
  t734 = extract<23:16>(v10947)
  t735 = extract<15:8>(v10947)
  t736 = extract<63:56>(v11327)
  t737 = extract<55:48>(v11327)
  t738 = extract<47:40>(v11327)
  t739 = extract<39:32>(v11327)
  t740 = extract<31:24>(v11327)
  t741 = extract<23:16>(v11327)
  t742 = extract<15:8>(v11327)
  t743 = concat(v11048, v11049, v11050, v11051, v11052, v11053, v11054, v11055, v11029, v11030, v11031, v11032, v11033, v11034, v11035, v11036)
  t744 = concat(v11089, v11090, v11091, v11092, v11093, v11094, v11095, v11096, v11078, v11079, v11080, v11081, v11082, v11083, v11084, v11085)
  t745 = concat(v11407, v11408, v11409, v11410, v11411, v11412, v11413, v11414, v11396, v11397, v11398, v11399, v11400, v11401, v11402, v11403)
  t746 = concat(v11448, v11449, v11450, v11451, v11452, v11453, v11454, v11455, v11429, v11430, v11431, v11432, v11433, v11434, v11435, v11436)
  t747 = concat(v11508, v11509, v11510, v11511, v11512, v11513, v11514, v11515, v11489, v11490, v11491, v11492, v11493, v11494, v11495, v11496)
  t748 = extract<63:56>(v12689)
  t749 = extract<55:48>(v12689)
  t750 = extract<47:40>(v12689)
  t751 = extract<39:32>(v12689)
  t752 = extract<31:24>(v12689)
  t753 = extract<23:16>(v12689)
  t754 = extract<15:8>(v12689)
  t755 = extract<63:56>(v12677)
  t756 = extract<55:48>(v12677)
  t757 = extract<47:40>(v12677)
  t758 = extract<39:32>(v12677)
  t759 = extract<31:24>(v12677)
  t760 = extract<23:16>(v12677)
  t761 = extract<15:8>(v12677)
  t762 = extract<63:56>(v12687)
  t763 = extract<55:48>(v12687)
  t764 = extract<47:40>(v12687)
  t765 = extract<39:32>(v12687)
  t766 = extract<31:24>(v12687)
  t767 = extract<23:16>(v12687)
  t768 = extract<15:8>(v12687)
  t769 = extract<63:56>(v12691)
  t770 = extract<55:48>(v12691)
  t771 = extract<47:40>(v12691)
  t772 = extract<39:32>(v12691)
  t773 = extract<31:24>(v12691)
  t774 = extract<23:16>(v12691)
  t775 = extract<15:8>(v12691)
  t776 = extract<63:56>(v12693)
  t777 = extract<55:48>(v12693)
  t778 = extract<47:40>(v12693)
  t779 = extract<39:32>(v12693)
  t780 = extract<31:24>(v12693)
  t781 = extract<23:16>(v12693)
  t782 = extract<15:8>(v12693)
  t783 = extract<63:56>(v12841)
  t784 = extract<55:48>(v12841)
  t785 = extract<47:40>(v12841)
  t786 = extract<39:32>(v12841)
  t787 = extract<31:24>(v12841)
  t788 = extract<23:16>(v12841)
  t789 = extract<15:8>(v12841)
  t790 = extract<63:56>(v12673)
  t791 = extract<55:48>(v12673)
  t792 = extract<47:40>(v12673)
  t793 = extract<39:32>(v12673)
  t794 = extract<31:24>(v12673)
  t795 = extract<23:16>(v12673)
  t796 = extract<15:8>(v12673)
  t797 = extract<63:56>(v12949)
  t798 = extract<55:48>(v12949)
  t799 = extract<47:40>(v12949)
  t800 = extract<39:32>(v12949)
  t801 = extract<31:24>(v12949)
  t802 = extract<23:16>(v12949)
  t803 = extract<15:8>(v12949)
  t804 = extract<63:56>(v12979)
  t805 = extract<55:48>(v12979)
  t806 = extract<47:40>(v12979)
  t807 = extract<39:32>(v12979)
  t808 = extract<31:24>(v12979)
  t809 = extract<23:16>(v12979)
  t810 = extract<15:8>(v12979)
  t811 = extract<7:0>(v13145)
  t812 = (0x2 * extract<7:0>(v13145))
  t813 = (0x3 * extract<7:0>(v13145))
  t814 = (0x4 * extract<7:0>(v13145))
  t815 = (0x5 * extract<7:0>(v13145))
  t816 = (0x6 * extract<7:0>(v13145))
  t817 = (0x7 * extract<7:0>(v13145))
  t818 = (0x8 * extract<7:0>(v13145))
  t819 = (0x9 * extract<7:0>(v13145))
  t820 = (0xa * extract<7:0>(v13145))
  t821 = (0xb * extract<7:0>(v13145))
  t822 = (0xc * extract<7:0>(v13145))
  t823 = (0xd * extract<7:0>(v13145))
  t824 = (0xe * extract<7:0>(v13145))
  t825 = (0xf * extract<7:0>(v13145))
  t826 = (0x10 * extract<7:0>(v13145))
  t827 = (0x11 * extract<7:0>(v13145))
  t828 = (0x12 * extract<7:0>(v13145))
  t829 = (0x13 * extract<7:0>(v13145))
  t830 = (0x14 * extract<7:0>(v13145))
  t831 = (0x15 * extract<7:0>(v13145))
  t832 = (0x16 * extract<7:0>(v13145))
  t833 = (0x17 * extract<7:0>(v13145))
  t834 = (0x18 * extract<7:0>(v13145))
  t835 = (0x19 * extract<7:0>(v13145))
  t836 = (0x1a * extract<7:0>(v13145))
  t837 = (0x1b * extract<7:0>(v13145))
  t838 = (0x1c * extract<7:0>(v13145))
  t839 = (0x1d * extract<7:0>(v13145))
  t840 = (0x1e * extract<7:0>(v13145))
  t841 = (0x1f * extract<7:0>(v13145))
  t842 = (0x20 * extract<7:0>(v13145))
  t843 = (0x21 * extract<7:0>(v13145))
  t844 = (0x22 * extract<7:0>(v13145))
  t845 = (0x23 * extract<7:0>(v13145))
  t846 = (0x24 * extract<7:0>(v13145))
  t847 = (0x25 * extract<7:0>(v13145))
  t848 = (0x26 * extract<7:0>(v13145))
  t849 = (0x27 * extract<7:0>(v13145))
  t850 = (0x28 * extract<7:0>(v13145))
  t851 = (0x29 * extract<7:0>(v13145))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425992a0: mov rax, qword ptr [r12]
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

    // 0x140946d76: imul r9, rbx
    r9 = v2983;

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

    // 0x140946de1: imul r10, r14
    r10 = v3131;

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

    // 0x140946f71: imul rcx, qword ptr [rbp - 0x20]
    rcx = v3686;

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

    // 0x140947083: imul rsi, rax
    rsi = v4011;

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

    // 0x14094729e: imul r10, r12
    r10 = v4656;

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

    // 0x140947353: imul rax, r12
    rax = v4808;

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

    // 0x140947933: imul rsi, r11
    rsi = v6515;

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
    r15 = t124;

    // 0x1409479e7: add rax, r15
    rax = t125;

    // 0x1409479f1: add r9, qword ptr [rbp - 0x80]
    r9 = v6950;

    // 0x1409479f5: add r9, r13
    r9 = t126;

    // 0x1409479f8: add r9, rbx
    r9 = t127;

    // 0x1409479fb: add r9, rsi
    r9 = t128;

    // 0x140947a08: add rcx, r9
    rcx = t129;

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
    rcx = t130;

    // 0x140947a37: or rax, qword ptr [rbp - 0xa8]
    rax = v4358;

    // 0x140947a41: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5246;

    // 0x140947a5f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4142;

    // 0x140947a66: or rdi, qword ptr [rbp - 0xb8]
    rdi = v4062;

    // 0x140947a6d: setne bl
    rbx = t131;

    // 0x140947a70: and bl, dl
    rbx = t131;

    // 0x140947a75: mov r9, qword ptr [rbp - 0x18]
    r9 = v5488;

    // 0x140947a81: or eax, dword ptr [rbp - 0x58]
    rax = t106;

    // 0x140947a84: imul rax, rcx
    rax = t132;

    // 0x140947a88: or r12, r11
    r12 = v6721;

    // 0x140947a9c: mov r10, qword ptr [rbp - 8]
    r10 = v3417;

    // 0x140947ab0: add rsi, rax
    rsi = t133;

    // 0x140947ab3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3295;

    // 0x140947ab7: sub rcx, rsi
    rcx = t134;

    // 0x140947aba: imul rcx, qword ptr [rbp - 0x38]
    rcx = v7180;

    // 0x140947abf: add rax, rcx
    rax = t135;

    // 0x140947ac2: and rdx, qword ptr [rbp - 0xe8]
    rdx = t136;

    // 0x140947ac9: sub rdx, rsi
    rdx = t137;

    // 0x140947acc: sub rdx, rcx
    rdx = t138;

    // 0x140947acf: add rcx, rsi
    rcx = t139;

    // 0x140947ad2: neg rax
    rax = t140;

    // 0x140947ada: sub rdx, rax
    rdx = v7215;

    // 0x140947add: add rcx, rax
    rcx = v7223;

    // 0x140947ae0: imul rdx, r12
    rdx = v7243;

    // 0x140947ae4: add rcx, rdx
    rcx = t141;

    // 0x140947ae7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3176;

    // 0x140947b02: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3282;

    // 0x140947b06: sub rsi, rax
    rsi = t142;

    // 0x140947b09: mov rdi, rax
    rdi = v7297;

    // 0x140947b13: mov r11, qword ptr [rbp - 0x40]
    r11 = v5334;

    // 0x140947b17: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4164;

    // 0x140947b1b: or r11, rdx
    r11 = v7329;

    // 0x140947b28: lea r8, [rsi + rax]
    r8 = t143;

    // 0x140947b2c: imul r8, r11
    r8 = v7340;

    // 0x140947b47: sub rcx, r8
    rcx = t144;

    // 0x140947b54: add rdi, rcx
    rdi = t145;

    // 0x140947b5e: imul rdi, r9
    rdi = v7384;

    // 0x140947b69: mov rcx, rsi
    rcx = v7306;

    // 0x140947b6c: sub rcx, r8
    rcx = t146;

    // 0x140947b6f: sub rcx, rdi
    rcx = t147;

    // 0x140947b72: add rcx, rax
    rcx = t148;

    // 0x140947b84: or rax, qword ptr [rbp - 0x60]
    rax = v2938;

    // 0x140947b96: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3336;

    // 0x140947b9d: mov rsi, rbx
    rsi = v7488;

    // 0x140947ba0: imul rsi, rax
    rsi = t149;

    // 0x140947ba4: add rsi, qword ptr [rbp - 0xf0]
    rsi = t150;

    // 0x140947bab: imul rsi, rdx
    rsi = v7496;

    // 0x140947bb3: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3028;

    // 0x140947bba: lea rdx, [r14 + rsi]
    rdx = t151;

    // 0x140947bbe: sub rbx, rdx
    rbx = t152;

    // 0x140947bcb: add rbx, rsi
    rbx = t153;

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
    rcx = t154;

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
    r8 = t155;

    // 0x140947cd0: add r8, rsi
    r8 = t156;

    // 0x140947cd3: mov r9, r8
    r9 = v7830;

    // 0x140947cd6: mov r10, qword ptr [rbp - 0x18]
    r10 = v5488;

    // 0x140947cda: imul r9, r10
    r9 = v7838;

    // 0x140947ce5: sub rcx, r15
    rcx = v7672;

    // 0x140947ce8: sub rcx, r9
    rcx = t157;

    // 0x140947cf5: add r9, rcx
    r9 = t158;

    // 0x140947cfc: mov r9, qword ptr [rbp - 0x78]
    r9 = v3069;

    // 0x140947d00: mov r15, r11
    r15 = v7331;

    // 0x140947d03: imul r15, r9
    r15 = v7894;

    // 0x140947d07: sub rdx, r15
    rdx = t159;

    // 0x140947d0a: add rdx, rsi
    rdx = t160;

    // 0x140947d0d: mov rcx, rdx
    rcx = v7910;

    // 0x140947d10: imul rcx, r10
    rcx = v7918;

    // 0x140947d14: add r15, rcx
    r15 = t161;

    // 0x140947d17: sub r9, r15
    r9 = t162;

    // 0x140947d1a: mov rsi, r9
    rsi = v7932;

    // 0x140947d1d: mov r10, r9
    r10 = v7932;

    // 0x140947d20: imul rsi, qword ptr [rbp - 0x68]
    rsi = v7940;

    // 0x140947d25: add rcx, rsi
    rcx = t163;

    // 0x140947d28: sub rdx, rcx
    rdx = t164;

    // 0x140947d2b: mov r14, qword ptr [rbp - 0x58]
    r14 = v5907;

    // 0x140947d2f: imul rdx, r14
    rdx = t165;

    // 0x140947d40: mov r11, rbx
    r11 = v7778;

    // 0x140947d43: sub rcx, r15
    rcx = t166;

    // 0x140947d4d: sub rcx, rdi
    rcx = t167;

    // 0x140947d50: sub rcx, rsi
    rcx = t168;

    // 0x140947d53: sub rcx, rdx
    rcx = t169;

    // 0x140947d60: add r12, rcx
    r12 = t170;

    // 0x140947d63: mov rbx, qword ptr [rbp - 0x38]
    rbx = v6261;

    // 0x140947d67: imul r12, rbx
    r12 = v8026;

    // 0x140947d6b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6413;

    // 0x140947d6f: or rbx, r9
    rbx = v8034;

    // 0x140947d76: lea rdi, [rsi + rdx]
    rdi = t171;

    // 0x140947d7e: sub r10, rdi
    r10 = t172;

    // 0x140947d81: sub r10, r12
    r10 = t173;

    // 0x140947d8c: mov rcx, r11
    rcx = v7979;

    // 0x140947d95: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3008;

    // 0x140947d9c: shr rdi, cl
    rdi = t174;

    // 0x140947d9f: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3048;

    // 0x140947da6: sub r10, r15
    r10 = t175;

    // 0x140947da9: add r10, rdi
    r10 = t176;

    // 0x140947dac: sub r10, rsi
    r10 = t177;

    // 0x140947daf: sub r10, rdx
    r10 = t178;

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
    r9 = t179;

    // 0x140947e22: mov r15, r14
    r15 = v7964;

    // 0x140947e2b: imul r11, r9
    r11 = t180;

    // 0x140947e2f: sub rax, r11
    rax = t181;

    // 0x140947e3c: add r14, rax
    r14 = t182;

    // 0x140947e3f: imul r14, rbx
    r14 = v8321;

    // 0x140947e43: sub rax, r14
    rax = t183;

    // 0x140947e50: add rsi, rax
    rsi = t184;

    // 0x140947e53: mov rax, qword ptr [rbp - 0xc0]
    rax = v7131;

    // 0x140947e5a: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8040;

    // 0x140947e5e: or rdi, rax
    rdi = v8351;

    // 0x140947e61: sub r10, r12
    r10 = t185;

    // 0x140947e64: sub r10, qword ptr [rbp - 0x78]
    r10 = v8362;

    // 0x140947e68: imul r10, rax
    r10 = v8370;

    // 0x140947e6c: imul rsi, rax
    rsi = v8343;

    // 0x140947e74: mov rsi, rax
    rsi = v8351;

    // 0x140947e7a: mov rax, qword ptr [rbp - 0xb0]
    rax = v7342;

    // 0x140947e81: add rax, qword ptr [rbp - 0xc8]
    rax = t186;

    // 0x140947e88: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7384;

    // 0x140947e8f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7403;

    // 0x140947e96: sub rbx, r9
    rbx = t187;

    // 0x140947e99: add rax, r9
    rax = t188;

    // 0x140947e9c: sub rbx, rdx
    rbx = t189;

    // 0x140947e9f: mov r9, qword ptr [rbp - 0x70]
    r9 = v7436;

    // 0x140947ea3: sub r9, rdx
    r9 = t190;

    // 0x140947ea6: add rax, rdx
    rax = t191;

    // 0x140947ea9: imul rbx, r15
    rbx = t192;

    // 0x140947ead: sub r9, rbx
    r9 = t193;

    // 0x140947eb0: add rax, rbx
    rax = t194;

    // 0x140947ebd: add rdx, rax
    rdx = t195;

    // 0x140947ec0: imul r9, rsi
    r9 = v8466;

    // 0x140947ec4: add rdx, r9
    rdx = t196;

    // 0x140947ec7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3176;

    // 0x140947ed2: imul rdi, qword ptr [rbp - 0x140]
    rdi = v4011;

    // 0x140947ee8: mov rdi, rax
    rdi = v8504;

    // 0x140947eeb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7533;

    // 0x140947ef2: sub rdx, qword ptr [rbp - 0x40]
    rdx = v8542;

    // 0x140947ef6: mov r9, qword ptr [rbp - 0x98]
    r9 = v7842;

    // 0x140947efd: sub r8, r9
    r8 = t197;

    // 0x140947f00: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8255;

    // 0x140947f04: sub r8, rbx
    r8 = t198;

    // 0x140947f07: imul r8, r15
    r8 = t199;

    // 0x140947f0b: sub rdx, r9
    rdx = t200;

    // 0x140947f0e: sub rdx, rbx
    rdx = t201;

    // 0x140947f11: sub rdx, r8
    rdx = t202;

    // 0x140947f14: imul rdx, rsi
    rdx = v8592;

    // 0x140947f29: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7799;

    // 0x140947f2d: add rsi, rax
    rsi = t203;

    // 0x140947f30: add rsi, r9
    rsi = t204;

    // 0x140947f33: add rsi, rbx
    rsi = t205;

    // 0x140947f36: add rsi, r8
    rsi = t206;

    // 0x140947f39: add rsi, rdx
    rsi = t207;

    // 0x140947f43: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7924;

    // 0x140947f4a: add rsi, rax
    rsi = t208;

    // 0x140947f4d: add rsi, qword ptr [rbp - 0x38]
    rsi = t209;

    // 0x140947f51: add rsi, r12
    rsi = t210;

    // 0x140947f54: add rsi, qword ptr [rbp - 0x78]
    rsi = v8685;

    // 0x140947f58: add rsi, r10
    rsi = t211;

    // 0x140947f62: mov r12, rdi
    r12 = v8540;

    // 0x140947f65: mov rax, qword ptr [rbp - 0x128]
    rax = v5938;

    // 0x140947f6c: sub rax, qword ptr [rbp - 0x28]
    rax = t212;

    // 0x140947f70: sub rax, r13
    rax = v8724;

    // 0x140947f73: mov rdx, rax
    rdx = v8732;

    // 0x140947f80: add rax, rdx
    rax = t213;

    // 0x140947f83: imul rax, r15
    rax = t214;

    // 0x140947f87: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7715;

    // 0x140947f8e: add rdx, qword ptr [rbp - 0xa0]
    rdx = v7684;

    // 0x140947f95: add rdx, r13
    rdx = v8758;

    // 0x140947f98: mov rsi, rdx
    rsi = v8766;

    // 0x140947fa8: add rdx, rax
    rdx = t215;

    // 0x140947fd8: add rcx, qword ptr [rbp - 0x60]
    rcx = v8834;

    // 0x140947fe0: add rcx, r11
    rcx = t216;

    // 0x140947fe3: add rcx, r14
    rcx = t217;

    // 0x140947fe6: add rcx, qword ptr [rbp - 0x48]
    rcx = t218;

    // 0x140947ff4: add rax, rcx
    rax = t219;

    // 0x140947ff7: add rax, qword ptr [rbp - 0x80]
    rax = t220;

    // 0x140948002: pop rbp
    rbp = v2057;

    // 0x1403b2f14: mov rsp, r12
    rsp = v8720;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7263;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8496;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8521;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8648;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8701;

    // 0x14038d2f8: pop rax
    rax = v8958;

    // 0x14038d313: pop rax
    rax = v9226;

    // 0x14038d3d5: pop rbx
    rbx = v8976;

    // 0x14038d3d6: pop rax
    rax = v9273;

    // 0x141f44a01: mov rax, qword ptr [r12 + 0xb8]
    rax = v9335;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9651;

    // 0x14038efcd: mov rsp, r12
    rsp = v9618;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;

    // 0x14038f004: mov r12, rsp
    r12 = v9691;

    // 0x140063504: mov rcx, qword ptr [r12 + 0x80]
    rcx = v8946;

    // 0x14006351c: mov rsi, qword ptr [r12 + 0x150]
    rsi = v8978;

    // 0x140063524: mov rdi, qword ptr [r12 + 0x168]
    rdi = v8982;

    // 0x14006352c: shl rdi, 0x2a
    rdi = t231;

    // 0x140063530: or rdi, qword ptr [r12]
    rdi = t232;

    // 0x140063577: xor r9, rdi
    r9 = t233;

    // 0x140394d5d: mov rsp, r12
    rsp = v10666;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10801;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8938;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10755;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10757;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10841;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8960;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8962;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8968;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9348;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10731;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10755;

    // 0x14038d2f8: pop rax
    rax = v10937;

    // 0x14038d313: pop rax
    rax = v11205;

    // 0x14038d3d5: pop rbx
    rbx = v10955;

    // 0x14038d3d6: pop rax
    rax = v11252;

    // 0x1400df799: mov rax, qword ptr [r12 + 0xb8]
    rax = v11314;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11630;

    // 0x14038efcd: mov rsp, r12
    rsp = v11597;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;

    // 0x14038f004: mov r12, rsp
    r12 = v11670;

    // 0x1417c318e: mov rdx, qword ptr [r12 + 0x28]
    rdx = v10911;

    // 0x1417c3198: mov rdi, qword ptr [r12 + 0x48]
    rdi = v10917;

    // 0x1417c31bd: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10939;

    // 0x1417c31c5: mov r11, qword ptr [r12 + 0xf8]
    r11 = v10941;

    // 0x1417c31cd: mov r14, qword ptr [r12 + 0x118]
    r14 = v10947;

    // 0x1417c31d5: mov r15, qword ptr [r12 + 0x148]
    r15 = v11327;

    // 0x1417c3243: xor rdi, rdx
    rdi = t239;

    // 0x1417c3275: pop rbp
    rbp = v10947;

    // 0x14044baf9: mov rsp, r12
    rsp = v12640;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12841;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10911;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10917;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12673;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12802;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10939;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10941;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v12671;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11327;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v12985;

    // 0x1401b0888: mov rdi, rcx
    rdi = v12929;

    // 0x1401b0895: mov rdx, rcx
    rdx = v12929;

    // 0x1401b0898: imul rdx, rax
    rdx = t240;

    // 0x1401b089c: mov rbx, rdx
    rbx = v13059;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t241;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v13059;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t242;

    // 0x1401b08aa: shr rbx, cl
    rbx = t243;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t244;

    // 0x1401b08b0: imul rbx, rax
    rbx = t245;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t246;

    // 0x1401b08c1: imul rax, rbx
    rax = t247;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t248;

    // 0x1401b08d2: xor rcx, rax
    rcx = t249;

    // 0x1401b08df: imul rax, rbx
    rax = t250;

    // 0x1401b08ed: xor r8, rax
    r8 = t251;

    // 0x1401b08fa: imul rax, rbx
    rax = t252;

    // 0x1401b0905: sub r9, rax
    r9 = t253;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fee88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047c7d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425992b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425992c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140946cb7: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140946cf0: cmp rax, r11
    *(bytes<0>*)<sym> = t338;

    // 0x140946cf3: mov r8d, esi
    *(bytes<0>*)<sym> = t339;

    // 0x140946cf6: adc r8d, 0
    *(bytes<0>*)<sym> = t340;

    // 0x140946d0d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1911348af514fe0;

    // 0x140946d17: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x140946d27: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x22aec65efabdb406;

    // 0x140946d2e: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x140946d3e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x22aec65efabdb405;

    // 0x140946d45: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2938;

    // 0x140946d7d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2958;

    // 0x140946d89: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t341;
    *(uint8_t*)0x7fff001fed4e = t342;
    *(uint8_t*)0x7fff001fed4d = t343;
    *(uint8_t*)0x7fff001fed4c = t344;
    *(uint8_t*)0x7fff001fed4b = t345;
    *(uint8_t*)0x7fff001fed4a = t346;
    *(uint8_t*)0x7fff001fed49 = t347;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x140946d9d: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3028;

    // 0x140946db1: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v3048;

    // 0x140946dc3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t348;
    *(uint8_t*)0x7fff001fedbe = t349;
    *(uint8_t*)0x7fff001fedbd = t350;
    *(uint8_t*)0x7fff001fedbc = t351;
    *(uint8_t*)0x7fff001fedbb = t352;
    *(uint8_t*)0x7fff001fedba = t353;
    *(uint8_t*)0x7fff001fedb9 = t354;
    *(uint64_t*)0x7fff001fedb8 = v3069;

    // 0x140946dce: cmp rax, 0x20
    *(bytes<0>*)<sym> = t355;

    // 0x140946dd2: mov ebx, esi
    *(bytes<0>*)<sym> = t339;

    // 0x140946dd4: adc ebx, 0
    *(bytes<0>*)<sym> = t356;

    // 0x140946dea: mov edi, edx
    *(bytes<0>*)<sym> = t357;

    // 0x140946dec: and edi, eax
    *(bytes<0>*)<sym> = t358;

    // 0x140946dee: lea r14d, [rdx + 0x30]
    *(bytes<0>*)<sym> = t359;

    // 0x140946df2: and r14d, eax
    *(bytes<0>*)<sym> = t360;

    // 0x140946dff: mov r12d, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x140946e02: and r12d, eax
    *(bytes<0>*)<sym> = t362;

    // 0x140946e05: cmp r14d, edi
    *(bytes<0>*)<sym> = t363;

    // 0x140946e08: adc r15d, 0
    *(bytes<0>*)<sym> = t364;

    // 0x140946e0c: and eax, r15d
    *(bytes<0>*)<sym> = t365;

    // 0x140946e1d: cmp eax, r12d
    *(bytes<0>*)<sym> = t366;

    // 0x140946e20: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v3176;

    // 0x140946e2b: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3256;

    // 0x140946e36: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t367;
    *(uint8_t*)0x7fff001fed6e = t368;
    *(uint8_t*)0x7fff001fed6d = t369;
    *(uint8_t*)0x7fff001fed6c = t370;
    *(uint8_t*)0x7fff001fed6b = t371;
    *(uint8_t*)0x7fff001fed6a = t372;
    *(uint8_t*)0x7fff001fed69 = t373;
    *(uint64_t*)0x7fff001fed68 = v3269;

    // 0x140946e41: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t374;
    *(uint8_t*)0x7fff001fedc6 = t375;
    *(uint8_t*)0x7fff001fedc5 = t376;
    *(uint8_t*)0x7fff001fedc4 = t377;
    *(uint8_t*)0x7fff001fedc3 = t378;
    *(uint8_t*)0x7fff001fedc2 = t379;
    *(uint8_t*)0x7fff001fedc1 = t380;
    *(uint64_t*)0x7fff001fedc0 = v3282;

    // 0x140946e49: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v3295;

    // 0x140946e54: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3308;

    // 0x140946e5f: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v3321;

    // 0x140946e74: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t388;
    *(uint8_t*)0x7fff001fed5e = t389;
    *(uint8_t*)0x7fff001fed5d = t390;
    *(uint8_t*)0x7fff001fed5c = t391;
    *(uint8_t*)0x7fff001fed5b = t392;
    *(uint8_t*)0x7fff001fed5a = t393;
    *(uint8_t*)0x7fff001fed59 = t394;
    *(uint64_t*)0x7fff001fed58 = v3336;

    // 0x140946e91: movzx r8d, r15w
    *(bytes<0>*)<sym> = t395;
    *(bytes<0>*)<sym> = t396;

    // 0x140946ea6: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x9c15ff4465c33a27;

    // 0x140946ebd: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x9c15ff4465c33a28;

    // 0x140946ec7: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v3419;

    // 0x140946ee9: cmp r9, r11
    *(bytes<0>*)<sym> = t397;

    // 0x140946eec: adc esi, 0
    *(bytes<0>*)<sym> = t398;

    // 0x140946ef6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t399;
    *(uint8_t*)0x7fff001fedfe = t400;
    *(uint8_t*)0x7fff001fedfd = t401;
    *(uint8_t*)0x7fff001fedfc = t402;
    *(uint8_t*)0x7fff001fedfb = t403;
    *(uint8_t*)0x7fff001fedfa = t404;
    *(uint8_t*)0x7fff001fedf9 = t405;
    *(uint64_t*)0x7fff001fedf8 = v3446;

    // 0x140946f07: mov esi, edx
    *(bytes<0>*)<sym> = t357;

    // 0x140946f09: and esi, eax
    *(bytes<0>*)<sym> = t406;

    // 0x140946f0b: lea r11d, [rdx + 0x68]
    *(bytes<0>*)<sym> = t407;

    // 0x140946f0f: and r11d, eax
    *(bytes<0>*)<sym> = t408;

    // 0x140946f19: mov r15d, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x140946f1c: and r15d, eax
    *(bytes<0>*)<sym> = t410;

    // 0x140946f1f: cmp r11d, esi
    *(bytes<0>*)<sym> = t411;

    // 0x140946f22: adc r14d, 0
    *(bytes<0>*)<sym> = t412;

    // 0x140946f26: mov qword ptr [r10 + rbx], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3349;

    // 0x140946f2a: and eax, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x140946f38: cmp eax, r15d
    *(bytes<0>*)<sym> = t414;

    // 0x140946f4b: movzx eax, dl
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x140946f76: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t417;
    *(uint8_t*)0x7fff001fedf6 = t418;
    *(uint8_t*)0x7fff001fedf5 = t419;
    *(uint8_t*)0x7fff001fedf4 = t420;
    *(uint8_t*)0x7fff001fedf3 = t421;
    *(uint8_t*)0x7fff001fedf2 = t422;
    *(uint8_t*)0x7fff001fedf1 = t423;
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
    *(uint64_t*)0x7fff001fed10 = v5246;

    // 0x14094749e: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5177;

    // 0x1409474c5: mov qword ptr [rcx + r8], r12
    *(uint8_t*)0x6f = 0x0;
    *(uint8_t*)0x6e = 0x0;
    *(uint8_t*)0x6d = 0x0;
    *(uint8_t*)0x6c = 0x0;
    *(uint8_t*)0x6b = 0x0;
    *(uint8_t*)0x6a = 0x0;
    *(uint8_t*)0x69 = 0x0;
    *(uint64_t*)0x68 = v5321;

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
    *(uint64_t*)0x7fff001fed00 = v5464;

    // 0x14094753d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5488;

    // 0x140947658: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5813;

    // 0x14094769b: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x21;
    *(uint64_t*)0x7fff001ff008 = v5893;

    // 0x14094769f: and eax, ebx
    *(bytes<0>*)<sym> = t424;

    // 0x1409476a4: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v5907;

    // 0x1409476b2: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t432;
    *(uint8_t*)0x7fff001fed0e = t433;
    *(uint8_t*)0x7fff001fed0d = t434;
    *(uint8_t*)0x7fff001fed0c = t435;
    *(uint8_t*)0x7fff001fed0b = t436;
    *(uint8_t*)0x7fff001fed0a = t437;
    *(uint8_t*)0x7fff001fed09 = t438;
    *(uint64_t*)0x7fff001fed08 = v5938;

    // 0x140947793: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5966;

    // 0x14094779d: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v6211;

    // 0x1409477a1: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v5831;

    // 0x1409477c0: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v6261;

    // 0x14094780b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa89c1949242776af;

    // 0x14094783b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6413;

    // 0x14094797a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x16f35fa83557e661;

    // 0x140947a15: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t439;
    *(uint8_t*)0x7fff001fedb6 = t440;
    *(uint8_t*)0x7fff001fedb5 = t441;
    *(uint8_t*)0x7fff001fedb4 = t442;
    *(uint8_t*)0x7fff001fedb3 = t443;
    *(uint8_t*)0x7fff001fedb2 = t444;
    *(uint8_t*)0x7fff001fedb1 = t445;
    *(uint64_t*)0x7fff001fedb0 = v7004;

    // 0x140947a8b: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v7131;

    // 0x140947aee: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t446;
    *(uint8_t*)0x7fff001fee46 = t447;
    *(uint8_t*)0x7fff001fee45 = t448;
    *(uint8_t*)0x7fff001fee44 = t449;
    *(uint8_t*)0x7fff001fee43 = t450;
    *(uint8_t*)0x7fff001fee42 = t451;
    *(uint8_t*)0x7fff001fee41 = t452;
    *(uint64_t*)0x7fff001fee40 = v7012;

    // 0x140947af1: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t453;
    *(uint8_t*)0x7fff001fee4e = t454;
    *(uint8_t*)0x7fff001fee4d = t455;
    *(uint8_t*)0x7fff001fee4c = t456;
    *(uint8_t*)0x7fff001fee4b = t457;
    *(uint8_t*)0x7fff001fee4a = t458;
    *(uint8_t*)0x7fff001fee49 = t459;
    *(uint64_t*)0x7fff001fee48 = v7263;

    // 0x140947b0c: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7297;

    // 0x140947b30: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
    *(uint64_t*)0x7fff001fed80 = v7342;

    // 0x140947b57: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t467;
    *(uint8_t*)0x7fff001fed7e = t468;
    *(uint8_t*)0x7fff001fed7d = t469;
    *(uint8_t*)0x7fff001fed7c = t470;
    *(uint8_t*)0x7fff001fed7b = t471;
    *(uint8_t*)0x7fff001fed7a = t472;
    *(uint8_t*)0x7fff001fed79 = t473;
    *(uint64_t*)0x7fff001fed78 = v7384;

    // 0x140947b62: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t474;
    *(uint8_t*)0x7fff001fed8e = t475;
    *(uint8_t*)0x7fff001fed8d = t476;
    *(uint8_t*)0x7fff001fed8c = t477;
    *(uint8_t*)0x7fff001fed8b = t478;
    *(uint8_t*)0x7fff001fed8a = t479;
    *(uint8_t*)0x7fff001fed89 = t480;
    *(uint64_t*)0x7fff001fed88 = v7403;

    // 0x140947b75: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t481;
    *(uint8_t*)0x7fff001fedc6 = t482;
    *(uint8_t*)0x7fff001fedc5 = t483;
    *(uint8_t*)0x7fff001fedc4 = t484;
    *(uint8_t*)0x7fff001fedc3 = t485;
    *(uint8_t*)0x7fff001fedc2 = t486;
    *(uint8_t*)0x7fff001fedc1 = t487;
    *(uint64_t*)0x7fff001fedc0 = v7436;

    // 0x140947b88: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7468;

    // 0x140947baf: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v7504;

    // 0x140947bce: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = t495;
    *(uint8_t*)0x7fff001fed5e = t496;
    *(uint8_t*)0x7fff001fed5d = t497;
    *(uint8_t*)0x7fff001fed5c = t498;
    *(uint8_t*)0x7fff001fed5b = t499;
    *(uint8_t*)0x7fff001fed5a = t500;
    *(uint8_t*)0x7fff001fed59 = t501;
    *(uint64_t*)0x7fff001fed58 = v7533;

    // 0x140947c4f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7684;

    // 0x140947c6b: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v7715;

    // 0x140947c92: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7746;

    // 0x140947c9a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7761;

    // 0x140947cbc: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t502;
    *(uint8_t*)0x7fff001fee16 = t503;
    *(uint8_t*)0x7fff001fee15 = t504;
    *(uint8_t*)0x7fff001fee14 = t505;
    *(uint8_t*)0x7fff001fee13 = t506;
    *(uint8_t*)0x7fff001fee12 = t507;
    *(uint8_t*)0x7fff001fee11 = t508;
    *(uint64_t*)0x7fff001fee10 = v7799;

    // 0x140947cde: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t509;
    *(uint8_t*)0x7fff001fed9e = t510;
    *(uint8_t*)0x7fff001fed9d = t511;
    *(uint8_t*)0x7fff001fed9c = t512;
    *(uint8_t*)0x7fff001fed9b = t513;
    *(uint8_t*)0x7fff001fed9a = t514;
    *(uint8_t*)0x7fff001fed99 = t515;
    *(uint64_t*)0x7fff001fed98 = v7842;

    // 0x140947cf8: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t516;
    *(uint8_t*)0x7fff001fee26 = t517;
    *(uint8_t*)0x7fff001fee25 = t518;
    *(uint8_t*)0x7fff001fee24 = t519;
    *(uint8_t*)0x7fff001fee23 = t520;
    *(uint8_t*)0x7fff001fee22 = t521;
    *(uint8_t*)0x7fff001fee21 = t522;
    *(uint64_t*)0x7fff001fee20 = v7875;

    // 0x140947d46: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t523;
    *(uint8_t*)0x7fff001fedae = t524;
    *(uint8_t*)0x7fff001fedad = t525;
    *(uint8_t*)0x7fff001fedac = t526;
    *(uint8_t*)0x7fff001fedab = t527;
    *(uint8_t*)0x7fff001fedaa = t528;
    *(uint8_t*)0x7fff001feda9 = t529;
    *(uint64_t*)0x7fff001feda8 = v7924;

    // 0x140947d72: or qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v8040;

    // 0x140947d7a: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v8065;

    // 0x140947d88: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v8094;

    // 0x140947db9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8171;

    // 0x140947ded: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8228;

    // 0x140947e05: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t537;
    *(uint8_t*)0x7fff001fee26 = t538;
    *(uint8_t*)0x7fff001fee25 = t539;
    *(uint8_t*)0x7fff001fee24 = t540;
    *(uint8_t*)0x7fff001fee23 = t541;
    *(uint8_t*)0x7fff001fee22 = t542;
    *(uint8_t*)0x7fff001fee21 = t543;
    *(uint64_t*)0x7fff001fee20 = v8255;

    // 0x140947e70: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t544;
    *(uint8_t*)0x7fff001fedee = t545;
    *(uint8_t*)0x7fff001feded = t546;
    *(uint8_t*)0x7fff001fedec = t547;
    *(uint8_t*)0x7fff001fedeb = t548;
    *(uint8_t*)0x7fff001fedea = t549;
    *(uint8_t*)0x7fff001fede9 = t550;
    *(uint64_t*)0x7fff001fede8 = v8382;

    // 0x140947ece: mov qword ptr [rax + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v8496;

    // 0x140947ee1: mov qword ptr [rax + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8521;

    // 0x140947f3c: mov qword ptr [rdi + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t558;
    *(uint8_t*)0x7fff001fef96 = t559;
    *(uint8_t*)0x7fff001fef95 = t560;
    *(uint8_t*)0x7fff001fef94 = t561;
    *(uint8_t*)0x7fff001fef93 = t562;
    *(uint8_t*)0x7fff001fef92 = t563;
    *(uint8_t*)0x7fff001fef91 = t564;
    *(uint64_t*)0x7fff001fef90 = v8648;

    // 0x140947f5b: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t565;
    *(uint8_t*)0x7fff001fefb6 = t566;
    *(uint8_t*)0x7fff001fefb5 = t567;
    *(uint8_t*)0x7fff001fefb4 = t568;
    *(uint8_t*)0x7fff001fefb3 = t569;
    *(uint8_t*)0x7fff001fefb2 = t570;
    *(uint8_t*)0x7fff001fefb1 = t571;
    *(uint64_t*)0x7fff001fefb0 = v8701;

    // 0x140947fab: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t572;
    *(uint8_t*)0x7fff001fefde = t573;
    *(uint8_t*)0x7fff001fefdd = t574;
    *(uint8_t*)0x7fff001fefdc = t575;
    *(uint8_t*)0x7fff001fefdb = t576;
    *(uint8_t*)0x7fff001fefda = t577;
    *(uint8_t*)0x7fff001fefd9 = t578;
    *(uint64_t*)0x7fff001fefd8 = v8786;

    // 0x140947fca: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8815;

    // 0x1403b2f24: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2f;
    *(uint64_t*)0x7fff001feff8 = 0x1403b2f28;

    // 0x140449044: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140449049;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t579;
    *(uint8_t*)0x7fff001fee3e = t580;
    *(uint8_t*)0x7fff001fee3d = t581;
    *(uint8_t*)0x7fff001fee3c = t582;
    *(uint8_t*)0x7fff001fee3b = t583;
    *(uint8_t*)0x7fff001fee3a = t584;
    *(uint8_t*)0x7fff001fee39 = t585;
    *(uint64_t*)0x7fff001fee38 = v8926;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t586;
    *(uint8_t*)0x7fff001fee66 = t587;
    *(uint8_t*)0x7fff001fee65 = t588;
    *(uint8_t*)0x7fff001fee64 = t589;
    *(uint8_t*)0x7fff001fee63 = t590;
    *(uint8_t*)0x7fff001fee62 = t591;
    *(uint8_t*)0x7fff001fee61 = t592;
    *(uint64_t*)0x7fff001fee60 = v8932;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8936;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t593;
    *(uint8_t*)0x7fff001fee86 = t594;
    *(uint8_t*)0x7fff001fee85 = t595;
    *(uint8_t*)0x7fff001fee84 = t596;
    *(uint8_t*)0x7fff001fee83 = t597;
    *(uint8_t*)0x7fff001fee82 = t598;
    *(uint8_t*)0x7fff001fee81 = t599;
    *(uint64_t*)0x7fff001fee80 = v8938;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t600;
    *(uint8_t*)0x7fff001feebe = t601;
    *(uint8_t*)0x7fff001feebd = t602;
    *(uint8_t*)0x7fff001feebc = t603;
    *(uint8_t*)0x7fff001feebb = t604;
    *(uint8_t*)0x7fff001feeba = t605;
    *(uint8_t*)0x7fff001feeb9 = t606;
    *(uint64_t*)0x7fff001feeb8 = v8946;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8958;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9212;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9226;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9260;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9273;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t607;
    *(uint8_t*)0x7fff001fee1e = t608;
    *(uint8_t*)0x7fff001fee1d = t609;
    *(uint8_t*)0x7fff001fee1c = t610;
    *(uint8_t*)0x7fff001fee1b = t611;
    *(uint8_t*)0x7fff001fee1a = t612;
    *(uint8_t*)0x7fff001fee19 = t613;
    *(uint64_t*)0x7fff001fee18 = v8976;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9335;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t614;
    *(uint8_t*)0x7fff001fef1e = t615;
    *(uint8_t*)0x7fff001fef1d = t616;
    *(uint8_t*)0x7fff001fef1c = t617;
    *(uint8_t*)0x7fff001fef1b = t618;
    *(uint8_t*)0x7fff001fef1a = t619;
    *(uint8_t*)0x7fff001fef19 = t620;
    *(uint64_t*)0x7fff001fef18 = v8956;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9351;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t621;
    *(uint8_t*)0x7fff001fef2e = t622;
    *(uint8_t*)0x7fff001fef2d = t623;
    *(uint8_t*)0x7fff001fef2c = t624;
    *(uint8_t*)0x7fff001fef2b = t625;
    *(uint8_t*)0x7fff001fef2a = t626;
    *(uint8_t*)0x7fff001fef29 = t627;
    *(uint64_t*)0x7fff001fef28 = v8960;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t628;
    *(uint8_t*)0x7fff001fef36 = t629;
    *(uint8_t*)0x7fff001fef35 = t630;
    *(uint8_t*)0x7fff001fef34 = t631;
    *(uint8_t*)0x7fff001fef33 = t632;
    *(uint8_t*)0x7fff001fef32 = t633;
    *(uint8_t*)0x7fff001fef31 = t634;
    *(uint64_t*)0x7fff001fef30 = v8962;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8964;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t635;
    *(uint8_t*)0x7fff001fef56 = t636;
    *(uint8_t*)0x7fff001fef55 = t637;
    *(uint8_t*)0x7fff001fef54 = t638;
    *(uint8_t*)0x7fff001fef53 = t639;
    *(uint8_t*)0x7fff001fef52 = t640;
    *(uint8_t*)0x7fff001fef51 = t641;
    *(uint64_t*)0x7fff001fef50 = v8968;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8970;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t642;
    *(uint8_t*)0x7fff001fef86 = t643;
    *(uint8_t*)0x7fff001fef85 = t644;
    *(uint8_t*)0x7fff001fef84 = t645;
    *(uint8_t*)0x7fff001fef83 = t646;
    *(uint8_t*)0x7fff001fef82 = t647;
    *(uint8_t*)0x7fff001fef81 = t648;
    *(uint64_t*)0x7fff001fef80 = v9348;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t649;
    *(uint8_t*)0x7fff001fef8e = t650;
    *(uint8_t*)0x7fff001fef8d = t651;
    *(uint8_t*)0x7fff001fef8c = t652;
    *(uint8_t*)0x7fff001fef8b = t653;
    *(uint8_t*)0x7fff001fef8a = t654;
    *(uint8_t*)0x7fff001fef89 = t655;
    *(uint64_t*)0x7fff001fef88 = v8978;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t656;
    *(uint8_t*)0x7fff001fefa6 = t657;
    *(uint8_t*)0x7fff001fefa5 = t658;
    *(uint8_t*)0x7fff001fefa4 = t659;
    *(uint8_t*)0x7fff001fefa3 = t660;
    *(uint8_t*)0x7fff001fefa2 = t661;
    *(uint8_t*)0x7fff001fefa1 = t662;
    *(uint64_t*)0x7fff001fefa0 = v8982;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x141f44a09: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x141f44a1c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x39;
    *(uint8_t*)0x7fff001fefd1 = 0x89;
    *(uint64_t*)0x7fff001fefd0 = v9651;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9673;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t663;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9039;
    *(uint8_t*)0x7fff001fedde = v9040;
    *(uint8_t*)0x7fff001feddd = v9041;
    *(uint8_t*)0x7fff001feddc = v9042;
    *(uint8_t*)0x7fff001feddb = v9043;
    *(uint8_t*)0x7fff001fedda = v9044;
    *(uint8_t*)0x7fff001fedd9 = v9045;
    *(uint8_t*)0x7fff001fedd7 = v9020;
    *(uint8_t*)0x7fff001fedd6 = v9021;
    *(uint8_t*)0x7fff001fedd5 = v9022;
    *(uint8_t*)0x7fff001fedd4 = v9023;
    *(uint8_t*)0x7fff001fedd3 = v9024;
    *(uint8_t*)0x7fff001fedd2 = v9025;
    *(uint8_t*)0x7fff001fedd1 = v9026;
    *(uint128_t*)0x7fff001fedd0 = v9706;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t664;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9069;
    *(uint8_t*)0x7fff001fedfe = v9070;
    *(uint8_t*)0x7fff001fedfd = v9071;
    *(uint8_t*)0x7fff001fedfc = v9072;
    *(uint8_t*)0x7fff001fedfb = v9073;
    *(uint8_t*)0x7fff001fedfa = v9074;
    *(uint8_t*)0x7fff001fedf9 = v9075;
    *(uint8_t*)0x7fff001fedf7 = v9050;
    *(uint8_t*)0x7fff001fedf6 = v9051;
    *(uint8_t*)0x7fff001fedf5 = v9052;
    *(uint8_t*)0x7fff001fedf4 = v9053;
    *(uint8_t*)0x7fff001fedf3 = v9054;
    *(uint8_t*)0x7fff001fedf2 = v9055;
    *(uint8_t*)0x7fff001fedf1 = v9056;
    *(uint128_t*)0x7fff001fedf0 = v9783;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9110;
    *(uint8_t*)0x7fff001fee1e = v9111;
    *(uint8_t*)0x7fff001fee1d = v9112;
    *(uint8_t*)0x7fff001fee1c = v9113;
    *(uint8_t*)0x7fff001fee1b = v9114;
    *(uint8_t*)0x7fff001fee1a = v9115;
    *(uint8_t*)0x7fff001fee19 = v9116;
    *(uint8_t*)0x7fff001fee17 = v9099;
    *(uint8_t*)0x7fff001fee16 = v9100;
    *(uint8_t*)0x7fff001fee15 = v9101;
    *(uint8_t*)0x7fff001fee14 = v9102;
    *(uint8_t*)0x7fff001fee13 = v9103;
    *(uint8_t*)0x7fff001fee12 = v9104;
    *(uint8_t*)0x7fff001fee11 = v9105;
    *(uint128_t*)0x7fff001fee10 = v9860;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t666;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9216;
    *(uint8_t*)0x7fff001fee5e = v9217;
    *(uint8_t*)0x7fff001fee5d = v9218;
    *(uint8_t*)0x7fff001fee5c = v9219;
    *(uint8_t*)0x7fff001fee5b = v9220;
    *(uint8_t*)0x7fff001fee5a = v9221;
    *(uint8_t*)0x7fff001fee59 = v9222;
    *(uint8_t*)0x7fff001fee57 = v9178;
    *(uint8_t*)0x7fff001fee56 = v9179;
    *(uint8_t*)0x7fff001fee55 = v9180;
    *(uint8_t*)0x7fff001fee54 = v9181;
    *(uint8_t*)0x7fff001fee53 = v9182;
    *(uint8_t*)0x7fff001fee52 = v9183;
    *(uint8_t*)0x7fff001fee51 = v9184;
    *(uint128_t*)0x7fff001fee50 = v10013;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t667;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9406;
    *(uint8_t*)0x7fff001feebe = v9407;
    *(uint8_t*)0x7fff001feebd = v9408;
    *(uint8_t*)0x7fff001feebc = v9409;
    *(uint8_t*)0x7fff001feebb = v9410;
    *(uint8_t*)0x7fff001feeba = v9411;
    *(uint8_t*)0x7fff001feeb9 = v9412;
    *(uint8_t*)0x7fff001feeb7 = v9395;
    *(uint8_t*)0x7fff001feeb6 = v9396;
    *(uint8_t*)0x7fff001feeb5 = v9397;
    *(uint8_t*)0x7fff001feeb4 = v9398;
    *(uint8_t*)0x7fff001feeb3 = v9399;
    *(uint8_t*)0x7fff001feeb2 = v9400;
    *(uint8_t*)0x7fff001feeb1 = v9401;
    *(uint128_t*)0x7fff001feeb0 = v10242;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t668;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9428;
    *(uint8_t*)0x7fff001feece = v9429;
    *(uint8_t*)0x7fff001feecd = v9430;
    *(uint8_t*)0x7fff001feecc = v9431;
    *(uint8_t*)0x7fff001feecb = v9432;
    *(uint8_t*)0x7fff001feeca = v9433;
    *(uint8_t*)0x7fff001feec9 = v9434;
    *(uint8_t*)0x7fff001feec7 = v9417;
    *(uint8_t*)0x7fff001feec6 = v9418;
    *(uint8_t*)0x7fff001feec5 = v9419;
    *(uint8_t*)0x7fff001feec4 = v9420;
    *(uint8_t*)0x7fff001feec3 = v9421;
    *(uint8_t*)0x7fff001feec2 = v9422;
    *(uint8_t*)0x7fff001feec1 = v9423;
    *(uint128_t*)0x7fff001feec0 = v10281;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t669;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9469;
    *(uint8_t*)0x7fff001feeee = v9470;
    *(uint8_t*)0x7fff001feeed = v9471;
    *(uint8_t*)0x7fff001feeec = v9472;
    *(uint8_t*)0x7fff001feeeb = v9473;
    *(uint8_t*)0x7fff001feeea = v9474;
    *(uint8_t*)0x7fff001feee9 = v9475;
    *(uint8_t*)0x7fff001feee7 = v9450;
    *(uint8_t*)0x7fff001feee6 = v9451;
    *(uint8_t*)0x7fff001feee5 = v9452;
    *(uint8_t*)0x7fff001feee4 = v9453;
    *(uint8_t*)0x7fff001feee3 = v9454;
    *(uint8_t*)0x7fff001feee2 = v9455;
    *(uint8_t*)0x7fff001feee1 = v9456;
    *(uint128_t*)0x7fff001feee0 = v10358;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t670;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v9529;
    *(uint8_t*)0x7fff001fef1e = v9530;
    *(uint8_t*)0x7fff001fef1d = v9531;
    *(uint8_t*)0x7fff001fef1c = v9532;
    *(uint8_t*)0x7fff001fef1b = v9533;
    *(uint8_t*)0x7fff001fef1a = v9534;
    *(uint8_t*)0x7fff001fef19 = v9535;
    *(uint8_t*)0x7fff001fef17 = v9510;
    *(uint8_t*)0x7fff001fef16 = v9511;
    *(uint8_t*)0x7fff001fef15 = v9512;
    *(uint8_t*)0x7fff001fef14 = v9513;
    *(uint8_t*)0x7fff001fef13 = v9514;
    *(uint8_t*)0x7fff001fef12 = v9515;
    *(uint8_t*)0x7fff001fef11 = v9516;
    *(uint128_t*)0x7fff001fef10 = v10473;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t671;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v9559;
    *(uint8_t*)0x7fff001fef2e = v9560;
    *(uint8_t*)0x7fff001fef2d = v9561;
    *(uint8_t*)0x7fff001fef2c = v9562;
    *(uint8_t*)0x7fff001fef2b = v9563;
    *(uint8_t*)0x7fff001fef2a = v9564;
    *(uint8_t*)0x7fff001fef29 = v9565;
    *(uint8_t*)0x7fff001fef27 = v9540;
    *(uint8_t*)0x7fff001fef26 = v9541;
    *(uint8_t*)0x7fff001fef25 = v9542;
    *(uint8_t*)0x7fff001fef24 = v9543;
    *(uint8_t*)0x7fff001fef23 = v9544;
    *(uint8_t*)0x7fff001fef22 = v9545;
    *(uint8_t*)0x7fff001fef21 = v9546;
    *(uint128_t*)0x7fff001fef20 = v10512;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t672;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v9570;
    *(uint8_t*)0x7fff001fef3e = v9571;
    *(uint8_t*)0x7fff001fef3d = v9572;
    *(uint8_t*)0x7fff001fef3c = v9573;
    *(uint8_t*)0x7fff001fef3b = v9574;
    *(uint8_t*)0x7fff001fef3a = v9575;
    *(uint8_t*)0x7fff001fef39 = v9576;
    *(uint8_t*)0x7fff001fef37 = v9551;
    *(uint8_t*)0x7fff001fef36 = v9552;
    *(uint8_t*)0x7fff001fef35 = v9553;
    *(uint8_t*)0x7fff001fef34 = v9554;
    *(uint8_t*)0x7fff001fef33 = v9555;
    *(uint8_t*)0x7fff001fef32 = v9556;
    *(uint8_t*)0x7fff001fef31 = v9557;
    *(uint128_t*)0x7fff001fef30 = v10551;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140063534: mov qword ptr [rdx - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t673;
    *(uint8_t*)0x7fff001feff6 = t674;
    *(uint8_t*)0x7fff001feff5 = t675;
    *(uint8_t*)0x7fff001feff4 = t676;
    *(uint8_t*)0x7fff001feff3 = t677;
    *(uint8_t*)0x7fff001feff2 = t678;
    *(uint8_t*)0x7fff001feff1 = t679;
    *(uint64_t*)0x7fff001feff0 = v10685;

    // 0x140063538: mov qword ptr [rdx - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t680;
    *(uint8_t*)0x7fff001fefee = t681;
    *(uint8_t*)0x7fff001fefed = t682;
    *(uint8_t*)0x7fff001fefec = t683;
    *(uint8_t*)0x7fff001fefeb = t684;
    *(uint8_t*)0x7fff001fefea = t685;
    *(uint8_t*)0x7fff001fefe9 = t686;
    *(uint64_t*)0x7fff001fefe8 = v10691;

    // 0x140063540: mov qword ptr [rdx - 0x18], 0xeacd857
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0xe;
    *(uint8_t*)0x7fff001fefe2 = 0xac;
    *(uint8_t*)0x7fff001fefe1 = 0xd8;
    *(uint64_t*)0x7fff001fefe0 = 0xeacd857;

    // 0x140063548: mov qword ptr [rax + 0x373f55], rcx
    *(uint64_t*)0x140377d18 = v10731;

    // 0x140063556: mov qword ptr [rdx - 0x40], r8
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v10757;

    // 0x140063561: mov qword ptr [rdx - 0x60], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xd;
    *(uint8_t*)0x7fff001fef99 = 0x1f;
    *(uint64_t*)0x7fff001fef98 = v10775;

    // 0x140063565: mov qword ptr [r12], 1
    *(uint64_t*)0x7fff001fedd0 = 0x1;

    // 0x14006357a: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fedff = t687;
    *(uint8_t*)0x7fff001fedfe = t688;
    *(uint8_t*)0x7fff001fedfd = t689;
    *(uint8_t*)0x7fff001fedfc = t690;
    *(uint8_t*)0x7fff001fedfb = t691;
    *(uint8_t*)0x7fff001fedfa = t692;
    *(uint8_t*)0x7fff001fedf9 = t693;
    *(uint64_t*)0x7fff001fedf8 = v10801;

    // 0x14006357f: mov qword ptr [r12 + 0x80], rsi
    *(uint64_t*)0x7fff001fee50 = v10755;

    // 0x140063587: mov qword ptr [r12 + 0xe0], r8
    *(uint64_t*)0x7fff001feeb0 = v10757;

    // 0x140063593: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001feeb8 = v10841;

    // 0x14006359b: mov qword ptr [r12 + 0x150], rcx
    *(uint64_t*)0x7fff001fef20 = v10731;

    // 0x1400635a3: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fef38 = v10755;

    // 0x140394d6d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x39;
    *(uint8_t*)0x7fff001fef89 = 0x4d;
    *(uint64_t*)0x7fff001fef88 = 0x140394d71;

    // 0x1403b050f: call 0x14038d2b0
    *(uint64_t*)0x7fff001fedc0 = 0x1403b0514;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedc8 = v10905;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fedf7 = t694;
    *(uint8_t*)0x7fff001fedf6 = t695;
    *(uint8_t*)0x7fff001fedf5 = t696;
    *(uint8_t*)0x7fff001fedf4 = t697;
    *(uint8_t*)0x7fff001fedf3 = t698;
    *(uint8_t*)0x7fff001fedf2 = t699;
    *(uint8_t*)0x7fff001fedf1 = t700;
    *(uint64_t*)0x7fff001fedf0 = v10911;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fedf8 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee08 = v10915;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee17 = t701;
    *(uint8_t*)0x7fff001fee16 = t702;
    *(uint8_t*)0x7fff001fee15 = t703;
    *(uint8_t*)0x7fff001fee14 = t704;
    *(uint8_t*)0x7fff001fee13 = t705;
    *(uint8_t*)0x7fff001fee12 = t706;
    *(uint8_t*)0x7fff001fee11 = t707;
    *(uint64_t*)0x7fff001fee10 = v10917;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee18 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fee38 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint64_t*)0x7fff001fee48 = v10925;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fedb8 = v10937;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fee50 = v11191;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fedb8 = v11205;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee68 = v11239;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fedb8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fedb0 = v11252;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fedaf = t708;
    *(uint8_t*)0x7fff001fedae = t709;
    *(uint8_t*)0x7fff001fedad = t710;
    *(uint8_t*)0x7fff001fedac = t711;
    *(uint8_t*)0x7fff001fedab = t712;
    *(uint8_t*)0x7fff001fedaa = t713;
    *(uint8_t*)0x7fff001feda9 = t714;
    *(uint64_t*)0x7fff001feda8 = v10955;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001fee80 = v11314;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v10935;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001feeb0 = v11330;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feebf = t715;
    *(uint8_t*)0x7fff001feebe = t716;
    *(uint8_t*)0x7fff001feebd = t717;
    *(uint8_t*)0x7fff001feebc = t718;
    *(uint8_t*)0x7fff001feebb = t719;
    *(uint8_t*)0x7fff001feeba = t720;
    *(uint8_t*)0x7fff001feeb9 = t721;
    *(uint64_t*)0x7fff001feeb8 = v10939;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001feec7 = t722;
    *(uint8_t*)0x7fff001feec6 = t723;
    *(uint8_t*)0x7fff001feec5 = t724;
    *(uint8_t*)0x7fff001feec4 = t725;
    *(uint8_t*)0x7fff001feec3 = t726;
    *(uint8_t*)0x7fff001feec2 = t727;
    *(uint8_t*)0x7fff001feec1 = t728;
    *(uint64_t*)0x7fff001feec0 = v10941;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feec8 = v10943;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001feee7 = t729;
    *(uint8_t*)0x7fff001feee6 = t730;
    *(uint8_t*)0x7fff001feee5 = t731;
    *(uint8_t*)0x7fff001feee4 = t732;
    *(uint8_t*)0x7fff001feee3 = t733;
    *(uint8_t*)0x7fff001feee2 = t734;
    *(uint8_t*)0x7fff001feee1 = t735;
    *(uint64_t*)0x7fff001feee0 = v10947;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v10949;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef17 = t736;
    *(uint8_t*)0x7fff001fef16 = t737;
    *(uint8_t*)0x7fff001fef15 = t738;
    *(uint8_t*)0x7fff001fef14 = t739;
    *(uint8_t*)0x7fff001fef13 = t740;
    *(uint8_t*)0x7fff001fef12 = t741;
    *(uint8_t*)0x7fff001fef11 = t742;
    *(uint64_t*)0x7fff001fef10 = v11327;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint64_t*)0x7fff001fef18 = v10957;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x7f;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1f;
    *(uint8_t*)0x7fff001fef31 = 0xef;
    *(uint64_t*)0x7fff001fef30 = v10961;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x1400df7b4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef60 = v11630;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11652;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x1;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint128_t*)0x7fff001fed20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t743;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = v11048;
    *(uint8_t*)0x7fff001fed3e = v11049;
    *(uint8_t*)0x7fff001fed3d = v11050;
    *(uint8_t*)0x7fff001fed3c = v11051;
    *(uint8_t*)0x7fff001fed3b = v11052;
    *(uint8_t*)0x7fff001fed3a = v11053;
    *(uint8_t*)0x7fff001fed39 = v11054;
    *(uint8_t*)0x7fff001fed37 = v11029;
    *(uint8_t*)0x7fff001fed36 = v11030;
    *(uint8_t*)0x7fff001fed35 = v11031;
    *(uint8_t*)0x7fff001fed34 = v11032;
    *(uint8_t*)0x7fff001fed33 = v11033;
    *(uint8_t*)0x7fff001fed32 = v11034;
    *(uint8_t*)0x7fff001fed31 = v11035;
    *(uint128_t*)0x7fff001fed30 = v11761;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t744;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v11089;
    *(uint8_t*)0x7fff001fed5e = v11090;
    *(uint8_t*)0x7fff001fed5d = v11091;
    *(uint8_t*)0x7fff001fed5c = v11092;
    *(uint8_t*)0x7fff001fed5b = v11093;
    *(uint8_t*)0x7fff001fed5a = v11094;
    *(uint8_t*)0x7fff001fed59 = v11095;
    *(uint8_t*)0x7fff001fed57 = v11078;
    *(uint8_t*)0x7fff001fed56 = v11079;
    *(uint8_t*)0x7fff001fed55 = v11080;
    *(uint8_t*)0x7fff001fed54 = v11081;
    *(uint8_t*)0x7fff001fed53 = v11082;
    *(uint8_t*)0x7fff001fed52 = v11083;
    *(uint8_t*)0x7fff001fed51 = v11084;
    *(uint128_t*)0x7fff001fed50 = v11838;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint128_t*)0x7fff001fed70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x200007fff001fefb8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint128_t*)0x7fff001fedb0 = 0x7fff001fef88;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x7fff001fefc00000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t745;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v11407;
    *(uint8_t*)0x7fff001fee0e = v11408;
    *(uint8_t*)0x7fff001fee0d = v11409;
    *(uint8_t*)0x7fff001fee0c = v11410;
    *(uint8_t*)0x7fff001fee0b = v11411;
    *(uint8_t*)0x7fff001fee0a = v11412;
    *(uint8_t*)0x7fff001fee09 = v11413;
    *(uint8_t*)0x7fff001fee07 = v11396;
    *(uint8_t*)0x7fff001fee06 = v11397;
    *(uint8_t*)0x7fff001fee05 = v11398;
    *(uint8_t*)0x7fff001fee04 = v11399;
    *(uint8_t*)0x7fff001fee03 = v11400;
    *(uint8_t*)0x7fff001fee02 = v11401;
    *(uint8_t*)0x7fff001fee01 = v11402;
    *(uint128_t*)0x7fff001fee00 = v12257;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t746;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v11448;
    *(uint8_t*)0x7fff001fee2e = v11449;
    *(uint8_t*)0x7fff001fee2d = v11450;
    *(uint8_t*)0x7fff001fee2c = v11451;
    *(uint8_t*)0x7fff001fee2b = v11452;
    *(uint8_t*)0x7fff001fee2a = v11453;
    *(uint8_t*)0x7fff001fee29 = v11454;
    *(uint8_t*)0x7fff001fee27 = v11429;
    *(uint8_t*)0x7fff001fee26 = v11430;
    *(uint8_t*)0x7fff001fee25 = v11431;
    *(uint8_t*)0x7fff001fee24 = v11432;
    *(uint8_t*)0x7fff001fee23 = v11433;
    *(uint8_t*)0x7fff001fee22 = v11434;
    *(uint8_t*)0x7fff001fee21 = v11435;
    *(uint128_t*)0x7fff001fee20 = v12334;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t747;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v11508;
    *(uint8_t*)0x7fff001fee5e = v11509;
    *(uint8_t*)0x7fff001fee5d = v11510;
    *(uint8_t*)0x7fff001fee5c = v11511;
    *(uint8_t*)0x7fff001fee5b = v11512;
    *(uint8_t*)0x7fff001fee5a = v11513;
    *(uint8_t*)0x7fff001fee59 = v11514;
    *(uint8_t*)0x7fff001fee57 = v11489;
    *(uint8_t*)0x7fff001fee56 = v11490;
    *(uint8_t*)0x7fff001fee55 = v11491;
    *(uint8_t*)0x7fff001fee54 = v11492;
    *(uint8_t*)0x7fff001fee53 = v11493;
    *(uint8_t*)0x7fff001fee52 = v11494;
    *(uint8_t*)0x7fff001fee51 = v11495;
    *(uint128_t*)0x7fff001fee50 = v12449;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xef;
    *(uint128_t*)0x7fff001fee60 = 0x7fff001fefe0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001fefb80000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417c3189: push rbp
    *(uint8_t*)0x7fff001fed07 = t729;
    *(uint8_t*)0x7fff001fed06 = t730;
    *(uint8_t*)0x7fff001fed05 = t731;
    *(uint8_t*)0x7fff001fed04 = t732;
    *(uint8_t*)0x7fff001fed03 = t733;
    *(uint8_t*)0x7fff001fed02 = t734;
    *(uint8_t*)0x7fff001fed01 = t735;
    *(uint64_t*)0x7fff001fed00 = v10947;

    // 0x1417c31ed: mov qword ptr [r9 - 8], r11
    *(uint8_t*)0x7fff001fef87 = t748;
    *(uint8_t*)0x7fff001fef86 = t749;
    *(uint8_t*)0x7fff001fef85 = t750;
    *(uint8_t*)0x7fff001fef84 = t751;
    *(uint8_t*)0x7fff001fef83 = t752;
    *(uint8_t*)0x7fff001fef82 = t753;
    *(uint8_t*)0x7fff001fef81 = t754;
    *(uint64_t*)0x7fff001fef80 = v12689;

    // 0x1417c31f1: mov qword ptr [r9 - 0x10], rdi
    *(uint8_t*)0x7fff001fef7f = t755;
    *(uint8_t*)0x7fff001fef7e = t756;
    *(uint8_t*)0x7fff001fef7d = t757;
    *(uint8_t*)0x7fff001fef7c = t758;
    *(uint8_t*)0x7fff001fef7b = t759;
    *(uint8_t*)0x7fff001fef7a = t760;
    *(uint8_t*)0x7fff001fef79 = t761;
    *(uint64_t*)0x7fff001fef78 = v12677;

    // 0x1417c31f5: mov qword ptr [r9 - 0x18], r10
    *(uint8_t*)0x7fff001fef77 = t762;
    *(uint8_t*)0x7fff001fef76 = t763;
    *(uint8_t*)0x7fff001fef75 = t764;
    *(uint8_t*)0x7fff001fef74 = t765;
    *(uint8_t*)0x7fff001fef73 = t766;
    *(uint8_t*)0x7fff001fef72 = t767;
    *(uint8_t*)0x7fff001fef71 = t768;
    *(uint64_t*)0x7fff001fef70 = v12687;

    // 0x1417c31f9: mov qword ptr [r9 - 0x20], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x60;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x4;
    *(uint64_t*)0x7fff001fef68 = v12675;

    // 0x1417c31fd: mov qword ptr [r9 - 0x28], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xef;
    *(uint64_t*)0x7fff001fef60 = v12679;

    // 0x1417c3201: mov qword ptr [r9 - 0x30], r13
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x7f;
    *(uint8_t*)0x7fff001fef5c = 0xff;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x1f;
    *(uint8_t*)0x7fff001fef59 = 0xef;
    *(uint64_t*)0x7fff001fef58 = v12695;

    // 0x1417c3205: mov qword ptr [r9 - 0x38], r14
    *(uint8_t*)0x7fff001fef57 = t769;
    *(uint8_t*)0x7fff001fef56 = t770;
    *(uint8_t*)0x7fff001fef55 = t771;
    *(uint8_t*)0x7fff001fef54 = t772;
    *(uint8_t*)0x7fff001fef53 = t773;
    *(uint8_t*)0x7fff001fef52 = t774;
    *(uint8_t*)0x7fff001fef51 = t775;
    *(uint64_t*)0x7fff001fef50 = v12691;

    // 0x1417c3209: mov qword ptr [r9 - 0x40], r15
    *(uint8_t*)0x7fff001fef4f = t776;
    *(uint8_t*)0x7fff001fef4e = t777;
    *(uint8_t*)0x7fff001fef4d = t778;
    *(uint8_t*)0x7fff001fef4c = t779;
    *(uint8_t*)0x7fff001fef4b = t780;
    *(uint8_t*)0x7fff001fef4a = t781;
    *(uint8_t*)0x7fff001fef49 = t782;
    *(uint64_t*)0x7fff001fef48 = v12693;

    // 0x1417c320d: mov byte ptr [r9 - 0x81], bl
    *(uint8_t*)0x7fff001fef07 = 0x0;

    // 0x1417c3214: mov qword ptr [r9 - 0x70], rbp
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x7f;
    *(uint8_t*)0x7fff001fef1c = 0xff;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x1f;
    *(uint8_t*)0x7fff001fef19 = 0xef;
    *(uint64_t*)0x7fff001fef18 = v12697;

    // 0x1417c321c: mov qword ptr [r9 - 0x48], 0xeacc8e7
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0xe;
    *(uint8_t*)0x7fff001fef42 = 0xac;
    *(uint8_t*)0x7fff001fef41 = 0xc8;
    *(uint64_t*)0x7fff001fef40 = 0xeacc8e7;

    // 0x1417c3224: mov qword ptr [rcx + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v12802;

    // 0x1417c3232: mov qword ptr [r9 - 0xb0], rdi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1b;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = v12826;

    // 0x1417c3246: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fed17 = t783;
    *(uint8_t*)0x7fff001fed16 = t784;
    *(uint8_t*)0x7fff001fed15 = t785;
    *(uint8_t*)0x7fff001fed14 = t786;
    *(uint8_t*)0x7fff001fed13 = t787;
    *(uint8_t*)0x7fff001fed12 = t788;
    *(uint8_t*)0x7fff001fed11 = t789;
    *(uint64_t*)0x7fff001fed10 = v12841;

    // 0x1417c324a: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001fed97 = t790;
    *(uint8_t*)0x7fff001fed96 = t791;
    *(uint8_t*)0x7fff001fed95 = t792;
    *(uint8_t*)0x7fff001fed94 = t793;
    *(uint8_t*)0x7fff001fed93 = t794;
    *(uint8_t*)0x7fff001fed92 = t795;
    *(uint8_t*)0x7fff001fed91 = t796;
    *(uint64_t*)0x7fff001fed90 = v12673;

    // 0x1417c3252: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xef;
    *(uint64_t*)0x7fff001fedf8 = v12802;

    // 0x1417c325a: mov qword ptr [r12 + 0x118], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12671;

    // 0x1417c3262: mov qword ptr [r12 + 0x168], 0x13880
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1;
    *(uint8_t*)0x7fff001fee79 = 0x38;
    *(uint64_t*)0x7fff001fee78 = 0x13880;

    // 0x14044bafc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x44;
    *(uint8_t*)0x7fff001fed09 = 0xbb;
    *(uint64_t*)0x7fff001fed08 = 0x14044bb01;

    // 0x14044bb09: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x44;
    *(uint8_t*)0x7fff001feec9 = 0xbb;
    *(uint64_t*)0x7fff001feec8 = 0x14044bb0d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feec7 = t797;
    *(uint8_t*)0x7fff001feec6 = t798;
    *(uint8_t*)0x7fff001feec5 = t799;
    *(uint8_t*)0x7fff001feec4 = t800;
    *(uint8_t*)0x7fff001feec3 = t801;
    *(uint8_t*)0x7fff001feec2 = t802;
    *(uint8_t*)0x7fff001feec1 = t803;
    *(uint64_t*)0x7fff001feec0 = v12949;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v12981;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001feeb7 = t804;
    *(uint8_t*)0x7fff001feeb6 = t805;
    *(uint8_t*)0x7fff001feeb5 = t806;
    *(uint8_t*)0x7fff001feeb4 = t807;
    *(uint8_t*)0x7fff001feeb3 = t808;
    *(uint8_t*)0x7fff001feeb2 = t809;
    *(uint8_t*)0x7fff001feeb1 = t810;
    *(uint64_t*)0x7fff001feeb0 = v12979;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x1b;
    *(uint8_t*)0x7fff001fee89 = 0x9;
    *(uint64_t*)0x7fff001fee88 = 0x1401b090d;

    // 0x7b430c4271eecfb6: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t811;
    *(uint8_t*)0x142d3816341e0b7c = t811;

    // 0x7b430c4271eecfb8: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t812;
    *(uint8_t*)0x142d3816341e0b7c = t812;

    // 0x7b430c4271eecfba: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t813;
    *(uint8_t*)0x142d3816341e0b7c = t813;

    // 0x7b430c4271eecfbc: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t814;
    *(uint8_t*)0x142d3816341e0b7c = t814;

    // 0x7b430c4271eecfbe: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t815;
    *(uint8_t*)0x142d3816341e0b7c = t815;

    // 0x7b430c4271eecfc0: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t816;
    *(uint8_t*)0x142d3816341e0b7c = t816;

    // 0x7b430c4271eecfc2: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t817;
    *(uint8_t*)0x142d3816341e0b7c = t817;

    // 0x7b430c4271eecfc4: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t818;
    *(uint8_t*)0x142d3816341e0b7c = t818;

    // 0x7b430c4271eecfc6: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t819;
    *(uint8_t*)0x142d3816341e0b7c = t819;

    // 0x7b430c4271eecfc8: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t820;
    *(uint8_t*)0x142d3816341e0b7c = t820;

    // 0x7b430c4271eecfca: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t821;
    *(uint8_t*)0x142d3816341e0b7c = t821;

    // 0x7b430c4271eecfcc: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t822;
    *(uint8_t*)0x142d3816341e0b7c = t822;

    // 0x7b430c4271eecfce: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t823;
    *(uint8_t*)0x142d3816341e0b7c = t823;

    // 0x7b430c4271eecfd0: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t824;
    *(uint8_t*)0x142d3816341e0b7c = t824;

    // 0x7b430c4271eecfd2: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t825;
    *(uint8_t*)0x142d3816341e0b7c = t825;

    // 0x7b430c4271eecfd4: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t826;
    *(uint8_t*)0x142d3816341e0b7c = t826;

    // 0x7b430c4271eecfd6: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t827;
    *(uint8_t*)0x142d3816341e0b7c = t827;

    // 0x7b430c4271eecfd8: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t828;
    *(uint8_t*)0x142d3816341e0b7c = t828;

    // 0x7b430c4271eecfda: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t829;
    *(uint8_t*)0x142d3816341e0b7c = t829;

    // 0x7b430c4271eecfdc: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t830;
    *(uint8_t*)0x142d3816341e0b7c = t830;

    // 0x7b430c4271eecfde: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t831;
    *(uint8_t*)0x142d3816341e0b7c = t831;

    // 0x7b430c4271eecfe0: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t832;
    *(uint8_t*)0x142d3816341e0b7c = t832;

    // 0x7b430c4271eecfe2: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t833;
    *(uint8_t*)0x142d3816341e0b7c = t833;

    // 0x7b430c4271eecfe4: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t834;
    *(uint8_t*)0x142d3816341e0b7c = t834;

    // 0x7b430c4271eecfe6: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t835;
    *(uint8_t*)0x142d3816341e0b7c = t835;

    // 0x7b430c4271eecfe8: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t836;
    *(uint8_t*)0x142d3816341e0b7c = t836;

    // 0x7b430c4271eecfea: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t837;
    *(uint8_t*)0x142d3816341e0b7c = t837;

    // 0x7b430c4271eecfec: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t838;
    *(uint8_t*)0x142d3816341e0b7c = t838;

    // 0x7b430c4271eecfee: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t839;
    *(uint8_t*)0x142d3816341e0b7c = t839;

    // 0x7b430c4271eecff0: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t840;
    *(uint8_t*)0x142d3816341e0b7c = t840;

    // 0x7b430c4271eecff2: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t841;
    *(uint8_t*)0x142d3816341e0b7c = t841;

    // 0x7b430c4271eecff4: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t842;
    *(uint8_t*)0x142d3816341e0b7c = t842;

    // 0x7b430c4271eecff6: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t843;
    *(uint8_t*)0x142d3816341e0b7c = t843;

    // 0x7b430c4271eecff8: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t844;
    *(uint8_t*)0x142d3816341e0b7c = t844;

    // 0x7b430c4271eecffa: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t845;
    *(uint8_t*)0x142d3816341e0b7c = t845;

    // 0x7b430c4271eecffc: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t846;
    *(uint8_t*)0x142d3816341e0b7c = t846;

    // 0x7b430c4271eecffe: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t847;
    *(uint8_t*)0x142d3816341e0b7c = t847;

    // 0x7b430c4271eed000: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t848;
    *(uint8_t*)0x142d3816341e0b7c = t848;

    // 0x7b430c4271eed002: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t849;
    *(uint8_t*)0x142d3816341e0b7c = t849;

    // 0x7b430c4271eed004: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t850;
    *(uint8_t*)0x142d3816341e0b7c = t850;

    // 0x7b430c4271eed006: add byte ptr [rax], al
    *(uint8_t*)0x142d3816341e0b7c = t851;
    *(uint8_t*)0x142d3816341e0b7c = t851;
```
