# Devirtualized pseudocode — chain driver_140459ed3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140459ed3` |
| seed | `0x9d730d0a52830bd0` |
| insns_emulated | `1354` |
| expected_insns | `1210` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1174 |
| raw mem_writes | 1883 |
| stmts after lifting | 3057 |
| constant-only writes before fold | 1631 |
| constant-only writes after fold  | 1631 |
| byte-stores coalesced | 205 |
| stmts killed by DCE | 1000 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v3026 ^ v3024)
    t2 = (v3028 * v3024)
    t3 = (v3039 >> 0x3c)
    t4 = (v3048 >> 0x20)
    t5 = (v3050 >> (zext<64>(extract<7:0>(v3041)) & 0x3f))
    t6 = (v3066 ^ v3064)
    t7 = (v3068 * v3064)
    t8 = (v3079 >> 0x3c)
    t9 = (v3088 >> 0x20)
   t10 = (v3090 >> (zext<64>(extract<7:0>(v3081)) & 0x3f))
   t11 = (v3057 ^ v3035)
   t12 = (v3104 * v3024)
   t13 = (v3097 ^ v3075)
   t14 = (v3115 * v3064)
   t15 = (v3122 ^ v3111)
   t16 = (v3133 ^ v3126)
   t17 = (v3166 ^ v3153)
   t18 = (v3168 * v3153)
   t19 = (v3179 >> 0x3c)
   t20 = (v3188 >> 0x20)
   t21 = (v3190 >> (zext<64>(extract<7:0>(v3181)) & 0x3f))
   t22 = (v3197 ^ v3175)
   t23 = (v3204 * v3153)
   t24 = (v3211 ^ v3111)
   t25 = (v3233 ^ v3215)
   t26 = (v3244 ^ v3242)
   t27 = (v3246 * v3242)
   t28 = (v3257 >> 0x3c)
   t29 = (v3266 >> 0x20)
   t30 = (v3268 >> (zext<64>(extract<7:0>(v3259)) & 0x3f))
   t31 = (v3275 ^ v3253)
   t32 = (v3282 * v3242)
   t33 = (v3289 ^ v3111)
   t34 = (v3304 ^ v3302)
   t35 = (v3308 * v3302)
   t36 = (v3319 >> 0x3c)
   t37 = (v3328 >> 0x20)
   t38 = (v3330 >> (zext<64>(extract<7:0>(v3321)) & 0x3f))
   t39 = (v3344 ^ v3293)
   t40 = (v3337 ^ v3315)
   t41 = (v3364 * v3302)
   t42 = (v3377 ^ v3375)
   t43 = (v3379 * v3375)
   t44 = (v3390 >> 0x3c)
   t45 = (v3399 >> 0x20)
   t46 = (v3401 >> (zext<64>(extract<7:0>(v3392)) & 0x3f))
   t47 = (v3408 ^ v3386)
   t48 = (v3415 * v3375)
   t49 = (v3422 ^ v3371)
   t50 = (v3473 ^ v3471)
   t51 = (v3475 * v3471)
   t52 = (v3486 >> 0x3c)
   t53 = (v3495 >> 0x20)
   t54 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t55 = (v3504 ^ v3482)
   t56 = (v3511 * v3471)
   t57 = (v3518 ^ v3371)
   t58 = concat(0x7fff001fee, ((v3548 == 1) ? 0x1 : 0x0))
   t59 = (v3558 ^ v3556)
   t60 = (v3560 * v3556)
   t61 = (v3571 >> 0x3c)
   t62 = (v3580 >> 0x20)
   t63 = (v3582 >> (zext<64>(extract<7:0>(v3573)) & 0x3f))
   t64 = (v3589 ^ v3567)
   t65 = (v3596 * v3556)
   t66 = (v3603 ^ v3371)
   t67 = concat(extract<63:8>(v2403), ((v3622 == 1) ? 0x1 : 0x0))
   t68 = (v3632 ^ v3630)
   t69 = (v3634 * v3630)
   t70 = (v3645 >> 0x3c)
   t71 = (v3654 >> 0x20)
   t72 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
   t73 = (v3672 ^ v3670)
   t74 = (v3674 * v3670)
   t75 = (v3685 >> 0x3c)
   t76 = (v3694 >> 0x20)
   t77 = (v3696 >> (zext<64>(extract<7:0>(v3687)) & 0x3f))
   t78 = (v3663 ^ v3641)
   t79 = (v3710 * v3630)
   t80 = (v3703 ^ v3681)
   t81 = (v3721 * v3670)
   t82 = (v3717 ^ v3728)
   t83 = concat(0xb15622ea73966b, ((v3747 == 1) ? 0x1 : 0x0))
   t84 = (v3768 ^ v3755)
   t85 = (v3770 * v3755)
   t86 = (v3781 >> 0x3c)
   t87 = (v3790 >> 0x20)
   t88 = (v3792 >> (zext<64>(extract<7:0>(v3783)) & 0x3f))
   t89 = (v3799 ^ v3777)
   t90 = (v3806 * v3755)
   t91 = (v3813 ^ v3728)
   t92 = concat(0xee58d8dd38bb98, ((v3843 == 1) ? 0x1 : 0x0))
   t93 = (v3853 ^ v3851)
   t94 = (v3855 * v3851)
   t95 = (v3866 >> 0x3c)
   t96 = (v3875 >> 0x20)
   t97 = (v3877 >> (zext<64>(extract<7:0>(v3868)) & 0x3f))
   t98 = (v3884 ^ v3862)
   t99 = (v3891 * v3851)
  t100 = (v3898 ^ v3728)
  t101 = concat(extract<63:8>(v3862), ((v3917 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v3959)
  t103 = concat(extract<63:8>(v3960), (((v3917 == 1) ? 0x1 : 0x0) & ((v3843 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v3960), ((((v3917 == 1) ? 0x1 : 0x0) & ((v3843 == 1) ? 0x1 : 0x0)) & ((v3747 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v3977)
  t106 = zext<?>(v3980)
  t107 = (v3981 | v3952)
  t108 = concat(extract<63:8>(v2403), (((v3622 == 1) ? 0x1 : 0x0) & ((v3548 == 1) ? 0x1 : 0x0)))
  t109 = concat(extract<63:8>(v2403), ((((v3622 == 1) ? 0x1 : 0x0) & ((v3548 == 1) ? 0x1 : 0x0)) & ((v3465 == 1) ? 0x1 : 0x0)))
  t110 = zext<?>(v4010)
  t111 = zext<?>(v4013)
  t112 = (v4014 | v3988)
  t113 = (v4028 * v4021)
  t114 = (v4036 * v4034)
  t115 = extract<127:64>((zext<?>(v4036) * 0xf86d81207e7cabe2))
  t116 = (v4047 + v4030)
  t117 = (v3235 | v3135)
  t118 = (v4064 * v4021)
  t119 = (v4072 * v4070)
  t120 = extract<127:64>((zext<?>(v4072) * 0xbcee92ef872e38da))
  t121 = (v4081 + v4066)
  t122 = (v4091 * v4021)
  t123 = (v4099 * v4097)
  t124 = extract<127:64>((zext<?>(v4099) * 0xac226df10e1197a6))
  t125 = (v4108 + v4093)
  t126 = (v4118 * v4021)
  t127 = (v4126 * v4124)
  t128 = extract<127:64>((zext<?>(v4126) * 0xa467b2a099181414))
  t129 = (v4129 | v4120)
  t130 = (v4133 + v4142)
  t131 = ((v4163 + v4135) + zext<?>(v4146))
  t132 = (v4184 + v4106)
  t133 = ((v4207 + v4110) + zext<?>(v4188))
  t134 = (v4228 + v4079)
  t135 = ((v4249 + v4083) + zext<?>(v4232))
  t136 = (v4057 | v3346)
  t137 = concat(0x0, ((v4282 == 1) ? 0x1 : 0x0))
  t138 = (v4301 + v4045)
  t139 = ((v4322 + v4049) + zext<?>(v4305))
  t140 = zext<?>(v6522)
  t141 = (v6534 ^ v6530)
  t142 = (v6536 * v6530)
  t143 = (v6547 >> 0x3c)
  t144 = (v6556 >> 0x20)
  t145 = (v6558 >> (zext<64>(extract<7:0>(v6549)) & 0x3f))
  t146 = (v6565 ^ v6543)
  t147 = (v6572 * v6530)
  t148 = (v6579 ^ v3111)
  t149 = (v6590 - v6621)
  t150 = (v6637 + v6629)
  t151 = (v6639 * v6523)
  t152 = (v6647 + v6621)
  t153 = concat(0x5471ab41b22812, ((v3548 == 1) ? 0x1 : 0x0))
  t154 = concat(0x5471ab41b22812, (((v3548 == 1) ? 0x1 : 0x0) & ((v3465 == 1) ? 0x1 : 0x0)))
  t155 = concat(0x5471ab41b22812, ((((v3548 == 1) ? 0x1 : 0x0) & ((v3465 == 1) ? 0x1 : 0x0)) & ((v3622 == 1) ? 0x1 : 0x0)))
  t156 = zext<?>(v6698)
  t157 = zext<?>(v6701)
  t158 = (v6715 ^ v6711)
  t159 = (v6717 * v6711)
  t160 = (v6728 >> 0x3c)
  t161 = (v6737 >> 0x20)
  t162 = (v6739 >> (zext<64>(extract<7:0>(v6730)) & 0x3f))
  t163 = (v6746 ^ v6724)
  t164 = (v6753 * v6711)
  t165 = (v6760 ^ v3371)
  t166 = (v6771 - v6664)
  t167 = (v6764 - v6664)
  t168 = (v6798 - v6794)
  t169 = (v6814 + v6806)
  t170 = (v6826 ^ v6824)
  t171 = (v6828 * v6824)
  t172 = (v6839 >> 0x3c)
  t173 = (v6848 >> 0x20)
  t174 = (v6850 >> (zext<64>(extract<7:0>(v6841)) & 0x3f))
  t175 = (v6857 ^ v6835)
  t176 = (v6864 * v6824)
  t177 = (v6871 ^ v3728)
  t178 = (v6816 * v6709)
  t179 = (v6794 + v6895)
  t180 = (v6899 + v6664)
  t181 = (v6909 - v6664)
  t182 = (v6911 - v6794)
  t183 = (v6919 - v6895)
  t184 = concat(extract<63:8>(v6875), ((v3843 == 1) ? 0x1 : 0x0))
  t185 = concat(extract<63:8>(v6875), (((v3843 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v6875), ((((v3843 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)) & ((v3917 == 1) ? 0x1 : 0x0)))
  t187 = zext<?>(v6952)
  t188 = zext<?>(v6957)
  t189 = (v6976 - v6901)
  t190 = (v6927 - v6988)
  t191 = (v7000 + v6992)
  t192 = (v6901 + v4364)
  t193 = (v7010 + v6988)
  t194 = (v7026 + v7018)
  t195 = (v7002 * v6958)
  t196 = (v7028 + v7036)
  t197 = (v7093 | v6500)
  t198 = (v7095 * v7085)
  t199 = (v7123 - v7106)
  t200 = (v7125 + v7116)
  t201 = (v7141 | v7156)
  t202 = (v7165 - v7106)
  t203 = (v7175 * v7158)
  t204 = (v7133 - v7177)
  t205 = (v7189 + v7181)
  t206 = (v7167 - v7177)
  t207 = (v7177 + v7106)
  t208 = (v7199 - v7215)
  t209 = (v7207 + v7215)
  t210 = (v7219 * v6958)
  t211 = (v7227 + v7235)
  t212 = concat(0x0, ((v4282 == 0) ? 0x1 : 0x0))
  t213 = concat(0x0, (((v4282 == 0) ? 0x1 : 0x0) & 0x62))
  t214 = (v7353 - v7355)
  t215 = (v7376 | v6986)
  t216 = (v7158 | v7389)
  t217 = zext<?>(v7415)
  t218 = (v7416 | v7407)
  t219 = (v7357 * v7418)
  t220 = (v7436 + v7355)
  t221 = (v7355 - v7459)
  t222 = (v7473 | v7480)
  t223 = (v7489 | v7143)
  t224 = (v7491 * v7461)
  t225 = (v7513 - v7459)
  t226 = (v7459 + v7509)
  t227 = (v7515 - v7509)
  t228 = (v7461 - v7509)
  t229 = (v7523 + v7547)
  t230 = (v7539 - v7547)
  t231 = (v7559 * v6965)
  t232 = (v7567 + v7551)
  t233 = (v7583 & v7579)
  t234 = (0x10 + v7581)
  t235 = (v7592 & v7579)
  t236 = (v7581 >> 0x26)
  t237 = zext<?>(v7634)
  t238 = (v7635 << 0x26)
  t239 = (v7643 | v7594)
  t240 = (v7657 * v7650)
  t241 = (v7659 - v7663)
  t242 = (v7650 - v7663)
  t243 = (v7677 - v7673)
  t244 = (v7685 * v7480)
  t245 = (v7693 + v7673)
  t246 = (v7663 + v7697)
  t247 = -(v7697)
  t248 = (v7713 * v7407)
  t249 = (v7732 + v7705)
  t250 = (v7787 * v7480)
  t251 = (v7795 + v7762)
  t252 = (v7799 + v7746)
  t253 = -(v7799)
  t254 = (v7809 * v7407)
  t255 = (v7817 + v7807)
  t256 = (v7482 | v8227)
  t257 = (v8229 | v8236)
  t258 = (v8238 * v8219)
  t259 = (v8327 * v8335)
  t260 = (v8343 - v8337)
  t261 = (v8361 + v8359)
  t262 = (v8363 * v7407)
  t263 = (v8337 + v8307)
  t264 = (v8383 + v8375)
  t265 = (v8385 + v8371)
  t266 = (v8412 - v8414)
  t267 = (v8416 * v8424)
  t268 = (v8426 + v8414)
  t269 = (v8458 | v8227)
  t270 = (v8474 * v8472)
  t271 = (v8480 + v8476)
  t272 = (v8482 * v4496)
  t273 = (v8507 - v8505)
  t274 = (v8509 * v8424)
  t275 = (v8517 + v8505)
  t276 = zext<?>(v8604)
  t277 = zext<?>(v8622)
  t278 = zext<?>(v8632)
  t279 = (v8633 * v8614)
  t280 = (v8716 + v6583)
  t281 = (v8718 * v8335)
  t282 = (v8730 - v8726)
  t283 = (v8746 - v8726)
  t284 = (v8748 - v8742)
  t285 = (v8766 + v8764)
  t286 = (v8726 + v4364)
  t287 = (v8768 * v8630)
  t288 = (v8776 + v8742)
  t289 = (v8796 + v8788)
  t290 = (v8798 + v8784)
  t291 = (v8863 * v8335)
  t292 = (v8853 - v8865)
  t293 = (v8877 + v8869)
  t294 = (v8869 - v8887)
  t295 = (v8899 + v8891)
  t296 = (v8901 * v8236)
  t297 = (v8891 - v8909)
  t298 = (v8921 + v8913)
  t299 = (v8913 - v8931)
  t300 = (v8935 + v8861)
  t301 = (v8943 * v8630)
  t302 = (v8963 + v8865)
  t303 = (v8971 + v8887)
  t304 = (v8979 + v8909)
  t305 = (v8987 + v8931)
  t306 = (v8995 + v8951)
  t307 = (v9011 + v9003)
  t308 = (v9013 + v8053)
  t309 = (v9111 * v9326)
  t310 = (v9332 >> 0x20)
  t311 = (v9341 >> 0x3c)
  t312 = (v9334 >> (zext<64>(extract<7:0>(v9343)) & 0x3f))
  t313 = (v9350 ^ v9328)
  t314 = (v9359 * v9326)
  t315 = (v9366 ^ v9322)
  t316 = (v9377 * v9370)
  t317 = (v9383 ^ v9379)
  t318 = concat(extract<63:8>(v9385), 0x0)
  t319 = concat(extract<63:8>(v9385), 0x8)
  t320 = extract<63:56>(v2048)
  t321 = extract<55:48>(v2048)
  t322 = extract<47:40>(v2048)
  t323 = extract<39:32>(v2048)
  t324 = extract<31:24>(v2048)
  t325 = extract<23:16>(v2048)
  t326 = extract<15:8>(v2048)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2054)
  t335 = extract<55:48>(v2054)
  t336 = extract<47:40>(v2054)
  t337 = extract<39:32>(v2054)
  t338 = extract<31:24>(v2054)
  t339 = extract<23:16>(v2054)
  t340 = extract<15:8>(v2054)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2051)
  t356 = extract<55:48>(v2051)
  t357 = extract<47:40>(v2051)
  t358 = extract<39:32>(v2051)
  t359 = extract<31:24>(v2051)
  t360 = extract<23:16>(v2051)
  t361 = extract<15:8>(v2051)
  t362 = extract<63:56>(v2053)
  t363 = extract<55:48>(v2053)
  t364 = extract<47:40>(v2053)
  t365 = extract<39:32>(v2053)
  t366 = extract<31:24>(v2053)
  t367 = extract<23:16>(v2053)
  t368 = extract<15:8>(v2053)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2057)
  t377 = extract<55:48>(v2057)
  t378 = extract<47:40>(v2057)
  t379 = extract<39:32>(v2057)
  t380 = extract<31:24>(v2057)
  t381 = extract<23:16>(v2057)
  t382 = extract<15:8>(v2057)
  t383 = extract<63:56>(v2403)
  t384 = extract<55:48>(v2403)
  t385 = extract<47:40>(v2403)
  t386 = extract<39:32>(v2403)
  t387 = extract<31:24>(v2403)
  t388 = extract<23:16>(v2403)
  t389 = extract<15:8>(v2403)
  t390 = extract<63:56>(v2059)
  t391 = extract<55:48>(v2059)
  t392 = extract<47:40>(v2059)
  t393 = extract<39:32>(v2059)
  t394 = extract<31:24>(v2059)
  t395 = extract<23:16>(v2059)
  t396 = extract<15:8>(v2059)
  t397 = extract<63:56>(v2049)
  t398 = extract<55:48>(v2049)
  t399 = extract<47:40>(v2049)
  t400 = extract<39:32>(v2049)
  t401 = extract<31:24>(v2049)
  t402 = extract<23:16>(v2049)
  t403 = extract<15:8>(v2049)
  t404 = extract<63:56>(v3135)
  t405 = extract<55:48>(v3135)
  t406 = extract<47:40>(v3135)
  t407 = extract<39:32>(v3135)
  t408 = extract<31:24>(v3135)
  t409 = extract<23:16>(v3135)
  t410 = extract<15:8>(v3135)
  t411 = extract<63:56>(v2794)
  t412 = extract<55:48>(v2794)
  t413 = extract<47:40>(v2794)
  t414 = extract<39:32>(v2794)
  t415 = extract<31:24>(v2794)
  t416 = extract<23:16>(v2794)
  t417 = extract<15:8>(v2794)
  t418 = extract<63:56>(v3111)
  t419 = extract<55:48>(v3111)
  t420 = extract<47:40>(v3111)
  t421 = extract<39:32>(v3111)
  t422 = extract<31:24>(v3111)
  t423 = extract<23:16>(v3111)
  t424 = extract<15:8>(v3111)
  t425 = extract<63:56>(v3346)
  t426 = extract<55:48>(v3346)
  t427 = extract<47:40>(v3346)
  t428 = extract<39:32>(v3346)
  t429 = extract<31:24>(v3346)
  t430 = extract<23:16>(v3346)
  t431 = extract<15:8>(v3346)
  t432 = (v3450 - v3457)
  t433 = extract<63:56>(v3371)
  t434 = extract<55:48>(v3371)
  t435 = extract<47:40>(v3371)
  t436 = extract<39:32>(v3371)
  t437 = extract<31:24>(v3371)
  t438 = extract<23:16>(v3371)
  t439 = extract<15:8>(v3371)
  t440 = (v3522 - v3540)
  t441 = ((v3548 == 1) ? 0x1 : 0x0)
  t442 = (v3607 - v3614)
  t443 = (v3732 - v3739)
  t444 = extract<63:56>(v3306)
  t445 = extract<55:48>(v3306)
  t446 = extract<47:40>(v3306)
  t447 = extract<39:32>(v3306)
  t448 = extract<31:24>(v3306)
  t449 = extract<23:16>(v3306)
  t450 = extract<15:8>(v3306)
  t451 = extract<63:56>(v3728)
  t452 = extract<55:48>(v3728)
  t453 = extract<47:40>(v3728)
  t454 = extract<39:32>(v3728)
  t455 = extract<31:24>(v3728)
  t456 = extract<23:16>(v3728)
  t457 = extract<15:8>(v3728)
  t458 = (v3817 - v3835)
  t459 = (v3902 - v3909)
  t460 = extract<31:0>(v3919)
  t461 = ((((v3917 == 1) ? 0x1 : 0x0) & ((v3843 == 1) ? 0x1 : 0x0)) & ((v3747 == 1) ? 0x1 : 0x0))
  t462 = zext<?>(v3976)
  t463 = (v3977 & 0x1)
  t464 = ((((v3622 == 1) ? 0x1 : 0x0) & ((v3548 == 1) ? 0x1 : 0x0)) & ((v3465 == 1) ? 0x1 : 0x0))
  t465 = zext<?>(v4009)
  t466 = (v4010 & 0x1)
  t467 = extract<63:56>(v4144)
  t468 = extract<55:48>(v4144)
  t469 = extract<47:40>(v4144)
  t470 = extract<39:32>(v4144)
  t471 = extract<31:24>(v4144)
  t472 = extract<23:16>(v4144)
  t473 = extract<15:8>(v4144)
  t474 = extract<63:56>(v4165)
  t475 = extract<55:48>(v4165)
  t476 = extract<47:40>(v4165)
  t477 = extract<39:32>(v4165)
  t478 = extract<31:24>(v4165)
  t479 = extract<23:16>(v4165)
  t480 = extract<15:8>(v4165)
  t481 = extract<63:56>(v4186)
  t482 = extract<55:48>(v4186)
  t483 = extract<47:40>(v4186)
  t484 = extract<39:32>(v4186)
  t485 = extract<31:24>(v4186)
  t486 = extract<23:16>(v4186)
  t487 = extract<15:8>(v4186)
  t488 = extract<63:56>(v4209)
  t489 = extract<55:48>(v4209)
  t490 = extract<47:40>(v4209)
  t491 = extract<39:32>(v4209)
  t492 = extract<31:24>(v4209)
  t493 = extract<23:16>(v4209)
  t494 = extract<15:8>(v4209)
  t495 = extract<63:56>(v4230)
  t496 = extract<55:48>(v4230)
  t497 = extract<47:40>(v4230)
  t498 = extract<39:32>(v4230)
  t499 = extract<31:24>(v4230)
  t500 = extract<23:16>(v4230)
  t501 = extract<15:8>(v4230)
  t502 = extract<63:56>(v4251)
  t503 = extract<55:48>(v4251)
  t504 = extract<47:40>(v4251)
  t505 = extract<39:32>(v4251)
  t506 = extract<31:24>(v4251)
  t507 = extract<23:16>(v4251)
  t508 = extract<15:8>(v4251)
  t509 = extract<63:56>(v4303)
  t510 = extract<55:48>(v4303)
  t511 = extract<47:40>(v4303)
  t512 = extract<39:32>(v4303)
  t513 = extract<31:24>(v4303)
  t514 = extract<23:16>(v4303)
  t515 = extract<15:8>(v4303)
  t516 = extract<63:56>(v4324)
  t517 = extract<55:48>(v4324)
  t518 = extract<47:40>(v4324)
  t519 = extract<39:32>(v4324)
  t520 = extract<31:24>(v4324)
  t521 = extract<23:16>(v4324)
  t522 = extract<15:8>(v4324)
  t523 = extract<63:56>(v4390)
  t524 = extract<55:48>(v4390)
  t525 = extract<47:40>(v4390)
  t526 = extract<39:32>(v4390)
  t527 = extract<31:24>(v4390)
  t528 = extract<23:16>(v4390)
  t529 = extract<15:8>(v4390)
  t530 = extract<63:56>(v4416)
  t531 = extract<55:48>(v4416)
  t532 = extract<47:40>(v4416)
  t533 = extract<39:32>(v4416)
  t534 = extract<31:24>(v4416)
  t535 = extract<23:16>(v4416)
  t536 = extract<15:8>(v4416)
  t537 = extract<63:56>(v4444)
  t538 = extract<55:48>(v4444)
  t539 = extract<47:40>(v4444)
  t540 = extract<39:32>(v4444)
  t541 = extract<31:24>(v4444)
  t542 = extract<23:16>(v4444)
  t543 = extract<15:8>(v4444)
  t544 = extract<63:56>(v4470)
  t545 = extract<55:48>(v4470)
  t546 = extract<47:40>(v4470)
  t547 = extract<39:32>(v4470)
  t548 = extract<31:24>(v4470)
  t549 = extract<23:16>(v4470)
  t550 = extract<15:8>(v4470)
  t551 = extract<63:56>(v4483)
  t552 = extract<55:48>(v4483)
  t553 = extract<47:40>(v4483)
  t554 = extract<39:32>(v4483)
  t555 = extract<31:24>(v4483)
  t556 = extract<23:16>(v4483)
  t557 = extract<15:8>(v4483)
  t558 = extract<63:56>(v4496)
  t559 = extract<55:48>(v4496)
  t560 = extract<47:40>(v4496)
  t561 = extract<39:32>(v4496)
  t562 = extract<31:24>(v4496)
  t563 = extract<23:16>(v4496)
  t564 = extract<15:8>(v4496)
  t565 = extract<63:56>(v4509)
  t566 = extract<55:48>(v4509)
  t567 = extract<47:40>(v4509)
  t568 = extract<39:32>(v4509)
  t569 = extract<31:24>(v4509)
  t570 = extract<23:16>(v4509)
  t571 = extract<15:8>(v4509)
  t572 = extract<63:56>(v4522)
  t573 = extract<55:48>(v4522)
  t574 = extract<47:40>(v4522)
  t575 = extract<39:32>(v4522)
  t576 = extract<31:24>(v4522)
  t577 = extract<23:16>(v4522)
  t578 = extract<15:8>(v4522)
  t579 = extract<63:56>(v4548)
  t580 = extract<55:48>(v4548)
  t581 = extract<47:40>(v4548)
  t582 = extract<39:32>(v4548)
  t583 = extract<31:24>(v4548)
  t584 = extract<23:16>(v4548)
  t585 = extract<15:8>(v4548)
  t586 = extract<63:56>(v4882)
  t587 = extract<55:48>(v4882)
  t588 = extract<47:40>(v4882)
  t589 = extract<39:32>(v4882)
  t590 = extract<31:24>(v4882)
  t591 = extract<23:16>(v4882)
  t592 = extract<15:8>(v4882)
  t593 = extract<63:56>(v4946)
  t594 = extract<55:48>(v4946)
  t595 = extract<47:40>(v4946)
  t596 = extract<39:32>(v4946)
  t597 = extract<31:24>(v4946)
  t598 = extract<23:16>(v4946)
  t599 = extract<15:8>(v4946)
  t600 = extract<63:56>(v5010)
  t601 = extract<55:48>(v5010)
  t602 = extract<47:40>(v5010)
  t603 = extract<39:32>(v5010)
  t604 = extract<31:24>(v5010)
  t605 = extract<23:16>(v5010)
  t606 = extract<15:8>(v5010)
  t607 = extract<63:56>(v5138)
  t608 = extract<55:48>(v5138)
  t609 = extract<47:40>(v5138)
  t610 = extract<39:32>(v5138)
  t611 = extract<31:24>(v5138)
  t612 = extract<23:16>(v5138)
  t613 = extract<15:8>(v5138)
  t614 = extract<63:56>(v5202)
  t615 = extract<55:48>(v5202)
  t616 = extract<47:40>(v5202)
  t617 = extract<39:32>(v5202)
  t618 = extract<31:24>(v5202)
  t619 = extract<23:16>(v5202)
  t620 = extract<15:8>(v5202)
  t621 = extract<63:56>(v5266)
  t622 = extract<55:48>(v5266)
  t623 = extract<47:40>(v5266)
  t624 = extract<39:32>(v5266)
  t625 = extract<31:24>(v5266)
  t626 = extract<23:16>(v5266)
  t627 = extract<15:8>(v5266)
  t628 = extract<63:56>(v5330)
  t629 = extract<55:48>(v5330)
  t630 = extract<47:40>(v5330)
  t631 = extract<39:32>(v5330)
  t632 = extract<31:24>(v5330)
  t633 = extract<23:16>(v5330)
  t634 = extract<15:8>(v5330)
  t635 = (extract<31:0>(v6520) & 0x1)
  t636 = extract<63:56>(v6583)
  t637 = extract<55:48>(v6583)
  t638 = extract<47:40>(v6583)
  t639 = extract<39:32>(v6583)
  t640 = extract<31:24>(v6583)
  t641 = extract<23:16>(v6583)
  t642 = extract<15:8>(v6583)
  t643 = extract<63:56>(v6523)
  t644 = extract<55:48>(v6523)
  t645 = extract<47:40>(v6523)
  t646 = extract<39:32>(v6523)
  t647 = extract<31:24>(v6522)
  t648 = extract<23:16>(v6522)
  t649 = extract<15:8>(v6522)
  t650 = ((((v3548 == 1) ? 0x1 : 0x0) & ((v3465 == 1) ? 0x1 : 0x0)) & ((v3622 == 1) ? 0x1 : 0x0))
  t651 = zext<?>(v6697)
  t652 = (v6698 & 0x1)
  t653 = extract<63:56>(v6875)
  t654 = extract<55:48>(v6875)
  t655 = extract<47:40>(v6875)
  t656 = extract<39:32>(v6875)
  t657 = extract<31:24>(v6875)
  t658 = extract<23:16>(v6875)
  t659 = extract<15:8>(v6875)
  t660 = ((((v3843 == 1) ? 0x1 : 0x0) & ((v3747 == 1) ? 0x1 : 0x0)) & ((v3917 == 1) ? 0x1 : 0x0))
  t661 = zext<?>(v6951)
  t662 = (v6952 & 0x1)
  t663 = extract<63:56>(v7040)
  t664 = extract<55:48>(v7040)
  t665 = extract<47:40>(v7040)
  t666 = extract<39:32>(v7040)
  t667 = extract<31:24>(v7040)
  t668 = extract<23:16>(v7040)
  t669 = extract<15:8>(v7040)
  t670 = extract<63:56>(v6893)
  t671 = extract<55:48>(v6893)
  t672 = extract<47:40>(v6893)
  t673 = extract<39:32>(v6893)
  t674 = extract<31:24>(v6701)
  t675 = extract<23:16>(v6701)
  t676 = extract<15:8>(v6701)
  t677 = extract<63:56>(v7239)
  t678 = extract<55:48>(v7239)
  t679 = extract<47:40>(v7239)
  t680 = extract<39:32>(v7239)
  t681 = extract<31:24>(v7239)
  t682 = extract<23:16>(v7239)
  t683 = extract<15:8>(v7239)
  t684 = extract<63:56>(v6965)
  t685 = extract<55:48>(v6965)
  t686 = extract<47:40>(v6965)
  t687 = extract<39:32>(v6965)
  t688 = extract<31:24>(v6957)
  t689 = extract<23:16>(v6957)
  t690 = extract<15:8>(v6957)
  t691 = extract<63:56>(v7389)
  t692 = extract<55:48>(v7389)
  t693 = extract<47:40>(v7389)
  t694 = extract<39:32>(v7389)
  t695 = extract<31:24>(v7389)
  t696 = extract<23:16>(v7389)
  t697 = extract<15:8>(v7389)
  t698 = (((v4282 == 0) ? 0x1 : 0x0) & 0x62)
  t699 = zext<?>(v7414)
  t700 = extract<63:56>(v7418)
  t701 = extract<55:48>(v7418)
  t702 = extract<47:40>(v7418)
  t703 = extract<39:32>(v7418)
  t704 = extract<31:24>(v7418)
  t705 = extract<23:16>(v7418)
  t706 = extract<15:8>(v7418)
  t707 = extract<63:56>(v7440)
  t708 = extract<55:48>(v7440)
  t709 = extract<47:40>(v7440)
  t710 = extract<39:32>(v7440)
  t711 = extract<31:24>(v7440)
  t712 = extract<23:16>(v7440)
  t713 = extract<15:8>(v7440)
  t714 = extract<63:56>(v7491)
  t715 = extract<55:48>(v7491)
  t716 = extract<47:40>(v7491)
  t717 = extract<39:32>(v7491)
  t718 = extract<31:24>(v7491)
  t719 = extract<23:16>(v7491)
  t720 = extract<15:8>(v7491)
  t721 = (v7594 - v7585)
  t722 = (extract<31:0>(v7619) + zext<?>(v7628))
  t723 = extract<63:56>(v7407)
  t724 = extract<55:48>(v7407)
  t725 = extract<47:40>(v7407)
  t726 = extract<39:32>(v7407)
  t727 = extract<31:24>(v7407)
  t728 = extract<23:16>(v7407)
  t729 = extract<15:8>(v7407)
  t730 = extract<63:56>(v8053)
  t731 = extract<55:48>(v8053)
  t732 = extract<47:40>(v8053)
  t733 = extract<39:32>(v8053)
  t734 = extract<31:24>(v8053)
  t735 = extract<23:16>(v8053)
  t736 = extract<15:8>(v8053)
  t737 = extract<63:56>(v8066)
  t738 = extract<55:48>(v8066)
  t739 = extract<47:40>(v8066)
  t740 = extract<39:32>(v8066)
  t741 = extract<31:24>(v8066)
  t742 = extract<23:16>(v8066)
  t743 = extract<15:8>(v8066)
  t744 = extract<63:56>(v7571)
  t745 = extract<55:48>(v7571)
  t746 = extract<47:40>(v7571)
  t747 = extract<39:32>(v7571)
  t748 = extract<31:24>(v7571)
  t749 = extract<23:16>(v7571)
  t750 = extract<15:8>(v7571)
  t751 = extract<63:56>(v8116)
  t752 = extract<55:48>(v8116)
  t753 = extract<47:40>(v8116)
  t754 = extract<39:32>(v8116)
  t755 = extract<31:24>(v8116)
  t756 = extract<23:16>(v8116)
  t757 = extract<15:8>(v8116)
  t758 = extract<63:56>(v7736)
  t759 = extract<55:48>(v7736)
  t760 = extract<47:40>(v7736)
  t761 = extract<39:32>(v7736)
  t762 = extract<31:24>(v7736)
  t763 = extract<23:16>(v7736)
  t764 = extract<15:8>(v7736)
  t765 = extract<63:56>(v7821)
  t766 = extract<55:48>(v7821)
  t767 = extract<47:40>(v7821)
  t768 = extract<39:32>(v7821)
  t769 = extract<31:24>(v7821)
  t770 = extract<23:16>(v7821)
  t771 = extract<15:8>(v7821)
  t772 = extract<63:56>(v8249)
  t773 = extract<55:48>(v8249)
  t774 = extract<47:40>(v8249)
  t775 = extract<39:32>(v8249)
  t776 = extract<31:24>(v8249)
  t777 = extract<23:16>(v8249)
  t778 = extract<15:8>(v8249)
  t779 = extract<63:56>(v8393)
  t780 = extract<55:48>(v8393)
  t781 = extract<47:40>(v8393)
  t782 = extract<39:32>(v8393)
  t783 = extract<31:24>(v8393)
  t784 = extract<23:16>(v8393)
  t785 = extract<15:8>(v8393)
  t786 = extract<63:56>(v8430)
  t787 = extract<55:48>(v8430)
  t788 = extract<47:40>(v8430)
  t789 = extract<39:32>(v8430)
  t790 = extract<31:24>(v8430)
  t791 = extract<23:16>(v8430)
  t792 = extract<15:8>(v8430)
  t793 = extract<63:56>(v8490)
  t794 = extract<55:48>(v8490)
  t795 = extract<47:40>(v8490)
  t796 = extract<39:32>(v8490)
  t797 = extract<31:24>(v8490)
  t798 = extract<23:16>(v8490)
  t799 = extract<15:8>(v8490)
  t800 = extract<63:56>(v8521)
  t801 = extract<55:48>(v8521)
  t802 = extract<47:40>(v8521)
  t803 = extract<39:32>(v8521)
  t804 = extract<31:24>(v8521)
  t805 = extract<23:16>(v8521)
  t806 = extract<15:8>(v8521)
  t807 = (0x62 & extract<31:0>(v7491))
  t808 = (v8604 & 0x1)
  t809 = (v8622 | v6957)
  t810 = extract<63:56>(v8644)
  t811 = extract<55:48>(v8644)
  t812 = extract<47:40>(v8644)
  t813 = extract<39:32>(v8644)
  t814 = extract<31:24>(v8644)
  t815 = extract<23:16>(v8644)
  t816 = extract<15:8>(v8644)
  t817 = extract<63:56>(v8806)
  t818 = extract<55:48>(v8806)
  t819 = extract<47:40>(v8806)
  t820 = extract<39:32>(v8806)
  t821 = extract<31:24>(v8806)
  t822 = extract<23:16>(v8806)
  t823 = extract<15:8>(v8806)
  t824 = extract<63:56>(v9091)
  t825 = extract<55:48>(v9091)
  t826 = extract<47:40>(v9091)
  t827 = extract<39:32>(v9091)
  t828 = extract<31:24>(v9091)
  t829 = extract<23:16>(v9091)
  t830 = extract<15:8>(v9091)
  t831 = extract<63:56>(v9067)
  t832 = extract<55:48>(v9067)
  t833 = extract<47:40>(v9067)
  t834 = extract<39:32>(v9067)
  t835 = extract<31:24>(v9067)
  t836 = extract<23:16>(v9067)
  t837 = extract<15:8>(v9067)
  t838 = extract<63:56>(v9089)
  t839 = extract<55:48>(v9089)
  t840 = extract<47:40>(v9089)
  t841 = extract<39:32>(v9089)
  t842 = extract<31:24>(v9089)
  t843 = extract<23:16>(v9089)
  t844 = extract<15:8>(v9089)
  t845 = extract<63:56>(v9065)
  t846 = extract<55:48>(v9065)
  t847 = extract<47:40>(v9065)
  t848 = extract<39:32>(v9065)
  t849 = extract<31:24>(v9065)
  t850 = extract<23:16>(v9065)
  t851 = extract<15:8>(v9065)
  t852 = extract<63:56>(v9075)
  t853 = extract<55:48>(v9075)
  t854 = extract<47:40>(v9075)
  t855 = extract<39:32>(v9075)
  t856 = extract<31:24>(v9075)
  t857 = extract<23:16>(v9075)
  t858 = extract<15:8>(v9075)
  t859 = extract<63:56>(v9107)
  t860 = extract<55:48>(v9107)
  t861 = extract<47:40>(v9107)
  t862 = extract<39:32>(v9107)
  t863 = extract<31:24>(v9107)
  t864 = extract<23:16>(v9107)
  t865 = extract<15:8>(v9107)
  t866 = extract<63:56>(v9105)
  t867 = extract<55:48>(v9105)
  t868 = extract<47:40>(v9105)
  t869 = extract<39:32>(v9105)
  t870 = extract<31:24>(v9105)
  t871 = extract<23:16>(v9105)
  t872 = extract<15:8>(v9105)
  t873 = (v9385 - 0x40)
  t874 = (v9385 - 0x320)
  t875 = extract<63:56>(v9324)
  t876 = extract<55:48>(v9324)
  t877 = extract<47:40>(v9324)
  t878 = extract<39:32>(v9324)
  t879 = extract<31:24>(v9324)
  t880 = extract<23:16>(v9324)
  t881 = extract<15:8>(v9324)
  t882 = extract<63:56>(v9385)
  t883 = extract<55:48>(v9385)
  t884 = extract<47:40>(v9385)
  t885 = extract<39:32>(v9385)
  t886 = extract<31:24>(v9385)
  t887 = extract<23:16>(v9385)
  t888 = extract<15:8>(v9385)
  t889 = extract<63:56>(v9322)
  t890 = extract<55:48>(v9322)
  t891 = extract<47:40>(v9322)
  t892 = extract<39:32>(v9322)
  t893 = extract<31:24>(v9322)
  t894 = extract<23:16>(v9322)
  t895 = extract<15:8>(v9322)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b92dc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14244f530: mov rbp, rsp
    rbp = v2770;

    // 0x14244f53a: mov r13, r12
    r13 = v2673;

    // 0x14244f53d: mov r10, qword ptr [r12 + 8]
    r10 = v2048;

    // 0x14244f542: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14244f551: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14244f5ae: imul rcx, rdx
    rcx = v2895;

    // 0x14244f60b: mov rdx, r10
    rdx = v2794;

    // 0x14244f60e: xor rdx, rax
    rdx = t1;

    // 0x14244f611: imul rdx, rax
    rdx = t2;

    // 0x14244f615: mov rcx, rdx
    rcx = v3035;

    // 0x14244f618: shr rcx, 0x3c
    rcx = t3;

    // 0x14244f61c: mov r11, rdx
    r11 = v3035;

    // 0x14244f61f: shr r11, 0x20
    r11 = t4;

    // 0x14244f623: shr r11, cl
    r11 = t5;

    // 0x14244f630: mov r8, r10
    r8 = v2794;

    // 0x14244f633: xor r8, rsi
    r8 = t6;

    // 0x14244f636: imul r8, rsi
    r8 = t7;

    // 0x14244f63a: mov rcx, r8
    rcx = v3075;

    // 0x14244f63d: shr rcx, 0x3c
    rcx = t8;

    // 0x14244f641: mov r9, r8
    r9 = v3075;

    // 0x14244f644: shr r9, 0x20
    r9 = t9;

    // 0x14244f648: shr r9, cl
    r9 = t10;

    // 0x14244f64b: xor r11, rdx
    r11 = t11;

    // 0x14244f64e: imul r11, rax
    r11 = t12;

    // 0x14244f652: xor r9, r8
    r9 = t13;

    // 0x14244f655: imul r9, rsi
    r9 = t14;

    // 0x14244f659: xor r9, r11
    r9 = t15;

    // 0x14244f666: xor rax, r9
    rax = t16;

    // 0x14244f67e: mov rdx, r10
    rdx = v2794;

    // 0x14244f681: xor rdx, rax
    rdx = t17;

    // 0x14244f684: imul rdx, rax
    rdx = t18;

    // 0x14244f688: mov rcx, rdx
    rcx = v3175;

    // 0x14244f68b: shr rcx, 0x3c
    rcx = t19;

    // 0x14244f68f: mov rsi, rdx
    rsi = v3175;

    // 0x14244f692: shr rsi, 0x20
    rsi = t20;

    // 0x14244f696: shr rsi, cl
    rsi = t21;

    // 0x14244f699: xor rsi, rdx
    rsi = t22;

    // 0x14244f69c: imul rsi, rax
    rsi = t23;

    // 0x14244f6a0: xor rsi, r11
    rsi = t24;

    // 0x14244f6b4: xor r9, rsi
    r9 = t25;

    // 0x14244f6c1: mov rsi, r10
    rsi = v2794;

    // 0x14244f6c4: xor rsi, rdx
    rsi = t26;

    // 0x14244f6c7: imul rsi, rdx
    rsi = t27;

    // 0x14244f6cb: mov rcx, rsi
    rcx = v3253;

    // 0x14244f6ce: shr rcx, 0x3c
    rcx = t28;

    // 0x14244f6d2: mov rax, rsi
    rax = v3253;

    // 0x14244f6d5: shr rax, 0x20
    rax = t29;

    // 0x14244f6d9: shr rax, cl
    rax = t30;

    // 0x14244f6dc: xor rax, rsi
    rax = t31;

    // 0x14244f6df: imul rax, rdx
    rax = t32;

    // 0x14244f6e3: xor rax, r11
    rax = t33;

    // 0x14244f6e6: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14244f6f8: mov rsi, rcx
    rsi = v3300;

    // 0x14244f6fb: mov r14, rcx
    r14 = v3300;

    // 0x14244f6fe: xor rsi, rdx
    rsi = t34;

    // 0x14244f701: imul rsi, rdx
    rsi = t35;

    // 0x14244f705: mov rcx, rsi
    rcx = v3315;

    // 0x14244f708: shr rcx, 0x3c
    rcx = t36;

    // 0x14244f70c: mov r10, rsi
    r10 = v3315;

    // 0x14244f70f: shr r10, 0x20
    r10 = t37;

    // 0x14244f713: shr r10, cl
    r10 = t38;

    // 0x14244f720: xor rcx, rax
    rcx = t39;

    // 0x14244f727: xor r10, rsi
    r10 = t40;

    // 0x14244f72a: imul r10, rdx
    r10 = t41;

    // 0x14244f738: mov rdx, r14
    rdx = v3306;

    // 0x14244f73b: xor rdx, rax
    rdx = t42;

    // 0x14244f73e: imul rdx, rax
    rdx = t43;

    // 0x14244f742: mov rcx, rdx
    rcx = v3386;

    // 0x14244f745: shr rcx, 0x3c
    rcx = t44;

    // 0x14244f749: mov rsi, rdx
    rsi = v3386;

    // 0x14244f74c: shr rsi, 0x20
    rsi = t45;

    // 0x14244f750: shr rsi, cl
    rsi = t46;

    // 0x14244f753: xor rsi, rdx
    rsi = t47;

    // 0x14244f756: imul rsi, rax
    rsi = t48;

    // 0x14244f76f: xor rsi, r10
    rsi = t49;

    // 0x14244f78d: mov rdx, r14
    rdx = v3306;

    // 0x14244f790: xor rdx, rax
    rdx = t50;

    // 0x14244f793: imul rdx, rax
    rdx = t51;

    // 0x14244f797: mov rcx, rdx
    rcx = v3482;

    // 0x14244f79a: shr rcx, 0x3c
    rcx = t52;

    // 0x14244f79e: mov rsi, rdx
    rsi = v3482;

    // 0x14244f7a1: shr rsi, 0x20
    rsi = t53;

    // 0x14244f7a5: shr rsi, cl
    rsi = t54;

    // 0x14244f7a8: xor rsi, rdx
    rsi = t55;

    // 0x14244f7ab: imul rsi, rax
    rsi = t56;

    // 0x14244f7af: xor rsi, r10
    rsi = t57;

    // 0x14244f7c6: sete r12b
    r12 = t58;

    // 0x14244f7d8: mov rdx, r14
    rdx = v3306;

    // 0x14244f7db: xor rdx, rax
    rdx = t59;

    // 0x14244f7de: imul rdx, rax
    rdx = t60;

    // 0x14244f7e2: mov rcx, rdx
    rcx = v3567;

    // 0x14244f7e5: shr rcx, 0x3c
    rcx = t61;

    // 0x14244f7e9: mov rsi, rdx
    rsi = v3567;

    // 0x14244f7ec: shr rsi, 0x20
    rsi = t62;

    // 0x14244f7f0: shr rsi, cl
    rsi = t63;

    // 0x14244f7f3: xor rsi, rdx
    rsi = t64;

    // 0x14244f7f6: imul rsi, rax
    rsi = t65;

    // 0x14244f7fa: xor rsi, r10
    rsi = t66;

    // 0x14244f80a: sete bl
    rbx = t67;

    // 0x14244f81a: mov rsi, r14
    rsi = v3306;

    // 0x14244f81d: xor rsi, rdi
    rsi = t68;

    // 0x14244f820: imul rsi, rdi
    rsi = t69;

    // 0x14244f824: mov rcx, rsi
    rcx = v3641;

    // 0x14244f827: shr rcx, 0x3c
    rcx = t70;

    // 0x14244f82b: mov rax, rsi
    rax = v3641;

    // 0x14244f82e: shr rax, 0x20
    rax = t71;

    // 0x14244f832: shr rax, cl
    rax = t72;

    // 0x14244f83f: mov rdx, r14
    rdx = v3306;

    // 0x14244f842: xor rdx, r10
    rdx = t73;

    // 0x14244f845: imul rdx, r10
    rdx = t74;

    // 0x14244f849: mov rcx, rdx
    rcx = v3681;

    // 0x14244f84c: shr rcx, 0x3c
    rcx = t75;

    // 0x14244f850: mov r11, rdx
    r11 = v3681;

    // 0x14244f853: shr r11, 0x20
    r11 = t76;

    // 0x14244f857: shr r11, cl
    r11 = t77;

    // 0x14244f85a: xor rax, rsi
    rax = t78;

    // 0x14244f85d: imul rax, rdi
    rax = t79;

    // 0x14244f861: xor r11, rdx
    r11 = t80;

    // 0x14244f864: imul r11, r10
    r11 = t81;

    // 0x14244f868: xor rax, r11
    rax = t82;

    // 0x14244f878: sete dil
    rdi = t83;

    // 0x14244f88e: mov rdx, r14
    rdx = v3306;

    // 0x14244f891: xor rdx, rax
    rdx = t84;

    // 0x14244f894: imul rdx, rax
    rdx = t85;

    // 0x14244f898: mov rcx, rdx
    rcx = v3777;

    // 0x14244f89b: shr rcx, 0x3c
    rcx = t86;

    // 0x14244f89f: mov rsi, rdx
    rsi = v3777;

    // 0x14244f8a2: shr rsi, 0x20
    rsi = t87;

    // 0x14244f8a6: shr rsi, cl
    rsi = t88;

    // 0x14244f8a9: xor rsi, rdx
    rsi = t89;

    // 0x14244f8ac: imul rsi, rax
    rsi = t90;

    // 0x14244f8b0: xor rsi, r11
    rsi = t91;

    // 0x14244f8c7: sete r10b
    r10 = t92;

    // 0x14244f8dc: mov rdx, r14
    rdx = v3306;

    // 0x14244f8df: xor rdx, rax
    rdx = t93;

    // 0x14244f8e2: imul rdx, rax
    rdx = t94;

    // 0x14244f8e6: mov rcx, rdx
    rcx = v3862;

    // 0x14244f8e9: shr rcx, 0x3c
    rcx = t95;

    // 0x14244f8ed: mov rsi, rdx
    rsi = v3862;

    // 0x14244f8f0: shr rsi, 0x20
    rsi = t96;

    // 0x14244f8f4: shr rsi, cl
    rsi = t97;

    // 0x14244f8f7: xor rsi, rdx
    rsi = t98;

    // 0x14244f8fa: imul rsi, rax
    rsi = t99;

    // 0x14244f8fe: xor rsi, r11
    rsi = t100;

    // 0x14244f90e: sete dl
    rdx = t101;

    // 0x14244f928: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2951;

    // 0x14244f92e: or rcx, rax
    rcx = v3945;

    // 0x14244f931: mov eax, edx
    rax = t102;

    // 0x14244f933: and al, r10b
    rax = t103;

    // 0x14244f936: and al, dil
    rax = t104;

    // 0x14244f939: movzx eax, al
    rax = t105;

    // 0x14244f93c: and eax, esi
    rax = t106;

    // 0x14244f93e: or rax, rcx
    rax = t107;

    // 0x14244f941: and bl, r12b
    rbx = t108;

    // 0x14244f944: and bl, byte ptr [rbp - 0x30]
    rbx = t109;

    // 0x14244f947: movzx esi, bl
    rsi = t110;

    // 0x14244f94a: and esi, dword ptr [rbp - 0x40]
    rsi = t111;

    // 0x14244f94d: or rsi, rax
    rsi = t112;

    // 0x14244f95a: imul r10, rsi
    r10 = t113;

    // 0x14244f968: mov rax, rsi
    rax = v4021;

    // 0x14244f96b: mul rcx
    rax = t114;
    rdx = t115;

    // 0x14244f96e: mov r14, r13
    r14 = v2792;

    // 0x14244f971: mov r13, rax
    r13 = v4038;

    // 0x14244f974: mov rcx, rdx
    rcx = v4039;

    // 0x14244f977: add rcx, r10
    rcx = t116;

    // 0x14244f97a: or r9, qword ptr [rbp - 0x18]
    r9 = t117;

    // 0x14244f988: imul r8, rsi
    r8 = t118;

    // 0x14244f996: mov rax, rsi
    rax = v4021;

    // 0x14244f999: mul rdx
    rax = t119;
    rdx = t120;

    // 0x14244f99c: mov r11, rax
    r11 = v4074;

    // 0x14244f99f: mov r10, rdx
    r10 = v4075;

    // 0x14244f9a2: add r10, r8
    r10 = t121;

    // 0x14244f9af: imul r15, rsi
    r15 = t122;

    // 0x14244f9bd: mov rax, rsi
    rax = v4021;

    // 0x14244f9c0: mul rdx
    rax = t123;
    rdx = t124;

    // 0x14244f9c3: mov rbx, rax
    rbx = v4101;

    // 0x14244f9c6: mov r8, rdx
    r8 = v4102;

    // 0x14244f9c9: add r8, r15
    r8 = t125;

    // 0x14244f9d6: imul r15, rsi
    r15 = t126;

    // 0x14244f9e4: mov rax, rsi
    rax = v4021;

    // 0x14244f9e7: mul rdx
    rax = t127;
    rdx = t128;

    // 0x14244f9ea: mov r12, rax
    r12 = v4128;

    // 0x14244f9ed: or rdx, r15
    rdx = t129;

    // 0x14244f9fa: add r12, rsi
    r12 = t130;

    // 0x14244fa0e: adc rax, rdx
    rax = t131;

    // 0x14244fa22: add rax, rbx
    rax = t132;

    // 0x14244fa25: mov rbx, rax
    rbx = v4186;

    // 0x14244fa39: adc rax, r8
    rax = t133;

    // 0x14244fa4d: add rdi, r11
    rdi = t134;

    // 0x14244fa61: adc rax, r10
    rax = t135;

    // 0x14244fa6d: or r9, qword ptr [rbp - 0x28]
    r9 = t136;

    // 0x14244fa71: sete al
    rax = t137;

    // 0x14244fa89: add rsi, r13
    rsi = t138;

    // 0x14244fa9d: adc rax, rcx
    rax = t139;

    // 0x14244facd: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x14244fadf: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14244faf2: mov rax, qword ptr [r14 + 0x50]
    rax = v2054;

    // 0x14244fafa: mov r15, qword ptr [r14 + 0xa8]
    r15 = v2315;

    // 0x14244fb0f: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x14244fb1d: mov rax, qword ptr [r14 + 0xf0]
    rax = v2406;

    // 0x14244fb2b: mov rax, qword ptr [r14 + 0xf8]
    rax = v2053;

    // 0x14244fb36: mov rax, qword ptr [r14 + 0x100]
    rax = v2055;

    // 0x14244fb44: mov rcx, qword ptr [r14 + 0x120]
    rcx = v2057;

    // 0x14244fb52: mov rax, qword ptr [r14 + 0x150]
    rax = v2403;

    // 0x14244fb60: mov rax, qword ptr [r14 + 0x158]
    rax = v2059;

    // 0x14244fb7c: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x14244fbbb: mov r8, qword ptr [rbp - 0x48]
    r8 = v2915;

    // 0x14244fbd1: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2809;

    // 0x14244fbdb: mov r9, qword ptr [rbp - 0x10]
    r9 = v2866;

    // 0x14244fc1b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v2851;

    // 0x14244fc22: imul r8, rdx
    r8 = v4622;

    // 0x14244fc44: mov r10, r15
    r10 = v4429;

    // 0x14244fc47: mov r14, qword ptr [rbp - 0xd8]
    r14 = v2796;

    // 0x14244fc6d: imul r9, qword ptr [rbp - 0x20]
    r9 = v4757;

    // 0x14244fca1: mov rcx, rdi
    rcx = v4819;

    // 0x14244fcb7: mov r11, qword ptr [rbp - 0x40]
    r11 = v3011;

    // 0x14244fcc1: imul r9, rcx
    r9 = v4839;

    // 0x14244fcd5: mov rax, qword ptr [rbp - 0xf8]
    rax = v4483;

    // 0x14244fced: mov r9, rdi
    r9 = v4819;

    // 0x14244fd00: imul r10, rcx
    r10 = v4916;

    // 0x14244fd14: mov rax, qword ptr [rbp - 0x68]
    rax = v4416;

    // 0x14244fd29: mov r8, rdi
    r8 = v4819;

    // 0x14244fd3c: imul r9, rcx
    r9 = v4980;

    // 0x14244fd50: mov rax, qword ptr [rbp - 0x58]
    rax = v4470;

    // 0x14244fd65: mov r8, rdi
    r8 = v4819;

    // 0x14244fd78: imul r9, rcx
    r9 = v5044;

    // 0x14244fd8c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4403;

    // 0x14244fda1: mov r8, rdi
    r8 = v4819;

    // 0x14244fdb4: imul r9, rcx
    r9 = v5108;

    // 0x14244fdc8: mov rax, qword ptr [rbp - 0x38]
    rax = v3306;

    // 0x14244fddd: mov r8, rdi
    r8 = v4819;

    // 0x14244fdf0: imul r9, rcx
    r9 = v5172;

    // 0x14244fe04: mov rax, qword ptr [rbp - 0xf0]
    rax = v4522;

    // 0x14244fe1c: mov r8, rdi
    r8 = v4819;

    // 0x14244fe2f: imul r9, rcx
    r9 = v5236;

    // 0x14244fe43: mov rax, qword ptr [rbp - 0x100]
    rax = v4496;

    // 0x14244fe5b: mov r8, rdi
    r8 = v4819;

    // 0x14244fe6e: imul r9, rcx
    r9 = v5300;

    // 0x14244fe82: mov rax, qword ptr [rbp - 0xd0]
    rax = v4509;

    // 0x14244fe9a: mov r8, rdi
    r8 = v4819;

    // 0x14244fead: imul r9, rcx
    r9 = v5364;

    // 0x14244fed3: mov r8, rdi
    r8 = v4819;

    // 0x14244fee6: imul r9, rcx
    r9 = v5434;

    // 0x14244ff0c: mov r8, rdi
    r8 = v4819;

    // 0x14244ff1f: imul r9, rcx
    r9 = v5504;

    // 0x14244ff45: mov r8, rdi
    r8 = v4819;

    // 0x14244ff58: imul r9, rcx
    r9 = v5574;

    // 0x14244ff7e: mov r8, rdi
    r8 = v4819;

    // 0x14244ff91: imul r9, rcx
    r9 = v5644;

    // 0x14244ffb7: mov rsi, rdi
    rsi = v4819;

    // 0x14244ffe7: imul r8, rcx
    r8 = v5714;

    // 0x14244ffee: mov r10, rax
    r10 = v5741;

    // 0x142450010: mov r8, r14
    r8 = v4721;

    // 0x14245003d: imul rsi, rdx
    rsi = v5844;

    // 0x142450054: imul r8, r11
    r8 = v5874;

    // 0x142450058: mov rax, r11
    rax = v4849;

    // 0x142450081: mov r15, qword ptr [rbp - 0x20]
    r15 = v2951;

    // 0x142450085: imul r9, r15
    r9 = v5915;

    // 0x142450099: mov r8, r10
    r8 = v5761;

    // 0x1424500af: imul r9, rdx
    r9 = v5982;

    // 0x1424500e6: imul r10, r15
    r10 = v6021;

    // 0x142450108: mov r8, qword ptr [rbp - 0x10]
    r8 = v2866;

    // 0x14245011c: imul rdi, rcx
    rdi = v6101;

    // 0x142450130: mov r8, rbx
    r8 = v5074;

    // 0x14245013a: mov rcx, r8
    rcx = v6140;

    // 0x142450141: mov r9, r8
    r9 = v6140;

    // 0x142450158: mov r11, rbx
    r11 = v5074;

    // 0x142450162: mov rcx, r11
    rcx = v6187;

    // 0x142450169: mov r8, r11
    r8 = v6187;

    // 0x14245018b: mov r11, rbx
    r11 = v5074;

    // 0x14245018e: mov r15, rbx
    r15 = v5074;

    // 0x142450198: mov rcx, r11
    rcx = v6251;

    // 0x14245019f: mov rbx, r11
    rbx = v6251;

    // 0x1424501d7: mov r11, r15
    r11 = v6242;

    // 0x1424501e1: mov rcx, r11
    rcx = v6328;

    // 0x1424501e8: mov rbx, r11
    rbx = v6328;

    // 0x14245021b: mov r10, r15
    r10 = v6242;

    // 0x142450225: mov rcx, r10
    rcx = v6411;

    // 0x14245022c: mov r11, r10
    r11 = v6411;

    // 0x142450257: mov r15, qword ptr [rcx + rsi]
    r15 = v5733;

    // 0x142450265: mov r11, rcx
    r11 = v6476;

    // 0x142450272: mov rcx, rdx
    rcx = v4690;

    // 0x142450278: mov rsi, r8
    rsi = v6500;

    // 0x14245027f: mov r10, qword ptr [rbp - 0x28]
    r10 = v4284;

    // 0x142450283: and r10d, ecx
    r10 = t140;

    // 0x142450290: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2794;

    // 0x142450297: mov r9, r14
    r9 = v6532;

    // 0x14245029a: xor r9, r8
    r9 = t141;

    // 0x14245029d: imul r9, r8
    r9 = t142;

    // 0x1424502a1: mov rcx, r9
    rcx = v6543;

    // 0x1424502a4: shr rcx, 0x3c
    rcx = t143;

    // 0x1424502a8: mov rdx, r9
    rdx = v6543;

    // 0x1424502ab: shr rdx, 0x20
    rdx = t144;

    // 0x1424502af: shr rdx, cl
    rdx = t145;

    // 0x1424502b2: xor rdx, r9
    rdx = t146;

    // 0x1424502b5: imul rdx, r8
    rdx = t147;

    // 0x1424502b9: xor rdx, qword ptr [rbp - 0xb0]
    rdx = t148;

    // 0x1424502c0: mov r8, rdx
    r8 = v6583;

    // 0x1424502d8: sub rcx, rdi
    rcx = v6607;

    // 0x1424502db: imul rcx, rsi
    rcx = v6609;

    // 0x1424502df: add rcx, rdi
    rcx = v6617;

    // 0x1424502e2: sub r8, rcx
    r8 = t149;

    // 0x1424502ef: add rdi, r8
    rdi = t150;

    // 0x1424502f2: imul rdi, r10
    rdi = t151;

    // 0x1424502f6: mov rsi, r10
    rsi = v6523;

    // 0x1424502fd: add rdi, rcx
    rdi = t152;

    // 0x142450300: mov cl, byte ptr [rbp - 1]
    rcx = t153;

    // 0x142450303: and cl, byte ptr [rbp - 0x30]
    rcx = t154;

    // 0x142450306: and cl, byte ptr [rbp - 0x60]
    rcx = t155;

    // 0x14245030e: movzx ecx, cl
    rcx = t156;

    // 0x142450311: and ecx, eax
    rcx = t157;

    // 0x142450313: mov rdx, rcx
    rdx = v6702;

    // 0x142450320: mov r12, qword ptr [rbp - 0x38]
    r12 = v3306;

    // 0x142450324: mov r9, r12
    r9 = v6713;

    // 0x142450327: xor r9, r8
    r9 = t158;

    // 0x14245032a: imul r9, r8
    r9 = t159;

    // 0x14245032e: mov rcx, r9
    rcx = v6724;

    // 0x142450331: shr rcx, 0x3c
    rcx = t160;

    // 0x142450335: mov r10, r9
    r10 = v6724;

    // 0x142450338: shr r10, 0x20
    r10 = t161;

    // 0x14245033c: shr r10, cl
    r10 = t162;

    // 0x14245033f: xor r10, r9
    r10 = t163;

    // 0x142450342: imul r10, r8
    r10 = t164;

    // 0x142450346: xor r10, qword ptr [rbp - 0xa0]
    r10 = t165;

    // 0x142450357: sub r8, rdi
    r8 = t166;

    // 0x142450361: imul r8, rax
    r8 = v6773;

    // 0x142450365: sub r10, rdi
    r10 = t167;

    // 0x142450368: sub r10, r8
    r10 = t168;

    // 0x142450375: add r9, r10
    r9 = t169;

    // 0x142450382: mov rbx, r12
    rbx = v6713;

    // 0x142450385: xor rbx, r11
    rbx = t170;

    // 0x142450388: imul rbx, r11
    rbx = t171;

    // 0x14245038c: mov rcx, rbx
    rcx = v6835;

    // 0x14245038f: shr rcx, 0x3c
    rcx = t172;

    // 0x142450393: mov rax, rbx
    rax = v6835;

    // 0x142450396: shr rax, 0x20
    rax = t173;

    // 0x14245039a: shr rax, cl
    rax = t174;

    // 0x14245039d: xor rax, rbx
    rax = t175;

    // 0x1424503a0: imul rax, r11
    rax = t176;

    // 0x1424503a4: xor rax, qword ptr [rbp - 0x98]
    rax = t177;

    // 0x1424503af: mov r10, rdx
    r10 = v6709;

    // 0x1424503b2: imul r9, rdx
    r9 = t178;

    // 0x1424503b6: lea rcx, [r8 + r9]
    rcx = t179;

    // 0x1424503ba: add rcx, rdi
    rcx = t180;

    // 0x1424503bd: mov r11, rax
    r11 = v6875;

    // 0x1424503c0: sub r11, rdi
    r11 = t181;

    // 0x1424503c3: sub r11, r8
    r11 = t182;

    // 0x1424503c6: sub r11, r9
    r11 = t183;

    // 0x1424503c9: mov al, byte ptr [rbp - 0x88]
    rax = t184;

    // 0x1424503cf: and al, byte ptr [rbp - 0x80]
    rax = t185;

    // 0x1424503d2: and al, byte ptr [rbp - 0x90]
    rax = t186;

    // 0x1424503d8: movzx edx, al
    rdx = t187;

    // 0x1424503db: mov rax, qword ptr [rbp - 0x20]
    rax = v2951;

    // 0x1424503df: and edx, eax
    rdx = t188;

    // 0x1424503e1: mov r9, rdx
    r9 = v6958;

    // 0x1424503f3: sub rdi, rcx
    rdi = t189;

    // 0x1424503f9: imul rdi, rbx
    rdi = v6978;

    // 0x1424503fd: sub r11, rdi
    r11 = t190;

    // 0x14245040a: add r8, r11
    r8 = t191;

    // 0x14245040d: add rcx, qword ptr [rbp - 0x108]
    rcx = t192;

    // 0x142450414: add rcx, rdi
    rcx = t193;

    // 0x142450421: add rax, rcx
    rax = t194;

    // 0x142450424: imul r8, rdx
    r8 = t195;

    // 0x142450428: add rax, r8
    rax = t196;

    // 0x14245043b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4586;

    // 0x142450442: sub r15, rdi
    r15 = v6470;

    // 0x142450445: mov rcx, rsi
    rcx = v6651;

    // 0x142450448: or rcx, qword ptr [rbp - 0x10]
    rcx = t197;

    // 0x14245044c: imul rcx, r15
    rcx = t198;

    // 0x142450450: add rcx, rdi
    rcx = v7102;

    // 0x142450460: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4429;

    // 0x142450467: sub rdi, rcx
    rdi = t199;

    // 0x14245046a: add rdi, rsi
    rdi = t200;

    // 0x14245046d: mov r12, r10
    r12 = v6893;

    // 0x142450470: mov r13, r10
    r13 = v6893;

    // 0x142450477: mov r15, qword ptr [rbp - 0x30]
    r15 = v6781;

    // 0x14245047b: or r12, r15
    r12 = t201;

    // 0x14245047e: mov rsi, r14
    rsi = v6532;

    // 0x142450481: sub rsi, rcx
    rsi = t202;

    // 0x142450484: mov rax, rsi
    rax = v7167;

    // 0x142450487: imul rax, r12
    rax = t203;

    // 0x14245048b: sub rdi, rax
    rdi = t204;

    // 0x142450498: add r8, rdi
    r8 = t205;

    // 0x14245049b: sub rsi, rax
    rsi = t206;

    // 0x14245049e: add rax, rcx
    rax = t207;

    // 0x1424504a1: imul r8, rbx
    r8 = v7191;

    // 0x1424504a5: sub rsi, r8
    rsi = t208;

    // 0x1424504a8: add rax, r8
    rax = t209;

    // 0x1424504ab: imul rsi, rdx
    rsi = t210;

    // 0x1424504af: add rax, rsi
    rax = t211;

    // 0x1424504b9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4324;

    // 0x1424504bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4377;

    // 0x1424504c5: mov rax, qword ptr [rbp - 0x128]
    rax = v4303;

    // 0x1424504d6: add rdx, rcx
    rdx = v7262;

    // 0x1424504d9: add rdx, qword ptr [rbp - 0x130]
    rdx = v4630;

    // 0x1424504ed: mov r14, rcx
    r14 = v7311;

    // 0x1424504fc: mov dl, byte ptr [rbp - 0xa8]
    rdx = t212;

    // 0x142450502: or dl, cl
    rdx = t212;

    // 0x142450504: and dl, al
    rdx = t213;

    // 0x142450506: mov rax, qword ptr [rbp - 0x18]
    rax = v4403;

    // 0x14245050a: mov rdi, qword ptr [rbp - 0x138]
    rdi = v4390;

    // 0x142450511: sub rax, rdi
    rax = t214;

    // 0x14245051b: mov rcx, r9
    rcx = v6965;

    // 0x142450522: or rcx, rbx
    rcx = t215;

    // 0x142450529: or r12, rcx
    r12 = t216;

    // 0x14245052c: movzx ecx, dl
    rcx = t217;

    // 0x14245052f: or rcx, r12
    rcx = t218;

    // 0x142450539: imul rax, rcx
    rax = t219;

    // 0x14245053d: add rax, rdi
    rax = t220;

    // 0x142450544: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4509;

    // 0x14245054b: sub rdi, rcx
    rdi = t221;

    // 0x14245054e: mov r11, qword ptr [rbp - 0x10]
    r11 = v6500;

    // 0x142450552: mov r8, r11
    r8 = v7469;

    // 0x142450558: mov r10, qword ptr [rbp - 0x28]
    r10 = v6523;

    // 0x14245055c: or r8, r10
    r8 = t222;

    // 0x14245055f: mov rax, r8
    rax = v7482;

    // 0x142450562: or rax, r13
    rax = t223;

    // 0x142450569: imul rax, rdi
    rax = t224;

    // 0x14245056d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4470;

    // 0x142450571: sub rdx, rcx
    rdx = t225;

    // 0x142450574: add rcx, rax
    rcx = t226;

    // 0x142450577: sub rdx, rax
    rdx = t227;

    // 0x14245057a: sub rdi, rax
    rdi = t228;

    // 0x14245057d: imul rdx, rbx
    rdx = v7531;

    // 0x142450581: add rcx, rdx
    rcx = t229;

    // 0x142450584: sub rdi, rdx
    rdi = t230;

    // 0x142450587: imul rdi, r9
    rdi = t231;

    // 0x14245058b: add rdi, rcx
    rdi = t232;

    // 0x142450598: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4548;

    // 0x14245059f: mov rdx, rcx
    rdx = v7581;

    // 0x1424505a2: and rdx, rax
    rdx = t233;

    // 0x1424505a5: lea rsi, [rcx + 0x10]
    rsi = t234;

    // 0x1424505a9: and rsi, rax
    rsi = t235;

    // 0x1424505b4: shr rcx, 0x26
    rcx = t236;

    // 0x1424505bb: adc ecx, 0
    rcx = t237;

    // 0x1424505be: shl rcx, 0x26
    rcx = t238;

    // 0x1424505c2: or rcx, rsi
    rcx = t239;

    // 0x1424505cf: imul rax, rcx
    rax = t240;

    // 0x1424505d3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3306;

    // 0x1424505d7: sub rax, rdx
    rax = t241;

    // 0x1424505da: imul rax, r11
    rax = v7665;

    // 0x1424505de: sub rcx, rdx
    rcx = t242;

    // 0x1424505e1: sub rcx, rax
    rcx = t243;

    // 0x1424505e4: imul rcx, r10
    rcx = t244;

    // 0x1424505e8: add rcx, rax
    rcx = t245;

    // 0x1424505eb: add rdx, rcx
    rdx = t246;

    // 0x1424505ee: neg rcx
    rcx = t247;

    // 0x1424505f5: imul rcx, r12
    rcx = t248;

    // 0x1424505f9: add rcx, rdx
    rcx = t249;

    // 0x142450606: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4429;

    // 0x14245061e: imul rdx, r11
    rdx = v7754;

    // 0x14245062c: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2809;

    // 0x142450646: imul rsi, r10
    rsi = t250;

    // 0x14245064a: add rsi, rdx
    rsi = t251;

    // 0x14245064d: lea rax, [rsi + r9]
    rax = t252;

    // 0x142450651: neg rsi
    rsi = t253;

    // 0x142450654: imul rsi, r12
    rsi = t254;

    // 0x142450658: add rsi, rax
    rsi = t255;

    // 0x14245065b: mov r9, qword ptr [rbp - 0x158]
    r9 = v4251;

    // 0x142450662: mov rdx, qword ptr [rbp - 0x150]
    rdx = v4431;

    // 0x14245066d: mov rax, qword ptr [rbp - 0x140]
    rax = v4230;

    // 0x14245067b: mov r10, rdx
    r10 = v7840;

    // 0x14245067e: add r10, r9
    r10 = v7833;

    // 0x142450681: add r10, qword ptr [rbp - 0x148]
    r10 = v4645;

    // 0x14245068d: mov r9, qword ptr [rbp - 0x48]
    r9 = v4586;

    // 0x142450697: mov r12, r9
    r12 = v7875;

    // 0x1424506ce: or r9, rax
    r9 = v7952;

    // 0x1424506fd: mov r12, qword ptr [rbp - 0x160]
    r12 = v4043;

    // 0x142450704: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v7040;

    // 0x14245070f: mov rax, qword ptr [rbp - 0x90]
    rax = v7239;

    // 0x14245071b: mov rax, qword ptr [rbp - 0x88]
    rax = v7268;

    // 0x142450727: mov rax, qword ptr [rbp - 0x80]
    rax = v7292;

    // 0x142450735: mov rax, qword ptr [rbp - 0x18]
    rax = v7440;

    // 0x142450756: mov rax, qword ptr [rbp - 0x38]
    rax = v7839;

    // 0x14245077e: or rax, r13
    rax = v8203;

    // 0x142450781: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4444;

    // 0x142450788: sub rcx, rax
    rcx = v8217;

    // 0x14245078b: mov r14, qword ptr [rbp - 0x78]
    r14 = v7389;

    // 0x14245078f: or r8, r14
    r8 = t256;

    // 0x142450792: mov r10, qword ptr [rbp - 0x60]
    r10 = v6893;

    // 0x142450796: or r8, r10
    r8 = t257;

    // 0x142450799: imul r8, rcx
    r8 = t258;

    // 0x14245079d: add r8, rax
    r8 = v8245;

    // 0x1424507d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v6500;

    // 0x1424507db: imul rdx, r8
    rdx = v8293;

    // 0x1424507e2: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5741;

    // 0x1424507f6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6523;

    // 0x1424507fa: imul rax, rdi
    rax = t259;

    // 0x1424507fe: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4457;

    // 0x142450808: sub rcx, rax
    rcx = t260;

    // 0x14245080b: mov rsi, rcx
    rsi = v8351;

    // 0x142450818: add rcx, rsi
    rcx = t261;

    // 0x14245081b: imul rcx, qword ptr [rbp - 0x70]
    rcx = t262;

    // 0x142450820: add rax, rdx
    rax = t263;

    // 0x14245082d: add rdx, rax
    rdx = t264;

    // 0x142450830: add rdx, rcx
    rdx = t265;

    // 0x14245083b: mov rax, qword ptr [rbp - 0xf8]
    rax = v4483;

    // 0x142450842: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4548;

    // 0x142450849: sub rax, r9
    rax = t266;

    // 0x14245084c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7418;

    // 0x142450853: imul rax, rdx
    rax = t267;

    // 0x142450857: add rax, r9
    rax = t268;

    // 0x142450862: mov rax, qword ptr [rbp - 0x110]
    rax = v2981;

    // 0x142450869: or rax, qword ptr [rbp - 0x58]
    rax = v7601;

    // 0x14245086d: or rax, r10
    rax = v8236;

    // 0x142450870: or rax, r14
    rax = t269;

    // 0x142450873: mov rcx, rax
    rcx = v8465;

    // 0x142450880: imul rax, rcx
    rax = t270;

    // 0x14245088e: add rcx, rax
    rcx = t271;

    // 0x142450891: imul rcx, qword ptr [rbp - 0x100]
    rcx = t272;

    // 0x1424508a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v2794;

    // 0x1424508a8: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4522;

    // 0x1424508af: sub rcx, rax
    rcx = t273;

    // 0x1424508b2: imul rcx, rdx
    rcx = t274;

    // 0x1424508b6: add rcx, rax
    rcx = t275;

    // 0x1424508c1: mov rax, qword ptr [rbp - 0x180]
    rax = v4186;

    // 0x1424508c8: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4535;

    // 0x1424508d2: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4209;

    // 0x1424508dd: add rdx, rcx
    rdx = v8551;

    // 0x1424508e0: add rdx, qword ptr [rbp - 0x188]
    rdx = v4660;

    // 0x142450903: and eax, dword ptr [rbp - 0x50]
    rax = t276;

    // 0x142450906: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4795;

    // 0x14245090d: sub r9, rcx
    r9 = v8414;

    // 0x142450910: and eax, 1
    rax = t277;

    // 0x142450913: mov r11, qword ptr [rbp - 0x98]
    r11 = v6965;

    // 0x14245091a: or eax, r11d
    rax = t278;

    // 0x14245091d: imul rax, r9
    rax = t279;

    // 0x142450921: add rax, rcx
    rax = v8640;

    // 0x14245092c: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v4165;

    // 0x142450933: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v4561;

    // 0x14245093e: mov rax, qword ptr [rbp - 0x198]
    rax = v4144;

    // 0x142450948: add rdx, rcx
    rdx = v8667;

    // 0x14245094b: add rdx, qword ptr [rbp - 0x1a0]
    rdx = v4675;

    // 0x14245096c: add rax, qword ptr [rbp - 0xb0]
    rax = t280;

    // 0x142450973: imul rax, rdi
    rax = t281;

    // 0x142450981: sub rcx, rax
    rcx = t282;

    // 0x142450984: mov r9, qword ptr [rbp - 0x30]
    r9 = v6781;

    // 0x142450988: imul rcx, r9
    rcx = v8732;

    // 0x14245098c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6875;

    // 0x142450990: sub rdx, rax
    rdx = t283;

    // 0x142450993: sub rdx, rcx
    rdx = t284;

    // 0x142450996: mov rsi, rdx
    rsi = v8756;

    // 0x1424509a3: add rdx, rsi
    rdx = t285;

    // 0x1424509a6: add rax, qword ptr [rbp - 0x108]
    rax = t286;

    // 0x1424509ad: imul rdx, r11
    rdx = t287;

    // 0x1424509b1: add rax, rcx
    rax = t288;

    // 0x1424509be: add rcx, rax
    rcx = t289;

    // 0x1424509c1: add rcx, rdx
    rcx = t290;

    // 0x1424509d6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6476;

    // 0x1424509f9: add rdx, rcx
    rdx = v8839;

    // 0x1424509fc: imul rdx, r8
    rdx = v8841;

    // 0x142450a11: imul rsi, rdi
    rsi = t291;

    // 0x142450a15: sub rcx, rsi
    rcx = t292;

    // 0x142450a22: add rdi, rcx
    rdi = t293;

    // 0x142450a25: imul rdi, r9
    rdi = v8879;

    // 0x142450a29: sub rcx, rdi
    rcx = t294;

    // 0x142450a36: add r9, rcx
    r9 = t295;

    // 0x142450a39: imul r9, r10
    r9 = t296;

    // 0x142450a3d: sub rcx, r9
    rcx = t297;

    // 0x142450a4a: add r10, rcx
    r10 = t298;

    // 0x142450a4d: imul r10, qword ptr [rbp - 0x20]
    r10 = v8923;

    // 0x142450a52: sub rcx, r10
    rcx = t299;

    // 0x142450a55: add rcx, r8
    rcx = t300;

    // 0x142450a58: imul rcx, r11
    rcx = t301;

    // 0x142450a5c: add rax, qword ptr [rbp - 0xd8]
    rax = v2796;

    // 0x142450a66: add rax, rsi
    rax = t302;

    // 0x142450a69: add rax, rdi
    rax = t303;

    // 0x142450a6c: add rax, r9
    rax = t304;

    // 0x142450a6f: add rax, r10
    rax = t305;

    // 0x142450a72: add rax, rcx
    rax = t306;

    // 0x142450a7f: add rcx, rax
    rcx = t307;

    // 0x142450a82: add rcx, rbx
    rcx = t308;

    // 0x142450a8c: pop rbp
    rbp = v2057;

    // 0x14049256f: mov rsp, r12
    rsp = v8051;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8066;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7571;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8116;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7736;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8249;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8393;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8430;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8490;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8521;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8644;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v9061;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v9111;

    // 0x14001ac30: mov rdi, rcx
    rdi = v9055;

    // 0x14001ac3d: imul rdx, rax
    rdx = t309;

    // 0x14001ac41: mov r15, rdx
    r15 = v9328;

    // 0x14001ac44: shr r15, 0x20
    r15 = t310;

    // 0x14001ac48: mov rcx, rdx
    rcx = v9328;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t311;

    // 0x14001ac4f: shr r15, cl
    r15 = t312;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t313;

    // 0x14001ac5f: imul r15, rax
    r15 = t314;

    // 0x14001ac63: xor r15, rbx
    r15 = t315;

    // 0x14001ac70: imul rax, r15
    rax = t316;

    // 0x14001ac7e: xor r8, rax
    r8 = t317;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v9399;

    // 0x14027c200: mov rax, rcx
    rax = v9401;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t318;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t319;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t327;
    *(uint8_t*)0x7fff001fee76 = t328;
    *(uint8_t*)0x7fff001fee75 = t329;
    *(uint8_t*)0x7fff001fee74 = t330;
    *(uint8_t*)0x7fff001fee73 = t331;
    *(uint8_t*)0x7fff001fee72 = t332;
    *(uint8_t*)0x7fff001fee71 = t333;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t334;
    *(uint8_t*)0x7fff001fee96 = t335;
    *(uint8_t*)0x7fff001fee95 = t336;
    *(uint8_t*)0x7fff001fee94 = t337;
    *(uint8_t*)0x7fff001fee93 = t338;
    *(uint8_t*)0x7fff001fee92 = t339;
    *(uint8_t*)0x7fff001fee91 = t340;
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
    *(uint8_t*)0x7fff001feecf = t341;
    *(uint8_t*)0x7fff001feece = t342;
    *(uint8_t*)0x7fff001feecd = t343;
    *(uint8_t*)0x7fff001feecc = t344;
    *(uint8_t*)0x7fff001feecb = t345;
    *(uint8_t*)0x7fff001feeca = t346;
    *(uint8_t*)0x7fff001feec9 = t347;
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
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001fef2f = t355;
    *(uint8_t*)0x7fff001fef2e = t356;
    *(uint8_t*)0x7fff001fef2d = t357;
    *(uint8_t*)0x7fff001fef2c = t358;
    *(uint8_t*)0x7fff001fef2b = t359;
    *(uint8_t*)0x7fff001fef2a = t360;
    *(uint8_t*)0x7fff001fef29 = t361;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t362;
    *(uint8_t*)0x7fff001fef3e = t363;
    *(uint8_t*)0x7fff001fef3d = t364;
    *(uint8_t*)0x7fff001fef3c = t365;
    *(uint8_t*)0x7fff001fef3b = t366;
    *(uint8_t*)0x7fff001fef3a = t367;
    *(uint8_t*)0x7fff001fef39 = t368;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t369;
    *(uint8_t*)0x7fff001fef46 = t370;
    *(uint8_t*)0x7fff001fef45 = t371;
    *(uint8_t*)0x7fff001fef44 = t372;
    *(uint8_t*)0x7fff001fef43 = t373;
    *(uint8_t*)0x7fff001fef42 = t374;
    *(uint8_t*)0x7fff001fef41 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t383;
    *(uint8_t*)0x7fff001fef96 = t384;
    *(uint8_t*)0x7fff001fef95 = t385;
    *(uint8_t*)0x7fff001fef94 = t386;
    *(uint8_t*)0x7fff001fef93 = t387;
    *(uint8_t*)0x7fff001fef92 = t388;
    *(uint8_t*)0x7fff001fef91 = t389;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t390;
    *(uint8_t*)0x7fff001fef9e = t391;
    *(uint8_t*)0x7fff001fef9d = t392;
    *(uint8_t*)0x7fff001fef9c = t393;
    *(uint8_t*)0x7fff001fef9b = t394;
    *(uint8_t*)0x7fff001fef9a = t395;
    *(uint8_t*)0x7fff001fef99 = t396;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t397;
    *(uint8_t*)0x7fff001fefb6 = t398;
    *(uint8_t*)0x7fff001fefb5 = t399;
    *(uint8_t*)0x7fff001fefb4 = t400;
    *(uint8_t*)0x7fff001fefb3 = t401;
    *(uint8_t*)0x7fff001fefb2 = t402;
    *(uint8_t*)0x7fff001fefb1 = t403;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140459eea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b92ed: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b92fe: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14244f52f: push rbp
    *(uint8_t*)0x7fff001fee37 = t376;
    *(uint8_t*)0x7fff001fee36 = t377;
    *(uint8_t*)0x7fff001fee35 = t378;
    *(uint8_t*)0x7fff001fee34 = t379;
    *(uint8_t*)0x7fff001fee33 = t380;
    *(uint8_t*)0x7fff001fee32 = t381;
    *(uint8_t*)0x7fff001fee31 = t382;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14244f54a: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2796;

    // 0x14244f570: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdfb920a71a674a4f;

    // 0x14244f583: cmp r15, rax
    *(bytes<0>*)<sym> = 0xdfb920a71a674a50;

    // 0x14244f589: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v2851;

    // 0x14244f59a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2866;

    // 0x14244f5b8: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2915;

    // 0x14244f5c8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1cc90892d29ad508;

    // 0x14244f5ce: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x14244f5de: cmp r15, rax
    *(bytes<0>*)<sym> = 0x292b88add658f03d;

    // 0x14244f5e4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2981;

    // 0x14244f5f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x292b88add658f03e;

    // 0x14244f5fd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3011;

    // 0x14244f669: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t404;
    *(uint8_t*)0x7fff001fee1e = t405;
    *(uint8_t*)0x7fff001fee1d = t406;
    *(uint8_t*)0x7fff001fee1c = t407;
    *(uint8_t*)0x7fff001fee1b = t408;
    *(uint8_t*)0x7fff001fee1a = t409;
    *(uint8_t*)0x7fff001fee19 = t410;
    *(uint64_t*)0x7fff001fee18 = v3135;

    // 0x14244f677: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t411;
    *(uint8_t*)0x7fff001fed4e = t412;
    *(uint8_t*)0x7fff001fed4d = t413;
    *(uint8_t*)0x7fff001fed4c = t414;
    *(uint8_t*)0x7fff001fed4b = t415;
    *(uint8_t*)0x7fff001fed4a = t416;
    *(uint8_t*)0x7fff001fed49 = t417;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x14244f6a3: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t418;
    *(uint8_t*)0x7fff001fed86 = t419;
    *(uint8_t*)0x7fff001fed85 = t420;
    *(uint8_t*)0x7fff001fed84 = t421;
    *(uint8_t*)0x7fff001fed83 = t422;
    *(uint8_t*)0x7fff001fed82 = t423;
    *(uint8_t*)0x7fff001fed81 = t424;
    *(uint64_t*)0x7fff001fed80 = v3111;

    // 0x14244f723: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t425;
    *(uint8_t*)0x7fff001fee0e = t426;
    *(uint8_t*)0x7fff001fee0d = t427;
    *(uint8_t*)0x7fff001fee0c = t428;
    *(uint8_t*)0x7fff001fee0b = t429;
    *(uint8_t*)0x7fff001fee0a = t430;
    *(uint8_t*)0x7fff001fee09 = t431;
    *(uint64_t*)0x7fff001fee08 = v3346;

    // 0x14244f75d: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0xf6;
    *(uint8_t*)0x7fff001fed6e = 0x25;
    *(uint8_t*)0x7fff001fed6d = 0x13;
    *(uint8_t*)0x7fff001fed6c = 0x1b;
    *(uint8_t*)0x7fff001fed6b = 0x1e;
    *(uint8_t*)0x7fff001fed6a = 0x7b;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v2809;

    // 0x14244f77c: cmp rsi, rax
    *(bytes<0>*)<sym> = t432;

    // 0x14244f7b2: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t433;
    *(uint8_t*)0x7fff001fed96 = t434;
    *(uint8_t*)0x7fff001fed95 = t435;
    *(uint8_t*)0x7fff001fed94 = t436;
    *(uint8_t*)0x7fff001fed93 = t437;
    *(uint8_t*)0x7fff001fed92 = t438;
    *(uint8_t*)0x7fff001fed91 = t439;
    *(uint64_t*)0x7fff001fed90 = v3371;

    // 0x14244f7c3: cmp rsi, rax
    *(bytes<0>*)<sym> = t440;

    // 0x14244f7ca: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t441;
    *(uint8_t*)0x7fff001fee2f = t441;

    // 0x14244f807: cmp rsi, rax
    *(bytes<0>*)<sym> = t442;

    // 0x14244f875: cmp rax, rcx
    *(bytes<0>*)<sym> = t443;

    // 0x14244f88a: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint64_t*)0x7fff001fedf8 = v3306;

    // 0x14244f8b3: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t451;
    *(uint8_t*)0x7fff001fed9e = t452;
    *(uint8_t*)0x7fff001fed9d = t453;
    *(uint8_t*)0x7fff001fed9c = t454;
    *(uint8_t*)0x7fff001fed9b = t455;
    *(uint8_t*)0x7fff001fed9a = t456;
    *(uint8_t*)0x7fff001fed99 = t457;
    *(uint64_t*)0x7fff001fed98 = v3728;

    // 0x14244f8c4: cmp rsi, rax
    *(bytes<0>*)<sym> = t458;

    // 0x14244f90b: cmp rsi, rax
    *(bytes<0>*)<sym> = t459;

    // 0x14244f931: mov eax, edx
    *(bytes<0>*)<sym> = t460;

    // 0x14244f939: movzx eax, al
    *(bytes<0>*)<sym> = t461;
    *(bytes<0>*)<sym> = t462;

    // 0x14244f93c: and eax, esi
    *(bytes<0>*)<sym> = t463;

    // 0x14244f947: movzx esi, bl
    *(bytes<0>*)<sym> = t464;
    *(bytes<0>*)<sym> = t465;

    // 0x14244f94a: and esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t466;

    // 0x14244f9fd: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = t467;
    *(uint8_t*)0x7fff001fec9e = t468;
    *(uint8_t*)0x7fff001fec9d = t469;
    *(uint8_t*)0x7fff001fec9c = t470;
    *(uint8_t*)0x7fff001fec9b = t471;
    *(uint8_t*)0x7fff001fec9a = t472;
    *(uint8_t*)0x7fff001fec99 = t473;
    *(uint64_t*)0x7fff001fec98 = v4144;

    // 0x14244fa11: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = t474;
    *(uint8_t*)0x7fff001fec7e = t475;
    *(uint8_t*)0x7fff001fec7d = t476;
    *(uint8_t*)0x7fff001fec7c = t477;
    *(uint8_t*)0x7fff001fec7b = t478;
    *(uint8_t*)0x7fff001fec7a = t479;
    *(uint8_t*)0x7fff001fec79 = t480;
    *(uint64_t*)0x7fff001fec78 = v4165;

    // 0x14244fa28: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t481;
    *(uint8_t*)0x7fff001fecb6 = t482;
    *(uint8_t*)0x7fff001fecb5 = t483;
    *(uint8_t*)0x7fff001fecb4 = t484;
    *(uint8_t*)0x7fff001fecb3 = t485;
    *(uint8_t*)0x7fff001fecb2 = t486;
    *(uint8_t*)0x7fff001fecb1 = t487;
    *(uint64_t*)0x7fff001fecb0 = v4186;

    // 0x14244fa3c: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t488;
    *(uint8_t*)0x7fff001fec86 = t489;
    *(uint8_t*)0x7fff001fec85 = t490;
    *(uint8_t*)0x7fff001fec84 = t491;
    *(uint8_t*)0x7fff001fec83 = t492;
    *(uint8_t*)0x7fff001fec82 = t493;
    *(uint8_t*)0x7fff001fec81 = t494;
    *(uint64_t*)0x7fff001fec80 = v4209;

    // 0x14244fa50: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t495;
    *(uint8_t*)0x7fff001fecf6 = t496;
    *(uint8_t*)0x7fff001fecf5 = t497;
    *(uint8_t*)0x7fff001fecf4 = t498;
    *(uint8_t*)0x7fff001fecf3 = t499;
    *(uint8_t*)0x7fff001fecf2 = t500;
    *(uint8_t*)0x7fff001fecf1 = t501;
    *(uint64_t*)0x7fff001fecf0 = v4230;

    // 0x14244fa64: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t502;
    *(uint8_t*)0x7fff001fecde = t503;
    *(uint8_t*)0x7fff001fecdd = t504;
    *(uint8_t*)0x7fff001fecdc = t505;
    *(uint8_t*)0x7fff001fecdb = t506;
    *(uint8_t*)0x7fff001fecda = t507;
    *(uint8_t*)0x7fff001fecd9 = t508;
    *(uint64_t*)0x7fff001fecd8 = v4251;

    // 0x14244fa74: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4284;

    // 0x14244fa8c: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t509;
    *(uint8_t*)0x7fff001fed0e = t510;
    *(uint8_t*)0x7fff001fed0d = t511;
    *(uint8_t*)0x7fff001fed0c = t512;
    *(uint8_t*)0x7fff001fed0b = t513;
    *(uint8_t*)0x7fff001fed0a = t514;
    *(uint8_t*)0x7fff001fed09 = t515;
    *(uint64_t*)0x7fff001fed08 = v4303;

    // 0x14244faa0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t516;
    *(uint8_t*)0x7fff001fedbe = t517;
    *(uint8_t*)0x7fff001fedbd = t518;
    *(uint8_t*)0x7fff001fedbc = t519;
    *(uint8_t*)0x7fff001fedbb = t520;
    *(uint8_t*)0x7fff001fedba = t521;
    *(uint8_t*)0x7fff001fedb9 = t522;
    *(uint64_t*)0x7fff001fedb8 = v4324;

    // 0x14244faa4: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v4043;

    // 0x14244fad0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xbe;
    *(uint8_t*)0x7fff001fed2e = 0xcf;
    *(uint8_t*)0x7fff001fed2d = 0x2e;
    *(uint8_t*)0x7fff001fed2c = 0x18;
    *(uint8_t*)0x7fff001fed2b = 0xd7;
    *(uint8_t*)0x7fff001fed2a = 0x18;
    *(uint8_t*)0x7fff001fed29 = 0xf;
    *(uint64_t*)0x7fff001fed28 = v4364;

    // 0x14244fadb: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4377;

    // 0x14244fae3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t523;
    *(uint8_t*)0x7fff001fecfe = t524;
    *(uint8_t*)0x7fff001fecfd = t525;
    *(uint8_t*)0x7fff001fecfc = t526;
    *(uint8_t*)0x7fff001fecfb = t527;
    *(uint8_t*)0x7fff001fecfa = t528;
    *(uint8_t*)0x7fff001fecf9 = t529;
    *(uint64_t*)0x7fff001fecf8 = v4390;

    // 0x14244faee: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4403;

    // 0x14244faf6: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t530;
    *(uint8_t*)0x7fff001fedce = t531;
    *(uint8_t*)0x7fff001fedcd = t532;
    *(uint8_t*)0x7fff001fedcc = t533;
    *(uint8_t*)0x7fff001fedcb = t534;
    *(uint8_t*)0x7fff001fedca = t535;
    *(uint8_t*)0x7fff001fedc9 = t536;
    *(uint64_t*)0x7fff001fedc8 = v4416;

    // 0x14244fb08: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4431;

    // 0x14244fb16: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t537;
    *(uint8_t*)0x7fff001fecce = t538;
    *(uint8_t*)0x7fff001feccd = t539;
    *(uint8_t*)0x7fff001feccc = t540;
    *(uint8_t*)0x7fff001feccb = t541;
    *(uint8_t*)0x7fff001fecca = t542;
    *(uint8_t*)0x7fff001fecc9 = t543;
    *(uint64_t*)0x7fff001fecc8 = v4444;

    // 0x14244fb24: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4457;

    // 0x14244fb32: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t544;
    *(uint8_t*)0x7fff001fedde = t545;
    *(uint8_t*)0x7fff001feddd = t546;
    *(uint8_t*)0x7fff001feddc = t547;
    *(uint8_t*)0x7fff001feddb = t548;
    *(uint8_t*)0x7fff001fedda = t549;
    *(uint8_t*)0x7fff001fedd9 = t550;
    *(uint64_t*)0x7fff001fedd8 = v4470;

    // 0x14244fb3d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t551;
    *(uint8_t*)0x7fff001fed3e = t552;
    *(uint8_t*)0x7fff001fed3d = t553;
    *(uint8_t*)0x7fff001fed3c = t554;
    *(uint8_t*)0x7fff001fed3b = t555;
    *(uint8_t*)0x7fff001fed3a = t556;
    *(uint8_t*)0x7fff001fed39 = t557;
    *(uint64_t*)0x7fff001fed38 = v4483;

    // 0x14244fb4b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t558;
    *(uint8_t*)0x7fff001fed36 = t559;
    *(uint8_t*)0x7fff001fed35 = t560;
    *(uint8_t*)0x7fff001fed34 = t561;
    *(uint8_t*)0x7fff001fed33 = t562;
    *(uint8_t*)0x7fff001fed32 = t563;
    *(uint8_t*)0x7fff001fed31 = t564;
    *(uint64_t*)0x7fff001fed30 = v4496;

    // 0x14244fb59: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t565;
    *(uint8_t*)0x7fff001fed66 = t566;
    *(uint8_t*)0x7fff001fed65 = t567;
    *(uint8_t*)0x7fff001fed64 = t568;
    *(uint8_t*)0x7fff001fed63 = t569;
    *(uint8_t*)0x7fff001fed62 = t570;
    *(uint8_t*)0x7fff001fed61 = t571;
    *(uint64_t*)0x7fff001fed60 = v4509;

    // 0x14244fb67: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t572;
    *(uint8_t*)0x7fff001fed46 = t573;
    *(uint8_t*)0x7fff001fed45 = t574;
    *(uint8_t*)0x7fff001fed44 = t575;
    *(uint8_t*)0x7fff001fed43 = t576;
    *(uint8_t*)0x7fff001fed42 = t577;
    *(uint8_t*)0x7fff001fed41 = t578;
    *(uint64_t*)0x7fff001fed40 = v4522;

    // 0x14244fb75: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4535;

    // 0x14244fb83: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t579;
    *(uint8_t*)0x7fff001fed56 = t580;
    *(uint8_t*)0x7fff001fed55 = t581;
    *(uint8_t*)0x7fff001fed54 = t582;
    *(uint8_t*)0x7fff001fed53 = t583;
    *(uint8_t*)0x7fff001fed52 = t584;
    *(uint8_t*)0x7fff001fed51 = t585;
    *(uint64_t*)0x7fff001fed50 = v4548;

    // 0x14244fb91: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4561;

    // 0x14244fbc3: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4586;

    // 0x14244fbf3: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4630;

    // 0x14244fbfe: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4645;

    // 0x14244fc09: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4660;

    // 0x14244fc14: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4675;

    // 0x14244fc30: cmp r13, r9
    *(bytes<0>*)<sym> = 0x1cc90892d29ad507;

    // 0x14244fc83: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4795;

    // 0x14244fcdc: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fec67 = t586;
    *(uint8_t*)0x7fff001fec66 = t587;
    *(uint8_t*)0x7fff001fec65 = t588;
    *(uint8_t*)0x7fff001fec64 = t589;
    *(uint8_t*)0x7fff001fec63 = t590;
    *(uint8_t*)0x7fff001fec62 = t591;
    *(uint8_t*)0x7fff001fec61 = t592;
    *(uint64_t*)0x7fff001fec60 = v4882;

    // 0x14244fd18: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fec67 = t593;
    *(uint8_t*)0x7fff001fec66 = t594;
    *(uint8_t*)0x7fff001fec65 = t595;
    *(uint8_t*)0x7fff001fec64 = t596;
    *(uint8_t*)0x7fff001fec63 = t597;
    *(uint8_t*)0x7fff001fec62 = t598;
    *(uint8_t*)0x7fff001fec61 = t599;
    *(uint64_t*)0x7fff001fec60 = v4946;

    // 0x14244fd54: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t600;
    *(uint8_t*)0x7fff001fec66 = t601;
    *(uint8_t*)0x7fff001fec65 = t602;
    *(uint8_t*)0x7fff001fec64 = t603;
    *(uint8_t*)0x7fff001fec63 = t604;
    *(uint8_t*)0x7fff001fec62 = t605;
    *(uint8_t*)0x7fff001fec61 = t606;
    *(uint64_t*)0x7fff001fec60 = v5010;

    // 0x14244fd90: mov qword ptr [r8 + rsi], rbx
    *(uint64_t*)0x7fff001fec60 = v5074;

    // 0x14244fdcc: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t607;
    *(uint8_t*)0x7fff001fec66 = t608;
    *(uint8_t*)0x7fff001fec65 = t609;
    *(uint8_t*)0x7fff001fec64 = t610;
    *(uint8_t*)0x7fff001fec63 = t611;
    *(uint8_t*)0x7fff001fec62 = t612;
    *(uint8_t*)0x7fff001fec61 = t613;
    *(uint64_t*)0x7fff001fec60 = v5138;

    // 0x14244fe0b: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t614;
    *(uint8_t*)0x7fff001fec66 = t615;
    *(uint8_t*)0x7fff001fec65 = t616;
    *(uint8_t*)0x7fff001fec64 = t617;
    *(uint8_t*)0x7fff001fec63 = t618;
    *(uint8_t*)0x7fff001fec62 = t619;
    *(uint8_t*)0x7fff001fec61 = t620;
    *(uint64_t*)0x7fff001fec60 = v5202;

    // 0x14244fe4a: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t621;
    *(uint8_t*)0x7fff001fec66 = t622;
    *(uint8_t*)0x7fff001fec65 = t623;
    *(uint8_t*)0x7fff001fec64 = t624;
    *(uint8_t*)0x7fff001fec63 = t625;
    *(uint8_t*)0x7fff001fec62 = t626;
    *(uint8_t*)0x7fff001fec61 = t627;
    *(uint64_t*)0x7fff001fec60 = v5266;

    // 0x14244fe89: mov qword ptr [r8 + rsi], rax
    *(uint8_t*)0x7fff001fec67 = t628;
    *(uint8_t*)0x7fff001fec66 = t629;
    *(uint8_t*)0x7fff001fec65 = t630;
    *(uint8_t*)0x7fff001fec64 = t631;
    *(uint8_t*)0x7fff001fec63 = t632;
    *(uint8_t*)0x7fff001fec62 = t633;
    *(uint8_t*)0x7fff001fec61 = t634;
    *(uint64_t*)0x7fff001fec60 = v5330;

    // 0x14244ffa5: movups xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x14244fff1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xae;
    *(uint8_t*)0x7fff001fedce = 0x96;
    *(uint8_t*)0x7fff001fedcd = 0x74;
    *(uint8_t*)0x7fff001fedcc = 0x6f;
    *(uint8_t*)0x7fff001fedcb = 0xd;
    *(uint8_t*)0x7fff001fedca = 0x52;
    *(uint8_t*)0x7fff001fedc9 = 0xe8;
    *(uint64_t*)0x7fff001fedc8 = v5741;

    // 0x14244ffff: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001fec67 = 0x23;
    *(uint8_t*)0x7fff001fec66 = 0x1c;
    *(uint8_t*)0x7fff001fec65 = 0x1a;
    *(uint8_t*)0x7fff001fec64 = 0x79;
    *(uint8_t*)0x7fff001fec63 = 0xbd;
    *(uint8_t*)0x7fff001fec62 = 0xf2;
    *(uint8_t*)0x7fff001fec61 = 0x9d;
    *(uint64_t*)0x7fff001fec60 = v5733;

    // 0x142450016: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v4429;

    // 0x1424500f7: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v6059;

    // 0x14245024a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18e63d1a1c20291;

    // 0x142450268: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6476;

    // 0x14245027b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6500;

    // 0x142450283: and r10d, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1424502c3: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t636;
    *(uint8_t*)0x7fff001fed86 = t637;
    *(uint8_t*)0x7fff001fed85 = t638;
    *(uint8_t*)0x7fff001fed84 = t639;
    *(uint8_t*)0x7fff001fed83 = t640;
    *(uint8_t*)0x7fff001fed82 = t641;
    *(uint8_t*)0x7fff001fed81 = t642;
    *(uint64_t*)0x7fff001fed80 = v6583;

    // 0x1424502f9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t643;
    *(uint8_t*)0x7fff001fee0e = t644;
    *(uint8_t*)0x7fff001fee0d = t645;
    *(uint8_t*)0x7fff001fee0c = t646;
    *(uint8_t*)0x7fff001fee0b = t647;
    *(uint8_t*)0x7fff001fee0a = t648;
    *(uint8_t*)0x7fff001fee09 = t649;
    *(uint64_t*)0x7fff001fee08 = v6523;

    // 0x14245030e: movzx ecx, cl
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x142450311: and ecx, eax
    *(bytes<0>*)<sym> = t652;

    // 0x14245035d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6781;

    // 0x1424503ab: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t653;
    *(uint8_t*)0x7fff001fedf6 = t654;
    *(uint8_t*)0x7fff001fedf5 = t655;
    *(uint8_t*)0x7fff001fedf4 = t656;
    *(uint8_t*)0x7fff001fedf3 = t657;
    *(uint8_t*)0x7fff001fedf2 = t658;
    *(uint8_t*)0x7fff001fedf1 = t659;
    *(uint64_t*)0x7fff001fedf0 = v6875;

    // 0x1424503d8: movzx edx, al
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x1424503df: and edx, eax
    *(bytes<0>*)<sym> = t662;

    // 0x14245042b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t663;
    *(uint8_t*)0x7fff001fed96 = t664;
    *(uint8_t*)0x7fff001fed95 = t665;
    *(uint8_t*)0x7fff001fed94 = t666;
    *(uint8_t*)0x7fff001fed93 = t667;
    *(uint8_t*)0x7fff001fed92 = t668;
    *(uint8_t*)0x7fff001fed91 = t669;
    *(uint64_t*)0x7fff001fed90 = v7040;

    // 0x142450473: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t670;
    *(uint8_t*)0x7fff001fedd6 = t671;
    *(uint8_t*)0x7fff001fedd5 = t672;
    *(uint8_t*)0x7fff001fedd4 = t673;
    *(uint8_t*)0x7fff001fedd3 = t674;
    *(uint8_t*)0x7fff001fedd2 = t675;
    *(uint8_t*)0x7fff001fedd1 = t676;
    *(uint64_t*)0x7fff001fedd0 = v6893;

    // 0x1424504b2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t677;
    *(uint8_t*)0x7fff001feda6 = t678;
    *(uint8_t*)0x7fff001feda5 = t679;
    *(uint8_t*)0x7fff001feda4 = t680;
    *(uint8_t*)0x7fff001feda3 = t681;
    *(uint8_t*)0x7fff001feda2 = t682;
    *(uint8_t*)0x7fff001feda1 = t683;
    *(uint64_t*)0x7fff001feda0 = v7239;

    // 0x1424504cf: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7268;

    // 0x1424504e0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7292;

    // 0x1424504f0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7311;

    // 0x142450514: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t684;
    *(uint8_t*)0x7fff001fed9e = t685;
    *(uint8_t*)0x7fff001fed9d = t686;
    *(uint8_t*)0x7fff001fed9c = t687;
    *(uint8_t*)0x7fff001fed9b = t688;
    *(uint8_t*)0x7fff001fed9a = t689;
    *(uint8_t*)0x7fff001fed99 = t690;
    *(uint64_t*)0x7fff001fed98 = v6965;

    // 0x14245051e: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6986;

    // 0x142450525: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v7389;

    // 0x14245052c: movzx ecx, dl
    *(bytes<0>*)<sym> = t698;
    *(bytes<0>*)<sym> = t699;

    // 0x142450532: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t700;
    *(uint8_t*)0x7fff001fed8e = t701;
    *(uint8_t*)0x7fff001fed8d = t702;
    *(uint8_t*)0x7fff001fed8c = t703;
    *(uint8_t*)0x7fff001fed8b = t704;
    *(uint8_t*)0x7fff001fed8a = t705;
    *(uint8_t*)0x7fff001fed89 = t706;
    *(uint64_t*)0x7fff001fed88 = v7418;

    // 0x142450540: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t707;
    *(uint8_t*)0x7fff001fee1e = t708;
    *(uint8_t*)0x7fff001fee1d = t709;
    *(uint8_t*)0x7fff001fee1c = t710;
    *(uint8_t*)0x7fff001fee1b = t711;
    *(uint8_t*)0x7fff001fee1a = t712;
    *(uint8_t*)0x7fff001fee19 = t713;
    *(uint64_t*)0x7fff001fee18 = v7440;

    // 0x142450565: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t714;
    *(uint8_t*)0x7fff001fede6 = t715;
    *(uint8_t*)0x7fff001fede5 = t716;
    *(uint8_t*)0x7fff001fede4 = t717;
    *(uint8_t*)0x7fff001fede3 = t718;
    *(uint8_t*)0x7fff001fede2 = t719;
    *(uint8_t*)0x7fff001fede1 = t720;
    *(uint64_t*)0x7fff001fede0 = v7491;

    // 0x1424505b0: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7601;

    // 0x1424505b8: cmp rsi, rdx
    *(bytes<0>*)<sym> = t721;

    // 0x1424505bb: adc ecx, 0
    *(bytes<0>*)<sym> = t722;

    // 0x1424505f1: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t723;
    *(uint8_t*)0x7fff001fedc6 = t724;
    *(uint8_t*)0x7fff001fedc5 = t725;
    *(uint8_t*)0x7fff001fedc4 = t726;
    *(uint8_t*)0x7fff001fedc3 = t727;
    *(uint8_t*)0x7fff001fedc2 = t728;
    *(uint8_t*)0x7fff001fedc1 = t729;
    *(uint64_t*)0x7fff001fedc0 = v7407;

    // 0x142450677: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7839;

    // 0x1424506a8: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424506b1: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x1424506d6: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424506f0: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424506fa: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x14245070b: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t730;
    *(uint8_t*)0x7fff001fee46 = t731;
    *(uint8_t*)0x7fff001fee45 = t732;
    *(uint8_t*)0x7fff001fee44 = t733;
    *(uint8_t*)0x7fff001fee43 = t734;
    *(uint8_t*)0x7fff001fee42 = t735;
    *(uint8_t*)0x7fff001fee41 = t736;
    *(uint64_t*)0x7fff001fee40 = v8053;

    // 0x142450716: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t737;
    *(uint8_t*)0x7fff001fee4e = t738;
    *(uint8_t*)0x7fff001fee4d = t739;
    *(uint8_t*)0x7fff001fee4c = t740;
    *(uint8_t*)0x7fff001fee4b = t741;
    *(uint8_t*)0x7fff001fee4a = t742;
    *(uint8_t*)0x7fff001fee49 = t743;
    *(uint64_t*)0x7fff001fee48 = v8066;

    // 0x142450722: mov qword ptr [r12 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v8079;

    // 0x14245072b: mov qword ptr [r12 + 0x18], rax
    *(uint64_t*)0x7fff001fee58 = v8092;

    // 0x142450730: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t744;
    *(uint8_t*)0x7fff001fee76 = t745;
    *(uint8_t*)0x7fff001fee75 = t746;
    *(uint8_t*)0x7fff001fee74 = t747;
    *(uint8_t*)0x7fff001fee73 = t748;
    *(uint8_t*)0x7fff001fee72 = t749;
    *(uint8_t*)0x7fff001fee71 = t750;
    *(uint64_t*)0x7fff001fee70 = v7571;

    // 0x142450739: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t751;
    *(uint8_t*)0x7fff001fee8e = t752;
    *(uint8_t*)0x7fff001fee8d = t753;
    *(uint8_t*)0x7fff001fee8c = t754;
    *(uint8_t*)0x7fff001fee8b = t755;
    *(uint8_t*)0x7fff001fee8a = t756;
    *(uint8_t*)0x7fff001fee89 = t757;
    *(uint64_t*)0x7fff001fee88 = v8116;

    // 0x14245073e: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t758;
    *(uint8_t*)0x7fff001feece = t759;
    *(uint8_t*)0x7fff001feecd = t760;
    *(uint8_t*)0x7fff001feecc = t761;
    *(uint8_t*)0x7fff001feecb = t762;
    *(uint8_t*)0x7fff001feeca = t763;
    *(uint8_t*)0x7fff001feec9 = t764;
    *(uint64_t*)0x7fff001feec8 = v7736;

    // 0x142450746: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t765;
    *(uint8_t*)0x7fff001feeee = t766;
    *(uint8_t*)0x7fff001feeed = t767;
    *(uint8_t*)0x7fff001feeec = t768;
    *(uint8_t*)0x7fff001feeeb = t769;
    *(uint8_t*)0x7fff001feeea = t770;
    *(uint8_t*)0x7fff001feee9 = t771;
    *(uint64_t*)0x7fff001feee8 = v7821;

    // 0x14245074e: mov qword ptr [r12 + 0xe0], r10
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7865;

    // 0x14245075a: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8162;

    // 0x1424507a0: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t772;
    *(uint8_t*)0x7fff001fef2e = t773;
    *(uint8_t*)0x7fff001fef2d = t774;
    *(uint8_t*)0x7fff001fef2c = t775;
    *(uint8_t*)0x7fff001fef2b = t776;
    *(uint8_t*)0x7fff001fef2a = t777;
    *(uint8_t*)0x7fff001fef29 = t778;
    *(uint64_t*)0x7fff001fef28 = v8249;

    // 0x142450833: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t779;
    *(uint8_t*)0x7fff001fef36 = t780;
    *(uint8_t*)0x7fff001fef35 = t781;
    *(uint8_t*)0x7fff001fef34 = t782;
    *(uint8_t*)0x7fff001fef33 = t783;
    *(uint8_t*)0x7fff001fef32 = t784;
    *(uint8_t*)0x7fff001fef31 = t785;
    *(uint64_t*)0x7fff001fef30 = v8393;

    // 0x14245085a: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t786;
    *(uint8_t*)0x7fff001fef46 = t787;
    *(uint8_t*)0x7fff001fef45 = t788;
    *(uint8_t*)0x7fff001fef44 = t789;
    *(uint8_t*)0x7fff001fef43 = t790;
    *(uint8_t*)0x7fff001fef42 = t791;
    *(uint8_t*)0x7fff001fef41 = t792;
    *(uint64_t*)0x7fff001fef40 = v8430;

    // 0x142450899: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t793;
    *(uint8_t*)0x7fff001fef66 = t794;
    *(uint8_t*)0x7fff001fef65 = t795;
    *(uint8_t*)0x7fff001fef64 = t796;
    *(uint8_t*)0x7fff001fef63 = t797;
    *(uint8_t*)0x7fff001fef62 = t798;
    *(uint8_t*)0x7fff001fef61 = t799;
    *(uint64_t*)0x7fff001fef60 = v8490;

    // 0x1424508b9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t800;
    *(uint8_t*)0x7fff001fef9e = t801;
    *(uint8_t*)0x7fff001fef9d = t802;
    *(uint8_t*)0x7fff001fef9c = t803;
    *(uint8_t*)0x7fff001fef9b = t804;
    *(uint8_t*)0x7fff001fef9a = t805;
    *(uint8_t*)0x7fff001fef99 = t806;
    *(uint64_t*)0x7fff001fef98 = v8521;

    // 0x1424508e7: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8563;

    // 0x1424508ef: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v8544;

    // 0x142450903: and eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t807;

    // 0x142450910: and eax, 1
    *(bytes<0>*)<sym> = t808;

    // 0x14245091a: or eax, r11d
    *(bytes<0>*)<sym> = t809;

    // 0x142450924: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t810;
    *(uint8_t*)0x7fff001fefb6 = t811;
    *(uint8_t*)0x7fff001fefb5 = t812;
    *(uint8_t*)0x7fff001fefb4 = t813;
    *(uint8_t*)0x7fff001fefb3 = t814;
    *(uint8_t*)0x7fff001fefb2 = t815;
    *(uint8_t*)0x7fff001fefb1 = t816;
    *(uint64_t*)0x7fff001fefb0 = v8644;

    // 0x142450952: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8686;

    // 0x14245095a: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8673;

    // 0x1424509c4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t817;
    *(uint8_t*)0x7fff001fefde = t818;
    *(uint8_t*)0x7fff001fefdd = t819;
    *(uint8_t*)0x7fff001fefdc = t820;
    *(uint8_t*)0x7fff001fefdb = t821;
    *(uint8_t*)0x7fff001fefda = t822;
    *(uint8_t*)0x7fff001fefd9 = t823;
    *(uint64_t*)0x7fff001fefd8 = v8806;

    // 0x140492572: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x140492577;

    // 0x14049257f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x140492583;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t824;
    *(uint8_t*)0x7fff001feff6 = t825;
    *(uint8_t*)0x7fff001feff5 = t826;
    *(uint8_t*)0x7fff001feff4 = t827;
    *(uint8_t*)0x7fff001feff3 = t828;
    *(uint8_t*)0x7fff001feff2 = t829;
    *(uint8_t*)0x7fff001feff1 = t830;
    *(uint64_t*)0x7fff001feff0 = v9091;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t831;
    *(uint8_t*)0x7fff001fefee = t832;
    *(uint8_t*)0x7fff001fefed = t833;
    *(uint8_t*)0x7fff001fefec = t834;
    *(uint8_t*)0x7fff001fefeb = t835;
    *(uint8_t*)0x7fff001fefea = t836;
    *(uint8_t*)0x7fff001fefe9 = t837;
    *(uint64_t*)0x7fff001fefe8 = v9067;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t838;
    *(uint8_t*)0x7fff001fefe6 = t839;
    *(uint8_t*)0x7fff001fefe5 = t840;
    *(uint8_t*)0x7fff001fefe4 = t841;
    *(uint8_t*)0x7fff001fefe3 = t842;
    *(uint8_t*)0x7fff001fefe2 = t843;
    *(uint8_t*)0x7fff001fefe1 = t844;
    *(uint64_t*)0x7fff001fefe0 = v9089;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = t845;
    *(uint8_t*)0x7fff001fefde = t846;
    *(uint8_t*)0x7fff001fefdd = t847;
    *(uint8_t*)0x7fff001fefdc = t848;
    *(uint8_t*)0x7fff001fefdb = t849;
    *(uint8_t*)0x7fff001fefda = t850;
    *(uint8_t*)0x7fff001fefd9 = t851;
    *(uint64_t*)0x7fff001fefd8 = v9065;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t852;
    *(uint8_t*)0x7fff001fefd6 = t853;
    *(uint8_t*)0x7fff001fefd5 = t854;
    *(uint8_t*)0x7fff001fefd4 = t855;
    *(uint8_t*)0x7fff001fefd3 = t856;
    *(uint8_t*)0x7fff001fefd2 = t857;
    *(uint8_t*)0x7fff001fefd1 = t858;
    *(uint64_t*)0x7fff001fefd0 = v9075;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t859;
    *(uint8_t*)0x7fff001fefce = t860;
    *(uint8_t*)0x7fff001fefcd = t861;
    *(uint8_t*)0x7fff001fefcc = t862;
    *(uint8_t*)0x7fff001fefcb = t863;
    *(uint8_t*)0x7fff001fefca = t864;
    *(uint8_t*)0x7fff001fefc9 = t865;
    *(uint64_t*)0x7fff001fefc8 = v9107;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t866;
    *(uint8_t*)0x7fff001fefc6 = t867;
    *(uint8_t*)0x7fff001fefc5 = t868;
    *(uint8_t*)0x7fff001fefc4 = t869;
    *(uint8_t*)0x7fff001fefc3 = t870;
    *(uint8_t*)0x7fff001fefc2 = t871;
    *(uint8_t*)0x7fff001fefc1 = t872;
    *(uint64_t*)0x7fff001fefc0 = v9105;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t873;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t874;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t875;
    *(uint8_t*)0x7fff001fee96 = t876;
    *(uint8_t*)0x7fff001fee95 = t877;
    *(uint8_t*)0x7fff001fee94 = t878;
    *(uint8_t*)0x7fff001fee93 = t879;
    *(uint8_t*)0x7fff001fee92 = t880;
    *(uint8_t*)0x7fff001fee91 = t881;
    *(uint64_t*)0x7fff001fee90 = v9324;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v9426;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t882;
    *(uint8_t*)0x7fff001fee7e = t883;
    *(uint8_t*)0x7fff001fee7d = t884;
    *(uint8_t*)0x7fff001fee7c = t885;
    *(uint8_t*)0x7fff001fee7b = t886;
    *(uint8_t*)0x7fff001fee7a = t887;
    *(uint8_t*)0x7fff001fee79 = t888;
    *(uint64_t*)0x7fff001fee78 = v9385;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v9428;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v9401;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v9422;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t889;
    *(uint8_t*)0x7fff001fee26 = t890;
    *(uint8_t*)0x7fff001fee25 = t891;
    *(uint8_t*)0x7fff001fee24 = t892;
    *(uint8_t*)0x7fff001fee23 = t893;
    *(uint8_t*)0x7fff001fee22 = t894;
    *(uint8_t*)0x7fff001fee21 = t895;
    *(uint64_t*)0x7fff001fee20 = v9322;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
