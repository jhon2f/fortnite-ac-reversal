# Devirtualized pseudocode — chain bdll_180402f91

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180402f91` |
| seed | `0x457a35870c2c657f` |
| insns_emulated | `4000` |
| expected_insns | `1097` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a6bef` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1019 |
| raw mem_writes | 7428 |
| stmts after lifting | 8447 |
| constant-only writes before fold | 7316 |
| constant-only writes after fold  | 7316 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 6608 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a6bf1
```

## CSE common sub-expressions

```
    t1 = (v3081 ^ v3079)
    t2 = (v3085 * v3079)
    t3 = (v3113 >> 0x30)
    t4 = (v3124 >> 0x20)
    t5 = zext<?>(v3133)
    t6 = (v3126 >> (zext<64>(extract<7:0>(v3117)) & 0x3f))
    t7 = (v3136 ^ v3092)
    t8 = (v3152 ^ v3150)
    t9 = (v3154 * v3150)
   t10 = (v3165 >> 0x30)
   t11 = (v3143 * v3079)
   t12 = (v3180 >> 0x20)
   t13 = zext<?>(v3189)
   t14 = (v3182 >> (zext<64>(extract<7:0>(v3169)) & 0x3f))
   t15 = (v3192 ^ v3161)
   t16 = (v3199 * v3150)
   t17 = (v3176 ^ v3206)
   t18 = (v3232 ^ v3223)
   t19 = (v3269 ^ v3256)
   t20 = (v3271 * v3256)
   t21 = (v3282 >> 0x30)
   t22 = (v3297 >> 0x20)
   t23 = zext<?>(v3306)
   t24 = (v3299 >> (zext<64>(extract<7:0>(v3290)) & 0x3f))
   t25 = (v3309 ^ v3278)
   t26 = (v3316 * v3256)
   t27 = (v3323 ^ v3230)
   t28 = (v3347 ^ v3345)
   t29 = (v3349 * v3345)
   t30 = (v3360 >> 0x30)
   t31 = (v3371 ^ v3338)
   t32 = (v3391 >> 0x20)
   t33 = zext<?>(v3400)
   t34 = (v3393 >> (zext<64>(extract<7:0>(v3364)) & 0x3f))
   t35 = (v3403 ^ v3356)
   t36 = (v3410 * v3345)
   t37 = (v3417 ^ v3230)
   t38 = (v3428 ^ v3421)
   t39 = concat(0x0, ((v3442 == 1) ? 0x1 : 0x0))
   t40 = (v3461 ^ v3459)
   t41 = (v3465 * v3459)
   t42 = (v3493 >> 0x3c)
   t43 = (v3504 >> 0x20)
   t44 = zext<?>(v3513)
   t45 = (v3506 >> (zext<64>(extract<7:0>(v3497)) & 0x3f))
   t46 = (v3525 ^ v3523)
   t47 = (v3527 * v3523)
   t48 = (v3538 >> 0x3c)
   t49 = (v3516 ^ v3472)
   t50 = (v3556 >> 0x20)
   t51 = zext<?>(v3565)
   t52 = (v3558 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t53 = (v3549 * v3459)
   t54 = (v3568 ^ v3534)
   t55 = (v3579 * v3523)
   t56 = (v3586 ^ v3575)
   t57 = (v3597 ^ v3590)
   t58 = (v3634 ^ v3621)
   t59 = (v3636 * v3621)
   t60 = (v3647 >> 0x3c)
   t61 = (v3662 >> 0x20)
   t62 = zext<?>(v3671)
   t63 = (v3664 >> (zext<64>(extract<7:0>(v3655)) & 0x3f))
   t64 = (v3674 ^ v3643)
   t65 = (v3681 * v3621)
   t66 = (v3688 ^ v3575)
   t67 = (v3710 ^ v3692)
   t68 = concat(0x0, ((v3724 == 1) ? 0x1 : 0x0))
   t69 = (v3748 ^ v3746)
   t70 = (v3750 * v3746)
   t71 = (v3761 >> 0x3c)
   t72 = (v3772 >> 0x20)
   t73 = zext<?>(v3781)
   t74 = (v3774 >> (zext<64>(extract<7:0>(v3765)) & 0x3f))
   t75 = (v3784 ^ v3757)
   t76 = (v3791 * v3746)
   t77 = (v3798 ^ v3575)
   t78 = (v3809 ^ v3802)
   t79 = concat(0x0, ((v3823 == 1) ? 0x1 : 0x0))
   t80 = (v3853 ^ v3851)
   t81 = (v3855 * v3851)
   t82 = (v3883 >> 0x38)
   t83 = (v3894 >> 0x20)
   t84 = zext<?>(v3903)
   t85 = (v3896 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t86 = (v3915 ^ v3913)
   t87 = (v3917 * v3913)
   t88 = (v3928 >> 0x38)
   t89 = (v3906 ^ v3862)
   t90 = (v3946 >> 0x20)
   t91 = zext<?>(v3955)
   t92 = (v3948 >> (zext<64>(extract<7:0>(v3932)) & 0x3f))
   t93 = (v3939 * v3851)
   t94 = (v3958 ^ v3924)
   t95 = (v3969 * v3913)
   t96 = (v3965 ^ v3976)
   t97 = concat(0x5d56b1a65155ca, ((v3995 == 1) ? 0x1 : 0x0))
   t98 = (v4016 ^ v4003)
   t99 = (v4018 * v4003)
  t100 = (v4029 >> 0x38)
  t101 = (v4044 >> 0x20)
  t102 = zext<?>(v4053)
  t103 = (v4046 >> (zext<64>(extract<7:0>(v4037)) & 0x3f))
  t104 = (v4056 ^ v4025)
  t105 = (v4063 * v4003)
  t106 = (v4070 ^ v3976)
  t107 = concat(0x0, ((v4107 == 1) ? 0x1 : 0x0))
  t108 = (v3849 ^ v4118)
  t109 = (v4120 * v4118)
  t110 = (v4131 >> 0x38)
  t111 = (v4142 >> 0x20)
  t112 = zext<?>(v4151)
  t113 = (v4144 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
  t114 = (v4154 ^ v4127)
  t115 = (v4161 * v4118)
  t116 = (v4168 ^ v3976)
  t117 = concat(0x0, ((v4194 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v4240)
  t119 = concat(extract<63:8>(v4241), (((v3823 == 1) ? 0x1 : 0x0) & ((v3604 == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v4241), 0x0)
  t121 = zext<?>(v4266)
  t122 = concat(extract<63:8>(v4267), (((v3995 == 1) ? 0x1 : 0x0) & ((v4194 == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v4267), 0x0)
  t124 = (v3437 | v3373)
  t125 = concat(0x0, ((v4339 == 0) ? 0x1 : 0x0))
  t126 = concat(0x0, ((v3239 == 0) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v3239 == 0) ? 0x1 : 0x0) | 0x1))
  t128 = concat(0x0, ((((v3239 == 0) ? 0x1 : 0x0) | 0x1) | ((v4339 == 0) ? 0x1 : 0x0)))
  t129 = zext<?>(v4381)
  t130 = zext<?>(v4391)
  t131 = (v4413 * v4406)
  t132 = (v4406 * v4419)
  t133 = extract<127:64>((zext<?>(v4406) * 0x7a3329a69246b464))
  t134 = (v4422 + v4415)
  t135 = (v4421 + v4434)
  t136 = ((v4457 + v4426) + zext<?>(v4438))
  t137 = (v6285 | v3234)
  t138 = concat(extract<63:8>(v6287), ((v6292 == 1) ? 0x1 : 0x0))
  t139 = (v6452 ^ v6450)
  t140 = (v6454 * v6450)
  t141 = (v6465 >> 0x30)
  t142 = (v6506 >> 0x20)
  t143 = zext<?>(v6515)
  t144 = (v6508 >> (zext<64>(extract<7:0>(v6469)) & 0x3f))
  t145 = (v6518 ^ v6461)
  t146 = (v6547 * v6450)
  t147 = (v6554 ^ v3230)
  t148 = (v6581 + v6573)
  t149 = zext<?>(v6603)
  t150 = concat(extract<63:8>(v6604), (((v3724 == 1) ? 0x1 : 0x0) & ((v3604 == 1) ? 0x1 : 0x0)))
  t151 = concat(extract<63:8>(v6604), 0x0)
  t152 = (v6637 ^ v6635)
  t153 = (v6639 * v6635)
  t154 = concat(extract<63:8>(v6604), 0xfc)
  t155 = (v6650 >> 0x3c)
  t156 = (v6670 >> 0x20)
  t157 = zext<?>(v6679)
  t158 = (v6672 >> (zext<64>(extract<7:0>(v6654)) & 0x3f))
  t159 = (v6682 ^ v6646)
  t160 = (v6689 * v6635)
  t161 = (v6696 ^ v3575)
  t162 = (v6752 + v6744)
  t163 = zext<?>(v6762)
  t164 = concat(extract<63:8>(v6763), (((v4107 == 1) ? 0x1 : 0x0) & ((v3995 == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v6763), 0x0)
  t166 = zext<?>(v6790)
  t167 = (v6795 ^ v6793)
  t168 = (v6797 * v6793)
  t169 = concat(extract<63:8>(v6763), 0xf8)
  t170 = (v6808 >> 0x38)
  t171 = (v6830 >> 0x20)
  t172 = zext<?>(v6839)
  t173 = (v6832 >> (zext<64>(extract<7:0>(v6812)) & 0x3f))
  t174 = (v6842 ^ v6804)
  t175 = (v6849 * v6793)
  t176 = (v6856 ^ v3976)
  t177 = (v6942 + v6934)
  t178 = (v7067 - v7065)
  t179 = (v7069 - v7058)
  t180 = (v7087 + v7085)
  t181 = concat(extract<63:8>(v7227), (v4380 & 0x5))
  t182 = zext<?>(v7255)
  t183 = (v7265 * v7258)
  t184 = (v7271 + v7267)
  t185 = (v7322 & v7341)
  t186 = (v7273 * v7341)
  t187 = (v7341 >> 0x27)
  t188 = (v7361 - v7354)
  t189 = (v7587 - v7343)
  t190 = (v7649 | v3599)
  t191 = (v7651 | v3719)
  t192 = concat(0x7fff001ff0, ((v7672 == 0) ? 0x1 : 0x0))
  t193 = concat(0x0, (0x1 | ((v7672 == 0) ? 0x1 : 0x0)))
  t194 = zext<?>(v7819)
  t195 = zext<?>(v7822)
  t196 = (v7641 * v7830)
  t197 = (v7830 * v7629)
  t198 = extract<127:64>((zext<?>(v7830) * 0xfffffffffc01c9b0))
  t199 = (v7842 | v7837)
  t200 = (v7841 + v7622)
  t201 = (v7846 + zext<?>(v7855))
  t202 = (v8246 + v6700)
  t203 = zext<?>(v8505)
  t204 = (v8653 << 0x27)
  t205 = (v8673 | v8485)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2054)
  t249 = extract<55:48>(v2054)
  t250 = extract<47:40>(v2054)
  t251 = extract<39:32>(v2054)
  t252 = extract<31:24>(v2054)
  t253 = extract<23:16>(v2054)
  t254 = extract<15:8>(v2054)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2247)
  t263 = extract<55:48>(v2247)
  t264 = extract<47:40>(v2247)
  t265 = extract<39:32>(v2247)
  t266 = extract<31:24>(v2247)
  t267 = extract<23:16>(v2247)
  t268 = extract<15:8>(v2247)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2053)
  t277 = extract<55:48>(v2053)
  t278 = extract<47:40>(v2053)
  t279 = extract<39:32>(v2053)
  t280 = extract<31:24>(v2053)
  t281 = extract<23:16>(v2053)
  t282 = extract<15:8>(v2053)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<31:0>(v3117)
  t291 = extract<31:0>(v3169)
  t292 = extract<63:56>(v3234)
  t293 = extract<55:48>(v3234)
  t294 = extract<47:40>(v3234)
  t295 = extract<39:32>(v3234)
  t296 = extract<31:24>(v3234)
  t297 = extract<23:16>(v3234)
  t298 = extract<15:8>(v3234)
  t299 = extract<63:56>(v3083)
  t300 = extract<55:48>(v3083)
  t301 = extract<47:40>(v3083)
  t302 = extract<39:32>(v3083)
  t303 = extract<31:24>(v3083)
  t304 = extract<23:16>(v3083)
  t305 = extract<15:8>(v3083)
  t306 = extract<31:0>(v3290)
  t307 = extract<63:56>(v3230)
  t308 = extract<55:48>(v3230)
  t309 = extract<47:40>(v3230)
  t310 = extract<39:32>(v3230)
  t311 = extract<31:24>(v3230)
  t312 = extract<23:16>(v3230)
  t313 = extract<15:8>(v3230)
  t314 = extract<63:56>(v3373)
  t315 = extract<55:48>(v3373)
  t316 = extract<47:40>(v3373)
  t317 = extract<39:32>(v3373)
  t318 = extract<31:24>(v3373)
  t319 = extract<23:16>(v3373)
  t320 = extract<15:8>(v3373)
  t321 = extract<31:0>(v3364)
  t322 = extract<31:0>(v3497)
  t323 = extract<31:0>(v3542)
  t324 = extract<63:56>(v3599)
  t325 = extract<55:48>(v3599)
  t326 = extract<47:40>(v3599)
  t327 = extract<39:32>(v3599)
  t328 = extract<31:24>(v3599)
  t329 = extract<23:16>(v3599)
  t330 = extract<15:8>(v3599)
  t331 = extract<63:56>(v3463)
  t332 = extract<55:48>(v3463)
  t333 = extract<47:40>(v3463)
  t334 = extract<39:32>(v3463)
  t335 = extract<31:24>(v3463)
  t336 = extract<23:16>(v3463)
  t337 = extract<15:8>(v3463)
  t338 = extract<31:0>(v3655)
  t339 = extract<63:56>(v3575)
  t340 = extract<55:48>(v3575)
  t341 = extract<47:40>(v3575)
  t342 = extract<39:32>(v3575)
  t343 = extract<31:24>(v3575)
  t344 = extract<23:16>(v3575)
  t345 = extract<15:8>(v3575)
  t346 = extract<63:56>(v3719)
  t347 = extract<55:48>(v3719)
  t348 = extract<47:40>(v3719)
  t349 = extract<39:32>(v3719)
  t350 = extract<31:24>(v3719)
  t351 = extract<23:16>(v3719)
  t352 = extract<15:8>(v3719)
  t353 = ((v3724 == 1) ? 0x1 : 0x0)
  t354 = extract<31:0>(v3737)
  t355 = extract<31:0>(v3765)
  t356 = extract<63:56>(v3818)
  t357 = extract<55:48>(v3818)
  t358 = extract<47:40>(v3818)
  t359 = extract<39:32>(v3818)
  t360 = extract<31:24>(v3818)
  t361 = extract<23:16>(v3818)
  t362 = extract<15:8>(v3818)
  t363 = extract<31:0>(v3887)
  t364 = extract<31:0>(v3932)
  t365 = (v3980 - v3987)
  t366 = ((v3995 == 1) ? 0x1 : 0x0)
  t367 = extract<63:56>(v3849)
  t368 = extract<55:48>(v3849)
  t369 = extract<47:40>(v3849)
  t370 = extract<39:32>(v3849)
  t371 = extract<31:24>(v3849)
  t372 = extract<23:16>(v3849)
  t373 = extract<15:8>(v3849)
  t374 = extract<31:0>(v4037)
  t375 = extract<63:56>(v3976)
  t376 = extract<55:48>(v3976)
  t377 = extract<47:40>(v3976)
  t378 = extract<39:32>(v3976)
  t379 = extract<31:24>(v3976)
  t380 = extract<23:16>(v3976)
  t381 = extract<15:8>(v3976)
  t382 = (v4074 - v4092)
  t383 = ((v4107 == 1) ? 0x1 : 0x0)
  t384 = extract<31:0>(v4109)
  t385 = extract<31:0>(v4135)
  t386 = (v4172 - v4179)
  t387 = extract<31:0>(v3836)
  t388 = extract<31:0>(v3997)
  t389 = ((((v3239 == 0) ? 0x1 : 0x0) | 0x1) | ((v4339 == 0) ? 0x1 : 0x0))
  t390 = zext<?>(v4380)
  t391 = extract<31:24>(v4381)
  t392 = extract<23:16>(v4381)
  t393 = extract<15:8>(v4381)
  t394 = (0x1 & v4381)
  t395 = extract<63:56>(v4436)
  t396 = extract<55:48>(v4436)
  t397 = extract<47:40>(v4436)
  t398 = extract<39:32>(v4436)
  t399 = extract<31:24>(v4436)
  t400 = extract<23:16>(v4436)
  t401 = extract<15:8>(v4436)
  t402 = extract<63:56>(v4459)
  t403 = extract<55:48>(v4459)
  t404 = extract<47:40>(v4459)
  t405 = extract<39:32>(v4459)
  t406 = extract<31:24>(v4459)
  t407 = extract<23:16>(v4459)
  t408 = extract<15:8>(v4459)
  t409 = extract<63:56>(v4522)
  t410 = extract<55:48>(v4522)
  t411 = extract<47:40>(v4522)
  t412 = extract<39:32>(v4522)
  t413 = extract<31:24>(v4522)
  t414 = extract<23:16>(v4522)
  t415 = extract<15:8>(v4522)
  t416 = extract<63:56>(v4548)
  t417 = extract<55:48>(v4548)
  t418 = extract<47:40>(v4548)
  t419 = extract<39:32>(v4548)
  t420 = extract<31:24>(v4548)
  t421 = extract<23:16>(v4548)
  t422 = extract<15:8>(v4548)
  t423 = extract<63:56>(v4561)
  t424 = extract<55:48>(v4561)
  t425 = extract<47:40>(v4561)
  t426 = extract<39:32>(v4561)
  t427 = extract<31:24>(v4561)
  t428 = extract<23:16>(v4561)
  t429 = extract<15:8>(v4561)
  t430 = extract<63:56>(v4574)
  t431 = extract<55:48>(v4574)
  t432 = extract<47:40>(v4574)
  t433 = extract<39:32>(v4574)
  t434 = extract<31:24>(v4574)
  t435 = extract<23:16>(v4574)
  t436 = extract<15:8>(v4574)
  t437 = extract<63:56>(v4589)
  t438 = extract<55:48>(v4589)
  t439 = extract<47:40>(v4589)
  t440 = extract<39:32>(v4589)
  t441 = extract<31:24>(v4589)
  t442 = extract<23:16>(v4589)
  t443 = extract<15:8>(v4589)
  t444 = extract<63:56>(v4643)
  t445 = extract<55:48>(v4643)
  t446 = extract<47:40>(v4643)
  t447 = extract<39:32>(v4643)
  t448 = extract<31:24>(v4643)
  t449 = extract<23:16>(v4643)
  t450 = extract<15:8>(v4643)
  t451 = extract<63:56>(v5106)
  t452 = extract<55:48>(v5106)
  t453 = extract<47:40>(v5106)
  t454 = extract<39:32>(v5106)
  t455 = extract<31:24>(v5106)
  t456 = extract<23:16>(v5106)
  t457 = extract<15:8>(v5106)
  t458 = extract<63:56>(v4602)
  t459 = extract<55:48>(v4602)
  t460 = extract<47:40>(v4602)
  t461 = extract<39:32>(v4602)
  t462 = extract<31:24>(v4602)
  t463 = extract<23:16>(v4602)
  t464 = extract<15:8>(v4602)
  t465 = extract<63:56>(v4507)
  t466 = extract<55:48>(v4507)
  t467 = extract<47:40>(v4507)
  t468 = extract<39:32>(v4507)
  t469 = extract<31:24>(v4507)
  t470 = extract<23:16>(v4507)
  t471 = extract<15:8>(v4507)
  t472 = extract<63:56>(v6160)
  t473 = extract<55:48>(v6160)
  t474 = extract<47:40>(v6160)
  t475 = extract<39:32>(v6160)
  t476 = extract<31:24>(v6160)
  t477 = extract<23:16>(v6160)
  t478 = extract<15:8>(v6160)
  t479 = extract<63:56>(v6294)
  t480 = extract<55:48>(v6294)
  t481 = extract<47:40>(v6294)
  t482 = extract<39:32>(v6294)
  t483 = extract<31:24>(v6294)
  t484 = extract<23:16>(v6294)
  t485 = extract<15:8>(v6294)
  t486 = extract<31:0>(v6469)
  t487 = extract<31:0>(v6654)
  t488 = extract<63:56>(v6700)
  t489 = extract<55:48>(v6700)
  t490 = extract<47:40>(v6700)
  t491 = extract<39:32>(v6700)
  t492 = extract<31:24>(v6700)
  t493 = extract<23:16>(v6700)
  t494 = extract<15:8>(v6700)
  t495 = extract<31:0>(v6783)
  t496 = extract<31:0>(v6812)
  t497 = (v4380 & 0x5)
  t498 = zext<?>(v7254)
  t499 = extract<63:56>(v7375)
  t500 = extract<55:48>(v7375)
  t501 = extract<47:40>(v7375)
  t502 = extract<39:32>(v7375)
  t503 = extract<31:24>(v7375)
  t504 = extract<23:16>(v7375)
  t505 = extract<15:8>(v7375)
  t506 = extract<63:56>(v7460)
  t507 = extract<55:48>(v7460)
  t508 = extract<47:40>(v7460)
  t509 = extract<39:32>(v7460)
  t510 = extract<31:24>(v7460)
  t511 = extract<23:16>(v7460)
  t512 = extract<15:8>(v7460)
  t513 = extract<63:56>(v7739)
  t514 = extract<55:48>(v7739)
  t515 = extract<47:40>(v7739)
  t516 = extract<39:32>(v7739)
  t517 = extract<31:24>(v7739)
  t518 = extract<23:16>(v7739)
  t519 = extract<15:8>(v7739)
  t520 = extract<63:56>(v7752)
  t521 = extract<55:48>(v7752)
  t522 = extract<47:40>(v7752)
  t523 = extract<39:32>(v7752)
  t524 = extract<31:24>(v7752)
  t525 = extract<23:16>(v7752)
  t526 = extract<15:8>(v7752)
  t527 = extract<63:56>(v7517)
  t528 = extract<55:48>(v7517)
  t529 = extract<47:40>(v7517)
  t530 = extract<39:32>(v7517)
  t531 = extract<31:24>(v7517)
  t532 = extract<23:16>(v7517)
  t533 = extract<15:8>(v7517)
  t534 = extract<63:56>(v7601)
  t535 = extract<55:48>(v7601)
  t536 = extract<47:40>(v7601)
  t537 = extract<39:32>(v7601)
  t538 = extract<31:24>(v7601)
  t539 = extract<23:16>(v7601)
  t540 = extract<15:8>(v7601)
  t541 = extract<63:56>(v7350)
  t542 = extract<55:48>(v7350)
  t543 = extract<47:40>(v7350)
  t544 = extract<39:32>(v7350)
  t545 = extract<31:24>(v7350)
  t546 = extract<23:16>(v7350)
  t547 = extract<15:8>(v7350)
  t548 = (0x1 | ((v7672 == 0) ? 0x1 : 0x0))
  t549 = zext<?>(v7818)
  t550 = (v7819 & 0x1)
  t551 = extract<63:56>(v7861)
  t552 = extract<55:48>(v7861)
  t553 = extract<47:40>(v7861)
  t554 = extract<39:32>(v7861)
  t555 = extract<31:24>(v7861)
  t556 = extract<23:16>(v7861)
  t557 = extract<15:8>(v7861)
  t558 = extract<63:56>(v7853)
  t559 = extract<55:48>(v7853)
  t560 = extract<47:40>(v7853)
  t561 = extract<39:32>(v7853)
  t562 = extract<31:24>(v7853)
  t563 = extract<23:16>(v7853)
  t564 = extract<15:8>(v7853)
  t565 = concat(v7870, v7871, v7872, v7873, v7874, v7875, v7876, v7877, v7881, v7882, v7883, v7884, v7885, v7886, v7887, v7888)
  t566 = extract<63:56>(v8479)
  t567 = extract<55:48>(v8479)
  t568 = extract<47:40>(v8479)
  t569 = extract<39:32>(v8479)
  t570 = extract<31:24>(v8479)
  t571 = extract<23:16>(v8479)
  t572 = extract<15:8>(v8479)
  t573 = extract<63:56>(v8483)
  t574 = extract<55:48>(v8483)
  t575 = extract<47:40>(v8483)
  t576 = extract<39:32>(v8483)
  t577 = extract<31:24>(v8483)
  t578 = extract<23:16>(v8483)
  t579 = extract<15:8>(v8483)
  t580 = extract<63:56>(v8499)
  t581 = extract<55:48>(v8499)
  t582 = extract<47:40>(v8499)
  t583 = extract<39:32>(v8499)
  t584 = extract<31:24>(v8499)
  t585 = extract<23:16>(v8499)
  t586 = extract<15:8>(v8499)
  t587 = extract<63:56>(v8457)
  t588 = extract<55:48>(v8457)
  t589 = extract<47:40>(v8457)
  t590 = extract<39:32>(v8457)
  t591 = extract<31:24>(v8457)
  t592 = extract<23:16>(v8457)
  t593 = extract<15:8>(v8457)
  t594 = extract<63:56>(v8514)
  t595 = extract<55:48>(v8514)
  t596 = extract<47:40>(v8514)
  t597 = extract<39:32>(v8514)
  t598 = extract<31:24>(v8514)
  t599 = extract<23:16>(v8514)
  t600 = extract<15:8>(v8514)
  t601 = extract<63:56>(v8491)
  t602 = extract<55:48>(v8491)
  t603 = extract<47:40>(v8491)
  t604 = extract<39:32>(v8491)
  t605 = extract<31:24>(v8491)
  t606 = extract<23:16>(v8491)
  t607 = extract<15:8>(v8491)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181668825: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c28583: mov rbp, rsp
    rbp = v2791;

    // 0x180c2858d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180c28595: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x180c285bf: mov rcx, rdx
    rcx = v2828;

    // 0x180c285fc: mov r8, rdx
    r8 = v2921;

    // 0x180c28632: mov rcx, rdx
    rcx = v2983;

    // 0x180c28635: or rcx, r8
    rcx = v2996;

    // 0x180c2863c: imul rax, rcx
    rax = v2870;

    // 0x180c28659: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180c28672: mov r9, rax
    r9 = v3064;

    // 0x180c28675: mov r14, rax
    r14 = v3064;

    // 0x180c28678: xor r9, rdi
    r9 = t1;

    // 0x180c2867b: imul r9, rdi
    r9 = t2;

    // 0x180c2868a: mov rax, r9
    rax = v3092;

    // 0x180c2868f: shr rax, cl
    rax = t3;

    // 0x180c28692: mov rdx, r9
    rdx = v3092;

    // 0x180c28695: shr rdx, 0x20
    rdx = t4;

    // 0x180c28699: mov ecx, eax
    rcx = t5;

    // 0x180c2869b: shr rdx, cl
    rdx = t6;

    // 0x180c2869e: xor rdx, r9
    rdx = t7;

    // 0x180c286ab: mov r10, r14
    r10 = v3083;

    // 0x180c286ae: xor r10, r9
    r10 = t8;

    // 0x180c286b1: imul r10, r9
    r10 = t9;

    // 0x180c286b5: mov rax, r10
    rax = v3161;

    // 0x180c286ba: shr rax, cl
    rax = t10;

    // 0x180c286bd: imul rdx, rdi
    rdx = t11;

    // 0x180c286c1: mov rdi, r10
    rdi = v3161;

    // 0x180c286c4: shr rdi, 0x20
    rdi = t12;

    // 0x180c286c8: mov ecx, eax
    rcx = t13;

    // 0x180c286ca: shr rdi, cl
    rdi = t14;

    // 0x180c286cd: xor rdi, r10
    rdi = t15;

    // 0x180c286d0: imul rdi, r9
    rdi = t16;

    // 0x180c286dc: xor rdx, rdi
    rdx = t17;

    // 0x180c286df: mov r13, rdi
    r13 = v3206;

    // 0x180c286ec: xor rax, rdx
    rax = t18;

    // 0x180c2870b: mov r9, r14
    r9 = v3083;

    // 0x180c2870e: xor r9, rdi
    r9 = t19;

    // 0x180c28711: imul r9, rdi
    r9 = t20;

    // 0x180c28715: mov rax, r9
    rax = v3278;

    // 0x180c2871e: shr rax, cl
    rax = t21;

    // 0x180c28721: mov r10, r9
    r10 = v3278;

    // 0x180c28724: shr r10, 0x20
    r10 = t22;

    // 0x180c28728: mov ecx, eax
    rcx = t23;

    // 0x180c2872a: shr r10, cl
    r10 = t24;

    // 0x180c2872d: xor r10, r9
    r10 = t25;

    // 0x180c28730: imul r10, rdi
    r10 = t26;

    // 0x180c2873b: xor r10, r13
    r10 = t27;

    // 0x180c28748: mov r9, r14
    r9 = v3083;

    // 0x180c2874b: xor r9, rdi
    r9 = t28;

    // 0x180c2874e: imul r9, rdi
    r9 = t29;

    // 0x180c28752: mov rax, r9
    rax = v3356;

    // 0x180c28757: shr rax, cl
    rax = t30;

    // 0x180c28764: xor rcx, r10
    rcx = t31;

    // 0x180c2876b: mov r10, r9
    r10 = v3356;

    // 0x180c2876e: shr r10, 0x20
    r10 = t32;

    // 0x180c28772: mov ecx, eax
    rcx = t33;

    // 0x180c28774: shr r10, cl
    r10 = t34;

    // 0x180c28777: xor r10, r9
    r10 = t35;

    // 0x180c2877a: imul r10, rdi
    r10 = t36;

    // 0x180c2877e: xor r10, r13
    r10 = t37;

    // 0x180c2878d: xor r11, r10
    r11 = t38;

    // 0x180c28790: sete al
    rax = t39;

    // 0x180c2879a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c287ac: mov r10, rax
    r10 = v3457;

    // 0x180c287af: mov rsi, rax
    rsi = v3457;

    // 0x180c287b2: xor r10, r9
    r10 = t40;

    // 0x180c287b5: imul r10, r9
    r10 = t41;

    // 0x180c287c2: mov rax, r10
    rax = v3472;

    // 0x180c287c7: shr rax, cl
    rax = t42;

    // 0x180c287ca: mov rdx, r10
    rdx = v3472;

    // 0x180c287cd: shr rdx, 0x20
    rdx = t43;

    // 0x180c287d1: mov ecx, eax
    rcx = t44;

    // 0x180c287d3: shr rdx, cl
    rdx = t45;

    // 0x180c287e0: mov r13, rsi
    r13 = v3463;

    // 0x180c287e3: xor r13, r14
    r13 = t46;

    // 0x180c287e6: imul r13, r14
    r13 = t47;

    // 0x180c287ea: mov rax, r13
    rax = v3534;

    // 0x180c287ef: shr rax, cl
    rax = t48;

    // 0x180c287f2: xor rdx, r10
    rdx = t49;

    // 0x180c287f5: mov r10, r13
    r10 = v3534;

    // 0x180c287f8: shr r10, 0x20
    r10 = t50;

    // 0x180c287fc: mov ecx, eax
    rcx = t51;

    // 0x180c287fe: shr r10, cl
    r10 = t52;

    // 0x180c28801: imul rdx, r9
    rdx = t53;

    // 0x180c28805: xor r10, r13
    r10 = t54;

    // 0x180c28808: imul r10, r14
    r10 = t55;

    // 0x180c2880c: xor r10, rdx
    r10 = t56;

    // 0x180c28819: xor rax, r10
    rax = t57;

    // 0x180c28838: mov r10, rsi
    r10 = v3463;

    // 0x180c2883b: xor r10, r9
    r10 = t58;

    // 0x180c2883e: imul r10, r9
    r10 = t59;

    // 0x180c28842: mov rax, r10
    rax = v3643;

    // 0x180c2884a: shr rax, cl
    rax = t60;

    // 0x180c2884d: mov r14, r10
    r14 = v3643;

    // 0x180c28850: shr r14, 0x20
    r14 = t61;

    // 0x180c28854: mov ecx, eax
    rcx = t62;

    // 0x180c28856: shr r14, cl
    r14 = t63;

    // 0x180c28859: xor r14, r10
    r14 = t64;

    // 0x180c2885c: imul r14, r9
    r14 = t65;

    // 0x180c28860: xor r14, rdx
    r14 = t66;

    // 0x180c28876: xor rax, r14
    rax = t67;

    // 0x180c28880: sete cl
    rcx = t68;

    // 0x180c28890: mov r10, rsi
    r10 = v3463;

    // 0x180c28893: xor r10, r9
    r10 = t69;

    // 0x180c28896: imul r10, r9
    r10 = t70;

    // 0x180c2889a: mov rax, r10
    rax = v3757;

    // 0x180c2889f: shr rax, cl
    rax = t71;

    // 0x180c288a2: mov r14, r10
    r14 = v3757;

    // 0x180c288a5: shr r14, 0x20
    r14 = t72;

    // 0x180c288a9: mov ecx, eax
    rcx = t73;

    // 0x180c288ab: shr r14, cl
    r14 = t74;

    // 0x180c288ae: xor r14, r10
    r14 = t75;

    // 0x180c288b1: imul r14, r9
    r14 = t76;

    // 0x180c288b5: xor r14, rdx
    r14 = t77;

    // 0x180c288c5: xor rcx, r14
    rcx = t78;

    // 0x180c288cf: sete r8b
    r8 = t79;

    // 0x180c288da: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180c288ec: mov r14, rsi
    r14 = v3849;

    // 0x180c288ef: xor r14, r9
    r14 = t80;

    // 0x180c288f2: imul r14, r9
    r14 = t81;

    // 0x180c288ff: mov rax, r14
    rax = v3862;

    // 0x180c28904: shr rax, cl
    rax = t82;

    // 0x180c28907: mov r10, r14
    r10 = v3862;

    // 0x180c2890a: shr r10, 0x20
    r10 = t83;

    // 0x180c2890e: mov ecx, eax
    rcx = t84;

    // 0x180c28910: shr r10, cl
    r10 = t85;

    // 0x180c2891d: mov rax, rsi
    rax = v3849;

    // 0x180c28920: xor rax, r13
    rax = t86;

    // 0x180c28923: imul rax, r13
    rax = t87;

    // 0x180c28927: mov rdx, rax
    rdx = v3924;

    // 0x180c2892c: shr rdx, cl
    rdx = t88;

    // 0x180c2892f: xor r10, r14
    r10 = t89;

    // 0x180c28932: mov r14, rax
    r14 = v3924;

    // 0x180c28935: shr r14, 0x20
    r14 = t90;

    // 0x180c28939: mov ecx, edx
    rcx = t91;

    // 0x180c2893b: shr r14, cl
    r14 = t92;

    // 0x180c2893e: imul r10, r9
    r10 = t93;

    // 0x180c28942: xor r14, rax
    r14 = t94;

    // 0x180c28945: imul r14, r13
    r14 = t95;

    // 0x180c28949: xor r10, r14
    r10 = t96;

    // 0x180c28959: sete r13b
    r13 = t97;

    // 0x180c28972: mov r9, rsi
    r9 = v3849;

    // 0x180c28975: xor r9, rdx
    r9 = t98;

    // 0x180c28978: imul r9, rdx
    r9 = t99;

    // 0x180c2897c: mov rax, r9
    rax = v4025;

    // 0x180c28984: shr rax, cl
    rax = t100;

    // 0x180c28987: mov r10, r9
    r10 = v4025;

    // 0x180c2898a: shr r10, 0x20
    r10 = t101;

    // 0x180c2898e: mov ecx, eax
    rcx = t102;

    // 0x180c28990: shr r10, cl
    r10 = t103;

    // 0x180c28993: xor r10, r9
    r10 = t104;

    // 0x180c28996: imul r10, rdx
    r10 = t105;

    // 0x180c2899a: xor r10, r14
    r10 = t106;

    // 0x180c289b3: sete dil
    rdi = t107;

    // 0x180c289c7: xor rsi, rdx
    rsi = t108;

    // 0x180c289ca: imul rsi, rdx
    rsi = t109;

    // 0x180c289ce: mov rax, rsi
    rax = v4127;

    // 0x180c289d3: shr rax, cl
    rax = t110;

    // 0x180c289d6: mov r10, rsi
    r10 = v4127;

    // 0x180c289d9: shr r10, 0x20
    r10 = t111;

    // 0x180c289dd: mov ecx, eax
    rcx = t112;

    // 0x180c289df: shr r10, cl
    r10 = t113;

    // 0x180c289e2: xor r10, rsi
    r10 = t114;

    // 0x180c289e5: imul r10, rdx
    r10 = t115;

    // 0x180c289e9: xor r10, r14
    r10 = t116;

    // 0x180c289fb: sete cl
    rcx = t117;

    // 0x180c289fe: mov rsi, rcx
    rsi = v4196;

    // 0x180c28a0e: mov r10, qword ptr [rbp - 0x40]
    r10 = v3066;

    // 0x180c28a18: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2921;

    // 0x180c28a1e: mov eax, r8d
    rax = t118;

    // 0x180c28a21: and al, byte ptr [rbp - 0x70]
    rax = t119;

    // 0x180c28a24: and al, dl
    rax = t120;

    // 0x180c28a2c: mov edx, r13d
    rdx = t121;

    // 0x180c28a2f: and dl, sil
    rdx = t122;

    // 0x180c28a32: and dl, r10b
    rdx = t123;

    // 0x180c28a51: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2983;

    // 0x180c28a5b: or r11, qword ptr [rbp - 0x78]
    r11 = t124;

    // 0x180c28a5f: setne dil
    rdi = t125;

    // 0x180c28a6e: mov cl, byte ptr [rbp - 0x50]
    rcx = t126;

    // 0x180c28a71: or cl, r10b
    rcx = t127;

    // 0x180c28a74: or cl, dil
    rcx = t128;

    // 0x180c28a77: movzx ecx, cl
    rcx = t129;

    // 0x180c28a80: and edx, ecx
    rdx = t130;

    // 0x180c28a84: or eax, edx
    rax = t130;

    // 0x180c28a90: imul rcx, rax
    rcx = t131;

    // 0x180c28a9e: mul rdx
    rax = t132;
    rdx = t133;

    // 0x180c28aa1: add rdx, rcx
    rdx = t134;

    // 0x180c28aae: add rax, rcx
    rax = t135;

    // 0x180c28ab1: mov r8, rax
    r8 = v4436;

    // 0x180c28ac5: adc rax, rdx
    rax = t136;

    // 0x180c28b11: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c28b1c: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c28b2d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c28b39: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c28b45: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c28b51: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180c28b5d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180c28b74: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x180c28b83: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180c28ba9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180c28bb8: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180c28bf1: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3028;

    // 0x180c28c14: mov r9, rsi
    r9 = v4688;

    // 0x180c28c38: or r9, r8
    r9 = v4718;

    // 0x180c28c3b: mov rdi, rsi
    rdi = v4688;

    // 0x180c28c5d: or r8, rdi
    r8 = v4820;

    // 0x180c28c67: mov rdi, r10
    rdi = v4843;

    // 0x180c28c6d: imul rdi, qword ptr [rbp - 0x20]
    rdi = v4847;

    // 0x180c28cb5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2828;

    // 0x180c28cbc: sub rsi, r9
    rsi = v4933;

    // 0x180c28ccc: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2813;

    // 0x180c28cd6: add rdi, r9
    rdi = v4961;

    // 0x180c28cde: add rdi, r8
    rdi = v4969;

    // 0x180c28d29: mov r12, qword ptr [rbp - 0x40]
    r12 = v3066;

    // 0x180c28d56: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3083;

    // 0x180c28f16: mov rdi, r15
    rdi = v2815;

    // 0x180c28f2d: mov rax, r13
    rax = v4991;

    // 0x180c28f30: xor r13, r15
    r13 = v5621;

    // 0x180c28f3f: mov r8, r13
    r8 = v5632;

    // 0x180c28f58: mov rsi, r13
    rsi = v5632;

    // 0x180c28f7f: mov r9, rax
    r9 = v5623;

    // 0x180c28f82: xor r9, rbx
    r9 = v5720;

    // 0x180c28f89: mov r8, r9
    r8 = v5731;

    // 0x180c28fa2: mov r10, r9
    r10 = v5731;

    // 0x180c28fb9: mov r8, rax
    r8 = v5623;

    // 0x180c28fbc: mov r14, rax
    r14 = v5623;

    // 0x180c28fbf: xor r8, r11
    r8 = v5785;

    // 0x180c28fc6: mov rax, r8
    rax = v5798;

    // 0x180c28fd5: mov r13, r8
    r13 = v5798;

    // 0x180c28ff9: mov r9, r14
    r9 = v5789;

    // 0x180c29003: xor r9, rax
    r9 = v5871;

    // 0x180c2900a: mov r8, r9
    r8 = v5893;

    // 0x180c29019: mov r10, r9
    r10 = v5893;

    // 0x180c2904a: mov r8, r12
    r8 = v5058;

    // 0x180c2904d: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5306;

    // 0x180c29058: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5344;

    // 0x180c29060: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5382;

    // 0x180c2906b: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5420;

    // 0x180c29076: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5458;

    // 0x180c29081: mov r9, qword ptr [rbp - 0x20]
    r9 = v5496;

    // 0x180c2908d: mov r9, qword ptr [rbp - 0x18]
    r9 = v5534;

    // 0x180c29099: mov r9, qword ptr [rbp - 0x10]
    r9 = v5572;

    // 0x180c290a5: mov r9, qword ptr [rbp - 0x38]
    r9 = v5666;

    // 0x180c290b1: mov r9, qword ptr [rbp - 0x30]
    r9 = v5748;

    // 0x180c290bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v5849;

    // 0x180c290e9: xor r14, rax
    r14 = v6136;

    // 0x180c290f0: mov r8, r14
    r8 = v6145;

    // 0x180c290f8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4643;

    // 0x180c29108: mov rdx, r14
    rdx = v6145;

    // 0x180c29112: shr rdx, cl
    rdx = v6177;

    // 0x180c2913f: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2815;

    // 0x180c29149: mov r9, qword ptr [rbp - 0x80]
    r9 = v2953;

    // 0x180c2915e: sub r13, r10
    r13 = v6271;

    // 0x180c29165: mov rax, qword ptr [rbp - 0x78]
    rax = v3373;

    // 0x180c29169: or rax, qword ptr [rbp - 0x170]
    rax = t137;

    // 0x180c29170: mov r14, qword ptr [rbp - 0x138]
    r14 = v3463;

    // 0x180c2918a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6007;

    // 0x180c29193: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6024;

    // 0x180c2919c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6041;

    // 0x180c291a5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6058;

    // 0x180c291ae: sete al
    rax = t138;

    // 0x180c291bb: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3083;

    // 0x180c291c2: xor rdi, rsi
    rdi = t139;

    // 0x180c291c5: imul rdi, rsi
    rdi = t140;

    // 0x180c291c9: mov rdx, rdi
    rdx = v6461;

    // 0x180c291cf: shr rdx, cl
    rdx = t141;

    // 0x180c291d2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6075;

    // 0x180c291de: mov rax, r9
    rax = v6497;

    // 0x180c291e1: mov r9, rdi
    r9 = v6461;

    // 0x180c291e4: shr r9, 0x20
    r9 = t142;

    // 0x180c291e8: mov ecx, edx
    rcx = t143;

    // 0x180c291ea: shr r9, cl
    r9 = t144;

    // 0x180c291f0: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3444;

    // 0x180c29200: xor r9, rdi
    r9 = t145;

    // 0x180c29203: imul r9, rsi
    r9 = t146;

    // 0x180c29207: xor r9, qword ptr [rbp - 0x168]
    r9 = t147;

    // 0x180c2920e: add r13, r10
    r13 = v6243;

    // 0x180c29211: sub r9, r13
    r9 = v6558;

    // 0x180c2921e: add rax, r9
    rax = t148;

    // 0x180c29225: add rax, r13
    rax = v6565;

    // 0x180c29228: mov ecx, dword ptr [rbp - 0x54]
    rcx = t149;

    // 0x180c2922b: and cl, byte ptr [rbp - 0x70]
    rcx = t150;

    // 0x180c2922e: mov r15, r8
    r15 = v6247;

    // 0x180c29234: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2921;

    // 0x180c2923a: and cl, dl
    rcx = t151;

    // 0x180c29249: mov r9, r14
    r9 = v6294;

    // 0x180c2924c: xor r9, rdi
    r9 = t152;

    // 0x180c2924f: imul r9, rdi
    r9 = t153;

    // 0x180c29253: mov rdx, r9
    rdx = v6646;

    // 0x180c29256: mov cl, byte ptr [rbp - 3]
    rcx = t154;

    // 0x180c29259: shr rdx, cl
    rdx = t155;

    // 0x180c2925c: mov r8, qword ptr [rbp - 0x98]
    r8 = v3836;

    // 0x180c29266: mov rsi, r9
    rsi = v6646;

    // 0x180c29269: shr rsi, 0x20
    rsi = t156;

    // 0x180c2926d: mov ecx, edx
    rcx = t157;

    // 0x180c2926f: shr rsi, cl
    rsi = t158;

    // 0x180c29272: xor rsi, r9
    rsi = t159;

    // 0x180c29275: imul rsi, rdi
    rsi = t160;

    // 0x180c29279: xor rsi, qword ptr [rbp - 0x158]
    rsi = t161;

    // 0x180c2928e: sub rdi, rax
    rdi = v6718;

    // 0x180c29299: mov rcx, rsi
    rcx = v6700;

    // 0x180c2929c: sub rcx, rax
    rcx = v6734;

    // 0x180c2929f: sub rcx, rdi
    rcx = v6736;

    // 0x180c292ac: add r9, rcx
    r9 = t162;

    // 0x180c292af: mov ecx, dword ptr [rbp - 0xac]
    rcx = t163;

    // 0x180c292b5: and cl, byte ptr [rbp - 1]
    rcx = t164;

    // 0x180c292bb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3066;

    // 0x180c292c1: and cl, dl
    rcx = t165;

    // 0x180c292c3: mov r11d, ecx
    r11 = t166;

    // 0x180c292d0: mov r10, qword ptr [rbp - 0x90]
    r10 = v3849;

    // 0x180c292d7: xor r10, rsi
    r10 = t167;

    // 0x180c292da: imul r10, rsi
    r10 = t168;

    // 0x180c292de: mov rdx, r10
    rdx = v6804;

    // 0x180c292e1: mov cl, byte ptr [rbp - 2]
    rcx = t169;

    // 0x180c292e4: shr rdx, cl
    rdx = t170;

    // 0x180c292eb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4196;

    // 0x180c292f5: mov r13, r10
    r13 = v6804;

    // 0x180c292f8: shr r13, 0x20
    r13 = t171;

    // 0x180c292fc: mov ecx, edx
    rcx = t172;

    // 0x180c292fe: shr r13, cl
    r13 = t173;

    // 0x180c29301: xor r13, r10
    r13 = t174;

    // 0x180c29304: imul r13, rsi
    r13 = t175;

    // 0x180c29308: xor r13, qword ptr [rbp - 0x148]
    r13 = t176;

    // 0x180c2931e: add rcx, rax
    rcx = v6595;

    // 0x180c29321: sub r13, rax
    r13 = v6860;

    // 0x180c29324: sub r13, rdi
    r13 = v6892;

    // 0x180c29327: sub r13, r9
    r13 = v6900;

    // 0x180c29334: sub rax, rcx
    rax = v6916;

    // 0x180c2933e: mov rsi, rdx
    rsi = v6926;

    // 0x180c29341: sub r13, rax
    r13 = v6908;

    // 0x180c2934e: add rdx, r13
    rdx = t177;

    // 0x180c29351: add rcx, qword ptr [rbp - 0xd0]
    rcx = v4494;

    // 0x180c29358: add rcx, rax
    rcx = v6952;

    // 0x180c2936c: mov r10, r14
    r10 = v6823;

    // 0x180c2936f: add rax, rdx
    rax = v6970;

    // 0x180c29376: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4459;

    // 0x180c2937d: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4509;

    // 0x180c29388: mov rax, qword ptr [rbp - 0x110]
    rax = v4436;

    // 0x180c29396: add rdx, rcx
    rdx = v7007;

    // 0x180c29399: add rdx, qword ptr [rbp - 0x118]
    rdx = v4690;

    // 0x180c293b1: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2813;

    // 0x180c293b8: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4548;

    // 0x180c293bf: sub rcx, r14
    rcx = t178;

    // 0x180c293c2: sub rcx, rax
    rcx = t179;

    // 0x180c293c5: mov rdx, rcx
    rdx = v7077;

    // 0x180c293d2: add rcx, rdx
    rcx = t180;

    // 0x180c293e5: mov rdi, rdx
    rdi = v7107;

    // 0x180c293e8: or r12, r8
    r12 = v6663;

    // 0x180c293eb: mov rdx, r12
    rdx = v7117;

    // 0x180c293ee: mov r11, r12
    r11 = v7117;

    // 0x180c293f5: or rdx, rsi
    rdx = v6932;

    // 0x180c293f8: mov rbx, rsi
    rbx = v6932;

    // 0x180c293ff: mov r13, rdx
    r13 = v7139;

    // 0x180c29402: mov rsi, rdx
    rsi = v7139;

    // 0x180c29405: or r13, qword ptr [rbp - 0x68]
    r13 = v6253;

    // 0x180c29409: or r13, r10
    r13 = v6982;

    // 0x180c2940c: mov r12, qword ptr [rbp - 0x88]
    r12 = v6529;

    // 0x180c29413: or r13, r12
    r13 = v7177;

    // 0x180c29416: or r13, qword ptr [rbp - 0x60]
    r13 = v6225;

    // 0x180c2941e: add rdi, rcx
    rdi = v7115;

    // 0x180c29425: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2983;

    // 0x180c2942c: mov rax, qword ptr [rbp - 0x198]
    rax = v4294;

    // 0x180c29435: mov ecx, dword ptr [rbp - 0xb0]
    rcx = t129;

    // 0x180c2943b: and cl, al
    rcx = t181;

    // 0x180c2943d: or rsi, r10
    rsi = v6982;

    // 0x180c29444: movzx eax, cl
    rax = t182;

    // 0x180c29447: or rax, rsi
    rax = v7256;

    // 0x180c29454: imul rcx, rax
    rcx = t183;

    // 0x180c29462: add r8, rcx
    r8 = t184;

    // 0x180c2946f: mov rax, r15
    rax = v6613;

    // 0x180c29492: mov rax, qword ptr [rbp - 0x120]
    rax = v4589;

    // 0x180c29499: and r15, rax
    r15 = t185;

    // 0x180c2949c: imul r8, rax
    r8 = t186;

    // 0x180c294a0: shr rax, cl
    rax = t187;

    // 0x180c294a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3849;

    // 0x180c294aa: sub rcx, rax
    rcx = t188;

    // 0x180c294b1: add rcx, rax
    rcx = v7354;

    // 0x180c294bb: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4561;

    // 0x180c294bf: mov rdi, qword ptr [rbp - 0x160]
    rdi = v4688;

    // 0x180c294c6: sub rcx, rdi
    rcx = v7394;

    // 0x180c294c9: mov rax, rdx
    rax = v7216;

    // 0x180c294cc: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v4307;

    // 0x180c294d3: or rax, rsi
    rax = v7406;

    // 0x180c294d6: or rax, rbx
    rax = v7410;

    // 0x180c294e0: or rax, r10
    rax = v7417;

    // 0x180c294e3: or rax, r11
    rax = v7435;

    // 0x180c294e6: or rax, r12
    rax = v7442;

    // 0x180c294e9: imul rcx, rax
    rcx = v7398;

    // 0x180c294ed: add rcx, rdi
    rcx = v7456;

    // 0x180c294f4: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3083;

    // 0x180c294fb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5789;

    // 0x180c29502: sub rbx, rcx
    rbx = v7479;

    // 0x180c29505: imul rbx, rax
    rbx = v7483;

    // 0x180c29509: mov r11, qword ptr [rbp - 0x178]
    r11 = v4522;

    // 0x180c29510: sub r11, rcx
    r11 = v7495;

    // 0x180c29517: add r11, rcx
    r11 = v7481;

    // 0x180c2951a: add rbx, rcx
    rbx = v7491;

    // 0x180c29546: mov rax, qword ptr [rbp - 0x150]
    rax = v5010;

    // 0x180c2954d: or rax, rsi
    rax = v7547;

    // 0x180c29550: or rax, r10
    rax = v7549;

    // 0x180c29553: imul rax, rcx
    rax = v7539;

    // 0x180c29557: mov rcx, rax
    rcx = v7563;

    // 0x180c2956a: mov r10, qword ptr [rbp - 0x180]
    r10 = v4574;

    // 0x180c29571: sub r10, r15
    r10 = t189;

    // 0x180c29578: add r10, r15
    r10 = v7343;

    // 0x180c29585: mov r9, qword ptr [rbp - 0x190]
    r9 = v4617;

    // 0x180c2958f: mov r15, qword ptr [rbp - 0x188]
    r15 = v4656;

    // 0x180c29596: or rcx, r15
    rcx = v7620;

    // 0x180c2959c: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v4604;

    // 0x180c295a3: mov r13, rdi
    r13 = v7637;

    // 0x180c295a9: mov r14, qword ptr [rbp - 0x1c0]
    r14 = v3818;

    // 0x180c295b0: or r14, qword ptr [rbp - 0x1d8]
    r14 = t190;

    // 0x180c295bf: or r14, qword ptr [rbp - 0x1d0]
    r14 = t191;

    // 0x180c295c6: mov r14, qword ptr [rbp - 0x28]
    r14 = v6984;

    // 0x180c295ca: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x180c295d5: mov r14, qword ptr [rbp - 0x80]
    r14 = v7037;

    // 0x180c295de: mov r14, qword ptr [rbp - 0x10]
    r14 = v7013;

    // 0x180c295ec: mov r11, qword ptr [rbp - 0x78]
    r11 = v7197;

    // 0x180c295f5: mov r11, qword ptr [rbp - 0x90]
    r11 = v7375;

    // 0x180c29604: mov r11, qword ptr [rbp - 0x50]
    r11 = v7460;

    // 0x180c29630: setne al
    rax = t192;

    // 0x180c29633: or dl, al
    rdx = t193;

    // 0x180c29635: movzx eax, dl
    rax = t194;

    // 0x180c29638: and eax, esi
    rax = t195;

    // 0x180c2963a: or eax, dword ptr [rbp - 0xb4]
    rax = t195;

    // 0x180c29640: imul r13, rax
    r13 = t196;

    // 0x180c29644: mul r9
    rax = t197;
    rdx = t198;

    // 0x180c29647: or rdx, r13
    rdx = t199;

    // 0x180c2964a: add rax, rcx
    rax = t200;

    // 0x180c2964d: adc rdx, rdi
    rdx = t201;

    // 0x180c2966a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4630;

    // 0x180c29675: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7285;

    // 0x180c29693: mov r14, qword ptr [rbp - 0x60]
    r14 = v6225;

    // 0x180c296ad: sub rax, r14
    rax = v7895;

    // 0x180c296c0: add rdi, r13
    rdi = v7961;

    // 0x180c296c3: mov r9, qword ptr [rbp - 0x68]
    r9 = v6253;

    // 0x180c296cb: sub r13, rdi
    r13 = v7929;

    // 0x180c296d8: add r8, r13
    r8 = v7985;

    // 0x180c296db: mov rsi, qword ptr [rbp - 0x88]
    rsi = v6529;

    // 0x180c296e6: or rsi, r9
    rsi = v7971;

    // 0x180c296ed: sub rcx, r14
    rcx = v7911;

    // 0x180c296f0: sub rcx, rax
    rcx = v8012;

    // 0x180c296f8: add r14, qword ptr [rbp - 0x38]
    r14 = v7322;

    // 0x180c296fc: add r14, rax
    r14 = v8032;

    // 0x180c296ff: add r14, rcx
    r14 = v8040;

    // 0x180c29714: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6092;

    // 0x180c2971f: add rax, rcx
    rax = v8069;

    // 0x180c2972c: add rcx, qword ptr [rbp - 0x1b8]
    rcx = v8091;

    // 0x180c29733: mov rsi, rax
    rsi = v8083;

    // 0x180c29739: mov r9, rsi
    r9 = v8103;

    // 0x180c2973c: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4494;

    // 0x180c29749: mov r11, qword ptr [rbp - 0x30]
    r11 = v7117;

    // 0x180c29751: sub rsi, rcx
    rsi = v8103;

    // 0x180c29764: add rax, rcx
    rax = v8155;

    // 0x180c29774: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6932;

    // 0x180c2977c: add rcx, r9
    rcx = v8173;

    // 0x180c297ab: add rax, qword ptr [rbp - 0x20]
    rax = t202;

    // 0x180c297b7: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v4535;

    // 0x180c297ce: add rcx, rax
    rcx = v8272;

    // 0x180c297d9: sub r13, r8
    r13 = v7977;

    // 0x180c297e6: add rax, r13
    rax = v8307;

    // 0x180c297ed: sub r13, rax
    r13 = v8299;

    // 0x180c297fa: add rcx, r13
    rcx = v8329;

    // 0x180c29801: sub r13, rcx
    r13 = v8321;

    // 0x180c2980e: add rsi, r13
    rsi = v8351;

    // 0x180c29819: add rdx, r9
    rdx = v8260;

    // 0x180c2981c: add rdx, rdi
    rdx = v8365;

    // 0x180c2981f: add rdx, r8
    rdx = v8373;

    // 0x180c29822: add rdx, rax
    rdx = v8381;

    // 0x180c29825: add rdx, rcx
    rdx = v8389;

    // 0x180c29828: add rdx, rsi
    rdx = v8397;

    // 0x180c29843: pop rbp
    rbp = v2057;

    // 0x1803f4ffd: mov rsp, r12
    rsp = v7676;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7509;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7726;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7739;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7752;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7517;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7601;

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
    rsi = v7350;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t203;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8048;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18012540a: mov rdi, r8
    rdi = v8463;

    // 0x18012540d: mov rsi, rcx
    rsi = v8471;

    // 0x18012541a: mov r10, r8
    r10 = v8463;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v8624;

    // 0x180125428: mov rcx, r10
    rcx = v8624;

    // 0x180125432: mov r8, rdx
    r8 = v8473;

    // 0x180125435: xor rbx, r10
    rbx = v8646;

    // 0x18012543c: xor rbx, rdi
    rbx = v8662;

    // 0x18012543f: shl r8, 0x27
    r8 = t204;

    // 0x180125443: or r8, r9
    r8 = t205;

    // 0x18012545e: xor rcx, rdi
    rcx = v8693;

    // 0x180125461: xor rcx, rax
    rcx = v8695;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v8715;

    // 0x18012547c: mov rdx, rsi
    rdx = v8618;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee7f = t213;
    *(uint8_t*)0x7fff001fee7e = t214;
    *(uint8_t*)0x7fff001fee7d = t215;
    *(uint8_t*)0x7fff001fee7c = t216;
    *(uint8_t*)0x7fff001fee7b = t217;
    *(uint8_t*)0x7fff001fee7a = t218;
    *(uint8_t*)0x7fff001fee79 = t219;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001feebf = t227;
    *(uint8_t*)0x7fff001feebe = t228;
    *(uint8_t*)0x7fff001feebd = t229;
    *(uint8_t*)0x7fff001feebc = t230;
    *(uint8_t*)0x7fff001feebb = t231;
    *(uint8_t*)0x7fff001feeba = t232;
    *(uint8_t*)0x7fff001feeb9 = t233;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t234;
    *(uint8_t*)0x7fff001feec6 = t235;
    *(uint8_t*)0x7fff001feec5 = t236;
    *(uint8_t*)0x7fff001feec4 = t237;
    *(uint8_t*)0x7fff001feec3 = t238;
    *(uint8_t*)0x7fff001feec2 = t239;
    *(uint8_t*)0x7fff001feec1 = t240;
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
    *(uint8_t*)0x7fff001feee7 = t241;
    *(uint8_t*)0x7fff001feee6 = t242;
    *(uint8_t*)0x7fff001feee5 = t243;
    *(uint8_t*)0x7fff001feee4 = t244;
    *(uint8_t*)0x7fff001feee3 = t245;
    *(uint8_t*)0x7fff001feee2 = t246;
    *(uint8_t*)0x7fff001feee1 = t247;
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
    *(uint8_t*)0x7fff001feeff = t248;
    *(uint8_t*)0x7fff001feefe = t249;
    *(uint8_t*)0x7fff001feefd = t250;
    *(uint8_t*)0x7fff001feefc = t251;
    *(uint8_t*)0x7fff001feefb = t252;
    *(uint8_t*)0x7fff001feefa = t253;
    *(uint8_t*)0x7fff001feef9 = t254;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t255;
    *(uint8_t*)0x7fff001fef0e = t256;
    *(uint8_t*)0x7fff001fef0d = t257;
    *(uint8_t*)0x7fff001fef0c = t258;
    *(uint8_t*)0x7fff001fef0b = t259;
    *(uint8_t*)0x7fff001fef0a = t260;
    *(uint8_t*)0x7fff001fef09 = t261;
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
    *(uint8_t*)0x7fff001fef37 = t262;
    *(uint8_t*)0x7fff001fef36 = t263;
    *(uint8_t*)0x7fff001fef35 = t264;
    *(uint8_t*)0x7fff001fef34 = t265;
    *(uint8_t*)0x7fff001fef33 = t266;
    *(uint8_t*)0x7fff001fef32 = t267;
    *(uint8_t*)0x7fff001fef31 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef7f = t276;
    *(uint8_t*)0x7fff001fef7e = t277;
    *(uint8_t*)0x7fff001fef7d = t278;
    *(uint8_t*)0x7fff001fef7c = t279;
    *(uint8_t*)0x7fff001fef7b = t280;
    *(uint8_t*)0x7fff001fef7a = t281;
    *(uint8_t*)0x7fff001fef79 = t282;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t283;
    *(uint8_t*)0x7fff001fefbe = t284;
    *(uint8_t*)0x7fff001fefbd = t285;
    *(uint8_t*)0x7fff001fefbc = t286;
    *(uint8_t*)0x7fff001fefbb = t287;
    *(uint8_t*)0x7fff001fefba = t288;
    *(uint8_t*)0x7fff001fefb9 = t289;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180402fa8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181668836: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181668841: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xf4581fce8f1e8031f41a146103fe3650;

    // 0x181668857: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180c28582: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c285b4: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2828;

    // 0x180c285b8: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2813;

    // 0x180c285de: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xde161a6569dc8397;

    // 0x180c285e4: mov dword ptr [rbp - 0xb8], edx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x1;
    *(uint32_t*)0x7fff001fed78 = 0x1;

    // 0x180c285f6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xde161a6569dc8398;

    // 0x180c285ff: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2921;

    // 0x180c2860f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb8b028b9c1c5f16;

    // 0x180c28615: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2953;

    // 0x180c28625: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeb8b028b9c1c5f15;

    // 0x180c2862b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2983;

    // 0x180c28638: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2998;

    // 0x180c28646: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3028;

    // 0x180c28656: cmp r15, rax
    *(bytes<0>*)<sym> = 0x444e1b1f669e05a4;

    // 0x180c28664: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3066;

    // 0x180c28699: mov ecx, eax
    *(bytes<0>*)<sym> = t290;

    // 0x180c286c8: mov ecx, eax
    *(bytes<0>*)<sym> = t291;

    // 0x180c286ef: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t292;
    *(uint8_t*)0x7fff001fecc6 = t293;
    *(uint8_t*)0x7fff001fecc5 = t294;
    *(uint8_t*)0x7fff001fecc4 = t295;
    *(uint8_t*)0x7fff001fecc3 = t296;
    *(uint8_t*)0x7fff001fecc2 = t297;
    *(uint8_t*)0x7fff001fecc1 = t298;
    *(uint64_t*)0x7fff001fecc0 = v3234;

    // 0x180c28704: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = t299;
    *(uint8_t*)0x7fff001fed8e = t300;
    *(uint8_t*)0x7fff001fed8d = t301;
    *(uint8_t*)0x7fff001fed8c = t302;
    *(uint8_t*)0x7fff001fed8b = t303;
    *(uint8_t*)0x7fff001fed8a = t304;
    *(uint8_t*)0x7fff001fed89 = t305;
    *(uint64_t*)0x7fff001fed88 = v3083;

    // 0x180c28718: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0xf0;

    // 0x180c28728: mov ecx, eax
    *(bytes<0>*)<sym> = t306;

    // 0x180c28734: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t307;
    *(uint8_t*)0x7fff001fecce = t308;
    *(uint8_t*)0x7fff001feccd = t309;
    *(uint8_t*)0x7fff001feccc = t310;
    *(uint8_t*)0x7fff001feccb = t311;
    *(uint8_t*)0x7fff001fecca = t312;
    *(uint8_t*)0x7fff001fecc9 = t313;
    *(uint64_t*)0x7fff001fecc8 = v3230;

    // 0x180c28767: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t314;
    *(uint8_t*)0x7fff001fedbe = t315;
    *(uint8_t*)0x7fff001fedbd = t316;
    *(uint8_t*)0x7fff001fedbc = t317;
    *(uint8_t*)0x7fff001fedbb = t318;
    *(uint8_t*)0x7fff001fedba = t319;
    *(uint8_t*)0x7fff001fedb9 = t320;
    *(uint64_t*)0x7fff001fedb8 = v3373;

    // 0x180c28772: mov ecx, eax
    *(bytes<0>*)<sym> = t321;

    // 0x180c28793: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3444;

    // 0x180c287d1: mov ecx, eax
    *(bytes<0>*)<sym> = t322;

    // 0x180c287fc: mov ecx, eax
    *(bytes<0>*)<sym> = t323;

    // 0x180c2881c: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t324;
    *(uint8_t*)0x7fff001fec5e = t325;
    *(uint8_t*)0x7fff001fec5d = t326;
    *(uint8_t*)0x7fff001fec5c = t327;
    *(uint8_t*)0x7fff001fec5b = t328;
    *(uint8_t*)0x7fff001fec5a = t329;
    *(uint8_t*)0x7fff001fec59 = t330;
    *(uint64_t*)0x7fff001fec58 = v3599;

    // 0x180c28831: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t331;
    *(uint8_t*)0x7fff001fecfe = t332;
    *(uint8_t*)0x7fff001fecfd = t333;
    *(uint8_t*)0x7fff001fecfc = t334;
    *(uint8_t*)0x7fff001fecfb = t335;
    *(uint8_t*)0x7fff001fecfa = t336;
    *(uint8_t*)0x7fff001fecf9 = t337;
    *(uint64_t*)0x7fff001fecf8 = v3463;

    // 0x180c28845: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xfc;

    // 0x180c28854: mov ecx, eax
    *(bytes<0>*)<sym> = t338;

    // 0x180c28863: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t339;
    *(uint8_t*)0x7fff001fecde = t340;
    *(uint8_t*)0x7fff001fecdd = t341;
    *(uint8_t*)0x7fff001fecdc = t342;
    *(uint8_t*)0x7fff001fecdb = t343;
    *(uint8_t*)0x7fff001fecda = t344;
    *(uint8_t*)0x7fff001fecd9 = t345;
    *(uint64_t*)0x7fff001fecd8 = v3575;

    // 0x180c28879: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t346;
    *(uint8_t*)0x7fff001fec66 = t347;
    *(uint8_t*)0x7fff001fec65 = t348;
    *(uint8_t*)0x7fff001fec64 = t349;
    *(uint8_t*)0x7fff001fec63 = t350;
    *(uint8_t*)0x7fff001fec62 = t351;
    *(uint8_t*)0x7fff001fec61 = t352;
    *(uint64_t*)0x7fff001fec60 = v3719;

    // 0x180c28883: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t353;
    *(uint32_t*)0x7fff001feddc = t354;

    // 0x180c288a9: mov ecx, eax
    *(bytes<0>*)<sym> = t355;

    // 0x180c288c8: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t356;
    *(uint8_t*)0x7fff001fec76 = t357;
    *(uint8_t*)0x7fff001fec75 = t358;
    *(uint8_t*)0x7fff001fec74 = t359;
    *(uint8_t*)0x7fff001fec73 = t360;
    *(uint8_t*)0x7fff001fec72 = t361;
    *(uint8_t*)0x7fff001fec71 = t362;
    *(uint64_t*)0x7fff001fec70 = v3818;

    // 0x180c288d3: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3836;

    // 0x180c2890e: mov ecx, eax
    *(bytes<0>*)<sym> = t363;

    // 0x180c28939: mov ecx, edx
    *(bytes<0>*)<sym> = t364;

    // 0x180c28956: cmp r10, rax
    *(bytes<0>*)<sym> = t365;

    // 0x180c2895d: mov byte ptr [rbp - 1], r13b
    *(uint8_t*)0x7fff001fee2f = t366;
    *(uint8_t*)0x7fff001fee2f = t366;

    // 0x180c2896b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t367;
    *(uint8_t*)0x7fff001feda6 = t368;
    *(uint8_t*)0x7fff001feda5 = t369;
    *(uint8_t*)0x7fff001feda4 = t370;
    *(uint8_t*)0x7fff001feda3 = t371;
    *(uint8_t*)0x7fff001feda2 = t372;
    *(uint8_t*)0x7fff001feda1 = t373;
    *(uint64_t*)0x7fff001feda0 = v3849;

    // 0x180c2897f: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xf8;

    // 0x180c2898e: mov ecx, eax
    *(bytes<0>*)<sym> = t374;

    // 0x180c2899d: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = t375;
    *(uint8_t*)0x7fff001fecee = t376;
    *(uint8_t*)0x7fff001feced = t377;
    *(uint8_t*)0x7fff001fecec = t378;
    *(uint8_t*)0x7fff001feceb = t379;
    *(uint8_t*)0x7fff001fecea = t380;
    *(uint8_t*)0x7fff001fece9 = t381;
    *(uint64_t*)0x7fff001fece8 = v3976;

    // 0x180c289b0: cmp r10, rax
    *(bytes<0>*)<sym> = t382;

    // 0x180c289b7: mov dword ptr [rbp - 0xac], edi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t383;
    *(uint32_t*)0x7fff001fed84 = t384;

    // 0x180c289dd: mov ecx, eax
    *(bytes<0>*)<sym> = t385;

    // 0x180c289f8: cmp r10, rax
    *(bytes<0>*)<sym> = t386;

    // 0x180c28a01: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4196;

    // 0x180c28a1e: mov eax, r8d
    *(bytes<0>*)<sym> = t387;

    // 0x180c28a2c: mov edx, r13d
    *(bytes<0>*)<sym> = t388;

    // 0x180c28a40: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4294;

    // 0x180c28a4a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4307;

    // 0x180c28a66: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x180c28a77: movzx ecx, cl
    *(bytes<0>*)<sym> = t389;
    *(bytes<0>*)<sym> = t390;

    // 0x180c28a7a: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = t391;
    *(uint8_t*)0x7fff001fed82 = t392;
    *(uint8_t*)0x7fff001fed81 = t393;
    *(uint8_t*)0x7fff001fed80 = v4380;
    *(uint32_t*)0x7fff001fed80 = v4381;

    // 0x180c28a80: and edx, ecx
    *(bytes<0>*)<sym> = t394;

    // 0x180c28ab4: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t395;
    *(uint8_t*)0x7fff001fed26 = t396;
    *(uint8_t*)0x7fff001fed25 = t397;
    *(uint8_t*)0x7fff001fed24 = t398;
    *(uint8_t*)0x7fff001fed23 = t399;
    *(uint8_t*)0x7fff001fed22 = t400;
    *(uint8_t*)0x7fff001fed21 = t401;
    *(uint64_t*)0x7fff001fed20 = v4436;

    // 0x180c28ac8: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t402;
    *(uint8_t*)0x7fff001fed06 = t403;
    *(uint8_t*)0x7fff001fed05 = t404;
    *(uint8_t*)0x7fff001fed04 = t405;
    *(uint8_t*)0x7fff001fed03 = t406;
    *(uint8_t*)0x7fff001fed02 = t407;
    *(uint8_t*)0x7fff001fed01 = t408;
    *(uint64_t*)0x7fff001fed00 = v4459;

    // 0x180c28b15: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xee;
    *(uint8_t*)0x7fff001fed66 = 0x2b;
    *(uint8_t*)0x7fff001fed65 = 0x35;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0xbf;
    *(uint8_t*)0x7fff001fed62 = 0x8d;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v4494;

    // 0x180c28b26: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4509;

    // 0x180c28b32: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t409;
    *(uint8_t*)0x7fff001fecbe = t410;
    *(uint8_t*)0x7fff001fecbd = t411;
    *(uint8_t*)0x7fff001fecbc = t412;
    *(uint8_t*)0x7fff001fecbb = t413;
    *(uint8_t*)0x7fff001fecba = t414;
    *(uint8_t*)0x7fff001fecb9 = t415;
    *(uint64_t*)0x7fff001fecb8 = v4522;

    // 0x180c28b3e: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v4535;

    // 0x180c28b4a: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t416;
    *(uint8_t*)0x7fff001fecf6 = t417;
    *(uint8_t*)0x7fff001fecf5 = t418;
    *(uint8_t*)0x7fff001fecf4 = t419;
    *(uint8_t*)0x7fff001fecf3 = t420;
    *(uint8_t*)0x7fff001fecf2 = t421;
    *(uint8_t*)0x7fff001fecf1 = t422;
    *(uint64_t*)0x7fff001fecf0 = v4548;

    // 0x180c28b59: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t423;
    *(uint8_t*)0x7fff001fede6 = t424;
    *(uint8_t*)0x7fff001fede5 = t425;
    *(uint8_t*)0x7fff001fede4 = t426;
    *(uint8_t*)0x7fff001fede3 = t427;
    *(uint8_t*)0x7fff001fede2 = t428;
    *(uint8_t*)0x7fff001fede1 = t429;
    *(uint64_t*)0x7fff001fede0 = v4561;

    // 0x180c28b65: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t430;
    *(uint8_t*)0x7fff001fecb6 = t431;
    *(uint8_t*)0x7fff001fecb5 = t432;
    *(uint8_t*)0x7fff001fecb4 = t433;
    *(uint8_t*)0x7fff001fecb3 = t434;
    *(uint8_t*)0x7fff001fecb2 = t435;
    *(uint8_t*)0x7fff001fecb1 = t436;
    *(uint64_t*)0x7fff001fecb0 = v4574;

    // 0x180c28b7c: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t437;
    *(uint8_t*)0x7fff001fed16 = t438;
    *(uint8_t*)0x7fff001fed15 = t439;
    *(uint8_t*)0x7fff001fed14 = t440;
    *(uint8_t*)0x7fff001fed13 = t441;
    *(uint8_t*)0x7fff001fed12 = t442;
    *(uint8_t*)0x7fff001fed11 = t443;
    *(uint64_t*)0x7fff001fed10 = v4589;

    // 0x180c28b93: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v4604;

    // 0x180c28ba2: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4617;

    // 0x180c28bb1: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4630;

    // 0x180c28bc0: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t444;
    *(uint8_t*)0x7fff001fedce = t445;
    *(uint8_t*)0x7fff001fedcd = t446;
    *(uint8_t*)0x7fff001fedcc = t447;
    *(uint8_t*)0x7fff001fedcb = t448;
    *(uint8_t*)0x7fff001fedca = t449;
    *(uint8_t*)0x7fff001fedc9 = t450;
    *(uint64_t*)0x7fff001fedc8 = v4643;

    // 0x180c28bcc: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x3;
    *(uint8_t*)0x7fff001fecaa = 0xfe;
    *(uint8_t*)0x7fff001feca9 = 0x36;
    *(uint64_t*)0x7fff001feca8 = v4656;

    // 0x180c28be0: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4671;

    // 0x180c28bfd: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4690;

    // 0x180c28c17: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4688;

    // 0x180c28c28: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x40;

    // 0x180c28c42: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c28c99: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180c28cfb: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x444e1b1f669e05a3;

    // 0x180c28d02: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5010;

    // 0x180c28d31: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001fec47 = t423;
    *(uint8_t*)0x7fff001fec46 = t424;
    *(uint8_t*)0x7fff001fec45 = t425;
    *(uint8_t*)0x7fff001fec44 = t426;
    *(uint8_t*)0x7fff001fec43 = t427;
    *(uint8_t*)0x7fff001fec42 = t428;
    *(uint8_t*)0x7fff001fec41 = t429;
    *(uint64_t*)0x7fff001fec40 = v4561;

    // 0x180c28d5d: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001fec47 = t451;
    *(uint8_t*)0x7fff001fec46 = t452;
    *(uint8_t*)0x7fff001fec45 = t453;
    *(uint8_t*)0x7fff001fec44 = t454;
    *(uint8_t*)0x7fff001fec43 = t455;
    *(uint8_t*)0x7fff001fec42 = t456;
    *(uint8_t*)0x7fff001fec41 = t457;
    *(uint64_t*)0x7fff001fec40 = v5106;

    // 0x180c28d82: mov qword ptr [rdi + r10], rdx
    *(uint8_t*)0x7fff001fec47 = t458;
    *(uint8_t*)0x7fff001fec46 = t459;
    *(uint8_t*)0x7fff001fec45 = t460;
    *(uint8_t*)0x7fff001fec44 = t461;
    *(uint8_t*)0x7fff001fec43 = t462;
    *(uint8_t*)0x7fff001fec42 = t463;
    *(uint8_t*)0x7fff001fec41 = t464;
    *(uint64_t*)0x7fff001fec40 = v4602;

    // 0x180c28da7: mov qword ptr [rsi + r10], rcx
    *(uint64_t*)0x7fff001fec40 = v4587;

    // 0x180c28dcc: mov qword ptr [rdx + r10], r14
    *(uint8_t*)0x7fff001fec47 = t437;
    *(uint8_t*)0x7fff001fec46 = t438;
    *(uint8_t*)0x7fff001fec45 = t439;
    *(uint8_t*)0x7fff001fec44 = t440;
    *(uint8_t*)0x7fff001fec43 = t441;
    *(uint8_t*)0x7fff001fec42 = t442;
    *(uint8_t*)0x7fff001fec41 = t443;
    *(uint64_t*)0x7fff001fec40 = v4589;

    // 0x180c28df1: mov qword ptr [rdx + r10], rax
    *(uint8_t*)0x7fff001fec47 = t465;
    *(uint8_t*)0x7fff001fec46 = t466;
    *(uint8_t*)0x7fff001fec45 = t467;
    *(uint8_t*)0x7fff001fec44 = t468;
    *(uint8_t*)0x7fff001fec43 = t469;
    *(uint8_t*)0x7fff001fec42 = t470;
    *(uint8_t*)0x7fff001fec41 = t471;
    *(uint64_t*)0x7fff001fec40 = v4507;

    // 0x180c28e12: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xbb;
    *(uint8_t*)0x7fff001fed5e = 0x14;
    *(uint8_t*)0x7fff001fed5d = 0x85;
    *(uint8_t*)0x7fff001fed5c = 0x72;
    *(uint8_t*)0x7fff001fed5b = 0x8;
    *(uint8_t*)0x7fff001fed5a = 0xad;
    *(uint8_t*)0x7fff001fed59 = 0x35;
    *(uint64_t*)0x7fff001fed58 = v5306;

    // 0x180c28e36: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5344;

    // 0x180c28e57: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc3;
    *(uint8_t*)0x7fff001fed3e = 0xc;
    *(uint8_t*)0x7fff001fed3d = 0x7d;
    *(uint8_t*)0x7fff001fed3c = 0xb1;
    *(uint8_t*)0x7fff001fed3b = 0xf7;
    *(uint8_t*)0x7fff001fed3a = 0xa8;
    *(uint8_t*)0x7fff001fed39 = 0xcc;
    *(uint64_t*)0x7fff001fed38 = v5382;

    // 0x180c28e7b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0xc;
    *(uint8_t*)0x7fff001fed45 = 0x85;
    *(uint8_t*)0x7fff001fed44 = 0xb1;
    *(uint8_t*)0x7fff001fed43 = 0xfb;
    *(uint8_t*)0x7fff001fed42 = 0xa9;
    *(uint8_t*)0x7fff001fed41 = 0x2e;
    *(uint64_t*)0x7fff001fed40 = v5420;

    // 0x180c28e9f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc4;
    *(uint8_t*)0x7fff001fed4e = 0xec;
    *(uint8_t*)0x7fff001fed4d = 0x75;
    *(uint8_t*)0x7fff001fed4c = 0xad;
    *(uint8_t*)0x7fff001fed4b = 0xfa;
    *(uint8_t*)0x7fff001fed4a = 0xb5;
    *(uint8_t*)0x7fff001fed49 = 0x16;
    *(uint64_t*)0x7fff001fed48 = v5458;

    // 0x180c28ec3: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5496;

    // 0x180c28ee4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5534;

    // 0x180c28f05: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5572;

    // 0x180c28f19: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x3b;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0xb0;
    *(uint8_t*)0x7fff001fed54 = 0x9d;
    *(uint8_t*)0x7fff001fed53 = 0x1d;
    *(uint8_t*)0x7fff001fed52 = 0x43;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v2815;

    // 0x180c28f54: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5666;

    // 0x180c28f9e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5748;

    // 0x180c28fe8: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5849;

    // 0x180c28ffc: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5789;

    // 0x180c29089: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v6007;

    // 0x180c29095: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6024;

    // 0x180c290a1: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6041;

    // 0x180c290ad: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6058;

    // 0x180c290b9: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6075;

    // 0x180c290c4: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x4d;
    *(uint8_t*)0x7fff001fedee = 0xd8;
    *(uint8_t*)0x7fff001feded = 0x71;
    *(uint8_t*)0x7fff001fedec = 0xc0;
    *(uint8_t*)0x7fff001fedeb = 0x5c;
    *(uint8_t*)0x7fff001fedea = 0x8;
    *(uint8_t*)0x7fff001fede9 = 0xcf;
    *(uint64_t*)0x7fff001fede8 = v6092;

    // 0x180c29103: mov qword ptr [r13 + r11], rcx
    *(uint8_t*)0x7fff001fec47 = t472;
    *(uint8_t*)0x7fff001fec46 = t473;
    *(uint8_t*)0x7fff001fec45 = t474;
    *(uint8_t*)0x7fff001fec44 = t475;
    *(uint8_t*)0x7fff001fec43 = t476;
    *(uint8_t*)0x7fff001fec42 = t477;
    *(uint8_t*)0x7fff001fec41 = t478;
    *(uint64_t*)0x7fff001fec40 = v6160;

    // 0x180c29129: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa5c4a90f46b7e812;

    // 0x180c29137: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6225;

    // 0x180c29150: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6253;

    // 0x180c29177: mov qword ptr [rdi + r11], r14
    *(uint8_t*)0x7fff001fec47 = t479;
    *(uint8_t*)0x7fff001fec46 = t480;
    *(uint8_t*)0x7fff001fec45 = t481;
    *(uint8_t*)0x7fff001fec44 = t482;
    *(uint8_t*)0x7fff001fec43 = t483;
    *(uint8_t*)0x7fff001fec42 = t484;
    *(uint8_t*)0x7fff001fec41 = t485;
    *(uint64_t*)0x7fff001fec40 = v6294;

    // 0x180c291d6: movups xmmword ptr [rcx + r11], xmm0
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint128_t*)0x7fff001fec40 = 0x0;

    // 0x180c291e8: mov ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x180c291f9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6529;

    // 0x180c29228: mov ecx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t354;

    // 0x180c2926d: mov ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x180c29280: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t488;
    *(uint8_t*)0x7fff001fee16 = t489;
    *(uint8_t*)0x7fff001fee15 = t490;
    *(uint8_t*)0x7fff001fee14 = t491;
    *(uint8_t*)0x7fff001fee13 = t492;
    *(uint8_t*)0x7fff001fee12 = t493;
    *(uint8_t*)0x7fff001fee11 = t494;
    *(uint64_t*)0x7fff001fee10 = v6700;

    // 0x180c292af: mov ecx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t384;

    // 0x180c292c3: mov r11d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x180c292fc: mov ecx, edx
    *(bytes<0>*)<sym> = t496;

    // 0x180c29313: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6663;

    // 0x180c29372: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x48;
    *(uint8_t*)0x7fff001fee0e = 0x59;
    *(uint8_t*)0x7fff001fee0d = 0xee;
    *(uint8_t*)0x7fff001fee0c = 0xa0;
    *(uint8_t*)0x7fff001fee0b = 0x4f;
    *(uint8_t*)0x7fff001fee0a = 0x52;
    *(uint8_t*)0x7fff001fee09 = 0x73;
    *(uint64_t*)0x7fff001fee08 = v6984;

    // 0x180c29392: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7013;

    // 0x180c293a0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7037;

    // 0x180c293f1: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7117;

    // 0x180c293fb: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6932;

    // 0x180c29421: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v7197;

    // 0x180c29440: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7236;

    // 0x180c29444: movzx eax, cl
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x180c29475: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0xe;
    *(uint8_t*)0x7fff001fedc5 = 0x5f;
    *(uint8_t*)0x7fff001fedc4 = 0x81;
    *(uint8_t*)0x7fff001fedc3 = 0x1d;
    *(uint8_t*)0x7fff001fedc2 = 0x45;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v7285;

    // 0x180c2948e: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x7f;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v7322;

    // 0x180c294b4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t499;
    *(uint8_t*)0x7fff001feda6 = t500;
    *(uint8_t*)0x7fff001feda5 = t501;
    *(uint8_t*)0x7fff001feda4 = t502;
    *(uint8_t*)0x7fff001feda3 = t503;
    *(uint8_t*)0x7fff001feda2 = t504;
    *(uint8_t*)0x7fff001feda1 = t505;
    *(uint64_t*)0x7fff001feda0 = v7375;

    // 0x180c294d9: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6982;

    // 0x180c294f0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t506;
    *(uint8_t*)0x7fff001fede6 = t507;
    *(uint8_t*)0x7fff001fede5 = t508;
    *(uint8_t*)0x7fff001fede4 = t509;
    *(uint8_t*)0x7fff001fede3 = t510;
    *(uint8_t*)0x7fff001fede2 = t511;
    *(uint8_t*)0x7fff001fede1 = t512;
    *(uint64_t*)0x7fff001fede0 = v7460;

    // 0x180c295d1: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x48;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0xee;
    *(uint8_t*)0x7fff001fee44 = 0xa0;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0x73;
    *(uint64_t*)0x7fff001fee40 = v7674;

    // 0x180c295d9: mov qword ptr [r12 + 0x20], r14
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7689;

    // 0x180c295e2: mov qword ptr [r12 + 0x18], r14
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7702;

    // 0x180c295e7: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v7509;

    // 0x180c295f0: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf0;
    *(uint64_t*)0x7fff001feeb8 = v7726;

    // 0x180c295fc: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t513;
    *(uint8_t*)0x7fff001feec6 = t514;
    *(uint8_t*)0x7fff001feec5 = t515;
    *(uint8_t*)0x7fff001feec4 = t516;
    *(uint8_t*)0x7fff001feec3 = t517;
    *(uint8_t*)0x7fff001feec2 = t518;
    *(uint8_t*)0x7fff001feec1 = t519;
    *(uint64_t*)0x7fff001feec0 = v7739;

    // 0x180c29608: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t520;
    *(uint8_t*)0x7fff001feee6 = t521;
    *(uint8_t*)0x7fff001feee5 = t522;
    *(uint8_t*)0x7fff001feee4 = t523;
    *(uint8_t*)0x7fff001feee3 = t524;
    *(uint8_t*)0x7fff001feee2 = t525;
    *(uint8_t*)0x7fff001feee1 = t526;
    *(uint64_t*)0x7fff001feee0 = v7752;

    // 0x180c29610: mov qword ptr [r12 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t527;
    *(uint8_t*)0x7fff001feefe = t528;
    *(uint8_t*)0x7fff001feefd = t529;
    *(uint8_t*)0x7fff001feefc = t530;
    *(uint8_t*)0x7fff001feefb = t531;
    *(uint8_t*)0x7fff001feefa = t532;
    *(uint8_t*)0x7fff001feef9 = t533;
    *(uint64_t*)0x7fff001feef8 = v7517;

    // 0x180c29618: mov qword ptr [r12 + 0xc0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7579;

    // 0x180c29620: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t534;
    *(uint8_t*)0x7fff001fef0e = t535;
    *(uint8_t*)0x7fff001fef0d = t536;
    *(uint8_t*)0x7fff001fef0c = t537;
    *(uint8_t*)0x7fff001fef0b = t538;
    *(uint8_t*)0x7fff001fef0a = t539;
    *(uint8_t*)0x7fff001fef09 = t540;
    *(uint64_t*)0x7fff001fef08 = v7601;

    // 0x180c29628: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v7350;

    // 0x180c29635: movzx eax, dl
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x180c29638: and eax, esi
    *(bytes<0>*)<sym> = t550;

    // 0x180c29650: mov qword ptr [r12 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t551;
    *(uint8_t*)0x7fff001fef8e = t552;
    *(uint8_t*)0x7fff001fef8d = t553;
    *(uint8_t*)0x7fff001fef8c = t554;
    *(uint8_t*)0x7fff001fef8b = t555;
    *(uint8_t*)0x7fff001fef8a = t556;
    *(uint8_t*)0x7fff001fef89 = t557;
    *(uint64_t*)0x7fff001fef88 = v7861;

    // 0x180c29658: mov qword ptr [r12 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t558;
    *(uint8_t*)0x7fff001fef86 = t559;
    *(uint8_t*)0x7fff001fef85 = t560;
    *(uint8_t*)0x7fff001fef84 = t561;
    *(uint8_t*)0x7fff001fef83 = t562;
    *(uint8_t*)0x7fff001fef82 = t563;
    *(uint8_t*)0x7fff001fef81 = t564;
    *(uint64_t*)0x7fff001fef80 = v7853;

    // 0x180c29702: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v8048;

    // 0x180c2977f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8187;

    // 0x180c29789: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8206;

    // 0x180c29791: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v8206;

    // 0x180c29799: mov qword ptr [r12 + 0x1a8], r15
    *(uint64_t*)0x7fff001fefe8 = v7620;

    // 0x180c297d1: mov qword ptr [r12 + 0x1b8], rcx
    *(uint64_t*)0x7fff001feff8 = v8280;

    // 0x1803f5000: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1803f5005;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t565;

    // 0x1803f500d: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1803f5012;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t566;
    *(uint8_t*)0x7fff001feff6 = t567;
    *(uint8_t*)0x7fff001feff5 = t568;
    *(uint8_t*)0x7fff001feff4 = t569;
    *(uint8_t*)0x7fff001feff3 = t570;
    *(uint8_t*)0x7fff001feff2 = t571;
    *(uint8_t*)0x7fff001feff1 = t572;
    *(uint64_t*)0x7fff001feff0 = v8479;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t573;
    *(uint8_t*)0x7fff001fefee = t574;
    *(uint8_t*)0x7fff001fefed = t575;
    *(uint8_t*)0x7fff001fefec = t576;
    *(uint8_t*)0x7fff001fefeb = t577;
    *(uint8_t*)0x7fff001fefea = t578;
    *(uint8_t*)0x7fff001fefe9 = t579;
    *(uint64_t*)0x7fff001fefe8 = v8483;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t580;
    *(uint8_t*)0x7fff001fefe6 = t581;
    *(uint8_t*)0x7fff001fefe5 = t582;
    *(uint8_t*)0x7fff001fefe4 = t583;
    *(uint8_t*)0x7fff001fefe3 = t584;
    *(uint8_t*)0x7fff001fefe2 = t585;
    *(uint8_t*)0x7fff001fefe1 = t586;
    *(uint64_t*)0x7fff001fefe0 = v8499;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t587;
    *(uint8_t*)0x7fff001fefde = t588;
    *(uint8_t*)0x7fff001fefdd = t589;
    *(uint8_t*)0x7fff001fefdc = t590;
    *(uint8_t*)0x7fff001fefdb = t591;
    *(uint8_t*)0x7fff001fefda = t592;
    *(uint8_t*)0x7fff001fefd9 = t593;
    *(uint64_t*)0x7fff001fefd8 = v8457;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t594;
    *(uint8_t*)0x7fff001fefd6 = t595;
    *(uint8_t*)0x7fff001fefd5 = t596;
    *(uint8_t*)0x7fff001fefd4 = t597;
    *(uint8_t*)0x7fff001fefd3 = t598;
    *(uint8_t*)0x7fff001fefd2 = t599;
    *(uint8_t*)0x7fff001fefd1 = t600;
    *(uint64_t*)0x7fff001fefd0 = v8514;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t601;
    *(uint8_t*)0x7fff001fefce = t602;
    *(uint8_t*)0x7fff001fefcd = t603;
    *(uint8_t*)0x7fff001fefcc = t604;
    *(uint8_t*)0x7fff001fefcb = t605;
    *(uint8_t*)0x7fff001fefca = t606;
    *(uint8_t*)0x7fff001fefc9 = t607;
    *(uint64_t*)0x7fff001fefc8 = v8491;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a6bef: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
