# Devirtualized pseudocode — chain driver_1403e1403

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e1403` |
| seed | `0xf3163dab25079291` |
| insns_emulated | `3621` |
| expected_insns | `1147` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdb4076f1d119fc1d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1050 |
| raw mem_writes | 6204 |
| stmts after lifting | 2514 |
| constant-only writes before fold | 1324 |
| constant-only writes after fold  | 1324 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.04 |

## Final register state (meta.final_regs)

```
   rax = 0xdb4076f1d119e945
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xdb4076f1d119fc1f
```

## CSE common sub-expressions

```
    t1 = (v2867 - v2854)
    t2 = (v2869 - v2798)
    t3 = (v2885 + v2877)
    t4 = (v2798 + v2854)
    t5 = (v2899 + v2895)
    t6 = (v2988 ^ v2986)
    t7 = (v2990 * v2986)
    t8 = (v3001 >> 0x3c)
    t9 = (v3010 >> 0x20)
   t10 = (v3012 >> (zext<64>(extract<7:0>(v3003)) & 0x3f))
   t11 = (v3019 ^ v2997)
   t12 = (v3026 * v2986)
   t13 = (v3041 ^ v3039)
   t14 = (v3043 * v3039)
   t15 = (v3054 >> 0x3c)
   t16 = (v3063 >> 0x20)
   t17 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t18 = (v3072 ^ v3050)
   t19 = (v3079 * v3039)
   t20 = (v3086 ^ v3037)
   t21 = (v3101 ^ v3099)
   t22 = (v3114 * v3099)
   t23 = (v3125 >> 0x3c)
   t24 = (v3134 >> 0x20)
   t25 = (v3136 >> (zext<64>(extract<7:0>(v3127)) & 0x3f))
   t26 = (v3150 ^ v3090)
   t27 = (v3143 ^ v3121)
   t28 = (v3172 * v3099)
   t29 = (v3179 ^ v3097)
   t30 = (v3205 ^ v3203)
   t31 = (v3207 * v3203)
   t32 = (v3218 >> 0x3c)
   t33 = (v3227 >> 0x20)
   t34 = (v3229 >> (zext<64>(extract<7:0>(v3220)) & 0x3f))
   t35 = (v3243 ^ v3183)
   t36 = (v3236 ^ v3214)
   t37 = (v3252 * v3203)
   t38 = (v3259 ^ v3190)
   t39 = (v3270 ^ v3263)
   t40 = (v3292 | v3159)
   t41 = (v3294 | v3272)
   t42 = concat(0x0, ((v3313 == 1) ? 0x1 : 0x0))
   t43 = (v3321 ^ v3319)
   t44 = (v3323 * v3319)
   t45 = (v3334 >> 0x3c)
   t46 = (v3343 >> 0x20)
   t47 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t48 = (v3352 ^ v3330)
   t49 = (v3368 ^ v3366)
   t50 = (v3370 * v3366)
   t51 = (v3381 >> 0x3c)
   t52 = (v3390 >> 0x20)
   t53 = (v3392 >> (zext<64>(extract<7:0>(v3383)) & 0x3f))
   t54 = (v3359 * v3319)
   t55 = (v3399 ^ v3377)
   t56 = (v3410 * v3366)
   t57 = (v3406 ^ v3417)
   t58 = (v3430 ^ v3428)
   t59 = (v3443 * v3428)
   t60 = (v3454 >> 0x3c)
   t61 = (v3463 >> 0x20)
   t62 = (v3465 >> (zext<64>(extract<7:0>(v3456)) & 0x3f))
   t63 = (v3479 ^ v3421)
   t64 = (v3472 ^ v3450)
   t65 = (v3488 * v3428)
   t66 = (v3495 ^ v3417)
   t67 = (v3519 ^ v3499)
   t68 = zext<?>(v3528)
   t69 = (v3521 | v3481)
   t70 = concat(extract<63:8>(v3558), ((v3563 == 1) ? 0x1 : 0x0))
   t71 = (v3317 ^ v3567)
   t72 = (v3569 * v3567)
   t73 = (v3580 >> 0x3c)
   t74 = (v3589 >> 0x20)
   t75 = (v3591 >> (zext<64>(extract<7:0>(v3582)) & 0x3f))
   t76 = (v3598 ^ v3576)
   t77 = (v3605 * v3567)
   t78 = concat(extract<63:8>(v3558), (((v3563 == 1) ? 0x1 : 0x0) & 0x1))
   t79 = (v3612 ^ v3506)
   t80 = concat(0x0, ((v3645 == 1) ? 0x1 : 0x0))
   t81 = (v3653 ^ v3651)
   t82 = (v3655 * v3651)
   t83 = (v3666 >> 0x3c)
   t84 = (v3675 >> 0x20)
   t85 = (v3677 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t86 = zext<?>(v3692)
   t87 = zext<?>(v3695)
   t88 = (v3684 ^ v3662)
   t89 = (v3703 * v3651)
   t90 = (v3716 ^ v3714)
   t91 = (v3720 * v3714)
   t92 = (v3731 >> 0x3c)
   t93 = (v3740 >> 0x20)
   t94 = (v3742 >> (zext<64>(extract<7:0>(v3733)) & 0x3f))
   t95 = (v3749 ^ v3727)
   t96 = (v3756 * v3714)
   t97 = (v3710 ^ v3763)
   t98 = (v3774 ^ v3767)
   t99 = (v3785 ^ v3783)
  t100 = (v3798 * v3783)
  t101 = (v3809 >> 0x3c)
  t102 = (v3818 >> 0x20)
  t103 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
  t104 = (v3827 ^ v3805)
  t105 = (v3834 * v3783)
  t106 = (v3841 ^ v3763)
  t107 = (v3865 ^ v3863)
  t108 = (v3867 * v3863)
  t109 = (v3878 >> 0x3c)
  t110 = (v3889 >> 0x20)
  t111 = (v3891 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
  t112 = (v3905 ^ v3845)
  t113 = (v3907 | v3776)
  t114 = (v3898 ^ v3874)
  t115 = (v3921 * v3863)
  t116 = (v3928 ^ v3763)
  t117 = (v3939 ^ v3932)
  t118 = (v3941 | v3914)
  t119 = concat(0x0, ((v3982 == 1) ? 0x1 : 0x0))
  t120 = (v3272 | v3245)
  t121 = (v3986 | v3152)
  t122 = concat(0x0, ((v4054 == 0) ? 0x1 : 0x0))
  t123 = concat(0x0, (((v4054 == 0) ? 0x1 : 0x0) & 0xf6))
  t124 = zext<?>(v4124)
  t125 = (v4125 | v3696)
  t126 = (v4149 | v4116)
  t127 = (v4163 * v4156)
  t128 = (v4169 + v4165)
  t129 = (v4101 | v3529)
  t130 = (v4201 | v3696)
  t131 = (v4215 * v4208)
  t132 = (v4236 + v4217)
  t133 = (v4238 * v2049)
  t134 = (v6383 ^ v6379)
  t135 = (v6385 * v6379)
  t136 = (v6396 >> 0x3c)
  t137 = (v6405 >> 0x20)
  t138 = (v6407 >> (zext<64>(extract<7:0>(v6398)) & 0x3f))
  t139 = (v6423 ^ v6421)
  t140 = (v6427 * v6421)
  t141 = (v6438 >> 0x3c)
  t142 = (v6447 >> 0x20)
  t143 = (v6449 >> (zext<64>(extract<7:0>(v6440)) & 0x3f))
  t144 = (v6414 ^ v6392)
  t145 = (v6463 * v6379)
  t146 = (v6456 ^ v6434)
  t147 = (v6474 * v6421)
  t148 = (v6470 ^ v6481)
  t149 = (v6492 + v6485)
  t150 = (v6504 ^ v6502)
  t151 = (v6506 * v6502)
  t152 = (v6517 >> 0x3c)
  t153 = (v6526 >> 0x20)
  t154 = (v6528 >> (zext<64>(extract<7:0>(v6519)) & 0x3f))
  t155 = (v6535 ^ v6513)
  t156 = (v6542 * v6502)
  t157 = (v6549 ^ v6481)
  t158 = (v6560 ^ v6553)
  t159 = (v6571 ^ v6569)
  t160 = (v6573 * v6569)
  t161 = (v6584 >> 0x3c)
  t162 = (v6593 >> 0x20)
  t163 = (v6595 >> (zext<64>(extract<7:0>(v6586)) & 0x3f))
  t164 = (v6602 ^ v6580)
  t165 = (v6609 * v6569)
  t166 = (v6616 ^ v6481)
  t167 = (v6627 ^ v6620)
  t168 = (v6629 | v6562)
  t169 = concat(0x0, ((v6648 == 1) ? 0x1 : 0x0))
  t170 = (v6654 ^ v6652)
  t171 = (v6658 * v6652)
  t172 = (v6669 >> 0x3c)
  t173 = (v6678 >> 0x20)
  t174 = (v6680 >> (zext<64>(extract<7:0>(v6671)) & 0x3f))
  t175 = (v6687 ^ v6665)
  t176 = (v6694 * v6652)
  t177 = (v6701 ^ v6481)
  t178 = concat(0x0, ((v6727 == 1) ? 0x1 : 0x0))
  t179 = (v6737 ^ v6735)
  t180 = (v6739 * v6735)
  t181 = (v6750 >> 0x3c)
  t182 = (v6759 >> 0x20)
  t183 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t184 = zext<?>(v6788)
  t185 = (v6768 ^ v6746)
  t186 = (v6807 * v6735)
  t187 = (v6814 ^ v3097)
  t188 = (v6494 * v6789)
  t189 = (v6838 - v6825)
  t190 = (v6848 + v6825)
  t191 = (v6892 + v6818)
  t192 = (v6818 - v6852)
  t193 = (v6927 + v6919)
  t194 = (v6939 ^ v6937)
  t195 = (v6941 * v6937)
  t196 = (v6952 >> 0x3c)
  t197 = (v6961 >> 0x20)
  t198 = (v6963 >> (zext<64>(extract<7:0>(v6954)) & 0x3f))
  t199 = (v6929 * v6977)
  t200 = (v6979 + v6852)
  t201 = (v6970 ^ v6948)
  t202 = (v6991 * v6937)
  t203 = (v6998 ^ v3417)
  t204 = (v7020 - v6983)
  t205 = (v7034 - v6983)
  t206 = (v7036 - v7030)
  t207 = (v7052 + v7044)
  t208 = (v7054 * v3696)
  t209 = (v7030 + v7062)
  t210 = (v7066 + v6983)
  t211 = (v7076 - v7068)
  t212 = (v6977 | v6862)
  t213 = (v7108 * v7110)
  t214 = (v7116 * v7112)
  t215 = (v7118 + v7110)
  t216 = (v7130 - v7110)
  t217 = (v7110 ^ v7140)
  t218 = (v7142 * v7140)
  t219 = (v7153 >> 0x3c)
  t220 = (v7162 >> 0x20)
  t221 = (v7164 >> (zext<64>(extract<7:0>(v7155)) & 0x3f))
  t222 = (v7171 ^ v7149)
  t223 = (v7178 * v7140)
  t224 = (v7185 ^ v3763)
  t225 = (v7207 - v6983)
  t226 = (v7209 - v7030)
  t227 = (v7217 - v7062)
  t228 = (v7241 + v7233)
  t229 = (v7068 + v4272)
  t230 = (v7267 + v7259)
  t231 = (v7374 * v7112)
  t232 = (v7382 | v7384)
  t233 = (v7132 + v7376)
  t234 = (v7393 * v7386)
  t235 = (v7122 + v7401)
  t236 = (v7376 - v7401)
  t237 = (v7461 * v7463)
  t238 = (v7469 | v7384)
  t239 = (v7471 * v7463)
  t240 = (v7484 * v7482)
  t241 = (v7486 + v7465)
  t242 = (v7478 * v7459)
  t243 = (v7502 * v7463)
  t244 = (v7463 * v7482)
  t245 = (v7504 + v7498)
  t246 = (v7508 + v7498)
  t247 = (v7512 * v7380)
  t248 = (v7490 + v7528)
  t249 = (v7520 - v7528)
  t250 = -(v7604)
  t251 = -(v7637)
  t252 = (v7705 * v7707)
  t253 = (v7713 * v7707)
  t254 = (v7721 * v7719)
  t255 = (v7723 + v7709)
  t256 = (v7715 * v7703)
  t257 = (v7739 * v7707)
  t258 = (v7707 * v7719)
  t259 = (v7741 + v7735)
  t260 = (v7745 + v7735)
  t261 = (v7749 * v7380)
  t262 = (v7727 + v7765)
  t263 = (v7757 - v7765)
  t264 = (v7808 * v3529)
  t265 = (v7825 - v7810)
  t266 = (v8008 * v8010)
  t267 = (v8018 * v8012)
  t268 = (v8020 + v8004)
  t269 = (v8012 * v8000)
  t270 = (v8036 + v8032)
  t271 = (v8050 * v7090)
  t272 = (v8024 + v8052)
  t273 = (v8040 - v8052)
  t274 = (v8064 + v8080)
  t275 = (v8082 + v8064)
  t276 = (v8056 + v8106)
  t277 = (v8088 - v8106)
  t278 = (v8096 - v8106)
  t279 = (v8118 * v7380)
  t280 = (v8110 + v8134)
  t281 = (v8126 - v8134)
  t282 = -(v8179)
  t283 = -(v8212)
  t284 = -(v8260)
  t285 = -(v8295)
  t286 = (v8345 + v7002)
  t287 = (v8347 + v7827)
  t288 = (v8355 * v7380)
  t289 = (v7837 - v8363)
  t290 = (v8369 - v8367)
  t291 = (v8385 + v8377)
  t292 = (v8403 + v7810)
  t293 = (v8411 + v8363)
  t294 = (v8427 + v8419)
  t295 = (v8490 + v7189)
  t296 = (v8543 * v8010)
  t297 = (v8549 * v8010)
  t298 = (v8555 + v8551)
  t299 = (v8551 - v8565)
  t300 = (v8577 + v8569)
  t301 = (v8579 * v3529)
  t302 = (v8569 - v8587)
  t303 = (v8599 + v8591)
  t304 = (v8591 - v8609)
  t305 = (v8621 + v8613)
  t306 = (v8623 * v7380)
  t307 = (v8613 - v8631)
  t308 = (v8643 + v8635)
  t309 = (v8545 + v8504)
  t310 = (v8657 + v8565)
  t311 = (v8665 + v8587)
  t312 = (v8673 + v8609)
  t313 = (v8681 + v8631)
  t314 = (v8705 + v8697)
  t315 = (v8707 + v7281)
  t316 = extract<63:56>(v2048)
  t317 = extract<55:48>(v2048)
  t318 = extract<47:40>(v2048)
  t319 = extract<39:32>(v2048)
  t320 = extract<31:24>(v2048)
  t321 = extract<23:16>(v2048)
  t322 = extract<15:8>(v2048)
  t323 = extract<63:56>(v2050)
  t324 = extract<55:48>(v2050)
  t325 = extract<47:40>(v2050)
  t326 = extract<39:32>(v2050)
  t327 = extract<31:24>(v2050)
  t328 = extract<23:16>(v2050)
  t329 = extract<15:8>(v2050)
  t330 = extract<63:56>(v2054)
  t331 = extract<55:48>(v2054)
  t332 = extract<47:40>(v2054)
  t333 = extract<39:32>(v2054)
  t334 = extract<31:24>(v2054)
  t335 = extract<23:16>(v2054)
  t336 = extract<15:8>(v2054)
  t337 = extract<63:56>(v2058)
  t338 = extract<55:48>(v2058)
  t339 = extract<47:40>(v2058)
  t340 = extract<39:32>(v2058)
  t341 = extract<31:24>(v2058)
  t342 = extract<23:16>(v2058)
  t343 = extract<15:8>(v2058)
  t344 = extract<63:56>(v2056)
  t345 = extract<55:48>(v2056)
  t346 = extract<47:40>(v2056)
  t347 = extract<39:32>(v2056)
  t348 = extract<31:24>(v2056)
  t349 = extract<23:16>(v2056)
  t350 = extract<15:8>(v2056)
  t351 = extract<63:56>(v2051)
  t352 = extract<55:48>(v2051)
  t353 = extract<47:40>(v2051)
  t354 = extract<39:32>(v2051)
  t355 = extract<31:24>(v2051)
  t356 = extract<23:16>(v2051)
  t357 = extract<15:8>(v2051)
  t358 = extract<63:56>(v2053)
  t359 = extract<55:48>(v2053)
  t360 = extract<47:40>(v2053)
  t361 = extract<39:32>(v2053)
  t362 = extract<31:24>(v2053)
  t363 = extract<23:16>(v2053)
  t364 = extract<15:8>(v2053)
  t365 = extract<63:56>(v2055)
  t366 = extract<55:48>(v2055)
  t367 = extract<47:40>(v2055)
  t368 = extract<39:32>(v2055)
  t369 = extract<31:24>(v2055)
  t370 = extract<23:16>(v2055)
  t371 = extract<15:8>(v2055)
  t372 = extract<63:56>(v2057)
  t373 = extract<55:48>(v2057)
  t374 = extract<47:40>(v2057)
  t375 = extract<39:32>(v2057)
  t376 = extract<31:24>(v2057)
  t377 = extract<23:16>(v2057)
  t378 = extract<15:8>(v2057)
  t379 = extract<63:56>(v2403)
  t380 = extract<55:48>(v2403)
  t381 = extract<47:40>(v2403)
  t382 = extract<39:32>(v2403)
  t383 = extract<31:24>(v2403)
  t384 = extract<23:16>(v2403)
  t385 = extract<15:8>(v2403)
  t386 = extract<63:56>(v2059)
  t387 = extract<55:48>(v2059)
  t388 = extract<47:40>(v2059)
  t389 = extract<39:32>(v2059)
  t390 = extract<31:24>(v2059)
  t391 = extract<23:16>(v2059)
  t392 = extract<15:8>(v2059)
  t393 = extract<63:56>(v2049)
  t394 = extract<55:48>(v2049)
  t395 = extract<47:40>(v2049)
  t396 = extract<39:32>(v2049)
  t397 = extract<31:24>(v2049)
  t398 = extract<23:16>(v2049)
  t399 = extract<15:8>(v2049)
  t400 = extract<63:56>(v2854)
  t401 = extract<55:48>(v2854)
  t402 = extract<47:40>(v2854)
  t403 = extract<39:32>(v2854)
  t404 = extract<31:24>(v2854)
  t405 = extract<23:16>(v2854)
  t406 = extract<15:8>(v2854)
  t407 = extract<63:56>(v2907)
  t408 = extract<55:48>(v2907)
  t409 = extract<47:40>(v2907)
  t410 = extract<39:32>(v2907)
  t411 = extract<31:24>(v2907)
  t412 = extract<23:16>(v2907)
  t413 = extract<15:8>(v2907)
  t414 = extract<63:56>(v2792)
  t415 = extract<55:48>(v2792)
  t416 = extract<47:40>(v2792)
  t417 = extract<39:32>(v2792)
  t418 = extract<31:24>(v2792)
  t419 = extract<23:16>(v2792)
  t420 = extract<15:8>(v2792)
  t421 = extract<63:56>(v3152)
  t422 = extract<55:48>(v3152)
  t423 = extract<47:40>(v3152)
  t424 = extract<39:32>(v3152)
  t425 = extract<31:24>(v3152)
  t426 = extract<23:16>(v3152)
  t427 = extract<15:8>(v3152)
  t428 = extract<63:56>(v3097)
  t429 = extract<55:48>(v3097)
  t430 = extract<47:40>(v3097)
  t431 = extract<39:32>(v3097)
  t432 = extract<31:24>(v3097)
  t433 = extract<23:16>(v3097)
  t434 = extract<15:8>(v3097)
  t435 = extract<63:56>(v3317)
  t436 = extract<55:48>(v3317)
  t437 = extract<47:40>(v3317)
  t438 = extract<39:32>(v3317)
  t439 = extract<31:24>(v3317)
  t440 = extract<23:16>(v3317)
  t441 = extract<15:8>(v3317)
  t442 = extract<63:56>(v3417)
  t443 = extract<55:48>(v3417)
  t444 = extract<47:40>(v3417)
  t445 = extract<39:32>(v3417)
  t446 = extract<31:24>(v3417)
  t447 = extract<23:16>(v3417)
  t448 = extract<15:8>(v3417)
  t449 = (extract<31:0>(v3315) & 0x1)
  t450 = extract<63:56>(v3529)
  t451 = extract<55:48>(v3529)
  t452 = extract<47:40>(v3529)
  t453 = extract<39:32>(v3529)
  t454 = extract<31:24>(v3528)
  t455 = extract<23:16>(v3528)
  t456 = extract<15:8>(v3528)
  t457 = (v3623 - v3630)
  t458 = (((v3563 == 1) ? 0x1 : 0x0) & 0x1)
  t459 = zext<?>(v3691)
  t460 = (extract<31:0>(v3647) & v3692)
  t461 = extract<63:56>(v3718)
  t462 = extract<55:48>(v3718)
  t463 = extract<47:40>(v3718)
  t464 = extract<39:32>(v3718)
  t465 = extract<31:24>(v3718)
  t466 = extract<23:16>(v3718)
  t467 = extract<15:8>(v3718)
  t468 = extract<63:56>(v3763)
  t469 = extract<55:48>(v3763)
  t470 = extract<47:40>(v3763)
  t471 = extract<39:32>(v3763)
  t472 = extract<31:24>(v3763)
  t473 = extract<23:16>(v3763)
  t474 = extract<15:8>(v3763)
  t475 = (((v4054 == 0) ? 0x1 : 0x0) & 0xf6)
  t476 = zext<?>(v4123)
  t477 = extract<63:56>(v4125)
  t478 = extract<55:48>(v4125)
  t479 = extract<47:40>(v4125)
  t480 = extract<39:32>(v4125)
  t481 = extract<31:24>(v4124)
  t482 = extract<23:16>(v4124)
  t483 = extract<15:8>(v4124)
  t484 = extract<63:56>(v3696)
  t485 = extract<55:48>(v3696)
  t486 = extract<47:40>(v3696)
  t487 = extract<39:32>(v3696)
  t488 = extract<31:24>(v3695)
  t489 = extract<23:16>(v3695)
  t490 = extract<15:8>(v3695)
  t491 = extract<63:56>(v4181)
  t492 = extract<55:48>(v4181)
  t493 = extract<47:40>(v4181)
  t494 = extract<39:32>(v4181)
  t495 = extract<31:24>(v4181)
  t496 = extract<23:16>(v4181)
  t497 = extract<15:8>(v4181)
  t498 = extract<63:56>(v4257)
  t499 = extract<55:48>(v4257)
  t500 = extract<47:40>(v4257)
  t501 = extract<39:32>(v4257)
  t502 = extract<31:24>(v4257)
  t503 = extract<23:16>(v4257)
  t504 = extract<15:8>(v4257)
  t505 = extract<63:56>(v4285)
  t506 = extract<55:48>(v4285)
  t507 = extract<47:40>(v4285)
  t508 = extract<39:32>(v4285)
  t509 = extract<31:24>(v4285)
  t510 = extract<23:16>(v4285)
  t511 = extract<15:8>(v4285)
  t512 = extract<63:56>(v4311)
  t513 = extract<55:48>(v4311)
  t514 = extract<47:40>(v4311)
  t515 = extract<39:32>(v4311)
  t516 = extract<31:24>(v4311)
  t517 = extract<23:16>(v4311)
  t518 = extract<15:8>(v4311)
  t519 = extract<63:56>(v4324)
  t520 = extract<55:48>(v4324)
  t521 = extract<47:40>(v4324)
  t522 = extract<39:32>(v4324)
  t523 = extract<31:24>(v4324)
  t524 = extract<23:16>(v4324)
  t525 = extract<15:8>(v4324)
  t526 = extract<63:56>(v4365)
  t527 = extract<55:48>(v4365)
  t528 = extract<47:40>(v4365)
  t529 = extract<39:32>(v4365)
  t530 = extract<31:24>(v4365)
  t531 = extract<23:16>(v4365)
  t532 = extract<15:8>(v4365)
  t533 = extract<63:56>(v4378)
  t534 = extract<55:48>(v4378)
  t535 = extract<47:40>(v4378)
  t536 = extract<39:32>(v4378)
  t537 = extract<31:24>(v4378)
  t538 = extract<23:16>(v4378)
  t539 = extract<15:8>(v4378)
  t540 = extract<63:56>(v4391)
  t541 = extract<55:48>(v4391)
  t542 = extract<47:40>(v4391)
  t543 = extract<39:32>(v4391)
  t544 = extract<31:24>(v4391)
  t545 = extract<23:16>(v4391)
  t546 = extract<15:8>(v4391)
  t547 = (v6705 - v6712)
  t548 = (extract<31:0>(v6733) & extract<31:0>(v6650))
  t549 = extract<63:56>(v6789)
  t550 = extract<55:48>(v6789)
  t551 = extract<47:40>(v6789)
  t552 = extract<39:32>(v6789)
  t553 = extract<31:24>(v6788)
  t554 = extract<23:16>(v6788)
  t555 = extract<15:8>(v6788)
  t556 = extract<63:56>(v6900)
  t557 = extract<55:48>(v6900)
  t558 = extract<47:40>(v6900)
  t559 = extract<39:32>(v6900)
  t560 = extract<31:24>(v6900)
  t561 = extract<23:16>(v6900)
  t562 = extract<15:8>(v6900)
  t563 = extract<63:56>(v7002)
  t564 = extract<55:48>(v7002)
  t565 = extract<47:40>(v7002)
  t566 = extract<39:32>(v7002)
  t567 = extract<31:24>(v7002)
  t568 = extract<23:16>(v7002)
  t569 = extract<15:8>(v7002)
  t570 = extract<63:56>(v7090)
  t571 = extract<55:48>(v7090)
  t572 = extract<47:40>(v7090)
  t573 = extract<39:32>(v7090)
  t574 = extract<31:24>(v7090)
  t575 = extract<23:16>(v7090)
  t576 = extract<15:8>(v7090)
  t577 = extract<63:56>(v7189)
  t578 = extract<55:48>(v7189)
  t579 = extract<47:40>(v7189)
  t580 = extract<39:32>(v7189)
  t581 = extract<31:24>(v7189)
  t582 = extract<23:16>(v7189)
  t583 = extract<15:8>(v7189)
  t584 = extract<63:56>(v7281)
  t585 = extract<55:48>(v7281)
  t586 = extract<47:40>(v7281)
  t587 = extract<39:32>(v7281)
  t588 = extract<31:24>(v7281)
  t589 = extract<23:16>(v7281)
  t590 = extract<15:8>(v7281)
  t591 = extract<63:56>(v7427)
  t592 = extract<55:48>(v7427)
  t593 = extract<47:40>(v7427)
  t594 = extract<39:32>(v7427)
  t595 = extract<31:24>(v7427)
  t596 = extract<23:16>(v7427)
  t597 = extract<15:8>(v7427)
  t598 = extract<63:56>(v7552)
  t599 = extract<55:48>(v7552)
  t600 = extract<47:40>(v7552)
  t601 = extract<39:32>(v7552)
  t602 = extract<31:24>(v7552)
  t603 = extract<23:16>(v7552)
  t604 = extract<15:8>(v7552)
  t605 = extract<63:56>(v7618)
  t606 = extract<55:48>(v7618)
  t607 = extract<47:40>(v7618)
  t608 = extract<39:32>(v7618)
  t609 = extract<31:24>(v7618)
  t610 = extract<23:16>(v7618)
  t611 = extract<15:8>(v7618)
  t612 = extract<63:56>(v7651)
  t613 = extract<55:48>(v7651)
  t614 = extract<47:40>(v7651)
  t615 = extract<39:32>(v7651)
  t616 = extract<31:24>(v7651)
  t617 = extract<23:16>(v7651)
  t618 = extract<15:8>(v7651)
  t619 = extract<63:56>(v7789)
  t620 = extract<55:48>(v7789)
  t621 = extract<47:40>(v7789)
  t622 = extract<39:32>(v7789)
  t623 = extract<31:24>(v7789)
  t624 = extract<23:16>(v7789)
  t625 = extract<15:8>(v7789)
  t626 = extract<63:56>(v7810)
  t627 = extract<55:48>(v7810)
  t628 = extract<47:40>(v7810)
  t629 = extract<39:32>(v7810)
  t630 = extract<31:24>(v7810)
  t631 = extract<23:16>(v7810)
  t632 = extract<15:8>(v7810)
  t633 = extract<63:56>(v8158)
  t634 = extract<55:48>(v8158)
  t635 = extract<47:40>(v8158)
  t636 = extract<39:32>(v8158)
  t637 = extract<31:24>(v8158)
  t638 = extract<23:16>(v8158)
  t639 = extract<15:8>(v8158)
  t640 = extract<63:56>(v8193)
  t641 = extract<55:48>(v8193)
  t642 = extract<47:40>(v8193)
  t643 = extract<39:32>(v8193)
  t644 = extract<31:24>(v8193)
  t645 = extract<23:16>(v8193)
  t646 = extract<15:8>(v8193)
  t647 = extract<63:56>(v8228)
  t648 = extract<55:48>(v8228)
  t649 = extract<47:40>(v8228)
  t650 = extract<39:32>(v8228)
  t651 = extract<31:24>(v8228)
  t652 = extract<23:16>(v8228)
  t653 = extract<15:8>(v8228)
  t654 = extract<63:56>(v8276)
  t655 = extract<55:48>(v8276)
  t656 = extract<47:40>(v8276)
  t657 = extract<39:32>(v8276)
  t658 = extract<31:24>(v8276)
  t659 = extract<23:16>(v8276)
  t660 = extract<15:8>(v8276)
  t661 = extract<63:56>(v8311)
  t662 = extract<55:48>(v8311)
  t663 = extract<47:40>(v8311)
  t664 = extract<39:32>(v8311)
  t665 = extract<31:24>(v8311)
  t666 = extract<23:16>(v8311)
  t667 = extract<15:8>(v8311)
  t668 = extract<63:56>(v8330)
  t669 = extract<55:48>(v8330)
  t670 = extract<47:40>(v8330)
  t671 = extract<39:32>(v8330)
  t672 = extract<31:24>(v8330)
  t673 = extract<23:16>(v8330)
  t674 = extract<15:8>(v8330)
  t675 = extract<63:56>(v8441)
  t676 = extract<55:48>(v8441)
  t677 = extract<47:40>(v8441)
  t678 = extract<39:32>(v8441)
  t679 = extract<31:24>(v8441)
  t680 = extract<23:16>(v8441)
  t681 = extract<15:8>(v8441)
  t682 = extract<7:0>(v8781)
  t683 = (0x2 * extract<7:0>(v8781))
  t684 = (0x3 * extract<7:0>(v8781))
  t685 = (0x4 * extract<7:0>(v8781))
  t686 = (0x5 * extract<7:0>(v8781))
  t687 = (0x6 * extract<7:0>(v8781))
  t688 = (0x7 * extract<7:0>(v8781))
  t689 = (0x8 * extract<7:0>(v8781))
  t690 = (0x9 * extract<7:0>(v8781))
  t691 = (0xa * extract<7:0>(v8781))
  t692 = (0xb * extract<7:0>(v8781))
  t693 = (0xc * extract<7:0>(v8781))
  t694 = (0xd * extract<7:0>(v8781))
  t695 = (0xe * extract<7:0>(v8781))
  t696 = (0xf * extract<7:0>(v8781))
  t697 = (0x10 * extract<7:0>(v8781))
  t698 = (0x11 * extract<7:0>(v8781))
  t699 = (0x12 * extract<7:0>(v8781))
  t700 = (0x13 * extract<7:0>(v8781))
  t701 = (0x14 * extract<7:0>(v8781))
  t702 = (0x15 * extract<7:0>(v8781))
  t703 = (0x16 * extract<7:0>(v8781))
  t704 = (0x17 * extract<7:0>(v8781))
  t705 = (0x18 * extract<7:0>(v8781))
  t706 = (0x19 * extract<7:0>(v8781))
  t707 = (0x1a * extract<7:0>(v8781))
  t708 = (0x1b * extract<7:0>(v8781))
  t709 = (0x1c * extract<7:0>(v8781))
  t710 = (0x1d * extract<7:0>(v8781))
  t711 = (0x1e * extract<7:0>(v8781))
  t712 = (0x1f * extract<7:0>(v8781))
  t713 = (0x20 * extract<7:0>(v8781))
  t714 = (0x21 * extract<7:0>(v8781))
  t715 = (0x22 * extract<7:0>(v8781))
  t716 = (0x23 * extract<7:0>(v8781))
  t717 = (0x24 * extract<7:0>(v8781))
  t718 = (0x25 * extract<7:0>(v8781))
  t719 = (0x26 * extract<7:0>(v8781))
  t720 = (0x27 * extract<7:0>(v8781))
  t721 = (0x28 * extract<7:0>(v8781))
  t722 = (0x29 * extract<7:0>(v8781))
  t723 = (0x2a * extract<7:0>(v8781))
  t724 = (0x2b * extract<7:0>(v8781))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020cba6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141965e4c: mov rbp, rsp
    rbp = v2770;

    // 0x141965e56: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141965e5e: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141965e9c: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141965eaf: sub rax, r8
    rax = t1;

    // 0x141965eb2: sub rax, r9
    rax = t2;

    // 0x141965ebf: add rcx, rax
    rcx = t3;

    // 0x141965ec2: imul rcx, rsi
    rcx = v2887;

    // 0x141965ec6: add r9, r8
    r9 = t4;

    // 0x141965ec9: add r9, rcx
    r9 = t5;

    // 0x141965f06: mov rdi, rdx
    rdi = v2792;

    // 0x141965f09: xor rdi, rax
    rdi = t6;

    // 0x141965f0c: imul rdi, rax
    rdi = t7;

    // 0x141965f10: mov rcx, rdi
    rcx = v2997;

    // 0x141965f13: shr rcx, 0x3c
    rcx = t8;

    // 0x141965f17: mov r8, rdi
    r8 = v2997;

    // 0x141965f1a: shr r8, 0x20
    r8 = t9;

    // 0x141965f1e: shr r8, cl
    r8 = t10;

    // 0x141965f21: xor r8, rdi
    r8 = t11;

    // 0x141965f24: imul r8, rax
    r8 = t12;

    // 0x141965f28: mov r9, r8
    r9 = v3033;

    // 0x141965f35: mov rdi, rdx
    rdi = v2792;

    // 0x141965f38: xor rdi, rax
    rdi = t13;

    // 0x141965f3b: imul rdi, rax
    rdi = t14;

    // 0x141965f3f: mov rcx, rdi
    rcx = v3050;

    // 0x141965f42: shr rcx, 0x3c
    rcx = t15;

    // 0x141965f46: mov r8, rdi
    r8 = v3050;

    // 0x141965f49: shr r8, 0x20
    r8 = t16;

    // 0x141965f4d: shr r8, cl
    r8 = t17;

    // 0x141965f50: xor r8, rdi
    r8 = t18;

    // 0x141965f53: imul r8, rax
    r8 = t19;

    // 0x141965f57: xor r8, r9
    r8 = t20;

    // 0x141965f5a: mov r11, r9
    r11 = v3037;

    // 0x141965f67: mov r10, rdx
    r10 = v2792;

    // 0x141965f71: xor r10, r9
    r10 = t21;

    // 0x141965f74: imul r10, r9
    r10 = t22;

    // 0x141965f78: mov rcx, r10
    rcx = v3121;

    // 0x141965f7b: shr rcx, 0x3c
    rcx = t23;

    // 0x141965f7f: mov rdi, r10
    rdi = v3121;

    // 0x141965f82: shr rdi, 0x20
    rdi = t24;

    // 0x141965f86: shr rdi, cl
    rdi = t25;

    // 0x141965f93: xor rax, r8
    rax = t26;

    // 0x141965f96: mov r14, rax
    r14 = v3152;

    // 0x141965f9d: xor rdi, r10
    rdi = t27;

    // 0x141965fa0: imul rdi, r9
    rdi = t28;

    // 0x141965fa4: xor rdi, r11
    rdi = t29;

    // 0x141965fa7: mov rax, r11
    rax = v3097;

    // 0x141965fbb: mov r10, rdx
    r10 = v2792;

    // 0x141965fbe: xor r10, r8
    r10 = t30;

    // 0x141965fc1: imul r10, r8
    r10 = t31;

    // 0x141965fc5: mov rcx, r10
    rcx = v3214;

    // 0x141965fc8: shr rcx, 0x3c
    rcx = t32;

    // 0x141965fcc: mov r11, r10
    r11 = v3214;

    // 0x141965fcf: shr r11, 0x20
    r11 = t33;

    // 0x141965fd3: shr r11, cl
    r11 = t34;

    // 0x141965fe0: xor r9, rdi
    r9 = t35;

    // 0x141965fe3: xor r11, r10
    r11 = t36;

    // 0x141965fe6: imul r11, r8
    r11 = t37;

    // 0x141965fea: xor r11, rax
    r11 = t38;

    // 0x141965ff7: xor r8, r11
    r8 = t39;

    // 0x141966002: mov rcx, r9
    rcx = v3245;

    // 0x141966005: or rcx, r14
    rcx = t40;

    // 0x14196600a: or rcx, r8
    rcx = t41;

    // 0x14196600d: sete sil
    rsi = t42;

    // 0x141966011: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141966023: mov r11, rdx
    r11 = v3317;

    // 0x141966026: xor r11, r10
    r11 = t43;

    // 0x141966029: imul r11, r10
    r11 = t44;

    // 0x14196602d: mov rcx, r11
    rcx = v3330;

    // 0x141966030: shr rcx, 0x3c
    rcx = t45;

    // 0x141966034: mov rdi, r11
    rdi = v3330;

    // 0x141966037: shr rdi, 0x20
    rdi = t46;

    // 0x14196603b: shr rdi, cl
    rdi = t47;

    // 0x14196603e: xor rdi, r11
    rdi = t48;

    // 0x14196604b: mov r14, rdx
    r14 = v3317;

    // 0x14196604e: xor r14, r11
    r14 = t49;

    // 0x141966051: imul r14, r11
    r14 = t50;

    // 0x141966055: mov rcx, r14
    rcx = v3377;

    // 0x141966058: shr rcx, 0x3c
    rcx = t51;

    // 0x14196605c: mov r15, r14
    r15 = v3377;

    // 0x14196605f: shr r15, 0x20
    r15 = t52;

    // 0x141966063: shr r15, cl
    r15 = t53;

    // 0x141966066: imul rdi, r10
    rdi = t54;

    // 0x14196606a: xor r15, r14
    r15 = t55;

    // 0x14196606d: imul r15, r11
    r15 = t56;

    // 0x141966071: xor rdi, r15
    rdi = t57;

    // 0x14196607e: mov r11, rdx
    r11 = v3317;

    // 0x141966088: xor r11, r10
    r11 = t58;

    // 0x14196608b: imul r11, r10
    r11 = t59;

    // 0x14196608f: mov rcx, r11
    rcx = v3450;

    // 0x141966092: shr rcx, 0x3c
    rcx = t60;

    // 0x141966096: mov r14, r11
    r14 = v3450;

    // 0x141966099: shr r14, 0x20
    r14 = t61;

    // 0x14196609d: shr r14, cl
    r14 = t62;

    // 0x1419660aa: xor rcx, rdi
    rcx = t63;

    // 0x1419660ad: xor r14, r11
    r14 = t64;

    // 0x1419660b0: imul r14, r10
    r14 = t65;

    // 0x1419660b4: xor r14, r15
    r14 = t66;

    // 0x1419660b7: mov rax, r15
    rax = v3417;

    // 0x1419660cb: xor rdi, r14
    rdi = t67;

    // 0x1419660ce: and esi, dword ptr [rbp - 0x38]
    rsi = t68;

    // 0x1419660d8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2943;

    // 0x1419660df: or rdi, rcx
    rdi = t69;

    // 0x1419660e2: sete dil
    rdi = t70;

    // 0x1419660f0: xor rdx, r11
    rdx = t71;

    // 0x1419660f3: imul rdx, r11
    rdx = t72;

    // 0x1419660f7: mov rcx, rdx
    rcx = v3576;

    // 0x1419660fa: shr rcx, 0x3c
    rcx = t73;

    // 0x1419660fe: mov r15, rdx
    r15 = v3576;

    // 0x141966101: shr r15, 0x20
    r15 = t74;

    // 0x141966105: shr r15, cl
    r15 = t75;

    // 0x141966108: xor r15, rdx
    r15 = t76;

    // 0x14196610b: imul r15, r11
    r15 = t77;

    // 0x14196610f: and dil, sil
    rdi = t78;

    // 0x141966112: xor r15, rax
    r15 = t79;

    // 0x141966124: sete dl
    rdx = t80;

    // 0x141966127: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141966136: mov r15, rax
    r15 = v3649;

    // 0x141966139: xor r15, r14
    r15 = t81;

    // 0x14196613c: imul r15, r14
    r15 = t82;

    // 0x141966140: mov rcx, r15
    rcx = v3662;

    // 0x141966143: shr rcx, 0x3c
    rcx = t83;

    // 0x141966147: mov r11, r15
    r11 = v3662;

    // 0x14196614a: shr r11, 0x20
    r11 = t84;

    // 0x14196614e: shr r11, cl
    r11 = t85;

    // 0x141966151: movzx ecx, dil
    rcx = t86;

    // 0x141966155: and edx, ecx
    rdx = t87;

    // 0x141966157: xor r11, r15
    r11 = t88;

    // 0x14196615a: imul r11, r14
    r11 = t89;

    // 0x141966168: mov r14, rax
    r14 = v3649;

    // 0x14196616b: mov rsi, rax
    rsi = v3649;

    // 0x14196616e: xor r14, rdi
    r14 = t90;

    // 0x141966171: imul r14, rdi
    r14 = t91;

    // 0x141966175: mov rcx, r14
    rcx = v3727;

    // 0x141966178: shr rcx, 0x3c
    rcx = t92;

    // 0x14196617c: mov rax, r14
    rax = v3727;

    // 0x14196617f: shr rax, 0x20
    rax = t93;

    // 0x141966183: shr rax, cl
    rax = t94;

    // 0x141966186: xor rax, r14
    rax = t95;

    // 0x141966189: imul rax, rdi
    rax = t96;

    // 0x14196618d: xor r11, rax
    r11 = t97;

    // 0x14196619a: xor rdi, r11
    rdi = t98;

    // 0x1419661a7: mov r15, rsi
    r15 = v3718;

    // 0x1419661b1: xor r15, r14
    r15 = t99;

    // 0x1419661b4: imul r15, r14
    r15 = t100;

    // 0x1419661b8: mov rcx, r15
    rcx = v3805;

    // 0x1419661bb: shr rcx, 0x3c
    rcx = t101;

    // 0x1419661bf: mov r11, r15
    r11 = v3805;

    // 0x1419661c2: shr r11, 0x20
    r11 = t102;

    // 0x1419661c6: shr r11, cl
    r11 = t103;

    // 0x1419661c9: xor r11, r15
    r11 = t104;

    // 0x1419661cc: imul r11, r14
    r11 = t105;

    // 0x1419661d0: xor r11, rax
    r11 = t106;

    // 0x1419661e4: mov r15, rsi
    r15 = v3718;

    // 0x1419661e7: xor r15, r14
    r15 = t107;

    // 0x1419661ea: imul r15, r14
    r15 = t108;

    // 0x1419661ee: mov rcx, r15
    rcx = v3874;

    // 0x1419661f1: shr rcx, 0x3c
    rcx = t109;

    // 0x1419661f5: mov rsi, r12
    rsi = v2673;

    // 0x1419661f8: mov r12, r15
    r12 = v3874;

    // 0x1419661fb: shr r12, 0x20
    r12 = t110;

    // 0x1419661ff: shr r12, cl
    r12 = t111;

    // 0x14196620c: xor rcx, r11
    rcx = t112;

    // 0x14196620f: or rcx, rdi
    rcx = t113;

    // 0x141966212: xor r12, r15
    r12 = t114;

    // 0x141966215: imul r12, r14
    r12 = t115;

    // 0x141966219: xor r12, rax
    r12 = t116;

    // 0x141966226: xor rdi, r12
    rdi = t117;

    // 0x141966229: mov rax, qword ptr [rbp - 0x30]
    rax = v2973;

    // 0x14196623d: or rdi, rcx
    rdi = t118;

    // 0x141966240: sete r14b
    r14 = t119;

    // 0x141966244: or r8, r9
    r8 = t120;

    // 0x141966259: or r14, rax
    r14 = v4011;

    // 0x141966267: or r8, qword ptr [rbp - 0x28]
    r8 = t121;

    // 0x14196626b: setne al
    rax = t122;

    // 0x14196626e: or al, bl
    rax = t122;

    // 0x141966270: and al, cl
    rax = t123;

    // 0x14196627a: mov rcx, r8
    rcx = v4072;

    // 0x14196627d: or rcx, rbx
    rcx = v4085;

    // 0x141966280: or rcx, rdi
    rcx = v4087;

    // 0x141966283: mov r9, rcx
    r9 = v4094;

    // 0x141966286: mov rcx, r14
    rcx = v4024;

    // 0x141966290: or rcx, r8
    rcx = v4072;

    // 0x141966293: movzx eax, al
    rax = t124;

    // 0x1419662a4: or rax, rdx
    rax = t125;

    // 0x1419662a7: or rax, rcx
    rax = t126;

    // 0x1419662b4: imul rcx, rax
    rcx = t127;

    // 0x1419662c2: add rax, rcx
    rax = t128;

    // 0x1419662c5: mov rdi, rax
    rdi = v4171;

    // 0x1419662c8: or r9, qword ptr [rbp - 0x40]
    r9 = t129;

    // 0x1419662d3: mov rax, r14
    rax = v4024;

    // 0x1419662d6: or rax, r9
    rax = v4181;

    // 0x1419662d9: or rax, rdx
    rax = t130;

    // 0x1419662e6: imul rcx, rax
    rcx = t131;

    // 0x141966303: add rax, rcx
    rax = t132;

    // 0x14196630d: imul rax, qword ptr [rsi + 0x170]
    rax = t133;

    // 0x14196631c: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x141966326: mov rax, qword ptr [rsi + 0x30]
    rax = v2050;

    // 0x14196633c: mov rax, qword ptr [rsi + 0x50]
    rax = v2054;

    // 0x141966347: mov rax, qword ptr [rsi + 0x88]
    rax = v2058;

    // 0x141966355: mov rdx, qword ptr [rsi + 0xa8]
    rdx = v2315;

    // 0x141966363: mov rax, qword ptr [rsi + 0xc0]
    rax = v2390;

    // 0x141966371: mov rdi, qword ptr [rsi + 0xf0]
    rdi = v2406;

    // 0x141966378: mov rax, qword ptr [rsi + 0x100]
    rax = v2055;

    // 0x141966383: mov rax, qword ptr [rsi + 0x120]
    rax = v2057;

    // 0x141966391: mov rax, qword ptr [rsi + 0x150]
    rax = v2403;

    // 0x1419663a9: mov rcx, qword ptr [rbp - 8]
    rcx = v2907;

    // 0x1419663cc: mov rcx, rdx
    rcx = v4438;

    // 0x1419663df: or rbx, qword ptr [rbp - 0x10]
    rbx = v2943;

    // 0x1419663e3: imul rsi, rbx
    rsi = v4452;

    // 0x141966410: mov rax, rdi
    rax = v4363;

    // 0x141966422: or rax, rcx
    rax = v4498;

    // 0x141966429: mov rcx, rdx
    rcx = v4438;

    // 0x14196642f: imul rcx, rbx
    rcx = v4557;

    // 0x141966445: mov r10, rsi
    r10 = v4584;

    // 0x141966462: mov r15, rdx
    r15 = v4580;

    // 0x1419664cd: mov rdi, qword ptr [rbp - 8]
    rdi = v4584;

    // 0x141966538: mov rax, qword ptr [rbp - 0x18]
    rax = v4580;

    // 0x141966547: mov rax, qword ptr [rbp - 8]
    rax = v4584;

    // 0x1419665c2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4337;

    // 0x1419665c9: mov rcx, rdx
    rcx = v5273;

    // 0x1419665e3: imul rax, qword ptr [rbp - 0x10]
    rax = v5297;

    // 0x141966608: mov rdi, r11
    rdi = v5324;

    // 0x14196661c: mov r13, r11
    r13 = v5324;

    // 0x14196663f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4363;

    // 0x141966646: mov r15, rdx
    r15 = v5422;

    // 0x14196664c: mov r10, rdx
    r10 = v5422;

    // 0x14196665d: mov rdi, r14
    rdi = v5449;

    // 0x14196666b: mov rbx, rcx
    rbx = v5462;

    // 0x141966679: add rbx, r8
    rbx = v5475;

    // 0x14196667c: mov rsi, rbx
    rsi = v5479;

    // 0x14196667f: add rbx, rdi
    rbx = v5455;

    // 0x14196668f: add rax, rax
    rax = v5499;

    // 0x14196669c: add r9, rbx
    r9 = v5514;

    // 0x14196669f: mov rdi, r9
    rdi = v5516;

    // 0x1419666a2: sub r9, rax
    r9 = v5516;

    // 0x1419666c9: mov rax, qword ptr [rbp - 8]
    rax = v5401;

    // 0x1419666d1: mov r15, qword ptr [rbp - 0x30]
    r15 = v2973;

    // 0x1419666ed: mov rax, rbx
    rax = v5489;

    // 0x141966700: mov rdx, r10
    rdx = v5631;

    // 0x141966758: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2794;

    // 0x141966772: mov rsi, r15
    rsi = v5605;

    // 0x141966779: add r9, rdx
    r9 = v5789;

    // 0x141966790: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5332;

    // 0x141966835: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4565;

    // 0x141966839: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4537;

    // 0x1419668b4: mov r12, rdi
    r12 = v5888;

    // 0x1419668cc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3317;

    // 0x1419668d3: mov rdi, rdx
    rdi = v6381;

    // 0x1419668d6: xor rdi, rax
    rdi = t134;

    // 0x1419668d9: imul rdi, rax
    rdi = t135;

    // 0x1419668dd: mov rcx, rdi
    rcx = v6392;

    // 0x1419668e0: shr rcx, 0x3c
    rcx = t136;

    // 0x1419668e4: mov rsi, rdi
    rsi = v6392;

    // 0x1419668e7: shr rsi, 0x20
    rsi = t137;

    // 0x1419668eb: shr rsi, cl
    rsi = t138;

    // 0x1419668f8: mov rbx, rdx
    rbx = v6381;

    // 0x1419668fb: mov r11, rdx
    r11 = v6381;

    // 0x1419668fe: xor rbx, r10
    rbx = t139;

    // 0x141966901: imul rbx, r10
    rbx = t140;

    // 0x141966905: mov rcx, rbx
    rcx = v6434;

    // 0x141966908: shr rcx, 0x3c
    rcx = t141;

    // 0x14196690c: mov rdx, rbx
    rdx = v6434;

    // 0x14196690f: shr rdx, 0x20
    rdx = t142;

    // 0x141966913: shr rdx, cl
    rdx = t143;

    // 0x141966916: xor rsi, rdi
    rsi = t144;

    // 0x141966919: imul rsi, rax
    rsi = t145;

    // 0x14196691d: xor rdx, rbx
    rdx = t146;

    // 0x141966920: imul rdx, r10
    rdx = t147;

    // 0x141966924: xor rsi, rdx
    rsi = t148;

    // 0x141966931: add rax, rsi
    rax = t149;

    // 0x14196693e: mov rdi, r11
    rdi = v6425;

    // 0x141966941: xor rdi, rsi
    rdi = t150;

    // 0x141966944: imul rdi, rsi
    rdi = t151;

    // 0x141966948: mov rcx, rdi
    rcx = v6513;

    // 0x14196694b: shr rcx, 0x3c
    rcx = t152;

    // 0x14196694f: mov r10, rdi
    r10 = v6513;

    // 0x141966952: shr r10, 0x20
    r10 = t153;

    // 0x141966956: shr r10, cl
    r10 = t154;

    // 0x141966959: xor r10, rdi
    r10 = t155;

    // 0x14196695c: imul r10, rsi
    r10 = t156;

    // 0x141966960: xor r10, rdx
    r10 = t157;

    // 0x14196696d: xor rsi, r10
    rsi = t158;

    // 0x14196697a: mov r10, r11
    r10 = v6425;

    // 0x14196697d: xor r10, rdi
    r10 = t159;

    // 0x141966980: imul r10, rdi
    r10 = t160;

    // 0x141966984: mov rcx, r10
    rcx = v6580;

    // 0x141966987: shr rcx, 0x3c
    rcx = t161;

    // 0x14196698b: mov rbx, r10
    rbx = v6580;

    // 0x14196698e: shr rbx, 0x20
    rbx = t162;

    // 0x141966992: shr rbx, cl
    rbx = t163;

    // 0x141966995: xor rbx, r10
    rbx = t164;

    // 0x141966998: imul rbx, rdi
    rbx = t165;

    // 0x14196699c: xor rbx, rdx
    rbx = t166;

    // 0x1419669a9: xor rcx, rbx
    rcx = t167;

    // 0x1419669af: or rcx, rsi
    rcx = t168;

    // 0x1419669b2: sete r10b
    r10 = t169;

    // 0x1419669c0: mov rdi, r11
    rdi = v6425;

    // 0x1419669c3: mov r13, r11
    r13 = v6425;

    // 0x1419669c6: xor rdi, rsi
    rdi = t170;

    // 0x1419669c9: imul rdi, rsi
    rdi = t171;

    // 0x1419669cd: mov rcx, rdi
    rcx = v6665;

    // 0x1419669d0: shr rcx, 0x3c
    rcx = t172;

    // 0x1419669d4: mov rbx, rdi
    rbx = v6665;

    // 0x1419669d7: shr rbx, 0x20
    rbx = t173;

    // 0x1419669db: shr rbx, cl
    rbx = t174;

    // 0x1419669de: xor rbx, rdi
    rbx = t175;

    // 0x1419669e1: imul rbx, rsi
    rbx = t176;

    // 0x1419669e5: xor rbx, rdx
    rbx = t177;

    // 0x1419669f8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5305;

    // 0x141966a00: sete r11b
    r11 = t178;

    // 0x141966a0e: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2792;

    // 0x141966a15: xor rbx, rdi
    rbx = t179;

    // 0x141966a18: imul rbx, rdi
    rbx = t180;

    // 0x141966a1c: mov rcx, rbx
    rcx = v6746;

    // 0x141966a1f: shr rcx, 0x3c
    rcx = t181;

    // 0x141966a23: mov rdx, rbx
    rdx = v6746;

    // 0x141966a26: shr rdx, 0x20
    rdx = t182;

    // 0x141966a2a: shr rdx, cl
    rdx = t183;

    // 0x141966a2d: mov rcx, qword ptr [rbp - 8]
    rcx = v5607;

    // 0x141966a35: and r11d, r10d
    r11 = t184;

    // 0x141966a3c: xor rdx, rbx
    rdx = t185;

    // 0x141966a3f: imul rdx, rdi
    rdx = t186;

    // 0x141966a43: xor rdx, qword ptr [rbp - 0x98]
    rdx = t187;

    // 0x141966a4a: imul rax, r11
    rax = t188;

    // 0x141966a4e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2841;

    // 0x141966a5f: sub r9, rax
    r9 = t189;

    // 0x141966a62: imul r9, rcx
    r9 = v6840;

    // 0x141966a66: add r9, rax
    r9 = t190;

    // 0x141966a73: mov rdi, rcx
    rdi = v6831;

    // 0x141966a7a: imul rax, rcx
    rax = v6860;

    // 0x141966a92: add rcx, rdx
    rcx = t191;

    // 0x141966a99: sub rdx, r9
    rdx = t192;

    // 0x141966aa6: add r12, rdx
    r12 = t193;

    // 0x141966ab3: mov rdx, r13
    rdx = v6656;

    // 0x141966ab6: xor rdx, rax
    rdx = t194;

    // 0x141966ab9: imul rdx, rax
    rdx = t195;

    // 0x141966abd: mov rcx, rdx
    rcx = v6948;

    // 0x141966ac0: shr rcx, 0x3c
    rcx = t196;

    // 0x141966ac4: mov rsi, rdx
    rsi = v6948;

    // 0x141966ac7: shr rsi, 0x20
    rsi = t197;

    // 0x141966acb: shr rsi, cl
    rsi = t198;

    // 0x141966ace: mov r10, qword ptr [rbp - 0x40]
    r10 = v3529;

    // 0x141966ad2: imul r12, r10
    r12 = t199;

    // 0x141966ad6: add r12, r9
    r12 = t200;

    // 0x141966ad9: xor rsi, rdx
    rsi = t201;

    // 0x141966adc: imul rsi, rax
    rsi = t202;

    // 0x141966ae0: xor rsi, qword ptr [rbp - 0xa0]
    rsi = t203;

    // 0x141966af8: sub r9, r12
    r9 = t204;

    // 0x141966afb: imul r9, qword ptr [rbp - 0x28]
    r9 = v7022;

    // 0x141966b00: mov rax, rsi
    rax = v7002;

    // 0x141966b03: sub rax, r12
    rax = t205;

    // 0x141966b06: sub rax, r9
    rax = t206;

    // 0x141966b13: add rdx, rax
    rdx = t207;

    // 0x141966b16: imul rdx, qword ptr [rbp - 0xc8]
    rdx = t208;

    // 0x141966b1e: lea rax, [r9 + rdx]
    rax = t209;

    // 0x141966b22: add rax, r12
    rax = t210;

    // 0x141966b2f: sub rsi, rax
    rsi = t211;

    // 0x141966b37: or r10, rdi
    r10 = t212;

    // 0x141966b3e: mov rdi, r10
    rdi = v7090;

    // 0x141966b41: mov r11, qword ptr [rbp - 0x88]
    r11 = v3718;

    // 0x141966b48: imul rdi, r11
    rdi = t213;

    // 0x141966b56: imul r10, rdi
    r10 = t214;

    // 0x141966b5a: add r10, r11
    r10 = t215;

    // 0x141966b5d: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4365;

    // 0x141966b61: sub rbx, r11
    rbx = t216;

    // 0x141966b6e: xor r11, r13
    r11 = t217;

    // 0x141966b71: imul r11, r13
    r11 = t218;

    // 0x141966b75: mov rcx, r11
    rcx = v7149;

    // 0x141966b78: shr rcx, 0x3c
    rcx = t219;

    // 0x141966b7c: mov r14, r11
    r14 = v7149;

    // 0x141966b7f: shr r14, 0x20
    r14 = t220;

    // 0x141966b83: shr r14, cl
    r14 = t221;

    // 0x141966b86: xor r14, r11
    r14 = t222;

    // 0x141966b89: imul r14, r13
    r14 = t223;

    // 0x141966b8d: xor r14, qword ptr [rbp - 0x90]
    r14 = t224;

    // 0x141966b9b: mov rcx, r14
    rcx = v7189;

    // 0x141966b9e: sub rcx, r12
    rcx = t225;

    // 0x141966ba1: sub rcx, r9
    rcx = t226;

    // 0x141966ba4: sub rcx, rdx
    rcx = t227;

    // 0x141966ba7: sub rcx, rsi
    rcx = v7225;

    // 0x141966bb4: add rdx, rcx
    rdx = t228;

    // 0x141966bb7: add rax, qword ptr [rbp - 0xd0]
    rax = t229;

    // 0x141966bbe: add rax, rsi
    rax = v7251;

    // 0x141966bcb: add r9, rax
    r9 = t230;

    // 0x141966bd6: add r9, rdx
    r9 = v7269;

    // 0x141966be1: mov rax, qword ptr [rbp - 0x20]
    rax = v5906;

    // 0x141966bf0: mov rax, qword ptr [rbp - 0x70]
    rax = v5971;

    // 0x141966bff: mov rax, qword ptr [rbp - 0x68]
    rax = v6038;

    // 0x141966c0f: mov rax, qword ptr [rbp - 0x60]
    rax = v6170;

    // 0x141966c17: mov rax, qword ptr [rbp - 0x58]
    rax = v6235;

    // 0x141966c23: mov rax, qword ptr [rbp - 0x50]
    rax = v6364;

    // 0x141966c39: imul rsi, rdi
    rsi = t231;

    // 0x141966c3d: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3696;

    // 0x141966c44: mov rdi, r14
    rdi = v7380;

    // 0x141966c47: mov r13, qword ptr [rbp - 0x28]
    r13 = v4072;

    // 0x141966c4b: or rdi, r13
    rdi = t232;

    // 0x141966c4e: add rbx, rsi
    rbx = t233;

    // 0x141966c51: imul rbx, rdi
    rbx = t234;

    // 0x141966c55: add r10, rbx
    r10 = t235;

    // 0x141966c58: sub rsi, rbx
    rsi = t236;

    // 0x141966c5b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4024;

    // 0x141966c66: add rsi, r10
    rsi = v7405;

    // 0x141966c69: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3887;

    // 0x141966c85: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4285;

    // 0x141966c8c: imul r10, rdx
    r10 = t237;

    // 0x141966c90: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4125;

    // 0x141966c97: or rsi, r13
    rsi = t238;

    // 0x141966c9a: imul rsi, rdx
    rsi = t239;

    // 0x141966ca8: mov rax, rsi
    rax = v7478;

    // 0x141966cab: imul rax, r13
    rax = t240;

    // 0x141966caf: add rax, r10
    rax = t241;

    // 0x141966cb2: imul rsi, rdi
    rsi = t242;

    // 0x141966cc0: imul rdi, rdx
    rdi = t243;

    // 0x141966cc4: imul rdx, r13
    rdx = t244;

    // 0x141966cc8: add rdi, rsi
    rdi = t245;

    // 0x141966ccb: add rdx, rsi
    rdx = t246;

    // 0x141966cce: imul rdi, r14
    rdi = t247;

    // 0x141966cd2: add rax, rdi
    rax = t248;

    // 0x141966cd5: sub rdx, rdi
    rdx = t249;

    // 0x141966cdc: add rdx, rax
    rdx = v7532;

    // 0x141966ce3: mov rax, qword ptr [rbp - 0x110]
    rax = v4298;

    // 0x141966cf1: add r11, rax
    r11 = v7571;

    // 0x141966cf8: mov rax, qword ptr [rbp - 0x118]
    rax = v4311;

    // 0x141966cff: sub r8, rax
    r8 = t250;

    // 0x141966d06: add r8, rax
    r8 = v7604;

    // 0x141966d0d: mov rax, qword ptr [rbp - 0x120]
    rax = v4324;

    // 0x141966d14: sub r15, rax
    r15 = t251;

    // 0x141966d1b: add r15, rax
    r15 = v7637;

    // 0x141966d25: mov rax, qword ptr [rbp - 0xb0]
    rax = v4337;

    // 0x141966d3e: mov r13, rbx
    r13 = v7421;

    // 0x141966d41: add rdx, rax
    rdx = v7670;

    // 0x141966d59: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2792;

    // 0x141966d60: imul r8, r11
    r8 = t252;

    // 0x141966d64: mov rax, qword ptr [rbp - 0x128]
    rax = v4181;

    // 0x141966d6b: imul rax, r11
    rax = t253;

    // 0x141966d79: mov rsi, rax
    rsi = v7715;

    // 0x141966d7c: imul rsi, r10
    rsi = t254;

    // 0x141966d80: add rsi, r8
    rsi = t255;

    // 0x141966d83: imul rax, rdi
    rax = t256;

    // 0x141966d91: imul rdi, r11
    rdi = t257;

    // 0x141966d95: imul r11, r10
    r11 = t258;

    // 0x141966d99: add rdi, rax
    rdi = t259;

    // 0x141966d9c: add r11, rax
    r11 = t260;

    // 0x141966d9f: imul rdi, r14
    rdi = t261;

    // 0x141966da3: add rsi, rdi
    rsi = t262;

    // 0x141966da6: sub r11, rdi
    r11 = t263;

    // 0x141966dad: add r11, rsi
    r11 = v7769;

    // 0x141966db7: mov rax, qword ptr [rbp - 8]
    rax = v6900;

    // 0x141966dbb: imul rax, qword ptr [rbp - 0x40]
    rax = t264;

    // 0x141966dc4: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v6875;

    // 0x141966dcb: sub rdx, rax
    rdx = t265;

    // 0x141966dce: mov r9, qword ptr [rbp - 0x78]
    r9 = v7361;

    // 0x141966dd2: add r9, rdx
    r9 = v7827;

    // 0x141966dd5: mov rax, qword ptr [rbp - 0x130]
    rax = v4408;

    // 0x141966ddc: mov rdi, rax
    rdi = v7845;

    // 0x141966e08: mov r11, r10
    r11 = v7895;

    // 0x141966e41: and r10, r8
    r10 = v7968;

    // 0x141966e64: mov rsi, r10
    rsi = v7993;

    // 0x141966e67: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6789;

    // 0x141966e6b: imul rsi, rbx
    rsi = t266;

    // 0x141966e7d: imul r8, rsi
    r8 = t267;

    // 0x141966e81: add r8, r11
    r8 = t268;

    // 0x141966e88: imul rsi, rdi
    rsi = t269;

    // 0x141966e8c: add rsi, r10
    rsi = t270;

    // 0x141966e8f: mov rax, qword ptr [rbp - 0xc0]
    rax = v4363;

    // 0x141966e96: lea rdi, [rsi + rax]
    rdi = v8040;

    // 0x141966e9a: imul rdi, qword ptr [rbp - 0x80]
    rdi = t271;

    // 0x141966e9f: add r8, rdi
    r8 = t272;

    // 0x141966ea2: sub rsi, rdi
    rsi = t273;

    // 0x141966ebd: mov rax, qword ptr [rbp - 0x18]
    rax = v5789;

    // 0x141966ec5: lea r11, [rsi + rax]
    r11 = t274;

    // 0x141966ec9: add r10, rsi
    r10 = t275;

    // 0x141966ecc: add rdi, rsi
    rdi = v8064;

    // 0x141966ecf: mov r15, qword ptr [rbp - 0x28]
    r15 = v4072;

    // 0x141966ed3: imul r11, r15
    r11 = v8086;

    // 0x141966ed7: add r8, r11
    r8 = t276;

    // 0x141966eda: sub r10, r11
    r10 = t277;

    // 0x141966edd: sub rdi, r11
    rdi = t278;

    // 0x141966ee0: imul r10, r14
    r10 = t279;

    // 0x141966ee4: add r8, r10
    r8 = t280;

    // 0x141966ee7: sub rdi, r10
    rdi = t281;

    // 0x141966eee: add rdi, r8
    rdi = v8138;

    // 0x141966ef1: mov r8, rcx
    r8 = v7435;

    // 0x141966efb: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2854;

    // 0x141966f02: sub r12, rsi
    r12 = t282;

    // 0x141966f09: add r12, rsi
    r12 = v8179;

    // 0x141966f13: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4378;

    // 0x141966f1a: mov rax, qword ptr [rbp - 0x88]
    rax = v7319;

    // 0x141966f21: sub rax, rsi
    rax = t283;

    // 0x141966f28: add rax, rsi
    rax = v8212;

    // 0x141966f32: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4221;

    // 0x141966f40: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4391;

    // 0x141966f47: mov rax, qword ptr [rbp - 0x90]
    rax = v7304;

    // 0x141966f4e: sub rax, rsi
    rax = t284;

    // 0x141966f55: add rax, rsi
    rax = v8260;

    // 0x141966f5f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3317;

    // 0x141966f66: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7334;

    // 0x141966f6a: sub rcx, rax
    rcx = t285;

    // 0x141966f71: add rcx, rax
    rcx = v8295;

    // 0x141966f7b: mov rax, qword ptr [rbp - 0x150]
    rax = v4257;

    // 0x141966f89: mov r12, r8
    r12 = v8166;

    // 0x141966f96: add rax, qword ptr [rbp - 0xa0]
    rax = t286;

    // 0x141966f9d: add rax, rdx
    rax = t287;

    // 0x141966fa0: imul rax, r14
    rax = t288;

    // 0x141966fa4: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4272;

    // 0x141966fab: sub r9, rax
    r9 = t289;

    // 0x141966fae: sub r9, rsi
    r9 = t290;

    // 0x141966fbb: add rcx, r9
    rcx = t291;

    // 0x141966fc8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6831;

    // 0x141966fcc: imul rdx, rdi
    rdx = v8395;

    // 0x141966fd3: add rdx, qword ptr [rbp - 8]
    rdx = t292;

    // 0x141966fd7: add rdx, rax
    rdx = t293;

    // 0x141966fe4: add rax, rdx
    rax = t294;

    // 0x141966feb: add rax, rcx
    rax = v8429;

    // 0x141967024: add rax, qword ptr [rbp - 0x98]
    rax = t295;

    // 0x141967033: mov r11, qword ptr [rbp - 0x158]
    r11 = v4350;

    // 0x14196704a: add rcx, rax
    rcx = v8516;

    // 0x14196705e: imul rax, rbx
    rax = t296;

    // 0x14196706c: imul rdx, rbx
    rdx = t297;

    // 0x14196707a: add rcx, rdx
    rcx = t298;

    // 0x14196707d: imul rcx, rdi
    rcx = v8557;

    // 0x141967081: sub rdx, rcx
    rdx = t299;

    // 0x14196708e: add rsi, rdx
    rsi = t300;

    // 0x141967091: imul rsi, qword ptr [rbp - 0x40]
    rsi = t301;

    // 0x141967096: sub rdx, rsi
    rdx = t302;

    // 0x1419670a3: add rdi, rdx
    rdi = t303;

    // 0x1419670a6: imul rdi, r15
    rdi = v8601;

    // 0x1419670aa: sub rdx, rdi
    rdx = t304;

    // 0x1419670b7: add r8, rdx
    r8 = t305;

    // 0x1419670ba: imul r8, r14
    r8 = t306;

    // 0x1419670be: sub rdx, r8
    rdx = t307;

    // 0x1419670cb: add r9, rdx
    r9 = t308;

    // 0x1419670d2: add rax, r11
    rax = t309;

    // 0x1419670d5: add rax, rcx
    rax = t310;

    // 0x1419670d8: add rax, rsi
    rax = t311;

    // 0x1419670db: add rax, rdi
    rax = t312;

    // 0x1419670de: add rax, r8
    rax = t313;

    // 0x1419670e1: add rax, r9
    rax = v8689;

    // 0x1419670ee: add rcx, rax
    rcx = t314;

    // 0x1419670f1: add rcx, qword ptr [rbp - 0x30]
    rcx = t315;

    // 0x1419670fc: pop rbp
    rbp = v2057;

    // 0x14046950a: mov rsp, r12
    rsp = v8343;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7427;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7552;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7585;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7618;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7651;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7789;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8158;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8193;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8228;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8247;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8276;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8311;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8330;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046951a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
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
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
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
    *(uint8_t*)0x7fff001fee97 = t330;
    *(uint8_t*)0x7fff001fee96 = t331;
    *(uint8_t*)0x7fff001fee95 = t332;
    *(uint8_t*)0x7fff001fee94 = t333;
    *(uint8_t*)0x7fff001fee93 = t334;
    *(uint8_t*)0x7fff001fee92 = t335;
    *(uint8_t*)0x7fff001fee91 = t336;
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
    *(uint8_t*)0x7fff001feecf = t337;
    *(uint8_t*)0x7fff001feece = t338;
    *(uint8_t*)0x7fff001feecd = t339;
    *(uint8_t*)0x7fff001feecc = t340;
    *(uint8_t*)0x7fff001feecb = t341;
    *(uint8_t*)0x7fff001feeca = t342;
    *(uint8_t*)0x7fff001feec9 = t343;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t344;
    *(uint8_t*)0x7fff001fee26 = t345;
    *(uint8_t*)0x7fff001fee25 = t346;
    *(uint8_t*)0x7fff001fee24 = t347;
    *(uint8_t*)0x7fff001fee23 = t348;
    *(uint8_t*)0x7fff001fee22 = t349;
    *(uint8_t*)0x7fff001fee21 = t350;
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
    *(uint8_t*)0x7fff001fef2f = t351;
    *(uint8_t*)0x7fff001fef2e = t352;
    *(uint8_t*)0x7fff001fef2d = t353;
    *(uint8_t*)0x7fff001fef2c = t354;
    *(uint8_t*)0x7fff001fef2b = t355;
    *(uint8_t*)0x7fff001fef2a = t356;
    *(uint8_t*)0x7fff001fef29 = t357;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t358;
    *(uint8_t*)0x7fff001fef3e = t359;
    *(uint8_t*)0x7fff001fef3d = t360;
    *(uint8_t*)0x7fff001fef3c = t361;
    *(uint8_t*)0x7fff001fef3b = t362;
    *(uint8_t*)0x7fff001fef3a = t363;
    *(uint8_t*)0x7fff001fef39 = t364;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t365;
    *(uint8_t*)0x7fff001fef46 = t366;
    *(uint8_t*)0x7fff001fef45 = t367;
    *(uint8_t*)0x7fff001fef44 = t368;
    *(uint8_t*)0x7fff001fef43 = t369;
    *(uint8_t*)0x7fff001fef42 = t370;
    *(uint8_t*)0x7fff001fef41 = t371;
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
    *(uint8_t*)0x7fff001fef67 = t372;
    *(uint8_t*)0x7fff001fef66 = t373;
    *(uint8_t*)0x7fff001fef65 = t374;
    *(uint8_t*)0x7fff001fef64 = t375;
    *(uint8_t*)0x7fff001fef63 = t376;
    *(uint8_t*)0x7fff001fef62 = t377;
    *(uint8_t*)0x7fff001fef61 = t378;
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
    *(uint8_t*)0x7fff001fef97 = t379;
    *(uint8_t*)0x7fff001fef96 = t380;
    *(uint8_t*)0x7fff001fef95 = t381;
    *(uint8_t*)0x7fff001fef94 = t382;
    *(uint8_t*)0x7fff001fef93 = t383;
    *(uint8_t*)0x7fff001fef92 = t384;
    *(uint8_t*)0x7fff001fef91 = t385;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t386;
    *(uint8_t*)0x7fff001fef9e = t387;
    *(uint8_t*)0x7fff001fef9d = t388;
    *(uint8_t*)0x7fff001fef9c = t389;
    *(uint8_t*)0x7fff001fef9b = t390;
    *(uint8_t*)0x7fff001fef9a = t391;
    *(uint8_t*)0x7fff001fef99 = t392;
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
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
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

    // 0x1403e141a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020cbb7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020cbc8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141965e4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141965e7f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x65ffe5b48cb35f0d;

    // 0x141965e91: cmp r13, rax
    *(bytes<0>*)<sym> = 0x65ffe5b48cb35f0e;

    // 0x141965e98: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2841;

    // 0x141965ea4: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t400;
    *(uint8_t*)0x7fff001fecd6 = t401;
    *(uint8_t*)0x7fff001fecd5 = t402;
    *(uint8_t*)0x7fff001fecd4 = t403;
    *(uint8_t*)0x7fff001fecd3 = t404;
    *(uint8_t*)0x7fff001fecd2 = t405;
    *(uint8_t*)0x7fff001fecd1 = t406;
    *(uint64_t*)0x7fff001fecd0 = v2854;

    // 0x141965ecc: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t407;
    *(uint8_t*)0x7fff001fee2e = t408;
    *(uint8_t*)0x7fff001fee2d = t409;
    *(uint8_t*)0x7fff001fee2c = t410;
    *(uint8_t*)0x7fff001fee2b = t411;
    *(uint8_t*)0x7fff001fee2a = t412;
    *(uint8_t*)0x7fff001fee29 = t413;
    *(uint64_t*)0x7fff001fee28 = v2907;

    // 0x141965edc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2d4f928756b90c8a;

    // 0x141965ee2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2943;

    // 0x141965ef2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf61a4a06df1d843a;

    // 0x141965ef8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2973;

    // 0x141965f6a: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t414;
    *(uint8_t*)0x7fff001fed56 = t415;
    *(uint8_t*)0x7fff001fed55 = t416;
    *(uint8_t*)0x7fff001fed54 = t417;
    *(uint8_t*)0x7fff001fed53 = t418;
    *(uint8_t*)0x7fff001fed52 = t419;
    *(uint8_t*)0x7fff001fed51 = t420;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x141965f99: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t421;
    *(uint8_t*)0x7fff001fee0e = t422;
    *(uint8_t*)0x7fff001fee0d = t423;
    *(uint8_t*)0x7fff001fee0c = t424;
    *(uint8_t*)0x7fff001fee0b = t425;
    *(uint8_t*)0x7fff001fee0a = t426;
    *(uint8_t*)0x7fff001fee09 = t427;
    *(uint64_t*)0x7fff001fee08 = v3152;

    // 0x141965faa: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t428;
    *(uint8_t*)0x7fff001fed9e = t429;
    *(uint8_t*)0x7fff001fed9d = t430;
    *(uint8_t*)0x7fff001fed9c = t431;
    *(uint8_t*)0x7fff001fed9b = t432;
    *(uint8_t*)0x7fff001fed9a = t433;
    *(uint8_t*)0x7fff001fed99 = t434;
    *(uint64_t*)0x7fff001fed98 = v3097;

    // 0x141966081: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v3317;

    // 0x1419660ba: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t442;
    *(uint8_t*)0x7fff001fed96 = t443;
    *(uint8_t*)0x7fff001fed95 = t444;
    *(uint8_t*)0x7fff001fed94 = t445;
    *(uint8_t*)0x7fff001fed93 = t446;
    *(uint8_t*)0x7fff001fed92 = t447;
    *(uint8_t*)0x7fff001fed91 = t448;
    *(uint64_t*)0x7fff001fed90 = v3417;

    // 0x1419660ce: and esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t449;

    // 0x1419660d1: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t450;
    *(uint8_t*)0x7fff001fedf6 = t451;
    *(uint8_t*)0x7fff001fedf5 = t452;
    *(uint8_t*)0x7fff001fedf4 = t453;
    *(uint8_t*)0x7fff001fedf3 = t454;
    *(uint8_t*)0x7fff001fedf2 = t455;
    *(uint8_t*)0x7fff001fedf1 = t456;
    *(uint64_t*)0x7fff001fedf0 = v3529;

    // 0x141966121: cmp r15, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x141966151: movzx ecx, dil
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x141966155: and edx, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1419661aa: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t461;
    *(uint8_t*)0x7fff001fedae = t462;
    *(uint8_t*)0x7fff001fedad = t463;
    *(uint8_t*)0x7fff001fedac = t464;
    *(uint8_t*)0x7fff001fedab = t465;
    *(uint8_t*)0x7fff001fedaa = t466;
    *(uint8_t*)0x7fff001feda9 = t467;
    *(uint64_t*)0x7fff001feda8 = v3718;

    // 0x1419661d3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t468;
    *(uint8_t*)0x7fff001feda6 = t469;
    *(uint8_t*)0x7fff001feda5 = t470;
    *(uint8_t*)0x7fff001feda4 = t471;
    *(uint8_t*)0x7fff001feda3 = t472;
    *(uint8_t*)0x7fff001feda2 = t473;
    *(uint8_t*)0x7fff001feda1 = t474;
    *(uint64_t*)0x7fff001feda0 = v3763;

    // 0x141966230: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0xcf;
    *(uint8_t*)0x7fff001fed8e = 0xcc;
    *(uint8_t*)0x7fff001fed8d = 0x57;
    *(uint8_t*)0x7fff001fed8c = 0xa8;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0xe1;
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x14196624a: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3993;

    // 0x141966255: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4011;

    // 0x141966276: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4072;

    // 0x141966289: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4024;

    // 0x141966293: movzx eax, al
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x141966296: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t477;
    *(uint8_t*)0x7fff001fed2e = t478;
    *(uint8_t*)0x7fff001fed2d = t479;
    *(uint8_t*)0x7fff001fed2c = t480;
    *(uint8_t*)0x7fff001fed2b = t481;
    *(uint8_t*)0x7fff001fed2a = t482;
    *(uint8_t*)0x7fff001fed29 = t483;
    *(uint64_t*)0x7fff001fed28 = v4125;

    // 0x14196629d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t484;
    *(uint8_t*)0x7fff001fed6e = t485;
    *(uint8_t*)0x7fff001fed6d = t486;
    *(uint8_t*)0x7fff001fed6c = t487;
    *(uint8_t*)0x7fff001fed6b = t488;
    *(uint8_t*)0x7fff001fed6a = t489;
    *(uint8_t*)0x7fff001fed69 = t490;
    *(uint64_t*)0x7fff001fed68 = v3696;

    // 0x1419662cc: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t491;
    *(uint8_t*)0x7fff001fed0e = t492;
    *(uint8_t*)0x7fff001fed0d = t493;
    *(uint8_t*)0x7fff001fed0c = t494;
    *(uint8_t*)0x7fff001fed0b = t495;
    *(uint8_t*)0x7fff001fed0a = t496;
    *(uint8_t*)0x7fff001fed09 = t497;
    *(uint64_t*)0x7fff001fed08 = v4181;

    // 0x1419662f2: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4221;

    // 0x141966306: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v3887;

    // 0x141966315: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t498;
    *(uint8_t*)0x7fff001fece6 = t499;
    *(uint8_t*)0x7fff001fece5 = t500;
    *(uint8_t*)0x7fff001fece4 = t501;
    *(uint8_t*)0x7fff001fece3 = t502;
    *(uint8_t*)0x7fff001fece2 = t503;
    *(uint8_t*)0x7fff001fece1 = t504;
    *(uint64_t*)0x7fff001fece0 = v4257;

    // 0x14196631f: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xea;
    *(uint8_t*)0x7fff001fed66 = 0x85;
    *(uint8_t*)0x7fff001fed65 = 0xe6;
    *(uint8_t*)0x7fff001fed64 = 0xf8;
    *(uint8_t*)0x7fff001fed63 = 0x93;
    *(uint8_t*)0x7fff001fed62 = 0x4f;
    *(uint8_t*)0x7fff001fed61 = 0xbc;
    *(uint64_t*)0x7fff001fed60 = v4272;

    // 0x14196632a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t505;
    *(uint8_t*)0x7fff001fed3e = t506;
    *(uint8_t*)0x7fff001fed3d = t507;
    *(uint8_t*)0x7fff001fed3c = t508;
    *(uint8_t*)0x7fff001fed3b = t509;
    *(uint8_t*)0x7fff001fed3a = t510;
    *(uint8_t*)0x7fff001fed39 = t511;
    *(uint64_t*)0x7fff001fed38 = v4285;

    // 0x141966335: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v4298;

    // 0x141966340: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t512;
    *(uint8_t*)0x7fff001fed1e = t513;
    *(uint8_t*)0x7fff001fed1d = t514;
    *(uint8_t*)0x7fff001fed1c = t515;
    *(uint8_t*)0x7fff001fed1b = t516;
    *(uint8_t*)0x7fff001fed1a = t517;
    *(uint8_t*)0x7fff001fed19 = t518;
    *(uint64_t*)0x7fff001fed18 = v4311;

    // 0x14196634e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t519;
    *(uint8_t*)0x7fff001fed16 = t520;
    *(uint8_t*)0x7fff001fed15 = t521;
    *(uint8_t*)0x7fff001fed14 = t522;
    *(uint8_t*)0x7fff001fed13 = t523;
    *(uint8_t*)0x7fff001fed12 = t524;
    *(uint8_t*)0x7fff001fed11 = t525;
    *(uint64_t*)0x7fff001fed10 = v4324;

    // 0x14196635c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v4337;

    // 0x14196636a: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v4350;

    // 0x14196637f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t526;
    *(uint8_t*)0x7fff001fedbe = t527;
    *(uint8_t*)0x7fff001fedbd = t528;
    *(uint8_t*)0x7fff001fedbc = t529;
    *(uint8_t*)0x7fff001fedbb = t530;
    *(uint8_t*)0x7fff001fedba = t531;
    *(uint8_t*)0x7fff001fedb9 = t532;
    *(uint64_t*)0x7fff001fedb8 = v4365;

    // 0x14196638a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t533;
    *(uint8_t*)0x7fff001fecfe = t534;
    *(uint8_t*)0x7fff001fecfd = t535;
    *(uint8_t*)0x7fff001fecfc = t536;
    *(uint8_t*)0x7fff001fecfb = t537;
    *(uint8_t*)0x7fff001fecfa = t538;
    *(uint8_t*)0x7fff001fecf9 = t539;
    *(uint64_t*)0x7fff001fecf8 = v4378;

    // 0x141966398: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t540;
    *(uint8_t*)0x7fff001fecf6 = t541;
    *(uint8_t*)0x7fff001fecf5 = t542;
    *(uint8_t*)0x7fff001fecf4 = t543;
    *(uint8_t*)0x7fff001fecf3 = t544;
    *(uint8_t*)0x7fff001fecf2 = t545;
    *(uint8_t*)0x7fff001fecf1 = t546;
    *(uint64_t*)0x7fff001fecf0 = v4391;

    // 0x1419663b1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4408;

    // 0x1419663f8: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4363;

    // 0x141966417: cmp rcx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966425: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4537;

    // 0x141966433: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4565;

    // 0x141966448: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4584;

    // 0x141966465: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4580;

    // 0x141966484: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196648f: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419664b8: mov dword ptr [rbp - 0x70], edi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1419664c7: mov dword ptr [rbp - 0x68], r8d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1419664d4: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1419664da: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419664e7: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419664fc: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196650b: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196653f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5046;

    // 0x14196654e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5073;

    // 0x141966552: cmp word ptr [rbp - 0x68], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966564: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966573: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966585: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419665e8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5305;

    // 0x14196660e: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5332;

    // 0x141966623: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x80;

    // 0x141966636: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5401;

    // 0x1419666d9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5607;

    // 0x14196670a: cmp r8, rsi
    *(bytes<0>*)<sym> = v5475;

    // 0x141966711: cmp r10, rsi
    *(bytes<0>*)<sym> = v5631;

    // 0x14196672f: cmp rdi, rax
    *(bytes<0>*)<sym> = v5649;

    // 0x141966737: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x14196674a: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0xdb;
    *(uint8_t*)0x7fff001fee1e = 0x40;
    *(uint8_t*)0x7fff001fee1d = 0x76;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint8_t*)0x7fff001fee1b = 0xd1;
    *(uint8_t*)0x7fff001fee1a = 0x19;
    *(uint8_t*)0x7fff001fee19 = 0xe9;
    *(uint64_t*)0x7fff001fee18 = v5789;

    // 0x141966794: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x88;

    // 0x1419667af: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5906;

    // 0x1419667bd: cmp rdx, rbx
    *(bytes<0>*)<sym> = 0x90;

    // 0x1419667d4: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5971;

    // 0x1419667e4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x677ea01000;

    // 0x1419667fb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6038;

    // 0x141966809: cmp r15, rbx
    *(bytes<0>*)<sym> = 0xa0;

    // 0x14196682c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x677ea01000;

    // 0x14196683d: mov dword ptr [rcx + rdx], r12d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14196684f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6170;

    // 0x14196685d: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0xb0;

    // 0x141966874: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6235;

    // 0x141966884: cmp r8, rax
    *(bytes<0>*)<sym> = 0x677ea01000;

    // 0x1419668a6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x677ea01000;

    // 0x1419668be: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6364;

    // 0x1419669f5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t547;

    // 0x141966a31: mov qword ptr [rcx + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0xdb;
    *(uint8_t*)0x7fff001ff00e = 0x40;
    *(uint8_t*)0x7fff001ff00d = 0x76;
    *(uint8_t*)0x7fff001ff00c = 0xf1;
    *(uint8_t*)0x7fff001ff00b = 0xd1;
    *(uint8_t*)0x7fff001ff00a = 0x19;
    *(uint8_t*)0x7fff001ff009 = 0xe9;
    *(uint64_t*)0x7fff001ff008 = v5842;

    // 0x141966a35: and r11d, r10d
    *(bytes<0>*)<sym> = t548;

    // 0x141966a38: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t549;
    *(uint8_t*)0x7fff001fee26 = t550;
    *(uint8_t*)0x7fff001fee25 = t551;
    *(uint8_t*)0x7fff001fee24 = t552;
    *(uint8_t*)0x7fff001fee23 = t553;
    *(uint8_t*)0x7fff001fee22 = t554;
    *(uint8_t*)0x7fff001fee21 = t555;
    *(uint64_t*)0x7fff001fee20 = v6789;

    // 0x141966a76: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6831;

    // 0x141966a7e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x6f;
    *(uint8_t*)0x7fff001fed4e = 0xa6;
    *(uint8_t*)0x7fff001fed4d = 0x17;
    *(uint8_t*)0x7fff001fed4c = 0x80;
    *(uint8_t*)0x7fff001fed4b = 0xf0;
    *(uint8_t*)0x7fff001fed4a = 0x3b;
    *(uint8_t*)0x7fff001fed49 = 0x54;
    *(uint64_t*)0x7fff001fed48 = v6875;

    // 0x141966a95: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t556;
    *(uint8_t*)0x7fff001fee2e = t557;
    *(uint8_t*)0x7fff001fee2d = t558;
    *(uint8_t*)0x7fff001fee2c = t559;
    *(uint8_t*)0x7fff001fee2b = t560;
    *(uint8_t*)0x7fff001fee2a = t561;
    *(uint8_t*)0x7fff001fee29 = t562;
    *(uint64_t*)0x7fff001fee28 = v6900;

    // 0x141966ae7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t563;
    *(uint8_t*)0x7fff001fed96 = t564;
    *(uint8_t*)0x7fff001fed95 = t565;
    *(uint8_t*)0x7fff001fed94 = t566;
    *(uint8_t*)0x7fff001fed93 = t567;
    *(uint8_t*)0x7fff001fed92 = t568;
    *(uint8_t*)0x7fff001fed91 = t569;
    *(uint64_t*)0x7fff001fed90 = v7002;

    // 0x141966b3a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t570;
    *(uint8_t*)0x7fff001fedb6 = t571;
    *(uint8_t*)0x7fff001fedb5 = t572;
    *(uint8_t*)0x7fff001fedb4 = t573;
    *(uint8_t*)0x7fff001fedb3 = t574;
    *(uint8_t*)0x7fff001fedb2 = t575;
    *(uint8_t*)0x7fff001fedb1 = t576;
    *(uint64_t*)0x7fff001fedb0 = v7090;

    // 0x141966b94: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t577;
    *(uint8_t*)0x7fff001fed9e = t578;
    *(uint8_t*)0x7fff001fed9d = t579;
    *(uint8_t*)0x7fff001fed9c = t580;
    *(uint8_t*)0x7fff001fed9b = t581;
    *(uint8_t*)0x7fff001fed9a = t582;
    *(uint8_t*)0x7fff001fed99 = t583;
    *(uint64_t*)0x7fff001fed98 = v7189;

    // 0x141966bd9: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t584;
    *(uint8_t*)0x7fff001fee06 = t585;
    *(uint8_t*)0x7fff001fee05 = t586;
    *(uint8_t*)0x7fff001fee04 = t587;
    *(uint8_t*)0x7fff001fee03 = t588;
    *(uint8_t*)0x7fff001fee02 = t589;
    *(uint8_t*)0x7fff001fee01 = t590;
    *(uint64_t*)0x7fff001fee00 = v7281;

    // 0x141966be9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7304;

    // 0x141966bf8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7319;

    // 0x141966c07: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7334;

    // 0x141966c2b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7361;

    // 0x141966c70: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t584;
    *(uint8_t*)0x7fff001fee46 = t585;
    *(uint8_t*)0x7fff001fee45 = t586;
    *(uint8_t*)0x7fff001fee44 = t587;
    *(uint8_t*)0x7fff001fee43 = t588;
    *(uint8_t*)0x7fff001fee42 = t589;
    *(uint8_t*)0x7fff001fee41 = t590;
    *(uint64_t*)0x7fff001fee40 = v7281;

    // 0x141966c73: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t591;
    *(uint8_t*)0x7fff001fee4e = t592;
    *(uint8_t*)0x7fff001fee4d = t593;
    *(uint8_t*)0x7fff001fee4c = t594;
    *(uint8_t*)0x7fff001fee4b = t595;
    *(uint8_t*)0x7fff001fee4a = t596;
    *(uint8_t*)0x7fff001fee49 = t597;
    *(uint64_t*)0x7fff001fee48 = v7427;

    // 0x141966cdf: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v7552;

    // 0x141966cf4: mov qword ptr [rcx + 0x48], r11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7585;

    // 0x141966d09: mov qword ptr [rcx + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t605;
    *(uint8_t*)0x7fff001fee96 = t606;
    *(uint8_t*)0x7fff001fee95 = t607;
    *(uint8_t*)0x7fff001fee94 = t608;
    *(uint8_t*)0x7fff001fee93 = t609;
    *(uint8_t*)0x7fff001fee92 = t610;
    *(uint8_t*)0x7fff001fee91 = t611;
    *(uint64_t*)0x7fff001fee90 = v7618;

    // 0x141966d1e: mov qword ptr [rcx + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t612;
    *(uint8_t*)0x7fff001feece = t613;
    *(uint8_t*)0x7fff001feecd = t614;
    *(uint8_t*)0x7fff001feecc = t615;
    *(uint8_t*)0x7fff001feecb = t616;
    *(uint8_t*)0x7fff001feeca = t617;
    *(uint8_t*)0x7fff001feec9 = t618;
    *(uint64_t*)0x7fff001feec8 = v7651;

    // 0x141966d44: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7684;

    // 0x141966db0: mov qword ptr [rcx + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t619;
    *(uint8_t*)0x7fff001fef2e = t620;
    *(uint8_t*)0x7fff001fef2d = t621;
    *(uint8_t*)0x7fff001fef2c = t622;
    *(uint8_t*)0x7fff001fef2b = t623;
    *(uint8_t*)0x7fff001fef2a = t624;
    *(uint8_t*)0x7fff001fef29 = t625;
    *(uint64_t*)0x7fff001fef28 = v7789;

    // 0x141966dc0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t626;
    *(uint8_t*)0x7fff001fee2e = t627;
    *(uint8_t*)0x7fff001fee2d = t628;
    *(uint8_t*)0x7fff001fee2c = t629;
    *(uint8_t*)0x7fff001fee2b = t630;
    *(uint8_t*)0x7fff001fee2a = t631;
    *(uint8_t*)0x7fff001fee29 = t632;
    *(uint64_t*)0x7fff001fee28 = v7810;

    // 0x141966df5: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966e16: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966e26: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141966ef4: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t633;
    *(uint8_t*)0x7fff001fef36 = t634;
    *(uint8_t*)0x7fff001fef35 = t635;
    *(uint8_t*)0x7fff001fef34 = t636;
    *(uint8_t*)0x7fff001fef33 = t637;
    *(uint8_t*)0x7fff001fef32 = t638;
    *(uint8_t*)0x7fff001fef31 = t639;
    *(uint64_t*)0x7fff001fef30 = v8158;

    // 0x141966f0c: mov qword ptr [rcx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t640;
    *(uint8_t*)0x7fff001fef3e = t641;
    *(uint8_t*)0x7fff001fef3d = t642;
    *(uint8_t*)0x7fff001fef3c = t643;
    *(uint8_t*)0x7fff001fef3b = t644;
    *(uint8_t*)0x7fff001fef3a = t645;
    *(uint8_t*)0x7fff001fef39 = t646;
    *(uint64_t*)0x7fff001fef38 = v8193;

    // 0x141966f2b: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t647;
    *(uint8_t*)0x7fff001fef66 = t648;
    *(uint8_t*)0x7fff001fef65 = t649;
    *(uint8_t*)0x7fff001fef64 = t650;
    *(uint8_t*)0x7fff001fef63 = t651;
    *(uint8_t*)0x7fff001fef62 = t652;
    *(uint8_t*)0x7fff001fef61 = t653;
    *(uint64_t*)0x7fff001fef60 = v8228;

    // 0x141966f39: mov qword ptr [rcx + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8247;

    // 0x141966f58: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t654;
    *(uint8_t*)0x7fff001fef96 = t655;
    *(uint8_t*)0x7fff001fef95 = t656;
    *(uint8_t*)0x7fff001fef94 = t657;
    *(uint8_t*)0x7fff001fef93 = t658;
    *(uint8_t*)0x7fff001fef92 = t659;
    *(uint8_t*)0x7fff001fef91 = t660;
    *(uint64_t*)0x7fff001fef90 = v8276;

    // 0x141966f74: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t661;
    *(uint8_t*)0x7fff001fef9e = t662;
    *(uint8_t*)0x7fff001fef9d = t663;
    *(uint8_t*)0x7fff001fef9c = t664;
    *(uint8_t*)0x7fff001fef9b = t665;
    *(uint8_t*)0x7fff001fef9a = t666;
    *(uint8_t*)0x7fff001fef99 = t667;
    *(uint64_t*)0x7fff001fef98 = v8311;

    // 0x141966f82: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t668;
    *(uint8_t*)0x7fff001fefb6 = t669;
    *(uint8_t*)0x7fff001fefb5 = t670;
    *(uint8_t*)0x7fff001fefb4 = t671;
    *(uint8_t*)0x7fff001fefb3 = t672;
    *(uint8_t*)0x7fff001fefb2 = t673;
    *(uint8_t*)0x7fff001fefb1 = t674;
    *(uint64_t*)0x7fff001fefb0 = v8330;

    // 0x141966fee: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t675;
    *(uint8_t*)0x7fff001fefde = t676;
    *(uint8_t*)0x7fff001fefdd = t677;
    *(uint8_t*)0x7fff001fefdc = t678;
    *(uint8_t*)0x7fff001fefdb = t679;
    *(uint8_t*)0x7fff001fefda = t680;
    *(uint8_t*)0x7fff001fefd9 = t681;
    *(uint64_t*)0x7fff001fefd8 = v8441;

    // 0x141967013: mov qword ptr [r8 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xf;
    *(uint8_t*)0x7fff001fefe6 = 0xe0;
    *(uint8_t*)0x7fff001fefe5 = 0x6d;
    *(uint8_t*)0x7fff001fefe4 = 0x8b;
    *(uint8_t*)0x7fff001fefe3 = 0xb1;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0xd5;
    *(uint64_t*)0x7fff001fefe0 = v8471;

    // 0x14196704d: mov qword ptr [r8 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3d;
    *(uint8_t*)0x7fff001fefe9 = 0x48;
    *(uint64_t*)0x7fff001fefe8 = v8524;

    // 0x14046950d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x140469512;

    // 0x14046951a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x14046951e;

    // 0xdb4076f1d119e945: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t682;
    *(uint8_t*)0xdb4076f1d119e945 = t682;

    // 0xdb4076f1d119e947: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t683;
    *(uint8_t*)0xdb4076f1d119e945 = t683;

    // 0xdb4076f1d119e949: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t684;
    *(uint8_t*)0xdb4076f1d119e945 = t684;

    // 0xdb4076f1d119e94b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t685;
    *(uint8_t*)0xdb4076f1d119e945 = t685;

    // 0xdb4076f1d119e94d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t686;
    *(uint8_t*)0xdb4076f1d119e945 = t686;

    // 0xdb4076f1d119e94f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t687;
    *(uint8_t*)0xdb4076f1d119e945 = t687;

    // 0xdb4076f1d119e951: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t688;
    *(uint8_t*)0xdb4076f1d119e945 = t688;

    // 0xdb4076f1d119e953: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t689;
    *(uint8_t*)0xdb4076f1d119e945 = t689;

    // 0xdb4076f1d119e955: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t690;
    *(uint8_t*)0xdb4076f1d119e945 = t690;

    // 0xdb4076f1d119e957: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t691;
    *(uint8_t*)0xdb4076f1d119e945 = t691;

    // 0xdb4076f1d119e959: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t692;
    *(uint8_t*)0xdb4076f1d119e945 = t692;

    // 0xdb4076f1d119e95b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t693;
    *(uint8_t*)0xdb4076f1d119e945 = t693;

    // 0xdb4076f1d119e95d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t694;
    *(uint8_t*)0xdb4076f1d119e945 = t694;

    // 0xdb4076f1d119e95f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t695;
    *(uint8_t*)0xdb4076f1d119e945 = t695;

    // 0xdb4076f1d119e961: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t696;
    *(uint8_t*)0xdb4076f1d119e945 = t696;

    // 0xdb4076f1d119e963: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t697;
    *(uint8_t*)0xdb4076f1d119e945 = t697;

    // 0xdb4076f1d119e965: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t698;
    *(uint8_t*)0xdb4076f1d119e945 = t698;

    // 0xdb4076f1d119e967: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t699;
    *(uint8_t*)0xdb4076f1d119e945 = t699;

    // 0xdb4076f1d119e969: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t700;
    *(uint8_t*)0xdb4076f1d119e945 = t700;

    // 0xdb4076f1d119e96b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t701;
    *(uint8_t*)0xdb4076f1d119e945 = t701;

    // 0xdb4076f1d119e96d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t702;
    *(uint8_t*)0xdb4076f1d119e945 = t702;

    // 0xdb4076f1d119e96f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t703;
    *(uint8_t*)0xdb4076f1d119e945 = t703;

    // 0xdb4076f1d119e971: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t704;
    *(uint8_t*)0xdb4076f1d119e945 = t704;

    // 0xdb4076f1d119e973: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t705;
    *(uint8_t*)0xdb4076f1d119e945 = t705;

    // 0xdb4076f1d119e975: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t706;
    *(uint8_t*)0xdb4076f1d119e945 = t706;

    // 0xdb4076f1d119e977: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t707;
    *(uint8_t*)0xdb4076f1d119e945 = t707;

    // 0xdb4076f1d119e979: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t708;
    *(uint8_t*)0xdb4076f1d119e945 = t708;

    // 0xdb4076f1d119e97b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t709;
    *(uint8_t*)0xdb4076f1d119e945 = t709;

    // 0xdb4076f1d119e97d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t710;
    *(uint8_t*)0xdb4076f1d119e945 = t710;

    // 0xdb4076f1d119e97f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t711;
    *(uint8_t*)0xdb4076f1d119e945 = t711;

    // 0xdb4076f1d119e981: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t712;
    *(uint8_t*)0xdb4076f1d119e945 = t712;

    // 0xdb4076f1d119e983: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t713;
    *(uint8_t*)0xdb4076f1d119e945 = t713;

    // 0xdb4076f1d119e985: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t714;
    *(uint8_t*)0xdb4076f1d119e945 = t714;

    // 0xdb4076f1d119e987: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t715;
    *(uint8_t*)0xdb4076f1d119e945 = t715;

    // 0xdb4076f1d119e989: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t716;
    *(uint8_t*)0xdb4076f1d119e945 = t716;

    // 0xdb4076f1d119e98b: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t717;
    *(uint8_t*)0xdb4076f1d119e945 = t717;

    // 0xdb4076f1d119e98d: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t718;
    *(uint8_t*)0xdb4076f1d119e945 = t718;

    // 0xdb4076f1d119e98f: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t719;
    *(uint8_t*)0xdb4076f1d119e945 = t719;

    // 0xdb4076f1d119e991: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t720;
    *(uint8_t*)0xdb4076f1d119e945 = t720;

    // 0xdb4076f1d119e993: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t721;
    *(uint8_t*)0xdb4076f1d119e945 = t721;

    // 0xdb4076f1d119e995: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t722;
    *(uint8_t*)0xdb4076f1d119e945 = t722;

    // 0xdb4076f1d119e997: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t723;
    *(uint8_t*)0xdb4076f1d119e945 = t723;

    // 0xdb4076f1d119e999: add byte ptr [rax], al
    *(uint8_t*)0xdb4076f1d119e945 = t724;
    *(uint8_t*)0xdb4076f1d119e945 = t724;
```
