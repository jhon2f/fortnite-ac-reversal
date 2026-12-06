# Devirtualized pseudocode — chain driver_140473833

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140473833` |
| seed | `0x88e78d0717c9661d` |
| insns_emulated | `4000` |
| expected_insns | `1524` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa5eeb1d428b71083` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1381 |
| raw mem_writes | 6641 |
| stmts after lifting | 8022 |
| constant-only writes before fold | 6811 |
| constant-only writes after fold  | 6811 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 5897 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0xa5eeb1d428b6fda7
   rcx = 0x7fff001ff028
   rdx = 0x7fff001ff030
   r12 = 0x600000000400
   r13 = 0x7fff001ff028
   rsp = 0x7fff001feff8
   rip = 0xa5eeb1d428b71085
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2796)
    t2 = zext<?>(v2799)
    t3 = zext<?>(v2814)
    t4 = zext<?>(v2817)
    t5 = (v2825 >> 0x17)
    t6 = zext<?>(v2845)
    t7 = zext<?>(v2848)
    t8 = zext<?>(v2873)
    t9 = zext<?>(v2876)
   t10 = zext<?>(v2887)
   t11 = (v2877 << 0x17)
   t12 = (v2818 | v2895)
   t13 = (v2909 >> 0x2e)
   t14 = zext<?>(v2937)
   t15 = (v2938 << 0x2e)
   t16 = (v2902 & v2953)
   t17 = (v2955 | v2946)
   t18 = (v3015 - v2962)
   t19 = (v3277 + v3258)
   t20 = (v3319 + v3300)
   t21 = zext<?>(v3342)
   t22 = zext<?>(v3347)
   t23 = zext<?>(v3355)
   t24 = zext<?>(v3358)
   t25 = (v3366 >> 0x17)
   t26 = zext<?>(v3377)
   t27 = zext<?>(v3380)
   t28 = zext<?>(v3398)
   t29 = zext<?>(v3401)
   t30 = (v3402 << 0x17)
   t31 = (v3359 | v3414)
   t32 = zext<?>(v3428)
   t33 = (v3436 >> 0x2e)
   t34 = zext<?>(v3466)
   t35 = zext<?>(v3469)
   t36 = (v3470 << 0x2e)
   t37 = (v3421 & v3672)
   t38 = (v3674 | v3665)
   t39 = (v3690 - v3681)
   t40 = zext<?>(v3710)
   t41 = zext<?>(v3713)
   t42 = concat(0x0, ((v3730 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3740)
   t44 = (v3743 << 0x17)
   t45 = (v3714 | v3745)
   t46 = concat(0x0, ((v3771 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3775)
   t48 = zext<?>(v3785)
   t49 = (v3786 << 0x2e)
   t50 = (v3752 & v3672)
   t51 = (v3801 | v3794)
   t52 = (v3815 - v3808)
   t53 = zext<?>(v3848)
   t54 = zext<?>(v3851)
   t55 = concat(0x0, ((v3868 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v3876)
   t57 = (v3885 << 0x17)
   t58 = (v3852 | v3887)
   t59 = concat(0x0, ((v3913 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v3917)
   t61 = zext<?>(v3925)
   t62 = (v3926 << 0x2e)
   t63 = (v3894 & v3672)
   t64 = (v3943 | v3934)
   t65 = (v3957 - v3950)
   t66 = zext<?>(v3984)
   t67 = zext<?>(v3989)
   t68 = zext<?>(v4007)
   t69 = zext<?>(v4010)
   t70 = (v4011 << 0x17)
   t71 = (v3990 | v4021)
   t72 = zext<?>(v4035)
   t73 = zext<?>(v4055)
   t74 = zext<?>(v4058)
   t75 = (v4059 << 0x2e)
   t76 = (v4028 & v3941)
   t77 = (v4076 | v4069)
   t78 = (v4090 - v4083)
   t79 = zext<?>(v4122)
   t80 = zext<?>(v4127)
   t81 = zext<?>(v4143)
   t82 = zext<?>(v4146)
   t83 = (v4147 << 0x17)
   t84 = (v4128 | v4157)
   t85 = zext<?>(v4171)
   t86 = zext<?>(v4191)
   t87 = zext<?>(v4194)
   t88 = (v4195 << 0x2e)
   t89 = (v4164 & v3941)
   t90 = (v4210 | v4203)
   t91 = (v4226 - v4217)
   t92 = concat(extract<63:8>(v4172), 0x0)
   t93 = concat(extract<63:8>(v4172), 0x1)
   t94 = zext<?>(v4582)
   t95 = zext<?>(v4587)
   t96 = zext<?>(v4607)
   t97 = (v4608 << 0x17)
   t98 = (v4588 | v4618)
   t99 = zext<?>(v4632)
  t100 = zext<?>(v4650)
  t101 = zext<?>(v4653)
  t102 = (v4654 << 0x2e)
  t103 = (v4625 & v4669)
  t104 = (v4671 | v4662)
  t105 = (v4685 - v4678)
  t106 = zext<?>(v4860)
  t107 = zext<?>(v4865)
  t108 = zext<?>(v4883)
  t109 = (v4884 << 0x17)
  t110 = (v4866 | v4894)
  t111 = zext<?>(v4908)
  t112 = zext<?>(v4924)
  t113 = (v4925 << 0x2e)
  t114 = (v4901 & v4669)
  t115 = (v4940 | v4933)
  t116 = (v5268 + v3593)
  t117 = (v5283 - v5275)
  t118 = (v5258 + v5285)
  t119 = (v5307 - v5275)
  t120 = (v5309 - v5301)
  t121 = (v5325 + v5317)
  t122 = (v5301 + v5275)
  t123 = (v5335 + v5345)
  t124 = (v5368 - v4947)
  t125 = (v7635 ^ v7631)
  t126 = (v7637 * v7631)
  t127 = (v7648 >> 0x3c)
  t128 = (v7657 >> 0x20)
  t129 = (v7659 >> (zext<64>(extract<7:0>(v7650)) & 0x3f))
  t130 = (v7666 ^ v7644)
  t131 = (v7683 * v7631)
  t132 = (v7696 ^ v7694)
  t133 = (v7700 * v7694)
  t134 = (v7711 >> 0x3c)
  t135 = (v7720 >> 0x20)
  t136 = (v7722 >> (zext<64>(extract<7:0>(v7713)) & 0x3f))
  t137 = (v7729 ^ v7707)
  t138 = (v7736 * v7694)
  t139 = (v7743 ^ v7690)
  t140 = concat(0x6aa5558cac4d9b, ((v7850 == 1) ? 0x1 : 0x0))
  t141 = (v7860 ^ v7858)
  t142 = (v7862 * v7858)
  t143 = (v7873 >> 0x3c)
  t144 = (v7882 >> 0x20)
  t145 = (v7884 >> (zext<64>(extract<7:0>(v7875)) & 0x3f))
  t146 = (v7891 ^ v7869)
  t147 = (v7898 * v7858)
  t148 = (v7905 ^ v7690)
  t149 = concat(0x0, ((v7931 == 1) ? 0x1 : 0x0))
  t150 = (v7950 ^ v7948)
  t151 = (v7954 * v7948)
  t152 = (v7965 >> 0x3c)
  t153 = (v7974 >> 0x20)
  t154 = (v7976 >> (zext<64>(extract<7:0>(v7967)) & 0x3f))
  t155 = (v7983 ^ v7961)
  t156 = (v7990 * v7948)
  t157 = zext<?>(v8001)
  t158 = concat(extract<63:8>(v8002), (((v7850 == 1) ? 0x1 : 0x0) & ((v7931 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v8002), 0x0)
  t160 = (v7997 ^ v7690)
  t161 = concat(0x0, ((v8040 == 1) ? 0x1 : 0x0))
  t162 = (v8158 ^ v8156)
  t163 = (v8160 * v8156)
  t164 = (v8171 >> 0x3c)
  t165 = (v8180 >> 0x20)
  t166 = (v8182 >> (zext<64>(extract<7:0>(v8173)) & 0x3f))
  t167 = (v8189 ^ v8167)
  t168 = (v8202 * v8156)
  t169 = (v8209 ^ v7690)
  t170 = (v8213 - v7254)
  t171 = (v8231 - v7362)
  t172 = (v8263 + v8255)
  t173 = (v8372 * v8374)
  t174 = (v8376 - v8365)
  t175 = (v8401 + v8365)
  t176 = (v8448 - v8418)
  t177 = (v8460 + v8450)
  t178 = (v8482 - v8418)
  t179 = (v8484 - v8478)
  t180 = (v8478 + v8418)
  t181 = (v8577 ^ v3580)
  t182 = (v8592 - v8585)
  t183 = (v8643 + v8585)
  t184 = (v8666 - v8585)
  t185 = (v8680 - v8585)
  t186 = (v8585 + v8676)
  t187 = (v8682 - v8676)
  t188 = (v8715 + v8690)
  t189 = (v8751 - v8200)
  t190 = (v8813 - v8815)
  t191 = (v8825 + v8815)
  t192 = (v8852 + v8200)
  t193 = concat(0x0, (((v8040 == 1) ? 0x1 : 0x0) & ((v7850 == 1) ? 0x1 : 0x0)))
  t194 = concat(extract<63:8>(v9436), 0x0)
  t195 = (v9537 - v9530)
  t196 = (v9549 + v9530)
  t197 = (v9717 - v9713)
  t198 = (v9719 - v9679)
  t199 = (v9787 - v9780)
  t200 = (v9797 + v9789)
  t201 = (v9813 + v9807)
  t202 = (v9897 - v9893)
  t203 = (v9899 - v9850)
  t204 = (v9943 - v9945)
  t205 = (v9957 + v9945)
  t206 = (v9969 - v9971)
  t207 = (v9981 + v9971)
  t208 = (v10207 - v10209)
  t209 = (v10227 - v10223)
  t210 = (v10243 + v10235)
  t211 = (v10211 - v10223)
  t212 = (v10223 + v10209)
  t213 = (v10261 + v10271)
  t214 = (v10253 - v10271)
  t215 = (v10535 + v8213)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<31:0>(v2792)
  t301 = (v2796 & 0x7fffff)
  t302 = extract<31:24>(v2799)
  t303 = extract<23:16>(v2799)
  t304 = extract<15:8>(v2799)
  t305 = extract<31:0>((0x108 + v2792))
  t306 = (v2814 & 0x7fffff)
  t307 = extract<63:56>(v2827)
  t308 = extract<55:48>(v2827)
  t309 = extract<47:40>(v2827)
  t310 = extract<39:32>(v2827)
  t311 = extract<31:24>(v2827)
  t312 = extract<23:16>(v2827)
  t313 = extract<15:8>(v2827)
  t314 = extract<31:0>(v2827)
  t315 = (v2845 & 0x7fffff)
  t316 = extract<31:24>(v2848)
  t317 = extract<23:16>(v2848)
  t318 = extract<15:8>(v2848)
  t319 = (v2817 - v2799)
  t320 = (v2873 + zext<?>(v2867))
  t321 = (v2876 & 0x7fffff)
  t322 = extract<63:56>(v2911)
  t323 = extract<55:48>(v2911)
  t324 = extract<47:40>(v2911)
  t325 = extract<39:32>(v2911)
  t326 = extract<31:24>(v2911)
  t327 = extract<23:16>(v2911)
  t328 = extract<15:8>(v2911)
  t329 = (v2887 - v2848)
  t330 = (extract<31:0>(v2911) + zext<?>(v2931))
  t331 = extract<63:56>(v3279)
  t332 = extract<55:48>(v3279)
  t333 = extract<47:40>(v3279)
  t334 = extract<39:32>(v3279)
  t335 = extract<31:24>(v3279)
  t336 = extract<23:16>(v3279)
  t337 = extract<15:8>(v3279)
  t338 = extract<63:56>(v3321)
  t339 = extract<55:48>(v3321)
  t340 = extract<47:40>(v3321)
  t341 = extract<39:32>(v3321)
  t342 = extract<31:24>(v3321)
  t343 = extract<23:16>(v3321)
  t344 = extract<15:8>(v3321)
  t345 = extract<31:0>(v3340)
  t346 = (v3342 & 0x7fffff)
  t347 = extract<31:0>((0x60 + v3340))
  t348 = (v3355 & 0x7fffff)
  t349 = extract<31:0>(v3370)
  t350 = (v3377 & 0x7fffff)
  t351 = (v3358 - v3347)
  t352 = (v3398 + zext<?>(v3392))
  t353 = (v3401 & 0x7fffff)
  t354 = extract<63:56>(v3368)
  t355 = extract<55:48>(v3368)
  t356 = extract<47:40>(v3368)
  t357 = extract<39:32>(v3368)
  t358 = extract<31:24>(v3368)
  t359 = extract<23:16>(v3368)
  t360 = extract<15:8>(v3368)
  t361 = (v3428 - v3380)
  t362 = extract<31:0>(v3451)
  t363 = (v3466 + zext<?>(v3460))
  t364 = extract<63:56>(v3502)
  t365 = extract<55:48>(v3502)
  t366 = extract<47:40>(v3502)
  t367 = extract<39:32>(v3502)
  t368 = extract<31:24>(v3502)
  t369 = extract<23:16>(v3502)
  t370 = extract<15:8>(v3502)
  t371 = extract<63:56>(v3515)
  t372 = extract<55:48>(v3515)
  t373 = extract<47:40>(v3515)
  t374 = extract<39:32>(v3515)
  t375 = extract<31:24>(v3515)
  t376 = extract<23:16>(v3515)
  t377 = extract<15:8>(v3515)
  t378 = extract<63:56>(v3554)
  t379 = extract<55:48>(v3554)
  t380 = extract<47:40>(v3554)
  t381 = extract<39:32>(v3554)
  t382 = extract<31:24>(v3554)
  t383 = extract<23:16>(v3554)
  t384 = extract<15:8>(v3554)
  t385 = extract<63:56>(v3580)
  t386 = extract<55:48>(v3580)
  t387 = extract<47:40>(v3580)
  t388 = extract<39:32>(v3580)
  t389 = extract<31:24>(v3580)
  t390 = extract<23:16>(v3580)
  t391 = extract<15:8>(v3580)
  t392 = extract<63:56>(v3593)
  t393 = extract<55:48>(v3593)
  t394 = extract<47:40>(v3593)
  t395 = extract<39:32>(v3593)
  t396 = extract<31:24>(v3593)
  t397 = extract<23:16>(v3593)
  t398 = extract<15:8>(v3593)
  t399 = extract<63:56>(v3606)
  t400 = extract<55:48>(v3606)
  t401 = extract<47:40>(v3606)
  t402 = extract<39:32>(v3606)
  t403 = extract<31:24>(v3606)
  t404 = extract<23:16>(v3606)
  t405 = extract<15:8>(v3606)
  t406 = extract<63:56>(v3645)
  t407 = extract<55:48>(v3645)
  t408 = extract<47:40>(v3645)
  t409 = extract<39:32>(v3645)
  t410 = extract<31:24>(v3645)
  t411 = extract<23:16>(v3645)
  t412 = extract<15:8>(v3645)
  t413 = extract<31:0>((v3706 + v2792))
  t414 = (v3710 & 0x7fffff)
  t415 = (v3713 - 0x10c)
  t416 = extract<31:0>((v3736 + v3738))
  t417 = (v3740 & 0x7fffff)
  t418 = (extract<31:0>(v3773) & extract<31:0>(v3736))
  t419 = (v3775 + extract<31:0>(v3783))
  t420 = extract<31:0>((0x70 + v3438))
  t421 = (v3848 & 0x7fffff)
  t422 = (v3851 - 0x70)
  t423 = (extract<31:0>(v3370) + extract<31:0>(v3874))
  t424 = (v3876 & 0x7fffff)
  t425 = (extract<31:0>(v3915) & extract<31:0>(v3874))
  t426 = (v3917 + extract<31:0>(v3451))
  t427 = extract<63:56>(v3708)
  t428 = extract<55:48>(v3708)
  t429 = extract<47:40>(v3708)
  t430 = extract<39:32>(v3708)
  t431 = extract<31:24>(v3708)
  t432 = extract<23:16>(v3708)
  t433 = extract<15:8>(v3708)
  t434 = extract<31:0>((0x11c + v3708))
  t435 = (v3984 & 0x7fffff)
  t436 = (v3989 - v2799)
  t437 = extract<31:0>(v3738)
  t438 = (v4007 + zext<?>(v4001))
  t439 = (v4010 & 0x7fffff)
  t440 = (v4035 - v2848)
  t441 = extract<31:0>(v4053)
  t442 = (v4055 + zext<?>(v4047))
  t443 = extract<31:0>((0x260 + v3708))
  t444 = (v4122 & 0x7fffff)
  t445 = (v4127 - v2799)
  t446 = (v4143 + zext<?>(v4137))
  t447 = (v4146 & 0x7fffff)
  t448 = (v4171 - v2848)
  t449 = (v4191 + zext<?>(v4183))
  t450 = extract<31:0>((0x264 + v4580))
  t451 = (v4582 & 0x7fffff)
  t452 = (v4587 - v2799)
  t453 = (extract<31:0>(v4605) + zext<?>(v4599))
  t454 = (v4607 & 0x7fffff)
  t455 = (v4632 - v2848)
  t456 = extract<31:0>(v4648)
  t457 = (v4650 + zext<?>(v4642))
  t458 = extract<31:0>((0x274 + v4580))
  t459 = (v4860 & 0x7fffff)
  t460 = (v4865 - v2799)
  t461 = (extract<31:0>(v4881) + zext<?>(v4875))
  t462 = (v4883 & 0x7fffff)
  t463 = (v4908 - v2848)
  t464 = (extract<31:0>(v4648) + zext<?>(v4918))
  t465 = extract<63:56>(v5349)
  t466 = extract<55:48>(v5349)
  t467 = extract<47:40>(v5349)
  t468 = extract<39:32>(v5349)
  t469 = extract<31:24>(v5349)
  t470 = extract<23:16>(v5349)
  t471 = extract<15:8>(v5349)
  t472 = extract<63:56>(v5378)
  t473 = extract<55:48>(v5378)
  t474 = extract<47:40>(v5378)
  t475 = extract<39:32>(v5378)
  t476 = extract<31:24>(v5378)
  t477 = extract<23:16>(v5378)
  t478 = extract<15:8>(v5378)
  t479 = (v7835 - v7842)
  t480 = ((v7850 == 1) ? 0x1 : 0x0)
  t481 = (v7909 - v7916)
  t482 = extract<31:0>(v7852)
  t483 = (v8018 - v8025)
  t484 = extract<63:56>(v8213)
  t485 = extract<55:48>(v8213)
  t486 = extract<47:40>(v8213)
  t487 = extract<39:32>(v8213)
  t488 = extract<31:24>(v8213)
  t489 = extract<23:16>(v8213)
  t490 = extract<15:8>(v8213)
  t491 = extract<63:56>(v8647)
  t492 = extract<55:48>(v8647)
  t493 = extract<47:40>(v8647)
  t494 = extract<39:32>(v8647)
  t495 = extract<31:24>(v8647)
  t496 = extract<23:16>(v8647)
  t497 = extract<15:8>(v8647)
  t498 = extract<63:56>(v8719)
  t499 = extract<55:48>(v8719)
  t500 = extract<47:40>(v8719)
  t501 = extract<39:32>(v8719)
  t502 = extract<31:24>(v8719)
  t503 = extract<23:16>(v8719)
  t504 = extract<15:8>(v8719)
  t505 = extract<63:56>(v8829)
  t506 = extract<55:48>(v8829)
  t507 = extract<47:40>(v8829)
  t508 = extract<39:32>(v8829)
  t509 = extract<31:24>(v8829)
  t510 = extract<23:16>(v8829)
  t511 = extract<15:8>(v8829)
  t512 = extract<63:56>(v8856)
  t513 = extract<55:48>(v8856)
  t514 = extract<47:40>(v8856)
  t515 = extract<39:32>(v8856)
  t516 = extract<31:24>(v8856)
  t517 = extract<23:16>(v8856)
  t518 = extract<15:8>(v8856)
  t519 = extract<63:56>(v8558)
  t520 = extract<55:48>(v8558)
  t521 = extract<47:40>(v8558)
  t522 = extract<39:32>(v8558)
  t523 = extract<31:24>(v8558)
  t524 = extract<23:16>(v8558)
  t525 = extract<15:8>(v8558)
  t526 = extract<63:56>(v9397)
  t527 = extract<55:48>(v9397)
  t528 = extract<47:40>(v9397)
  t529 = extract<39:32>(v9397)
  t530 = extract<31:24>(v9397)
  t531 = extract<23:16>(v9397)
  t532 = extract<15:8>(v9397)
  t533 = extract<63:56>(v9410)
  t534 = extract<55:48>(v9410)
  t535 = extract<47:40>(v9410)
  t536 = extract<39:32>(v9410)
  t537 = extract<31:24>(v9410)
  t538 = extract<23:16>(v9410)
  t539 = extract<15:8>(v9410)
  t540 = extract<63:56>(v9423)
  t541 = extract<55:48>(v9423)
  t542 = extract<47:40>(v9423)
  t543 = extract<39:32>(v9423)
  t544 = extract<31:24>(v9423)
  t545 = extract<23:16>(v9423)
  t546 = extract<15:8>(v9423)
  t547 = extract<63:56>(v9436)
  t548 = extract<55:48>(v9436)
  t549 = extract<47:40>(v9436)
  t550 = extract<39:32>(v9436)
  t551 = extract<31:24>(v9436)
  t552 = extract<23:16>(v9436)
  t553 = extract<15:8>(v9436)
  t554 = extract<63:56>(v9553)
  t555 = extract<55:48>(v9553)
  t556 = extract<47:40>(v9553)
  t557 = extract<39:32>(v9553)
  t558 = extract<31:24>(v9553)
  t559 = extract<23:16>(v9553)
  t560 = extract<15:8>(v9553)
  t561 = extract<63:56>(v9821)
  t562 = extract<55:48>(v9821)
  t563 = extract<47:40>(v9821)
  t564 = extract<39:32>(v9821)
  t565 = extract<31:24>(v9821)
  t566 = extract<23:16>(v9821)
  t567 = extract<15:8>(v9821)
  t568 = extract<63:56>(v9961)
  t569 = extract<55:48>(v9961)
  t570 = extract<47:40>(v9961)
  t571 = extract<39:32>(v9961)
  t572 = extract<31:24>(v9961)
  t573 = extract<23:16>(v9961)
  t574 = extract<15:8>(v9961)
  t575 = extract<63:56>(v9985)
  t576 = extract<55:48>(v9985)
  t577 = extract<47:40>(v9985)
  t578 = extract<39:32>(v9985)
  t579 = extract<31:24>(v9985)
  t580 = extract<23:16>(v9985)
  t581 = extract<15:8>(v9985)
  t582 = extract<63:56>(v10295)
  t583 = extract<55:48>(v10295)
  t584 = extract<47:40>(v10295)
  t585 = extract<39:32>(v10295)
  t586 = extract<31:24>(v10295)
  t587 = extract<23:16>(v10295)
  t588 = extract<15:8>(v10295)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003d4ff: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14230fde2: mov rbp, rsp
    rbp = v2770;

    // 0x14230fdec: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14230fdf9: mov ecx, r13d
    rcx = t1;

    // 0x14230fdfc: and ecx, edi
    rcx = t2;

    // 0x14230fe01: lea esi, [r13 + 0x108]
    rsi = t3;

    // 0x14230fe08: and esi, edi
    rsi = t4;

    // 0x14230fe0a: mov rdx, r13
    rdx = v2792;

    // 0x14230fe0d: shr rdx, 0x17
    rdx = t5;

    // 0x14230fe15: mov eax, edx
    rax = t6;

    // 0x14230fe17: and eax, edi
    rax = t7;

    // 0x14230fe19: mov ebx, eax
    rbx = t7;

    // 0x14230fe20: mov eax, edx
    rax = t8;

    // 0x14230fe22: adc eax, 0
    rax = t9;

    // 0x14230fe25: mov ecx, eax
    rcx = t9;

    // 0x14230fe27: and ecx, edi
    rcx = t10;

    // 0x14230fe29: shl rax, 0x17
    rax = t11;

    // 0x14230fe2d: or rsi, rax
    rsi = t12;

    // 0x14230fe30: mov rax, r13
    rax = v2792;

    // 0x14230fe33: shr rax, 0x2e
    rax = t13;

    // 0x14230fe3d: adc eax, 0
    rax = t14;

    // 0x14230fe40: shl rax, 0x2e
    rax = t15;

    // 0x14230fe4e: and rsi, rcx
    rsi = t16;

    // 0x14230fe51: or rsi, rax
    rsi = t17;

    // 0x14230fe54: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14230fe8c: sub rbx, rsi
    rbx = t18;

    // 0x14230fe8f: imul rbx, r9
    rbx = v3017;

    // 0x14230fec5: mov r11, rcx
    r11 = v3077;

    // 0x14230ff32: add rax, rdi
    rax = v3161;

    // 0x14230ff4e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14230ff5d: mov r10, r11
    r10 = v3085;

    // 0x14230ff6a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x14230ff72: add rdi, r10
    rdi = t19;

    // 0x14230ff7c: mov rdi, rcx
    rdi = v3140;

    // 0x14230ff89: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14230ff91: add rax, rdi
    rax = t20;

    // 0x14230ff9b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14230ffa0: mov r11d, eax
    r11 = t21;

    // 0x14230ffa8: and r11d, ecx
    r11 = t22;

    // 0x14230ffab: lea r14d, [rax + 0x60]
    r14 = t23;

    // 0x14230ffaf: and r14d, ecx
    r14 = t24;

    // 0x14230ffb2: mov rdi, rax
    rdi = v3340;

    // 0x14230ffb5: mov r10, rax
    r10 = v3340;

    // 0x14230ffb8: shr rdi, 0x17
    rdi = t25;

    // 0x14230ffbc: mov r15d, edi
    r15 = t26;

    // 0x14230ffbf: and r15d, ecx
    r15 = t27;

    // 0x14230ffcb: mov r11d, edi
    r11 = t28;

    // 0x14230ffce: adc r11d, 0
    r11 = t29;

    // 0x14230ffd2: mov rax, r12
    rax = v2673;

    // 0x14230ffd5: mov r12d, r11d
    r12 = t29;

    // 0x14230ffd8: shl r11, 0x17
    r11 = t30;

    // 0x14230ffdc: or r14, r11
    r14 = t31;

    // 0x14230ffdf: and r12d, r8d
    r12 = t32;

    // 0x14230ffe2: mov r11, r10
    r11 = v3368;

    // 0x14230ffe5: mov rcx, r10
    rcx = v3368;

    // 0x14230ffef: shr r11, 0x2e
    r11 = t33;

    // 0x14230fff6: mov r15d, r11d
    r15 = t34;

    // 0x14230fff9: adc r15d, 0
    r15 = t35;

    // 0x142310004: mov r12, qword ptr [rax]
    r12 = v2710;

    // 0x14231000e: mov r10, qword ptr [rax + 8]
    r10 = v2048;

    // 0x142310019: mov r10, qword ptr [rax + 0x30]
    r10 = v2050;

    // 0x14231002c: mov r10, qword ptr [rax + 0xc0]
    r10 = v2390;

    // 0x14231003a: mov r10, qword ptr [rax + 0xe8]
    r10 = v2051;

    // 0x142310048: mov r10, qword ptr [rax + 0xf0]
    r10 = v2406;

    // 0x142310056: mov r10, qword ptr [rax + 0x100]
    r10 = v2055;

    // 0x142310064: mov r12, qword ptr [rax + 0x150]
    r12 = v2403;

    // 0x142310072: mov r12, qword ptr [rax + 0x158]
    r12 = v2059;

    // 0x14231009c: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x1423100ad: shl r15, 0x2e
    r15 = t36;

    // 0x1423100bb: and r14, rax
    r14 = t37;

    // 0x1423100be: or r14, r15
    r14 = t38;

    // 0x1423100c8: mov rsi, r12
    rsi = v3688;

    // 0x1423100cb: sub rsi, r14
    rsi = t39;

    // 0x1423100ce: imul rsi, r9
    rsi = v3692;

    // 0x1423100dc: mov r10, r13
    r10 = v2792;

    // 0x1423100df: lea esi, [rbx + r13]
    rsi = t40;

    // 0x1423100e3: and esi, r8d
    rsi = t41;

    // 0x1423100eb: setb r14b
    r14 = t42;

    // 0x1423100ef: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2827;

    // 0x1423100f3: lea ebx, [r14 + rdx]
    rbx = t43;

    // 0x1423100f7: mov r15, rbx
    r15 = v3741;

    // 0x1423100fa: shl r15, 0x17
    r15 = t44;

    // 0x1423100fe: or rsi, r15
    rsi = t45;

    // 0x14231010a: sete r15b
    r15 = t46;

    // 0x14231010e: and r15d, r14d
    r15 = t47;

    // 0x142310111: mov r13, qword ptr [rbp - 0x38]
    r13 = v2911;

    // 0x142310115: add r15d, r13d
    r15 = t48;

    // 0x142310118: shl r15, 0x2e
    r15 = t49;

    // 0x14231011c: and rsi, rax
    rsi = t50;

    // 0x14231011f: or rsi, r15
    rsi = t51;

    // 0x142310122: mov rbx, r12
    rbx = v3688;

    // 0x142310125: sub rbx, rsi
    rbx = t52;

    // 0x142310128: imul rbx, r9
    rbx = v3817;

    // 0x142310130: lea esi, [rcx + 0x70]
    rsi = t53;

    // 0x142310133: and esi, r8d
    rsi = t54;

    // 0x14231013b: setb bl
    rbx = t55;

    // 0x14231013e: add edi, ebx
    rdi = t56;

    // 0x142310140: mov r14, rdi
    r14 = v3877;

    // 0x142310143: shl r14, 0x17
    r14 = t57;

    // 0x142310147: or rsi, r14
    rsi = t58;

    // 0x142310153: sete r14b
    r14 = t59;

    // 0x142310157: and r14d, ebx
    r14 = t60;

    // 0x14231015a: add r14d, r11d
    r14 = t61;

    // 0x14231015d: shl r14, 0x2e
    r14 = t62;

    // 0x142310161: mov r8, rax
    r8 = v3672;

    // 0x142310164: and rsi, rax
    rsi = t63;

    // 0x142310167: or rsi, r14
    rsi = t64;

    // 0x14231016a: mov r11, r12
    r11 = v3688;

    // 0x14231016d: sub r11, rsi
    r11 = t65;

    // 0x142310170: imul r11, r9
    r11 = v3959;

    // 0x142310174: mov rax, r9
    rax = v3013;

    // 0x14231017b: lea edi, [r10 + 0x11c]
    rdi = t66;

    // 0x142310188: and edi, r9d
    rdi = t67;

    // 0x14231018b: mov ecx, dword ptr [rbp - 0x18]
    rcx = t2;

    // 0x142310190: mov ebx, edx
    rbx = t68;

    // 0x142310192: adc ebx, 0
    rbx = t69;

    // 0x142310195: mov r14d, ebx
    r14 = t69;

    // 0x142310198: shl rbx, 0x17
    rbx = t70;

    // 0x14231019c: or rdi, rbx
    rdi = t71;

    // 0x14231019f: and r14d, r9d
    r14 = t72;

    // 0x1423101a2: mov r15d, dword ptr [rbp - 0x20]
    r15 = t7;

    // 0x1423101a9: mov r9, r13
    r9 = v3783;

    // 0x1423101ac: mov ebx, r9d
    rbx = t73;

    // 0x1423101af: adc ebx, 0
    rbx = t74;

    // 0x1423101b6: shl rbx, 0x2e
    rbx = t75;

    // 0x1423101ba: and rdi, r8
    rdi = t76;

    // 0x1423101bd: or rdi, rbx
    rdi = t77;

    // 0x1423101c0: mov r11, r12
    r11 = v3688;

    // 0x1423101c3: sub r11, rdi
    r11 = t78;

    // 0x1423101ca: imul r11, rax
    r11 = v4092;

    // 0x1423101d2: lea esi, [r10 + 0x260]
    rsi = t79;

    // 0x1423101df: and esi, r10d
    rsi = t80;

    // 0x1423101e4: mov edi, edx
    rdi = t81;

    // 0x1423101e6: adc edi, 0
    rdi = t82;

    // 0x1423101e9: mov ebx, edi
    rbx = t82;

    // 0x1423101eb: shl rdi, 0x17
    rdi = t83;

    // 0x1423101ef: or rsi, rdi
    rsi = t84;

    // 0x1423101f2: and ebx, r10d
    rbx = t85;

    // 0x1423101fe: mov r10d, r15d
    r10 = t7;

    // 0x142310201: mov edi, r9d
    rdi = t86;

    // 0x142310204: adc edi, 0
    rdi = t87;

    // 0x142310207: shl rdi, 0x2e
    rdi = t88;

    // 0x14231020b: and rsi, r8
    rsi = t89;

    // 0x14231020e: or rsi, rdi
    rsi = t90;

    // 0x142310211: mov r13, r12
    r13 = v3688;

    // 0x142310214: mov rdi, r12
    rdi = v3688;

    // 0x142310217: sub rdi, rsi
    rdi = t91;

    // 0x14231021a: imul rdi, rax
    rdi = v4228;

    // 0x14231022e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2969;

    // 0x142310248: mov rax, rdi
    rax = v4277;

    // 0x14231024f: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3243;

    // 0x142310259: mov rdi, r13
    rdi = v4294;

    // 0x14231026c: mov bl, byte ptr [rbp - 0x78]
    rbx = t92;

    // 0x14231026f: or bl, al
    rbx = t93;

    // 0x142310274: imul r11, rbx
    r11 = v4314;

    // 0x14231027b: mov rax, rcx
    rax = v4292;

    // 0x1423102a9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3528;

    // 0x1423102b3: mov rdi, rcx
    rdi = v4387;

    // 0x1423102c8: mov r11, r15
    r11 = v4424;

    // 0x1423102d2: mov r11, rcx
    r11 = v4387;

    // 0x142310311: mov r14, rax
    r14 = v4345;

    // 0x14231031a: mov rax, qword ptr [rbp - 0x48]
    rax = v3971;

    // 0x14231031e: imul r15, rax
    r15 = v4532;

    // 0x142310329: mov r14, r9
    r14 = v4546;

    // 0x142310335: imul r14, qword ptr [rbp - 0x40]
    r14 = v4566;

    // 0x142310340: mov r8, qword ptr [rbp - 0x80]
    r8 = v3708;

    // 0x142310344: lea esi, [r8 + 0x264]
    rsi = t94;

    // 0x142310351: and esi, r12d
    rsi = t95;

    // 0x142310354: mov edx, dword ptr [rbp - 0x18]
    rdx = t2;

    // 0x142310359: mov r14, qword ptr [rbp - 0x10]
    r14 = v2827;

    // 0x14231035d: adc r14d, 0
    r14 = t96;

    // 0x142310361: mov r15d, r14d
    r15 = t96;

    // 0x142310364: shl r14, 0x17
    r14 = t97;

    // 0x142310368: or rsi, r14
    rsi = t98;

    // 0x14231036b: and r15d, r12d
    r15 = t99;

    // 0x142310371: mov r10, qword ptr [rbp - 0x38]
    r10 = v2911;

    // 0x142310375: mov r14d, r10d
    r14 = t100;

    // 0x142310378: adc r14d, 0
    r14 = t101;

    // 0x14231037c: shl r14, 0x2e
    r14 = t102;

    // 0x14231038a: and rsi, r12
    rsi = t103;

    // 0x14231038d: or rsi, r14
    rsi = t104;

    // 0x142310390: mov r14, r9
    r14 = v4546;

    // 0x142310393: sub r14, rsi
    r14 = t105;

    // 0x142310396: imul r14, rax
    r14 = v4687;

    // 0x1423103b7: mov r15, rdi
    r15 = v4746;

    // 0x1423103e2: mov rcx, r9
    rcx = v4546;

    // 0x1423103e8: imul rcx, rax
    rcx = v4835;

    // 0x1423103ec: mov rdi, rax
    rdi = v4540;

    // 0x1423103f3: lea r15d, [r8 + 0x274]
    r15 = t106;

    // 0x1423103ff: and r15d, ecx
    r15 = t107;

    // 0x142310405: mov rax, qword ptr [rbp - 0x10]
    rax = v2827;

    // 0x142310409: adc eax, 0
    rax = t108;

    // 0x14231040c: mov r8d, eax
    r8 = t108;

    // 0x14231040f: shl rax, 0x17
    rax = t109;

    // 0x142310413: or r15, rax
    r15 = t110;

    // 0x142310416: and r8d, ecx
    r8 = t111;

    // 0x14231041d: adc r10d, 0
    r10 = t112;

    // 0x142310421: shl r10, 0x2e
    r10 = t113;

    // 0x142310425: and r15, r12
    r15 = t114;

    // 0x142310428: or r15, r10
    r15 = t115;

    // 0x142310435: mov r10, qword ptr [rbp - 0x50]
    r10 = v2969;

    // 0x14231043c: mov rdx, r13
    rdx = v4294;

    // 0x14231044f: imul r8, rbx
    r8 = v4977;

    // 0x142310453: mov r12, qword ptr [rbp - 0x88]
    r12 = v3243;

    // 0x142310471: mov rdx, r13
    rdx = v4294;

    // 0x142310484: imul r8, rbx
    r8 = v5039;

    // 0x14231049b: mov rdx, r13
    rdx = v4294;

    // 0x1423104ae: imul r8, rbx
    r8 = v5088;

    // 0x1423104cc: mov rdx, r13
    rdx = v4294;

    // 0x1423104df: imul r8, rbx
    r8 = v5148;

    // 0x1423104fd: mov rdx, r13
    rdx = v4294;

    // 0x142310510: imul r8, rbx
    r8 = v5208;

    // 0x142310548: add rdx, qword ptr [rbp - 0x128]
    rdx = t116;

    // 0x14231054f: mov r8, r12
    r8 = v4989;

    // 0x142310552: sub r8, rdx
    r8 = t117;

    // 0x142310555: add rcx, r8
    rcx = t118;

    // 0x142310558: imul rcx, rdi
    rcx = v5293;

    // 0x14231055c: mov rax, r9
    rax = v4546;

    // 0x14231055f: mov r8, r9
    r8 = v4546;

    // 0x142310562: sub r8, rdx
    r8 = t119;

    // 0x142310565: sub r8, rcx
    r8 = t120;

    // 0x142310572: add r9, r8
    r9 = t121;

    // 0x142310575: add rcx, rdx
    rcx = t122;

    // 0x142310578: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4277;

    // 0x14231057c: imul r9, rbx
    r9 = v5327;

    // 0x142310580: add rcx, r9
    rcx = t123;

    // 0x14231058a: mov rdx, rax
    rdx = v5305;

    // 0x14231058d: sub rdx, r15
    rdx = t124;

    // 0x142310590: imul rdx, rdi
    rdx = v5370;

    // 0x142310598: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3077;

    // 0x14231059f: imul rdx, rdi
    rdx = v5395;

    // 0x1423105ee: mov rcx, r12
    rcx = v4989;

    // 0x1423105f1: mov r14, qword ptr [rbp - 0x118]
    r14 = v3541;

    // 0x14231061b: imul r8, rdi
    r8 = v5542;

    // 0x142310622: mov rdx, rax
    rdx = v5554;

    // 0x14231063e: mov r8, rbx
    r8 = v5343;

    // 0x142310641: imul r9, rbx
    r9 = v5582;

    // 0x14231067c: imul rcx, rdi
    rcx = v5667;

    // 0x142310696: mov rbx, r14
    rbx = v5505;

    // 0x14231069c: imul rdx, r8
    rdx = v5697;

    // 0x1423106a0: mov rsi, r8
    rsi = v5606;

    // 0x1423106ad: mov r9, qword ptr [rbp - 0x28]
    r9 = v3140;

    // 0x1423106d1: mov rax, r8
    rax = v5777;

    // 0x1423106d4: imul rax, rdi
    rax = v5785;

    // 0x1423106f8: imul r9, rdi
    r9 = v5750;

    // 0x142310718: imul rdx, rsi
    rdx = v5818;

    // 0x14231071c: mov r13, rsi
    r13 = v5727;

    // 0x14231074c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3567;

    // 0x142310753: mov rcx, rsi
    rcx = v5950;

    // 0x142310764: mov rax, rcx
    rax = v5954;

    // 0x14231076a: mov r9, rax
    r9 = v5965;

    // 0x14231076d: add r14, r8
    r14 = v5938;

    // 0x1423107a8: add rax, r9
    rax = v5970;

    // 0x1423107b8: mov r14, rax
    r14 = v6028;

    // 0x1423107be: add r14, r14
    r14 = v6048;

    // 0x1423107c1: lea r10, [rax + r8]
    r10 = v6044;

    // 0x1423107c5: mov r9, r10
    r9 = v6063;

    // 0x1423107c8: sub r10, r14
    r10 = v6063;

    // 0x1423107cb: mov r14, rax
    r14 = v6028;

    // 0x142310814: mov rax, rdx
    rax = v6191;

    // 0x14231083e: imul rdx, r13
    rdx = v6229;

    // 0x142310856: mov r10, qword ptr [rbp - 0x58]
    r10 = v3528;

    // 0x14231085a: mov rdx, r10
    rdx = v6272;

    // 0x142310864: mov rcx, rdx
    rcx = v6283;

    // 0x14231086b: mov r8, rdx
    r8 = v6283;

    // 0x142310878: mov r12, r8
    r12 = v6312;

    // 0x142310885: mov r9, r10
    r9 = v6272;

    // 0x14231088f: mov rcx, r9
    rcx = v6332;

    // 0x142310896: mov rdx, r9
    rdx = v6332;

    // 0x1423108b5: mov r8, r10
    r8 = v6272;

    // 0x1423108bf: mov rcx, r8
    rcx = v6387;

    // 0x1423108c6: mov r14, r8
    r14 = v6387;

    // 0x1423108f1: mov r8, r10
    r8 = v6272;

    // 0x1423108fb: mov rcx, r8
    rcx = v6454;

    // 0x142310902: mov r14, r8
    r14 = v6454;

    // 0x142310940: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4815;

    // 0x142310944: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4843;

    // 0x142310959: mov r14, r10
    r14 = v6272;

    // 0x142310963: mov rcx, r14
    rcx = v6571;

    // 0x14231096a: mov r12, r14
    r12 = v6571;

    // 0x142310974: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5378;

    // 0x14231099f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4999;

    // 0x1423109bf: mov r9, rdx
    r9 = v6665;

    // 0x1423109cc: mov rdi, rcx
    rdi = v6663;

    // 0x1423109cf: mov r10, rcx
    r10 = v6663;

    // 0x1423109d9: mov rcx, rdi
    rcx = v6682;

    // 0x1423109e0: mov rdx, rdi
    rdx = v6682;

    // 0x142310a05: mov rdi, r10
    rdi = v6673;

    // 0x142310a08: mov r11, r10
    r11 = v6673;

    // 0x142310a12: mov rcx, rdi
    rcx = v6753;

    // 0x142310a19: mov r8, rdi
    r8 = v6753;

    // 0x142310a2e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2969;

    // 0x142310a35: mov r10, qword ptr [rbp - 0x48]
    r10 = v3971;

    // 0x142310a4d: sub rsi, rax
    rsi = v6821;

    // 0x142310a50: imul rsi, rcx
    rsi = v6823;

    // 0x142310a70: mov rbx, rcx
    rbx = v6869;

    // 0x142310a81: mov r8, r11
    r8 = v6744;

    // 0x142310a8b: mov rcx, r8
    rcx = v6895;

    // 0x142310a92: mov r9, r8
    r9 = v6895;

    // 0x142310acc: mov r8, r11
    r8 = v6744;

    // 0x142310add: mov rcx, r8
    rcx = v6990;

    // 0x142310ae4: mov r9, r8
    r9 = v6990;

    // 0x142310b2a: mov r8, r11
    r8 = v6744;

    // 0x142310b34: mov rcx, r8
    rcx = v7100;

    // 0x142310b3b: mov r9, r8
    r9 = v7100;

    // 0x142310b56: add rsi, rax
    rsi = v6831;

    // 0x142310b59: mov rax, r9
    rax = v7140;

    // 0x142310b72: mov r9, rax
    r9 = v7188;

    // 0x142310b83: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3567;

    // 0x142310b8a: mov rdi, r8
    rdi = v7210;

    // 0x142310b8d: xor rdi, rdx
    rdi = v7208;

    // 0x142310b94: mov rcx, rdi
    rcx = v7221;

    // 0x142310b9b: mov rax, rdi
    rax = v7221;

    // 0x142310ba9: add r15, rsi
    r15 = v7158;

    // 0x142310bbd: mov rsi, r8
    rsi = v7210;

    // 0x142310bc0: xor rsi, rdx
    rsi = v7273;

    // 0x142310bc7: mov rcx, rsi
    rcx = v7284;

    // 0x142310bce: mov rdi, rsi
    rdi = v7284;

    // 0x142310be2: mov r11, r13
    r11 = v5874;

    // 0x142310bfc: imul rdx, rcx
    rdx = v7337;

    // 0x142310c00: mov r10, rdx
    r10 = v7358;

    // 0x142310c21: mov rsi, r8
    rsi = v7210;

    // 0x142310c24: xor rsi, rdx
    rsi = v7385;

    // 0x142310c2b: mov rcx, rsi
    rcx = v7396;

    // 0x142310c32: mov rdi, rsi
    rdi = v7396;

    // 0x142310c61: mov rsi, r8
    rsi = v7210;

    // 0x142310c64: xor rsi, rdx
    rsi = v7457;

    // 0x142310c6b: mov rcx, rsi
    rcx = v7468;

    // 0x142310c72: mov rdi, rsi
    rdi = v7468;

    // 0x142310ca5: mov rsi, r8
    rsi = v7210;

    // 0x142310ca8: xor rsi, rdx
    rsi = v7531;

    // 0x142310caf: mov rcx, rsi
    rcx = v7542;

    // 0x142310cb6: mov rdi, rsi
    rdi = v7542;

    // 0x142310cd1: mov rax, rdi
    rax = v7582;

    // 0x142310cd7: mov rdi, r10
    rdi = v7362;

    // 0x142310cee: mov r8, qword ptr [rbp - 0x110]
    r8 = v3645;

    // 0x142310cf5: mov rsi, r8
    rsi = v7633;

    // 0x142310cf8: xor rsi, rdx
    rsi = t125;

    // 0x142310cfb: imul rsi, rdx
    rsi = t126;

    // 0x142310cff: mov rcx, rsi
    rcx = v7644;

    // 0x142310d02: shr rcx, 0x3c
    rcx = t127;

    // 0x142310d06: mov r13, rsi
    r13 = v7644;

    // 0x142310d09: shr r13, 0x20
    r13 = t128;

    // 0x142310d0d: shr r13, cl
    r13 = t129;

    // 0x142310d1d: xor r13, rsi
    r13 = t130;

    // 0x142310d20: imul r13, rdx
    r13 = t131;

    // 0x142310d2e: mov rdx, r8
    rdx = v7633;

    // 0x142310d31: mov rbx, r8
    rbx = v7633;

    // 0x142310d34: xor rdx, rax
    rdx = t132;

    // 0x142310d37: imul rdx, rax
    rdx = t133;

    // 0x142310d3b: mov rcx, rdx
    rcx = v7707;

    // 0x142310d3e: shr rcx, 0x3c
    rcx = t134;

    // 0x142310d42: mov r10, rdx
    r10 = v7707;

    // 0x142310d45: shr r10, 0x20
    r10 = t135;

    // 0x142310d49: shr r10, cl
    r10 = t136;

    // 0x142310d4c: xor r10, rdx
    r10 = t137;

    // 0x142310d4f: imul r10, rax
    r10 = t138;

    // 0x142310d70: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5893;

    // 0x142310d7a: lea rsi, [rdi + r14]
    rsi = v7610;

    // 0x142310d99: xor r10, r13
    r10 = t139;

    // 0x142310da9: sete dil
    rdi = t140;

    // 0x142310dbb: mov r10, rbx
    r10 = v7698;

    // 0x142310dbe: xor r10, rax
    r10 = t141;

    // 0x142310dc1: imul r10, rax
    r10 = t142;

    // 0x142310dc5: mov rcx, r10
    rcx = v7869;

    // 0x142310dc8: shr rcx, 0x3c
    rcx = t143;

    // 0x142310dcc: mov r11, r10
    r11 = v7869;

    // 0x142310dcf: shr r11, 0x20
    r11 = t144;

    // 0x142310dd3: shr r11, cl
    r11 = t145;

    // 0x142310dd6: xor r11, r10
    r11 = t146;

    // 0x142310dd9: imul r11, rax
    r11 = t147;

    // 0x142310ddd: xor r11, r13
    r11 = t148;

    // 0x142310def: sete cl
    rcx = t149;

    // 0x142310df2: mov rax, rcx
    rax = v7933;

    // 0x142310e03: mov r10, rbx
    r10 = v7698;

    // 0x142310e06: mov r12, rbx
    r12 = v7698;

    // 0x142310e09: xor r10, rdx
    r10 = t150;

    // 0x142310e0c: imul r10, rdx
    r10 = t151;

    // 0x142310e10: mov rcx, r10
    rcx = v7961;

    // 0x142310e13: shr rcx, 0x3c
    rcx = t152;

    // 0x142310e17: mov r11, r10
    r11 = v7961;

    // 0x142310e1a: shr r11, 0x20
    r11 = t153;

    // 0x142310e1e: shr r11, cl
    r11 = t154;

    // 0x142310e21: xor r11, r10
    r11 = t155;

    // 0x142310e24: imul r11, rdx
    r11 = t156;

    // 0x142310e28: mov edx, edi
    rdx = t157;

    // 0x142310e2a: and dl, al
    rdx = t158;

    // 0x142310e2c: and dl, r8b
    rdx = t159;

    // 0x142310e2f: xor r11, r13
    r11 = t160;

    // 0x142310e4b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5108;

    // 0x142310e67: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5168;

    // 0x142310e83: mov r8, qword ptr [rbp - 0xa8]
    r8 = v5228;

    // 0x142310e9f: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5349;

    // 0x142310ec4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5428;

    // 0x142310ec8: mov r10, qword ptr [rbp - 0x30]
    r10 = v5403;

    // 0x142310ed1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5851;

    // 0x142310ed5: mov r10, qword ptr [rbp - 0x28]
    r10 = v5826;

    // 0x142310edd: sete bl
    rbx = t161;

    // 0x142310eea: mov rax, r12
    rax = v7952;

    // 0x142310eed: xor rax, r11
    rax = t162;

    // 0x142310ef0: imul rax, r11
    rax = t163;

    // 0x142310ef4: mov rcx, rax
    rcx = v8167;

    // 0x142310ef7: shr rcx, 0x3c
    rcx = t164;

    // 0x142310efb: mov r12, rax
    r12 = v8167;

    // 0x142310efe: shr r12, 0x20
    r12 = t165;

    // 0x142310f02: shr r12, cl
    r12 = t166;

    // 0x142310f0f: mov r10, qword ptr [rbp - 0x98]
    r10 = v5612;

    // 0x142310f16: mov r8, qword ptr [rcx + r10]
    r8 = v8097;

    // 0x142310f1a: xor r12, rax
    r12 = t167;

    // 0x142310f1d: imul r12, r11
    r12 = t168;

    // 0x142310f21: xor r12, r13
    r12 = t169;

    // 0x142310f2b: sub r12, r15
    r12 = t170;

    // 0x142310f2e: sub r12, qword ptr [rbp - 0x90]
    r12 = t171;

    // 0x142310f35: sub r12, r14
    r12 = v8239;

    // 0x142310f38: sub r12, r9
    r12 = v8247;

    // 0x142310f45: add rdi, r12
    rdi = t172;

    // 0x142310f4f: add rsi, r9
    rsi = v8273;

    // 0x142310f68: mov r10, rax
    r10 = v8301;

    // 0x142310f72: add rcx, rdi
    rcx = v8291;

    // 0x142310f79: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2969;

    // 0x142310f85: mov rdx, r8
    rdx = v8200;

    // 0x142310f95: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3502;

    // 0x142310f9c: imul rax, rsi
    rax = t173;

    // 0x142310fa0: sub rax, rdx
    rax = t174;

    // 0x142310fa3: mov r9, qword ptr [rbp - 0x60]
    r9 = v7188;

    // 0x142310fa7: mov rcx, r9
    rcx = v8388;

    // 0x142310faa: mov r11, qword ptr [rbp - 0x160]
    r11 = v6803;

    // 0x142310fb1: or rcx, r11
    rcx = v8392;

    // 0x142310fb4: imul rax, rcx
    rax = v8380;

    // 0x142310fb8: mov r14, rcx
    r14 = v8394;

    // 0x142310fbf: add rax, rdx
    rax = t175;

    // 0x142310fd6: mov r15, rdi
    r15 = v8344;

    // 0x142310fd9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3243;

    // 0x142310fe0: sub rcx, rax
    rcx = t176;

    // 0x142310ff0: add r12, rcx
    r12 = t177;

    // 0x142310ff3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v7345;

    // 0x142310ff7: imul r12, rdi
    r12 = v8468;

    // 0x142310ffb: mov rcx, rsi
    rcx = v8374;

    // 0x142310ffe: sub rcx, rax
    rcx = t178;

    // 0x142311001: sub rcx, r12
    rcx = t179;

    // 0x142311004: add r12, rax
    r12 = t180;

    // 0x142311007: mov rax, r10
    rax = v8312;

    // 0x14231100a: or rax, qword ptr [rbp - 0x68]
    rax = v7818;

    // 0x14231100e: mov r10, rax
    r10 = v8510;

    // 0x142311011: mov rsi, rax
    rsi = v8510;

    // 0x14231101b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7765;

    // 0x142311022: or r10, rdx
    r10 = v8532;

    // 0x142311029: mov r13, r10
    r13 = v8534;

    // 0x142311033: add r12, rcx
    r12 = v8500;

    // 0x142311050: xor rax, qword ptr [rbp - 0x120]
    rax = t181;

    // 0x142311057: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3515;

    // 0x14231105e: sub rcx, rax
    rcx = t182;

    // 0x142311061: mov r10, r11
    r10 = v8392;

    // 0x142311067: or r10, rdx
    r10 = v8604;

    // 0x14231106a: or r10, rsi
    r10 = v8611;

    // 0x14231106d: or r10, r9
    r10 = v8618;

    // 0x142311077: imul rcx, r10
    rcx = v8594;

    // 0x14231107b: add rcx, rax
    rcx = t183;

    // 0x142311085: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8080;

    // 0x14231108c: sub rcx, rax
    rcx = t184;

    // 0x14231108f: imul rcx, r14
    rcx = v8668;

    // 0x142311093: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3528;

    // 0x142311097: sub rdx, rax
    rdx = t185;

    // 0x14231109a: add rax, rcx
    rax = t186;

    // 0x14231109d: sub rdx, rcx
    rdx = t187;

    // 0x1423110a0: mov rcx, r13
    rcx = v8545;

    // 0x1423110a3: or rcx, rdi
    rcx = v8476;

    // 0x1423110a6: imul rdx, rcx
    rdx = v8698;

    // 0x1423110aa: add rdx, rax
    rdx = t188;

    // 0x1423110b1: mov rdx, qword ptr [rbp - 0x168]
    rdx = v7060;

    // 0x1423110c4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3368;

    // 0x1423110cb: sub rdi, r8
    rdi = t189;

    // 0x1423110e7: or rdx, rcx
    rdx = v8708;

    // 0x1423110f1: mov rax, qword ptr [rbp - 0x80]
    rax = v3708;

    // 0x1423110f5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8063;

    // 0x1423110fc: sub rax, rcx
    rax = t190;

    // 0x1423110ff: imul rax, rdx
    rax = v8817;

    // 0x142311103: add rax, rcx
    rax = t191;

    // 0x14231110f: mov rax, rdi
    rax = v8753;

    // 0x142311112: imul rax, rdx
    rax = v8850;

    // 0x142311116: add rax, r8
    rax = t192;

    // 0x142311129: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3161;

    // 0x14231113f: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3182;

    // 0x142311158: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6869;

    // 0x14231116d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4277;

    // 0x142311173: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5893;

    // 0x142311185: and bl, byte ptr [rbp - 3]
    rbx = t193;

    // 0x14231118e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7933;

    // 0x14231119a: mov r11, rdx
    r11 = v8913;

    // 0x1423111a1: imul r11, rdi
    r11 = v8948;

    // 0x1423111a5: imul r14, rdi
    r14 = v8890;

    // 0x1423111a9: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3203;

    // 0x1423111b3: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3224;

    // 0x1423111bd: imul rcx, rsi
    rcx = v9083;

    // 0x1423111c1: mul rsi
    rax = v9073;

    // 0x1423111c4: or rdx, rcx
    rdx = v9091;

    // 0x1423111e5: mov rbx, r8
    rbx = v8200;

    // 0x1423111f0: mov r10, r8
    r10 = v8200;

    // 0x142311211: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v5729;

    // 0x142311218: mov rax, qword ptr [rax + rcx]
    rax = v8097;

    // 0x14231122d: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5972;

    // 0x142311234: mov rsi, qword ptr [rbp - 0x198]
    rsi = v6251;

    // 0x14231128d: mov r9, qword ptr [rbp - 0x1f0]
    r9 = v3410;

    // 0x142311294: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8325;

    // 0x14231129f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8647;

    // 0x1423112aa: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8719;

    // 0x1423112b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8856;

    // 0x1423112bd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8829;

    // 0x1423112d6: seta cl
    rcx = t194;

    // 0x1423112f9: or rax, rbx
    rax = v9508;

    // 0x1423112fc: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3554;

    // 0x142311303: sub rcx, rax
    rcx = t195;

    // 0x142311306: mov r10, qword ptr [rbp - 0x158]
    r10 = v8625;

    // 0x14231130d: imul rcx, r10
    rcx = v9539;

    // 0x142311311: add rcx, rax
    rcx = t196;

    // 0x142311325: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3567;

    // 0x142311330: mov r8, qword ptr [rbp - 0xa8]
    r8 = v8097;

    // 0x14231133a: mov r11, qword ptr [rbp - 0x28]
    r11 = v8394;

    // 0x14231133e: imul rax, r11
    rax = v9582;

    // 0x142311345: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v6191;

    // 0x14231134c: sub rdx, rax
    rdx = v9604;

    // 0x14231134f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7345;

    // 0x142311353: imul rdx, rsi
    rdx = v9606;

    // 0x142311357: sub rcx, rax
    rcx = v9574;

    // 0x14231135a: add rax, rdx
    rax = v9616;

    // 0x142311360: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8534;

    // 0x14231136b: add rcx, rax
    rcx = v9628;

    // 0x142311375: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3258;

    // 0x14231137f: imul rcx, r11
    rcx = v9671;

    // 0x142311383: mov rax, qword ptr [rbp - 0x130]
    rax = v3057;

    // 0x14231138d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8428;

    // 0x1423113a4: imul rax, rsi
    rax = v9705;

    // 0x1423113a8: mov rdx, qword ptr [rbp - 0x208]
    rdx = v3279;

    // 0x1423113af: sub rdx, rax
    rdx = t197;

    // 0x1423113b2: sub rdx, rcx
    rdx = t198;

    // 0x1423113c0: mov r13, rdi
    r13 = v9644;

    // 0x1423113c3: add rcx, rdx
    rcx = v9743;

    // 0x1423113d7: mov r15, qword ptr [rbp - 0x50]
    r15 = v2969;

    // 0x1423113de: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3580;

    // 0x1423113e5: sub rdx, rax
    rdx = t199;

    // 0x1423113f2: add rcx, rdx
    rcx = t200;

    // 0x1423113f5: imul rcx, r10
    rcx = v9799;

    // 0x142311406: add rdx, rcx
    rdx = t201;

    // 0x142311410: mov r8, qword ptr [rbp - 0x218]
    r8 = v3300;

    // 0x14231141e: imul r8, r11
    r8 = v9842;

    // 0x14231142f: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3120;

    // 0x142311439: mov rax, rcx
    rax = v9856;

    // 0x14231144c: imul rdx, rsi
    rdx = v9885;

    // 0x142311450: mov rax, qword ptr [rbp - 0x230]
    rax = v3321;

    // 0x142311457: sub rax, rdx
    rax = t202;

    // 0x14231145a: sub rax, r8
    rax = t203;

    // 0x142311468: add r8, rax
    r8 = v9923;

    // 0x14231146b: mov r14, qword ptr [rbp - 0x128]
    r14 = v3593;

    // 0x142311472: mov rax, qword ptr [rbp - 0x1a0]
    rax = v6648;

    // 0x142311479: sub r14, rax
    r14 = t204;

    // 0x14231147c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8795;

    // 0x142311483: imul r14, rdx
    r14 = v9947;

    // 0x142311487: add r14, rax
    r14 = t205;

    // 0x14231148a: mov r10, qword ptr [rbp - 0x210]
    r10 = v3606;

    // 0x142311491: mov rax, qword ptr [rbp - 0x170]
    rax = v8046;

    // 0x142311498: sub r10, rax
    r10 = t206;

    // 0x14231149b: imul r10, rdx
    r10 = v9973;

    // 0x14231149f: add r10, rax
    r10 = t207;

    // 0x1423114ac: mov rax, qword ptr [rbp - 0x220]
    rax = v3632;

    // 0x1423114c1: mov r11, rax
    r11 = v9995;

    // 0x1423114c7: add rdx, rdi
    rdx = v9997;

    // 0x1423114ca: mov rbx, qword ptr [rbp - 0x228]
    rbx = v3619;

    // 0x1423114d5: add rsi, rdx
    rsi = v10010;

    // 0x1423114d8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8875;

    // 0x1423114df: mov r12, qword ptr [rbp - 0xc8]
    r12 = v8898;

    // 0x1423114f0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8948;

    // 0x1423114f4: imul rsi, rdx
    rsi = v10044;

    // 0x1423114f8: imul rax, rdx
    rax = v10034;

    // 0x1423114fc: mov rdx, rax
    rdx = v10069;

    // 0x142311502: mov r8, rdi
    r8 = v10032;

    // 0x142311505: mov rdi, rsi
    rdi = v10065;

    // 0x14231151b: mov rax, rbx
    rax = v10114;

    // 0x142311521: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9032;

    // 0x14231152d: add r11, rdx
    r11 = v10075;

    // 0x14231154f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3645;

    // 0x142311556: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9208;

    // 0x14231155a: sub rsi, rdi
    rsi = t208;

    // 0x14231155d: mov r10, qword ptr [rbp - 0x28]
    r10 = v8394;

    // 0x142311561: mov rax, r10
    rax = v10219;

    // 0x142311564: imul rax, rsi
    rax = v10211;

    // 0x14231156b: sub rcx, rax
    rcx = t209;

    // 0x142311578: add rdx, rcx
    rdx = t210;

    // 0x14231157b: sub rsi, rax
    rsi = t211;

    // 0x14231157e: add rax, rdi
    rax = t212;

    // 0x142311581: mov r12, qword ptr [rbp - 0x18]
    r12 = v7345;

    // 0x142311585: imul rdx, r12
    rdx = v10245;

    // 0x142311589: add rax, rdx
    rax = t213;

    // 0x14231158c: sub rsi, rdx
    rsi = t214;

    // 0x142311593: add rsi, rax
    rsi = v10275;

    // 0x14231159d: mov r8, qword ptr [rbp - 0x140]
    r8 = v3489;

    // 0x1423115a4: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v6510;

    // 0x1423115bf: imul rax, r10
    rax = v10330;

    // 0x1423115c3: mov r14, r10
    r14 = v10219;

    // 0x1423115c9: mov rsi, qword ptr [rbp - 0x188]
    rsi = v7582;

    // 0x1423115e0: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v7765;

    // 0x1423115fb: sub rsi, rdx
    rsi = v10387;

    // 0x142311611: add rax, rdx
    rax = v10421;

    // 0x142311621: mov r11, qword ptr [rbp - 0xc0]
    r11 = v8510;

    // 0x14231162c: add rcx, rdi
    rcx = v10439;

    // 0x142311643: mov rdx, r8
    rdx = v10314;

    // 0x142311646: mov r10, qword ptr [rbp - 0x118]
    r10 = v3541;

    // 0x142311672: sub rdx, rsi
    rdx = v10503;

    // 0x142311682: add rdi, qword ptr [rbp - 0xb8]
    rdi = t215;

    // 0x142311691: add rsi, rax
    rsi = v10474;

    // 0x1423116a1: add rax, rdi
    rax = v10565;

    // 0x1423116c1: add rcx, rax
    rcx = v10495;

    // 0x1423116d5: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v6711;

    // 0x1423116f8: add rcx, rdx
    rcx = v10639;

    // 0x1423116fb: imul rcx, r14
    rcx = v10641;

    // 0x14231170f: imul rsi, r12
    rsi = v10663;

    // 0x142311727: sub rdx, rdi
    rdx = v10675;

    // 0x14231173b: add rax, r10
    rax = v10483;

    // 0x142311744: add rax, rdi
    rax = v10735;

    // 0x142311747: add rax, r8
    rax = v10743;

    // 0x14231175b: mov r12, r9
    r12 = v9371;

    // 0x142311765: pop rbp
    rbp = v2057;

    // 0x1403e786e: mov rsp, r12
    rsp = v10777;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8558;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9397;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9410;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9423;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9436;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9553;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9650;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9757;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9821;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9935;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9961;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9985;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10295;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e787e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x14047384a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003d510: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003d521: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14230fde1: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14230fdf9: mov ecx, r13d
    *(bytes<0>*)<sym> = t300;

    // 0x14230fdfc: and ecx, edi
    *(bytes<0>*)<sym> = t301;

    // 0x14230fdfe: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t302;
    *(uint8_t*)0x7fff001fee1a = t303;
    *(uint8_t*)0x7fff001fee19 = t304;
    *(uint32_t*)0x7fff001fee18 = v2799;

    // 0x14230fe01: lea esi, [r13 + 0x108]
    *(bytes<0>*)<sym> = t305;

    // 0x14230fe08: and esi, edi
    *(bytes<0>*)<sym> = t306;

    // 0x14230fe11: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v2827;

    // 0x14230fe15: mov eax, edx
    *(bytes<0>*)<sym> = t314;

    // 0x14230fe17: and eax, edi
    *(bytes<0>*)<sym> = t315;

    // 0x14230fe1b: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t316;
    *(uint8_t*)0x7fff001fee12 = t317;
    *(uint8_t*)0x7fff001fee11 = t318;
    *(uint32_t*)0x7fff001fee10 = v2848;

    // 0x14230fe1e: cmp esi, ecx
    *(bytes<0>*)<sym> = t319;

    // 0x14230fe20: mov eax, edx
    *(bytes<0>*)<sym> = t314;

    // 0x14230fe22: adc eax, 0
    *(bytes<0>*)<sym> = t320;

    // 0x14230fe27: and ecx, edi
    *(bytes<0>*)<sym> = t321;

    // 0x14230fe37: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t322;
    *(uint8_t*)0x7fff001fedfe = t323;
    *(uint8_t*)0x7fff001fedfd = t324;
    *(uint8_t*)0x7fff001fedfc = t325;
    *(uint8_t*)0x7fff001fedfb = t326;
    *(uint8_t*)0x7fff001fedfa = t327;
    *(uint8_t*)0x7fff001fedf9 = t328;
    *(uint64_t*)0x7fff001fedf8 = v2911;

    // 0x14230fe3b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t329;

    // 0x14230fe3d: adc eax, 0
    *(bytes<0>*)<sym> = t330;

    // 0x14230fe5c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x8f;
    *(uint8_t*)0x7fff001fede6 = 0x6e;
    *(uint8_t*)0x7fff001fede5 = 0x4;
    *(uint8_t*)0x7fff001fede4 = 0x4c;
    *(uint8_t*)0x7fff001fede3 = 0xec;
    *(uint8_t*)0x7fff001fede2 = 0x55;
    *(uint8_t*)0x7fff001fede1 = 0x27;
    *(uint64_t*)0x7fff001fede0 = v2969;

    // 0x14230fe6a: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2e6cde1b6340cb4b;

    // 0x14230fe7e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x2e6cde1b6340cb4c;

    // 0x14230fea1: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0xc73288a8;

    // 0x14230feb1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x6e;
    *(uint8_t*)0x7fff001fed06 = 0x36;
    *(uint8_t*)0x7fff001fed05 = 0x56;
    *(uint8_t*)0x7fff001fed04 = 0xb1;
    *(uint8_t*)0x7fff001fed03 = 0x6f;
    *(uint8_t*)0x7fff001fed02 = 0xb;
    *(uint8_t*)0x7fff001fed01 = 0xfb;
    *(uint64_t*)0x7fff001fed00 = v3057;

    // 0x14230fec8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3077;

    // 0x14230fed9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3100;

    // 0x14230feea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x77;
    *(uint8_t*)0x7fff001fecfe = 0xd8;
    *(uint8_t*)0x7fff001fecfd = 0xf;
    *(uint8_t*)0x7fff001fecfc = 0x98;
    *(uint8_t*)0x7fff001fecfb = 0x28;
    *(uint8_t*)0x7fff001fecfa = 0xb8;
    *(uint8_t*)0x7fff001fecf9 = 0x41;
    *(uint64_t*)0x7fff001fecf8 = v3120;

    // 0x14230fefe: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3140;

    // 0x14230ff0f: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3161;

    // 0x14230ff23: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3182;

    // 0x14230ff35: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0xd0;
    *(uint8_t*)0x7fff001fec4e = 0xf8;
    *(uint8_t*)0x7fff001fec4d = 0x84;
    *(uint8_t*)0x7fff001fec4c = 0x39;
    *(uint8_t*)0x7fff001fec4b = 0x48;
    *(uint8_t*)0x7fff001fec4a = 0xd2;
    *(uint8_t*)0x7fff001fec49 = 0xe7;
    *(uint64_t*)0x7fff001fec48 = v3203;

    // 0x14230ff47: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3224;

    // 0x14230ff56: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v3243;

    // 0x14230ff63: mov qword ptr [rbp - 0x200], r10
    *(uint8_t*)0x7fff001fec37 = 0x4f;
    *(uint8_t*)0x7fff001fec36 = 0x8;
    *(uint8_t*)0x7fff001fec35 = 0x4;
    *(uint8_t*)0x7fff001fec34 = 0x47;
    *(uint8_t*)0x7fff001fec33 = 0xb7;
    *(uint8_t*)0x7fff001fec32 = 0x2c;
    *(uint8_t*)0x7fff001fec31 = 0x98;
    *(uint64_t*)0x7fff001fec30 = v3258;

    // 0x14230ff75: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t331;
    *(uint8_t*)0x7fff001fec2e = t332;
    *(uint8_t*)0x7fff001fec2d = t333;
    *(uint8_t*)0x7fff001fec2c = t334;
    *(uint8_t*)0x7fff001fec2b = t335;
    *(uint8_t*)0x7fff001fec2a = t336;
    *(uint8_t*)0x7fff001fec29 = t337;
    *(uint64_t*)0x7fff001fec28 = v3279;

    // 0x14230ff82: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x2c;
    *(uint8_t*)0x7fff001fec1e = 0xf7;
    *(uint8_t*)0x7fff001fec1d = 0xf4;
    *(uint8_t*)0x7fff001fec1c = 0x3a;
    *(uint8_t*)0x7fff001fec1b = 0x39;
    *(uint8_t*)0x7fff001fec1a = 0x13;
    *(uint8_t*)0x7fff001fec19 = 0x7;
    *(uint64_t*)0x7fff001fec18 = v3300;

    // 0x14230ff94: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = t338;
    *(uint8_t*)0x7fff001fec06 = t339;
    *(uint8_t*)0x7fff001fec05 = t340;
    *(uint8_t*)0x7fff001fec04 = t341;
    *(uint8_t*)0x7fff001fec03 = t342;
    *(uint8_t*)0x7fff001fec02 = t343;
    *(uint8_t*)0x7fff001fec01 = t344;
    *(uint64_t*)0x7fff001fec00 = v3321;

    // 0x14230ffa0: mov r11d, eax
    *(bytes<0>*)<sym> = t345;

    // 0x14230ffa8: and r11d, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x14230ffab: lea r14d, [rax + 0x60]
    *(bytes<0>*)<sym> = t347;

    // 0x14230ffaf: and r14d, ecx
    *(bytes<0>*)<sym> = t348;

    // 0x14230ffbc: mov r15d, edi
    *(bytes<0>*)<sym> = t349;

    // 0x14230ffbf: and r15d, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x14230ffc8: cmp r14d, r11d
    *(bytes<0>*)<sym> = t351;

    // 0x14230ffcb: mov r11d, edi
    *(bytes<0>*)<sym> = t349;

    // 0x14230ffce: adc r11d, 0
    *(bytes<0>*)<sym> = t352;

    // 0x14230ffdf: and r12d, r8d
    *(bytes<0>*)<sym> = t353;

    // 0x14230ffe8: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t354;
    *(uint8_t*)0x7fff001fed5e = t355;
    *(uint8_t*)0x7fff001fed5d = t356;
    *(uint8_t*)0x7fff001fed5c = t357;
    *(uint8_t*)0x7fff001fed5b = t358;
    *(uint8_t*)0x7fff001fed5a = t359;
    *(uint8_t*)0x7fff001fed59 = t360;
    *(uint64_t*)0x7fff001fed58 = v3368;

    // 0x14230fff3: cmp r12d, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x14230fff6: mov r15d, r11d
    *(bytes<0>*)<sym> = t362;

    // 0x14230fff9: adc r15d, 0
    *(bytes<0>*)<sym> = t363;

    // 0x14230fffd: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v3410;

    // 0x142310007: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x95;
    *(uint8_t*)0x7fff001fecf6 = 0xe9;
    *(uint8_t*)0x7fff001fecf5 = 0x1a;
    *(uint8_t*)0x7fff001fecf4 = 0x5c;
    *(uint8_t*)0x7fff001fecf3 = 0x15;
    *(uint8_t*)0x7fff001fecf2 = 0x12;
    *(uint8_t*)0x7fff001fecf1 = 0x6c;
    *(uint64_t*)0x7fff001fecf0 = v3489;

    // 0x142310012: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t364;
    *(uint8_t*)0x7fff001fed76 = t365;
    *(uint8_t*)0x7fff001fed75 = t366;
    *(uint8_t*)0x7fff001fed74 = t367;
    *(uint8_t*)0x7fff001fed73 = t368;
    *(uint8_t*)0x7fff001fed72 = t369;
    *(uint8_t*)0x7fff001fed71 = t370;
    *(uint64_t*)0x7fff001fed70 = v3502;

    // 0x14231001d: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t371;
    *(uint8_t*)0x7fff001fed56 = t372;
    *(uint8_t*)0x7fff001fed55 = t373;
    *(uint8_t*)0x7fff001fed54 = t374;
    *(uint8_t*)0x7fff001fed53 = t375;
    *(uint8_t*)0x7fff001fed52 = t376;
    *(uint8_t*)0x7fff001fed51 = t377;
    *(uint64_t*)0x7fff001fed50 = v3515;

    // 0x142310028: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3528;

    // 0x142310033: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v3541;

    // 0x142310041: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = t378;
    *(uint8_t*)0x7fff001fec3e = t379;
    *(uint8_t*)0x7fff001fec3d = t380;
    *(uint8_t*)0x7fff001fec3c = t381;
    *(uint8_t*)0x7fff001fec3b = t382;
    *(uint8_t*)0x7fff001fec3a = t383;
    *(uint8_t*)0x7fff001fec39 = t384;
    *(uint64_t*)0x7fff001fec38 = v3554;

    // 0x14231004f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3567;

    // 0x14231005d: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t385;
    *(uint8_t*)0x7fff001fed16 = t386;
    *(uint8_t*)0x7fff001fed15 = t387;
    *(uint8_t*)0x7fff001fed14 = t388;
    *(uint8_t*)0x7fff001fed13 = t389;
    *(uint8_t*)0x7fff001fed12 = t390;
    *(uint8_t*)0x7fff001fed11 = t391;
    *(uint64_t*)0x7fff001fed10 = v3580;

    // 0x14231006b: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = t392;
    *(uint8_t*)0x7fff001fed0e = t393;
    *(uint8_t*)0x7fff001fed0d = t394;
    *(uint8_t*)0x7fff001fed0c = t395;
    *(uint8_t*)0x7fff001fed0b = t396;
    *(uint8_t*)0x7fff001fed0a = t397;
    *(uint8_t*)0x7fff001fed09 = t398;
    *(uint64_t*)0x7fff001fed08 = v3593;

    // 0x142310079: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = t399;
    *(uint8_t*)0x7fff001fec26 = t400;
    *(uint8_t*)0x7fff001fec25 = t401;
    *(uint8_t*)0x7fff001fec24 = t402;
    *(uint8_t*)0x7fff001fec23 = t403;
    *(uint8_t*)0x7fff001fec22 = t404;
    *(uint8_t*)0x7fff001fec21 = t405;
    *(uint64_t*)0x7fff001fec20 = v3606;

    // 0x142310087: mov qword ptr [rbp - 0x228], r12
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3619;

    // 0x142310095: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3632;

    // 0x1423100a3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t406;
    *(uint8_t*)0x7fff001fed26 = t407;
    *(uint8_t*)0x7fff001fed25 = t408;
    *(uint8_t*)0x7fff001fed24 = t409;
    *(uint8_t*)0x7fff001fed23 = t410;
    *(uint8_t*)0x7fff001fed22 = t411;
    *(uint8_t*)0x7fff001fed21 = t412;
    *(uint64_t*)0x7fff001fed20 = v3645;

    // 0x1423100df: lea esi, [rbx + r13]
    *(bytes<0>*)<sym> = t413;

    // 0x1423100e3: and esi, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x1423100e9: cmp esi, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x1423100f3: lea ebx, [r14 + rdx]
    *(bytes<0>*)<sym> = t416;

    // 0x142310104: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = t417;

    // 0x14231010e: and r15d, r14d
    *(bytes<0>*)<sym> = t418;

    // 0x142310115: add r15d, r13d
    *(bytes<0>*)<sym> = t419;

    // 0x142310130: lea esi, [rcx + 0x70]
    *(bytes<0>*)<sym> = t420;

    // 0x142310133: and esi, r8d
    *(bytes<0>*)<sym> = t421;

    // 0x142310138: cmp esi, 0x70
    *(bytes<0>*)<sym> = t422;

    // 0x14231013e: add edi, ebx
    *(bytes<0>*)<sym> = t423;

    // 0x14231014d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t424;

    // 0x142310157: and r14d, ebx
    *(bytes<0>*)<sym> = t425;

    // 0x14231015a: add r14d, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x142310177: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t427;
    *(uint8_t*)0x7fff001fedb6 = t428;
    *(uint8_t*)0x7fff001fedb5 = t429;
    *(uint8_t*)0x7fff001fedb4 = t430;
    *(uint8_t*)0x7fff001fedb3 = t431;
    *(uint8_t*)0x7fff001fedb2 = t432;
    *(uint8_t*)0x7fff001fedb1 = t433;
    *(uint64_t*)0x7fff001fedb0 = v3708;

    // 0x14231017b: lea edi, [r10 + 0x11c]
    *(bytes<0>*)<sym> = t434;

    // 0x142310188: and edi, r9d
    *(bytes<0>*)<sym> = t435;

    // 0x14231018e: cmp edi, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x142310190: mov ebx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x142310192: adc ebx, 0
    *(bytes<0>*)<sym> = t438;

    // 0x14231019f: and r14d, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x1423101a6: cmp r14d, r15d
    *(bytes<0>*)<sym> = t440;

    // 0x1423101ac: mov ebx, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x1423101af: adc ebx, 0
    *(bytes<0>*)<sym> = t442;

    // 0x1423101c6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3971;

    // 0x1423101d2: lea esi, [r10 + 0x260]
    *(bytes<0>*)<sym> = t443;

    // 0x1423101df: and esi, r10d
    *(bytes<0>*)<sym> = t444;

    // 0x1423101e2: cmp esi, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1423101e4: mov edi, edx
    *(bytes<0>*)<sym> = t437;

    // 0x1423101e6: adc edi, 0
    *(bytes<0>*)<sym> = t446;

    // 0x1423101f2: and ebx, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x1423101fb: cmp ebx, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x142310201: mov edi, r9d
    *(bytes<0>*)<sym> = t441;

    // 0x142310204: adc edi, 0
    *(bytes<0>*)<sym> = t449;

    // 0x142310241: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x2e1f5ec72fbc4a;

    // 0x14231024b: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4277;

    // 0x1423102a5: mov qword ptr [rdi + rsi], r11
    *(uint64_t*)0x7fff001febf0 = v4366;

    // 0x1423102bd: cmp esi, 0x60
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423102dc: test r15d, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x142310344: lea esi, [r8 + 0x264]
    *(bytes<0>*)<sym> = t450;

    // 0x142310351: and esi, r12d
    *(bytes<0>*)<sym> = t451;

    // 0x142310357: cmp esi, edx
    *(bytes<0>*)<sym> = t452;

    // 0x14231035d: adc r14d, 0
    *(bytes<0>*)<sym> = t453;

    // 0x14231036b: and r15d, r12d
    *(bytes<0>*)<sym> = t454;

    // 0x14231036e: cmp r15d, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x142310375: mov r14d, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x142310378: adc r14d, 0
    *(bytes<0>*)<sym> = t457;

    // 0x1423103ad: cmp esi, 0x70
    *(bytes<0>*)<sym> = 0x400;

    // 0x1423103c4: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1423103de: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4815;

    // 0x1423103ef: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4843;

    // 0x1423103f3: lea r15d, [r8 + 0x274]
    *(bytes<0>*)<sym> = t458;

    // 0x1423103ff: and r15d, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x142310402: cmp r15d, edx
    *(bytes<0>*)<sym> = t460;

    // 0x142310409: adc eax, 0
    *(bytes<0>*)<sym> = t461;

    // 0x142310416: and r8d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x142310419: cmp r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t463;

    // 0x14231041d: adc r10d, 0
    *(bytes<0>*)<sym> = t464;

    // 0x142310460: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4999;

    // 0x1423104b8: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5108;

    // 0x1423104e9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5168;

    // 0x14231051a: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v5228;

    // 0x142310583: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t465;
    *(uint8_t*)0x7fff001fed96 = t466;
    *(uint8_t*)0x7fff001fed95 = t467;
    *(uint8_t*)0x7fff001fed94 = t468;
    *(uint8_t*)0x7fff001fed93 = t469;
    *(uint8_t*)0x7fff001fed92 = t470;
    *(uint8_t*)0x7fff001fed91 = t471;
    *(uint64_t*)0x7fff001fed90 = v5349;

    // 0x142310594: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v5378;

    // 0x1423105a3: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5403;

    // 0x1423105bb: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0xb0;
    *(uint8_t*)0x7fff001fedfe = 0xf7;
    *(uint8_t*)0x7fff001fedfd = 0xfb;
    *(uint8_t*)0x7fff001fedfc = 0xb8;
    *(uint8_t*)0x7fff001fedfb = 0x48;
    *(uint8_t*)0x7fff001fedfa = 0xd3;
    *(uint8_t*)0x7fff001fedf9 = 0x67;
    *(uint64_t*)0x7fff001fedf8 = v5428;

    // 0x1423105cf: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x2f;
    *(uint8_t*)0x7fff001fed2e = 0x7;
    *(uint8_t*)0x7fff001fed2d = 0x7b;
    *(uint8_t*)0x7fff001fed2c = 0xc6;
    *(uint8_t*)0x7fff001fed2b = 0xb7;
    *(uint8_t*)0x7fff001fed2a = 0x2d;
    *(uint8_t*)0x7fff001fed29 = 0x18;
    *(uint64_t*)0x7fff001fed28 = v5456;

    // 0x1423105da: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v5475;

    // 0x142310648: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v5612;

    // 0x1423106a6: mov qword ptr [rbp - 0x1c0], r9
    *(uint8_t*)0x7fff001fec77 = 0x75;
    *(uint8_t*)0x7fff001fec76 = 0xf4;
    *(uint8_t*)0x7fff001fec75 = 0xb4;
    *(uint8_t*)0x7fff001fec74 = 0x90;
    *(uint8_t*)0x7fff001fec73 = 0x5e;
    *(uint8_t*)0x7fff001fec72 = 0xb5;
    *(uint8_t*)0x7fff001fec71 = 0x7;
    *(uint64_t*)0x7fff001fec70 = v5729;

    // 0x1423106fc: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5826;

    // 0x142310714: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xd3;
    *(uint8_t*)0x7fff001fedc6 = 0x8;
    *(uint8_t*)0x7fff001fedc5 = 0xb;
    *(uint8_t*)0x7fff001fedc4 = 0xc5;
    *(uint8_t*)0x7fff001fedc3 = 0xc6;
    *(uint8_t*)0x7fff001fedc2 = 0xec;
    *(uint8_t*)0x7fff001fedc1 = 0xf8;
    *(uint64_t*)0x7fff001fedc0 = v5851;

    // 0x14231072b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xebce0b9d72993e00;

    // 0x142310732: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5893;

    // 0x142310770: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x9c;
    *(uint8_t*)0x7fff001fec8e = 0x9d;
    *(uint8_t*)0x7fff001fec8d = 0x7a;
    *(uint8_t*)0x7fff001fec8c = 0xbd;
    *(uint8_t*)0x7fff001fec8b = 0xf3;
    *(uint8_t*)0x7fff001fec8a = 0xd0;
    *(uint8_t*)0x7fff001fec89 = 0x5c;
    *(uint64_t*)0x7fff001fec88 = v5972;

    // 0x1423107f4: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423107fe: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142310817: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0xa5;
    *(uint8_t*)0x7fff001fec7e = 0xee;
    *(uint8_t*)0x7fff001fec7d = 0xb1;
    *(uint8_t*)0x7fff001fec7c = 0xd4;
    *(uint8_t*)0x7fff001fec7b = 0x28;
    *(uint8_t*)0x7fff001fec7a = 0xb6;
    *(uint8_t*)0x7fff001fec79 = 0xfd;
    *(uint64_t*)0x7fff001fec78 = v6191;

    // 0x142310845: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0xa5;
    *(uint8_t*)0x7fff001fec9e = 0xee;
    *(uint8_t*)0x7fff001fec9d = 0xb1;
    *(uint8_t*)0x7fff001fec9c = 0xd4;
    *(uint8_t*)0x7fff001fec9b = 0x28;
    *(uint8_t*)0x7fff001fec9a = 0xb6;
    *(uint8_t*)0x7fff001fec99 = 0xfd;
    *(uint64_t*)0x7fff001fec98 = v6251;

    // 0x142310926: mov qword ptr [rbp - 0x1c8], r12
    *(uint8_t*)0x7fff001fec6f = 0x46;
    *(uint8_t*)0x7fff001fec6e = 0xc2;
    *(uint8_t*)0x7fff001fec6d = 0x73;
    *(uint8_t*)0x7fff001fec6c = 0x66;
    *(uint8_t*)0x7fff001fec6b = 0xd5;
    *(uint8_t*)0x7fff001fec6a = 0xd4;
    *(uint8_t*)0x7fff001fec69 = 0x7a;
    *(uint64_t*)0x7fff001fec68 = v6510;

    // 0x142310978: mov dword ptr [rcx + r15], esi
    *(uint32_t*)0x7fff001febf0 = 0xc1c08c0;

    // 0x142310992: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4cba104514cbfb93;

    // 0x1423109a7: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0xa2;
    *(uint8_t*)0x7fff001fec96 = 0x23;
    *(uint8_t*)0x7fff001fec95 = 0x2f;
    *(uint8_t*)0x7fff001fec94 = 0x84;
    *(uint8_t*)0x7fff001fec93 = 0xc;
    *(uint8_t*)0x7fff001fec92 = 0x1c;
    *(uint8_t*)0x7fff001fec91 = 0x8;
    *(uint64_t*)0x7fff001fec90 = v6648;

    // 0x1423109ed: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v6711;

    // 0x142310a3c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6803;

    // 0x142310a66: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x94;
    *(uint8_t*)0x7fff001fecb6 = 0xd0;
    *(uint8_t*)0x7fff001fecb5 = 0x4c;
    *(uint8_t*)0x7fff001fecb4 = 0xaa;
    *(uint8_t*)0x7fff001fecb3 = 0x35;
    *(uint8_t*)0x7fff001fecb2 = 0xb6;
    *(uint8_t*)0x7fff001fecb1 = 0xbb;
    *(uint64_t*)0x7fff001fecb0 = v6851;

    // 0x142310a73: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6869;

    // 0x142310ab3: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xa8;
    *(uint8_t*)0x7fff001fecbe = 0x66;
    *(uint8_t*)0x7fff001fecbd = 0xb7;
    *(uint8_t*)0x7fff001fecbc = 0x4e;
    *(uint8_t*)0x7fff001fecbb = 0xe5;
    *(uint8_t*)0x7fff001fecba = 0xcd;
    *(uint8_t*)0x7fff001fecb9 = 0x55;
    *(uint64_t*)0x7fff001fecb8 = v6944;

    // 0x142310abe: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x142310acf: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0xa2;
    *(uint8_t*)0x7fff001feca6 = 0x23;
    *(uint8_t*)0x7fff001feca5 = 0x2f;
    *(uint8_t*)0x7fff001feca4 = 0x84;
    *(uint8_t*)0x7fff001feca3 = 0xc;
    *(uint8_t*)0x7fff001feca2 = 0x1c;
    *(uint8_t*)0x7fff001feca1 = 0x8;
    *(uint64_t*)0x7fff001feca0 = v6744;

    // 0x142310b0d: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0xd8;
    *(uint8_t*)0x7fff001fecce = 0x54;
    *(uint8_t*)0x7fff001feccd = 0x1b;
    *(uint8_t*)0x7fff001feccc = 0x6b;
    *(uint8_t*)0x7fff001feccb = 0xb2;
    *(uint8_t*)0x7fff001fecca = 0xdd;
    *(uint8_t*)0x7fff001fecc9 = 0xbc;
    *(uint64_t*)0x7fff001fecc8 = v7060;

    // 0x142310b1a: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x142310b4f: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fec87 = 0x5d;
    *(uint8_t*)0x7fff001fec86 = 0x5d;
    *(uint8_t*)0x7fff001fec85 = 0x1d;
    *(uint8_t*)0x7fff001fec84 = 0xd7;
    *(uint8_t*)0x7fff001fec83 = 0x54;
    *(uint8_t*)0x7fff001fec82 = 0xc5;
    *(uint8_t*)0x7fff001fec81 = 0x9;
    *(uint64_t*)0x7fff001fec80 = v7140;

    // 0x142310b75: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7188;

    // 0x142310bf8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7345;

    // 0x142310c10: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc8ec93bddf844bbb;

    // 0x142310c13: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x142310c50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5196c960f83afd92;

    // 0x142310c53: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x142310c90: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xaf389450487a1a71;

    // 0x142310c97: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x142310cca: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0xf1;
    *(uint8_t*)0x7fff001fecae = 0xa2;
    *(uint8_t*)0x7fff001fecad = 0x37;
    *(uint8_t*)0x7fff001fecac = 0xd8;
    *(uint8_t*)0x7fff001fecab = 0x1c;
    *(uint8_t*)0x7fff001fecaa = 0x4d;
    *(uint8_t*)0x7fff001feca9 = 0x8a;
    *(uint64_t*)0x7fff001feca8 = v7582;

    // 0x142310cda: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v7362;

    // 0x142310d62: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7765;

    // 0x142310d91: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7818;

    // 0x142310da6: cmp r10, rax
    *(bytes<0>*)<sym> = t479;

    // 0x142310dad: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = t480;
    *(uint8_t*)0x7fff001fee2d = t480;

    // 0x142310dec: cmp r11, rax
    *(bytes<0>*)<sym> = t481;

    // 0x142310df5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7933;

    // 0x142310e28: mov edx, edi
    *(bytes<0>*)<sym> = t482;

    // 0x142310e3e: cmp r11, rcx
    *(bytes<0>*)<sym> = t483;

    // 0x142310e56: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xa2;
    *(uint8_t*)0x7fff001fecc6 = 0x23;
    *(uint8_t*)0x7fff001fecc5 = 0x2f;
    *(uint8_t*)0x7fff001fecc4 = 0x84;
    *(uint8_t*)0x7fff001fecc3 = 0xc;
    *(uint8_t*)0x7fff001fecc2 = 0x1c;
    *(uint8_t*)0x7fff001fecc1 = 0x8;
    *(uint64_t*)0x7fff001fecc0 = v8046;

    // 0x142310e72: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xa2;
    *(uint8_t*)0x7fff001fece6 = 0x23;
    *(uint8_t*)0x7fff001fece5 = 0x2f;
    *(uint8_t*)0x7fff001fece4 = 0x84;
    *(uint8_t*)0x7fff001fece3 = 0xc;
    *(uint8_t*)0x7fff001fece2 = 0x1c;
    *(uint8_t*)0x7fff001fece1 = 0x8;
    *(uint64_t*)0x7fff001fece0 = v8063;

    // 0x142310e8e: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xa2;
    *(uint8_t*)0x7fff001fecee = 0x23;
    *(uint8_t*)0x7fff001feced = 0x2f;
    *(uint8_t*)0x7fff001fecec = 0x84;
    *(uint8_t*)0x7fff001feceb = 0xc;
    *(uint8_t*)0x7fff001fecea = 0x1c;
    *(uint8_t*)0x7fff001fece9 = 0x8;
    *(uint64_t*)0x7fff001fece8 = v8080;

    // 0x142310eaa: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa2;
    *(uint8_t*)0x7fff001fed8e = 0x23;
    *(uint8_t*)0x7fff001fed8d = 0x2f;
    *(uint8_t*)0x7fff001fed8c = 0x84;
    *(uint8_t*)0x7fff001fed8b = 0xc;
    *(uint8_t*)0x7fff001fed8a = 0x1c;
    *(uint8_t*)0x7fff001fed89 = 0x8;
    *(uint64_t*)0x7fff001fed88 = v8097;

    // 0x142310ecc: movups xmmword ptr [r10 + rcx], xmm1
    *(uint8_t*)0x7fff001febff = 0xff;
    *(uint8_t*)0x7fff001febfe = 0xff;
    *(uint8_t*)0x7fff001febfd = 0xff;
    *(uint8_t*)0x7fff001febfc = 0xff;
    *(uint8_t*)0x7fff001febfb = 0xff;
    *(uint8_t*)0x7fff001febfa = 0xff;
    *(uint8_t*)0x7fff001febf9 = 0xff;
    *(uint8_t*)0x7fff001febf8 = 0xff;
    *(uint128_t*)0x7fff001febf0 = 0xffffffffffffffff2f077bc6b72d18ac;

    // 0x142310ed9: mov qword ptr [r10 + rcx], rax
    *(uint8_t*)0x7fff001febf7 = 0xa2;
    *(uint8_t*)0x7fff001febf6 = 0x23;
    *(uint8_t*)0x7fff001febf5 = 0x2f;
    *(uint8_t*)0x7fff001febf4 = 0x84;
    *(uint8_t*)0x7fff001febf3 = 0xc;
    *(uint8_t*)0x7fff001febf2 = 0x1c;
    *(uint8_t*)0x7fff001febf1 = 0x8;
    *(uint64_t*)0x7fff001febf0 = v8097;

    // 0x142310f24: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t484;
    *(uint8_t*)0x7fff001fed7e = t485;
    *(uint8_t*)0x7fff001fed7d = t486;
    *(uint8_t*)0x7fff001fed7c = t487;
    *(uint8_t*)0x7fff001fed7b = t488;
    *(uint8_t*)0x7fff001fed7a = t489;
    *(uint8_t*)0x7fff001fed79 = t490;
    *(uint64_t*)0x7fff001fed78 = v8213;

    // 0x142310f6b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8301;

    // 0x142310f75: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2d;
    *(uint8_t*)0x7fff001fee06 = 0x2;
    *(uint8_t*)0x7fff001fee05 = 0xf;
    *(uint8_t*)0x7fff001fee04 = 0x2d;
    *(uint8_t*)0x7fff001fee03 = 0x7;
    *(uint8_t*)0x7fff001fee02 = 0xfe;
    *(uint8_t*)0x7fff001fee01 = 0xb9;
    *(uint64_t*)0x7fff001fee00 = v8325;

    // 0x142310fbb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8394;

    // 0x142310fcf: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x61;
    *(uint8_t*)0x7fff001fed96 = 0x7d;
    *(uint8_t*)0x7fff001fed95 = 0x1e;
    *(uint8_t*)0x7fff001fed94 = 0x2e;
    *(uint8_t*)0x7fff001fed93 = 0xb8;
    *(uint8_t*)0x7fff001fed92 = 0x45;
    *(uint8_t*)0x7fff001fed91 = 0xb4;
    *(uint64_t*)0x7fff001fed90 = v8428;

    // 0x142311014: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8510;

    // 0x14231102c: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8534;

    // 0x142311070: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8625;

    // 0x14231107e: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t491;
    *(uint8_t*)0x7fff001fed56 = t492;
    *(uint8_t*)0x7fff001fed55 = t493;
    *(uint8_t*)0x7fff001fed54 = t494;
    *(uint8_t*)0x7fff001fed53 = t495;
    *(uint8_t*)0x7fff001fed52 = t496;
    *(uint8_t*)0x7fff001fed51 = t497;
    *(uint64_t*)0x7fff001fed50 = v8647;

    // 0x1423110ad: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t498;
    *(uint8_t*)0x7fff001fedde = t499;
    *(uint8_t*)0x7fff001feddd = t500;
    *(uint8_t*)0x7fff001feddc = t501;
    *(uint8_t*)0x7fff001feddb = t502;
    *(uint8_t*)0x7fff001fedda = t503;
    *(uint8_t*)0x7fff001fedd9 = t504;
    *(uint64_t*)0x7fff001fedd8 = v8719;

    // 0x1423110ea: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8795;

    // 0x142311106: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t505;
    *(uint8_t*)0x7fff001fedb6 = t506;
    *(uint8_t*)0x7fff001fedb5 = t507;
    *(uint8_t*)0x7fff001fedb4 = t508;
    *(uint8_t*)0x7fff001fedb3 = t509;
    *(uint8_t*)0x7fff001fedb2 = t510;
    *(uint8_t*)0x7fff001fedb1 = t511;
    *(uint64_t*)0x7fff001fedb0 = v8829;

    // 0x142311119: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t512;
    *(uint8_t*)0x7fff001fed5e = t513;
    *(uint8_t*)0x7fff001fed5d = t514;
    *(uint8_t*)0x7fff001fed5c = t515;
    *(uint8_t*)0x7fff001fed5b = t516;
    *(uint8_t*)0x7fff001fed5a = t517;
    *(uint8_t*)0x7fff001fed59 = t518;
    *(uint64_t*)0x7fff001fed58 = v8856;

    // 0x142311125: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xa2;
    *(uint8_t*)0x7fff001fedbe = 0x23;
    *(uint8_t*)0x7fff001fedbd = 0x2f;
    *(uint8_t*)0x7fff001fedbc = 0x84;
    *(uint8_t*)0x7fff001fedbb = 0xc;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0x8;
    *(uint64_t*)0x7fff001fedb8 = v8875;

    // 0x142311138: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v8898;

    // 0x142311196: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9032;

    // 0x14231119d: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8948;

    // 0x1423111f7: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xff9c08c0;

    // 0x142311205: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14231121c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xa2;
    *(uint8_t*)0x7fff001fedee = 0x23;
    *(uint8_t*)0x7fff001feded = 0x2f;
    *(uint8_t*)0x7fff001fedec = 0x84;
    *(uint8_t*)0x7fff001fedeb = 0xc;
    *(uint8_t*)0x7fff001fedea = 0x1c;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v9208;

    // 0x14231123b: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xa5;
    *(uint8_t*)0x7fff001ff00e = 0xee;
    *(uint8_t*)0x7fff001ff00d = 0xb1;
    *(uint8_t*)0x7fff001ff00c = 0xd4;
    *(uint8_t*)0x7fff001ff00b = 0x28;
    *(uint8_t*)0x7fff001ff00a = 0xb6;
    *(uint8_t*)0x7fff001ff009 = 0xfd;
    *(uint64_t*)0x7fff001ff008 = v9227;

    // 0x142311272: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xffdf0819;

    // 0x14231127b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x5f0819;

    // 0x14231128a: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142311298: mov qword ptr [r9], rcx
    *(uint8_t*)0x7fff001fee47 = 0x2d;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0xf;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0xfe;
    *(uint8_t*)0x7fff001fee41 = 0xb9;
    *(uint64_t*)0x7fff001fee40 = v9373;

    // 0x14231129b: mov qword ptr [r9 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t519;
    *(uint8_t*)0x7fff001fee4e = t520;
    *(uint8_t*)0x7fff001fee4d = t521;
    *(uint8_t*)0x7fff001fee4c = t522;
    *(uint8_t*)0x7fff001fee4b = t523;
    *(uint8_t*)0x7fff001fee4a = t524;
    *(uint8_t*)0x7fff001fee49 = t525;
    *(uint64_t*)0x7fff001fee48 = v8558;

    // 0x1423112a6: mov qword ptr [r9 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t526;
    *(uint8_t*)0x7fff001fee76 = t527;
    *(uint8_t*)0x7fff001fee75 = t528;
    *(uint8_t*)0x7fff001fee74 = t529;
    *(uint8_t*)0x7fff001fee73 = t530;
    *(uint8_t*)0x7fff001fee72 = t531;
    *(uint8_t*)0x7fff001fee71 = t532;
    *(uint64_t*)0x7fff001fee70 = v9397;

    // 0x1423112ae: mov qword ptr [r9 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t533;
    *(uint8_t*)0x7fff001fee8e = t534;
    *(uint8_t*)0x7fff001fee8d = t535;
    *(uint8_t*)0x7fff001fee8c = t536;
    *(uint8_t*)0x7fff001fee8b = t537;
    *(uint8_t*)0x7fff001fee8a = t538;
    *(uint8_t*)0x7fff001fee89 = t539;
    *(uint64_t*)0x7fff001fee88 = v9410;

    // 0x1423112b9: mov qword ptr [r9 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t540;
    *(uint8_t*)0x7fff001fee96 = t541;
    *(uint8_t*)0x7fff001fee95 = t542;
    *(uint8_t*)0x7fff001fee94 = t543;
    *(uint8_t*)0x7fff001fee93 = t544;
    *(uint8_t*)0x7fff001fee92 = t545;
    *(uint8_t*)0x7fff001fee91 = t546;
    *(uint64_t*)0x7fff001fee90 = v9423;

    // 0x1423112c1: mov qword ptr [r9 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t547;
    *(uint8_t*)0x7fff001feece = t548;
    *(uint8_t*)0x7fff001feecd = t549;
    *(uint8_t*)0x7fff001feecc = t550;
    *(uint8_t*)0x7fff001feecb = t551;
    *(uint8_t*)0x7fff001feeca = t552;
    *(uint8_t*)0x7fff001feec9 = t553;
    *(uint64_t*)0x7fff001feec8 = v9436;

    // 0x1423112c8: mov qword ptr [r9 + 0xd8], r14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9123;

    // 0x1423112cf: mov qword ptr [r9 + 0xe0], r11
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9131;

    // 0x142311314: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t554;
    *(uint8_t*)0x7fff001fef2e = t555;
    *(uint8_t*)0x7fff001fef2d = t556;
    *(uint8_t*)0x7fff001fef2c = t557;
    *(uint8_t*)0x7fff001fef2b = t558;
    *(uint8_t*)0x7fff001fef2a = t559;
    *(uint8_t*)0x7fff001fef29 = t560;
    *(uint64_t*)0x7fff001fef28 = v9553;

    // 0x14231136e: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xa5;
    *(uint8_t*)0x7fff001fef36 = 0xee;
    *(uint8_t*)0x7fff001fef35 = 0xb1;
    *(uint8_t*)0x7fff001fef34 = 0xd4;
    *(uint8_t*)0x7fff001fef33 = 0x28;
    *(uint8_t*)0x7fff001fef32 = 0xb6;
    *(uint8_t*)0x7fff001fef31 = 0xfd;
    *(uint64_t*)0x7fff001fef30 = v9650;

    // 0x1423113c6: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v9757;

    // 0x142311409: mov qword ptr [r9 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t561;
    *(uint8_t*)0x7fff001fef46 = t562;
    *(uint8_t*)0x7fff001fef45 = t563;
    *(uint8_t*)0x7fff001fef44 = t564;
    *(uint8_t*)0x7fff001fef43 = t565;
    *(uint8_t*)0x7fff001fef42 = t566;
    *(uint8_t*)0x7fff001fef41 = t567;
    *(uint64_t*)0x7fff001fef40 = v9821;

    // 0x1423114e9: mov qword ptr [r9 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint64_t*)0x7fff001fef60 = v9935;

    // 0x14231150b: mov qword ptr [r9 + 0x150], r14
    *(uint8_t*)0x7fff001fef97 = t568;
    *(uint8_t*)0x7fff001fef96 = t569;
    *(uint8_t*)0x7fff001fef95 = t570;
    *(uint8_t*)0x7fff001fef94 = t571;
    *(uint8_t*)0x7fff001fef93 = t572;
    *(uint8_t*)0x7fff001fef92 = t573;
    *(uint8_t*)0x7fff001fef91 = t574;
    *(uint64_t*)0x7fff001fef90 = v9961;

    // 0x142311533: mov qword ptr [r9 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t575;
    *(uint8_t*)0x7fff001fef9e = t576;
    *(uint8_t*)0x7fff001fef9d = t577;
    *(uint8_t*)0x7fff001fef9c = t578;
    *(uint8_t*)0x7fff001fef9b = t579;
    *(uint8_t*)0x7fff001fef9a = t580;
    *(uint8_t*)0x7fff001fef99 = t581;
    *(uint64_t*)0x7fff001fef98 = v9985;

    // 0x14231153a: mov qword ptr [r9 + 0x160], r11
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10150;

    // 0x142311541: mov qword ptr [r9 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10158;

    // 0x142311596: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v10295;

    // 0x14231162f: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xa2;
    *(uint8_t*)0x7fff001fefde = 0x23;
    *(uint8_t*)0x7fff001fefdd = 0x2f;
    *(uint8_t*)0x7fff001fefdc = 0x84;
    *(uint8_t*)0x7fff001fefdb = 0xc;
    *(uint8_t*)0x7fff001fefda = 0x1c;
    *(uint8_t*)0x7fff001fefd9 = 0x8;
    *(uint64_t*)0x7fff001fefd8 = v10453;

    // 0x1423116a4: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x5e;
    *(uint8_t*)0x7fff001fefe6 = 0xdd;
    *(uint8_t*)0x7fff001fefe5 = 0x50;
    *(uint8_t*)0x7fff001fefe4 = 0x7c;
    *(uint8_t*)0x7fff001fefe3 = 0x13;
    *(uint8_t*)0x7fff001fefe2 = 0xe3;
    *(uint8_t*)0x7fff001fefe1 = 0xfa;
    *(uint64_t*)0x7fff001fefe0 = v10573;

    // 0x1423116c4: mov qword ptr [r9 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x88;
    *(uint64_t*)0x7fff001fefe8 = v10606;

    // 0x1403e7871: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x1403e7876;

    // 0x1403e787e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x1403e7882;

    // 0xa5eeb1d428b71083: add byte ptr [rax], al
    *(uint8_t*)0xa5eeb1d428b6fda7 = 0x69;
```
