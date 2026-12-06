# Devirtualized pseudocode — chain driver_140399b32

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140399b32` |
| seed | `0x67749d9a380b2151` |
| insns_emulated | `3606` |
| expected_insns | `1148` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25880` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6056 |
| stmts after lifting | 2538 |
| constant-only writes before fold | 1291 |
| constant-only writes after fold  | 1291 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 675 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25882
```

## CSE common sub-expressions

```
    t1 = (v3052 ^ v3050)
    t2 = (v3054 * v3050)
    t3 = (v3065 >> 0x3c)
    t4 = (v3074 >> 0x20)
    t5 = (v3076 >> (zext<64>(extract<7:0>(v3067)) & 0x3f))
    t6 = (v3083 ^ v3061)
    t7 = (v3099 ^ v3097)
    t8 = (v3101 * v3097)
    t9 = (v3112 >> 0x3c)
   t10 = (v3121 >> 0x20)
   t11 = (v3123 >> (zext<64>(extract<7:0>(v3114)) & 0x3f))
   t12 = (v3090 * v3050)
   t13 = (v3130 ^ v3108)
   t14 = (v3141 * v3097)
   t15 = (v3137 ^ v3148)
   t16 = (v3159 ^ v3152)
   t17 = concat(0x0, ((v3173 == 0) ? 0x1 : 0x0))
   t18 = (v3212 ^ v3199)
   t19 = (v3214 * v3199)
   t20 = (v3225 >> 0x3c)
   t21 = (v3234 >> 0x20)
   t22 = (v3236 >> (zext<64>(extract<7:0>(v3227)) & 0x3f))
   t23 = (v3243 ^ v3221)
   t24 = (v3250 * v3199)
   t25 = (v3257 ^ v3148)
   t26 = (v3279 ^ v3261)
   t27 = concat(0x0, ((v3293 == 0) ? 0x1 : 0x0))
   t28 = (v3321 ^ v3319)
   t29 = (v3323 * v3319)
   t30 = (v3334 >> 0x3c)
   t31 = (v3343 >> 0x20)
   t32 = (v3345 >> (zext<64>(extract<7:0>(v3336)) & 0x3f))
   t33 = (v3352 ^ v3330)
   t34 = (v3359 * v3319)
   t35 = (v3366 ^ v3148)
   t36 = concat(0x0, ((v3399 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v3399 == 0) ? 0x1 : 0x0))
   t38 = (v3433 ^ v3431)
   t39 = (v3437 * v3431)
   t40 = (v3448 >> 0x3c)
   t41 = (v3457 >> 0x20)
   t42 = (v3459 >> (zext<64>(extract<7:0>(v3450)) & 0x3f))
   t43 = (v3466 ^ v3444)
   t44 = (v3482 ^ v3480)
   t45 = (v3484 * v3480)
   t46 = (v3495 >> 0x3c)
   t47 = (v3504 >> 0x20)
   t48 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t49 = (v3473 * v3431)
   t50 = (v3513 ^ v3491)
   t51 = (v3524 * v3480)
   t52 = (v3520 ^ v3531)
   t53 = (v3544 ^ v3542)
   t54 = (v3557 * v3542)
   t55 = (v3568 >> 0x3c)
   t56 = (v3577 >> 0x20)
   t57 = (v3579 >> (zext<64>(extract<7:0>(v3570)) & 0x3f))
   t58 = (v3593 ^ v3535)
   t59 = (v3586 ^ v3564)
   t60 = (v3602 * v3542)
   t61 = (v3609 ^ v3531)
   t62 = (v3631 ^ v3613)
   t63 = (v3633 | v3595)
   t64 = (v3649 ^ v3647)
   t65 = (v3651 * v3647)
   t66 = (v3662 >> 0x3c)
   t67 = (v3671 >> 0x20)
   t68 = (v3673 >> (zext<64>(extract<7:0>(v3664)) & 0x3f))
   t69 = (v3680 ^ v3658)
   t70 = (v3687 * v3647)
   t71 = (v3694 ^ v3531)
   t72 = (v3705 ^ v3698)
   t73 = (v3707 | v3640)
   t74 = concat(0x0, ((v3746 == 1) ? 0x1 : 0x0))
   t75 = (v3756 ^ v3754)
   t76 = (v3758 * v3754)
   t77 = (v3769 >> 0x3c)
   t78 = (v3778 >> 0x20)
   t79 = (v3780 >> (zext<64>(extract<7:0>(v3771)) & 0x3f))
   t80 = (v3787 ^ v3765)
   t81 = (v3803 ^ v3801)
   t82 = (v3805 * v3801)
   t83 = (v3816 >> 0x3c)
   t84 = (v3825 >> 0x20)
   t85 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t86 = (v3794 * v3754)
   t87 = (v3834 ^ v3812)
   t88 = (v3845 * v3801)
   t89 = (v3852 ^ v3841)
   t90 = (v3867 ^ v3865)
   t91 = (v3880 * v3865)
   t92 = (v3891 >> 0x3c)
   t93 = (v3900 >> 0x20)
   t94 = (v3902 >> (zext<64>(extract<7:0>(v3893)) & 0x3f))
   t95 = (v3916 ^ v3856)
   t96 = (v3909 ^ v3887)
   t97 = (v3925 * v3865)
   t98 = (v3932 ^ v3863)
   t99 = (v3954 ^ v3947)
  t100 = (v3956 | v3918)
  t101 = (v3752 ^ v3970)
  t102 = (v3972 * v3970)
  t103 = (v3983 >> 0x3c)
  t104 = (v3992 >> 0x20)
  t105 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
  t106 = (v4001 ^ v3979)
  t107 = (v4008 * v3970)
  t108 = (v4015 ^ v3863)
  t109 = (v4026 ^ v4019)
  t110 = zext<?>(v4035)
  t111 = (v4028 | v3963)
  t112 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
  t113 = (v4090 | v4083)
  t114 = (v4099 | v4092)
  t115 = (v4139 | v4126)
  t116 = (v4192 | v4174)
  t117 = (v4206 * v4199)
  t118 = (v4212 + v4208)
  t119 = (v6217 | v3168)
  t120 = concat(extract<63:8>(v6219), ((v6224 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (0x1 & ((v6224 == 1) ? 0x1 : 0x0)))
  t122 = zext<?>(v6236)
  t123 = zext<?>(v6241)
  t124 = (v6262 ^ v6260)
  t125 = (v6264 * v6260)
  t126 = (v6275 >> 0x3c)
  t127 = (v6284 >> 0x20)
  t128 = (v6286 >> (zext<64>(extract<7:0>(v6277)) & 0x3f))
  t129 = (v6293 ^ v6271)
  t130 = (v6300 * v6260)
  t131 = (v6307 ^ v3148)
  t132 = (v6337 - v6329)
  t133 = (v6347 + v6339)
  t134 = (v6349 * v6242)
  t135 = (v6363 ^ v6361)
  t136 = (v6365 * v6361)
  t137 = (v6376 >> 0x3c)
  t138 = (v6385 >> 0x20)
  t139 = (v6387 >> (zext<64>(extract<7:0>(v6378)) & 0x3f))
  t140 = (v6357 + v6329)
  t141 = (v6394 ^ v6372)
  t142 = (v6409 * v6361)
  t143 = (v6416 ^ v3531)
  t144 = (v6438 - v6401)
  t145 = (v6454 - v6401)
  t146 = (v6456 - v6450)
  t147 = (v6472 + v6464)
  t148 = (v6484 ^ v6482)
  t149 = (v6486 * v6482)
  t150 = (v6497 >> 0x3c)
  t151 = (v6506 >> 0x20)
  t152 = (v6508 >> (zext<64>(extract<7:0>(v6499)) & 0x3f))
  t153 = (v6515 ^ v6493)
  t154 = (v6522 * v6482)
  t155 = (v6529 ^ v3863)
  t156 = (v6474 * v6551)
  t157 = (v6450 + v6553)
  t158 = (v6557 + v6401)
  t159 = (v6567 - v6401)
  t160 = (v6569 - v6450)
  t161 = (v6577 - v6553)
  t162 = (v6593 - v6559)
  t163 = (v6617 + v6609)
  t164 = (v6559 + v4237)
  t165 = (v6643 + v6635)
  t166 = (v6745 * v6747)
  t167 = (v6747 - v6737)
  t168 = (v6779 + v6787)
  t169 = (v6749 + v6717)
  t170 = (v6813 | v6185)
  t171 = (v6822 * v6789)
  t172 = (v6797 - v6824)
  t173 = (v6805 - v6824)
  t174 = (v6789 - v6824)
  t175 = (v6824 + v6737)
  t176 = (v6860 - v6876)
  t177 = (v6852 - v6876)
  t178 = (v6868 + v6876)
  t179 = (v6880 * v6551)
  t180 = (v6888 - v6904)
  t181 = (v6896 + v6904)
  t182 = (v6924 + v6916)
  t183 = concat(0x0, (((v3173 == 0) ? 0x1 : 0x0) | v3426))
  t184 = concat(0x0, (((v3293 == 0) ? 0x1 : 0x0) | (((v3173 == 0) ? 0x1 : 0x0) | v3426)))
  t185 = zext<?>(v7020)
  t186 = zext<?>(v7025)
  t187 = (v7047 - v7049)
  t188 = (v7061 * v7051)
  t189 = (v7072 * v7049)
  t190 = (v7068 + v7049)
  t191 = (v7074 - v7068)
  t192 = (v7137 - v7128)
  t193 = (v7178 & v7169)
  t194 = (v7196 >> 0x2a)
  t195 = zext<?>(v7207)
  t196 = zext<?>(v7223)
  t197 = (v7169 & v7139)
  t198 = zext<?>(v7247)
  t199 = (v7248 << 0x2a)
  t200 = (v7267 | v7232)
  t201 = (v7281 | v6815)
  t202 = (v7292 | v7283)
  t203 = (v7306 - v7274)
  t204 = (v7299 * v7308)
  t205 = (v7135 & v7320)
  t206 = (v7126 >> 0x24)
  t207 = zext<?>(v7354)
  t208 = zext<?>(v7370)
  t209 = (v7139 & v7320)
  t210 = zext<?>(v7394)
  t211 = (v7395 << 0x24)
  t212 = (v7403 | v7379)
  t213 = (v7410 - v7274)
  t214 = (v7316 + v7274)
  t215 = (v7417 - v7316)
  t216 = (v7435 - v7316)
  t217 = (v7427 * v7059)
  t218 = (v7425 + v7447)
  t219 = (v7437 - v7447)
  t220 = (v7677 - v7681)
  t221 = (v7691 + v7683)
  t222 = (v7681 + v7701)
  t223 = (v7715 - v7705)
  t224 = (v7727 + v7719)
  t225 = (v7748 - v7705)
  t226 = (v7750 + v7741)
  t227 = (v7729 * v7584)
  t228 = (v7758 - v7766)
  t229 = (v7778 + v7770)
  t230 = (v7705 + v7766)
  t231 = (v7766 + v7701)
  t232 = (v7780 * v7445)
  t233 = (v7788 + v7804)
  t234 = (v7796 + v7804)
  t235 = -(v7816)
  t236 = (v7898 * v7584)
  t237 = (v7888 + v7906)
  t238 = (v7906 + v7884)
  t239 = -(v7918)
  t240 = (v7937 * v7930)
  t241 = (v7945 + v7910)
  t242 = (v7983 - v7985)
  t243 = (v7995 + v7985)
  t244 = (v8007 * v7999)
  t245 = (v8013 * v7999)
  t246 = -(v7981)
  t247 = (v8009 - v8049)
  t248 = (v8015 - v8069)
  t249 = (v8077 - v8029)
  t250 = (v8085 * v7584)
  t251 = (v8097 - v8069)
  t252 = (v8099 - v8093)
  t253 = (v8107 * v7445)
  t254 = (v8121 * v8029)
  t255 = (v8123 - v8069)
  t256 = (v8065 + v8049)
  t257 = (v8127 - v8093)
  t258 = (v8135 + v8093)
  t259 = (v8143 - v8119)
  t260 = (v8151 + v8119)
  t261 = (v8238 * v7584)
  t262 = (v8228 - v8246)
  t263 = (v8258 + v8250)
  t264 = (v8260 * v8268)
  t265 = (v8274 - v8246)
  t266 = (v8290 - v8270)
  t267 = (v8300 + v8292)
  t268 = (v8282 + v6533)
  t269 = (v8314 - v8270)
  t270 = (v8338 + v8330)
  t271 = (v8364 + v8246)
  t272 = (v8372 + v8270)
  t273 = (v8396 + v8388)
  t274 = (v8425 + v8352)
  t275 = (v8435 + v8427)
  t276 = (v8445 * v7584)
  t277 = (v8437 + v8447)
  t278 = (v8459 * v7584)
  t279 = (v8465 + v8461)
  t280 = (v8451 * v8268)
  t281 = (v8467 + v8475)
  t282 = (v8498 * v7584)
  t283 = (v8504 + v8500)
  t284 = (v8525 + v6311)
  t285 = (v8527 * v7584)
  t286 = (v8537 + v8545)
  t287 = (v8592 * v7584)
  t288 = (v8582 - v8600)
  t289 = (v8612 + v8604)
  t290 = (v8604 - v8622)
  t291 = (v8634 + v8626)
  t292 = (v8636 * v8268)
  t293 = (v8626 - v8644)
  t294 = (v8656 + v8648)
  t295 = (v8678 + v8600)
  t296 = (v8686 + v8622)
  t297 = (v8694 + v8644)
  t298 = (v8718 + v8710)
  t299 = (v8720 + v6659)
  t300 = (v8902 * v8900)
  t301 = (v8908 >> 0x20)
  t302 = (v8917 >> 0x3c)
  t303 = (v8910 >> (zext<64>(extract<7:0>(v8919)) & 0x3f))
  t304 = (v8926 ^ v8904)
  t305 = (v8935 * v8900)
  t306 = (v8942 ^ v8896)
  t307 = (v8898 << 0x30)
  t308 = (v8953 | v8792)
  t309 = (v8967 * v8946)
  t310 = -(v8969)
  t311 = (v8985 * v8946)
  t312 = (v8991 ^ v8896)
  t313 = (v8993 ^ v8987)
  t314 = (v9007 * v8946)
  t315 = (v9013 - v9009)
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
  t400 = extract<63:56>(v3168)
  t401 = extract<55:48>(v3168)
  t402 = extract<47:40>(v3168)
  t403 = extract<39:32>(v3168)
  t404 = extract<31:24>(v3168)
  t405 = extract<23:16>(v3168)
  t406 = extract<15:8>(v3168)
  t407 = extract<63:56>(v2906)
  t408 = extract<55:48>(v2906)
  t409 = extract<47:40>(v2906)
  t410 = extract<39:32>(v2906)
  t411 = extract<31:24>(v2906)
  t412 = extract<23:16>(v2906)
  t413 = extract<15:8>(v2906)
  t414 = extract<63:56>(v3148)
  t415 = extract<55:48>(v3148)
  t416 = extract<47:40>(v3148)
  t417 = extract<39:32>(v3148)
  t418 = extract<31:24>(v3148)
  t419 = extract<23:16>(v3148)
  t420 = extract<15:8>(v3148)
  t421 = extract<63:56>(v3288)
  t422 = extract<55:48>(v3288)
  t423 = extract<47:40>(v3288)
  t424 = extract<39:32>(v3288)
  t425 = extract<31:24>(v3288)
  t426 = extract<23:16>(v3288)
  t427 = extract<15:8>(v3288)
  t428 = (v3370 - v3377)
  t429 = extract<63:56>(v3435)
  t430 = extract<55:48>(v3435)
  t431 = extract<47:40>(v3435)
  t432 = extract<39:32>(v3435)
  t433 = extract<31:24>(v3435)
  t434 = extract<23:16>(v3435)
  t435 = extract<15:8>(v3435)
  t436 = extract<63:56>(v3531)
  t437 = extract<55:48>(v3531)
  t438 = extract<47:40>(v3531)
  t439 = extract<39:32>(v3531)
  t440 = extract<31:24>(v3531)
  t441 = extract<23:16>(v3531)
  t442 = extract<15:8>(v3531)
  t443 = extract<63:56>(v3752)
  t444 = extract<55:48>(v3752)
  t445 = extract<47:40>(v3752)
  t446 = extract<39:32>(v3752)
  t447 = extract<31:24>(v3752)
  t448 = extract<23:16>(v3752)
  t449 = extract<15:8>(v3752)
  t450 = extract<63:56>(v3863)
  t451 = extract<55:48>(v3863)
  t452 = extract<47:40>(v3863)
  t453 = extract<39:32>(v3863)
  t454 = extract<31:24>(v3863)
  t455 = extract<23:16>(v3863)
  t456 = extract<15:8>(v3863)
  t457 = (extract<31:0>(v3750) & 0x1)
  t458 = extract<63:56>(v4036)
  t459 = extract<55:48>(v4036)
  t460 = extract<47:40>(v4036)
  t461 = extract<39:32>(v4036)
  t462 = extract<31:24>(v4035)
  t463 = extract<23:16>(v4035)
  t464 = extract<15:8>(v4035)
  t465 = extract<63:56>(v4141)
  t466 = extract<55:48>(v4141)
  t467 = extract<47:40>(v4141)
  t468 = extract<39:32>(v4141)
  t469 = extract<31:24>(v4141)
  t470 = extract<23:16>(v4141)
  t471 = extract<15:8>(v4141)
  t472 = extract<63:56>(v4174)
  t473 = extract<55:48>(v4174)
  t474 = extract<47:40>(v4174)
  t475 = extract<39:32>(v4174)
  t476 = extract<31:24>(v4174)
  t477 = extract<23:16>(v4174)
  t478 = extract<15:8>(v4174)
  t479 = extract<63:56>(v4250)
  t480 = extract<55:48>(v4250)
  t481 = extract<47:40>(v4250)
  t482 = extract<39:32>(v4250)
  t483 = extract<31:24>(v4250)
  t484 = extract<23:16>(v4250)
  t485 = extract<15:8>(v4250)
  t486 = extract<63:56>(v4263)
  t487 = extract<55:48>(v4263)
  t488 = extract<47:40>(v4263)
  t489 = extract<39:32>(v4263)
  t490 = extract<31:24>(v4263)
  t491 = extract<23:16>(v4263)
  t492 = extract<15:8>(v4263)
  t493 = extract<63:56>(v4289)
  t494 = extract<55:48>(v4289)
  t495 = extract<47:40>(v4289)
  t496 = extract<39:32>(v4289)
  t497 = extract<31:24>(v4289)
  t498 = extract<23:16>(v4289)
  t499 = extract<15:8>(v4289)
  t500 = extract<63:56>(v4315)
  t501 = extract<55:48>(v4315)
  t502 = extract<47:40>(v4315)
  t503 = extract<39:32>(v4315)
  t504 = extract<31:24>(v4315)
  t505 = extract<23:16>(v4315)
  t506 = extract<15:8>(v4315)
  t507 = extract<63:56>(v4341)
  t508 = extract<55:48>(v4341)
  t509 = extract<47:40>(v4341)
  t510 = extract<39:32>(v4341)
  t511 = extract<31:24>(v4341)
  t512 = extract<23:16>(v4341)
  t513 = extract<15:8>(v4341)
  t514 = extract<63:56>(v4354)
  t515 = extract<55:48>(v4354)
  t516 = extract<47:40>(v4354)
  t517 = extract<39:32>(v4354)
  t518 = extract<31:24>(v4354)
  t519 = extract<23:16>(v4354)
  t520 = extract<15:8>(v4354)
  t521 = (0x1 & ((v6224 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v6235)
  t523 = (extract<31:0>(v6239) & v6236)
  t524 = extract<63:56>(v6242)
  t525 = extract<55:48>(v6242)
  t526 = extract<47:40>(v6242)
  t527 = extract<39:32>(v6242)
  t528 = extract<31:24>(v6241)
  t529 = extract<23:16>(v6241)
  t530 = extract<15:8>(v6241)
  t531 = extract<63:56>(v6311)
  t532 = extract<55:48>(v6311)
  t533 = extract<47:40>(v6311)
  t534 = extract<39:32>(v6311)
  t535 = extract<31:24>(v6311)
  t536 = extract<23:16>(v6311)
  t537 = extract<15:8>(v6311)
  t538 = extract<63:56>(v6420)
  t539 = extract<55:48>(v6420)
  t540 = extract<47:40>(v6420)
  t541 = extract<39:32>(v6420)
  t542 = extract<31:24>(v6420)
  t543 = extract<23:16>(v6420)
  t544 = extract<15:8>(v6420)
  t545 = extract<63:56>(v6533)
  t546 = extract<55:48>(v6533)
  t547 = extract<47:40>(v6533)
  t548 = extract<39:32>(v6533)
  t549 = extract<31:24>(v6533)
  t550 = extract<23:16>(v6533)
  t551 = extract<15:8>(v6533)
  t552 = extract<63:56>(v6659)
  t553 = extract<55:48>(v6659)
  t554 = extract<47:40>(v6659)
  t555 = extract<39:32>(v6659)
  t556 = extract<31:24>(v6659)
  t557 = extract<23:16>(v6659)
  t558 = extract<15:8>(v6659)
  t559 = extract<63:56>(v6949)
  t560 = extract<55:48>(v6949)
  t561 = extract<47:40>(v6949)
  t562 = extract<39:32>(v6949)
  t563 = extract<31:24>(v6949)
  t564 = extract<23:16>(v6949)
  t565 = extract<15:8>(v6949)
  t566 = (((v3293 == 0) ? 0x1 : 0x0) | (((v3173 == 0) ? 0x1 : 0x0) | v3426))
  t567 = zext<?>(v7019)
  t568 = (v7020 & 0xc)
  t569 = extract<63:56>(v7105)
  t570 = extract<55:48>(v7105)
  t571 = extract<47:40>(v7105)
  t572 = extract<39:32>(v7105)
  t573 = extract<31:24>(v7105)
  t574 = extract<23:16>(v7105)
  t575 = extract<15:8>(v7105)
  t576 = extract<31:0>(v7198)
  t577 = (extract<31:0>(v7198) + zext<?>(v7217))
  t578 = (v7180 - v7232)
  t579 = (v7223 - (v7207 + zext<?>(v7241)))
  t580 = extract<31:0>(v7345)
  t581 = (extract<31:0>(v7345) + zext<?>(v7364))
  t582 = (v7331 - v7379)
  t583 = (v7370 - (v7354 + zext<?>(v7388)))
  t584 = extract<63:56>(v7473)
  t585 = extract<55:48>(v7473)
  t586 = extract<47:40>(v7473)
  t587 = extract<39:32>(v7473)
  t588 = extract<31:24>(v7473)
  t589 = extract<23:16>(v7473)
  t590 = extract<15:8>(v7473)
  t591 = extract<63:56>(v7836)
  t592 = extract<55:48>(v7836)
  t593 = extract<47:40>(v7836)
  t594 = extract<39:32>(v7836)
  t595 = extract<31:24>(v7836)
  t596 = extract<23:16>(v7836)
  t597 = extract<15:8>(v7836)
  t598 = extract<63:56>(v7949)
  t599 = extract<55:48>(v7949)
  t600 = extract<47:40>(v7949)
  t601 = extract<39:32>(v7949)
  t602 = extract<31:24>(v7949)
  t603 = extract<23:16>(v7949)
  t604 = extract<15:8>(v7949)
  t605 = extract<63:56>(v8181)
  t606 = extract<55:48>(v8181)
  t607 = extract<47:40>(v8181)
  t608 = extract<39:32>(v8181)
  t609 = extract<31:24>(v8181)
  t610 = extract<23:16>(v8181)
  t611 = extract<15:8>(v8181)
  t612 = extract<63:56>(v8406)
  t613 = extract<55:48>(v8406)
  t614 = extract<47:40>(v8406)
  t615 = extract<39:32>(v8406)
  t616 = extract<31:24>(v8406)
  t617 = extract<23:16>(v8406)
  t618 = extract<15:8>(v8406)
  t619 = extract<63:56>(v8479)
  t620 = extract<55:48>(v8479)
  t621 = extract<47:40>(v8479)
  t622 = extract<39:32>(v8479)
  t623 = extract<31:24>(v8479)
  t624 = extract<23:16>(v8479)
  t625 = extract<15:8>(v8479)
  t626 = extract<63:56>(v8506)
  t627 = extract<55:48>(v8506)
  t628 = extract<47:40>(v8506)
  t629 = extract<39:32>(v8506)
  t630 = extract<31:24>(v8506)
  t631 = extract<23:16>(v8506)
  t632 = extract<15:8>(v8506)
  t633 = extract<63:56>(v8549)
  t634 = extract<55:48>(v8549)
  t635 = extract<47:40>(v8549)
  t636 = extract<39:32>(v8549)
  t637 = extract<31:24>(v8549)
  t638 = extract<23:16>(v8549)
  t639 = extract<15:8>(v8549)
  t640 = extract<63:56>(v8774)
  t641 = extract<55:48>(v8774)
  t642 = extract<47:40>(v8774)
  t643 = extract<39:32>(v8774)
  t644 = extract<31:24>(v8774)
  t645 = extract<23:16>(v8774)
  t646 = extract<15:8>(v8774)
  t647 = extract<63:56>(v8782)
  t648 = extract<55:48>(v8782)
  t649 = extract<47:40>(v8782)
  t650 = extract<39:32>(v8782)
  t651 = extract<31:24>(v8782)
  t652 = extract<23:16>(v8782)
  t653 = extract<15:8>(v8782)
  t654 = extract<63:56>(v8814)
  t655 = extract<55:48>(v8814)
  t656 = extract<47:40>(v8814)
  t657 = extract<39:32>(v8814)
  t658 = extract<31:24>(v8814)
  t659 = extract<23:16>(v8814)
  t660 = extract<15:8>(v8814)
  t661 = extract<63:56>(v8812)
  t662 = extract<55:48>(v8812)
  t663 = extract<47:40>(v8812)
  t664 = extract<39:32>(v8812)
  t665 = extract<31:24>(v8812)
  t666 = extract<23:16>(v8812)
  t667 = extract<15:8>(v8812)
  t668 = extract<7:0>(v8960)
  t669 = (0x2 * extract<7:0>(v8960))
  t670 = (0x3 * extract<7:0>(v8960))
  t671 = (0x4 * extract<7:0>(v8960))
  t672 = (0x5 * extract<7:0>(v8960))
  t673 = (0x6 * extract<7:0>(v8960))
  t674 = (0x7 * extract<7:0>(v8960))
  t675 = (0x8 * extract<7:0>(v8960))
  t676 = (0x9 * extract<7:0>(v8960))
  t677 = (0xa * extract<7:0>(v8960))
  t678 = (0xb * extract<7:0>(v8960))
  t679 = (0xc * extract<7:0>(v8960))
  t680 = (0xd * extract<7:0>(v8960))
  t681 = (0xe * extract<7:0>(v8960))
  t682 = (0xf * extract<7:0>(v8960))
  t683 = (0x10 * extract<7:0>(v8960))
  t684 = (0x11 * extract<7:0>(v8960))
  t685 = (0x12 * extract<7:0>(v8960))
  t686 = (0x13 * extract<7:0>(v8960))
  t687 = (0x14 * extract<7:0>(v8960))
  t688 = (0x15 * extract<7:0>(v8960))
  t689 = (0x16 * extract<7:0>(v8960))
  t690 = (0x17 * extract<7:0>(v8960))
  t691 = (0x18 * extract<7:0>(v8960))
  t692 = (0x19 * extract<7:0>(v8960))
  t693 = (0x1a * extract<7:0>(v8960))
  t694 = (0x1b * extract<7:0>(v8960))
  t695 = (0x1c * extract<7:0>(v8960))
  t696 = (0x1d * extract<7:0>(v8960))
  t697 = (0x1e * extract<7:0>(v8960))
  t698 = (0x1f * extract<7:0>(v8960))
  t699 = (0x20 * extract<7:0>(v8960))
  t700 = (0x21 * extract<7:0>(v8960))
  t701 = (0x22 * extract<7:0>(v8960))
  t702 = (0x23 * extract<7:0>(v8960))
  t703 = (0x24 * extract<7:0>(v8960))
  t704 = (0x25 * extract<7:0>(v8960))
  t705 = (0x26 * extract<7:0>(v8960))
  t706 = (0x27 * extract<7:0>(v8960))
  t707 = (0x28 * extract<7:0>(v8960))
  t708 = (0x29 * extract<7:0>(v8960))
  t709 = (0x2a * extract<7:0>(v8960))
  t710 = (0x2b * extract<7:0>(v8960))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14261cb1d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140afd353: mov rbp, rsp
    rbp = v2809;

    // 0x140afd35d: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140afd365: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x140afd3a5: mov rdi, rdx
    rdi = v2891;

    // 0x140afd3ac: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140afd3b4: mov rax, r8
    rax = v2831;

    // 0x140afd3df: imul r14, rdi
    r14 = v2960;

    // 0x140afd429: mov rdi, r9
    rdi = v2906;

    // 0x140afd42c: xor rdi, rsi
    rdi = t1;

    // 0x140afd42f: imul rdi, rsi
    rdi = t2;

    // 0x140afd433: mov rcx, rdi
    rcx = v3061;

    // 0x140afd436: shr rcx, 0x3c
    rcx = t3;

    // 0x140afd43a: mov rdx, rdi
    rdx = v3061;

    // 0x140afd43d: shr rdx, 0x20
    rdx = t4;

    // 0x140afd441: shr rdx, cl
    rdx = t5;

    // 0x140afd444: xor rdx, rdi
    rdx = t6;

    // 0x140afd451: mov r8, r9
    r8 = v2906;

    // 0x140afd454: xor r8, rdi
    r8 = t7;

    // 0x140afd457: imul r8, rdi
    r8 = t8;

    // 0x140afd45b: mov rcx, r8
    rcx = v3108;

    // 0x140afd45e: shr rcx, 0x3c
    rcx = t9;

    // 0x140afd462: mov r10, r8
    r10 = v3108;

    // 0x140afd465: shr r10, 0x20
    r10 = t10;

    // 0x140afd469: shr r10, cl
    r10 = t11;

    // 0x140afd46c: imul rdx, rsi
    rdx = t12;

    // 0x140afd470: xor r10, r8
    r10 = t13;

    // 0x140afd473: imul r10, rdi
    r10 = t14;

    // 0x140afd477: xor rdx, r10
    rdx = t15;

    // 0x140afd486: xor rsi, rdx
    rsi = t16;

    // 0x140afd48d: setne al
    rax = t17;

    // 0x140afd4a8: mov rsi, r9
    rsi = v2906;

    // 0x140afd4ab: xor rsi, rdx
    rsi = t18;

    // 0x140afd4ae: imul rsi, rdx
    rsi = t19;

    // 0x140afd4b2: mov rcx, rsi
    rcx = v3221;

    // 0x140afd4b5: shr rcx, 0x3c
    rcx = t20;

    // 0x140afd4b9: mov rdi, rsi
    rdi = v3221;

    // 0x140afd4bc: shr rdi, 0x20
    rdi = t21;

    // 0x140afd4c0: shr rdi, cl
    rdi = t22;

    // 0x140afd4c3: xor rdi, rsi
    rdi = t23;

    // 0x140afd4c6: imul rdi, rdx
    rdi = t24;

    // 0x140afd4ca: xor rdi, r10
    rdi = t25;

    // 0x140afd4e0: xor rdx, rdi
    rdx = t26;

    // 0x140afd4ea: setne al
    rax = t27;

    // 0x140afd4fe: mov rsi, r9
    rsi = v2906;

    // 0x140afd501: xor rsi, rdx
    rsi = t28;

    // 0x140afd504: imul rsi, rdx
    rsi = t29;

    // 0x140afd508: mov rcx, rsi
    rcx = v3330;

    // 0x140afd50b: shr rcx, 0x3c
    rcx = t30;

    // 0x140afd50f: mov rdi, rsi
    rdi = v3330;

    // 0x140afd512: shr rdi, 0x20
    rdi = t31;

    // 0x140afd516: shr rdi, cl
    rdi = t32;

    // 0x140afd519: xor rdi, rsi
    rdi = t33;

    // 0x140afd51c: imul rdi, rdx
    rdi = t34;

    // 0x140afd520: xor rdi, r10
    rdi = t35;

    // 0x140afd534: sete dl
    rdx = t36;

    // 0x140afd53b: setne sil
    rsi = t37;

    // 0x140afd53f: mov r15, rsi
    r15 = v3414;

    // 0x140afd549: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140afd558: mov rdi, rcx
    rdi = v3429;

    // 0x140afd55b: mov r9, rcx
    r9 = v3429;

    // 0x140afd55e: xor rdi, rsi
    rdi = t38;

    // 0x140afd561: imul rdi, rsi
    rdi = t39;

    // 0x140afd565: mov rcx, rdi
    rcx = v3444;

    // 0x140afd568: shr rcx, 0x3c
    rcx = t40;

    // 0x140afd56c: mov rdx, rdi
    rdx = v3444;

    // 0x140afd56f: shr rdx, 0x20
    rdx = t41;

    // 0x140afd573: shr rdx, cl
    rdx = t42;

    // 0x140afd576: xor rdx, rdi
    rdx = t43;

    // 0x140afd583: mov r8, r9
    r8 = v3435;

    // 0x140afd586: xor r8, rdi
    r8 = t44;

    // 0x140afd589: imul r8, rdi
    r8 = t45;

    // 0x140afd58d: mov rcx, r8
    rcx = v3491;

    // 0x140afd590: shr rcx, 0x3c
    rcx = t46;

    // 0x140afd594: mov r10, r8
    r10 = v3491;

    // 0x140afd597: shr r10, 0x20
    r10 = t47;

    // 0x140afd59b: shr r10, cl
    r10 = t48;

    // 0x140afd59e: imul rdx, rsi
    rdx = t49;

    // 0x140afd5a2: xor r10, r8
    r10 = t50;

    // 0x140afd5a5: imul r10, rdi
    r10 = t51;

    // 0x140afd5a9: xor rdx, r10
    rdx = t52;

    // 0x140afd5b6: mov rdi, r9
    rdi = v3435;

    // 0x140afd5c0: xor rdi, rsi
    rdi = t53;

    // 0x140afd5c3: imul rdi, rsi
    rdi = t54;

    // 0x140afd5c7: mov rcx, rdi
    rcx = v3564;

    // 0x140afd5ca: shr rcx, 0x3c
    rcx = t55;

    // 0x140afd5ce: mov r8, rdi
    r8 = v3564;

    // 0x140afd5d1: shr r8, 0x20
    r8 = t56;

    // 0x140afd5d5: shr r8, cl
    r8 = t57;

    // 0x140afd5e2: xor rcx, rdx
    rcx = t58;

    // 0x140afd5e5: xor r8, rdi
    r8 = t59;

    // 0x140afd5e8: imul r8, rsi
    r8 = t60;

    // 0x140afd5ec: xor r8, r10
    r8 = t61;

    // 0x140afd600: xor rsi, r8
    rsi = t62;

    // 0x140afd603: or rsi, rcx
    rsi = t63;

    // 0x140afd610: mov rdi, r9
    rdi = v3435;

    // 0x140afd613: xor rdi, rdx
    rdi = t64;

    // 0x140afd616: imul rdi, rdx
    rdi = t65;

    // 0x140afd61a: mov rcx, rdi
    rcx = v3658;

    // 0x140afd61d: shr rcx, 0x3c
    rcx = t66;

    // 0x140afd621: mov r8, rdi
    r8 = v3658;

    // 0x140afd624: shr r8, 0x20
    r8 = t67;

    // 0x140afd628: shr r8, cl
    r8 = t68;

    // 0x140afd62b: xor r8, rdi
    r8 = t69;

    // 0x140afd62e: imul r8, rdx
    r8 = t70;

    // 0x140afd632: xor r8, r10
    r8 = t71;

    // 0x140afd63f: xor rcx, r8
    rcx = t72;

    // 0x140afd64e: or rcx, rsi
    rcx = t73;

    // 0x140afd651: sete dil
    rdi = t74;

    // 0x140afd655: mov r10, rdi
    r10 = v3748;

    // 0x140afd658: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140afd66a: mov rdi, rax
    rdi = v3752;

    // 0x140afd66d: xor rdi, rsi
    rdi = t75;

    // 0x140afd670: imul rdi, rsi
    rdi = t76;

    // 0x140afd674: mov rcx, rdi
    rcx = v3765;

    // 0x140afd677: shr rcx, 0x3c
    rcx = t77;

    // 0x140afd67b: mov r8, rdi
    r8 = v3765;

    // 0x140afd67e: shr r8, 0x20
    r8 = t78;

    // 0x140afd682: shr r8, cl
    r8 = t79;

    // 0x140afd685: xor r8, rdi
    r8 = t80;

    // 0x140afd692: mov r9, rax
    r9 = v3752;

    // 0x140afd695: xor r9, rdx
    r9 = t81;

    // 0x140afd698: imul r9, rdx
    r9 = t82;

    // 0x140afd69c: mov rcx, r9
    rcx = v3812;

    // 0x140afd69f: shr rcx, 0x3c
    rcx = t83;

    // 0x140afd6a3: mov rdi, r9
    rdi = v3812;

    // 0x140afd6a6: shr rdi, 0x20
    rdi = t84;

    // 0x140afd6aa: shr rdi, cl
    rdi = t85;

    // 0x140afd6ad: imul r8, rsi
    r8 = t86;

    // 0x140afd6b1: xor rdi, r9
    rdi = t87;

    // 0x140afd6b4: imul rdi, rdx
    rdi = t88;

    // 0x140afd6b8: xor rdi, r8
    rdi = t89;

    // 0x140afd6bb: mov rdx, r8
    rdx = v3841;

    // 0x140afd6c8: mov r8, rax
    r8 = v3752;

    // 0x140afd6d2: xor r8, rsi
    r8 = t90;

    // 0x140afd6d5: imul r8, rsi
    r8 = t91;

    // 0x140afd6d9: mov rcx, r8
    rcx = v3887;

    // 0x140afd6dc: shr rcx, 0x3c
    rcx = t92;

    // 0x140afd6e0: mov r9, r8
    r9 = v3887;

    // 0x140afd6e3: shr r9, 0x20
    r9 = t93;

    // 0x140afd6e7: shr r9, cl
    r9 = t94;

    // 0x140afd6f4: xor rcx, rdi
    rcx = t95;

    // 0x140afd6f7: xor r9, r8
    r9 = t96;

    // 0x140afd6fa: imul r9, rsi
    r9 = t97;

    // 0x140afd705: xor r9, rdx
    r9 = t98;

    // 0x140afd712: xor rsi, r9
    rsi = t99;

    // 0x140afd715: or rsi, rcx
    rsi = t100;

    // 0x140afd722: xor rax, rdi
    rax = t101;

    // 0x140afd725: imul rax, rdi
    rax = t102;

    // 0x140afd729: mov rcx, rax
    rcx = v3979;

    // 0x140afd72c: shr rcx, 0x3c
    rcx = t103;

    // 0x140afd730: mov r9, rax
    r9 = v3979;

    // 0x140afd733: shr r9, 0x20
    r9 = t104;

    // 0x140afd737: shr r9, cl
    r9 = t105;

    // 0x140afd73a: xor r9, rax
    r9 = t106;

    // 0x140afd73d: imul r9, rdi
    r9 = t107;

    // 0x140afd741: xor r9, rdx
    r9 = t108;

    // 0x140afd74e: xor rdi, r9
    rdi = t109;

    // 0x140afd751: and r10d, ebx
    r10 = t110;

    // 0x140afd758: mov rax, qword ptr [rbp - 0x20]
    rax = v3037;

    // 0x140afd764: or rdi, rsi
    rdi = t111;

    // 0x140afd767: sete r8b
    r8 = t112;

    // 0x140afd76b: mov rsi, r15
    rsi = v3416;

    // 0x140afd76e: or rsi, qword ptr [rbp - 0xa8]
    rsi = v4081;

    // 0x140afd775: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3186;

    // 0x140afd77c: or rdi, rsi
    rdi = t113;

    // 0x140afd77f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3306;

    // 0x140afd786: or rsi, rdi
    rsi = t114;

    // 0x140afd798: mov rdi, r10
    rdi = v4036;

    // 0x140afd79b: or rdi, rax
    rdi = t115;

    // 0x140afd7ac: mov rdx, rdi
    rdx = v4141;

    // 0x140afd7af: or rdx, rax
    rdx = v4172;

    // 0x140afd7b9: or rsi, r8
    rsi = v4101;

    // 0x140afd7bc: or rsi, rdx
    rsi = t116;

    // 0x140afd7c9: imul rcx, rsi
    rcx = t117;

    // 0x140afd7d7: add rdx, rcx
    rdx = t118;

    // 0x140afd7ea: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140afd7f5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140afd801: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140afd80d: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140afd819: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140afd828: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140afd837: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140afd855: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140afd864: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140afd873: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x140afd882: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x140afd8a0: mov rax, qword ptr [rbp - 0x18]
    rax = v2982;

    // 0x140afd8af: mov r10, rax
    r10 = v4408;

    // 0x140afd8d3: or r10, rax
    r10 = v4440;

    // 0x140afd8fb: mov rax, r15
    rax = v4507;

    // 0x140afd901: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2891;

    // 0x140afd905: imul rax, rdx
    rax = v4511;

    // 0x140afd948: mov rcx, rbx
    rcx = v4597;

    // 0x140afd94e: lea r9, [rbx + rax]
    r9 = v4597;

    // 0x140afd973: mov r11, rbx
    r11 = v4656;

    // 0x140afd97d: mov rcx, r11
    rcx = v4674;

    // 0x140afd984: mov r13, r11
    r13 = v4674;

    // 0x140afd99f: mov rdi, rbx
    rdi = v4656;

    // 0x140afd9a9: mov rcx, rdi
    rcx = v4725;

    // 0x140afd9b0: mov r11, rdi
    r11 = v4725;

    // 0x140afd9f0: mov rdi, rbx
    rdi = v4656;

    // 0x140afd9fa: mov rcx, rdi
    rcx = v4824;

    // 0x140afda01: mov r11, rdi
    r11 = v4824;

    // 0x140afda45: mov rdi, rbx
    rdi = v4656;

    // 0x140afda4f: mov rcx, rdi
    rcx = v4935;

    // 0x140afda56: mov r11, rdi
    r11 = v4935;

    // 0x140afda9b: mov rax, r15
    rax = v5036;

    // 0x140afda9e: sub rax, rsi
    rax = v5044;

    // 0x140afdaa1: add rsi, r14
    rsi = v4527;

    // 0x140afdaa4: imul rax, rdx
    rax = v5046;

    // 0x140afdaa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4408;

    // 0x140afdacf: mov r8, rbx
    r8 = v4656;

    // 0x140afdad9: mov rcx, r8
    rcx = v5107;

    // 0x140afdae0: mov rax, r8
    rax = v5107;

    // 0x140afdb08: mov r8, rbx
    r8 = v4656;

    // 0x140afdb12: mov rcx, r8
    rcx = v5168;

    // 0x140afdb19: mov r11, r8
    r11 = v5168;

    // 0x140afdb4b: mov rax, r15
    rax = v5036;

    // 0x140afdb4e: sub rax, rsi
    rax = v5238;

    // 0x140afdb51: add rsi, r14
    rsi = v4527;

    // 0x140afdb54: imul rax, rdx
    rax = v5240;

    // 0x140afdb58: mov r9, rdx
    r9 = v4519;

    // 0x140afdb5b: mov rdi, rcx
    rdi = v5226;

    // 0x140afdb6b: mov r11, qword ptr [rbp - 0x10]
    r11 = v2831;

    // 0x140afdb96: mov rax, r15
    rax = v5036;

    // 0x140afdb99: sub rax, r10
    rax = v5351;

    // 0x140afdb9c: add r10, r14
    r10 = v4527;

    // 0x140afdb9f: imul rax, r9
    rax = v5353;

    // 0x140afdba3: mov r11, qword ptr [rbp - 0x40]
    r11 = v4561;

    // 0x140afdbbc: mov r10, r8
    r10 = v5385;

    // 0x140afdbbf: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2982;

    // 0x140afdbca: mov rax, r15
    rax = v5036;

    // 0x140afdbcd: sub rax, rcx
    rax = v5420;

    // 0x140afdbd0: mov rdi, rcx
    rdi = v5416;

    // 0x140afdbd3: mov rcx, rax
    rcx = v5422;

    // 0x140afdbd6: imul rcx, r9
    rcx = v5432;

    // 0x140afdbda: mov r8, r9
    r8 = v5260;

    // 0x140afdbe7: mov r9, qword ptr [rbp - 0x50]
    r9 = v2833;

    // 0x140afdbf2: sub rdx, rdi
    rdx = v5451;

    // 0x140afdc05: lea rdx, [rdi + r14]
    rdx = v4527;

    // 0x140afdc0f: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3018;

    // 0x140afdc13: imul rsi, rdi
    rsi = v5477;

    // 0x140afdc1d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4302;

    // 0x140afdc34: imul rsi, rdi
    rsi = v5537;

    // 0x140afdc38: mov r11, rdi
    r11 = v5503;

    // 0x140afdc3e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3037;

    // 0x140afdc57: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2831;

    // 0x140afdc72: mov rax, r15
    rax = v5036;

    // 0x140afdc75: sub rax, rdx
    rax = v5617;

    // 0x140afdc78: mov rsi, rax
    rsi = v5619;

    // 0x140afdc7b: imul rsi, r8
    rsi = v5627;

    // 0x140afdc8f: sub rdi, rdx
    rdi = v5642;

    // 0x140afdca2: add rdx, r14
    rdx = v4527;

    // 0x140afdcab: imul r8, r11
    r8 = v5668;

    // 0x140afdcb5: mov r8, r10
    r8 = v5559;

    // 0x140afdcf1: mov rcx, r15
    rcx = v5036;

    // 0x140afdcf4: sub rcx, rax
    rcx = v5776;

    // 0x140afdcf7: mov rsi, rcx
    rsi = v5778;

    // 0x140afdcfa: mov r10, qword ptr [rbp - 0x30]
    r10 = v2891;

    // 0x140afdcfe: imul rsi, r10
    rsi = v5786;

    // 0x140afdd02: sub rdx, rax
    rdx = v5764;

    // 0x140afdd15: add rax, r14
    rax = v4527;

    // 0x140afdd1e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3018;

    // 0x140afdd22: imul rdi, rsi
    rdi = v5812;

    // 0x140afdd45: mov rdx, qword ptr [rbp - 8]
    rdx = v4540;

    // 0x140afdd74: add r14, rcx
    r14 = v4527;

    // 0x140afdd77: sub r15, rcx
    r15 = v5036;

    // 0x140afdd7a: sub rax, rcx
    rax = v5921;

    // 0x140afdd7d: mov rcx, r15
    rcx = v5952;

    // 0x140afdd80: imul rcx, r10
    rcx = v5968;

    // 0x140afdd9a: imul rdx, rsi
    rdx = v5984;

    // 0x140afddd2: imul rdx, rsi
    rdx = v6060;

    // 0x140afddff: mov rcx, rbx
    rcx = v6118;

    // 0x140afde06: mov rdx, rbx
    rdx = v6118;

    // 0x140afde2e: mov r14, r9
    r14 = v5442;

    // 0x140afde31: mov rdx, r10
    rdx = v5788;

    // 0x140afde44: sub rdi, rax
    rdi = v6203;

    // 0x140afde47: imul rdi, rcx
    rdi = v6205;

    // 0x140afde4b: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3288;

    // 0x140afde52: or rcx, qword ptr [rbp - 0x48]
    rcx = t119;

    // 0x140afde56: sete cl
    rcx = t120;

    // 0x140afde59: and dl, cl
    rdx = t121;

    // 0x140afde5b: movzx ecx, dl
    rcx = t122;

    // 0x140afde5e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3401;

    // 0x140afde62: and esi, ecx
    rsi = t123;

    // 0x140afde72: mov r8, qword ptr [rbp - 0x130]
    r8 = v2906;

    // 0x140afde79: xor r8, rdx
    r8 = t124;

    // 0x140afde7c: imul r8, rdx
    r8 = t125;

    // 0x140afde80: mov rcx, r8
    rcx = v6271;

    // 0x140afde83: shr rcx, 0x3c
    rcx = t126;

    // 0x140afde87: mov r9, r8
    r9 = v6271;

    // 0x140afde8a: shr r9, 0x20
    r9 = t127;

    // 0x140afde8e: shr r9, cl
    r9 = t128;

    // 0x140afde91: xor r9, r8
    r9 = t129;

    // 0x140afde94: imul r9, rdx
    r9 = t130;

    // 0x140afde98: xor r9, qword ptr [rbp - 0x128]
    r9 = t131;

    // 0x140afdea3: add rdi, rax
    rdi = v6213;

    // 0x140afdea6: mov rax, r9
    rax = v6311;

    // 0x140afdea9: sub rax, rdi
    rax = t132;

    // 0x140afdeb6: add r8, rax
    r8 = t133;

    // 0x140afdeb9: imul r8, rsi
    r8 = t134;

    // 0x140afdec7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3435;

    // 0x140afdece: xor rdx, rax
    rdx = t135;

    // 0x140afded1: imul rdx, rax
    rdx = t136;

    // 0x140afded5: mov rcx, rdx
    rcx = v6372;

    // 0x140afded8: shr rcx, 0x3c
    rcx = t137;

    // 0x140afdedc: mov rsi, rdx
    rsi = v6372;

    // 0x140afdedf: shr rsi, 0x20
    rsi = t138;

    // 0x140afdee3: shr rsi, cl
    rsi = t139;

    // 0x140afdee6: add r8, rdi
    r8 = t140;

    // 0x140afdee9: xor rsi, rdx
    rsi = t141;

    // 0x140afdeec: imul rsi, rax
    rsi = t142;

    // 0x140afdef0: xor rsi, qword ptr [rbp - 0x100]
    rsi = t143;

    // 0x140afdf05: sub rax, r8
    rax = t144;

    // 0x140afdf08: mov r13, qword ptr [rbp - 0x68]
    r13 = v4126;

    // 0x140afdf0c: imul rax, r13
    rax = v6440;

    // 0x140afdf10: mov rcx, rsi
    rcx = v6420;

    // 0x140afdf13: sub rcx, r8
    rcx = t145;

    // 0x140afdf16: sub rcx, rax
    rcx = t146;

    // 0x140afdf23: add r9, rcx
    r9 = t147;

    // 0x140afdf30: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3752;

    // 0x140afdf37: xor rsi, rdx
    rsi = t148;

    // 0x140afdf3a: imul rsi, rdx
    rsi = t149;

    // 0x140afdf3e: mov rcx, rsi
    rcx = v6493;

    // 0x140afdf41: shr rcx, 0x3c
    rcx = t150;

    // 0x140afdf45: mov rdi, rsi
    rdi = v6493;

    // 0x140afdf48: shr rdi, 0x20
    rdi = t151;

    // 0x140afdf4c: shr rdi, cl
    rdi = t152;

    // 0x140afdf4f: xor rdi, rsi
    rdi = t153;

    // 0x140afdf52: imul rdi, rdx
    rdi = t154;

    // 0x140afdf56: xor rdi, qword ptr [rbp - 0xc8]
    rdi = t155;

    // 0x140afdf61: mov r15, qword ptr [rbp - 0x70]
    r15 = v4036;

    // 0x140afdf65: imul r9, r15
    r9 = t156;

    // 0x140afdf69: lea rcx, [rax + r9]
    rcx = t157;

    // 0x140afdf6d: add rcx, r8
    rcx = t158;

    // 0x140afdf70: mov rdx, rdi
    rdx = v6533;

    // 0x140afdf73: sub rdx, r8
    rdx = t159;

    // 0x140afdf76: sub rdx, rax
    rdx = t160;

    // 0x140afdf79: sub rdx, r9
    rdx = t161;

    // 0x140afdf86: sub rax, rcx
    rax = t162;

    // 0x140afdf89: mov r8, qword ptr [rbp - 0x78]
    r8 = v4159;

    // 0x140afdf91: sub rdx, rax
    rdx = v6585;

    // 0x140afdf9e: add rsi, rdx
    rsi = t163;

    // 0x140afdfa1: add rcx, qword ptr [rbp - 0xc0]
    rcx = t164;

    // 0x140afdfa8: add rcx, rax
    rcx = v6627;

    // 0x140afdfb5: add rbx, rcx
    rbx = t165;

    // 0x140afdfb8: mov r12, qword ptr [rbp - 0x80]
    r12 = v4108;

    // 0x140afdfc0: add rbx, rsi
    rbx = v6645;

    // 0x140afdfd1: mov rdi, r14
    rdi = v6181;

    // 0x140afdfdf: mov r14, r11
    r14 = v5726;

    // 0x140afdff2: add r14, r9
    r14 = v6717;

    // 0x140afdffd: add r10, r14
    r10 = v6682;

    // 0x140afe00a: mov rax, qword ptr [rbp - 0xe8]
    rax = v4250;

    // 0x140afe011: imul rdx, rax
    rdx = t166;

    // 0x140afe01d: mov rsi, r11
    rsi = v5726;

    // 0x140afe023: sub rax, r10
    rax = t167;

    // 0x140afe030: add rax, rcx
    rax = t168;

    // 0x140afe033: add rsi, r9
    rsi = v6717;

    // 0x140afe036: add rdx, r9
    rdx = t169;

    // 0x140afe039: mov r9, qword ptr [rbp - 0x38]
    r9 = v6242;

    // 0x140afe03d: or r9, qword ptr [rbp - 8]
    r9 = t170;

    // 0x140afe041: mov rcx, r9
    rcx = v6815;

    // 0x140afe044: imul rcx, rax
    rcx = t171;

    // 0x140afe048: sub rsi, rcx
    rsi = t172;

    // 0x140afe04b: sub rsi, r14
    rsi = v6828;

    // 0x140afe04e: sub rdx, rcx
    rdx = t173;

    // 0x140afe051: sub rdx, r14
    rdx = v6844;

    // 0x140afe054: sub rax, rcx
    rax = t174;

    // 0x140afe057: add rcx, r10
    rcx = t175;

    // 0x140afe05a: imul rsi, r13
    rsi = v6836;

    // 0x140afe05e: sub rax, rsi
    rax = t176;

    // 0x140afe061: sub rdx, rsi
    rdx = t177;

    // 0x140afe064: add rcx, rsi
    rcx = t178;

    // 0x140afe067: imul rax, r15
    rax = t179;

    // 0x140afe06b: sub rdx, rax
    rdx = t180;

    // 0x140afe06e: add rcx, rax
    rcx = t181;

    // 0x140afe07b: add rax, rcx
    rax = t182;

    // 0x140afe07e: mov rcx, r12
    rcx = v6653;

    // 0x140afe081: or rcx, r8
    rcx = v6603;

    // 0x140afe088: mov r10, rcx
    r10 = v6936;

    // 0x140afe08b: add rax, rdx
    rax = v6926;

    // 0x140afe08e: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140afe09e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3186;

    // 0x140afe0a5: or dl, byte ptr [rbp - 0x110]
    rdx = t183;

    // 0x140afe0af: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2861;

    // 0x140afe0b8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3306;

    // 0x140afe0bf: or sil, cl
    rsi = t27;

    // 0x140afe0c2: or sil, dl
    rsi = t184;

    // 0x140afe0c5: movzx edx, sil
    rdx = t185;

    // 0x140afe0cc: and edx, eax
    rdx = t186;

    // 0x140afe0d4: mov rax, qword ptr [rbp - 0xb8]
    rax = v3435;

    // 0x140afe0db: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4263;

    // 0x140afe0e2: sub rax, rcx
    rax = t187;

    // 0x140afe0e5: mov r13, qword ptr [rbp - 0x120]
    r13 = v4141;

    // 0x140afe0ec: or rdx, r13
    rdx = v7059;

    // 0x140afe0ef: imul rdx, rax
    rdx = t188;

    // 0x140afe0fd: imul rax, rcx
    rax = t189;

    // 0x140afe101: lea rsi, [rdx + rcx]
    rsi = t190;

    // 0x140afe105: sub rax, rdx
    rax = t191;

    // 0x140afe108: mov rdx, r10
    rdx = v6947;

    // 0x140afe113: add rax, rsi
    rax = v7078;

    // 0x140afe11b: mov rax, r11
    rax = v5726;

    // 0x140afe11e: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4341;

    // 0x140afe125: or rax, rdi
    rax = v7126;

    // 0x140afe128: lea r14, [r11 + rdi]
    r14 = v7126;

    // 0x140afe12c: mov r10, r14
    r10 = v7135;

    // 0x140afe12f: sub r10, rax
    r10 = t192;

    // 0x140afe13c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4276;

    // 0x140afe148: add rax, rcx
    rax = v7149;

    // 0x140afe14b: mov rdx, r11
    rdx = v5726;

    // 0x140afe15b: mov rsi, r14
    rsi = v7135;

    // 0x140afe15e: and rsi, r8
    rsi = t193;

    // 0x140afe161: mov r15, r11
    r15 = v5726;

    // 0x140afe168: mov rbx, rdi
    rbx = v7126;

    // 0x140afe16b: shr rbx, 0x2a
    rbx = t194;

    // 0x140afe172: or ecx, ebx
    rcx = t195;

    // 0x140afe177: adc r15d, ebx
    r15 = t196;

    // 0x140afe17a: and r8, r10
    r8 = t197;

    // 0x140afe180: sbb r15d, ecx
    r15 = t198;

    // 0x140afe18b: shl r15, 0x2a
    r15 = t199;

    // 0x140afe18f: or r15, r8
    r15 = t200;

    // 0x140afe192: mov rax, qword ptr [rbp - 0xf8]
    rax = v4796;

    // 0x140afe199: or rax, r9
    rax = t201;

    // 0x140afe19c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4895;

    // 0x140afe1aa: or r8, rax
    r8 = t202;

    // 0x140afe1ad: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4289;

    // 0x140afe1b4: sub rsi, r15
    rsi = t203;

    // 0x140afe1b7: imul r8, rsi
    r8 = t204;

    // 0x140afe1c5: mov rcx, r11
    rcx = v5726;

    // 0x140afe1cb: and r14, rax
    r14 = t205;

    // 0x140afe1d2: shr rdi, 0x24
    rdi = t206;

    // 0x140afe1d9: or edx, edi
    rdx = t207;

    // 0x140afe1de: adc r11d, edi
    r11 = t208;

    // 0x140afe1e1: and r10, rax
    r10 = t209;

    // 0x140afe1e7: sbb r11d, edx
    r11 = t210;

    // 0x140afe1ea: shl r11, 0x24
    r11 = t211;

    // 0x140afe1ee: or r11, r10
    r11 = t212;

    // 0x140afe1f1: sub r11, r15
    r11 = t213;

    // 0x140afe1f4: lea rax, [r8 + r15]
    rax = t214;

    // 0x140afe1f8: sub r11, r8
    r11 = t215;

    // 0x140afe1fb: mov rcx, rsi
    rcx = v7308;

    // 0x140afe1fe: sub rcx, r8
    rcx = t216;

    // 0x140afe201: mov rdi, r13
    rdi = v7059;

    // 0x140afe204: imul r11, r13
    r11 = t217;

    // 0x140afe208: add rax, r11
    rax = t218;

    // 0x140afe20b: sub rcx, r11
    rcx = t219;

    // 0x140afe20e: mov r11, qword ptr [rbp - 0x18]
    r11 = v6947;

    // 0x140afe216: add rcx, rax
    rcx = v7451;

    // 0x140afe221: mov r9, qword ptr [rbp - 0x148]
    r9 = v4393;

    // 0x140afe230: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4302;

    // 0x140afe237: mov rcx, rsi
    rcx = v7508;

    // 0x140afe23a: mov rax, qword ptr [rbp - 0x150]
    rax = v4367;

    // 0x140afe244: imul rcx, r9
    rcx = v7514;

    // 0x140afe259: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4408;

    // 0x140afe260: sub rax, rdx
    rax = v7536;

    // 0x140afe263: mov r14, qword ptr [rbp - 8]
    r14 = v6185;

    // 0x140afe26b: add rax, rdx
    rax = v7540;

    // 0x140afe28a: sub rdx, rax
    rdx = v7566;

    // 0x140afe28d: mov r13, qword ptr [rbp - 0x38]
    r13 = v6242;

    // 0x140afe295: sub rsi, rax
    rsi = v7508;

    // 0x140afe298: sub rcx, rax
    rcx = v7572;

    // 0x140afe29b: add rax, rdx
    rax = v7586;

    // 0x140afe29e: sub rsi, rdx
    rsi = v7590;

    // 0x140afe2a1: sub rcx, rdx
    rcx = v7598;

    // 0x140afe2a8: add rax, rsi
    rax = v7630;

    // 0x140afe2ab: sub rcx, rsi
    rcx = v7622;

    // 0x140afe2b2: add rcx, rax
    rcx = v7634;

    // 0x140afe2c7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2831;

    // 0x140afe2cf: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4315;

    // 0x140afe2d6: sub rcx, rsi
    rcx = t220;

    // 0x140afe2e3: add rax, rcx
    rax = t221;

    // 0x140afe2e6: imul rax, r14
    rax = v7693;

    // 0x140afe2ea: add rsi, rax
    rsi = t222;

    // 0x140afe2fb: sub rcx, rsi
    rcx = t223;

    // 0x140afe308: add rdx, rcx
    rdx = t224;

    // 0x140afe315: mov r8, qword ptr [rbp - 0x50]
    r8 = v2833;

    // 0x140afe31c: mov r10, qword ptr [rbp - 0x58]
    r10 = v4276;

    // 0x140afe320: sub r10, rsi
    r10 = t225;

    // 0x140afe323: add r10, rcx
    r10 = t226;

    // 0x140afe326: imul rdx, r13
    rdx = t227;

    // 0x140afe32a: sub r10, rdx
    r10 = t228;

    // 0x140afe337: add rcx, r10
    rcx = t229;

    // 0x140afe33a: add rsi, rdx
    rsi = t230;

    // 0x140afe33d: add rdx, rax
    rdx = t231;

    // 0x140afe340: imul rcx, rdi
    rcx = t232;

    // 0x140afe344: add rsi, rcx
    rsi = t233;

    // 0x140afe347: add rdx, rcx
    rdx = t234;

    // 0x140afe34a: neg rdx
    rdx = t235;

    // 0x140afe351: add rdx, rsi
    rdx = v7808;

    // 0x140afe369: mov rdx, qword ptr [rbp - 0x160]
    rdx = v4328;

    // 0x140afe370: sub rax, rdx
    rax = v7857;

    // 0x140afe380: imul rcx, r14
    rcx = v7876;

    // 0x140afe384: add rdx, rcx
    rdx = v7884;

    // 0x140afe394: imul rax, r13
    rax = t236;

    // 0x140afe398: add rdx, rax
    rdx = t237;

    // 0x140afe39b: add rax, rcx
    rax = t238;

    // 0x140afe39e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4174;

    // 0x140afe3a5: mov r15, qword ptr [rbp - 0x80]
    r15 = v4108;

    // 0x140afe3a9: or rcx, r15
    rcx = v7926;

    // 0x140afe3ac: neg rax
    rax = t239;

    // 0x140afe3af: imul rax, rcx
    rax = t240;

    // 0x140afe3b3: add rax, rdx
    rax = t241;

    // 0x140afe3be: mov rax, qword ptr [rbp - 0x180]
    rax = v4222;

    // 0x140afe3cd: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4354;

    // 0x140afe3d4: mov rcx, rdx
    rcx = v7981;

    // 0x140afe3d7: mov rax, qword ptr [rbp - 0x168]
    rax = v4380;

    // 0x140afe3de: sub rcx, rax
    rcx = t242;

    // 0x140afe3e1: imul rcx, r9
    rcx = v7987;

    // 0x140afe3e5: add rcx, rax
    rcx = t243;

    // 0x140afe3f2: imul rax, rcx
    rax = t244;

    // 0x140afe400: imul r9, rcx
    r9 = t245;

    // 0x140afe404: mov r8, qword ptr [rbp - 0x40]
    r8 = v5870;

    // 0x140afe408: sub r8, rdx
    r8 = t246;

    // 0x140afe40b: mov r11, rdx
    r11 = v7981;

    // 0x140afe418: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5025;

    // 0x140afe435: add rdx, rcx
    rdx = v7981;

    // 0x140afe438: sub rax, rdx
    rax = t247;

    // 0x140afe43b: imul rax, r14
    rax = v8057;

    // 0x140afe43f: add rcx, rax
    rcx = v8065;

    // 0x140afe442: sub r9, rcx
    r9 = t248;

    // 0x140afe445: sub r9, r11
    r9 = t249;

    // 0x140afe448: imul r9, r13
    r9 = t250;

    // 0x140afe44c: mov rsi, r8
    rsi = v8021;

    // 0x140afe44f: sub rsi, rcx
    rsi = t251;

    // 0x140afe452: sub rsi, r9
    rsi = t252;

    // 0x140afe455: imul rsi, rdi
    rsi = t253;

    // 0x140afe459: mov rdi, rsi
    rdi = v8115;

    // 0x140afe466: imul rsi, r11
    rsi = t254;

    // 0x140afe46a: sub rsi, rcx
    rsi = t255;

    // 0x140afe46d: add rax, rdx
    rax = t256;

    // 0x140afe470: sub rsi, r9
    rsi = t257;

    // 0x140afe473: add rax, r9
    rax = t258;

    // 0x140afe476: sub rsi, rdi
    rsi = t259;

    // 0x140afe479: add rax, rdi
    rax = t260;

    // 0x140afe47c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6947;

    // 0x140afe484: add rax, rsi
    rax = v8167;

    // 0x140afe48f: mov r11, qword ptr [rbp - 0x188]
    r11 = v2910;

    // 0x140afe496: mov rcx, r11
    rcx = v8200;

    // 0x140afe499: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4237;

    // 0x140afe4b0: imul rax, r14
    rax = v8216;

    // 0x140afe4c4: imul rdx, r13
    rdx = t261;

    // 0x140afe4c8: sub rcx, rdx
    rcx = t262;

    // 0x140afe4d5: add rsi, rcx
    rsi = t263;

    // 0x140afe4d8: mov r14, qword ptr [rbp - 0x70]
    r14 = v4036;

    // 0x140afe4dc: imul rsi, r14
    rsi = t264;

    // 0x140afe4e3: sub r11, rdx
    r11 = t265;

    // 0x140afe4e6: mov rcx, r11
    rcx = v8282;

    // 0x140afe4e9: sub rcx, rsi
    rcx = t266;

    // 0x140afe4f6: add r9, rcx
    r9 = t267;

    // 0x140afe4fe: add r11, qword ptr [rbp - 0x20]
    r11 = t268;

    // 0x140afe502: sub r11, rsi
    r11 = t269;

    // 0x140afe505: sub r11, r9
    r11 = v8322;

    // 0x140afe512: add rcx, r11
    rcx = t270;

    // 0x140afe519: mov r11, rdi
    r11 = v8204;

    // 0x140afe51c: mov r15, qword ptr [rbp - 0x10]
    r15 = v2831;

    // 0x140afe526: add rax, rdx
    rax = t271;

    // 0x140afe529: add rax, rsi
    rax = t272;

    // 0x140afe52c: add rax, r9
    rax = v8380;

    // 0x140afe539: add rdx, rax
    rdx = t273;

    // 0x140afe53c: add rdx, rcx
    rdx = v8398;

    // 0x140afe547: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6420;

    // 0x140afe54b: add rcx, r11
    rcx = t274;

    // 0x140afe558: add rax, rcx
    rax = t275;

    // 0x140afe565: imul rcx, r13
    rcx = t276;

    // 0x140afe569: add rax, rcx
    rax = t277;

    // 0x140afe576: imul rcx, r13
    rcx = t278;

    // 0x140afe584: add rdx, rcx
    rdx = t279;

    // 0x140afe587: imul rax, r14
    rax = t280;

    // 0x140afe58b: add rdx, rax
    rdx = t281;

    // 0x140afe5a0: imul rax, r13
    rax = t282;

    // 0x140afe5ae: add rcx, rax
    rcx = t283;

    // 0x140afe5c3: add rax, qword ptr [rbp - 0x30]
    rax = t284;

    // 0x140afe5d4: imul rax, r13
    rax = t285;

    // 0x140afe5d8: add rcx, rax
    rcx = t286;

    // 0x140afe5ed: add rax, rbx
    rax = v8568;

    // 0x140afe5f0: imul rax, qword ptr [rbp - 8]
    rax = v8570;

    // 0x140afe605: imul rdx, r13
    rdx = t287;

    // 0x140afe609: sub rbx, rdx
    rbx = t288;

    // 0x140afe616: add rcx, rbx
    rcx = t289;

    // 0x140afe619: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8614;

    // 0x140afe61e: sub rbx, rcx
    rbx = t290;

    // 0x140afe62b: add rsi, rbx
    rsi = t291;

    // 0x140afe62e: imul rsi, r14
    rsi = t292;

    // 0x140afe632: sub rbx, rsi
    rbx = t293;

    // 0x140afe63f: add rdi, rbx
    rdi = t294;

    // 0x140afe646: add r10, r15
    r10 = v8354;

    // 0x140afe64c: add r10, rdx
    r10 = t295;

    // 0x140afe64f: add r10, rcx
    r10 = t296;

    // 0x140afe652: add r10, rsi
    r10 = t297;

    // 0x140afe655: add r10, rdi
    r10 = v8702;

    // 0x140afe662: add rax, r10
    rax = t298;

    // 0x140afe665: add rax, qword ptr [rbp - 0x48]
    rax = t299;

    // 0x140afe670: pop rbp
    rbp = v2057;

    // 0x1404291af: mov rsp, r12
    rsp = v6957;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6949;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7105;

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
    r9 = v7473;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7654;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7836;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7949;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7968;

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
    rdx = v8181;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8768;

    // 0x14014ff7b: mov rax, rcx
    rax = v8762;

    // 0x14014ff88: mov r10, rsi
    r10 = v8896;

    // 0x14014ff8b: imul r10, r8
    r10 = t300;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8904;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t301;

    // 0x14014ff96: mov rcx, r10
    rcx = v8904;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t302;

    // 0x14014ff9d: shr rbx, cl
    rbx = t303;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8818;

    // 0x14014ffa3: xor rbx, r10
    rbx = t304;

    // 0x14014ffa6: imul rbx, r8
    rbx = t305;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t306;

    // 0x14014ffad: shl rax, 0x30
    rax = t307;

    // 0x14014ffb1: or rax, r9
    rax = t308;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t309;

    // 0x14014ffc9: neg rcx
    rcx = t310;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t311;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t312;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t313;

    // 0x14014fff8: imul rdx, rbx
    rdx = t314;

    // 0x140150003: sub r9, rdx
    r9 = t315;

    // 0x140150006: mov rdx, rax
    rdx = v8960;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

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

    // 0x140399b49: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14261cb2e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14261cb3c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14261cb4e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14261cb60: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x14261cb75: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140afd352: push rbp
    *(uint8_t*)0x7fff001fee37 = t372;
    *(uint8_t*)0x7fff001fee36 = t373;
    *(uint8_t*)0x7fff001fee35 = t374;
    *(uint8_t*)0x7fff001fee34 = t375;
    *(uint8_t*)0x7fff001fee33 = t376;
    *(uint8_t*)0x7fff001fee32 = t377;
    *(uint8_t*)0x7fff001fee31 = t378;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140afd386: cmp r13, rax
    *(bytes<0>*)<sym> = 0x66e86b566c2f08c9;

    // 0x140afd38c: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2861;

    // 0x140afd39f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x66e86b566c2f08ca;

    // 0x140afd3a8: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2891;

    // 0x140afd3ba: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xfe;
    *(uint8_t*)0x7fff001fecab = 0xbf;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xc2;
    *(uint64_t*)0x7fff001feca8 = v2910;

    // 0x140afd3c8: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint8_t*)0x7fff001fee23 = 0x40;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x3d;
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x140afd3f3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x140afd403: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x36f237132b1e7848;

    // 0x140afd415: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf27f8f2959c41bcc;

    // 0x140afd41b: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3037;

    // 0x140afd489: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t400;
    *(uint8_t*)0x7fff001fedee = t401;
    *(uint8_t*)0x7fff001feded = t402;
    *(uint8_t*)0x7fff001fedec = t403;
    *(uint8_t*)0x7fff001fedeb = t404;
    *(uint8_t*)0x7fff001fedea = t405;
    *(uint8_t*)0x7fff001fede9 = t406;
    *(uint64_t*)0x7fff001fede8 = v3168;

    // 0x140afd490: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3186;

    // 0x140afd4a1: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = t407;
    *(uint8_t*)0x7fff001fed06 = t408;
    *(uint8_t*)0x7fff001fed05 = t409;
    *(uint8_t*)0x7fff001fed04 = t410;
    *(uint8_t*)0x7fff001fed03 = t411;
    *(uint8_t*)0x7fff001fed02 = t412;
    *(uint8_t*)0x7fff001fed01 = t413;
    *(uint64_t*)0x7fff001fed00 = v2906;

    // 0x140afd4cd: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t414;
    *(uint8_t*)0x7fff001fed0e = t415;
    *(uint8_t*)0x7fff001fed0d = t416;
    *(uint8_t*)0x7fff001fed0c = t417;
    *(uint8_t*)0x7fff001fed0b = t418;
    *(uint8_t*)0x7fff001fed0a = t419;
    *(uint8_t*)0x7fff001fed09 = t420;
    *(uint64_t*)0x7fff001fed08 = v3148;

    // 0x140afd4e3: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t421;
    *(uint8_t*)0x7fff001fed1e = t422;
    *(uint8_t*)0x7fff001fed1d = t423;
    *(uint8_t*)0x7fff001fed1c = t424;
    *(uint8_t*)0x7fff001fed1b = t425;
    *(uint8_t*)0x7fff001fed1a = t426;
    *(uint8_t*)0x7fff001fed19 = t427;
    *(uint64_t*)0x7fff001fed18 = v3288;

    // 0x140afd4ed: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3306;

    // 0x140afd531: cmp rdi, rcx
    *(bytes<0>*)<sym> = t428;

    // 0x140afd537: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3401;

    // 0x140afd542: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3414;

    // 0x140afd5b9: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t429;
    *(uint8_t*)0x7fff001fed7e = t430;
    *(uint8_t*)0x7fff001fed7d = t431;
    *(uint8_t*)0x7fff001fed7c = t432;
    *(uint8_t*)0x7fff001fed7b = t433;
    *(uint8_t*)0x7fff001fed7a = t434;
    *(uint8_t*)0x7fff001fed79 = t435;
    *(uint64_t*)0x7fff001fed78 = v3435;

    // 0x140afd5ef: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t436;
    *(uint8_t*)0x7fff001fed36 = t437;
    *(uint8_t*)0x7fff001fed35 = t438;
    *(uint8_t*)0x7fff001fed34 = t439;
    *(uint8_t*)0x7fff001fed33 = t440;
    *(uint8_t*)0x7fff001fed32 = t441;
    *(uint8_t*)0x7fff001fed31 = t442;
    *(uint64_t*)0x7fff001fed30 = v3531;

    // 0x140afd642: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3018;

    // 0x140afd6cb: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t443;
    *(uint8_t*)0x7fff001fed66 = t444;
    *(uint8_t*)0x7fff001fed65 = t445;
    *(uint8_t*)0x7fff001fed64 = t446;
    *(uint8_t*)0x7fff001fed63 = t447;
    *(uint8_t*)0x7fff001fed62 = t448;
    *(uint8_t*)0x7fff001fed61 = t449;
    *(uint64_t*)0x7fff001fed60 = v3752;

    // 0x140afd6fe: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t450;
    *(uint8_t*)0x7fff001fed6e = t451;
    *(uint8_t*)0x7fff001fed6d = t452;
    *(uint8_t*)0x7fff001fed6c = t453;
    *(uint8_t*)0x7fff001fed6b = t454;
    *(uint8_t*)0x7fff001fed6a = t455;
    *(uint8_t*)0x7fff001fed69 = t456;
    *(uint64_t*)0x7fff001fed68 = v3863;

    // 0x140afd751: and r10d, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x140afd754: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t458;
    *(uint8_t*)0x7fff001fedc6 = t459;
    *(uint8_t*)0x7fff001fedc5 = t460;
    *(uint8_t*)0x7fff001fedc4 = t461;
    *(uint8_t*)0x7fff001fedc3 = t462;
    *(uint8_t*)0x7fff001fedc2 = t463;
    *(uint8_t*)0x7fff001fedc1 = t464;
    *(uint64_t*)0x7fff001fedc0 = v4036;

    // 0x140afd78c: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4108;

    // 0x140afd794: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4126;

    // 0x140afd79e: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t465;
    *(uint8_t*)0x7fff001fed16 = t466;
    *(uint8_t*)0x7fff001fed15 = t467;
    *(uint8_t*)0x7fff001fed14 = t468;
    *(uint8_t*)0x7fff001fed13 = t469;
    *(uint8_t*)0x7fff001fed12 = t470;
    *(uint8_t*)0x7fff001fed11 = t471;
    *(uint64_t*)0x7fff001fed10 = v4141;

    // 0x140afd7a8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4159;

    // 0x140afd7b2: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t472;
    *(uint8_t*)0x7fff001fecbe = t473;
    *(uint8_t*)0x7fff001fecbd = t474;
    *(uint8_t*)0x7fff001fecbc = t475;
    *(uint8_t*)0x7fff001fecbb = t476;
    *(uint8_t*)0x7fff001fecba = t477;
    *(uint8_t*)0x7fff001fecb9 = t478;
    *(uint64_t*)0x7fff001fecb8 = v4174;

    // 0x140afd7e3: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4222;

    // 0x140afd7ee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x13;
    *(uint8_t*)0x7fff001fed76 = 0x32;
    *(uint8_t*)0x7fff001fed75 = 0xcf;
    *(uint8_t*)0x7fff001fed74 = 0xd6;
    *(uint8_t*)0x7fff001fed73 = 0xaf;
    *(uint8_t*)0x7fff001fed72 = 0xb;
    *(uint8_t*)0x7fff001fed71 = 0x5c;
    *(uint64_t*)0x7fff001fed70 = v4237;

    // 0x140afd7fa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t479;
    *(uint8_t*)0x7fff001fed4e = t480;
    *(uint8_t*)0x7fff001fed4d = t481;
    *(uint8_t*)0x7fff001fed4c = t482;
    *(uint8_t*)0x7fff001fed4b = t483;
    *(uint8_t*)0x7fff001fed4a = t484;
    *(uint8_t*)0x7fff001fed49 = t485;
    *(uint64_t*)0x7fff001fed48 = v4250;

    // 0x140afd806: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t486;
    *(uint8_t*)0x7fff001fed2e = t487;
    *(uint8_t*)0x7fff001fed2d = t488;
    *(uint8_t*)0x7fff001fed2c = t489;
    *(uint8_t*)0x7fff001fed2b = t490;
    *(uint8_t*)0x7fff001fed2a = t491;
    *(uint8_t*)0x7fff001fed29 = t492;
    *(uint64_t*)0x7fff001fed28 = v4263;

    // 0x140afd815: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v4276;

    // 0x140afd821: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t493;
    *(uint8_t*)0x7fff001fecf6 = t494;
    *(uint8_t*)0x7fff001fecf5 = t495;
    *(uint8_t*)0x7fff001fecf4 = t496;
    *(uint8_t*)0x7fff001fecf3 = t497;
    *(uint8_t*)0x7fff001fecf2 = t498;
    *(uint8_t*)0x7fff001fecf1 = t499;
    *(uint64_t*)0x7fff001fecf0 = v4289;

    // 0x140afd830: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4302;

    // 0x140afd83f: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t500;
    *(uint8_t*)0x7fff001fecde = t501;
    *(uint8_t*)0x7fff001fecdd = t502;
    *(uint8_t*)0x7fff001fecdc = t503;
    *(uint8_t*)0x7fff001fecdb = t504;
    *(uint8_t*)0x7fff001fecda = t505;
    *(uint8_t*)0x7fff001fecd9 = t506;
    *(uint64_t*)0x7fff001fecd8 = v4315;

    // 0x140afd84e: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4328;

    // 0x140afd85d: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t507;
    *(uint8_t*)0x7fff001fecfe = t508;
    *(uint8_t*)0x7fff001fecfd = t509;
    *(uint8_t*)0x7fff001fecfc = t510;
    *(uint8_t*)0x7fff001fecfb = t511;
    *(uint8_t*)0x7fff001fecfa = t512;
    *(uint8_t*)0x7fff001fecf9 = t513;
    *(uint64_t*)0x7fff001fecf8 = v4341;

    // 0x140afd86c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t514;
    *(uint8_t*)0x7fff001fecc6 = t515;
    *(uint8_t*)0x7fff001fecc5 = t516;
    *(uint8_t*)0x7fff001fecc4 = t517;
    *(uint8_t*)0x7fff001fecc3 = t518;
    *(uint8_t*)0x7fff001fecc2 = t519;
    *(uint8_t*)0x7fff001fecc1 = t520;
    *(uint64_t*)0x7fff001fecc0 = v4354;

    // 0x140afd87b: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xd3;
    *(uint8_t*)0x7fff001fece6 = 0x4a;
    *(uint8_t*)0x7fff001fece5 = 0x75;
    *(uint8_t*)0x7fff001fece4 = 0xa2;
    *(uint8_t*)0x7fff001fece3 = 0x9b;
    *(uint8_t*)0x7fff001fece2 = 0xa5;
    *(uint8_t*)0x7fff001fece1 = 0x37;
    *(uint64_t*)0x7fff001fece0 = v4367;

    // 0x140afd88a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xd3;
    *(uint8_t*)0x7fff001fecce = 0x84;
    *(uint8_t*)0x7fff001feccd = 0x1d;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x97;
    *(uint8_t*)0x7fff001fecca = 0xcd;
    *(uint8_t*)0x7fff001fecc9 = 0xa5;
    *(uint64_t*)0x7fff001fecc8 = v4380;

    // 0x140afd899: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0xb6;
    *(uint8_t*)0x7fff001fecea = 0xb6;
    *(uint8_t*)0x7fff001fece9 = 0xed;
    *(uint64_t*)0x7fff001fece8 = v4393;

    // 0x140afd8a8: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4408;

    // 0x140afd8c7: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afd8e0: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xcc;
    *(uint8_t*)0x7fff001fede6 = 0xe3;
    *(uint8_t*)0x7fff001fede5 = 0x2f;
    *(uint8_t*)0x7fff001fede4 = 0x37;
    *(uint8_t*)0x7fff001fede3 = 0x91;
    *(uint8_t*)0x7fff001fede2 = 0x82;
    *(uint8_t*)0x7fff001fede1 = 0x8c;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x140afd914: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140afd91e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v4540;

    // 0x140afd92f: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4561;

    // 0x140afd95d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140afd9d2: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1ed160b917514c43;

    // 0x140afd9d8: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4796;

    // 0x140afda23: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6808a020731e4438;

    // 0x140afda2a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4895;

    // 0x140afda37: mov dword ptr [rbp - 0x60], r8d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140afda76: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf69fa36c2b3b6c15;

    // 0x140afda7c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4999;

    // 0x140afda8b: mov dword ptr [rbp - 0x5c], ecx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140afdaaf: mov qword ptr [rax + rsi], rcx
    *(uint64_t*)0x7fff001feca0 = v5066;

    // 0x140afdb7e: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x140003dc3;

    // 0x140afdb8b: mov qword ptr [rax + rsi], rcx
    *(uint64_t*)0x7fff001feca0 = v5321;

    // 0x140afdbb8: mov qword ptr [rax + r10], r8
    *(uint8_t*)0x7fff001feca7 = 0x69;
    *(uint8_t*)0x7fff001feca6 = 0xfd;
    *(uint8_t*)0x7fff001feca5 = 0x84;
    *(uint8_t*)0x7fff001feca4 = 0xc4;
    *(uint8_t*)0x7fff001feca3 = 0x39;
    *(uint8_t*)0x7fff001feca2 = 0x3f;
    *(uint8_t*)0x7fff001feca1 = 0xd4;
    *(uint64_t*)0x7fff001feca0 = v5385;

    // 0x140afdc46: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint64_t*)0x7fff001ff080 = v5551;

    // 0x140afdd34: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5870;

    // 0x140afdd6d: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5025;

    // 0x140afddea: mov qword ptr [r15 + r14], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6090;

    // 0x140afde36: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6185;

    // 0x140afde5b: movzx ecx, dl
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x140afde62: and esi, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x140afde64: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v6242;

    // 0x140afde9f: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t531;
    *(uint8_t*)0x7fff001fee06 = t532;
    *(uint8_t*)0x7fff001fee05 = t533;
    *(uint8_t*)0x7fff001fee04 = t534;
    *(uint8_t*)0x7fff001fee03 = t535;
    *(uint8_t*)0x7fff001fee02 = t536;
    *(uint8_t*)0x7fff001fee01 = t537;
    *(uint64_t*)0x7fff001fee00 = v6311;

    // 0x140afdef7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t538;
    *(uint8_t*)0x7fff001fee0e = t539;
    *(uint8_t*)0x7fff001fee0d = t540;
    *(uint8_t*)0x7fff001fee0c = t541;
    *(uint8_t*)0x7fff001fee0b = t542;
    *(uint8_t*)0x7fff001fee0a = t543;
    *(uint8_t*)0x7fff001fee09 = t544;
    *(uint64_t*)0x7fff001fee08 = v6420;

    // 0x140afdf5d: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t545;
    *(uint8_t*)0x7fff001fee16 = t546;
    *(uint8_t*)0x7fff001fee15 = t547;
    *(uint8_t*)0x7fff001fee14 = t548;
    *(uint8_t*)0x7fff001fee13 = t549;
    *(uint8_t*)0x7fff001fee12 = t550;
    *(uint8_t*)0x7fff001fee11 = t551;
    *(uint64_t*)0x7fff001fee10 = v6533;

    // 0x140afdfc3: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t552;
    *(uint8_t*)0x7fff001fedee = t553;
    *(uint8_t*)0x7fff001feded = t554;
    *(uint8_t*)0x7fff001fedec = t555;
    *(uint8_t*)0x7fff001fedeb = t556;
    *(uint8_t*)0x7fff001fedea = t557;
    *(uint8_t*)0x7fff001fede9 = t558;
    *(uint64_t*)0x7fff001fede8 = v6659;

    // 0x140afe095: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t552;
    *(uint8_t*)0x7fff001fee46 = t553;
    *(uint8_t*)0x7fff001fee45 = t554;
    *(uint8_t*)0x7fff001fee44 = t555;
    *(uint8_t*)0x7fff001fee43 = t556;
    *(uint8_t*)0x7fff001fee42 = t557;
    *(uint8_t*)0x7fff001fee41 = t558;
    *(uint64_t*)0x7fff001fee40 = v6659;

    // 0x140afe099: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t559;
    *(uint8_t*)0x7fff001fee4e = t560;
    *(uint8_t*)0x7fff001fee4d = t561;
    *(uint8_t*)0x7fff001fee4c = t562;
    *(uint8_t*)0x7fff001fee4b = t563;
    *(uint8_t*)0x7fff001fee4a = t564;
    *(uint8_t*)0x7fff001fee49 = t565;
    *(uint64_t*)0x7fff001fee48 = v6949;

    // 0x140afe0c5: movzx edx, sil
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x140afe0cc: and edx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x140afe10b: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6947;

    // 0x140afe116: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t569;
    *(uint8_t*)0x7fff001fee76 = t570;
    *(uint8_t*)0x7fff001fee75 = t571;
    *(uint8_t*)0x7fff001fee74 = t572;
    *(uint8_t*)0x7fff001fee73 = t573;
    *(uint8_t*)0x7fff001fee72 = t574;
    *(uint8_t*)0x7fff001fee71 = t575;
    *(uint64_t*)0x7fff001fee70 = v7105;

    // 0x140afe172: or ecx, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x140afe174: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7180;

    // 0x140afe177: adc r15d, ebx
    *(bytes<0>*)<sym> = t577;

    // 0x140afe17d: cmp rsi, r8
    *(bytes<0>*)<sym> = t578;

    // 0x140afe180: sbb r15d, ecx
    *(bytes<0>*)<sym> = t579;

    // 0x140afe183: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7159;

    // 0x140afe1d9: or edx, edi
    *(bytes<0>*)<sym> = t580;

    // 0x140afe1db: cmp r14, rcx
    *(bytes<0>*)<sym> = v7331;

    // 0x140afe1de: adc r11d, edi
    *(bytes<0>*)<sym> = t581;

    // 0x140afe1e4: cmp r14, r10
    *(bytes<0>*)<sym> = t582;

    // 0x140afe1e7: sbb r11d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x140afe219: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t584;
    *(uint8_t*)0x7fff001fef2e = t585;
    *(uint8_t*)0x7fff001fef2d = t586;
    *(uint8_t*)0x7fff001fef2c = t587;
    *(uint8_t*)0x7fff001fef2b = t588;
    *(uint8_t*)0x7fff001fef2a = t589;
    *(uint8_t*)0x7fff001fef29 = t590;
    *(uint64_t*)0x7fff001fef28 = v7473;

    // 0x140afe2b5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7654;

    // 0x140afe354: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t591;
    *(uint8_t*)0x7fff001fef46 = t592;
    *(uint8_t*)0x7fff001fef45 = t593;
    *(uint8_t*)0x7fff001fef44 = t594;
    *(uint8_t*)0x7fff001fef43 = t595;
    *(uint8_t*)0x7fff001fef42 = t596;
    *(uint8_t*)0x7fff001fef41 = t597;
    *(uint64_t*)0x7fff001fef40 = v7836;

    // 0x140afe3b6: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t598;
    *(uint8_t*)0x7fff001fef4e = t599;
    *(uint8_t*)0x7fff001fef4d = t600;
    *(uint8_t*)0x7fff001fef4c = t601;
    *(uint8_t*)0x7fff001fef4b = t602;
    *(uint8_t*)0x7fff001fef4a = t603;
    *(uint8_t*)0x7fff001fef49 = t604;
    *(uint64_t*)0x7fff001fef48 = v7949;

    // 0x140afe3c5: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7968;

    // 0x140afe487: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t605;
    *(uint8_t*)0x7fff001fefb6 = t606;
    *(uint8_t*)0x7fff001fefb5 = t607;
    *(uint8_t*)0x7fff001fefb4 = t608;
    *(uint8_t*)0x7fff001fefb3 = t609;
    *(uint8_t*)0x7fff001fefb2 = t610;
    *(uint8_t*)0x7fff001fefb1 = t611;
    *(uint64_t*)0x7fff001fefb0 = v8181;

    // 0x140afe53f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t612;
    *(uint8_t*)0x7fff001fefde = t613;
    *(uint8_t*)0x7fff001fefdd = t614;
    *(uint8_t*)0x7fff001fefdc = t615;
    *(uint8_t*)0x7fff001fefdb = t616;
    *(uint8_t*)0x7fff001fefda = t617;
    *(uint8_t*)0x7fff001fefd9 = t618;
    *(uint64_t*)0x7fff001fefd8 = v8406;

    // 0x140afe58e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t619;
    *(uint8_t*)0x7fff001fefe6 = t620;
    *(uint8_t*)0x7fff001fefe5 = t621;
    *(uint8_t*)0x7fff001fefe4 = t622;
    *(uint8_t*)0x7fff001fefe3 = t623;
    *(uint8_t*)0x7fff001fefe2 = t624;
    *(uint8_t*)0x7fff001fefe1 = t625;
    *(uint64_t*)0x7fff001fefe0 = v8479;

    // 0x140afe5b1: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t626;
    *(uint8_t*)0x7fff001fefee = t627;
    *(uint8_t*)0x7fff001fefed = t628;
    *(uint8_t*)0x7fff001fefec = t629;
    *(uint8_t*)0x7fff001fefeb = t630;
    *(uint8_t*)0x7fff001fefea = t631;
    *(uint8_t*)0x7fff001fefe9 = t632;
    *(uint64_t*)0x7fff001fefe8 = v8506;

    // 0x140afe5db: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t633;
    *(uint8_t*)0x7fff001feff6 = t634;
    *(uint8_t*)0x7fff001feff5 = t635;
    *(uint8_t*)0x7fff001feff4 = t636;
    *(uint8_t*)0x7fff001feff3 = t637;
    *(uint8_t*)0x7fff001feff2 = t638;
    *(uint8_t*)0x7fff001feff1 = t639;
    *(uint64_t*)0x7fff001feff0 = v8549;

    // 0x1404291b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x91;
    *(uint64_t*)0x7fff001fee38 = 0x1404291b7;

    // 0x1404291bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x91;
    *(uint64_t*)0x7fff001feff8 = 0x1404291c3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t640;
    *(uint8_t*)0x7fff001feff6 = t641;
    *(uint8_t*)0x7fff001feff5 = t642;
    *(uint8_t*)0x7fff001feff4 = t643;
    *(uint8_t*)0x7fff001feff3 = t644;
    *(uint8_t*)0x7fff001feff2 = t645;
    *(uint8_t*)0x7fff001feff1 = t646;
    *(uint64_t*)0x7fff001feff0 = v8774;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t647;
    *(uint8_t*)0x7fff001fefee = t648;
    *(uint8_t*)0x7fff001fefed = t649;
    *(uint8_t*)0x7fff001fefec = t650;
    *(uint8_t*)0x7fff001fefeb = t651;
    *(uint8_t*)0x7fff001fefea = t652;
    *(uint8_t*)0x7fff001fefe9 = t653;
    *(uint64_t*)0x7fff001fefe8 = v8782;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t654;
    *(uint8_t*)0x7fff001fefe6 = t655;
    *(uint8_t*)0x7fff001fefe5 = t656;
    *(uint8_t*)0x7fff001fefe4 = t657;
    *(uint8_t*)0x7fff001fefe3 = t658;
    *(uint8_t*)0x7fff001fefe2 = t659;
    *(uint8_t*)0x7fff001fefe1 = t660;
    *(uint64_t*)0x7fff001fefe0 = v8814;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t661;
    *(uint8_t*)0x7fff001fefde = t662;
    *(uint8_t*)0x7fff001fefdd = t663;
    *(uint8_t*)0x7fff001fefdc = t664;
    *(uint8_t*)0x7fff001fefdb = t665;
    *(uint8_t*)0x7fff001fefda = t666;
    *(uint8_t*)0x7fff001fefd9 = t667;
    *(uint64_t*)0x7fff001fefd8 = v8812;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;
```
