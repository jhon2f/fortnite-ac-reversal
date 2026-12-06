# Devirtualized pseudocode — chain driver_1403d1fa1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d1fa1` |
| seed | `0x4dace960110bb5ac` |
| insns_emulated | `3407` |
| expected_insns | `845` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2101b73c49d6704` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 807 |
| raw mem_writes | 5999 |
| stmts after lifting | 1890 |
| constant-only writes before fold | 984 |
| constant-only writes after fold  | 984 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 499 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x2101b73c49d537c
   rcx = 0x150
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2101b73c49d6706
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2907 - v2899)
    t3 = (v2917 + v2909)
    t4 = (v2927 + v2899)
    t5 = (v3034 ^ v3032)
    t6 = (v3036 * v3032)
    t7 = (v3047 >> 0x3c)
    t8 = (v3056 >> 0x20)
    t9 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
   t10 = (v3065 ^ v3043)
   t11 = (v3095 * v3032)
   t12 = (v3108 ^ v3106)
   t13 = (v3112 * v3106)
   t14 = (v3123 >> 0x3c)
   t15 = (v3132 >> 0x20)
   t16 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t17 = (v3141 ^ v3119)
   t18 = (v3148 * v3106)
   t19 = (v3155 ^ v3102)
   t20 = (v3170 ^ v3168)
   t21 = (v3183 * v3168)
   t22 = (v3194 >> 0x3c)
   t23 = (v3203 >> 0x20)
   t24 = (v3205 >> (zext<64>(extract<7:0>(v3196)) & 0x3f))
   t25 = (v3219 ^ v3159)
   t26 = (v3212 ^ v3190)
   t27 = (v3239 * v3168)
   t28 = (v3246 ^ v3166)
   t29 = (v3270 ^ v3268)
   t30 = (v3272 * v3268)
   t31 = (v3283 >> 0x3c)
   t32 = (v3292 >> 0x20)
   t33 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t34 = (v3308 ^ v3250)
   t35 = (v3301 ^ v3279)
   t36 = (v3317 * v3268)
   t37 = (v3324 ^ v3166)
   t38 = (v3367 ^ v3360)
   t39 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t40 = (v3400 ^ v3398)
   t41 = (v3402 * v3398)
   t42 = (v3413 >> 0x3c)
   t43 = (v3422 >> 0x20)
   t44 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t45 = (v3440 ^ v3438)
   t46 = (v3442 * v3438)
   t47 = (v3453 >> 0x3c)
   t48 = (v3462 >> 0x20)
   t49 = (v3464 >> (zext<64>(extract<7:0>(v3455)) & 0x3f))
   t50 = (v3431 ^ v3409)
   t51 = (v3478 * v3398)
   t52 = (v3471 ^ v3449)
   t53 = (v3489 * v3438)
   t54 = (v3485 ^ v3496)
   t55 = (v3507 ^ v3500)
   t56 = (v3518 ^ v3516)
   t57 = (v3520 * v3516)
   t58 = (v3531 >> 0x3c)
   t59 = (v3540 >> 0x20)
   t60 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t61 = (v3549 ^ v3527)
   t62 = (v3556 * v3516)
   t63 = (v3563 ^ v3496)
   t64 = (v3585 ^ v3567)
   t65 = (v3587 | v3509)
   t66 = concat(0x968e59256dce33, ((v3612 == 1) ? 0x1 : 0x0))
   t67 = (v3618 ^ v3616)
   t68 = (v3620 * v3616)
   t69 = (v3631 >> 0x3c)
   t70 = (v3640 >> 0x20)
   t71 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t72 = (v3649 ^ v3627)
   t73 = (v3656 * v3616)
   t74 = concat(0x968e59256dce33, (((v3612 == 1) ? 0x1 : 0x0) & 0x1))
   t75 = (v3663 ^ v3496)
   t76 = concat(0x0, ((v3689 == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v3696)
   t78 = zext<?>(v3699)
   t79 = (v3720 ^ v3718)
   t80 = (v3722 * v3718)
   t81 = (v3733 >> 0x3c)
   t82 = (v3742 >> 0x20)
   t83 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t84 = (v3760 ^ v3758)
   t85 = (v3762 * v3758)
   t86 = (v3773 >> 0x3c)
   t87 = (v3782 >> 0x20)
   t88 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t89 = (v3751 ^ v3729)
   t90 = (v3798 * v3718)
   t91 = (v3791 ^ v3769)
   t92 = (v3809 * v3758)
   t93 = (v3816 ^ v3805)
   t94 = (v3827 ^ v3820)
   t95 = (v3849 ^ v3836)
   t96 = (v3851 * v3836)
   t97 = (v3862 >> 0x3c)
   t98 = (v3871 >> 0x20)
   t99 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
  t100 = (v3880 ^ v3858)
  t101 = (v3887 * v3836)
  t102 = (v3894 ^ v3805)
  t103 = (v3916 ^ v3898)
  t104 = (v3918 | v3829)
  t105 = concat(extract<63:8>(v3829), ((v3943 == 1) ? 0x1 : 0x0))
  t106 = (v3949 ^ v3947)
  t107 = (v3951 * v3947)
  t108 = (v3962 >> 0x3c)
  t109 = (v3971 >> 0x20)
  t110 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
  t111 = (v3980 ^ v3958)
  t112 = (v3987 * v3947)
  t113 = concat(extract<63:8>(v3829), (((v3943 == 1) ? 0x1 : 0x0) & 0x1))
  t114 = (v3994 ^ v3805)
  t115 = concat(0x0, ((v4020 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v4027)
  t117 = zext<?>(v4030)
  t118 = (v3310 | v3221)
  t119 = concat(extract<63:8>(v3805), 0x0)
  t120 = (v3376 | v4049)
  t121 = concat(extract<63:8>(v4080), ((v4085 == 0) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v4080), (((v4085 == 0) ? 0x1 : 0x0) & 0x44))
  t123 = (v4116 | v4103)
  t124 = (v4149 | v3700)
  t125 = (v4169 | v4151)
  t126 = zext<?>(v4179)
  t127 = (v4171 | v4180)
  t128 = (v4189 * v4182)
  t129 = (v4195 + v4191)
  t130 = (v4216 * v4182)
  t131 = (v4222 + v4218)
  t132 = (v4588 * v2050)
  t133 = (v4232 * v2049)
  t134 = concat(0x7857f6da5df56e, ((v5853 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (0x1 & ((v5853 == 1) ? 0x1 : 0x0)))
  t136 = zext<?>(v5865)
  t137 = (v5870 ^ v5868)
  t138 = (v5872 * v5868)
  t139 = (v5883 >> 0x3c)
  t140 = (v5892 >> 0x20)
  t141 = (v5896 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
  t142 = zext<?>(v5912)
  t143 = (v5903 ^ v5894)
  t144 = (v5920 * v5868)
  t145 = (v5927 ^ v3166)
  t146 = (v5946 - v5938)
  t147 = (v5956 + v5948)
  t148 = (v5958 * v5913)
  t149 = (v5966 + v5938)
  t150 = (v5984 ^ v5980)
  t151 = (v5986 * v5980)
  t152 = (v5997 >> 0x3c)
  t153 = (v6006 >> 0x20)
  t154 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
  t155 = (v6015 ^ v5993)
  t156 = (v6022 * v5980)
  t157 = (v6029 ^ v3496)
  t158 = (v6051 - v5972)
  t159 = (v6065 - v5972)
  t160 = (v6067 - v6061)
  t161 = (v5982 ^ v6083)
  t162 = (v6085 * v6083)
  t163 = (v6096 >> 0x3c)
  t164 = (v6105 >> 0x20)
  t165 = (v6107 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
  t166 = (v6121 + v6075)
  t167 = (v6114 ^ v6092)
  t168 = (v6131 * v6083)
  t169 = (v6138 ^ v3805)
  t170 = (v6123 * v3700)
  t171 = (v6061 + v6149)
  t172 = (v6153 + v5972)
  t173 = (v6163 - v5972)
  t174 = (v6165 - v6061)
  t175 = (v6173 - v6149)
  t176 = (v6189 - v6155)
  t177 = (v6181 - v6199)
  t178 = (v6211 + v6203)
  t179 = (v6155 + v5268)
  t180 = (v6221 + v6199)
  t181 = (v6213 * v4031)
  t182 = (v6229 + v6241)
  t183 = (v6243 + v6237)
  t184 = (v5931 - v5705)
  t185 = (v6278 + v6270)
  t186 = (v6280 * v5970)
  t187 = (v6333 * v5970)
  t188 = (v5970 | v5826)
  t189 = (v6363 - v6356)
  t190 = (v6365 + v6373)
  t191 = (v6420 * v6345)
  t192 = (v6434 - v6428)
  t193 = (v6442 + v6373)
  t194 = (v6467 - v6402)
  t195 = (v6469 + v6460)
  t196 = (v6450 * v6485)
  t197 = (v6477 - v6428)
  t198 = (v6491 - v6487)
  t199 = (v6507 + v6499)
  t200 = (v6375 - v6517)
  t201 = (v6428 + v6402)
  t202 = (v6525 - v6487)
  t203 = (v6533 + v6487)
  t204 = (v6541 - v6559)
  t205 = (v6549 + v6559)
  t206 = (v6579 + v6571)
  t207 = (v6563 * v6589)
  t208 = (v6581 + v6591)
  t209 = (v6678 * v6485)
  t210 = -(v6686)
  t211 = (v6698 + v5369)
  t212 = (v6706 * v4118)
  t213 = (v6714 + v6690)
  t214 = (v6750 + v6288)
  t215 = (v6754 - v6752)
  t216 = (v6764 + v6756)
  t217 = (v6142 - v6752)
  t218 = (v6766 * v6782)
  t219 = (v6774 - v6784)
  t220 = (v6796 + v6788)
  t221 = (v6806 + v6288)
  t222 = (v6814 + v6784)
  t223 = (v6830 + v6822)
  t224 = (v6798 * v6589)
  t225 = (v6832 + v6840)
  t226 = (v6323 - v6341)
  t227 = (v6871 + v6863)
  t228 = (v6863 - v6881)
  t229 = (v6893 + v6885)
  t230 = (v6895 * v6782)
  t231 = (v6885 - v6903)
  t232 = (v6915 + v6907)
  t233 = (v6907 - v6925)
  t234 = (v6937 + v6929)
  t235 = (v6939 + 0x144eb)
  t236 = (v6947 * v6589)
  t237 = (v6967 + v6341)
  t238 = (v6975 + v6881)
  t239 = (v6983 + v6903)
  t240 = (v6991 + v6925)
  t241 = (v6999 + v6955)
  t242 = (v7015 + v7007)
  t243 = (v7017 + v6251)
  t244 = extract<63:56>(v2048)
  t245 = extract<55:48>(v2048)
  t246 = extract<47:40>(v2048)
  t247 = extract<39:32>(v2048)
  t248 = extract<31:24>(v2048)
  t249 = extract<23:16>(v2048)
  t250 = extract<15:8>(v2048)
  t251 = extract<63:56>(v2050)
  t252 = extract<55:48>(v2050)
  t253 = extract<47:40>(v2050)
  t254 = extract<39:32>(v2050)
  t255 = extract<31:24>(v2050)
  t256 = extract<23:16>(v2050)
  t257 = extract<15:8>(v2050)
  t258 = extract<63:56>(v2054)
  t259 = extract<55:48>(v2054)
  t260 = extract<47:40>(v2054)
  t261 = extract<39:32>(v2054)
  t262 = extract<31:24>(v2054)
  t263 = extract<23:16>(v2054)
  t264 = extract<15:8>(v2054)
  t265 = extract<63:56>(v2058)
  t266 = extract<55:48>(v2058)
  t267 = extract<47:40>(v2058)
  t268 = extract<39:32>(v2058)
  t269 = extract<31:24>(v2058)
  t270 = extract<23:16>(v2058)
  t271 = extract<15:8>(v2058)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2051)
  t280 = extract<55:48>(v2051)
  t281 = extract<47:40>(v2051)
  t282 = extract<39:32>(v2051)
  t283 = extract<31:24>(v2051)
  t284 = extract<23:16>(v2051)
  t285 = extract<15:8>(v2051)
  t286 = extract<63:56>(v2053)
  t287 = extract<55:48>(v2053)
  t288 = extract<47:40>(v2053)
  t289 = extract<39:32>(v2053)
  t290 = extract<31:24>(v2053)
  t291 = extract<23:16>(v2053)
  t292 = extract<15:8>(v2053)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2057)
  t301 = extract<55:48>(v2057)
  t302 = extract<47:40>(v2057)
  t303 = extract<39:32>(v2057)
  t304 = extract<31:24>(v2057)
  t305 = extract<23:16>(v2057)
  t306 = extract<15:8>(v2057)
  t307 = extract<63:56>(v2403)
  t308 = extract<55:48>(v2403)
  t309 = extract<47:40>(v2403)
  t310 = extract<39:32>(v2403)
  t311 = extract<31:24>(v2403)
  t312 = extract<23:16>(v2403)
  t313 = extract<15:8>(v2403)
  t314 = extract<63:56>(v2059)
  t315 = extract<55:48>(v2059)
  t316 = extract<47:40>(v2059)
  t317 = extract<39:32>(v2059)
  t318 = extract<31:24>(v2059)
  t319 = extract<23:16>(v2059)
  t320 = extract<15:8>(v2059)
  t321 = extract<63:56>(v2049)
  t322 = extract<55:48>(v2049)
  t323 = extract<47:40>(v2049)
  t324 = extract<39:32>(v2049)
  t325 = extract<31:24>(v2049)
  t326 = extract<23:16>(v2049)
  t327 = extract<15:8>(v2049)
  t328 = extract<63:56>(v2792)
  t329 = extract<55:48>(v2792)
  t330 = extract<47:40>(v2792)
  t331 = extract<39:32>(v2792)
  t332 = extract<31:24>(v2792)
  t333 = extract<23:16>(v2792)
  t334 = extract<15:8>(v2792)
  t335 = extract<63:56>(v2931)
  t336 = extract<55:48>(v2931)
  t337 = extract<47:40>(v2931)
  t338 = extract<39:32>(v2931)
  t339 = extract<31:24>(v2931)
  t340 = extract<23:16>(v2931)
  t341 = extract<15:8>(v2931)
  t342 = extract<63:56>(v3110)
  t343 = extract<55:48>(v3110)
  t344 = extract<47:40>(v3110)
  t345 = extract<39:32>(v3110)
  t346 = extract<31:24>(v3110)
  t347 = extract<23:16>(v3110)
  t348 = extract<15:8>(v3110)
  t349 = extract<63:56>(v3221)
  t350 = extract<55:48>(v3221)
  t351 = extract<47:40>(v3221)
  t352 = extract<39:32>(v3221)
  t353 = extract<31:24>(v3221)
  t354 = extract<23:16>(v3221)
  t355 = extract<15:8>(v3221)
  t356 = extract<63:56>(v3166)
  t357 = extract<55:48>(v3166)
  t358 = extract<47:40>(v3166)
  t359 = extract<39:32>(v3166)
  t360 = extract<31:24>(v3166)
  t361 = extract<23:16>(v3166)
  t362 = extract<15:8>(v3166)
  t363 = extract<63:56>(v3496)
  t364 = extract<55:48>(v3496)
  t365 = extract<47:40>(v3496)
  t366 = extract<39:32>(v3496)
  t367 = extract<31:24>(v3496)
  t368 = extract<23:16>(v3496)
  t369 = extract<15:8>(v3496)
  t370 = (v3674 - v3681)
  t371 = (((v3612 == 1) ? 0x1 : 0x0) & 0x1)
  t372 = zext<?>(v3695)
  t373 = (extract<31:0>(v3693) & v3696)
  t374 = extract<63:56>(v3700)
  t375 = extract<55:48>(v3700)
  t376 = extract<47:40>(v3700)
  t377 = extract<39:32>(v3700)
  t378 = extract<31:24>(v3699)
  t379 = extract<23:16>(v3699)
  t380 = extract<15:8>(v3699)
  t381 = extract<63:56>(v3396)
  t382 = extract<55:48>(v3396)
  t383 = extract<47:40>(v3396)
  t384 = extract<39:32>(v3396)
  t385 = extract<31:24>(v3396)
  t386 = extract<23:16>(v3396)
  t387 = extract<15:8>(v3396)
  t388 = extract<63:56>(v3805)
  t389 = extract<55:48>(v3805)
  t390 = extract<47:40>(v3805)
  t391 = extract<39:32>(v3805)
  t392 = extract<31:24>(v3805)
  t393 = extract<23:16>(v3805)
  t394 = extract<15:8>(v3805)
  t395 = (v4005 - v4012)
  t396 = (((v3943 == 1) ? 0x1 : 0x0) & 0x1)
  t397 = zext<?>(v4026)
  t398 = (extract<31:0>(v4024) & v4027)
  t399 = extract<63:56>(v4031)
  t400 = extract<55:48>(v4031)
  t401 = extract<47:40>(v4031)
  t402 = extract<39:32>(v4031)
  t403 = extract<31:24>(v4030)
  t404 = extract<23:16>(v4030)
  t405 = extract<15:8>(v4030)
  t406 = extract<63:56>(v4049)
  t407 = extract<55:48>(v4049)
  t408 = extract<47:40>(v4049)
  t409 = extract<39:32>(v4049)
  t410 = extract<31:24>(v4049)
  t411 = extract<23:16>(v4049)
  t412 = extract<15:8>(v4049)
  t413 = extract<63:56>(v4118)
  t414 = extract<55:48>(v4118)
  t415 = extract<47:40>(v4118)
  t416 = extract<39:32>(v4118)
  t417 = extract<31:24>(v4118)
  t418 = extract<23:16>(v4118)
  t419 = extract<15:8>(v4118)
  t420 = extract<63:56>(v4151)
  t421 = extract<55:48>(v4151)
  t422 = extract<47:40>(v4151)
  t423 = extract<39:32>(v4151)
  t424 = extract<31:24>(v4151)
  t425 = extract<23:16>(v4151)
  t426 = extract<15:8>(v4151)
  t427 = (((v4085 == 0) ? 0x1 : 0x0) & 0x44)
  t428 = zext<?>(v4178)
  t429 = extract<63:56>(v4197)
  t430 = extract<55:48>(v4197)
  t431 = extract<47:40>(v4197)
  t432 = extract<39:32>(v4197)
  t433 = extract<31:24>(v4197)
  t434 = extract<23:16>(v4197)
  t435 = extract<15:8>(v4197)
  t436 = extract<63:56>(v4590)
  t437 = extract<55:48>(v4590)
  t438 = extract<47:40>(v4590)
  t439 = extract<39:32>(v4590)
  t440 = extract<31:24>(v4590)
  t441 = extract<23:16>(v4590)
  t442 = extract<15:8>(v4590)
  t443 = extract<63:56>(v4605)
  t444 = extract<55:48>(v4605)
  t445 = extract<47:40>(v4605)
  t446 = extract<39:32>(v4605)
  t447 = extract<31:24>(v4605)
  t448 = extract<23:16>(v4605)
  t449 = extract<15:8>(v4605)
  t450 = extract<63:56>(v5281)
  t451 = extract<55:48>(v5281)
  t452 = extract<47:40>(v5281)
  t453 = extract<39:32>(v5281)
  t454 = extract<31:24>(v5281)
  t455 = extract<23:16>(v5281)
  t456 = extract<15:8>(v5281)
  t457 = (0x1 & ((v5853 == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v5864)
  t459 = (extract<31:0>(v5910) & v5865)
  t460 = extract<63:56>(v6033)
  t461 = extract<55:48>(v6033)
  t462 = extract<47:40>(v6033)
  t463 = extract<39:32>(v6033)
  t464 = extract<31:24>(v6033)
  t465 = extract<23:16>(v6033)
  t466 = extract<15:8>(v6033)
  t467 = extract<63:56>(v6251)
  t468 = extract<55:48>(v6251)
  t469 = extract<47:40>(v6251)
  t470 = extract<39:32>(v6251)
  t471 = extract<31:24>(v6251)
  t472 = extract<23:16>(v6251)
  t473 = extract<15:8>(v6251)
  t474 = extract<63:56>(v6605)
  t475 = extract<55:48>(v6605)
  t476 = extract<47:40>(v6605)
  t477 = extract<39:32>(v6605)
  t478 = extract<31:24>(v6605)
  t479 = extract<23:16>(v6605)
  t480 = extract<15:8>(v6605)
  t481 = extract<63:56>(v6595)
  t482 = extract<55:48>(v6595)
  t483 = extract<47:40>(v6595)
  t484 = extract<39:32>(v6595)
  t485 = extract<31:24>(v6595)
  t486 = extract<23:16>(v6595)
  t487 = extract<15:8>(v6595)
  t488 = extract<63:56>(v6629)
  t489 = extract<55:48>(v6629)
  t490 = extract<47:40>(v6629)
  t491 = extract<39:32>(v6629)
  t492 = extract<31:24>(v6629)
  t493 = extract<23:16>(v6629)
  t494 = extract<15:8>(v6629)
  t495 = extract<63:56>(v6718)
  t496 = extract<55:48>(v6718)
  t497 = extract<47:40>(v6718)
  t498 = extract<39:32>(v6718)
  t499 = extract<31:24>(v6718)
  t500 = extract<23:16>(v6718)
  t501 = extract<15:8>(v6718)
  t502 = extract<63:56>(v6737)
  t503 = extract<55:48>(v6737)
  t504 = extract<47:40>(v6737)
  t505 = extract<39:32>(v6737)
  t506 = extract<31:24>(v6737)
  t507 = extract<23:16>(v6737)
  t508 = extract<15:8>(v6737)
  t509 = extract<63:56>(v6844)
  t510 = extract<55:48>(v6844)
  t511 = extract<47:40>(v6844)
  t512 = extract<39:32>(v6844)
  t513 = extract<31:24>(v6844)
  t514 = extract<23:16>(v6844)
  t515 = extract<15:8>(v6844)
  t516 = extract<7:0>(v7091)
  t517 = (0x2 * extract<7:0>(v7091))
  t518 = (0x3 * extract<7:0>(v7091))
  t519 = (0x4 * extract<7:0>(v7091))
  t520 = (0x5 * extract<7:0>(v7091))
  t521 = (0x6 * extract<7:0>(v7091))
  t522 = (0x7 * extract<7:0>(v7091))
  t523 = (0x8 * extract<7:0>(v7091))
  t524 = (0x9 * extract<7:0>(v7091))
  t525 = (0xa * extract<7:0>(v7091))
  t526 = (0xb * extract<7:0>(v7091))
  t527 = (0xc * extract<7:0>(v7091))
  t528 = (0xd * extract<7:0>(v7091))
  t529 = (0xe * extract<7:0>(v7091))
  t530 = (0xf * extract<7:0>(v7091))
  t531 = (0x10 * extract<7:0>(v7091))
  t532 = (0x11 * extract<7:0>(v7091))
  t533 = (0x12 * extract<7:0>(v7091))
  t534 = (0x13 * extract<7:0>(v7091))
  t535 = (0x14 * extract<7:0>(v7091))
  t536 = (0x15 * extract<7:0>(v7091))
  t537 = (0x16 * extract<7:0>(v7091))
  t538 = (0x17 * extract<7:0>(v7091))
  t539 = (0x18 * extract<7:0>(v7091))
  t540 = (0x19 * extract<7:0>(v7091))
  t541 = (0x1a * extract<7:0>(v7091))
  t542 = (0x1b * extract<7:0>(v7091))
  t543 = (0x1c * extract<7:0>(v7091))
  t544 = (0x1d * extract<7:0>(v7091))
  t545 = (0x1e * extract<7:0>(v7091))
  t546 = (0x1f * extract<7:0>(v7091))
  t547 = (0x20 * extract<7:0>(v7091))
  t548 = (0x21 * extract<7:0>(v7091))
  t549 = (0x22 * extract<7:0>(v7091))
  t550 = (0x23 * extract<7:0>(v7091))
  t551 = (0x24 * extract<7:0>(v7091))
  t552 = (0x25 * extract<7:0>(v7091))
  t553 = (0x26 * extract<7:0>(v7091))
  t554 = (0x27 * extract<7:0>(v7091))
  t555 = (0x28 * extract<7:0>(v7091))
  t556 = (0x29 * extract<7:0>(v7091))
  t557 = (0x2a * extract<7:0>(v7091))
  t558 = (0x2b * extract<7:0>(v7091))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e3c570: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141521896: mov rbp, rsp
    rbp = v2770;

    // 0x1415218a0: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1415218af: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1415218f3: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x141521911: add rax, rdx
    rax = t1;

    // 0x14152191b: sub rdx, rax
    rdx = t2;

    // 0x141521928: add rsi, rdx
    rsi = t3;

    // 0x14152192b: imul rsi, rcx
    rsi = v2919;

    // 0x14152192f: add rsi, rax
    rsi = t4;

    // 0x141521966: mov r11, rcx
    r11 = v2990;

    // 0x141521994: mov r8, r9
    r8 = v2876;

    // 0x141521997: xor r8, rdi
    r8 = t5;

    // 0x14152199a: imul r8, rdi
    r8 = t6;

    // 0x14152199e: mov rcx, r8
    rcx = v3043;

    // 0x1415219a1: shr rcx, 0x3c
    rcx = t7;

    // 0x1415219a5: mov r10, r8
    r10 = v3043;

    // 0x1415219a8: shr r10, 0x20
    r10 = t8;

    // 0x1415219ac: shr r10, cl
    r10 = t9;

    // 0x1415219af: imul rax, r11
    rax = v3024;

    // 0x1415219ba: xor r10, r8
    r10 = t10;

    // 0x1415219bd: imul r10, rdi
    r10 = t11;

    // 0x1415219cb: mov rdi, r9
    rdi = v2876;

    // 0x1415219ce: mov rbx, r9
    rbx = v2876;

    // 0x1415219d1: xor rdi, rsi
    rdi = t12;

    // 0x1415219d4: imul rdi, rsi
    rdi = t13;

    // 0x1415219d8: mov rcx, rdi
    rcx = v3119;

    // 0x1415219db: shr rcx, 0x3c
    rcx = t14;

    // 0x1415219df: mov r8, rdi
    r8 = v3119;

    // 0x1415219e2: shr r8, 0x20
    r8 = t15;

    // 0x1415219e6: shr r8, cl
    r8 = t16;

    // 0x1415219e9: xor r8, rdi
    r8 = t17;

    // 0x1415219ec: imul r8, rsi
    r8 = t18;

    // 0x1415219f0: xor r8, r10
    r8 = t19;

    // 0x1415219f3: mov r11, r10
    r11 = v3102;

    // 0x141521a00: mov r10, rbx
    r10 = v3110;

    // 0x141521a07: xor r10, r9
    r10 = t20;

    // 0x141521a0a: imul r10, r9
    r10 = t21;

    // 0x141521a0e: mov rcx, r10
    rcx = v3190;

    // 0x141521a11: shr rcx, 0x3c
    rcx = t22;

    // 0x141521a15: mov rsi, r10
    rsi = v3190;

    // 0x141521a18: shr rsi, 0x20
    rsi = t23;

    // 0x141521a1c: shr rsi, cl
    rsi = t24;

    // 0x141521a29: xor rcx, r8
    rcx = t25;

    // 0x141521a30: xor rsi, r10
    rsi = t26;

    // 0x141521a33: imul rsi, r9
    rsi = t27;

    // 0x141521a37: xor rsi, r11
    rsi = t28;

    // 0x141521a4b: mov r9, rbx
    r9 = v3110;

    // 0x141521a4e: xor r9, r8
    r9 = t29;

    // 0x141521a51: imul r9, r8
    r9 = t30;

    // 0x141521a55: mov rcx, r9
    rcx = v3279;

    // 0x141521a58: shr rcx, 0x3c
    rcx = t31;

    // 0x141521a5c: mov r10, r9
    r10 = v3279;

    // 0x141521a5f: shr r10, 0x20
    r10 = t32;

    // 0x141521a63: shr r10, cl
    r10 = t33;

    // 0x141521a70: xor rdx, rsi
    rdx = t34;

    // 0x141521a73: xor r10, r9
    r10 = t35;

    // 0x141521a76: imul r10, r8
    r10 = t36;

    // 0x141521a7e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141521a8d: xor r10, r11
    r10 = t37;

    // 0x141521a9c: xor rdi, r10
    rdi = t38;

    // 0x141521a9f: sete al
    rax = t39;

    // 0x141521aa9: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x141521ab8: mov r11, r12
    r11 = v3396;

    // 0x141521abb: xor r11, r10
    r11 = t40;

    // 0x141521abe: imul r11, r10
    r11 = t41;

    // 0x141521ac2: mov rcx, r11
    rcx = v3409;

    // 0x141521ac5: shr rcx, 0x3c
    rcx = t42;

    // 0x141521ac9: mov r9, r11
    r9 = v3409;

    // 0x141521acc: shr r9, 0x20
    r9 = t43;

    // 0x141521ad0: shr r9, cl
    r9 = t44;

    // 0x141521add: mov r14, r12
    r14 = v3396;

    // 0x141521ae0: xor r14, rbx
    r14 = t45;

    // 0x141521ae3: imul r14, rbx
    r14 = t46;

    // 0x141521ae7: mov rcx, r14
    rcx = v3449;

    // 0x141521aea: shr rcx, 0x3c
    rcx = t47;

    // 0x141521aee: mov rsi, r14
    rsi = v3449;

    // 0x141521af1: shr rsi, 0x20
    rsi = t48;

    // 0x141521af5: shr rsi, cl
    rsi = t49;

    // 0x141521af8: xor r9, r11
    r9 = t50;

    // 0x141521afb: imul r9, r10
    r9 = t51;

    // 0x141521aff: xor rsi, r14
    rsi = t52;

    // 0x141521b02: imul rsi, rbx
    rsi = t53;

    // 0x141521b06: xor r9, rsi
    r9 = t54;

    // 0x141521b13: xor r10, r9
    r10 = t55;

    // 0x141521b20: mov r11, r12
    r11 = v3396;

    // 0x141521b23: xor r11, r9
    r11 = t56;

    // 0x141521b26: imul r11, r9
    r11 = t57;

    // 0x141521b2a: mov rcx, r11
    rcx = v3527;

    // 0x141521b2d: shr rcx, 0x3c
    rcx = t58;

    // 0x141521b31: mov rbx, r11
    rbx = v3527;

    // 0x141521b34: shr rbx, 0x20
    rbx = t59;

    // 0x141521b38: shr rbx, cl
    rbx = t60;

    // 0x141521b3b: xor rbx, r11
    rbx = t61;

    // 0x141521b3e: imul rbx, r9
    rbx = t62;

    // 0x141521b42: xor rbx, rsi
    rbx = t63;

    // 0x141521b56: xor rcx, rbx
    rcx = t64;

    // 0x141521b59: mov rax, qword ptr [rbp - 8]
    rax = v2863;

    // 0x141521b60: mov rbx, r13
    rbx = v2805;

    // 0x141521b66: or rcx, r10
    rcx = t65;

    // 0x141521b69: sete r9b
    r9 = t66;

    // 0x141521b77: mov r11, r12
    r11 = v3396;

    // 0x141521b7a: xor r11, r10
    r11 = t67;

    // 0x141521b7d: imul r11, r10
    r11 = t68;

    // 0x141521b81: mov rcx, r11
    rcx = v3627;

    // 0x141521b84: shr rcx, 0x3c
    rcx = t69;

    // 0x141521b88: mov r14, r11
    r14 = v3627;

    // 0x141521b8b: shr r14, 0x20
    r14 = t70;

    // 0x141521b8f: shr r14, cl
    r14 = t71;

    // 0x141521b92: xor r14, r11
    r14 = t72;

    // 0x141521b95: imul r14, r10
    r14 = t73;

    // 0x141521b99: and r9b, al
    r9 = t74;

    // 0x141521b9c: xor r14, rsi
    r14 = t75;

    // 0x141521bb2: sete r13b
    r13 = t76;

    // 0x141521bb6: movzx ecx, r9b
    rcx = t77;

    // 0x141521bba: and r13d, ecx
    r13 = t78;

    // 0x141521bcb: mov r10, r12
    r10 = v3396;

    // 0x141521bce: xor r10, r9
    r10 = t79;

    // 0x141521bd1: imul r10, r9
    r10 = t80;

    // 0x141521bd5: mov rcx, r10
    rcx = v3729;

    // 0x141521bd8: shr rcx, 0x3c
    rcx = t81;

    // 0x141521bdc: mov rax, r10
    rax = v3729;

    // 0x141521bdf: shr rax, 0x20
    rax = t82;

    // 0x141521be3: shr rax, cl
    rax = t83;

    // 0x141521bf0: mov r14, r12
    r14 = v3396;

    // 0x141521bf3: xor r14, r11
    r14 = t84;

    // 0x141521bf6: imul r14, r11
    r14 = t85;

    // 0x141521bfa: mov rcx, r14
    rcx = v3769;

    // 0x141521bfd: shr rcx, 0x3c
    rcx = t86;

    // 0x141521c01: mov r15, r14
    r15 = v3769;

    // 0x141521c04: shr r15, 0x20
    r15 = t87;

    // 0x141521c08: shr r15, cl
    r15 = t88;

    // 0x141521c0b: xor rax, r10
    rax = t89;

    // 0x141521c0e: imul rax, r9
    rax = t90;

    // 0x141521c12: xor r15, r14
    r15 = t91;

    // 0x141521c15: imul r15, r11
    r15 = t92;

    // 0x141521c19: xor r15, rax
    r15 = t93;

    // 0x141521c26: xor r10, r15
    r10 = t94;

    // 0x141521c3a: mov r11, r12
    r11 = v3396;

    // 0x141521c3d: xor r11, r9
    r11 = t95;

    // 0x141521c40: imul r11, r9
    r11 = t96;

    // 0x141521c44: mov rcx, r11
    rcx = v3858;

    // 0x141521c47: shr rcx, 0x3c
    rcx = t97;

    // 0x141521c4b: mov r14, r11
    r14 = v3858;

    // 0x141521c4e: shr r14, 0x20
    r14 = t98;

    // 0x141521c52: shr r14, cl
    r14 = t99;

    // 0x141521c55: xor r14, r11
    r14 = t100;

    // 0x141521c58: imul r14, r9
    r14 = t101;

    // 0x141521c5c: xor r14, rax
    r14 = t102;

    // 0x141521c70: xor rcx, r14
    rcx = t103;

    // 0x141521c73: mov rsi, rbx
    rsi = v3598;

    // 0x141521c79: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2833;

    // 0x141521c80: or rcx, r10
    rcx = t104;

    // 0x141521c83: sete r10b
    r10 = t105;

    // 0x141521c91: mov r14, r12
    r14 = v3396;

    // 0x141521c94: xor r14, r11
    r14 = t106;

    // 0x141521c97: imul r14, r11
    r14 = t107;

    // 0x141521c9b: mov rcx, r14
    rcx = v3958;

    // 0x141521c9e: shr rcx, 0x3c
    rcx = t108;

    // 0x141521ca2: mov r15, r14
    r15 = v3958;

    // 0x141521ca5: shr r15, 0x20
    r15 = t109;

    // 0x141521ca9: shr r15, cl
    r15 = t110;

    // 0x141521cac: xor r15, r14
    r15 = t111;

    // 0x141521caf: imul r15, r11
    r15 = t112;

    // 0x141521cb3: and r10b, bl
    r10 = t113;

    // 0x141521cb6: xor r15, rax
    r15 = t114;

    // 0x141521ccc: sete r11b
    r11 = t115;

    // 0x141521cd0: movzx ecx, r10b
    rcx = t116;

    // 0x141521cd4: and r11d, ecx
    r11 = t117;

    // 0x141521cdb: or rdx, qword ptr [rbp - 0x38]
    rdx = t118;

    // 0x141521cea: mov al, byte ptr [rbp - 0x20]
    rax = t119;

    // 0x141521cef: or rdi, rdx
    rdi = t120;

    // 0x141521cf2: setne dil
    rdi = t121;

    // 0x141521cf6: or dil, al
    rdi = t121;

    // 0x141521cf9: and dil, cl
    rdi = t122;

    // 0x141521d04: mov rdx, r11
    rdx = v4031;

    // 0x141521d07: or rdx, rcx
    rdx = t123;

    // 0x141521d19: mov r8, rcx
    r8 = v4136;

    // 0x141521d1c: or r8, r13
    r8 = t124;

    // 0x141521d26: mov rcx, rdx
    rcx = v4118;

    // 0x141521d29: or rcx, r8
    rcx = t125;

    // 0x141521d2c: movzx edx, dil
    rdx = t126;

    // 0x141521d30: or rcx, rdx
    rcx = t127;

    // 0x141521d3d: imul rdx, rcx
    rdx = t128;

    // 0x141521d4b: add rax, rdx
    rax = t129;

    // 0x141521d5c: imul rdx, rcx
    rdx = t130;

    // 0x141521d6a: add rcx, rdx
    rcx = t131;

    // 0x141521d6d: mov r14, rcx
    r14 = v4224;

    // 0x141521d7d: mov rax, qword ptr [rbp - 0x10]
    rax = v3076;

    // 0x141521d84: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141521da2: mov rdx, rsi
    rdx = v3925;

    // 0x141521da8: imul r13, qword ptr [rbp - 8]
    r13 = v4257;

    // 0x141521dc1: imul rax, rbx
    rax = v4298;

    // 0x141521df6: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4365;

    // 0x141521dfb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141521e14: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141521e21: mov r10, r15
    r10 = v4417;

    // 0x141521e27: mov r11, r15
    r11 = v4417;

    // 0x141521e38: mov rcx, rdi
    rcx = v4446;

    // 0x141521e46: add rcx, rdx
    rcx = v4459;

    // 0x141521e50: mov r8, r9
    r8 = v4471;

    // 0x141521e57: add r8, rcx
    r8 = v4463;

    // 0x141521e6f: add rax, r8
    rax = v4509;

    // 0x141521e72: mov rsi, rax
    rsi = v4511;

    // 0x141521e75: sub rax, rbx
    rax = v4511;

    // 0x141521e94: mov r10, r15
    r10 = v4417;

    // 0x141521ea5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4197;

    // 0x141521ea9: imul r9, qword ptr [r12 + 0x30]
    r9 = t132;

    // 0x141521eb3: imul r14, qword ptr [r12 + 0x170]
    r14 = t133;

    // 0x141521ec6: mov r9, rcx
    r9 = v4463;

    // 0x141521ed6: mov rdi, r8
    rdi = v4484;

    // 0x141521eec: mov r11, r8
    r11 = v4641;

    // 0x141521f48: mov rdi, r15
    rdi = v4417;

    // 0x141521f59: mov rax, rdi
    rax = v4827;

    // 0x141521f5f: mov r8, rax
    r8 = v4838;

    // 0x141521f66: imul r12, qword ptr [rbp - 8]
    r12 = v4845;

    // 0x141521f8f: mov rax, rcx
    rax = v4874;

    // 0x141521f95: mov r15, rax
    r15 = v4902;

    // 0x141521f98: mov rsi, rdx
    rsi = v4903;

    // 0x141521f9d: add r15, r8
    r15 = v4843;

    // 0x141521fce: mov rdx, r15
    rdx = v4919;

    // 0x141521fd5: mov rcx, r15
    rcx = v4919;

    // 0x14152201c: mov rax, r15
    rax = v4919;

    // 0x141522066: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14152206a: mov r11, qword ptr [rdx]
    r11 = v2710;

    // 0x141522071: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x141522083: mov r8, qword ptr [rbp - 0x40]
    r8 = v2931;

    // 0x14152209b: mov rax, qword ptr [rbp - 8]
    rax = v5108;

    // 0x1415220c0: imul r14, qword ptr [rbp - 0x28]
    r14 = v5395;

    // 0x1415220f1: mov r9, qword ptr [rbp - 0x30]
    r9 = v4417;

    // 0x1415220f5: mov rsi, r9
    rsi = v5448;

    // 0x1415220f8: xor rsi, rdx
    rsi = v5446;

    // 0x1415220ff: mov rcx, rsi
    rcx = v5459;

    // 0x141522106: mov rax, rsi
    rax = v5459;

    // 0x14152211d: mov r8, r9
    r8 = v5448;

    // 0x141522120: xor r8, rdi
    r8 = v5495;

    // 0x141522127: mov rcx, r8
    rcx = v5506;

    // 0x14152212e: mov rsi, r8
    rsi = v5506;

    // 0x141522143: mov r10, rsi
    r10 = v5546;

    // 0x141522150: mov rsi, r9
    rsi = v5448;

    // 0x141522153: mov rdi, r9
    rdi = v5448;

    // 0x141522156: xor rdi, rdx
    rdi = v5552;

    // 0x14152215d: mov rcx, rdi
    rcx = v5565;

    // 0x141522164: mov r9, rdi
    r9 = v5565;

    // 0x14152218f: mov rdi, rsi
    rdi = v5554;

    // 0x141522192: xor rdi, rdx
    rdi = v5621;

    // 0x141522199: mov rcx, rdi
    rcx = v5632;

    // 0x1415221a0: mov r9, rdi
    r9 = v5632;

    // 0x1415221d1: mov r12, r10
    r12 = v5688;

    // 0x1415221eb: mov r9, rsi
    r9 = v5554;

    // 0x1415221ee: xor r9, r8
    r9 = v5734;

    // 0x1415221f5: mov rcx, r9
    rcx = v5745;

    // 0x1415221fc: mov r10, r9
    r10 = v5745;

    // 0x14152222b: mov r13, qword ptr [rbp - 0x60]
    r13 = v4274;

    // 0x14152222f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2990;

    // 0x141522240: sub rdi, rdx
    rdi = v5833;

    // 0x141522243: imul rdi, r13
    rdi = v5835;

    // 0x14152224f: sete al
    rax = t134;

    // 0x141522252: and cl, al
    rcx = t135;

    // 0x141522254: movzx ebx, cl
    rbx = t136;

    // 0x141522261: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3110;

    // 0x141522265: xor rsi, r9
    rsi = t137;

    // 0x141522268: imul rsi, r9
    rsi = t138;

    // 0x14152226c: mov rcx, rsi
    rcx = v5879;

    // 0x14152226f: shr rcx, 0x3c
    rcx = t139;

    // 0x141522273: mov rax, rsi
    rax = v5879;

    // 0x141522276: mov r8, rsi
    r8 = v5879;

    // 0x141522279: shr rax, 0x20
    rax = t140;

    // 0x14152227d: shr rax, cl
    rax = t141;

    // 0x141522280: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3383;

    // 0x141522287: and esi, ebx
    rsi = t142;

    // 0x141522289: xor rax, r8
    rax = t143;

    // 0x14152228c: imul rax, r9
    rax = t144;

    // 0x141522290: xor rax, qword ptr [rbp - 0xc0]
    rax = t145;

    // 0x141522297: add rdi, rdx
    rdi = v5843;

    // 0x14152229a: mov rcx, rax
    rcx = v5931;

    // 0x14152229d: sub rcx, rdi
    rcx = t146;

    // 0x1415222aa: add rdx, rcx
    rdx = t147;

    // 0x1415222ad: imul rdx, rsi
    rdx = t148;

    // 0x1415222b1: mov rbx, rsi
    rbx = v5913;

    // 0x1415222b4: add rdx, rdi
    rdx = t149;

    // 0x1415222c1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3396;

    // 0x1415222c8: mov r9, rsi
    r9 = v5982;

    // 0x1415222cb: xor r9, rdi
    r9 = t150;

    // 0x1415222ce: imul r9, rdi
    r9 = t151;

    // 0x1415222d2: mov rcx, r9
    rcx = v5993;

    // 0x1415222d5: shr rcx, 0x3c
    rcx = t152;

    // 0x1415222d9: mov r8, r9
    r8 = v5993;

    // 0x1415222dc: shr r8, 0x20
    r8 = t153;

    // 0x1415222e0: shr r8, cl
    r8 = t154;

    // 0x1415222e3: xor r8, r9
    r8 = t155;

    // 0x1415222e6: imul r8, rdi
    r8 = t156;

    // 0x1415222ea: xor r8, qword ptr [rbp - 0xa8]
    r8 = t157;

    // 0x1415222ff: sub r9, rdx
    r9 = t158;

    // 0x141522302: imul r9, qword ptr [rbp - 0x38]
    r9 = v6053;

    // 0x141522307: mov rdi, r8
    rdi = v6033;

    // 0x14152230a: sub rdi, rdx
    rdi = t159;

    // 0x14152230d: sub rdi, r9
    rdi = t160;

    // 0x14152231a: xor rsi, r10
    rsi = t161;

    // 0x14152231d: imul rsi, r10
    rsi = t162;

    // 0x141522321: mov rcx, rsi
    rcx = v6092;

    // 0x141522324: shr rcx, 0x3c
    rcx = t163;

    // 0x141522328: mov r14, rsi
    r14 = v6092;

    // 0x14152232b: shr r14, 0x20
    r14 = t164;

    // 0x14152232f: shr r14, cl
    r14 = t165;

    // 0x14152233c: add rcx, rdi
    rcx = t166;

    // 0x14152233f: xor r14, rsi
    r14 = t167;

    // 0x141522342: imul r14, r10
    r14 = t168;

    // 0x141522346: xor r14, qword ptr [rbp - 0xa0]
    r14 = t169;

    // 0x14152234d: imul rcx, qword ptr [rbp - 0x70]
    rcx = t170;

    // 0x141522352: lea rsi, [r9 + rcx]
    rsi = t171;

    // 0x141522356: add rsi, rdx
    rsi = t172;

    // 0x141522359: mov r10, r14
    r10 = v6142;

    // 0x14152235c: sub r10, rdx
    r10 = t173;

    // 0x14152235f: sub r10, r9
    r10 = t174;

    // 0x141522362: sub r10, rcx
    r10 = t175;

    // 0x14152236f: sub rcx, rsi
    rcx = t176;

    // 0x141522372: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6191;

    // 0x141522377: sub r10, rcx
    r10 = t177;

    // 0x141522384: add rdx, r10
    rdx = t178;

    // 0x141522387: add rsi, r11
    rsi = t179;

    // 0x14152238a: add rsi, rcx
    rsi = t180;

    // 0x14152238d: imul rdx, qword ptr [rbp - 0x58]
    rdx = t181;

    // 0x14152239c: add rsi, rcx
    rsi = t182;

    // 0x14152239f: add rsi, rdx
    rsi = t183;

    // 0x1415223a6: sub rax, r12
    rax = t184;

    // 0x1415223b3: add r9, rax
    r9 = t185;

    // 0x1415223b6: imul r9, rbx
    r9 = t186;

    // 0x1415223d2: add rax, rdi
    rax = v6298;

    // 0x1415223d5: imul rax, r13
    rax = v6300;

    // 0x1415223ed: imul r11, rbx
    r11 = t187;

    // 0x1415223f1: or rbx, r13
    rbx = t188;

    // 0x1415223fe: mov r8, qword ptr [rbp - 0x60]
    r8 = v4274;

    // 0x141522405: mov r12, qword ptr [rbp - 0x80]
    r12 = v5281;

    // 0x141522409: sub r12, r10
    r12 = t189;

    // 0x141522416: add r12, rdx
    r12 = t190;

    // 0x141522438: add r10, r15
    r10 = v6356;

    // 0x14152244b: imul rcx, rbx
    rcx = t191;

    // 0x14152244f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5298;

    // 0x141522456: sub rsi, rcx
    rsi = t192;

    // 0x141522459: add rsi, rdx
    rsi = t193;

    // 0x141522469: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x141522470: sub rax, r10
    rax = t194;

    // 0x141522473: add rax, rdx
    rax = t195;

    // 0x141522476: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4151;

    // 0x14152247d: imul rsi, r8
    rsi = t196;

    // 0x141522481: sub rax, rcx
    rax = t197;

    // 0x141522484: sub rax, rsi
    rax = t198;

    // 0x141522491: add rdx, rax
    rdx = t199;

    // 0x141522494: add r15, rcx
    r15 = v6428;

    // 0x141522497: sub r12, r15
    r12 = t200;

    // 0x14152249a: add rcx, r10
    rcx = t201;

    // 0x14152249d: sub r12, rsi
    r12 = t202;

    // 0x1415224a0: add rcx, rsi
    rcx = t203;

    // 0x1415224a3: mov r15, qword ptr [rbp - 0x68]
    r15 = v4103;

    // 0x1415224a7: imul rdx, r15
    rdx = v6509;

    // 0x1415224ab: sub r12, rdx
    r12 = t204;

    // 0x1415224ae: add rcx, rdx
    rcx = t205;

    // 0x1415224bb: add rax, rcx
    rax = t206;

    // 0x1415224be: mov r10, qword ptr [rbp - 0x58]
    r10 = v4031;

    // 0x1415224c2: imul r12, r10
    r12 = t207;

    // 0x1415224c6: add rax, r12
    rax = t208;

    // 0x1415224c9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1415224cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6251;

    // 0x1415224da: mov rax, qword ptr [rbp - 0x20]
    rax = v4590;

    // 0x1415224e3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4417;

    // 0x141522507: add rax, rdx
    rax = v6642;

    // 0x14152250a: sub rcx, rdx
    rcx = v6656;

    // 0x14152250d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4797;

    // 0x141522514: add rdx, rcx
    rdx = v6676;

    // 0x141522517: imul rdx, r8
    rdx = t209;

    // 0x14152251b: add rax, rdx
    rax = v6686;

    // 0x14152251e: sub rcx, rdx
    rcx = t210;

    // 0x141522521: add rcx, qword ptr [rbp - 8]
    rcx = t211;

    // 0x141522525: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t212;

    // 0x14152252d: add rcx, rax
    rcx = t213;

    // 0x141522538: mov rax, qword ptr [rbp - 0xb0]
    rax = v4605;

    // 0x141522547: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5688;

    // 0x14152254b: lea rax, [rsi + r9]
    rax = t214;

    // 0x14152254f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6033;

    // 0x141522553: sub rdx, rax
    rdx = t215;

    // 0x141522560: add rcx, rdx
    rcx = t216;

    // 0x141522563: sub r14, rax
    r14 = t217;

    // 0x141522566: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3700;

    // 0x14152256a: imul rcx, rdx
    rcx = t218;

    // 0x14152256e: sub r14, rcx
    r14 = t219;

    // 0x14152257b: add rax, r14
    rax = t220;

    // 0x141522582: add rsi, r9
    rsi = t221;

    // 0x141522585: add rsi, rcx
    rsi = t222;

    // 0x141522592: add rcx, rsi
    rcx = t223;

    // 0x141522595: imul rax, r10
    rax = t224;

    // 0x141522599: add rcx, rax
    rcx = t225;

    // 0x1415225a4: sub rdi, r11
    rdi = t226;

    // 0x1415225b1: add r9, rdi
    r9 = t227;

    // 0x1415225b4: imul r9, qword ptr [rbp - 0x38]
    r9 = v6873;

    // 0x1415225b9: sub rdi, r9
    rdi = t228;

    // 0x1415225c6: add rax, rdi
    rax = t229;

    // 0x1415225c9: imul rax, rdx
    rax = t230;

    // 0x1415225cd: sub rdi, rax
    rdi = t231;

    // 0x1415225da: add rcx, rdi
    rcx = t232;

    // 0x1415225dd: imul rcx, r15
    rcx = v6917;

    // 0x1415225e1: sub rdi, rcx
    rdi = t233;

    // 0x1415225ee: add rdx, rdi
    rdx = t234;

    // 0x1415225f1: add rdx, 0x144eb
    rdx = t235;

    // 0x1415225f8: imul rdx, r10
    rdx = t236;

    // 0x1415225fc: add r13, qword ptr [rbp - 0xd0]
    r13 = v4377;

    // 0x141522607: add r13, r11
    r13 = t237;

    // 0x14152260a: add r13, r9
    r13 = t238;

    // 0x14152260d: add r13, rax
    r13 = t239;

    // 0x141522610: add r13, rcx
    r13 = t240;

    // 0x141522613: add r13, rdx
    r13 = t241;

    // 0x141522620: add rax, r13
    rax = t242;

    // 0x141522623: add rax, qword ptr [rbp - 0x18]
    rax = t243;

    // 0x14152262e: pop rbp
    rbp = v2057;

    // 0x140438825: mov rsp, r12
    rsp = v6603;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6595;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6629;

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
    rax = v6718;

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
    rdx = v6737;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140438835: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t244;
    *(uint8_t*)0x7fff001fee4e = t245;
    *(uint8_t*)0x7fff001fee4d = t246;
    *(uint8_t*)0x7fff001fee4c = t247;
    *(uint8_t*)0x7fff001fee4b = t248;
    *(uint8_t*)0x7fff001fee4a = t249;
    *(uint8_t*)0x7fff001fee49 = t250;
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
    *(uint8_t*)0x7fff001fee77 = t251;
    *(uint8_t*)0x7fff001fee76 = t252;
    *(uint8_t*)0x7fff001fee75 = t253;
    *(uint8_t*)0x7fff001fee74 = t254;
    *(uint8_t*)0x7fff001fee73 = t255;
    *(uint8_t*)0x7fff001fee72 = t256;
    *(uint8_t*)0x7fff001fee71 = t257;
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
    *(uint8_t*)0x7fff001fee97 = t258;
    *(uint8_t*)0x7fff001fee96 = t259;
    *(uint8_t*)0x7fff001fee95 = t260;
    *(uint8_t*)0x7fff001fee94 = t261;
    *(uint8_t*)0x7fff001fee93 = t262;
    *(uint8_t*)0x7fff001fee92 = t263;
    *(uint8_t*)0x7fff001fee91 = t264;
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
    *(uint8_t*)0x7fff001feecf = t265;
    *(uint8_t*)0x7fff001feece = t266;
    *(uint8_t*)0x7fff001feecd = t267;
    *(uint8_t*)0x7fff001feecc = t268;
    *(uint8_t*)0x7fff001feecb = t269;
    *(uint8_t*)0x7fff001feeca = t270;
    *(uint8_t*)0x7fff001feec9 = t271;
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
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001fef2f = t279;
    *(uint8_t*)0x7fff001fef2e = t280;
    *(uint8_t*)0x7fff001fef2d = t281;
    *(uint8_t*)0x7fff001fef2c = t282;
    *(uint8_t*)0x7fff001fef2b = t283;
    *(uint8_t*)0x7fff001fef2a = t284;
    *(uint8_t*)0x7fff001fef29 = t285;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t286;
    *(uint8_t*)0x7fff001fef3e = t287;
    *(uint8_t*)0x7fff001fef3d = t288;
    *(uint8_t*)0x7fff001fef3c = t289;
    *(uint8_t*)0x7fff001fef3b = t290;
    *(uint8_t*)0x7fff001fef3a = t291;
    *(uint8_t*)0x7fff001fef39 = t292;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t293;
    *(uint8_t*)0x7fff001fef46 = t294;
    *(uint8_t*)0x7fff001fef45 = t295;
    *(uint8_t*)0x7fff001fef44 = t296;
    *(uint8_t*)0x7fff001fef43 = t297;
    *(uint8_t*)0x7fff001fef42 = t298;
    *(uint8_t*)0x7fff001fef41 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef97 = t307;
    *(uint8_t*)0x7fff001fef96 = t308;
    *(uint8_t*)0x7fff001fef95 = t309;
    *(uint8_t*)0x7fff001fef94 = t310;
    *(uint8_t*)0x7fff001fef93 = t311;
    *(uint8_t*)0x7fff001fef92 = t312;
    *(uint8_t*)0x7fff001fef91 = t313;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t314;
    *(uint8_t*)0x7fff001fef9e = t315;
    *(uint8_t*)0x7fff001fef9d = t316;
    *(uint8_t*)0x7fff001fef9c = t317;
    *(uint8_t*)0x7fff001fef9b = t318;
    *(uint8_t*)0x7fff001fef9a = t319;
    *(uint8_t*)0x7fff001fef99 = t320;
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
    *(uint8_t*)0x7fff001fefb7 = t321;
    *(uint8_t*)0x7fff001fefb6 = t322;
    *(uint8_t*)0x7fff001fefb5 = t323;
    *(uint8_t*)0x7fff001fefb4 = t324;
    *(uint8_t*)0x7fff001fefb3 = t325;
    *(uint8_t*)0x7fff001fefb2 = t326;
    *(uint8_t*)0x7fff001fefb1 = t327;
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

    // 0x1403d1fb8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e3c581: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e3c592: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141521895: push rbp
    *(uint8_t*)0x7fff001fee37 = t300;
    *(uint8_t*)0x7fff001fee36 = t301;
    *(uint8_t*)0x7fff001fee35 = t302;
    *(uint8_t*)0x7fff001fee34 = t303;
    *(uint8_t*)0x7fff001fee33 = t304;
    *(uint8_t*)0x7fff001fee32 = t305;
    *(uint8_t*)0x7fff001fee31 = t306;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415218a8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t328;
    *(uint8_t*)0x7fff001fed56 = t329;
    *(uint8_t*)0x7fff001fed55 = t330;
    *(uint8_t*)0x7fff001fed54 = t331;
    *(uint8_t*)0x7fff001fed53 = t332;
    *(uint8_t*)0x7fff001fed52 = t333;
    *(uint8_t*)0x7fff001fed51 = t334;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1415218d0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfca13bb064c78f4;

    // 0x1415218d7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1415218e8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4139f1368d84a9b4;

    // 0x1415218ef: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2863;

    // 0x141521905: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4139f1368d84a9b3;

    // 0x141521932: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t335;
    *(uint8_t*)0x7fff001fedf6 = t336;
    *(uint8_t*)0x7fff001fedf5 = t337;
    *(uint8_t*)0x7fff001fedf4 = t338;
    *(uint8_t*)0x7fff001fedf3 = t339;
    *(uint8_t*)0x7fff001fedf2 = t340;
    *(uint8_t*)0x7fff001fedf1 = t341;
    *(uint64_t*)0x7fff001fedf0 = v2931;

    // 0x14152194d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x730275f03fb94b3f;

    // 0x141521960: cmp r13, rax
    *(bytes<0>*)<sym> = 0x730275f03fb94b40;

    // 0x141521969: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x1415219b6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x141521a03: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t342;
    *(uint8_t*)0x7fff001fedee = t343;
    *(uint8_t*)0x7fff001feded = t344;
    *(uint8_t*)0x7fff001fedec = t345;
    *(uint8_t*)0x7fff001fedeb = t346;
    *(uint8_t*)0x7fff001fedea = t347;
    *(uint8_t*)0x7fff001fede9 = t348;
    *(uint64_t*)0x7fff001fede8 = v3110;

    // 0x141521a2c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t349;
    *(uint8_t*)0x7fff001fedfe = t350;
    *(uint8_t*)0x7fff001fedfd = t351;
    *(uint8_t*)0x7fff001fedfc = t352;
    *(uint8_t*)0x7fff001fedfb = t353;
    *(uint8_t*)0x7fff001fedfa = t354;
    *(uint8_t*)0x7fff001fedf9 = t355;
    *(uint64_t*)0x7fff001fedf8 = v3221;

    // 0x141521a3a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t356;
    *(uint8_t*)0x7fff001fed76 = t357;
    *(uint8_t*)0x7fff001fed75 = t358;
    *(uint8_t*)0x7fff001fed74 = t359;
    *(uint8_t*)0x7fff001fed73 = t360;
    *(uint8_t*)0x7fff001fed72 = t361;
    *(uint8_t*)0x7fff001fed71 = t362;
    *(uint64_t*)0x7fff001fed70 = v3166;

    // 0x141521a7a: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x141521a89: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3341;

    // 0x141521aa2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3383;

    // 0x141521b45: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t363;
    *(uint8_t*)0x7fff001fed8e = t364;
    *(uint8_t*)0x7fff001fed8d = t365;
    *(uint8_t*)0x7fff001fed8c = t366;
    *(uint8_t*)0x7fff001fed8b = t367;
    *(uint8_t*)0x7fff001fed8a = t368;
    *(uint8_t*)0x7fff001fed89 = t369;
    *(uint64_t*)0x7fff001fed88 = v3496;

    // 0x141521ba9: cmp r14, rcx
    *(bytes<0>*)<sym> = t370;

    // 0x141521bb6: movzx ecx, r9b
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x141521bba: and r13d, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x141521bbd: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t374;
    *(uint8_t*)0x7fff001fedc6 = t375;
    *(uint8_t*)0x7fff001fedc5 = t376;
    *(uint8_t*)0x7fff001fedc4 = t377;
    *(uint8_t*)0x7fff001fedc3 = t378;
    *(uint8_t*)0x7fff001fedc2 = t379;
    *(uint8_t*)0x7fff001fedc1 = t380;
    *(uint64_t*)0x7fff001fedc0 = v3700;

    // 0x141521c33: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t381;
    *(uint8_t*)0x7fff001feda6 = t382;
    *(uint8_t*)0x7fff001feda5 = t383;
    *(uint8_t*)0x7fff001feda4 = t384;
    *(uint8_t*)0x7fff001feda3 = t385;
    *(uint8_t*)0x7fff001feda2 = t386;
    *(uint8_t*)0x7fff001feda1 = t387;
    *(uint64_t*)0x7fff001feda0 = v3396;

    // 0x141521c5f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t388;
    *(uint8_t*)0x7fff001fed96 = t389;
    *(uint8_t*)0x7fff001fed95 = t390;
    *(uint8_t*)0x7fff001fed94 = t391;
    *(uint8_t*)0x7fff001fed93 = t392;
    *(uint8_t*)0x7fff001fed92 = t393;
    *(uint8_t*)0x7fff001fed91 = t394;
    *(uint64_t*)0x7fff001fed90 = v3805;

    // 0x141521cc3: cmp r15, rcx
    *(bytes<0>*)<sym> = t395;

    // 0x141521cd0: movzx ecx, r10b
    *(bytes<0>*)<sym> = t396;
    *(bytes<0>*)<sym> = t397;

    // 0x141521cd4: and r11d, ecx
    *(bytes<0>*)<sym> = t398;

    // 0x141521cd7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t399;
    *(uint8_t*)0x7fff001fedde = t400;
    *(uint8_t*)0x7fff001feddd = t401;
    *(uint8_t*)0x7fff001feddc = t402;
    *(uint8_t*)0x7fff001feddb = t403;
    *(uint8_t*)0x7fff001fedda = t404;
    *(uint8_t*)0x7fff001fedd9 = t405;
    *(uint64_t*)0x7fff001fedd8 = v4031;

    // 0x141521cdf: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t406;
    *(uint8_t*)0x7fff001fedae = t407;
    *(uint8_t*)0x7fff001fedad = t408;
    *(uint8_t*)0x7fff001fedac = t409;
    *(uint8_t*)0x7fff001fedab = t410;
    *(uint8_t*)0x7fff001fedaa = t411;
    *(uint8_t*)0x7fff001feda9 = t412;
    *(uint64_t*)0x7fff001feda8 = v4049;

    // 0x141521d00: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4103;

    // 0x141521d0a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t413;
    *(uint8_t*)0x7fff001fed5e = t414;
    *(uint8_t*)0x7fff001fed5d = t415;
    *(uint8_t*)0x7fff001fed5c = t416;
    *(uint8_t*)0x7fff001fed5b = t417;
    *(uint8_t*)0x7fff001fed5a = t418;
    *(uint8_t*)0x7fff001fed59 = t419;
    *(uint64_t*)0x7fff001fed58 = v4118;

    // 0x141521d15: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4136;

    // 0x141521d1f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
    *(uint64_t*)0x7fff001fed68 = v4151;

    // 0x141521d2c: movzx edx, dil
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x141521d4e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t429;
    *(uint8_t*)0x7fff001fee16 = t430;
    *(uint8_t*)0x7fff001fee15 = t431;
    *(uint8_t*)0x7fff001fee14 = t432;
    *(uint8_t*)0x7fff001fee13 = t433;
    *(uint8_t*)0x7fff001fee12 = t434;
    *(uint8_t*)0x7fff001fee11 = t435;
    *(uint64_t*)0x7fff001fee10 = v4197;

    // 0x141521dd2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xe9;
    *(uint8_t*)0x7fff001fedd6 = 0x78;
    *(uint8_t*)0x7fff001fedd5 = 0x39;
    *(uint8_t*)0x7fff001fedd4 = 0xf6;
    *(uint8_t*)0x7fff001fedd3 = 0x14;
    *(uint8_t*)0x7fff001fedd2 = 0xa5;
    *(uint8_t*)0x7fff001fedd1 = 0x9b;
    *(uint64_t*)0x7fff001fedd0 = v4274;

    // 0x141521e03: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4377;

    // 0x141521e10: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4398;

    // 0x141521eaf: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t436;
    *(uint8_t*)0x7fff001fee16 = t437;
    *(uint8_t*)0x7fff001fee15 = t438;
    *(uint8_t*)0x7fff001fee14 = t439;
    *(uint8_t*)0x7fff001fee13 = t440;
    *(uint8_t*)0x7fff001fee12 = t441;
    *(uint8_t*)0x7fff001fee11 = t442;
    *(uint64_t*)0x7fff001fee10 = v4590;

    // 0x141521ebc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t443;
    *(uint8_t*)0x7fff001fed86 = t444;
    *(uint8_t*)0x7fff001fed85 = t445;
    *(uint8_t*)0x7fff001fed84 = t446;
    *(uint8_t*)0x7fff001fed83 = t447;
    *(uint8_t*)0x7fff001fed82 = t448;
    *(uint8_t*)0x7fff001fed81 = t449;
    *(uint64_t*)0x7fff001fed80 = v4605;

    // 0x141521ef5: cmp rdx, r9
    *(bytes<0>*)<sym> = v4459;

    // 0x141521efb: cmp r8, r9
    *(bytes<0>*)<sym> = v4641;

    // 0x141521f16: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4657;

    // 0x141521f1f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141521f33: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0xe1;
    *(uint8_t*)0x7fff001fed9e = 0x9d;
    *(uint8_t*)0x7fff001fed9d = 0x4d;
    *(uint8_t*)0x7fff001fed9c = 0x24;
    *(uint8_t*)0x7fff001fed9b = 0x66;
    *(uint8_t*)0x7fff001fed9a = 0x3f;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v4797;

    // 0x141521f75: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4417;

    // 0x141521fe4: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141521fed: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522015: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5108;

    // 0x141522030: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522044: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522055: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522063: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14152206d: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x93;
    *(uint8_t*)0x7fff001fedbe = 0x53;
    *(uint8_t*)0x7fff001fedbd = 0xcf;
    *(uint8_t*)0x7fff001fedbc = 0xf4;
    *(uint8_t*)0x7fff001fedbb = 0x7d;
    *(uint8_t*)0x7fff001fedba = 0xec;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v5268;

    // 0x141522075: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t450;
    *(uint8_t*)0x7fff001fedb6 = t451;
    *(uint8_t*)0x7fff001fedb5 = t452;
    *(uint8_t*)0x7fff001fedb4 = t453;
    *(uint8_t*)0x7fff001fedb3 = t454;
    *(uint8_t*)0x7fff001fedb2 = t455;
    *(uint8_t*)0x7fff001fedb1 = t456;
    *(uint64_t*)0x7fff001fedb0 = v5281;

    // 0x14152208b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5298;

    // 0x1415220b6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x2;
    *(uint8_t*)0x7fff001fee2e = 0x10;
    *(uint8_t*)0x7fff001fee2d = 0x1b;
    *(uint8_t*)0x7fff001fee2c = 0x73;
    *(uint8_t*)0x7fff001fee2b = 0xc4;
    *(uint8_t*)0x7fff001fee2a = 0x9d;
    *(uint8_t*)0x7fff001fee29 = 0x53;
    *(uint64_t*)0x7fff001fee28 = v5369;

    // 0x1415220e3: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x2;
    *(uint8_t*)0x7fff001ff00e = 0x10;
    *(uint8_t*)0x7fff001ff00d = 0x1b;
    *(uint8_t*)0x7fff001ff00c = 0x73;
    *(uint8_t*)0x7fff001ff00b = 0xc4;
    *(uint8_t*)0x7fff001ff00a = 0x9d;
    *(uint8_t*)0x7fff001ff009 = 0x53;
    *(uint64_t*)0x7fff001ff008 = v5425;

    // 0x1415221d4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x47;
    *(uint8_t*)0x7fff001fee26 = 0x31;
    *(uint8_t*)0x7fff001fee25 = 0xde;
    *(uint8_t*)0x7fff001fee24 = 0x60;
    *(uint8_t*)0x7fff001fee23 = 0x3e;
    *(uint8_t*)0x7fff001fee22 = 0x95;
    *(uint8_t*)0x7fff001fee21 = 0xa4;
    *(uint64_t*)0x7fff001fee20 = v5688;

    // 0x14152221d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe5fc3e8fef56873d;

    // 0x141522247: cmp qword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v4049;

    // 0x141522254: movzx ebx, cl
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x141522287: and esi, ebx
    *(bytes<0>*)<sym> = t459;

    // 0x1415222f1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t460;
    *(uint8_t*)0x7fff001fee0e = t461;
    *(uint8_t*)0x7fff001fee0d = t462;
    *(uint8_t*)0x7fff001fee0c = t463;
    *(uint8_t*)0x7fff001fee0b = t464;
    *(uint8_t*)0x7fff001fee0a = t465;
    *(uint8_t*)0x7fff001fee09 = t466;
    *(uint64_t*)0x7fff001fee08 = v6033;

    // 0x1415223a2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t467;
    *(uint8_t*)0x7fff001fee1e = t468;
    *(uint8_t*)0x7fff001fee1d = t469;
    *(uint8_t*)0x7fff001fee1c = t470;
    *(uint8_t*)0x7fff001fee1b = t471;
    *(uint8_t*)0x7fff001fee1a = t472;
    *(uint8_t*)0x7fff001fee19 = t473;
    *(uint64_t*)0x7fff001fee18 = v6251;

    // 0x1415223d9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x67;
    *(uint8_t*)0x7fff001fedee = 0xde;
    *(uint8_t*)0x7fff001feded = 0xe6;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0xc2;
    *(uint8_t*)0x7fff001fedea = 0x3;
    *(uint8_t*)0x7fff001fede9 = 0xd2;
    *(uint64_t*)0x7fff001fede8 = v6308;

    // 0x1415224d1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t474;
    *(uint8_t*)0x7fff001fee46 = t475;
    *(uint8_t*)0x7fff001fee45 = t476;
    *(uint8_t*)0x7fff001fee44 = t477;
    *(uint8_t*)0x7fff001fee43 = t478;
    *(uint8_t*)0x7fff001fee42 = t479;
    *(uint8_t*)0x7fff001fee41 = t480;
    *(uint64_t*)0x7fff001fee40 = v6605;

    // 0x1415224d5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t481;
    *(uint8_t*)0x7fff001fee4e = t482;
    *(uint8_t*)0x7fff001fee4d = t483;
    *(uint8_t*)0x7fff001fee4c = t484;
    *(uint8_t*)0x7fff001fee4b = t485;
    *(uint8_t*)0x7fff001fee4a = t486;
    *(uint8_t*)0x7fff001fee49 = t487;
    *(uint64_t*)0x7fff001fee48 = v6595;

    // 0x1415224de: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
    *(uint64_t*)0x7fff001fee70 = v6629;

    // 0x141522530: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t495;
    *(uint8_t*)0x7fff001fef36 = t496;
    *(uint8_t*)0x7fff001fef35 = t497;
    *(uint8_t*)0x7fff001fef34 = t498;
    *(uint8_t*)0x7fff001fef33 = t499;
    *(uint8_t*)0x7fff001fef32 = t500;
    *(uint8_t*)0x7fff001fef31 = t501;
    *(uint64_t*)0x7fff001fef30 = v6718;

    // 0x14152253f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v6737;

    // 0x14152259c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t509;
    *(uint8_t*)0x7fff001fefde = t510;
    *(uint8_t*)0x7fff001fefdd = t511;
    *(uint8_t*)0x7fff001fefdc = t512;
    *(uint8_t*)0x7fff001fefdb = t513;
    *(uint8_t*)0x7fff001fefda = t514;
    *(uint8_t*)0x7fff001fefd9 = t515;
    *(uint64_t*)0x7fff001fefd8 = v6844;

    // 0x140438828: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x14043882d;

    // 0x140438835: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x140438839;

    // 0x2101b73c49d537c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t516;
    *(uint8_t*)0x2101b73c49d537c = t516;

    // 0x2101b73c49d537e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t517;
    *(uint8_t*)0x2101b73c49d537c = t517;

    // 0x2101b73c49d5380: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t518;
    *(uint8_t*)0x2101b73c49d537c = t518;

    // 0x2101b73c49d5382: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t519;
    *(uint8_t*)0x2101b73c49d537c = t519;

    // 0x2101b73c49d5384: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t520;
    *(uint8_t*)0x2101b73c49d537c = t520;

    // 0x2101b73c49d5386: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t521;
    *(uint8_t*)0x2101b73c49d537c = t521;

    // 0x2101b73c49d5388: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t522;
    *(uint8_t*)0x2101b73c49d537c = t522;

    // 0x2101b73c49d538a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t523;
    *(uint8_t*)0x2101b73c49d537c = t523;

    // 0x2101b73c49d538c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t524;
    *(uint8_t*)0x2101b73c49d537c = t524;

    // 0x2101b73c49d538e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t525;
    *(uint8_t*)0x2101b73c49d537c = t525;

    // 0x2101b73c49d5390: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t526;
    *(uint8_t*)0x2101b73c49d537c = t526;

    // 0x2101b73c49d5392: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t527;
    *(uint8_t*)0x2101b73c49d537c = t527;

    // 0x2101b73c49d5394: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t528;
    *(uint8_t*)0x2101b73c49d537c = t528;

    // 0x2101b73c49d5396: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t529;
    *(uint8_t*)0x2101b73c49d537c = t529;

    // 0x2101b73c49d5398: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t530;
    *(uint8_t*)0x2101b73c49d537c = t530;

    // 0x2101b73c49d539a: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t531;
    *(uint8_t*)0x2101b73c49d537c = t531;

    // 0x2101b73c49d539c: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t532;
    *(uint8_t*)0x2101b73c49d537c = t532;

    // 0x2101b73c49d539e: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t533;
    *(uint8_t*)0x2101b73c49d537c = t533;

    // 0x2101b73c49d53a0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t534;
    *(uint8_t*)0x2101b73c49d537c = t534;

    // 0x2101b73c49d53a2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t535;
    *(uint8_t*)0x2101b73c49d537c = t535;

    // 0x2101b73c49d53a4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t536;
    *(uint8_t*)0x2101b73c49d537c = t536;

    // 0x2101b73c49d53a6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t537;
    *(uint8_t*)0x2101b73c49d537c = t537;

    // 0x2101b73c49d53a8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t538;
    *(uint8_t*)0x2101b73c49d537c = t538;

    // 0x2101b73c49d53aa: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t539;
    *(uint8_t*)0x2101b73c49d537c = t539;

    // 0x2101b73c49d53ac: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t540;
    *(uint8_t*)0x2101b73c49d537c = t540;

    // 0x2101b73c49d53ae: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t541;
    *(uint8_t*)0x2101b73c49d537c = t541;

    // 0x2101b73c49d53b0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t542;
    *(uint8_t*)0x2101b73c49d537c = t542;

    // 0x2101b73c49d53b2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t543;
    *(uint8_t*)0x2101b73c49d537c = t543;

    // 0x2101b73c49d53b4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t544;
    *(uint8_t*)0x2101b73c49d537c = t544;

    // 0x2101b73c49d53b6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t545;
    *(uint8_t*)0x2101b73c49d537c = t545;

    // 0x2101b73c49d53b8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t546;
    *(uint8_t*)0x2101b73c49d537c = t546;

    // 0x2101b73c49d53ba: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t547;
    *(uint8_t*)0x2101b73c49d537c = t547;

    // 0x2101b73c49d53bc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t548;
    *(uint8_t*)0x2101b73c49d537c = t548;

    // 0x2101b73c49d53be: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t549;
    *(uint8_t*)0x2101b73c49d537c = t549;

    // 0x2101b73c49d53c0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t550;
    *(uint8_t*)0x2101b73c49d537c = t550;

    // 0x2101b73c49d53c2: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t551;
    *(uint8_t*)0x2101b73c49d537c = t551;

    // 0x2101b73c49d53c4: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t552;
    *(uint8_t*)0x2101b73c49d537c = t552;

    // 0x2101b73c49d53c6: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t553;
    *(uint8_t*)0x2101b73c49d537c = t553;

    // 0x2101b73c49d53c8: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t554;
    *(uint8_t*)0x2101b73c49d537c = t554;

    // 0x2101b73c49d53ca: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t555;
    *(uint8_t*)0x2101b73c49d537c = t555;

    // 0x2101b73c49d53cc: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t556;
    *(uint8_t*)0x2101b73c49d537c = t556;

    // 0x2101b73c49d53ce: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t557;
    *(uint8_t*)0x2101b73c49d537c = t557;

    // 0x2101b73c49d53d0: add byte ptr [rax], al
    *(uint8_t*)0x2101b73c49d537c = t558;
    *(uint8_t*)0x2101b73c49d537c = t558;
```
