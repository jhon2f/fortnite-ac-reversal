# Devirtualized pseudocode — chain driver_1404492ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404492ba` |
| seed | `0x61598f40969aa03f` |
| insns_emulated | `3503` |
| expected_insns | `845` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe136` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 807 |
| raw mem_writes | 6188 |
| stmts after lifting | 1887 |
| constant-only writes before fold | 1011 |
| constant-only writes after fold  | 1011 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 510 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe138
```

## CSE common sub-expressions

```
    t1 = (v2809 + v2792)
    t2 = (v2907 - v2899)
    t3 = (v2917 + v2909)
    t4 = (v3034 ^ v3032)
    t5 = (v3036 * v3032)
    t6 = (v3047 >> 0x3c)
    t7 = (v3056 >> 0x20)
    t8 = (v3058 >> (zext<64>(extract<7:0>(v3049)) & 0x3f))
    t9 = (v3065 ^ v3043)
   t10 = (v3095 * v3032)
   t11 = (v3108 ^ v3106)
   t12 = (v3112 * v3106)
   t13 = (v3123 >> 0x3c)
   t14 = (v3132 >> 0x20)
   t15 = (v3134 >> (zext<64>(extract<7:0>(v3125)) & 0x3f))
   t16 = (v3141 ^ v3119)
   t17 = (v3148 * v3106)
   t18 = (v3155 ^ v3102)
   t19 = (v3170 ^ v3168)
   t20 = (v3183 * v3168)
   t21 = (v3194 >> 0x3c)
   t22 = (v3203 >> 0x20)
   t23 = (v3205 >> (zext<64>(extract<7:0>(v3196)) & 0x3f))
   t24 = (v3219 ^ v3159)
   t25 = (v3212 ^ v3190)
   t26 = (v3239 * v3168)
   t27 = (v3246 ^ v3166)
   t28 = (v3270 ^ v3268)
   t29 = (v3272 * v3268)
   t30 = (v3283 >> 0x3c)
   t31 = (v3292 >> 0x20)
   t32 = (v3294 >> (zext<64>(extract<7:0>(v3285)) & 0x3f))
   t33 = (v3308 ^ v3250)
   t34 = (v3301 ^ v3279)
   t35 = (v3317 * v3268)
   t36 = (v3324 ^ v3166)
   t37 = (v3367 ^ v3360)
   t38 = concat(0x0, ((v3381 == 1) ? 0x1 : 0x0))
   t39 = (v3400 ^ v3398)
   t40 = (v3402 * v3398)
   t41 = (v3413 >> 0x3c)
   t42 = (v3422 >> 0x20)
   t43 = (v3424 >> (zext<64>(extract<7:0>(v3415)) & 0x3f))
   t44 = (v3440 ^ v3438)
   t45 = (v3442 * v3438)
   t46 = (v3453 >> 0x3c)
   t47 = (v3462 >> 0x20)
   t48 = (v3464 >> (zext<64>(extract<7:0>(v3455)) & 0x3f))
   t49 = (v3431 ^ v3409)
   t50 = (v3478 * v3398)
   t51 = (v3471 ^ v3449)
   t52 = (v3489 * v3438)
   t53 = (v3485 ^ v3496)
   t54 = (v3507 ^ v3500)
   t55 = (v3518 ^ v3516)
   t56 = (v3520 * v3516)
   t57 = (v3531 >> 0x3c)
   t58 = (v3540 >> 0x20)
   t59 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t60 = (v3549 ^ v3527)
   t61 = (v3556 * v3516)
   t62 = (v3563 ^ v3496)
   t63 = (v3585 ^ v3567)
   t64 = (v3587 | v3509)
   t65 = concat(0x968e59256dce33, ((v3612 == 1) ? 0x1 : 0x0))
   t66 = (v3618 ^ v3616)
   t67 = (v3620 * v3616)
   t68 = (v3631 >> 0x3c)
   t69 = (v3640 >> 0x20)
   t70 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t71 = (v3649 ^ v3627)
   t72 = (v3656 * v3616)
   t73 = concat(0x968e59256dce33, (((v3612 == 1) ? 0x1 : 0x0) & 0x1))
   t74 = (v3663 ^ v3496)
   t75 = concat(0x0, ((v3689 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v3696)
   t77 = zext<?>(v3699)
   t78 = (v3720 ^ v3718)
   t79 = (v3722 * v3718)
   t80 = (v3733 >> 0x3c)
   t81 = (v3742 >> 0x20)
   t82 = (v3744 >> (zext<64>(extract<7:0>(v3735)) & 0x3f))
   t83 = (v3760 ^ v3758)
   t84 = (v3762 * v3758)
   t85 = (v3773 >> 0x3c)
   t86 = (v3782 >> 0x20)
   t87 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t88 = (v3751 ^ v3729)
   t89 = (v3798 * v3718)
   t90 = (v3791 ^ v3769)
   t91 = (v3809 * v3758)
   t92 = (v3816 ^ v3805)
   t93 = (v3827 ^ v3820)
   t94 = (v3849 ^ v3836)
   t95 = (v3851 * v3836)
   t96 = (v3862 >> 0x3c)
   t97 = (v3871 >> 0x20)
   t98 = (v3873 >> (zext<64>(extract<7:0>(v3864)) & 0x3f))
   t99 = (v3880 ^ v3858)
  t100 = (v3887 * v3836)
  t101 = (v3894 ^ v3805)
  t102 = (v3916 ^ v3898)
  t103 = (v3918 | v3829)
  t104 = concat(extract<63:8>(v3829), ((v3943 == 1) ? 0x1 : 0x0))
  t105 = (v3949 ^ v3947)
  t106 = (v3951 * v3947)
  t107 = (v3962 >> 0x3c)
  t108 = (v3971 >> 0x20)
  t109 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
  t110 = (v3980 ^ v3958)
  t111 = (v3987 * v3947)
  t112 = concat(extract<63:8>(v3829), 0x0)
  t113 = (v3994 ^ v3805)
  t114 = concat(0x0, ((v4020 == 1) ? 0x1 : 0x0))
  t115 = (v3310 | v3221)
  t116 = concat(extract<63:8>(v3805), 0x0)
  t117 = (v3376 | v4046)
  t118 = concat(extract<63:8>(v4077), ((v4082 == 0) ? 0x1 : 0x0))
  t119 = concat(extract<63:8>(v4077), (((v4082 == 0) ? 0x1 : 0x0) & 0x94))
  t120 = (v4146 | v3700)
  t121 = zext<?>(v4176)
  t122 = (v4168 | v4177)
  t123 = (v4186 * v4179)
  t124 = (v4192 + v4188)
  t125 = (v4213 * v4179)
  t126 = (v4219 + v4215)
  t127 = (v4585 * v2050)
  t128 = (v4229 * v2049)
  t129 = concat(0x7857f6da5df56e, ((v5850 == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (0x1 & ((v5850 == 1) ? 0x1 : 0x0)))
  t131 = zext<?>(v5862)
  t132 = (v5867 ^ v5865)
  t133 = (v5869 * v5865)
  t134 = (v5880 >> 0x3c)
  t135 = (v5889 >> 0x20)
  t136 = (v5893 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
  t137 = zext<?>(v5909)
  t138 = (v5900 ^ v5891)
  t139 = (v5917 * v5865)
  t140 = (v5924 ^ v3166)
  t141 = (v5943 - v5935)
  t142 = (v5953 + v5945)
  t143 = (v5955 * v5910)
  t144 = (v5963 + v5935)
  t145 = (v5981 ^ v5977)
  t146 = (v5983 * v5977)
  t147 = (v5994 >> 0x3c)
  t148 = (v6003 >> 0x20)
  t149 = (v6005 >> (zext<64>(extract<7:0>(v5996)) & 0x3f))
  t150 = (v6012 ^ v5990)
  t151 = (v6019 * v5977)
  t152 = (v6026 ^ v3496)
  t153 = (v6048 - v5969)
  t154 = (v6062 - v5969)
  t155 = (v6064 - v6058)
  t156 = (v5979 ^ v6080)
  t157 = (v6082 * v6080)
  t158 = (v6093 >> 0x3c)
  t159 = (v6102 >> 0x20)
  t160 = (v6104 >> (zext<64>(extract<7:0>(v6095)) & 0x3f))
  t161 = (v6118 + v6072)
  t162 = (v6111 ^ v6089)
  t163 = (v6128 * v6080)
  t164 = (v6135 ^ v3805)
  t165 = (v6120 * v3700)
  t166 = (v6058 + v6146)
  t167 = (v6150 + v5969)
  t168 = (v6160 - v5969)
  t169 = (v6162 - v6058)
  t170 = (v6170 - v6146)
  t171 = (v6186 - v6152)
  t172 = (v6208 + v6200)
  t173 = (v6152 + v5265)
  t174 = (v6226 + v6238)
  t175 = (v5928 - v5702)
  t176 = (v6275 + v6267)
  t177 = (v6277 * v5967)
  t178 = (v6330 * v5967)
  t179 = (v5967 | v5823)
  t180 = (v6360 - v6353)
  t181 = (v6362 + v6370)
  t182 = (v6417 * v6342)
  t183 = (v6431 - v6425)
  t184 = (v6439 + v6370)
  t185 = (v6464 - v6399)
  t186 = (v6466 + v6457)
  t187 = (v6447 * v6482)
  t188 = (v6474 - v6425)
  t189 = (v6488 - v6484)
  t190 = (v6504 + v6496)
  t191 = (v6372 - v6514)
  t192 = (v6425 + v6399)
  t193 = (v6522 - v6484)
  t194 = (v6530 + v6484)
  t195 = (v6576 + v6568)
  t196 = (v6675 * v6482)
  t197 = -(v6683)
  t198 = (v6695 + v5366)
  t199 = (v6747 + v6285)
  t200 = (v6751 - v6749)
  t201 = (v6761 + v6753)
  t202 = (v6139 - v6749)
  t203 = (v6763 * v6779)
  t204 = (v6771 - v6781)
  t205 = (v6793 + v6785)
  t206 = (v6803 + v6285)
  t207 = (v6811 + v6781)
  t208 = (v6827 + v6819)
  t209 = (v6320 - v6338)
  t210 = (v6868 + v6860)
  t211 = (v6860 - v6878)
  t212 = (v6890 + v6882)
  t213 = (v6892 * v6779)
  t214 = (v6882 - v6900)
  t215 = (v6912 + v6904)
  t216 = (v6934 + v6926)
  t217 = (v6936 + 0x144eb)
  t218 = (v6964 + v6338)
  t219 = (v6972 + v6878)
  t220 = (v6980 + v6900)
  t221 = (v7012 + v7004)
  t222 = (v7014 + v6248)
  t223 = extract<63:56>(v2048)
  t224 = extract<55:48>(v2048)
  t225 = extract<47:40>(v2048)
  t226 = extract<39:32>(v2048)
  t227 = extract<31:24>(v2048)
  t228 = extract<23:16>(v2048)
  t229 = extract<15:8>(v2048)
  t230 = extract<63:56>(v2050)
  t231 = extract<55:48>(v2050)
  t232 = extract<47:40>(v2050)
  t233 = extract<39:32>(v2050)
  t234 = extract<31:24>(v2050)
  t235 = extract<23:16>(v2050)
  t236 = extract<15:8>(v2050)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2058)
  t245 = extract<55:48>(v2058)
  t246 = extract<47:40>(v2058)
  t247 = extract<39:32>(v2058)
  t248 = extract<31:24>(v2058)
  t249 = extract<23:16>(v2058)
  t250 = extract<15:8>(v2058)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2051)
  t259 = extract<55:48>(v2051)
  t260 = extract<47:40>(v2051)
  t261 = extract<39:32>(v2051)
  t262 = extract<31:24>(v2051)
  t263 = extract<23:16>(v2051)
  t264 = extract<15:8>(v2051)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2057)
  t280 = extract<55:48>(v2057)
  t281 = extract<47:40>(v2057)
  t282 = extract<39:32>(v2057)
  t283 = extract<31:24>(v2057)
  t284 = extract<23:16>(v2057)
  t285 = extract<15:8>(v2057)
  t286 = extract<63:56>(v2403)
  t287 = extract<55:48>(v2403)
  t288 = extract<47:40>(v2403)
  t289 = extract<39:32>(v2403)
  t290 = extract<31:24>(v2403)
  t291 = extract<23:16>(v2403)
  t292 = extract<15:8>(v2403)
  t293 = extract<63:56>(v2059)
  t294 = extract<55:48>(v2059)
  t295 = extract<47:40>(v2059)
  t296 = extract<39:32>(v2059)
  t297 = extract<31:24>(v2059)
  t298 = extract<23:16>(v2059)
  t299 = extract<15:8>(v2059)
  t300 = extract<63:56>(v2049)
  t301 = extract<55:48>(v2049)
  t302 = extract<47:40>(v2049)
  t303 = extract<39:32>(v2049)
  t304 = extract<31:24>(v2049)
  t305 = extract<23:16>(v2049)
  t306 = extract<15:8>(v2049)
  t307 = extract<63:56>(v2792)
  t308 = extract<55:48>(v2792)
  t309 = extract<47:40>(v2792)
  t310 = extract<39:32>(v2792)
  t311 = extract<31:24>(v2792)
  t312 = extract<23:16>(v2792)
  t313 = extract<15:8>(v2792)
  t314 = extract<63:56>(v2931)
  t315 = extract<55:48>(v2931)
  t316 = extract<47:40>(v2931)
  t317 = extract<39:32>(v2931)
  t318 = extract<31:24>(v2931)
  t319 = extract<23:16>(v2931)
  t320 = extract<15:8>(v2931)
  t321 = extract<63:56>(v3110)
  t322 = extract<55:48>(v3110)
  t323 = extract<47:40>(v3110)
  t324 = extract<39:32>(v3110)
  t325 = extract<31:24>(v3110)
  t326 = extract<23:16>(v3110)
  t327 = extract<15:8>(v3110)
  t328 = extract<63:56>(v3221)
  t329 = extract<55:48>(v3221)
  t330 = extract<47:40>(v3221)
  t331 = extract<39:32>(v3221)
  t332 = extract<31:24>(v3221)
  t333 = extract<23:16>(v3221)
  t334 = extract<15:8>(v3221)
  t335 = extract<63:56>(v3166)
  t336 = extract<55:48>(v3166)
  t337 = extract<47:40>(v3166)
  t338 = extract<39:32>(v3166)
  t339 = extract<31:24>(v3166)
  t340 = extract<23:16>(v3166)
  t341 = extract<15:8>(v3166)
  t342 = extract<63:56>(v3496)
  t343 = extract<55:48>(v3496)
  t344 = extract<47:40>(v3496)
  t345 = extract<39:32>(v3496)
  t346 = extract<31:24>(v3496)
  t347 = extract<23:16>(v3496)
  t348 = extract<15:8>(v3496)
  t349 = (v3674 - v3681)
  t350 = (((v3612 == 1) ? 0x1 : 0x0) & 0x1)
  t351 = zext<?>(v3695)
  t352 = (extract<31:0>(v3693) & v3696)
  t353 = extract<63:56>(v3700)
  t354 = extract<55:48>(v3700)
  t355 = extract<47:40>(v3700)
  t356 = extract<39:32>(v3700)
  t357 = extract<31:24>(v3699)
  t358 = extract<23:16>(v3699)
  t359 = extract<15:8>(v3699)
  t360 = extract<63:56>(v3396)
  t361 = extract<55:48>(v3396)
  t362 = extract<47:40>(v3396)
  t363 = extract<39:32>(v3396)
  t364 = extract<31:24>(v3396)
  t365 = extract<23:16>(v3396)
  t366 = extract<15:8>(v3396)
  t367 = extract<63:56>(v3805)
  t368 = extract<55:48>(v3805)
  t369 = extract<47:40>(v3805)
  t370 = extract<39:32>(v3805)
  t371 = extract<31:24>(v3805)
  t372 = extract<23:16>(v3805)
  t373 = extract<15:8>(v3805)
  t374 = (v4005 - v4012)
  t375 = extract<63:56>(v4046)
  t376 = extract<55:48>(v4046)
  t377 = extract<47:40>(v4046)
  t378 = extract<39:32>(v4046)
  t379 = extract<31:24>(v4046)
  t380 = extract<23:16>(v4046)
  t381 = extract<15:8>(v4046)
  t382 = extract<63:56>(v4148)
  t383 = extract<55:48>(v4148)
  t384 = extract<47:40>(v4148)
  t385 = extract<39:32>(v4148)
  t386 = extract<31:24>(v4148)
  t387 = extract<23:16>(v4148)
  t388 = extract<15:8>(v4148)
  t389 = (((v4082 == 0) ? 0x1 : 0x0) & 0x94)
  t390 = zext<?>(v4175)
  t391 = extract<63:56>(v4194)
  t392 = extract<55:48>(v4194)
  t393 = extract<47:40>(v4194)
  t394 = extract<39:32>(v4194)
  t395 = extract<31:24>(v4194)
  t396 = extract<23:16>(v4194)
  t397 = extract<15:8>(v4194)
  t398 = extract<63:56>(v4587)
  t399 = extract<55:48>(v4587)
  t400 = extract<47:40>(v4587)
  t401 = extract<39:32>(v4587)
  t402 = extract<31:24>(v4587)
  t403 = extract<23:16>(v4587)
  t404 = extract<15:8>(v4587)
  t405 = extract<63:56>(v4602)
  t406 = extract<55:48>(v4602)
  t407 = extract<47:40>(v4602)
  t408 = extract<39:32>(v4602)
  t409 = extract<31:24>(v4602)
  t410 = extract<23:16>(v4602)
  t411 = extract<15:8>(v4602)
  t412 = extract<63:56>(v5278)
  t413 = extract<55:48>(v5278)
  t414 = extract<47:40>(v5278)
  t415 = extract<39:32>(v5278)
  t416 = extract<31:24>(v5278)
  t417 = extract<23:16>(v5278)
  t418 = extract<15:8>(v5278)
  t419 = (0x1 & ((v5850 == 1) ? 0x1 : 0x0))
  t420 = zext<?>(v5861)
  t421 = (extract<31:0>(v5907) & v5862)
  t422 = extract<63:56>(v6030)
  t423 = extract<55:48>(v6030)
  t424 = extract<47:40>(v6030)
  t425 = extract<39:32>(v6030)
  t426 = extract<31:24>(v6030)
  t427 = extract<23:16>(v6030)
  t428 = extract<15:8>(v6030)
  t429 = extract<63:56>(v6248)
  t430 = extract<55:48>(v6248)
  t431 = extract<47:40>(v6248)
  t432 = extract<39:32>(v6248)
  t433 = extract<31:24>(v6248)
  t434 = extract<23:16>(v6248)
  t435 = extract<15:8>(v6248)
  t436 = extract<63:56>(v6602)
  t437 = extract<55:48>(v6602)
  t438 = extract<47:40>(v6602)
  t439 = extract<39:32>(v6602)
  t440 = extract<31:24>(v6602)
  t441 = extract<23:16>(v6602)
  t442 = extract<15:8>(v6602)
  t443 = extract<63:56>(v6592)
  t444 = extract<55:48>(v6592)
  t445 = extract<47:40>(v6592)
  t446 = extract<39:32>(v6592)
  t447 = extract<31:24>(v6592)
  t448 = extract<23:16>(v6592)
  t449 = extract<15:8>(v6592)
  t450 = extract<63:56>(v6626)
  t451 = extract<55:48>(v6626)
  t452 = extract<47:40>(v6626)
  t453 = extract<39:32>(v6626)
  t454 = extract<31:24>(v6626)
  t455 = extract<23:16>(v6626)
  t456 = extract<15:8>(v6626)
  t457 = extract<63:56>(v6715)
  t458 = extract<55:48>(v6715)
  t459 = extract<47:40>(v6715)
  t460 = extract<39:32>(v6715)
  t461 = extract<31:24>(v6715)
  t462 = extract<23:16>(v6715)
  t463 = extract<15:8>(v6715)
  t464 = extract<63:56>(v6734)
  t465 = extract<55:48>(v6734)
  t466 = extract<47:40>(v6734)
  t467 = extract<39:32>(v6734)
  t468 = extract<31:24>(v6734)
  t469 = extract<23:16>(v6734)
  t470 = extract<15:8>(v6734)
  t471 = extract<63:56>(v6841)
  t472 = extract<55:48>(v6841)
  t473 = extract<47:40>(v6841)
  t474 = extract<39:32>(v6841)
  t475 = extract<31:24>(v6841)
  t476 = extract<23:16>(v6841)
  t477 = extract<15:8>(v6841)
  t478 = extract<7:0>(v7088)
  t479 = (0x2 * extract<7:0>(v7088))
  t480 = (0x3 * extract<7:0>(v7088))
  t481 = (0x4 * extract<7:0>(v7088))
  t482 = (0x5 * extract<7:0>(v7088))
  t483 = (0x6 * extract<7:0>(v7088))
  t484 = (0x7 * extract<7:0>(v7088))
  t485 = (0x8 * extract<7:0>(v7088))
  t486 = (0x9 * extract<7:0>(v7088))
  t487 = (0xa * extract<7:0>(v7088))
  t488 = (0xb * extract<7:0>(v7088))
  t489 = (0xc * extract<7:0>(v7088))
  t490 = (0xd * extract<7:0>(v7088))
  t491 = (0xe * extract<7:0>(v7088))
  t492 = (0xf * extract<7:0>(v7088))
  t493 = (0x10 * extract<7:0>(v7088))
  t494 = (0x11 * extract<7:0>(v7088))
  t495 = (0x12 * extract<7:0>(v7088))
  t496 = (0x13 * extract<7:0>(v7088))
  t497 = (0x14 * extract<7:0>(v7088))
  t498 = (0x15 * extract<7:0>(v7088))
  t499 = (0x16 * extract<7:0>(v7088))
  t500 = (0x17 * extract<7:0>(v7088))
  t501 = (0x18 * extract<7:0>(v7088))
  t502 = (0x19 * extract<7:0>(v7088))
  t503 = (0x1a * extract<7:0>(v7088))
  t504 = (0x1b * extract<7:0>(v7088))
  t505 = (0x1c * extract<7:0>(v7088))
  t506 = (0x1d * extract<7:0>(v7088))
  t507 = (0x1e * extract<7:0>(v7088))
  t508 = (0x1f * extract<7:0>(v7088))
  t509 = (0x20 * extract<7:0>(v7088))
  t510 = (0x21 * extract<7:0>(v7088))
  t511 = (0x22 * extract<7:0>(v7088))
  t512 = (0x23 * extract<7:0>(v7088))
  t513 = (0x24 * extract<7:0>(v7088))
  t514 = (0x25 * extract<7:0>(v7088))
  t515 = (0x26 * extract<7:0>(v7088))
  t516 = (0x27 * extract<7:0>(v7088))
  t517 = (0x28 * extract<7:0>(v7088))
  t518 = (0x29 * extract<7:0>(v7088))
  t519 = (0x2a * extract<7:0>(v7088))
  t520 = (0x2b * extract<7:0>(v7088))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412a921d: mov rax, qword ptr [r12]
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

    // 0x14152192f: add rsi, rax
    rsi = v2899;

    // 0x141521966: mov r11, rcx
    r11 = v2990;

    // 0x141521994: mov r8, r9
    r8 = v2876;

    // 0x141521997: xor r8, rdi
    r8 = t4;

    // 0x14152199a: imul r8, rdi
    r8 = t5;

    // 0x14152199e: mov rcx, r8
    rcx = v3043;

    // 0x1415219a1: shr rcx, 0x3c
    rcx = t6;

    // 0x1415219a5: mov r10, r8
    r10 = v3043;

    // 0x1415219a8: shr r10, 0x20
    r10 = t7;

    // 0x1415219ac: shr r10, cl
    r10 = t8;

    // 0x1415219af: imul rax, r11
    rax = v3024;

    // 0x1415219ba: xor r10, r8
    r10 = t9;

    // 0x1415219bd: imul r10, rdi
    r10 = t10;

    // 0x1415219cb: mov rdi, r9
    rdi = v2876;

    // 0x1415219ce: mov rbx, r9
    rbx = v2876;

    // 0x1415219d1: xor rdi, rsi
    rdi = t11;

    // 0x1415219d4: imul rdi, rsi
    rdi = t12;

    // 0x1415219d8: mov rcx, rdi
    rcx = v3119;

    // 0x1415219db: shr rcx, 0x3c
    rcx = t13;

    // 0x1415219df: mov r8, rdi
    r8 = v3119;

    // 0x1415219e2: shr r8, 0x20
    r8 = t14;

    // 0x1415219e6: shr r8, cl
    r8 = t15;

    // 0x1415219e9: xor r8, rdi
    r8 = t16;

    // 0x1415219ec: imul r8, rsi
    r8 = t17;

    // 0x1415219f0: xor r8, r10
    r8 = t18;

    // 0x1415219f3: mov r11, r10
    r11 = v3102;

    // 0x141521a00: mov r10, rbx
    r10 = v3110;

    // 0x141521a07: xor r10, r9
    r10 = t19;

    // 0x141521a0a: imul r10, r9
    r10 = t20;

    // 0x141521a0e: mov rcx, r10
    rcx = v3190;

    // 0x141521a11: shr rcx, 0x3c
    rcx = t21;

    // 0x141521a15: mov rsi, r10
    rsi = v3190;

    // 0x141521a18: shr rsi, 0x20
    rsi = t22;

    // 0x141521a1c: shr rsi, cl
    rsi = t23;

    // 0x141521a29: xor rcx, r8
    rcx = t24;

    // 0x141521a30: xor rsi, r10
    rsi = t25;

    // 0x141521a33: imul rsi, r9
    rsi = t26;

    // 0x141521a37: xor rsi, r11
    rsi = t27;

    // 0x141521a4b: mov r9, rbx
    r9 = v3110;

    // 0x141521a4e: xor r9, r8
    r9 = t28;

    // 0x141521a51: imul r9, r8
    r9 = t29;

    // 0x141521a55: mov rcx, r9
    rcx = v3279;

    // 0x141521a58: shr rcx, 0x3c
    rcx = t30;

    // 0x141521a5c: mov r10, r9
    r10 = v3279;

    // 0x141521a5f: shr r10, 0x20
    r10 = t31;

    // 0x141521a63: shr r10, cl
    r10 = t32;

    // 0x141521a70: xor rdx, rsi
    rdx = t33;

    // 0x141521a73: xor r10, r9
    r10 = t34;

    // 0x141521a76: imul r10, r8
    r10 = t35;

    // 0x141521a7e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141521a8d: xor r10, r11
    r10 = t36;

    // 0x141521a9c: xor rdi, r10
    rdi = t37;

    // 0x141521a9f: sete al
    rax = t38;

    // 0x141521aa9: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x141521ab8: mov r11, r12
    r11 = v3396;

    // 0x141521abb: xor r11, r10
    r11 = t39;

    // 0x141521abe: imul r11, r10
    r11 = t40;

    // 0x141521ac2: mov rcx, r11
    rcx = v3409;

    // 0x141521ac5: shr rcx, 0x3c
    rcx = t41;

    // 0x141521ac9: mov r9, r11
    r9 = v3409;

    // 0x141521acc: shr r9, 0x20
    r9 = t42;

    // 0x141521ad0: shr r9, cl
    r9 = t43;

    // 0x141521add: mov r14, r12
    r14 = v3396;

    // 0x141521ae0: xor r14, rbx
    r14 = t44;

    // 0x141521ae3: imul r14, rbx
    r14 = t45;

    // 0x141521ae7: mov rcx, r14
    rcx = v3449;

    // 0x141521aea: shr rcx, 0x3c
    rcx = t46;

    // 0x141521aee: mov rsi, r14
    rsi = v3449;

    // 0x141521af1: shr rsi, 0x20
    rsi = t47;

    // 0x141521af5: shr rsi, cl
    rsi = t48;

    // 0x141521af8: xor r9, r11
    r9 = t49;

    // 0x141521afb: imul r9, r10
    r9 = t50;

    // 0x141521aff: xor rsi, r14
    rsi = t51;

    // 0x141521b02: imul rsi, rbx
    rsi = t52;

    // 0x141521b06: xor r9, rsi
    r9 = t53;

    // 0x141521b13: xor r10, r9
    r10 = t54;

    // 0x141521b20: mov r11, r12
    r11 = v3396;

    // 0x141521b23: xor r11, r9
    r11 = t55;

    // 0x141521b26: imul r11, r9
    r11 = t56;

    // 0x141521b2a: mov rcx, r11
    rcx = v3527;

    // 0x141521b2d: shr rcx, 0x3c
    rcx = t57;

    // 0x141521b31: mov rbx, r11
    rbx = v3527;

    // 0x141521b34: shr rbx, 0x20
    rbx = t58;

    // 0x141521b38: shr rbx, cl
    rbx = t59;

    // 0x141521b3b: xor rbx, r11
    rbx = t60;

    // 0x141521b3e: imul rbx, r9
    rbx = t61;

    // 0x141521b42: xor rbx, rsi
    rbx = t62;

    // 0x141521b56: xor rcx, rbx
    rcx = t63;

    // 0x141521b59: mov rax, qword ptr [rbp - 8]
    rax = v2863;

    // 0x141521b60: mov rbx, r13
    rbx = v2805;

    // 0x141521b66: or rcx, r10
    rcx = t64;

    // 0x141521b69: sete r9b
    r9 = t65;

    // 0x141521b77: mov r11, r12
    r11 = v3396;

    // 0x141521b7a: xor r11, r10
    r11 = t66;

    // 0x141521b7d: imul r11, r10
    r11 = t67;

    // 0x141521b81: mov rcx, r11
    rcx = v3627;

    // 0x141521b84: shr rcx, 0x3c
    rcx = t68;

    // 0x141521b88: mov r14, r11
    r14 = v3627;

    // 0x141521b8b: shr r14, 0x20
    r14 = t69;

    // 0x141521b8f: shr r14, cl
    r14 = t70;

    // 0x141521b92: xor r14, r11
    r14 = t71;

    // 0x141521b95: imul r14, r10
    r14 = t72;

    // 0x141521b99: and r9b, al
    r9 = t73;

    // 0x141521b9c: xor r14, rsi
    r14 = t74;

    // 0x141521bb2: sete r13b
    r13 = t75;

    // 0x141521bb6: movzx ecx, r9b
    rcx = t76;

    // 0x141521bba: and r13d, ecx
    r13 = t77;

    // 0x141521bcb: mov r10, r12
    r10 = v3396;

    // 0x141521bce: xor r10, r9
    r10 = t78;

    // 0x141521bd1: imul r10, r9
    r10 = t79;

    // 0x141521bd5: mov rcx, r10
    rcx = v3729;

    // 0x141521bd8: shr rcx, 0x3c
    rcx = t80;

    // 0x141521bdc: mov rax, r10
    rax = v3729;

    // 0x141521bdf: shr rax, 0x20
    rax = t81;

    // 0x141521be3: shr rax, cl
    rax = t82;

    // 0x141521bf0: mov r14, r12
    r14 = v3396;

    // 0x141521bf3: xor r14, r11
    r14 = t83;

    // 0x141521bf6: imul r14, r11
    r14 = t84;

    // 0x141521bfa: mov rcx, r14
    rcx = v3769;

    // 0x141521bfd: shr rcx, 0x3c
    rcx = t85;

    // 0x141521c01: mov r15, r14
    r15 = v3769;

    // 0x141521c04: shr r15, 0x20
    r15 = t86;

    // 0x141521c08: shr r15, cl
    r15 = t87;

    // 0x141521c0b: xor rax, r10
    rax = t88;

    // 0x141521c0e: imul rax, r9
    rax = t89;

    // 0x141521c12: xor r15, r14
    r15 = t90;

    // 0x141521c15: imul r15, r11
    r15 = t91;

    // 0x141521c19: xor r15, rax
    r15 = t92;

    // 0x141521c26: xor r10, r15
    r10 = t93;

    // 0x141521c3a: mov r11, r12
    r11 = v3396;

    // 0x141521c3d: xor r11, r9
    r11 = t94;

    // 0x141521c40: imul r11, r9
    r11 = t95;

    // 0x141521c44: mov rcx, r11
    rcx = v3858;

    // 0x141521c47: shr rcx, 0x3c
    rcx = t96;

    // 0x141521c4b: mov r14, r11
    r14 = v3858;

    // 0x141521c4e: shr r14, 0x20
    r14 = t97;

    // 0x141521c52: shr r14, cl
    r14 = t98;

    // 0x141521c55: xor r14, r11
    r14 = t99;

    // 0x141521c58: imul r14, r9
    r14 = t100;

    // 0x141521c5c: xor r14, rax
    r14 = t101;

    // 0x141521c70: xor rcx, r14
    rcx = t102;

    // 0x141521c73: mov rsi, rbx
    rsi = v3598;

    // 0x141521c79: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2833;

    // 0x141521c80: or rcx, r10
    rcx = t103;

    // 0x141521c83: sete r10b
    r10 = t104;

    // 0x141521c91: mov r14, r12
    r14 = v3396;

    // 0x141521c94: xor r14, r11
    r14 = t105;

    // 0x141521c97: imul r14, r11
    r14 = t106;

    // 0x141521c9b: mov rcx, r14
    rcx = v3958;

    // 0x141521c9e: shr rcx, 0x3c
    rcx = t107;

    // 0x141521ca2: mov r15, r14
    r15 = v3958;

    // 0x141521ca5: shr r15, 0x20
    r15 = t108;

    // 0x141521ca9: shr r15, cl
    r15 = t109;

    // 0x141521cac: xor r15, r14
    r15 = t110;

    // 0x141521caf: imul r15, r11
    r15 = t111;

    // 0x141521cb3: and r10b, bl
    r10 = t112;

    // 0x141521cb6: xor r15, rax
    r15 = t113;

    // 0x141521ccc: sete r11b
    r11 = t114;

    // 0x141521cdb: or rdx, qword ptr [rbp - 0x38]
    rdx = t115;

    // 0x141521cea: mov al, byte ptr [rbp - 0x20]
    rax = t116;

    // 0x141521cef: or rdi, rdx
    rdi = t117;

    // 0x141521cf2: setne dil
    rdi = t118;

    // 0x141521cf6: or dil, al
    rdi = t118;

    // 0x141521cf9: and dil, cl
    rdi = t119;

    // 0x141521d04: mov rdx, r11
    rdx = v4028;

    // 0x141521d07: or rdx, rcx
    rdx = v4100;

    // 0x141521d19: mov r8, rcx
    r8 = v4133;

    // 0x141521d1c: or r8, r13
    r8 = t120;

    // 0x141521d26: mov rcx, rdx
    rcx = v4115;

    // 0x141521d29: or rcx, r8
    rcx = v4148;

    // 0x141521d2c: movzx edx, dil
    rdx = t121;

    // 0x141521d30: or rcx, rdx
    rcx = t122;

    // 0x141521d3d: imul rdx, rcx
    rdx = t123;

    // 0x141521d4b: add rax, rdx
    rax = t124;

    // 0x141521d5c: imul rdx, rcx
    rdx = t125;

    // 0x141521d6a: add rcx, rdx
    rcx = t126;

    // 0x141521d6d: mov r14, rcx
    r14 = v4221;

    // 0x141521d7d: mov rax, qword ptr [rbp - 0x10]
    rax = v3076;

    // 0x141521d84: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x141521da2: mov rdx, rsi
    rdx = v3925;

    // 0x141521da8: imul r13, qword ptr [rbp - 8]
    r13 = v4254;

    // 0x141521dc5: add r13, rax
    r13 = v4303;

    // 0x141521df6: imul rcx, qword ptr [rbp - 0x18]
    rcx = v4362;

    // 0x141521dfb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141521e14: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141521e21: mov r10, r15
    r10 = v4414;

    // 0x141521e27: mov r11, r15
    r11 = v4414;

    // 0x141521e38: mov rcx, rdi
    rcx = v4443;

    // 0x141521e46: add rcx, rdx
    rcx = v4456;

    // 0x141521e50: mov r8, r9
    r8 = v4468;

    // 0x141521e57: add r8, rcx
    r8 = v4460;

    // 0x141521e6f: add rax, r8
    rax = v4506;

    // 0x141521e72: mov rsi, rax
    rsi = v4508;

    // 0x141521e75: sub rax, rbx
    rax = v4508;

    // 0x141521e94: mov r10, r15
    r10 = v4414;

    // 0x141521ea5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4194;

    // 0x141521ea9: imul r9, qword ptr [r12 + 0x30]
    r9 = t127;

    // 0x141521eb3: imul r14, qword ptr [r12 + 0x170]
    r14 = t128;

    // 0x141521ec6: mov r9, rcx
    r9 = v4460;

    // 0x141521ed6: mov rdi, r8
    rdi = v4481;

    // 0x141521eec: mov r11, r8
    r11 = v4638;

    // 0x141521f48: mov rdi, r15
    rdi = v4414;

    // 0x141521f59: mov rax, rdi
    rax = v4824;

    // 0x141521f5f: mov r8, rax
    r8 = v4835;

    // 0x141521f66: imul r12, qword ptr [rbp - 8]
    r12 = v4842;

    // 0x141521f8f: mov rax, rcx
    rax = v4871;

    // 0x141521f95: mov r15, rax
    r15 = v4899;

    // 0x141521f98: mov rsi, rdx
    rsi = v4900;

    // 0x141521f9d: add r15, r8
    r15 = v4840;

    // 0x141521fce: mov rdx, r15
    rdx = v4916;

    // 0x141521fd5: mov rcx, r15
    rcx = v4916;

    // 0x14152201c: mov rax, r15
    rax = v4916;

    // 0x141522066: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2673;

    // 0x14152206a: mov r11, qword ptr [rdx]
    r11 = v2710;

    // 0x141522071: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x141522083: mov r8, qword ptr [rbp - 0x40]
    r8 = v2931;

    // 0x14152209b: mov rax, qword ptr [rbp - 8]
    rax = v5105;

    // 0x1415220d6: add rax, r14
    rax = v5414;

    // 0x1415220f1: mov r9, qword ptr [rbp - 0x30]
    r9 = v4414;

    // 0x1415220f5: mov rsi, r9
    rsi = v5445;

    // 0x1415220f8: xor rsi, rdx
    rsi = v5443;

    // 0x1415220ff: mov rcx, rsi
    rcx = v5456;

    // 0x141522106: mov rax, rsi
    rax = v5456;

    // 0x14152211d: mov r8, r9
    r8 = v5445;

    // 0x141522120: xor r8, rdi
    r8 = v5492;

    // 0x141522127: mov rcx, r8
    rcx = v5503;

    // 0x14152212e: mov rsi, r8
    rsi = v5503;

    // 0x141522143: mov r10, rsi
    r10 = v5543;

    // 0x141522150: mov rsi, r9
    rsi = v5445;

    // 0x141522153: mov rdi, r9
    rdi = v5445;

    // 0x141522156: xor rdi, rdx
    rdi = v5549;

    // 0x14152215d: mov rcx, rdi
    rcx = v5562;

    // 0x141522164: mov r9, rdi
    r9 = v5562;

    // 0x14152218f: mov rdi, rsi
    rdi = v5551;

    // 0x141522192: xor rdi, rdx
    rdi = v5618;

    // 0x141522199: mov rcx, rdi
    rcx = v5629;

    // 0x1415221a0: mov r9, rdi
    r9 = v5629;

    // 0x1415221d1: mov r12, r10
    r12 = v5685;

    // 0x1415221eb: mov r9, rsi
    r9 = v5551;

    // 0x1415221ee: xor r9, r8
    r9 = v5731;

    // 0x1415221f5: mov rcx, r9
    rcx = v5742;

    // 0x1415221fc: mov r10, r9
    r10 = v5742;

    // 0x14152222b: mov r13, qword ptr [rbp - 0x60]
    r13 = v4271;

    // 0x14152222f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2990;

    // 0x141522240: sub rdi, rdx
    rdi = v5830;

    // 0x141522243: imul rdi, r13
    rdi = v5832;

    // 0x14152224f: sete al
    rax = t129;

    // 0x141522252: and cl, al
    rcx = t130;

    // 0x141522254: movzx ebx, cl
    rbx = t131;

    // 0x141522261: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3110;

    // 0x141522265: xor rsi, r9
    rsi = t132;

    // 0x141522268: imul rsi, r9
    rsi = t133;

    // 0x14152226c: mov rcx, rsi
    rcx = v5876;

    // 0x14152226f: shr rcx, 0x3c
    rcx = t134;

    // 0x141522273: mov rax, rsi
    rax = v5876;

    // 0x141522276: mov r8, rsi
    r8 = v5876;

    // 0x141522279: shr rax, 0x20
    rax = t135;

    // 0x14152227d: shr rax, cl
    rax = t136;

    // 0x141522280: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3383;

    // 0x141522287: and esi, ebx
    rsi = t137;

    // 0x141522289: xor rax, r8
    rax = t138;

    // 0x14152228c: imul rax, r9
    rax = t139;

    // 0x141522290: xor rax, qword ptr [rbp - 0xc0]
    rax = t140;

    // 0x141522297: add rdi, rdx
    rdi = v5840;

    // 0x14152229a: mov rcx, rax
    rcx = v5928;

    // 0x14152229d: sub rcx, rdi
    rcx = t141;

    // 0x1415222aa: add rdx, rcx
    rdx = t142;

    // 0x1415222ad: imul rdx, rsi
    rdx = t143;

    // 0x1415222b1: mov rbx, rsi
    rbx = v5910;

    // 0x1415222b4: add rdx, rdi
    rdx = t144;

    // 0x1415222c1: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3396;

    // 0x1415222c8: mov r9, rsi
    r9 = v5979;

    // 0x1415222cb: xor r9, rdi
    r9 = t145;

    // 0x1415222ce: imul r9, rdi
    r9 = t146;

    // 0x1415222d2: mov rcx, r9
    rcx = v5990;

    // 0x1415222d5: shr rcx, 0x3c
    rcx = t147;

    // 0x1415222d9: mov r8, r9
    r8 = v5990;

    // 0x1415222dc: shr r8, 0x20
    r8 = t148;

    // 0x1415222e0: shr r8, cl
    r8 = t149;

    // 0x1415222e3: xor r8, r9
    r8 = t150;

    // 0x1415222e6: imul r8, rdi
    r8 = t151;

    // 0x1415222ea: xor r8, qword ptr [rbp - 0xa8]
    r8 = t152;

    // 0x1415222ff: sub r9, rdx
    r9 = t153;

    // 0x141522302: imul r9, qword ptr [rbp - 0x38]
    r9 = v6050;

    // 0x141522307: mov rdi, r8
    rdi = v6030;

    // 0x14152230a: sub rdi, rdx
    rdi = t154;

    // 0x14152230d: sub rdi, r9
    rdi = t155;

    // 0x14152231a: xor rsi, r10
    rsi = t156;

    // 0x14152231d: imul rsi, r10
    rsi = t157;

    // 0x141522321: mov rcx, rsi
    rcx = v6089;

    // 0x141522324: shr rcx, 0x3c
    rcx = t158;

    // 0x141522328: mov r14, rsi
    r14 = v6089;

    // 0x14152232b: shr r14, 0x20
    r14 = t159;

    // 0x14152232f: shr r14, cl
    r14 = t160;

    // 0x14152233c: add rcx, rdi
    rcx = t161;

    // 0x14152233f: xor r14, rsi
    r14 = t162;

    // 0x141522342: imul r14, r10
    r14 = t163;

    // 0x141522346: xor r14, qword ptr [rbp - 0xa0]
    r14 = t164;

    // 0x14152234d: imul rcx, qword ptr [rbp - 0x70]
    rcx = t165;

    // 0x141522352: lea rsi, [r9 + rcx]
    rsi = t166;

    // 0x141522356: add rsi, rdx
    rsi = t167;

    // 0x141522359: mov r10, r14
    r10 = v6139;

    // 0x14152235c: sub r10, rdx
    r10 = t168;

    // 0x14152235f: sub r10, r9
    r10 = t169;

    // 0x141522362: sub r10, rcx
    r10 = t170;

    // 0x14152236f: sub rcx, rsi
    rcx = t171;

    // 0x141522377: sub r10, rcx
    r10 = v6178;

    // 0x141522384: add rdx, r10
    rdx = t172;

    // 0x141522387: add rsi, r11
    rsi = t173;

    // 0x14152238a: add rsi, rcx
    rsi = v6218;

    // 0x14152239c: add rsi, rcx
    rsi = t174;

    // 0x14152239f: add rsi, rdx
    rsi = v6240;

    // 0x1415223a6: sub rax, r12
    rax = t175;

    // 0x1415223b3: add r9, rax
    r9 = t176;

    // 0x1415223b6: imul r9, rbx
    r9 = t177;

    // 0x1415223d2: add rax, rdi
    rax = v6295;

    // 0x1415223d5: imul rax, r13
    rax = v6297;

    // 0x1415223ed: imul r11, rbx
    r11 = t178;

    // 0x1415223f1: or rbx, r13
    rbx = t179;

    // 0x1415223fe: mov r8, qword ptr [rbp - 0x60]
    r8 = v4271;

    // 0x141522405: mov r12, qword ptr [rbp - 0x80]
    r12 = v5278;

    // 0x141522409: sub r12, r10
    r12 = t180;

    // 0x141522416: add r12, rdx
    r12 = t181;

    // 0x141522438: add r10, r15
    r10 = v6353;

    // 0x14152244b: imul rcx, rbx
    rcx = t182;

    // 0x14152244f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5295;

    // 0x141522456: sub rsi, rcx
    rsi = t183;

    // 0x141522459: add rsi, rdx
    rsi = t184;

    // 0x141522469: mov rax, qword ptr [rbp - 0xe0]
    rax = v2792;

    // 0x141522470: sub rax, r10
    rax = t185;

    // 0x141522473: add rax, rdx
    rax = t186;

    // 0x141522476: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4148;

    // 0x14152247d: imul rsi, r8
    rsi = t187;

    // 0x141522481: sub rax, rcx
    rax = t188;

    // 0x141522484: sub rax, rsi
    rax = t189;

    // 0x141522491: add rdx, rax
    rdx = t190;

    // 0x141522494: add r15, rcx
    r15 = v6425;

    // 0x141522497: sub r12, r15
    r12 = t191;

    // 0x14152249a: add rcx, r10
    rcx = t192;

    // 0x14152249d: sub r12, rsi
    r12 = t193;

    // 0x1415224a0: add rcx, rsi
    rcx = t194;

    // 0x1415224a3: mov r15, qword ptr [rbp - 0x68]
    r15 = v4100;

    // 0x1415224ab: sub r12, rdx
    r12 = v6538;

    // 0x1415224ae: add rcx, rdx
    rcx = v6546;

    // 0x1415224bb: add rax, rcx
    rax = t195;

    // 0x1415224be: mov r10, qword ptr [rbp - 0x58]
    r10 = v4028;

    // 0x1415224c6: add rax, r12
    rax = v6578;

    // 0x1415224c9: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x1415224cd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6248;

    // 0x1415224da: mov rax, qword ptr [rbp - 0x20]
    rax = v4587;

    // 0x1415224e3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4414;

    // 0x141522507: add rax, rdx
    rax = v6639;

    // 0x14152250a: sub rcx, rdx
    rcx = v6653;

    // 0x14152250d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4794;

    // 0x141522514: add rdx, rcx
    rdx = v6673;

    // 0x141522517: imul rdx, r8
    rdx = t196;

    // 0x14152251b: add rax, rdx
    rax = v6683;

    // 0x14152251e: sub rcx, rdx
    rcx = t197;

    // 0x141522521: add rcx, qword ptr [rbp - 8]
    rcx = t198;

    // 0x14152252d: add rcx, rax
    rcx = v6687;

    // 0x141522538: mov rax, qword ptr [rbp - 0xb0]
    rax = v4602;

    // 0x141522547: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5685;

    // 0x14152254b: lea rax, [rsi + r9]
    rax = t199;

    // 0x14152254f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6030;

    // 0x141522553: sub rdx, rax
    rdx = t200;

    // 0x141522560: add rcx, rdx
    rcx = t201;

    // 0x141522563: sub r14, rax
    r14 = t202;

    // 0x141522566: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3700;

    // 0x14152256a: imul rcx, rdx
    rcx = t203;

    // 0x14152256e: sub r14, rcx
    r14 = t204;

    // 0x14152257b: add rax, r14
    rax = t205;

    // 0x141522582: add rsi, r9
    rsi = t206;

    // 0x141522585: add rsi, rcx
    rsi = t207;

    // 0x141522592: add rcx, rsi
    rcx = t208;

    // 0x141522599: add rcx, rax
    rcx = v6829;

    // 0x1415225a4: sub rdi, r11
    rdi = t209;

    // 0x1415225b1: add r9, rdi
    r9 = t210;

    // 0x1415225b4: imul r9, qword ptr [rbp - 0x38]
    r9 = v6870;

    // 0x1415225b9: sub rdi, r9
    rdi = t211;

    // 0x1415225c6: add rax, rdi
    rax = t212;

    // 0x1415225c9: imul rax, rdx
    rax = t213;

    // 0x1415225cd: sub rdi, rax
    rdi = t214;

    // 0x1415225da: add rcx, rdi
    rcx = t215;

    // 0x1415225e1: sub rdi, rcx
    rdi = v6904;

    // 0x1415225ee: add rdx, rdi
    rdx = t216;

    // 0x1415225f1: add rdx, 0x144eb
    rdx = t217;

    // 0x1415225fc: add r13, qword ptr [rbp - 0xd0]
    r13 = v4374;

    // 0x141522607: add r13, r11
    r13 = t218;

    // 0x14152260a: add r13, r9
    r13 = t219;

    // 0x14152260d: add r13, rax
    r13 = t220;

    // 0x141522610: add r13, rcx
    r13 = v6988;

    // 0x141522613: add r13, rdx
    r13 = v6996;

    // 0x141522620: add rax, r13
    rax = t221;

    // 0x141522623: add rax, qword ptr [rbp - 0x18]
    rax = t222;

    // 0x14152262e: pop rbp
    rbp = v2057;

    // 0x1403e4afd: mov rsp, r12
    rsp = v6600;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6592;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6626;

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
    rax = v6715;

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
    rdx = v6734;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e4b0d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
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
    *(uint8_t*)0x7fff001fee77 = t230;
    *(uint8_t*)0x7fff001fee76 = t231;
    *(uint8_t*)0x7fff001fee75 = t232;
    *(uint8_t*)0x7fff001fee74 = t233;
    *(uint8_t*)0x7fff001fee73 = t234;
    *(uint8_t*)0x7fff001fee72 = t235;
    *(uint8_t*)0x7fff001fee71 = t236;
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
    *(uint8_t*)0x7fff001fee97 = t237;
    *(uint8_t*)0x7fff001fee96 = t238;
    *(uint8_t*)0x7fff001fee95 = t239;
    *(uint8_t*)0x7fff001fee94 = t240;
    *(uint8_t*)0x7fff001fee93 = t241;
    *(uint8_t*)0x7fff001fee92 = t242;
    *(uint8_t*)0x7fff001fee91 = t243;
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
    *(uint8_t*)0x7fff001feecf = t244;
    *(uint8_t*)0x7fff001feece = t245;
    *(uint8_t*)0x7fff001feecd = t246;
    *(uint8_t*)0x7fff001feecc = t247;
    *(uint8_t*)0x7fff001feecb = t248;
    *(uint8_t*)0x7fff001feeca = t249;
    *(uint8_t*)0x7fff001feec9 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001fef2f = t258;
    *(uint8_t*)0x7fff001fef2e = t259;
    *(uint8_t*)0x7fff001fef2d = t260;
    *(uint8_t*)0x7fff001fef2c = t261;
    *(uint8_t*)0x7fff001fef2b = t262;
    *(uint8_t*)0x7fff001fef2a = t263;
    *(uint8_t*)0x7fff001fef29 = t264;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t265;
    *(uint8_t*)0x7fff001fef3e = t266;
    *(uint8_t*)0x7fff001fef3d = t267;
    *(uint8_t*)0x7fff001fef3c = t268;
    *(uint8_t*)0x7fff001fef3b = t269;
    *(uint8_t*)0x7fff001fef3a = t270;
    *(uint8_t*)0x7fff001fef39 = t271;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t272;
    *(uint8_t*)0x7fff001fef46 = t273;
    *(uint8_t*)0x7fff001fef45 = t274;
    *(uint8_t*)0x7fff001fef44 = t275;
    *(uint8_t*)0x7fff001fef43 = t276;
    *(uint8_t*)0x7fff001fef42 = t277;
    *(uint8_t*)0x7fff001fef41 = t278;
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
    *(uint8_t*)0x7fff001fef67 = t279;
    *(uint8_t*)0x7fff001fef66 = t280;
    *(uint8_t*)0x7fff001fef65 = t281;
    *(uint8_t*)0x7fff001fef64 = t282;
    *(uint8_t*)0x7fff001fef63 = t283;
    *(uint8_t*)0x7fff001fef62 = t284;
    *(uint8_t*)0x7fff001fef61 = t285;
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
    *(uint8_t*)0x7fff001fef97 = t286;
    *(uint8_t*)0x7fff001fef96 = t287;
    *(uint8_t*)0x7fff001fef95 = t288;
    *(uint8_t*)0x7fff001fef94 = t289;
    *(uint8_t*)0x7fff001fef93 = t290;
    *(uint8_t*)0x7fff001fef92 = t291;
    *(uint8_t*)0x7fff001fef91 = t292;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t293;
    *(uint8_t*)0x7fff001fef9e = t294;
    *(uint8_t*)0x7fff001fef9d = t295;
    *(uint8_t*)0x7fff001fef9c = t296;
    *(uint8_t*)0x7fff001fef9b = t297;
    *(uint8_t*)0x7fff001fef9a = t298;
    *(uint8_t*)0x7fff001fef99 = t299;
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
    *(uint8_t*)0x7fff001fefb7 = t300;
    *(uint8_t*)0x7fff001fefb6 = t301;
    *(uint8_t*)0x7fff001fefb5 = t302;
    *(uint8_t*)0x7fff001fefb4 = t303;
    *(uint8_t*)0x7fff001fefb3 = t304;
    *(uint8_t*)0x7fff001fefb2 = t305;
    *(uint8_t*)0x7fff001fefb1 = t306;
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

    // 0x1404492d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412a922e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412a923f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141521895: push rbp
    *(uint8_t*)0x7fff001fee37 = t279;
    *(uint8_t*)0x7fff001fee36 = t280;
    *(uint8_t*)0x7fff001fee35 = t281;
    *(uint8_t*)0x7fff001fee34 = t282;
    *(uint8_t*)0x7fff001fee33 = t283;
    *(uint8_t*)0x7fff001fee32 = t284;
    *(uint8_t*)0x7fff001fee31 = t285;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415218a8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t307;
    *(uint8_t*)0x7fff001fed56 = t308;
    *(uint8_t*)0x7fff001fed55 = t309;
    *(uint8_t*)0x7fff001fed54 = t310;
    *(uint8_t*)0x7fff001fed53 = t311;
    *(uint8_t*)0x7fff001fed52 = t312;
    *(uint8_t*)0x7fff001fed51 = t313;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x1415218d0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xefd81403cc4fa6a4;

    // 0x1415218d7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1415218e8: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2147f17f5387d764;

    // 0x1415218ef: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2863;

    // 0x141521905: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2147f17f5387d763;

    // 0x141521932: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t314;
    *(uint8_t*)0x7fff001fedf6 = t315;
    *(uint8_t*)0x7fff001fedf5 = t316;
    *(uint8_t*)0x7fff001fedf4 = t317;
    *(uint8_t*)0x7fff001fedf3 = t318;
    *(uint8_t*)0x7fff001fedf2 = t319;
    *(uint8_t*)0x7fff001fedf1 = t320;
    *(uint64_t*)0x7fff001fedf0 = v2931;

    // 0x14152194d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5310763905bc78ef;

    // 0x141521960: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5310763905bc78f0;

    // 0x141521969: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x1415219b6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x141521a03: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v3110;

    // 0x141521a2c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t328;
    *(uint8_t*)0x7fff001fedfe = t329;
    *(uint8_t*)0x7fff001fedfd = t330;
    *(uint8_t*)0x7fff001fedfc = t331;
    *(uint8_t*)0x7fff001fedfb = t332;
    *(uint8_t*)0x7fff001fedfa = t333;
    *(uint8_t*)0x7fff001fedf9 = t334;
    *(uint64_t*)0x7fff001fedf8 = v3221;

    // 0x141521a3a: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t335;
    *(uint8_t*)0x7fff001fed76 = t336;
    *(uint8_t*)0x7fff001fed75 = t337;
    *(uint8_t*)0x7fff001fed74 = t338;
    *(uint8_t*)0x7fff001fed73 = t339;
    *(uint8_t*)0x7fff001fed72 = t340;
    *(uint8_t*)0x7fff001fed71 = t341;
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
    *(uint8_t*)0x7fff001fed8f = t342;
    *(uint8_t*)0x7fff001fed8e = t343;
    *(uint8_t*)0x7fff001fed8d = t344;
    *(uint8_t*)0x7fff001fed8c = t345;
    *(uint8_t*)0x7fff001fed8b = t346;
    *(uint8_t*)0x7fff001fed8a = t347;
    *(uint8_t*)0x7fff001fed89 = t348;
    *(uint64_t*)0x7fff001fed88 = v3496;

    // 0x141521ba9: cmp r14, rcx
    *(bytes<0>*)<sym> = t349;

    // 0x141521bb6: movzx ecx, r9b
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x141521bba: and r13d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x141521bbd: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = t353;
    *(uint8_t*)0x7fff001fedc6 = t354;
    *(uint8_t*)0x7fff001fedc5 = t355;
    *(uint8_t*)0x7fff001fedc4 = t356;
    *(uint8_t*)0x7fff001fedc3 = t357;
    *(uint8_t*)0x7fff001fedc2 = t358;
    *(uint8_t*)0x7fff001fedc1 = t359;
    *(uint64_t*)0x7fff001fedc0 = v3700;

    // 0x141521c33: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v3396;

    // 0x141521c5f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t367;
    *(uint8_t*)0x7fff001fed96 = t368;
    *(uint8_t*)0x7fff001fed95 = t369;
    *(uint8_t*)0x7fff001fed94 = t370;
    *(uint8_t*)0x7fff001fed93 = t371;
    *(uint8_t*)0x7fff001fed92 = t372;
    *(uint8_t*)0x7fff001fed91 = t373;
    *(uint64_t*)0x7fff001fed90 = v3805;

    // 0x141521cc3: cmp r15, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x141521cd7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4028;

    // 0x141521cdf: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t375;
    *(uint8_t*)0x7fff001fedae = t376;
    *(uint8_t*)0x7fff001fedad = t377;
    *(uint8_t*)0x7fff001fedac = t378;
    *(uint8_t*)0x7fff001fedab = t379;
    *(uint8_t*)0x7fff001fedaa = t380;
    *(uint8_t*)0x7fff001feda9 = t381;
    *(uint64_t*)0x7fff001feda8 = v4046;

    // 0x141521d00: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4100;

    // 0x141521d0a: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4115;

    // 0x141521d15: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4133;

    // 0x141521d1f: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t382;
    *(uint8_t*)0x7fff001fed6e = t383;
    *(uint8_t*)0x7fff001fed6d = t384;
    *(uint8_t*)0x7fff001fed6c = t385;
    *(uint8_t*)0x7fff001fed6b = t386;
    *(uint8_t*)0x7fff001fed6a = t387;
    *(uint8_t*)0x7fff001fed69 = t388;
    *(uint64_t*)0x7fff001fed68 = v4148;

    // 0x141521d2c: movzx edx, dil
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x141521d4e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t391;
    *(uint8_t*)0x7fff001fee16 = t392;
    *(uint8_t*)0x7fff001fee15 = t393;
    *(uint8_t*)0x7fff001fee14 = t394;
    *(uint8_t*)0x7fff001fee13 = t395;
    *(uint8_t*)0x7fff001fee12 = t396;
    *(uint8_t*)0x7fff001fee11 = t397;
    *(uint64_t*)0x7fff001fee10 = v4194;

    // 0x141521dd2: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xc9;
    *(uint8_t*)0x7fff001fedd6 = 0x86;
    *(uint8_t*)0x7fff001fedd5 = 0x3a;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint8_t*)0x7fff001fedd3 = 0xda;
    *(uint8_t*)0x7fff001fedd2 = 0xa8;
    *(uint8_t*)0x7fff001fedd1 = 0xc9;
    *(uint64_t*)0x7fff001fedd0 = v4271;

    // 0x141521e03: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4374;

    // 0x141521e10: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4395;

    // 0x141521eaf: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t398;
    *(uint8_t*)0x7fff001fee16 = t399;
    *(uint8_t*)0x7fff001fee15 = t400;
    *(uint8_t*)0x7fff001fee14 = t401;
    *(uint8_t*)0x7fff001fee13 = t402;
    *(uint8_t*)0x7fff001fee12 = t403;
    *(uint8_t*)0x7fff001fee11 = t404;
    *(uint64_t*)0x7fff001fee10 = v4587;

    // 0x141521ebc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t405;
    *(uint8_t*)0x7fff001fed86 = t406;
    *(uint8_t*)0x7fff001fed85 = t407;
    *(uint8_t*)0x7fff001fed84 = t408;
    *(uint8_t*)0x7fff001fed83 = t409;
    *(uint8_t*)0x7fff001fed82 = t410;
    *(uint8_t*)0x7fff001fed81 = t411;
    *(uint64_t*)0x7fff001fed80 = v4602;

    // 0x141521ef5: cmp rdx, r9
    *(bytes<0>*)<sym> = v4456;

    // 0x141521efb: cmp r8, r9
    *(bytes<0>*)<sym> = v4638;

    // 0x141521f16: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4654;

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
    *(uint64_t*)0x7fff001fed98 = v4794;

    // 0x141521f75: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4414;

    // 0x141521fe4: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141521fed: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141522015: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5105;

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
    *(uint64_t*)0x7fff001fedb8 = v5265;

    // 0x141522075: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t412;
    *(uint8_t*)0x7fff001fedb6 = t413;
    *(uint8_t*)0x7fff001fedb5 = t414;
    *(uint8_t*)0x7fff001fedb4 = t415;
    *(uint8_t*)0x7fff001fedb3 = t416;
    *(uint8_t*)0x7fff001fedb2 = t417;
    *(uint8_t*)0x7fff001fedb1 = t418;
    *(uint64_t*)0x7fff001fedb0 = v5278;

    // 0x14152208b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5295;

    // 0x1415220b6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x2;
    *(uint8_t*)0x7fff001fee2e = 0x10;
    *(uint8_t*)0x7fff001fee2d = 0x1b;
    *(uint8_t*)0x7fff001fee2c = 0x73;
    *(uint8_t*)0x7fff001fee2b = 0xc4;
    *(uint8_t*)0x7fff001fee2a = 0x9d;
    *(uint8_t*)0x7fff001fee29 = 0x53;
    *(uint64_t*)0x7fff001fee28 = v5366;

    // 0x1415220e3: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v5422;

    // 0x1415221d4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x47;
    *(uint8_t*)0x7fff001fee26 = 0x31;
    *(uint8_t*)0x7fff001fee25 = 0xde;
    *(uint8_t*)0x7fff001fee24 = 0x60;
    *(uint8_t*)0x7fff001fee23 = 0x3e;
    *(uint8_t*)0x7fff001fee22 = 0x95;
    *(uint8_t*)0x7fff001fee21 = 0xa4;
    *(uint64_t*)0x7fff001fee20 = v5685;

    // 0x14152221d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe5fc3e8fef56873d;

    // 0x141522247: cmp qword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v4046;

    // 0x141522254: movzx ebx, cl
    *(bytes<0>*)<sym> = t419;
    *(bytes<0>*)<sym> = t420;

    // 0x141522287: and esi, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x1415222f1: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v6030;

    // 0x1415223a2: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t429;
    *(uint8_t*)0x7fff001fee1e = t430;
    *(uint8_t*)0x7fff001fee1d = t431;
    *(uint8_t*)0x7fff001fee1c = t432;
    *(uint8_t*)0x7fff001fee1b = t433;
    *(uint8_t*)0x7fff001fee1a = t434;
    *(uint8_t*)0x7fff001fee19 = t435;
    *(uint64_t*)0x7fff001fee18 = v6248;

    // 0x1415223d9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x67;
    *(uint8_t*)0x7fff001fedee = 0xde;
    *(uint8_t*)0x7fff001feded = 0xe6;
    *(uint8_t*)0x7fff001fedec = 0x30;
    *(uint8_t*)0x7fff001fedeb = 0xc2;
    *(uint8_t*)0x7fff001fedea = 0x3;
    *(uint8_t*)0x7fff001fede9 = 0xd2;
    *(uint64_t*)0x7fff001fede8 = v6305;

    // 0x1415224d1: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t436;
    *(uint8_t*)0x7fff001fee46 = t437;
    *(uint8_t*)0x7fff001fee45 = t438;
    *(uint8_t*)0x7fff001fee44 = t439;
    *(uint8_t*)0x7fff001fee43 = t440;
    *(uint8_t*)0x7fff001fee42 = t441;
    *(uint8_t*)0x7fff001fee41 = t442;
    *(uint64_t*)0x7fff001fee40 = v6602;

    // 0x1415224d5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v6592;

    // 0x1415224de: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t450;
    *(uint8_t*)0x7fff001fee76 = t451;
    *(uint8_t*)0x7fff001fee75 = t452;
    *(uint8_t*)0x7fff001fee74 = t453;
    *(uint8_t*)0x7fff001fee73 = t454;
    *(uint8_t*)0x7fff001fee72 = t455;
    *(uint8_t*)0x7fff001fee71 = t456;
    *(uint64_t*)0x7fff001fee70 = v6626;

    // 0x141522530: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t457;
    *(uint8_t*)0x7fff001fef36 = t458;
    *(uint8_t*)0x7fff001fef35 = t459;
    *(uint8_t*)0x7fff001fef34 = t460;
    *(uint8_t*)0x7fff001fef33 = t461;
    *(uint8_t*)0x7fff001fef32 = t462;
    *(uint8_t*)0x7fff001fef31 = t463;
    *(uint64_t*)0x7fff001fef30 = v6715;

    // 0x14152253f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v6734;

    // 0x14152259c: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t471;
    *(uint8_t*)0x7fff001fefde = t472;
    *(uint8_t*)0x7fff001fefdd = t473;
    *(uint8_t*)0x7fff001fefdc = t474;
    *(uint8_t*)0x7fff001fefdb = t475;
    *(uint8_t*)0x7fff001fefda = t476;
    *(uint8_t*)0x7fff001fefd9 = t477;
    *(uint64_t*)0x7fff001fefd8 = v6841;

    // 0x1403e4b00: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4b05;

    // 0x1403e4b0d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4b11;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t478;
    *(uint8_t*)0xe19d4d24663fccee = t478;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t479;
    *(uint8_t*)0xe19d4d24663fccee = t479;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t480;
    *(uint8_t*)0xe19d4d24663fccee = t480;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t481;
    *(uint8_t*)0xe19d4d24663fccee = t481;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t482;
    *(uint8_t*)0xe19d4d24663fccee = t482;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t483;
    *(uint8_t*)0xe19d4d24663fccee = t483;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t484;
    *(uint8_t*)0xe19d4d24663fccee = t484;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t485;
    *(uint8_t*)0xe19d4d24663fccee = t485;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t486;
    *(uint8_t*)0xe19d4d24663fccee = t486;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t487;
    *(uint8_t*)0xe19d4d24663fccee = t487;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t488;
    *(uint8_t*)0xe19d4d24663fccee = t488;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t489;
    *(uint8_t*)0xe19d4d24663fccee = t489;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t490;
    *(uint8_t*)0xe19d4d24663fccee = t490;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t491;
    *(uint8_t*)0xe19d4d24663fccee = t491;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t492;
    *(uint8_t*)0xe19d4d24663fccee = t492;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t493;
    *(uint8_t*)0xe19d4d24663fccee = t493;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t494;
    *(uint8_t*)0xe19d4d24663fccee = t494;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t495;
    *(uint8_t*)0xe19d4d24663fccee = t495;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t496;
    *(uint8_t*)0xe19d4d24663fccee = t496;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t497;
    *(uint8_t*)0xe19d4d24663fccee = t497;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t498;
    *(uint8_t*)0xe19d4d24663fccee = t498;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t499;
    *(uint8_t*)0xe19d4d24663fccee = t499;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t500;
    *(uint8_t*)0xe19d4d24663fccee = t500;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t501;
    *(uint8_t*)0xe19d4d24663fccee = t501;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t502;
    *(uint8_t*)0xe19d4d24663fccee = t502;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t503;
    *(uint8_t*)0xe19d4d24663fccee = t503;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t504;
    *(uint8_t*)0xe19d4d24663fccee = t504;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t505;
    *(uint8_t*)0xe19d4d24663fccee = t505;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t506;
    *(uint8_t*)0xe19d4d24663fccee = t506;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t507;
    *(uint8_t*)0xe19d4d24663fccee = t507;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t508;
    *(uint8_t*)0xe19d4d24663fccee = t508;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t509;
    *(uint8_t*)0xe19d4d24663fccee = t509;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t510;
    *(uint8_t*)0xe19d4d24663fccee = t510;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t511;
    *(uint8_t*)0xe19d4d24663fccee = t511;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t512;
    *(uint8_t*)0xe19d4d24663fccee = t512;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t513;
    *(uint8_t*)0xe19d4d24663fccee = t513;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t514;
    *(uint8_t*)0xe19d4d24663fccee = t514;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t515;
    *(uint8_t*)0xe19d4d24663fccee = t515;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t516;
    *(uint8_t*)0xe19d4d24663fccee = t516;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t517;
    *(uint8_t*)0xe19d4d24663fccee = t517;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t518;
    *(uint8_t*)0xe19d4d24663fccee = t518;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t519;
    *(uint8_t*)0xe19d4d24663fccee = t519;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t520;
    *(uint8_t*)0xe19d4d24663fccee = t520;
```
