# Devirtualized pseudocode — chain driver_14048c9de

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048c9de` |
| seed | `0x58bdaee59744d898` |
| insns_emulated | `3926` |
| expected_insns | `1206` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef47a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1142 |
| raw mem_writes | 6429 |
| stmts after lifting | 2339 |
| constant-only writes before fold | 1174 |
| constant-only writes after fold  | 1174 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 674 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef47c
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2794)
    t2 = (v2987 ^ v2985)
    t3 = (v2989 * v2985)
    t4 = (v3000 >> 0x3c)
    t5 = (v3009 >> 0x20)
    t6 = (v3011 >> (zext<64>(extract<7:0>(v3002)) & 0x3f))
    t7 = (v3027 ^ v3025)
    t8 = (v3029 * v3025)
    t9 = (v3040 >> 0x3c)
   t10 = (v3049 >> 0x20)
   t11 = (v3051 >> (zext<64>(extract<7:0>(v3042)) & 0x3f))
   t12 = (v3018 ^ v2996)
   t13 = (v3065 * v2985)
   t14 = (v3058 ^ v3036)
   t15 = (v3076 * v3025)
   t16 = (v3072 ^ v3083)
   t17 = (v3094 + v3087)
   t18 = (v3106 ^ v3104)
   t19 = (v3108 * v3104)
   t20 = (v3119 >> 0x3c)
   t21 = (v3128 >> 0x20)
   t22 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t23 = (v3137 ^ v3115)
   t24 = (v3144 * v3104)
   t25 = (v3151 ^ v3083)
   t26 = (v3162 ^ v3155)
   t27 = (v3173 ^ v3171)
   t28 = (v3175 * v3171)
   t29 = (v3186 >> 0x3c)
   t30 = (v3195 >> 0x20)
   t31 = (v3197 >> (zext<64>(extract<7:0>(v3188)) & 0x3f))
   t32 = (v3204 ^ v3182)
   t33 = (v3211 * v3171)
   t34 = (v3218 ^ v3083)
   t35 = (v3229 ^ v3222)
   t36 = (v3231 | v3164)
   t37 = concat(0x0, ((v3250 == 1) ? 0x1 : 0x0))
   t38 = (v3256 ^ v3254)
   t39 = (v3258 * v3254)
   t40 = (v3269 >> 0x3c)
   t41 = (v3278 >> 0x20)
   t42 = (v3280 >> (zext<64>(extract<7:0>(v3271)) & 0x3f))
   t43 = (v3287 ^ v3265)
   t44 = (v3294 * v3254)
   t45 = (v3301 ^ v3083)
   t46 = concat(0x0, ((v3327 == 1) ? 0x1 : 0x0))
   t47 = (v3333 ^ v3331)
   t48 = (v3335 * v3331)
   t49 = (v3346 >> 0x3c)
   t50 = (v3355 >> 0x20)
   t51 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
   t52 = zext<?>(v3371)
   t53 = (v3372 * v3096)
   t54 = (v3364 ^ v3342)
   t55 = (v3403 ^ v3401)
   t56 = (v3407 * v3401)
   t57 = (v3418 >> 0x3c)
   t58 = (v3427 >> 0x20)
   t59 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
   t60 = (v3436 ^ v3414)
   t61 = (v3443 * v3401)
   t62 = (v3394 * v3331)
   t63 = (v3450 ^ v3454)
   t64 = (v3469 ^ v3467)
   t65 = (v3482 * v3467)
   t66 = (v3493 >> 0x3c)
   t67 = (v3502 >> 0x20)
   t68 = (v3504 >> (zext<64>(extract<7:0>(v3495)) & 0x3f))
   t69 = (v3518 ^ v3458)
   t70 = (v3511 ^ v3489)
   t71 = (v3527 * v3467)
   t72 = (v3534 ^ v3465)
   t73 = (v3560 ^ v3558)
   t74 = (v3562 * v3558)
   t75 = (v3573 >> 0x3c)
   t76 = (v3582 >> 0x20)
   t77 = (v3584 >> (zext<64>(extract<7:0>(v3575)) & 0x3f))
   t78 = (v3598 ^ v3538)
   t79 = (v3591 ^ v3569)
   t80 = (v3607 * v3558)
   t81 = (v3614 ^ v3545)
   t82 = (v3625 ^ v3618)
   t83 = (v3636 ^ v3331)
   t84 = (v3640 * v3331)
   t85 = (v3651 >> 0x3c)
   t86 = (v3660 >> 0x20)
   t87 = (v3662 >> (zext<64>(extract<7:0>(v3653)) & 0x3f))
   t88 = (v3669 ^ v3647)
   t89 = (v3685 ^ v3683)
   t90 = (v3687 * v3683)
   t91 = (v3698 >> 0x3c)
   t92 = (v3707 >> 0x20)
   t93 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t94 = (v3676 * v3331)
   t95 = (v3716 ^ v3694)
   t96 = (v3727 * v3683)
   t97 = (v3723 ^ v3734)
   t98 = (v3758 ^ v3745)
   t99 = (v3760 * v3745)
  t100 = (v3771 >> 0x3c)
  t101 = (v3780 >> 0x20)
  t102 = (v3782 >> (zext<64>(extract<7:0>(v3773)) & 0x3f))
  t103 = (v3796 ^ v3738)
  t104 = (v3789 ^ v3767)
  t105 = (v3805 * v3745)
  t106 = (v3812 ^ v3734)
  t107 = (v3834 ^ v3816)
  t108 = (v3836 | v3798)
  t109 = (v3852 ^ v3850)
  t110 = (v3854 * v3850)
  t111 = (v3865 >> 0x3c)
  t112 = (v3874 >> 0x20)
  t113 = (v3876 >> (zext<64>(extract<7:0>(v3867)) & 0x3f))
  t114 = (v3883 ^ v3861)
  t115 = (v3890 * v3850)
  t116 = (v3897 ^ v3734)
  t117 = (v3908 ^ v3901)
  t118 = (v3917 + v3379)
  t119 = (v3910 | v3843)
  t120 = concat(0x0, ((v3971 == 1) ? 0x1 : 0x0))
  t121 = (v3600 | v3520)
  t122 = zext<?>(v3984)
  t123 = (v3985 | v4003)
  t124 = (v3977 | v3627)
  t125 = concat(0x0, ((v4046 == 1) ? 0x1 : 0x0))
  t126 = concat(0x0, ((v4046 == 0) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v4046 == 0) ? 0x1 : 0x0) & 0xc0))
  t128 = zext<?>(v4078)
  t129 = (v4079 | v4016)
  t130 = (v4110 * v4092)
  t131 = (v4116 + v4112)
  t132 = (v4126 * 0x600000000400)
  t133 = (v4431 - v4422)
  t134 = (v4433 + v4441)
  t135 = (v4468 + v4319)
  t136 = (v4470 + v4422)
  t137 = (v4486 - v4319)
  t138 = (v4429 - v5006)
  t139 = (v5006 + v2794)
  t140 = (v5123 - v4422)
  t141 = (v5125 + v5133)
  t142 = (v4443 - v5143)
  t143 = (v5143 + v4478)
  t144 = (v5284 + v2811)
  t145 = (v5821 + v2794)
  t146 = (v5823 + v5275)
  t147 = (v4488 + v5284)
  t148 = (v5813 - v5841)
  t149 = (v5841 + v5831)
  t150 = (v5831 - v6009)
  t151 = (v6019 + v6009)
  t152 = (v6027 - v6019)
  t153 = (v6958 ^ v6954)
  t154 = (v6960 * v6954)
  t155 = (v6971 >> 0x3c)
  t156 = (v6980 >> 0x20)
  t157 = (v6982 >> (zext<64>(extract<7:0>(v6973)) & 0x3f))
  t158 = (v6989 ^ v6967)
  t159 = (v7025 * v6954)
  t160 = (v7038 ^ v7036)
  t161 = (v7040 * v7036)
  t162 = (v7051 >> 0x3c)
  t163 = (v7060 >> 0x20)
  t164 = (v7062 >> (zext<64>(extract<7:0>(v7053)) & 0x3f))
  t165 = (v7069 ^ v7047)
  t166 = (v7076 * v7036)
  t167 = (v7083 ^ v7032)
  t168 = (v7096 ^ v7094)
  t169 = (v7098 * v7094)
  t170 = (v7109 >> 0x3c)
  t171 = (v7118 >> 0x20)
  t172 = (v7120 >> (zext<64>(extract<7:0>(v7111)) & 0x3f))
  t173 = (v7134 ^ v7087)
  t174 = (v7127 ^ v7105)
  t175 = (v7156 * v7094)
  t176 = (v7163 ^ v7032)
  t177 = (v7176 ^ v7174)
  t178 = (v7178 * v7174)
  t179 = (v7189 >> 0x3c)
  t180 = (v7198 >> 0x20)
  t181 = (v7200 >> (zext<64>(extract<7:0>(v7191)) & 0x3f))
  t182 = (v7214 ^ v7167)
  t183 = (v7207 ^ v7185)
  t184 = (v7236 * v7174)
  t185 = (v7243 ^ v7032)
  t186 = (v7254 ^ v7247)
  t187 = (v7291 - v7293)
  t188 = (v7307 | v7143)
  t189 = (v7309 | v7256)
  t190 = concat(0x0, ((v7321 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v7327)
  t192 = (v7350 ^ v7348)
  t193 = (v7352 * v7348)
  t194 = (v7363 >> 0x3c)
  t195 = (v7372 >> 0x20)
  t196 = (v7374 >> (zext<64>(extract<7:0>(v7365)) & 0x3f))
  t197 = (v7381 ^ v7359)
  t198 = (v7388 * v7348)
  t199 = (v7395 ^ v7032)
  t200 = (v7293 + v7303)
  t201 = (v7399 - v7406)
  t202 = (v7422 + v7414)
  t203 = (v7434 ^ v7432)
  t204 = (v7436 * v7432)
  t205 = (v7447 >> 0x3c)
  t206 = (v7456 >> 0x20)
  t207 = (v7458 >> (zext<64>(extract<7:0>(v7449)) & 0x3f))
  t208 = zext<?>(v7485)
  t209 = (v7465 ^ v7443)
  t210 = (v7493 * v7432)
  t211 = (v7500 ^ v3465)
  t212 = (v7424 * v7335)
  t213 = (v7406 + v7511)
  t214 = (v7523 - v7515)
  t215 = (v7504 - v7515)
  t216 = (v7550 - v7535)
  t217 = (v7566 + v7558)
  t218 = (v7568 * v7486)
  t219 = (v7576 + v7535)
  t220 = (v7515 + v7593)
  t221 = (v7603 - v7595)
  t222 = (v7615 ^ v7613)
  t223 = (v7617 * v7613)
  t224 = (v7628 >> 0x3c)
  t225 = (v7637 >> 0x20)
  t226 = (v7639 >> (zext<64>(extract<7:0>(v7630)) & 0x3f))
  t227 = (v7646 ^ v7624)
  t228 = (v7653 * v7613)
  t229 = (v7660 ^ v3734)
  t230 = (v7511 + v7303)
  t231 = (v7664 - v3379)
  t232 = (v7687 - v7671)
  t233 = (v7689 - v7535)
  t234 = (v7697 - v7576)
  t235 = (v7671 + v3919)
  t236 = (v7713 + v7593)
  t237 = (v7705 - v7731)
  t238 = (v7721 + v7731)
  t239 = (v7751 + v7743)
  t240 = (v7735 + v7761)
  t241 = (v7763 * v7771)
  t242 = (v7753 + v7773)
  t243 = -(v7813)
  t244 = (v7580 | v7533)
  t245 = (v7815 * v7823)
  t246 = (v7845 - v7813)
  t247 = (v7847 - v7841)
  t248 = (v7863 + v7841)
  t249 = (v7813 + v7867)
  t250 = -(v7867)
  t251 = (v7883 * v7771)
  t252 = (v7891 + v7875)
  t253 = zext<?>(v7905)
  t254 = zext<?>(v7908)
  t255 = (v7909 + v7909)
  t256 = (v7903 + v7924)
  t257 = (v7926 - v7916)
  t258 = (v7928 & v7938)
  t259 = (v7947 >> 0x21)
  t260 = (v7956 >> 0x20)
  t261 = zext<?>(v7965)
  t262 = zext<?>(v7981)
  t263 = (v7930 & v7938)
  t264 = zext<?>(v8005)
  t265 = zext<?>(v8031)
  t266 = (v8032 << 0x21)
  t267 = (v8040 | v7990)
  t268 = (v8054 - v8047)
  t269 = (v8056 * v8064)
  t270 = (v8066 + v8047)
  t271 = (v7903 - v8047)
  t272 = (v8080 * v8064)
  t273 = (v8088 + v8047)
  t274 = (v7256 | v7216)
  t275 = concat(extract<63:8>(v8047), 0xc0)
  t276 = concat(extract<63:8>(v8092), 0x0)
  t277 = zext<?>(v8129)
  t278 = (v8102 | v7136)
  t279 = concat(extract<63:8>(v8174), ((v8137 == 0) ? 0x1 : 0x0))
  t280 = concat(extract<63:8>(v8130), 0xc0)
  t281 = concat(extract<63:8>(v8214), (v4077 & 0xc0))
  t282 = zext<?>(v8224)
  t283 = zext<?>(v8228)
  t284 = zext<?>(v8231)
  t285 = zext<?>(v8241)
  t286 = (v8253 * v8242)
  t287 = (v8257 + v8251)
  t288 = (v8341 - v8334)
  t289 = (v8343 * v8064)
  t290 = (v8351 + v8334)
  t291 = (v8400 * v8408)
  t292 = (v8408 | v8392)
  t293 = (v8478 * v8486)
  t294 = -(v8488)
  t295 = (v8492 + v6904)
  t296 = (v8508 - v8526)
  t297 = (v8516 + v8526)
  t298 = (v8530 * v8239)
  t299 = (v8538 + v8548)
  t300 = (v8573 - v8571)
  t301 = (v8575 * v8486)
  t302 = (v8587 - v8571)
  t303 = (v8589 - v8583)
  t304 = (v8607 + v8605)
  t305 = (v8571 + v8613)
  t306 = -(v8613)
  t307 = (v8629 * v8546)
  t308 = (v8637 + v8621)
  t309 = (v8660 - v3379)
  t310 = (v7679 - v8670)
  t311 = (v8674 + v8682)
  t312 = (v8670 + v3919)
  t313 = (v8700 + v8692)
  t314 = (v8684 * v8546)
  t315 = (v8702 + v8710)
  t316 = (v8394 - v8410)
  t317 = (v8749 + v8741)
  t318 = (v8763 | v8611)
  t319 = (v8741 - v8759)
  t320 = (v8780 + v8772)
  t321 = (v8782 * v8765)
  t322 = (v8772 - v8790)
  t323 = (v8794 * v8714)
  t324 = (v8806 + v8410)
  t325 = (v8814 + v8759)
  t326 = (v8822 + v8790)
  t327 = (v8830 + v8802)
  t328 = (v8846 + v8838)
  t329 = (v8848 + v7777)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2403)
  t394 = extract<55:48>(v2403)
  t395 = extract<47:40>(v2403)
  t396 = extract<39:32>(v2403)
  t397 = extract<31:24>(v2403)
  t398 = extract<23:16>(v2403)
  t399 = extract<15:8>(v2403)
  t400 = extract<63:56>(v2059)
  t401 = extract<55:48>(v2059)
  t402 = extract<47:40>(v2059)
  t403 = extract<39:32>(v2059)
  t404 = extract<31:24>(v2059)
  t405 = extract<23:16>(v2059)
  t406 = extract<15:8>(v2059)
  t407 = extract<63:56>(v2049)
  t408 = extract<55:48>(v2049)
  t409 = extract<47:40>(v2049)
  t410 = extract<39:32>(v2049)
  t411 = extract<31:24>(v2049)
  t412 = extract<23:16>(v2049)
  t413 = extract<15:8>(v2049)
  t414 = extract<63:56>(v2794)
  t415 = extract<55:48>(v2794)
  t416 = extract<47:40>(v2794)
  t417 = extract<39:32>(v2794)
  t418 = extract<31:24>(v2794)
  t419 = extract<23:16>(v2794)
  t420 = extract<15:8>(v2794)
  t421 = extract<63:56>(v2811)
  t422 = extract<55:48>(v2811)
  t423 = extract<47:40>(v2811)
  t424 = extract<39:32>(v2811)
  t425 = extract<31:24>(v2811)
  t426 = extract<23:16>(v2811)
  t427 = extract<15:8>(v2811)
  t428 = extract<63:56>(v2940)
  t429 = extract<55:48>(v2940)
  t430 = extract<47:40>(v2940)
  t431 = extract<39:32>(v2940)
  t432 = extract<31:24>(v2940)
  t433 = extract<23:16>(v2940)
  t434 = extract<15:8>(v2940)
  t435 = (v3305 - v3312)
  t436 = (extract<31:0>(v3329) & extract<31:0>(v3252))
  t437 = extract<63:56>(v3379)
  t438 = extract<55:48>(v3379)
  t439 = extract<47:40>(v3379)
  t440 = extract<39:32>(v3379)
  t441 = extract<31:24>(v3379)
  t442 = extract<23:16>(v3379)
  t443 = extract<15:8>(v3379)
  t444 = extract<63:56>(v3405)
  t445 = extract<55:48>(v3405)
  t446 = extract<47:40>(v3405)
  t447 = extract<39:32>(v3405)
  t448 = extract<31:24>(v3405)
  t449 = extract<23:16>(v3405)
  t450 = extract<15:8>(v3405)
  t451 = extract<63:56>(v3465)
  t452 = extract<55:48>(v3465)
  t453 = extract<47:40>(v3465)
  t454 = extract<39:32>(v3465)
  t455 = extract<31:24>(v3465)
  t456 = extract<23:16>(v3465)
  t457 = extract<15:8>(v3465)
  t458 = extract<63:56>(v3638)
  t459 = extract<55:48>(v3638)
  t460 = extract<47:40>(v3638)
  t461 = extract<39:32>(v3638)
  t462 = extract<31:24>(v3638)
  t463 = extract<23:16>(v3638)
  t464 = extract<15:8>(v3638)
  t465 = extract<63:56>(v3734)
  t466 = extract<55:48>(v3734)
  t467 = extract<47:40>(v3734)
  t468 = extract<39:32>(v3734)
  t469 = extract<31:24>(v3734)
  t470 = extract<23:16>(v3734)
  t471 = extract<15:8>(v3734)
  t472 = extract<63:56>(v3919)
  t473 = extract<55:48>(v3919)
  t474 = extract<47:40>(v3919)
  t475 = extract<39:32>(v3919)
  t476 = extract<31:24>(v3919)
  t477 = extract<23:16>(v3919)
  t478 = extract<15:8>(v3919)
  t479 = (extract<31:0>(v3975) & 0x1)
  t480 = extract<63:56>(v3985)
  t481 = extract<55:48>(v3985)
  t482 = extract<47:40>(v3985)
  t483 = extract<39:32>(v3985)
  t484 = extract<31:24>(v3984)
  t485 = extract<23:16>(v3984)
  t486 = extract<15:8>(v3984)
  t487 = (((v4046 == 0) ? 0x1 : 0x0) & 0xc0)
  t488 = zext<?>(v4077)
  t489 = extract<63:56>(v4079)
  t490 = extract<55:48>(v4079)
  t491 = extract<47:40>(v4079)
  t492 = extract<39:32>(v4079)
  t493 = extract<31:24>(v4078)
  t494 = extract<23:16>(v4078)
  t495 = extract<15:8>(v4078)
  t496 = extract<63:56>(v4092)
  t497 = extract<55:48>(v4092)
  t498 = extract<47:40>(v4092)
  t499 = extract<39:32>(v4092)
  t500 = extract<31:24>(v4092)
  t501 = extract<23:16>(v4092)
  t502 = extract<15:8>(v4092)
  t503 = extract<63:56>(v4213)
  t504 = extract<55:48>(v4213)
  t505 = extract<47:40>(v4213)
  t506 = extract<39:32>(v4213)
  t507 = extract<31:24>(v4213)
  t508 = extract<23:16>(v4213)
  t509 = extract<15:8>(v4213)
  t510 = extract<63:56>(v4228)
  t511 = extract<55:48>(v4228)
  t512 = extract<47:40>(v4228)
  t513 = extract<39:32>(v4228)
  t514 = extract<31:24>(v4228)
  t515 = extract<23:16>(v4228)
  t516 = extract<15:8>(v4228)
  t517 = extract<63:56>(v4241)
  t518 = extract<55:48>(v4241)
  t519 = extract<47:40>(v4241)
  t520 = extract<39:32>(v4241)
  t521 = extract<31:24>(v4241)
  t522 = extract<23:16>(v4241)
  t523 = extract<15:8>(v4241)
  t524 = extract<63:56>(v4267)
  t525 = extract<55:48>(v4267)
  t526 = extract<47:40>(v4267)
  t527 = extract<39:32>(v4267)
  t528 = extract<31:24>(v4267)
  t529 = extract<23:16>(v4267)
  t530 = extract<15:8>(v4267)
  t531 = extract<63:56>(v4293)
  t532 = extract<55:48>(v4293)
  t533 = extract<47:40>(v4293)
  t534 = extract<39:32>(v4293)
  t535 = extract<31:24>(v4293)
  t536 = extract<23:16>(v4293)
  t537 = extract<15:8>(v4293)
  t538 = extract<63:56>(v4306)
  t539 = extract<55:48>(v4306)
  t540 = extract<47:40>(v4306)
  t541 = extract<39:32>(v4306)
  t542 = extract<31:24>(v4306)
  t543 = extract<23:16>(v4306)
  t544 = extract<15:8>(v4306)
  t545 = extract<63:56>(v4488)
  t546 = extract<55:48>(v4488)
  t547 = extract<47:40>(v4488)
  t548 = extract<39:32>(v4488)
  t549 = extract<31:24>(v4488)
  t550 = extract<23:16>(v4488)
  t551 = extract<15:8>(v4488)
  t552 = extract<63:56>((v4488 + v5284))
  t553 = extract<55:48>((v4488 + v5284))
  t554 = extract<47:40>((v4488 + v5284))
  t555 = extract<39:32>((v4488 + v5284))
  t556 = extract<31:24>((v4488 + v5284))
  t557 = extract<23:16>((v4488 + v5284))
  t558 = extract<15:8>((v4488 + v5284))
  t559 = extract<63:56>(v7136)
  t560 = extract<55:48>(v7136)
  t561 = extract<47:40>(v7136)
  t562 = extract<39:32>(v7136)
  t563 = extract<31:24>(v7136)
  t564 = extract<23:16>(v7136)
  t565 = extract<15:8>(v7136)
  t566 = extract<63:56>(v7216)
  t567 = extract<55:48>(v7216)
  t568 = extract<47:40>(v7216)
  t569 = extract<39:32>(v7216)
  t570 = extract<31:24>(v7216)
  t571 = extract<23:16>(v7216)
  t572 = extract<15:8>(v7216)
  t573 = (extract<31:0>(v7325) & 0x1)
  t574 = extract<63:56>(v7328)
  t575 = extract<55:48>(v7328)
  t576 = extract<47:40>(v7328)
  t577 = extract<39:32>(v7328)
  t578 = extract<31:24>(v7327)
  t579 = extract<23:16>(v7327)
  t580 = extract<15:8>(v7327)
  t581 = (extract<31:0>(v7483) & 0x1)
  t582 = extract<63:56>(v7486)
  t583 = extract<55:48>(v7486)
  t584 = extract<47:40>(v7486)
  t585 = extract<39:32>(v7486)
  t586 = extract<31:24>(v7485)
  t587 = extract<23:16>(v7485)
  t588 = extract<15:8>(v7485)
  t589 = extract<63:56>(v7823)
  t590 = extract<55:48>(v7823)
  t591 = extract<47:40>(v7823)
  t592 = extract<39:32>(v7823)
  t593 = extract<31:24>(v7823)
  t594 = extract<23:16>(v7823)
  t595 = extract<15:8>(v7823)
  t596 = extract<31:0>(v7903)
  t597 = (v7905 & 0x634b9577)
  t598 = (extract<31:0>(v7958) & 0x44e63867)
  t599 = (v7940 - v7924)
  t600 = (extract<31:0>(v7949) + zext<?>(v7975))
  t601 = (v7940 - v7990)
  t602 = (v7981 - (v7965 + zext<?>(v7999)))
  t603 = (v8005 + 0x22731c33)
  t604 = extract<31:0>(v8122)
  t605 = extract<63:56>(v7777)
  t606 = extract<55:48>(v7777)
  t607 = extract<47:40>(v7777)
  t608 = extract<39:32>(v7777)
  t609 = extract<31:24>(v7777)
  t610 = extract<23:16>(v7777)
  t611 = extract<15:8>(v7777)
  t612 = extract<63:56>(v7895)
  t613 = extract<55:48>(v7895)
  t614 = extract<47:40>(v7895)
  t615 = extract<39:32>(v7895)
  t616 = extract<31:24>(v7895)
  t617 = extract<23:16>(v7895)
  t618 = extract<15:8>(v7895)
  t619 = extract<63:56>(v8078)
  t620 = extract<55:48>(v8078)
  t621 = extract<47:40>(v8078)
  t622 = extract<39:32>(v8078)
  t623 = extract<31:24>(v8078)
  t624 = extract<23:16>(v8078)
  t625 = extract<15:8>(v8078)
  t626 = extract<63:56>(v8174)
  t627 = extract<55:48>(v8174)
  t628 = extract<47:40>(v8174)
  t629 = extract<39:32>(v8174)
  t630 = extract<31:24>(v8174)
  t631 = extract<23:16>(v8174)
  t632 = extract<15:8>(v8174)
  t633 = extract<63:56>(v8100)
  t634 = extract<55:48>(v8100)
  t635 = extract<47:40>(v8100)
  t636 = extract<39:32>(v8100)
  t637 = extract<31:24>(v8100)
  t638 = extract<23:16>(v8100)
  t639 = extract<15:8>(v8100)
  t640 = (v4077 & 0xc0)
  t641 = zext<?>(v8223)
  t642 = ((v8137 == 0) ? 0x1 : 0x0)
  t643 = zext<?>(v8227)
  t644 = (v8228 & v8224)
  t645 = (v8231 | v3984)
  t646 = extract<63:56>(v8261)
  t647 = extract<55:48>(v8261)
  t648 = extract<47:40>(v8261)
  t649 = extract<39:32>(v8261)
  t650 = extract<31:24>(v8261)
  t651 = extract<23:16>(v8261)
  t652 = extract<15:8>(v8261)
  t653 = extract<63:56>(v8355)
  t654 = extract<55:48>(v8355)
  t655 = extract<47:40>(v8355)
  t656 = extract<39:32>(v8355)
  t657 = extract<31:24>(v8355)
  t658 = extract<23:16>(v8355)
  t659 = extract<15:8>(v8355)
  t660 = extract<63:56>(v8552)
  t661 = extract<55:48>(v8552)
  t662 = extract<47:40>(v8552)
  t663 = extract<39:32>(v8552)
  t664 = extract<31:24>(v8552)
  t665 = extract<23:16>(v8552)
  t666 = extract<15:8>(v8552)
  t667 = extract<63:56>(v8641)
  t668 = extract<55:48>(v8641)
  t669 = extract<47:40>(v8641)
  t670 = extract<39:32>(v8641)
  t671 = extract<31:24>(v8641)
  t672 = extract<23:16>(v8641)
  t673 = extract<15:8>(v8641)
  t674 = extract<63:56>(v8716)
  t675 = extract<55:48>(v8716)
  t676 = extract<47:40>(v8716)
  t677 = extract<39:32>(v8716)
  t678 = extract<31:24>(v8716)
  t679 = extract<23:16>(v8716)
  t680 = extract<15:8>(v8716)
  t681 = extract<7:0>(v8924)
  t682 = (0x2 * extract<7:0>(v8924))
  t683 = (0x3 * extract<7:0>(v8924))
  t684 = (0x4 * extract<7:0>(v8924))
  t685 = (0x5 * extract<7:0>(v8924))
  t686 = (0x6 * extract<7:0>(v8924))
  t687 = (0x7 * extract<7:0>(v8924))
  t688 = (0x8 * extract<7:0>(v8924))
  t689 = (0x9 * extract<7:0>(v8924))
  t690 = (0xa * extract<7:0>(v8924))
  t691 = (0xb * extract<7:0>(v8924))
  t692 = (0xc * extract<7:0>(v8924))
  t693 = (0xd * extract<7:0>(v8924))
  t694 = (0xe * extract<7:0>(v8924))
  t695 = (0xf * extract<7:0>(v8924))
  t696 = (0x10 * extract<7:0>(v8924))
  t697 = (0x11 * extract<7:0>(v8924))
  t698 = (0x12 * extract<7:0>(v8924))
  t699 = (0x13 * extract<7:0>(v8924))
  t700 = (0x14 * extract<7:0>(v8924))
  t701 = (0x15 * extract<7:0>(v8924))
  t702 = (0x16 * extract<7:0>(v8924))
  t703 = (0x17 * extract<7:0>(v8924))
  t704 = (0x18 * extract<7:0>(v8924))
  t705 = (0x19 * extract<7:0>(v8924))
  t706 = (0x1a * extract<7:0>(v8924))
  t707 = (0x1b * extract<7:0>(v8924))
  t708 = (0x1c * extract<7:0>(v8924))
  t709 = (0x1d * extract<7:0>(v8924))
  t710 = (0x1e * extract<7:0>(v8924))
  t711 = (0x1f * extract<7:0>(v8924))
  t712 = (0x20 * extract<7:0>(v8924))
  t713 = (0x21 * extract<7:0>(v8924))
  t714 = (0x22 * extract<7:0>(v8924))
  t715 = (0x23 * extract<7:0>(v8924))
  t716 = (0x24 * extract<7:0>(v8924))
  t717 = (0x25 * extract<7:0>(v8924))
  t718 = (0x26 * extract<7:0>(v8924))
  t719 = (0x27 * extract<7:0>(v8924))
  t720 = (0x28 * extract<7:0>(v8924))
  t721 = (0x29 * extract<7:0>(v8924))
  t722 = (0x2a * extract<7:0>(v8924))
  t723 = (0x2b * extract<7:0>(v8924))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b56587: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14061ce33: mov rbp, rsp
    rbp = v2770;

    // 0x14061ce3d: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x14061ce45: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14061ce51: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14061ce60: sub rax, rcx
    rax = t1;

    // 0x14061ce63: mov rdi, rax
    rdi = v2811;

    // 0x14061cec2: mov rcx, rax
    rcx = v2925;

    // 0x14061cec5: imul rcx, rdi
    rcx = v2819;

    // 0x14061ceed: mov r8, r11
    r8 = v2792;

    // 0x14061cef0: xor r8, rdi
    r8 = t2;

    // 0x14061cef3: imul r8, rdi
    r8 = t3;

    // 0x14061cef7: mov rcx, r8
    rcx = v2996;

    // 0x14061cefa: shr rcx, 0x3c
    rcx = t4;

    // 0x14061cefe: mov rsi, r8
    rsi = v2996;

    // 0x14061cf01: shr rsi, 0x20
    rsi = t5;

    // 0x14061cf05: shr rsi, cl
    rsi = t6;

    // 0x14061cf12: mov r10, r11
    r10 = v2792;

    // 0x14061cf15: xor r10, r9
    r10 = t7;

    // 0x14061cf18: imul r10, r9
    r10 = t8;

    // 0x14061cf1c: mov rcx, r10
    rcx = v3036;

    // 0x14061cf1f: shr rcx, 0x3c
    rcx = t9;

    // 0x14061cf23: mov rdx, r10
    rdx = v3036;

    // 0x14061cf26: shr rdx, 0x20
    rdx = t10;

    // 0x14061cf2a: shr rdx, cl
    rdx = t11;

    // 0x14061cf2d: xor rsi, r8
    rsi = t12;

    // 0x14061cf30: imul rsi, rdi
    rsi = t13;

    // 0x14061cf34: xor rdx, r10
    rdx = t14;

    // 0x14061cf37: imul rdx, r9
    rdx = t15;

    // 0x14061cf3b: xor rsi, rdx
    rsi = t16;

    // 0x14061cf48: add rdi, rsi
    rdi = t17;

    // 0x14061cf55: mov r8, r11
    r8 = v2792;

    // 0x14061cf58: xor r8, rsi
    r8 = t18;

    // 0x14061cf5b: imul r8, rsi
    r8 = t19;

    // 0x14061cf5f: mov rcx, r8
    rcx = v3115;

    // 0x14061cf62: shr rcx, 0x3c
    rcx = t20;

    // 0x14061cf66: mov r9, r8
    r9 = v3115;

    // 0x14061cf69: shr r9, 0x20
    r9 = t21;

    // 0x14061cf6d: shr r9, cl
    r9 = t22;

    // 0x14061cf70: xor r9, r8
    r9 = t23;

    // 0x14061cf73: imul r9, rsi
    r9 = t24;

    // 0x14061cf77: xor r9, rdx
    r9 = t25;

    // 0x14061cf84: xor r8, r9
    r8 = t26;

    // 0x14061cf91: mov r9, r11
    r9 = v2792;

    // 0x14061cf94: xor r9, rsi
    r9 = t27;

    // 0x14061cf97: imul r9, rsi
    r9 = t28;

    // 0x14061cf9b: mov rcx, r9
    rcx = v3182;

    // 0x14061cf9e: shr rcx, 0x3c
    rcx = t29;

    // 0x14061cfa2: mov r10, r9
    r10 = v3182;

    // 0x14061cfa5: shr r10, 0x20
    r10 = t30;

    // 0x14061cfa9: shr r10, cl
    r10 = t31;

    // 0x14061cfac: xor r10, r9
    r10 = t32;

    // 0x14061cfaf: imul r10, rsi
    r10 = t33;

    // 0x14061cfb3: xor r10, rdx
    r10 = t34;

    // 0x14061cfc0: xor rcx, r10
    rcx = t35;

    // 0x14061cfc5: or rcx, r8
    rcx = t36;

    // 0x14061cfc8: sete sil
    rsi = t37;

    // 0x14061cfd6: mov r9, r11
    r9 = v2792;

    // 0x14061cfd9: xor r9, r8
    r9 = t38;

    // 0x14061cfdc: imul r9, r8
    r9 = t39;

    // 0x14061cfe0: mov rcx, r9
    rcx = v3265;

    // 0x14061cfe3: shr rcx, 0x3c
    rcx = t40;

    // 0x14061cfe7: mov r10, r9
    r10 = v3265;

    // 0x14061cfea: shr r10, 0x20
    r10 = t41;

    // 0x14061cfee: shr r10, cl
    r10 = t42;

    // 0x14061cff1: xor r10, r9
    r10 = t43;

    // 0x14061cff4: imul r10, r8
    r10 = t44;

    // 0x14061cff8: xor r10, rdx
    r10 = t45;

    // 0x14061d00b: sete r14b
    r14 = t46;

    // 0x14061d019: mov rdx, r11
    rdx = v2792;

    // 0x14061d01c: xor rdx, r9
    rdx = t47;

    // 0x14061d01f: imul rdx, r9
    rdx = t48;

    // 0x14061d023: mov rcx, rdx
    rcx = v3342;

    // 0x14061d026: shr rcx, 0x3c
    rcx = t49;

    // 0x14061d02a: mov r10, rdx
    r10 = v3342;

    // 0x14061d02d: shr r10, 0x20
    r10 = t50;

    // 0x14061d031: shr r10, cl
    r10 = t51;

    // 0x14061d034: and r14d, esi
    r14 = t52;

    // 0x14061d037: imul r14, rdi
    r14 = t53;

    // 0x14061d03f: xor r10, rdx
    r10 = t54;

    // 0x14061d04c: mov rdi, r11
    rdi = v2792;

    // 0x14061d04f: mov rax, r11
    rax = v2792;

    // 0x14061d052: xor rdi, rdx
    rdi = t55;

    // 0x14061d055: imul rdi, rdx
    rdi = t56;

    // 0x14061d059: mov rcx, rdi
    rcx = v3414;

    // 0x14061d05c: shr rcx, 0x3c
    rcx = t57;

    // 0x14061d060: mov rsi, rdi
    rsi = v3414;

    // 0x14061d063: shr rsi, 0x20
    rsi = t58;

    // 0x14061d067: shr rsi, cl
    rsi = t59;

    // 0x14061d06a: xor rsi, rdi
    rsi = t60;

    // 0x14061d06d: imul rsi, rdx
    rsi = t61;

    // 0x14061d071: imul r10, r9
    r10 = t62;

    // 0x14061d075: xor rsi, r10
    rsi = t63;

    // 0x14061d078: mov r11, r10
    r11 = v3454;

    // 0x14061d085: mov r10, rax
    r10 = v3405;

    // 0x14061d08f: xor r10, r8
    r10 = t64;

    // 0x14061d092: imul r10, r8
    r10 = t65;

    // 0x14061d096: mov rcx, r10
    rcx = v3489;

    // 0x14061d099: shr rcx, 0x3c
    rcx = t66;

    // 0x14061d09d: mov rdx, r10
    rdx = v3489;

    // 0x14061d0a0: shr rdx, 0x20
    rdx = t67;

    // 0x14061d0a4: shr rdx, cl
    rdx = t68;

    // 0x14061d0b1: xor rdi, rsi
    rdi = t69;

    // 0x14061d0b4: xor rdx, r10
    rdx = t70;

    // 0x14061d0b7: imul rdx, r8
    rdx = t71;

    // 0x14061d0bb: xor rdx, r11
    rdx = t72;

    // 0x14061d0be: mov rbx, r11
    rbx = v3465;

    // 0x14061d0cf: mov r10, rax
    r10 = v3405;

    // 0x14061d0d2: xor r10, rsi
    r10 = t73;

    // 0x14061d0d5: imul r10, rsi
    r10 = t74;

    // 0x14061d0d9: mov rcx, r10
    rcx = v3569;

    // 0x14061d0dc: shr rcx, 0x3c
    rcx = t75;

    // 0x14061d0e0: mov r11, r10
    r11 = v3569;

    // 0x14061d0e3: shr r11, 0x20
    r11 = t76;

    // 0x14061d0e7: shr r11, cl
    r11 = t77;

    // 0x14061d0f4: xor r8, rdx
    r8 = t78;

    // 0x14061d0f7: xor r11, r10
    r11 = t79;

    // 0x14061d0fa: imul r11, rsi
    r11 = t80;

    // 0x14061d0fe: xor r11, rbx
    r11 = t81;

    // 0x14061d10b: xor r10, r11
    r10 = t82;

    // 0x14061d10e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14061d113: mov rsi, rcx
    rsi = v3634;

    // 0x14061d116: mov rbx, rcx
    rbx = v3634;

    // 0x14061d119: xor rsi, r9
    rsi = t83;

    // 0x14061d11c: imul rsi, r9
    rsi = t84;

    // 0x14061d120: mov rcx, rsi
    rcx = v3647;

    // 0x14061d123: shr rcx, 0x3c
    rcx = t85;

    // 0x14061d127: mov rdx, rsi
    rdx = v3647;

    // 0x14061d12a: shr rdx, 0x20
    rdx = t86;

    // 0x14061d12e: shr rdx, cl
    rdx = t87;

    // 0x14061d131: xor rdx, rsi
    rdx = t88;

    // 0x14061d13e: mov r11, rbx
    r11 = v3638;

    // 0x14061d141: xor r11, rsi
    r11 = t89;

    // 0x14061d144: imul r11, rsi
    r11 = t90;

    // 0x14061d148: mov rcx, r11
    rcx = v3694;

    // 0x14061d14b: shr rcx, 0x3c
    rcx = t91;

    // 0x14061d14f: mov rax, r11
    rax = v3694;

    // 0x14061d152: shr rax, 0x20
    rax = t92;

    // 0x14061d156: shr rax, cl
    rax = t93;

    // 0x14061d159: imul rdx, r9
    rdx = t94;

    // 0x14061d15d: xor rax, r11
    rax = t95;

    // 0x14061d160: imul rax, rsi
    rax = t96;

    // 0x14061d164: xor rdx, rax
    rdx = t97;

    // 0x14061d178: mov r9, rbx
    r9 = v3638;

    // 0x14061d17b: xor r9, rsi
    r9 = t98;

    // 0x14061d17e: imul r9, rsi
    r9 = t99;

    // 0x14061d182: mov rcx, r9
    rcx = v3767;

    // 0x14061d185: shr rcx, 0x3c
    rcx = t100;

    // 0x14061d189: mov r11, r9
    r11 = v3767;

    // 0x14061d18c: shr r11, 0x20
    r11 = t101;

    // 0x14061d190: shr r11, cl
    r11 = t102;

    // 0x14061d19d: xor rcx, rdx
    rcx = t103;

    // 0x14061d1a0: xor r11, r9
    r11 = t104;

    // 0x14061d1a3: imul r11, rsi
    r11 = t105;

    // 0x14061d1a7: xor r11, rax
    r11 = t106;

    // 0x14061d1bb: xor rdx, r11
    rdx = t107;

    // 0x14061d1be: or rdx, rcx
    rdx = t108;

    // 0x14061d1cb: mov r9, rbx
    r9 = v3638;

    // 0x14061d1ce: xor r9, rsi
    r9 = t109;

    // 0x14061d1d1: imul r9, rsi
    r9 = t110;

    // 0x14061d1d5: mov rcx, r9
    rcx = v3861;

    // 0x14061d1d8: shr rcx, 0x3c
    rcx = t111;

    // 0x14061d1dc: mov r11, r9
    r11 = v3861;

    // 0x14061d1df: shr r11, 0x20
    r11 = t112;

    // 0x14061d1e3: shr r11, cl
    r11 = t113;

    // 0x14061d1e6: xor r11, r9
    r11 = t114;

    // 0x14061d1e9: imul r11, rsi
    r11 = t115;

    // 0x14061d1ed: xor r11, rax
    r11 = t116;

    // 0x14061d1fa: xor rcx, r11
    rcx = t117;

    // 0x14061d1fd: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x14061d201: add rsi, r14
    rsi = t118;

    // 0x14061d217: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2972;

    // 0x14061d220: mov r14, r13
    r14 = v2807;

    // 0x14061d223: or rcx, rdx
    rcx = t119;

    // 0x14061d22b: sete cl
    rcx = t120;

    // 0x14061d22e: or r8, rdi
    r8 = t121;

    // 0x14061d231: and ecx, esi
    rcx = t122;

    // 0x14061d244: or rcx, rax
    rcx = t123;

    // 0x14061d253: or r8, r10
    r8 = t124;

    // 0x14061d256: sete al
    rax = t125;

    // 0x14061d260: setne bl
    rbx = t126;

    // 0x14061d263: or bl, sil
    rbx = t126;

    // 0x14061d266: and bl, dl
    rbx = t127;

    // 0x14061d268: movzx edx, bl
    rdx = t128;

    // 0x14061d272: or rdx, rcx
    rdx = t129;

    // 0x14061d286: imul rcx, rdx
    rcx = t130;

    // 0x14061d294: add rdx, rcx
    rdx = t131;

    // 0x14061d297: mov r9, rdx
    r9 = v4118;

    // 0x14061d2a7: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14061d2b9: mov rdx, rdi
    rdx = v4141;

    // 0x14061d2d0: mov r10, qword ptr [rbp - 0x18]
    r10 = v2925;

    // 0x14061d2d4: imul rsi, r10
    rsi = v4172;

    // 0x14061d2e2: imul r9, qword ptr [r12 + 0x48]
    r9 = t132;

    // 0x14061d2ef: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14061d2fb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14061d307: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14061d313: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14061d322: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14061d331: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14061d340: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14061d34f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x14061d353: mov rax, qword ptr [rbp - 0x10]
    rax = v2940;

    // 0x14061d372: mov rsi, r14
    rsi = v3964;

    // 0x14061d37c: mov rax, rdi
    rax = v4141;

    // 0x14061d38f: imul rdx, r10
    rdx = v4363;

    // 0x14061d3b9: mov r8, qword ptr [rbp - 0x38]
    r8 = v2811;

    // 0x14061d3bd: mov r9, r8
    r9 = v4429;

    // 0x14061d3c0: sub r9, rdi
    r9 = t133;

    // 0x14061d3cd: add r9, rdx
    r9 = t134;

    // 0x14061d3d7: mov r12, r9
    r12 = v4443;

    // 0x14061d3da: imul r12, r10
    r12 = v4462;

    // 0x14061d3e8: add r10, r13
    r10 = t135;

    // 0x14061d3eb: add r10, rdi
    r10 = t136;

    // 0x14061d3f2: sub rsi, r13
    rsi = t137;

    // 0x14061d451: or r11, rcx
    r11 = v4595;

    // 0x14061d478: or r11, rax
    r11 = v4687;

    // 0x14061d485: mov r14, r11
    r14 = v4703;

    // 0x14061d488: xor r14, rbx
    r14 = v4710;

    // 0x14061d48f: mov rcx, r14
    rcx = v4721;

    // 0x14061d496: mov rax, r14
    rax = v4721;

    // 0x14061d4b1: mov r15, r11
    r15 = v4703;

    // 0x14061d4b4: xor r15, r14
    r15 = v4761;

    // 0x14061d4bb: mov rcx, r15
    rcx = v4772;

    // 0x14061d4c2: mov rbx, r15
    rbx = v4772;

    // 0x14061d4ed: mov r15, r11
    r15 = v4703;

    // 0x14061d4f0: xor r15, rax
    r15 = v4828;

    // 0x14061d4f7: mov rcx, r15
    rcx = v4839;

    // 0x14061d4fe: mov r12, r15
    r12 = v4839;

    // 0x14061d505: shr r12, cl
    r12 = v4854;

    // 0x14061d521: or rcx, r14
    rcx = v4821;

    // 0x14061d531: xor r11, r14
    r11 = v4911;

    // 0x14061d538: mov rcx, r11
    rcx = v4920;

    // 0x14061d53f: mov r15, r11
    r15 = v4920;

    // 0x14061d56a: mov rax, r11
    rax = v4986;

    // 0x14061d571: imul rax, rsi
    rax = v4488;

    // 0x14061d575: sub r8, rax
    r8 = t138;

    // 0x14061d578: add rax, qword ptr [rbp - 0x50]
    rax = t139;

    // 0x14061d57c: mov r12, qword ptr [rbp - 0x18]
    r12 = v2925;

    // 0x14061d580: imul r8, r12
    r8 = v5010;

    // 0x14061d592: mov r13, qword ptr [rbp - 0x28]
    r13 = v3964;

    // 0x14061d59d: mov r8, qword ptr [rbp - 0x78]
    r8 = v4137;

    // 0x14061d5b5: imul r15, r11
    r15 = v5067;

    // 0x14061d5b9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4141;

    // 0x14061d5c9: imul r14, r12
    r14 = v5083;

    // 0x14061d5de: mov rbx, rsi
    rbx = v4488;

    // 0x14061d5e1: sub rbx, rdi
    rbx = t140;

    // 0x14061d5ee: add rbx, rsi
    rbx = t141;

    // 0x14061d5f1: imul rbx, r11
    rbx = v5135;

    // 0x14061d5f5: sub r9, rbx
    r9 = t142;

    // 0x14061d5f8: add rbx, r10
    rbx = t143;

    // 0x14061d61b: imul rax, r11
    rax = v5182;

    // 0x14061d628: mov rdx, r12
    rdx = v5026;

    // 0x14061d62b: imul rsi, r12
    rsi = v5202;

    // 0x14061d645: imul r9, rdx
    r9 = v5147;

    // 0x14061d6c5: or r9, rcx
    r9 = v5408;

    // 0x14061d6ea: or r9, rcx
    r9 = v5509;

    // 0x14061d6f7: mov r10, r9
    r10 = v5516;

    // 0x14061d6fa: xor r10, r8
    r10 = v5523;

    // 0x14061d701: mov rcx, r10
    rcx = v5534;

    // 0x14061d708: mov rsi, r10
    rsi = v5534;

    // 0x14061d723: mov rbx, r9
    rbx = v5516;

    // 0x14061d726: xor rbx, r10
    rbx = v5574;

    // 0x14061d72d: mov rcx, rbx
    rcx = v5585;

    // 0x14061d734: mov r8, rbx
    r8 = v5585;

    // 0x14061d752: mov rbx, r9
    rbx = v5516;

    // 0x14061d755: xor rbx, r10
    rbx = v5632;

    // 0x14061d75c: mov rcx, rbx
    rcx = v5643;

    // 0x14061d763: mov r14, rbx
    r14 = v5643;

    // 0x14061d793: or r10, rcx
    r10 = v5674;

    // 0x14061d7a4: xor r9, r10
    r9 = v5724;

    // 0x14061d7ab: mov rcx, r9
    rcx = v5733;

    // 0x14061d7b2: mov rbx, r9
    rbx = v5733;

    // 0x14061d7dd: add rdi, qword ptr [rbp - 0x38]
    rdi = t144;

    // 0x14061d7eb: add rsi, qword ptr [rbp - 0x50]
    rsi = t145;

    // 0x14061d7ef: add rsi, rax
    rsi = t146;

    // 0x14061d7f2: mov r14, qword ptr [rbp - 0x10]
    r14 = t147;

    // 0x14061d7f6: imul r14, rcx
    r14 = v5839;

    // 0x14061d7fa: sub rdi, r14
    rdi = t148;

    // 0x14061d7fd: mov r15, qword ptr [rbp - 0x18]
    r15 = v2925;

    // 0x14061d801: imul rdi, r15
    rdi = v5845;

    // 0x14061d805: add r14, rsi
    r14 = t149;

    // 0x14061d85c: sub rsi, rdx
    rsi = t150;

    // 0x14061d85f: imul rsi, rcx
    rsi = v6011;

    // 0x14061d86a: mov rax, r10
    rax = v6023;

    // 0x14061d870: lea rcx, [rsi + rdx]
    rcx = t151;

    // 0x14061d874: sub rax, rsi
    rax = t152;

    // 0x14061d877: imul rax, r15
    rax = v6037;

    // 0x14061d8d6: mov r11, qword ptr [rbp - 0x28]
    r11 = v3964;

    // 0x14061d8ee: mov rsi, r10
    rsi = v6023;

    // 0x14061d8f1: mov rax, r10
    rax = v6023;

    // 0x14061d8f4: mov r9, qword ptr [rbp - 0x70]
    r9 = v4254;

    // 0x14061d8fb: mov rcx, rax
    rcx = v6230;

    // 0x14061d90e: mov r10, qword ptr [rbp - 0x20]
    r10 = v2972;

    // 0x14061d91b: imul rdx, rcx
    rdx = v6250;

    // 0x14061d942: imul rdx, rcx
    rdx = v6310;

    // 0x14061d959: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4137;

    // 0x14061d980: imul rdx, qword ptr [rbp - 0x48]
    rdx = v6367;

    // 0x14061d99c: mov rbx, rcx
    rbx = v6425;

    // 0x14061d99f: mov r9, qword ptr [rbp - 0x90]
    r9 = v4280;

    // 0x14061d9a6: mov rcx, r9
    rcx = v6435;

    // 0x14061d9b7: mov rax, rcx
    rax = v6439;

    // 0x14061d9bd: mov rsi, rax
    rsi = v6450;

    // 0x14061d9c8: imul rbx, r10
    rbx = v6433;

    // 0x14061d9fa: add rax, rsi
    rax = v6455;

    // 0x14061da27: mov r11, rax
    r11 = v6509;

    // 0x14061da2e: mov r10, rax
    r10 = v6509;

    // 0x14061da70: mov r15, rax
    r15 = v6509;

    // 0x14061db0f: mov rax, rdx
    rax = v6904;

    // 0x14061db22: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6942;

    // 0x14061db31: mov r14, qword ptr [rbp - 0x98]
    r14 = v3405;

    // 0x14061db38: mov rdi, r14
    rdi = v6956;

    // 0x14061db3b: xor rdi, rsi
    rdi = t153;

    // 0x14061db3e: imul rdi, rsi
    rdi = t154;

    // 0x14061db42: mov rcx, rdi
    rcx = v6967;

    // 0x14061db45: shr rcx, 0x3c
    rcx = t155;

    // 0x14061db49: mov rax, rdi
    rax = v6967;

    // 0x14061db4c: shr rax, 0x20
    rax = t156;

    // 0x14061db50: shr rax, cl
    rax = t157;

    // 0x14061db6a: xor rax, rdi
    rax = t158;

    // 0x14061db6d: imul rax, rsi
    rax = t159;

    // 0x14061db7b: mov rsi, r14
    rsi = v6956;

    // 0x14061db7e: xor rsi, rdx
    rsi = t160;

    // 0x14061db81: imul rsi, rdx
    rsi = t161;

    // 0x14061db85: mov rcx, rsi
    rcx = v7047;

    // 0x14061db88: shr rcx, 0x3c
    rcx = t162;

    // 0x14061db8c: mov rdi, rsi
    rdi = v7047;

    // 0x14061db8f: shr rdi, 0x20
    rdi = t163;

    // 0x14061db93: shr rdi, cl
    rdi = t164;

    // 0x14061db96: xor rdi, rsi
    rdi = t165;

    // 0x14061db99: imul rdi, rdx
    rdi = t166;

    // 0x14061db9d: xor rdi, rax
    rdi = t167;

    // 0x14061dbaa: mov r8, r14
    r8 = v6956;

    // 0x14061dbad: xor r8, rsi
    r8 = t168;

    // 0x14061dbb0: imul r8, rsi
    r8 = t169;

    // 0x14061dbb4: mov rcx, r8
    rcx = v7105;

    // 0x14061dbb7: shr rcx, 0x3c
    rcx = t170;

    // 0x14061dbbb: mov rdx, r8
    rdx = v7105;

    // 0x14061dbbe: shr rdx, 0x20
    rdx = t171;

    // 0x14061dbc2: shr rdx, cl
    rdx = t172;

    // 0x14061dbcf: xor rcx, rdi
    rcx = t173;

    // 0x14061dbd2: mov r9, rcx
    r9 = v7136;

    // 0x14061dbdc: xor rdx, r8
    rdx = t174;

    // 0x14061dbdf: imul rdx, rsi
    rdx = t175;

    // 0x14061dbe3: xor rdx, rax
    rdx = t176;

    // 0x14061dbf0: mov rdi, r14
    rdi = v6956;

    // 0x14061dbf3: xor rdi, rsi
    rdi = t177;

    // 0x14061dbf6: imul rdi, rsi
    rdi = t178;

    // 0x14061dbfa: mov rcx, rdi
    rcx = v7185;

    // 0x14061dbfd: shr rcx, 0x3c
    rcx = t179;

    // 0x14061dc01: mov r8, rdi
    r8 = v7185;

    // 0x14061dc04: shr r8, 0x20
    r8 = t180;

    // 0x14061dc08: shr r8, cl
    r8 = t181;

    // 0x14061dc15: xor rcx, rdx
    rcx = t182;

    // 0x14061dc18: mov r10, rcx
    r10 = v7216;

    // 0x14061dc22: xor r8, rdi
    r8 = t183;

    // 0x14061dc25: imul r8, rsi
    r8 = t184;

    // 0x14061dc29: xor r8, rax
    r8 = t185;

    // 0x14061dc36: xor r15, r8
    r15 = t186;

    // 0x14061dc39: mov r8, qword ptr [rbp - 0x28]
    r8 = v3964;

    // 0x14061dc56: mov r11, rbx
    r11 = v7289;

    // 0x14061dc59: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3379;

    // 0x14061dc5d: sub r11, rdi
    r11 = t187;

    // 0x14061dc60: imul r11, rcx
    r11 = v7295;

    // 0x14061dc64: mov rcx, r10
    rcx = v7223;

    // 0x14061dc67: or rcx, r9
    rcx = t188;

    // 0x14061dc6a: or rcx, r15
    rcx = t189;

    // 0x14061dc72: sete cl
    rcx = t190;

    // 0x14061dc75: and ecx, edx
    rcx = t191;

    // 0x14061dc77: mov r10, rcx
    r10 = v7328;

    // 0x14061dc88: mov rsi, r14
    rsi = v6956;

    // 0x14061dc8b: xor rsi, rdx
    rsi = t192;

    // 0x14061dc8e: imul rsi, rdx
    rsi = t193;

    // 0x14061dc92: mov rcx, rsi
    rcx = v7359;

    // 0x14061dc95: shr rcx, 0x3c
    rcx = t194;

    // 0x14061dc99: mov r9, rsi
    r9 = v7359;

    // 0x14061dc9c: shr r9, 0x20
    r9 = t195;

    // 0x14061dca0: shr r9, cl
    r9 = t196;

    // 0x14061dca3: xor r9, rsi
    r9 = t197;

    // 0x14061dca6: imul r9, rdx
    r9 = t198;

    // 0x14061dcaa: xor r9, rax
    r9 = t199;

    // 0x14061dcad: add rdi, r11
    rdi = t200;

    // 0x14061dcb0: sub r9, rdi
    r9 = t201;

    // 0x14061dcbd: add rax, r9
    rax = t202;

    // 0x14061dcca: mov rsi, r14
    rsi = v6956;

    // 0x14061dccd: xor rsi, rdx
    rsi = t203;

    // 0x14061dcd0: imul rsi, rdx
    rsi = t204;

    // 0x14061dcd4: mov rcx, rsi
    rcx = v7443;

    // 0x14061dcd7: shr rcx, 0x3c
    rcx = t205;

    // 0x14061dcdb: mov r9, rsi
    r9 = v7443;

    // 0x14061dcde: shr r9, 0x20
    r9 = t206;

    // 0x14061dce2: shr r9, cl
    r9 = t207;

    // 0x14061dce8: mov r12, qword ptr [rbp - 0x48]
    r12 = v2863;

    // 0x14061dcef: mov r8, qword ptr [rbp - 0x88]
    r8 = v4048;

    // 0x14061dcf6: and r8d, r12d
    r8 = t208;

    // 0x14061dcf9: xor r9, rsi
    r9 = t209;

    // 0x14061dcfc: imul r9, rdx
    r9 = t210;

    // 0x14061dd00: xor r9, qword ptr [rbp - 0x60]
    r9 = t211;

    // 0x14061dd04: imul rax, r10
    rax = t212;

    // 0x14061dd08: add rdi, rax
    rdi = t213;

    // 0x14061dd15: sub r13, rdi
    r13 = t214;

    // 0x14061dd1c: imul r13, r14
    r13 = v7525;

    // 0x14061dd24: sub r9, rdi
    r9 = t215;

    // 0x14061dd27: sub r9, r13
    r9 = t216;

    // 0x14061dd34: add rdx, r9
    rdx = t217;

    // 0x14061dd37: imul rdx, r8
    rdx = t218;

    // 0x14061dd3b: mov r10, r8
    r10 = v7486;

    // 0x14061dd45: lea r9, [rdx + r13]
    r9 = t219;

    // 0x14061dd49: add rdi, r9
    rdi = t220;

    // 0x14061dd56: sub rsi, rdi
    rsi = t221;

    // 0x14061dd63: mov r12, qword ptr [rbp - 0x100]
    r12 = v3638;

    // 0x14061dd6a: xor r12, r8
    r12 = t222;

    // 0x14061dd6d: imul r12, r8
    r12 = t223;

    // 0x14061dd71: mov rcx, r12
    rcx = v7624;

    // 0x14061dd74: shr rcx, 0x3c
    rcx = t224;

    // 0x14061dd78: mov rdi, r12
    rdi = v7624;

    // 0x14061dd7b: shr rdi, 0x20
    rdi = t225;

    // 0x14061dd7f: shr rdi, cl
    rdi = t226;

    // 0x14061dd82: xor rdi, r12
    rdi = t227;

    // 0x14061dd85: imul rdi, r8
    rdi = t228;

    // 0x14061dd89: xor rdi, qword ptr [rbp - 0xf8]
    rdi = t229;

    // 0x14061dd90: add rax, r11
    rax = t230;

    // 0x14061dd93: sub rdi, qword ptr [rbp - 0x80]
    rdi = t231;

    // 0x14061dd97: mov rcx, rdi
    rcx = v7679;

    // 0x14061dd9a: sub rcx, rax
    rcx = t232;

    // 0x14061dd9d: sub rcx, r13
    rcx = t233;

    // 0x14061dda0: sub rcx, rdx
    rcx = t234;

    // 0x14061dda3: add rax, qword ptr [rbp - 0xb0]
    rax = t235;

    // 0x14061ddaa: add rax, r9
    rax = t236;

    // 0x14061ddad: mov r9, qword ptr [rbp - 0xa0]
    r9 = v4003;

    // 0x14061ddb4: imul rsi, r9
    rsi = v7605;

    // 0x14061ddb8: sub rcx, rsi
    rcx = t237;

    // 0x14061ddbb: add rax, rsi
    rax = t238;

    // 0x14061ddc8: add r12, rax
    r12 = t239;

    // 0x14061ddd5: add rcx, rax
    rcx = t240;

    // 0x14061ddd8: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3985;

    // 0x14061dddf: imul rcx, rdx
    rcx = t241;

    // 0x14061dde3: add r12, rcx
    r12 = t242;

    // 0x14061dde6: mov rax, qword ptr [rbp - 0x28]
    rax = v3964;

    // 0x14061ddf2: mov rax, qword ptr [rbp - 0x18]
    rax = v6818;

    // 0x14061ddf9: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4228;

    // 0x14061de00: sub rax, rcx
    rax = t243;

    // 0x14061de03: or r10, r14
    r10 = t244;

    // 0x14061de0a: imul rax, r10
    rax = t245;

    // 0x14061de0e: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4293;

    // 0x14061de15: sub r8, rcx
    r8 = t246;

    // 0x14061de18: sub r8, rax
    r8 = t247;

    // 0x14061de1b: imul r8, r9
    r8 = v7855;

    // 0x14061de1f: add r8, rax
    r8 = t248;

    // 0x14061de22: add rcx, r8
    rcx = t249;

    // 0x14061de25: neg r8
    r8 = t250;

    // 0x14061de28: imul r8, rdx
    r8 = t251;

    // 0x14061de2c: add r8, rcx
    r8 = t252;

    // 0x14061de2f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3405;

    // 0x14061de36: mov eax, ecx
    rax = t253;

    // 0x14061de38: and eax, 0x634b9577
    rax = t254;

    // 0x14061de3d: add rax, rax
    rax = t255;

    // 0x14061de4a: lea rsi, [rcx + r9]
    rsi = t256;

    // 0x14061de4e: mov r11, rsi
    r11 = v7926;

    // 0x14061de51: sub rsi, rax
    rsi = t257;

    // 0x14061de5e: and r11, rax
    r11 = t258;

    // 0x14061de61: mov rdx, rcx
    rdx = v7903;

    // 0x14061de64: shr rdx, 0x21
    rdx = t259;

    // 0x14061de68: mov r13, rcx
    r13 = v7903;

    // 0x14061de6b: shr r13, 0x20
    r13 = t260;

    // 0x14061de6f: and r13d, 0x44e63867
    r13 = t261;

    // 0x14061de79: adc edx, 0
    rdx = t262;

    // 0x14061de7c: and rsi, rax
    rsi = t263;

    // 0x14061de82: sbb edx, r13d
    rdx = t264;

    // 0x14061de85: mov rax, qword ptr [rbp - 0x58]
    rax = v6396;

    // 0x14061de89: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6469;

    // 0x14061de90: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7006;

    // 0x14061de9b: add edx, 0x22731c33
    rdx = t265;

    // 0x14061dea1: shl rdx, 0x21
    rdx = t266;

    // 0x14061dea5: or rdx, rsi
    rdx = t267;

    // 0x14061dea8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4241;

    // 0x14061deaf: sub rsi, rdx
    rsi = t268;

    // 0x14061deb2: mov r14, qword ptr [rbp - 0x110]
    r14 = v4092;

    // 0x14061deb9: imul rsi, r14
    rsi = t269;

    // 0x14061debd: add rsi, rdx
    rsi = t270;

    // 0x14061dec0: mov r13, rsi
    r13 = v8070;

    // 0x14061dec3: sub rcx, rdx
    rcx = t271;

    // 0x14061dec6: imul rcx, r14
    rcx = t272;

    // 0x14061deca: add rcx, rdx
    rcx = t273;

    // 0x14061decd: mov rsi, rcx
    rsi = v8092;

    // 0x14061ded0: or r15, qword ptr [rbp - 0xc0]
    r15 = t274;

    // 0x14061ded7: mov dl, byte ptr [rbp - 1]
    rdx = t275;

    // 0x14061dedf: mov cl, byte ptr [rbp - 2]
    rcx = t276;

    // 0x14061dee2: or dl, cl
    rdx = t275;

    // 0x14061dee4: mov r9d, edx
    r9 = t277;

    // 0x14061dee7: or r15, qword ptr [rbp - 0xc8]
    r15 = t278;

    // 0x14061deee: mov r11, qword ptr [rbp - 0xf0]
    r11 = v2673;

    // 0x14061df00: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4213;

    // 0x14061df12: setne dl
    rdx = t279;

    // 0x14061df15: or dl, cl
    rdx = t279;

    // 0x14061df17: and r9b, al
    r9 = t280;

    // 0x14061df1a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4079;

    // 0x14061df21: and cl, r9b
    rcx = t281;

    // 0x14061df24: movzx esi, cl
    rsi = t282;

    // 0x14061df27: movzx edx, dl
    rdx = t283;

    // 0x14061df2a: and edx, esi
    rdx = t284;

    // 0x14061df2c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3985;

    // 0x14061df33: or edx, r8d
    rdx = t285;

    // 0x14061df40: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4137;

    // 0x14061df48: imul rsi, rdx
    rsi = t286;

    // 0x14061df4c: add rsi, rcx
    rsi = t287;

    // 0x14061df56: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6818;

    // 0x14061df5a: mov rdx, rcx
    rdx = v8280;

    // 0x14061df82: or rcx, rdx
    rcx = v8320;

    // 0x14061df85: mov rax, qword ptr [rbp - 0x128]
    rax = v4267;

    // 0x14061df8c: sub rax, rcx
    rax = t288;

    // 0x14061df8f: imul rax, r14
    rax = t289;

    // 0x14061df93: add rax, rcx
    rax = t290;

    // 0x14061dfab: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4280;

    // 0x14061dfbd: mov r14, qword ptr [rbp - 0x20]
    r14 = v7276;

    // 0x14061dfc1: imul rbx, r14
    rbx = v8384;

    // 0x14061dfd2: mov r15, qword ptr [rbp - 0x68]
    r15 = v7328;

    // 0x14061dfd6: imul r10, r15
    r10 = t291;

    // 0x14061dfda: or r15, r14
    r15 = t292;

    // 0x14061dff3: add r9, rsi
    r9 = v8380;

    // 0x14061e019: mov rdx, rcx
    rdx = v8441;

    // 0x14061e01c: add rdx, r15
    rdx = v8454;

    // 0x14061e01f: add rax, rdx
    rax = v8460;

    // 0x14061e022: mov r13, qword ptr [rbp - 0x60]
    r13 = v7823;

    // 0x14061e026: imul rax, r13
    rax = t293;

    // 0x14061e02a: sub rdx, rax
    rdx = t294;

    // 0x14061e02d: add rdx, qword ptr [rbp - 0x10]
    rdx = t295;

    // 0x14061e031: sub r15, rax
    r15 = t294;

    // 0x14061e034: add rax, r9
    rax = v8488;

    // 0x14061e037: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4003;

    // 0x14061e03e: imul rdx, rcx
    rdx = v8500;

    // 0x14061e042: sub r15, rdx
    r15 = t296;

    // 0x14061e045: add rax, rdx
    rax = t297;

    // 0x14061e048: mov rdx, r8
    rdx = v8239;

    // 0x14061e04b: imul r15, r8
    r15 = t298;

    // 0x14061e04f: add rax, r15
    rax = t299;

    // 0x14061e059: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4306;

    // 0x14061e060: mov r8, qword ptr [rbp - 0x40]
    r8 = v6833;

    // 0x14061e064: sub r8, rsi
    r8 = t300;

    // 0x14061e067: imul r8, r13
    r8 = t301;

    // 0x14061e06b: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14061e06f: sub rax, rsi
    rax = t302;

    // 0x14061e072: sub rax, r8
    rax = t303;

    // 0x14061e075: mov r9, r8
    r9 = v8583;

    // 0x14061e078: imul rax, rcx
    rax = v8597;

    // 0x14061e07c: mov r8, rcx
    r8 = v8524;

    // 0x14061e07f: add rax, r9
    rax = t304;

    // 0x14061e082: add rsi, rax
    rsi = t305;

    // 0x14061e085: neg rax
    rax = t306;

    // 0x14061e088: imul rax, rdx
    rax = t307;

    // 0x14061e08c: add rax, rsi
    rax = t308;

    // 0x14061e0a0: sub rax, qword ptr [rbp - 0x80]
    rax = t309;

    // 0x14061e0a4: imul rax, r14
    rax = v8662;

    // 0x14061e0a8: sub rdi, rax
    rdi = t310;

    // 0x14061e0b5: add rdi, rcx
    rdi = t311;

    // 0x14061e0b8: add rax, qword ptr [rbp - 0xb0]
    rax = t312;

    // 0x14061e0c9: add rcx, rax
    rcx = t313;

    // 0x14061e0cc: imul rdi, rdx
    rdi = t314;

    // 0x14061e0d0: mov rsi, rdx
    rsi = v8546;

    // 0x14061e0d3: add rcx, rdi
    rcx = t315;

    // 0x14061e0e7: imul rax, r14
    rax = v8735;

    // 0x14061e0eb: sub rbx, r10
    rbx = t316;

    // 0x14061e0f8: add rcx, rbx
    rcx = t317;

    // 0x14061e0fb: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8751;

    // 0x14061e100: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7486;

    // 0x14061e107: or rdi, r8
    rdi = t318;

    // 0x14061e10a: sub rbx, rcx
    rbx = t319;

    // 0x14061e117: add rdx, rbx
    rdx = t320;

    // 0x14061e11a: imul rdx, rdi
    rdx = t321;

    // 0x14061e11e: sub rbx, rdx
    rbx = t322;

    // 0x14061e121: imul rbx, rsi
    rbx = t323;

    // 0x14061e129: add rax, r10
    rax = t324;

    // 0x14061e12c: add rax, rcx
    rax = t325;

    // 0x14061e12f: add rax, rdx
    rax = t326;

    // 0x14061e132: add rax, rbx
    rax = t327;

    // 0x14061e13f: add rcx, rax
    rcx = t328;

    // 0x14061e142: add rcx, r12
    rcx = t329;

    // 0x14061e145: mov r12, r11
    r12 = v8139;

    // 0x14061e14f: pop rbp
    rbp = v2057;

    // 0x14039096e: mov rsp, r12
    rsp = v8864;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7895;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8078;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8174;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8100;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8355;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8552;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8641;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039097e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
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
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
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
    *(uint8_t*)0x7fff001feecf = t351;
    *(uint8_t*)0x7fff001feece = t352;
    *(uint8_t*)0x7fff001feecd = t353;
    *(uint8_t*)0x7fff001feecc = t354;
    *(uint8_t*)0x7fff001feecb = t355;
    *(uint8_t*)0x7fff001feeca = t356;
    *(uint8_t*)0x7fff001feec9 = t357;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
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
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t372;
    *(uint8_t*)0x7fff001fef3e = t373;
    *(uint8_t*)0x7fff001fef3d = t374;
    *(uint8_t*)0x7fff001fef3c = t375;
    *(uint8_t*)0x7fff001fef3b = t376;
    *(uint8_t*)0x7fff001fef3a = t377;
    *(uint8_t*)0x7fff001fef39 = t378;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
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
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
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
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb6 = t408;
    *(uint8_t*)0x7fff001fefb5 = t409;
    *(uint8_t*)0x7fff001fefb4 = t410;
    *(uint8_t*)0x7fff001fefb3 = t411;
    *(uint8_t*)0x7fff001fefb2 = t412;
    *(uint8_t*)0x7fff001fefb1 = t413;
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

    // 0x14048c9f5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b56598: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b565a9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14061ce32: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14061ce4d: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t414;
    *(uint8_t*)0x7fff001fede6 = t415;
    *(uint8_t*)0x7fff001fede5 = t416;
    *(uint8_t*)0x7fff001fede4 = t417;
    *(uint8_t*)0x7fff001fede3 = t418;
    *(uint8_t*)0x7fff001fede2 = t419;
    *(uint8_t*)0x7fff001fede1 = t420;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14061ce66: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t421;
    *(uint8_t*)0x7fff001fedfe = t422;
    *(uint8_t*)0x7fff001fedfd = t423;
    *(uint8_t*)0x7fff001fedfc = t424;
    *(uint8_t*)0x7fff001fedfb = t425;
    *(uint8_t*)0x7fff001fedfa = t426;
    *(uint8_t*)0x7fff001fedf9 = t427;
    *(uint64_t*)0x7fff001fedf8 = v2811;

    // 0x14061ce74: cmp r13, rax
    *(bytes<0>*)<sym> = 0x75c2e6acc4b914c7;

    // 0x14061ce87: cmp r13, rax
    *(bytes<0>*)<sym> = 0x75c2e6acc4b914c8;

    // 0x14061ce8d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v2863;

    // 0x14061ce9d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x88060ba03748a3c4;

    // 0x14061cea3: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x14061ceb0: cmp r13, rax
    *(bytes<0>*)<sym> = 0x88060ba03748a3c3;

    // 0x14061ceb6: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14061cebe: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2925;

    // 0x14061cec9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t428;
    *(uint8_t*)0x7fff001fee26 = t429;
    *(uint8_t*)0x7fff001fee25 = t430;
    *(uint8_t*)0x7fff001fee24 = t431;
    *(uint8_t*)0x7fff001fee23 = t432;
    *(uint8_t*)0x7fff001fee22 = t433;
    *(uint8_t*)0x7fff001fee21 = t434;
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x14061ced9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x11f2a77da918557a;

    // 0x14061cedf: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x14061d008: cmp r10, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x14061d034: and r14d, esi
    *(bytes<0>*)<sym> = t436;

    // 0x14061d03b: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t437;
    *(uint8_t*)0x7fff001fedb6 = t438;
    *(uint8_t*)0x7fff001fedb5 = t439;
    *(uint8_t*)0x7fff001fedb4 = t440;
    *(uint8_t*)0x7fff001fedb3 = t441;
    *(uint8_t*)0x7fff001fedb2 = t442;
    *(uint8_t*)0x7fff001fedb1 = t443;
    *(uint64_t*)0x7fff001fedb0 = v3379;

    // 0x14061d088: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t444;
    *(uint8_t*)0x7fff001fed9e = t445;
    *(uint8_t*)0x7fff001fed9d = t446;
    *(uint8_t*)0x7fff001fed9c = t447;
    *(uint8_t*)0x7fff001fed9b = t448;
    *(uint8_t*)0x7fff001fed9a = t449;
    *(uint8_t*)0x7fff001fed99 = t450;
    *(uint64_t*)0x7fff001fed98 = v3405;

    // 0x14061d0c1: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t451;
    *(uint8_t*)0x7fff001fedd6 = t452;
    *(uint8_t*)0x7fff001fedd5 = t453;
    *(uint8_t*)0x7fff001fedd4 = t454;
    *(uint8_t*)0x7fff001fedd3 = t455;
    *(uint8_t*)0x7fff001fedd2 = t456;
    *(uint8_t*)0x7fff001fedd1 = t457;
    *(uint64_t*)0x7fff001fedd0 = v3465;

    // 0x14061d171: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t458;
    *(uint8_t*)0x7fff001fed36 = t459;
    *(uint8_t*)0x7fff001fed35 = t460;
    *(uint8_t*)0x7fff001fed34 = t461;
    *(uint8_t*)0x7fff001fed33 = t462;
    *(uint8_t*)0x7fff001fed32 = t463;
    *(uint8_t*)0x7fff001fed31 = t464;
    *(uint64_t*)0x7fff001fed30 = v3638;

    // 0x14061d1aa: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t465;
    *(uint8_t*)0x7fff001fed3e = t466;
    *(uint8_t*)0x7fff001fed3d = t467;
    *(uint8_t*)0x7fff001fed3c = t468;
    *(uint8_t*)0x7fff001fed3b = t469;
    *(uint8_t*)0x7fff001fed3a = t470;
    *(uint8_t*)0x7fff001fed39 = t471;
    *(uint64_t*)0x7fff001fed38 = v3734;

    // 0x14061d204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t472;
    *(uint8_t*)0x7fff001fed86 = t473;
    *(uint8_t*)0x7fff001fed85 = t474;
    *(uint8_t*)0x7fff001fed84 = t475;
    *(uint8_t*)0x7fff001fed83 = t476;
    *(uint8_t*)0x7fff001fed82 = t477;
    *(uint8_t*)0x7fff001fed81 = t478;
    *(uint64_t*)0x7fff001fed80 = v3919;

    // 0x14061d214: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xc0;

    // 0x14061d231: and ecx, esi
    *(bytes<0>*)<sym> = t479;

    // 0x14061d233: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t480;
    *(uint8_t*)0x7fff001fed8e = t481;
    *(uint8_t*)0x7fff001fed8d = t482;
    *(uint8_t*)0x7fff001fed8c = t483;
    *(uint8_t*)0x7fff001fed8b = t484;
    *(uint8_t*)0x7fff001fed8a = t485;
    *(uint8_t*)0x7fff001fed89 = t486;
    *(uint64_t*)0x7fff001fed88 = v3985;

    // 0x14061d23d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4003;

    // 0x14061d259: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4048;

    // 0x14061d268: movzx edx, bl
    *(bytes<0>*)<sym> = t487;
    *(bytes<0>*)<sym> = t488;

    // 0x14061d26b: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t489;
    *(uint8_t*)0x7fff001fed16 = t490;
    *(uint8_t*)0x7fff001fed15 = t491;
    *(uint8_t*)0x7fff001fed14 = t492;
    *(uint8_t*)0x7fff001fed13 = t493;
    *(uint8_t*)0x7fff001fed12 = t494;
    *(uint8_t*)0x7fff001fed11 = t495;
    *(uint64_t*)0x7fff001fed10 = v4079;

    // 0x14061d275: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t496;
    *(uint8_t*)0x7fff001fed26 = t497;
    *(uint8_t*)0x7fff001fed25 = t498;
    *(uint8_t*)0x7fff001fed24 = t499;
    *(uint8_t*)0x7fff001fed23 = t500;
    *(uint8_t*)0x7fff001fed22 = t501;
    *(uint8_t*)0x7fff001fed21 = t502;
    *(uint64_t*)0x7fff001fed20 = v4092;

    // 0x14061d2bc: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v4141;

    // 0x14061d2db: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v4137;

    // 0x14061d2e8: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t503;
    *(uint8_t*)0x7fff001fed1e = t504;
    *(uint8_t*)0x7fff001fed1d = t505;
    *(uint8_t*)0x7fff001fed1c = t506;
    *(uint8_t*)0x7fff001fed1b = t507;
    *(uint8_t*)0x7fff001fed1a = t508;
    *(uint8_t*)0x7fff001fed19 = t509;
    *(uint64_t*)0x7fff001fed18 = v4213;

    // 0x14061d2f4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t510;
    *(uint8_t*)0x7fff001fed56 = t511;
    *(uint8_t*)0x7fff001fed55 = t512;
    *(uint8_t*)0x7fff001fed54 = t513;
    *(uint8_t*)0x7fff001fed53 = t514;
    *(uint8_t*)0x7fff001fed52 = t515;
    *(uint8_t*)0x7fff001fed51 = t516;
    *(uint64_t*)0x7fff001fed50 = v4228;

    // 0x14061d300: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t517;
    *(uint8_t*)0x7fff001fed2e = t518;
    *(uint8_t*)0x7fff001fed2d = t519;
    *(uint8_t*)0x7fff001fed2c = t520;
    *(uint8_t*)0x7fff001fed2b = t521;
    *(uint8_t*)0x7fff001fed2a = t522;
    *(uint8_t*)0x7fff001fed29 = t523;
    *(uint64_t*)0x7fff001fed28 = v4241;

    // 0x14061d30f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4254;

    // 0x14061d31b: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t524;
    *(uint8_t*)0x7fff001fed0e = t525;
    *(uint8_t*)0x7fff001fed0d = t526;
    *(uint8_t*)0x7fff001fed0c = t527;
    *(uint8_t*)0x7fff001fed0b = t528;
    *(uint8_t*)0x7fff001fed0a = t529;
    *(uint8_t*)0x7fff001fed09 = t530;
    *(uint64_t*)0x7fff001fed08 = v4267;

    // 0x14061d32a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4280;

    // 0x14061d339: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t531;
    *(uint8_t*)0x7fff001fed4e = t532;
    *(uint8_t*)0x7fff001fed4d = t533;
    *(uint8_t*)0x7fff001fed4c = t534;
    *(uint8_t*)0x7fff001fed4b = t535;
    *(uint8_t*)0x7fff001fed4a = t536;
    *(uint8_t*)0x7fff001fed49 = t537;
    *(uint64_t*)0x7fff001fed48 = v4293;

    // 0x14061d348: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t538;
    *(uint8_t*)0x7fff001fed06 = t539;
    *(uint8_t*)0x7fff001fed05 = t540;
    *(uint8_t*)0x7fff001fed04 = t541;
    *(uint8_t*)0x7fff001fed03 = t542;
    *(uint8_t*)0x7fff001fed02 = t543;
    *(uint8_t*)0x7fff001fed01 = t544;
    *(uint64_t*)0x7fff001fed00 = v4306;

    // 0x14061d375: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0xf2;
    *(uint8_t*)0x7fff001fee0e = 0x36;
    *(uint8_t*)0x7fff001fee0d = 0x1a;
    *(uint8_t*)0x7fff001fee0c = 0x95;
    *(uint8_t*)0x7fff001fee0b = 0xc1;
    *(uint8_t*)0x7fff001fee0a = 0x47;
    *(uint8_t*)0x7fff001fee09 = 0x71;
    *(uint64_t*)0x7fff001fee08 = v3964;

    // 0x14061d3d0: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x14061d410: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d418: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d458: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d45e: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d560: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d56d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t545;
    *(uint8_t*)0x7fff001fee26 = t546;
    *(uint8_t*)0x7fff001fee25 = t547;
    *(uint8_t*)0x7fff001fee24 = t548;
    *(uint8_t*)0x7fff001fee23 = t549;
    *(uint8_t*)0x7fff001fee22 = t550;
    *(uint8_t*)0x7fff001fee21 = t551;
    *(uint64_t*)0x7fff001fee20 = v4488;

    // 0x14061d663: add qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t552;
    *(uint8_t*)0x7fff001fee26 = t553;
    *(uint8_t*)0x7fff001fee25 = t554;
    *(uint8_t*)0x7fff001fee24 = t555;
    *(uint8_t*)0x7fff001fee23 = t556;
    *(uint8_t*)0x7fff001fee22 = t557;
    *(uint8_t*)0x7fff001fee21 = t558;
    *(uint64_t*)0x7fff001fee20 = t147;

    // 0x14061d682: cmp r12d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d68a: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d6ca: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d6d0: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d7d2: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d840: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14061d845: cmp r9b, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d8b2: cmp r8b, dil
    *(bytes<0>*)<sym> = 0x2;

    // 0x14061d8b8: cmp r8b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061d8c8: mov byte ptr [rax + rcx], r9b
    *(uint8_t*)0x7fff001fed78 = 0x18;

    // 0x14061d8e7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x11f2a77da9185579;

    // 0x14061d988: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x83;
    *(uint8_t*)0x7fff001fedde = 0xda;
    *(uint8_t*)0x7fff001feddd = 0xe1;
    *(uint8_t*)0x7fff001feddc = 0x14;
    *(uint8_t*)0x7fff001feddb = 0x75;
    *(uint8_t*)0x7fff001fedda = 0x42;
    *(uint8_t*)0x7fff001fedd9 = 0xdb;
    *(uint64_t*)0x7fff001fedd8 = v6396;

    // 0x14061d9cc: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x7c;
    *(uint8_t*)0x7fff001fed5e = 0x25;
    *(uint8_t*)0x7fff001fed5d = 0x9e;
    *(uint8_t*)0x7fff001fed5c = 0xea;
    *(uint8_t*)0x7fff001fed5b = 0x8a;
    *(uint8_t*)0x7fff001fed5a = 0xdd;
    *(uint8_t*)0x7fff001fed59 = 0x14;
    *(uint64_t*)0x7fff001fed58 = v6469;

    // 0x14061da3e: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061da46: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061da83: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061da97: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061daa7: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061dab4: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14061dac5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6818;

    // 0x14061dad7: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6833;

    // 0x14061db07: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x45;
    *(uint8_t*)0x7fff001fee26 = 0x8b;
    *(uint8_t*)0x7fff001fee25 = 0x65;
    *(uint8_t*)0x7fff001fee24 = 0xc3;
    *(uint8_t*)0x7fff001fee23 = 0x4;
    *(uint8_t*)0x7fff001fee22 = 0x6e;
    *(uint8_t*)0x7fff001fee21 = 0xdf;
    *(uint64_t*)0x7fff001fee20 = v6904;

    // 0x14061db63: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x45;
    *(uint8_t*)0x7fff001fed66 = 0x8b;
    *(uint8_t*)0x7fff001fed65 = 0x65;
    *(uint8_t*)0x7fff001fed64 = 0xc3;
    *(uint8_t*)0x7fff001fed63 = 0x4;
    *(uint8_t*)0x7fff001fed62 = 0x6e;
    *(uint8_t*)0x7fff001fed61 = 0xdf;
    *(uint64_t*)0x7fff001fed60 = v7006;

    // 0x14061dbd5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t559;
    *(uint8_t*)0x7fff001fed6e = t560;
    *(uint8_t*)0x7fff001fed6d = t561;
    *(uint8_t*)0x7fff001fed6c = t562;
    *(uint8_t*)0x7fff001fed6b = t563;
    *(uint8_t*)0x7fff001fed6a = t564;
    *(uint8_t*)0x7fff001fed69 = t565;
    *(uint64_t*)0x7fff001fed68 = v7136;

    // 0x14061dc1b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t566;
    *(uint8_t*)0x7fff001fed76 = t567;
    *(uint8_t*)0x7fff001fed75 = t568;
    *(uint8_t*)0x7fff001fed74 = t569;
    *(uint8_t*)0x7fff001fed73 = t570;
    *(uint8_t*)0x7fff001fed72 = t571;
    *(uint8_t*)0x7fff001fed71 = t572;
    *(uint64_t*)0x7fff001fed70 = v7216;

    // 0x14061dc48: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7276;

    // 0x14061dc75: and ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x14061dc7a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t574;
    *(uint8_t*)0x7fff001fedce = t575;
    *(uint8_t*)0x7fff001fedcd = t576;
    *(uint8_t*)0x7fff001fedcc = t577;
    *(uint8_t*)0x7fff001fedcb = t578;
    *(uint8_t*)0x7fff001fedca = t579;
    *(uint8_t*)0x7fff001fedc9 = t580;
    *(uint64_t*)0x7fff001fedc8 = v7328;

    // 0x14061dcf6: and r8d, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x14061dd20: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7533;

    // 0x14061dd3e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t582;
    *(uint8_t*)0x7fff001fedae = t583;
    *(uint8_t*)0x7fff001fedad = t584;
    *(uint8_t*)0x7fff001fedac = t585;
    *(uint8_t*)0x7fff001fedab = t586;
    *(uint8_t*)0x7fff001fedaa = t587;
    *(uint8_t*)0x7fff001feda9 = t588;
    *(uint64_t*)0x7fff001feda8 = v7486;

    // 0x14061de06: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v7823;

    // 0x14061de36: mov eax, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x14061de38: and eax, 0x634b9577
    *(bytes<0>*)<sym> = t597;

    // 0x14061de6f: and r13d, 0x44e63867
    *(bytes<0>*)<sym> = t598;

    // 0x14061de76: cmp r11, r9
    *(bytes<0>*)<sym> = t599;

    // 0x14061de79: adc edx, 0
    *(bytes<0>*)<sym> = t600;

    // 0x14061de7f: cmp r11, rsi
    *(bytes<0>*)<sym> = t601;

    // 0x14061de82: sbb edx, r13d
    *(bytes<0>*)<sym> = t602;

    // 0x14061de97: mov qword ptr [r9 + rax], r10
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v8018;

    // 0x14061de9b: add edx, 0x22731c33
    *(bytes<0>*)<sym> = t603;

    // 0x14061dee4: mov r9d, edx
    *(bytes<0>*)<sym> = t604;

    // 0x14061def5: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t605;
    *(uint8_t*)0x7fff001fee46 = t606;
    *(uint8_t*)0x7fff001fee45 = t607;
    *(uint8_t*)0x7fff001fee44 = t608;
    *(uint8_t*)0x7fff001fee43 = t609;
    *(uint8_t*)0x7fff001fee42 = t610;
    *(uint8_t*)0x7fff001fee41 = t611;
    *(uint64_t*)0x7fff001fee40 = v7777;

    // 0x14061def8: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t612;
    *(uint8_t*)0x7fff001fee4e = t613;
    *(uint8_t*)0x7fff001fee4d = t614;
    *(uint8_t*)0x7fff001fee4c = t615;
    *(uint8_t*)0x7fff001fee4b = t616;
    *(uint8_t*)0x7fff001fee4a = t617;
    *(uint8_t*)0x7fff001fee49 = t618;
    *(uint64_t*)0x7fff001fee48 = v7895;

    // 0x14061defc: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t619;
    *(uint8_t*)0x7fff001fee76 = t620;
    *(uint8_t*)0x7fff001fee75 = t621;
    *(uint8_t*)0x7fff001fee74 = t622;
    *(uint8_t*)0x7fff001fee73 = t623;
    *(uint8_t*)0x7fff001fee72 = t624;
    *(uint8_t*)0x7fff001fee71 = t625;
    *(uint64_t*)0x7fff001fee70 = v8078;

    // 0x14061df07: mov qword ptr [r11 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t626;
    *(uint8_t*)0x7fff001fee8e = t627;
    *(uint8_t*)0x7fff001fee8d = t628;
    *(uint8_t*)0x7fff001fee8c = t629;
    *(uint8_t*)0x7fff001fee8b = t630;
    *(uint8_t*)0x7fff001fee8a = t631;
    *(uint8_t*)0x7fff001fee89 = t632;
    *(uint64_t*)0x7fff001fee88 = v8174;

    // 0x14061df0b: mov qword ptr [r11 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t633;
    *(uint8_t*)0x7fff001feece = t634;
    *(uint8_t*)0x7fff001feecd = t635;
    *(uint8_t*)0x7fff001feecc = t636;
    *(uint8_t*)0x7fff001feecb = t637;
    *(uint8_t*)0x7fff001feeca = t638;
    *(uint8_t*)0x7fff001feec9 = t639;
    *(uint64_t*)0x7fff001feec8 = v8100;

    // 0x14061df24: movzx esi, cl
    *(bytes<0>*)<sym> = t640;
    *(bytes<0>*)<sym> = t641;

    // 0x14061df27: movzx edx, dl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x14061df2a: and edx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x14061df33: or edx, r8d
    *(bytes<0>*)<sym> = t645;

    // 0x14061df4f: mov qword ptr [r11 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t646;
    *(uint8_t*)0x7fff001feeee = t647;
    *(uint8_t*)0x7fff001feeed = t648;
    *(uint8_t*)0x7fff001feeec = t649;
    *(uint8_t*)0x7fff001feeeb = t650;
    *(uint8_t*)0x7fff001feeea = t651;
    *(uint8_t*)0x7fff001feee9 = t652;
    *(uint64_t*)0x7fff001feee8 = v8261;

    // 0x14061df96: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t653;
    *(uint8_t*)0x7fff001fef2e = t654;
    *(uint8_t*)0x7fff001fef2d = t655;
    *(uint8_t*)0x7fff001fef2c = t656;
    *(uint8_t*)0x7fff001fef2b = t657;
    *(uint8_t*)0x7fff001fef2a = t658;
    *(uint8_t*)0x7fff001fef29 = t659;
    *(uint64_t*)0x7fff001fef28 = v8355;

    // 0x14061e052: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t660;
    *(uint8_t*)0x7fff001fef36 = t661;
    *(uint8_t*)0x7fff001fef35 = t662;
    *(uint8_t*)0x7fff001fef34 = t663;
    *(uint8_t*)0x7fff001fef33 = t664;
    *(uint8_t*)0x7fff001fef32 = t665;
    *(uint8_t*)0x7fff001fef31 = t666;
    *(uint64_t*)0x7fff001fef30 = v8552;

    // 0x14061e08f: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v8641;

    // 0x14061e0d6: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t674;
    *(uint8_t*)0x7fff001fefde = t675;
    *(uint8_t*)0x7fff001fefdd = t676;
    *(uint8_t*)0x7fff001fefdc = t677;
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint64_t*)0x7fff001fefd8 = v8716;

    // 0x140390971: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x140390976;

    // 0x14039097e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x140390982;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t681;
    *(uint8_t*)0x458b65c3046edfb6 = t681;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t682;
    *(uint8_t*)0x458b65c3046edfb6 = t682;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t683;
    *(uint8_t*)0x458b65c3046edfb6 = t683;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t684;
    *(uint8_t*)0x458b65c3046edfb6 = t684;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t685;
    *(uint8_t*)0x458b65c3046edfb6 = t685;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t686;
    *(uint8_t*)0x458b65c3046edfb6 = t686;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t687;
    *(uint8_t*)0x458b65c3046edfb6 = t687;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t688;
    *(uint8_t*)0x458b65c3046edfb6 = t688;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t689;
    *(uint8_t*)0x458b65c3046edfb6 = t689;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t690;
    *(uint8_t*)0x458b65c3046edfb6 = t690;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t691;
    *(uint8_t*)0x458b65c3046edfb6 = t691;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t692;
    *(uint8_t*)0x458b65c3046edfb6 = t692;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t693;
    *(uint8_t*)0x458b65c3046edfb6 = t693;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t694;
    *(uint8_t*)0x458b65c3046edfb6 = t694;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t695;
    *(uint8_t*)0x458b65c3046edfb6 = t695;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t696;
    *(uint8_t*)0x458b65c3046edfb6 = t696;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t697;
    *(uint8_t*)0x458b65c3046edfb6 = t697;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t698;
    *(uint8_t*)0x458b65c3046edfb6 = t698;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t699;
    *(uint8_t*)0x458b65c3046edfb6 = t699;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t700;
    *(uint8_t*)0x458b65c3046edfb6 = t700;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t701;
    *(uint8_t*)0x458b65c3046edfb6 = t701;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t702;
    *(uint8_t*)0x458b65c3046edfb6 = t702;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t703;
    *(uint8_t*)0x458b65c3046edfb6 = t703;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t704;
    *(uint8_t*)0x458b65c3046edfb6 = t704;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t705;
    *(uint8_t*)0x458b65c3046edfb6 = t705;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t706;
    *(uint8_t*)0x458b65c3046edfb6 = t706;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t707;
    *(uint8_t*)0x458b65c3046edfb6 = t707;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t708;
    *(uint8_t*)0x458b65c3046edfb6 = t708;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t709;
    *(uint8_t*)0x458b65c3046edfb6 = t709;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t710;
    *(uint8_t*)0x458b65c3046edfb6 = t710;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t711;
    *(uint8_t*)0x458b65c3046edfb6 = t711;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t712;
    *(uint8_t*)0x458b65c3046edfb6 = t712;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t713;
    *(uint8_t*)0x458b65c3046edfb6 = t713;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t714;
    *(uint8_t*)0x458b65c3046edfb6 = t714;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t715;
    *(uint8_t*)0x458b65c3046edfb6 = t715;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t716;
    *(uint8_t*)0x458b65c3046edfb6 = t716;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t717;
    *(uint8_t*)0x458b65c3046edfb6 = t717;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t718;
    *(uint8_t*)0x458b65c3046edfb6 = t718;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t719;
    *(uint8_t*)0x458b65c3046edfb6 = t719;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t720;
    *(uint8_t*)0x458b65c3046edfb6 = t720;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t721;
    *(uint8_t*)0x458b65c3046edfb6 = t721;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t722;
    *(uint8_t*)0x458b65c3046edfb6 = t722;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t723;
    *(uint8_t*)0x458b65c3046edfb6 = t723;
```
