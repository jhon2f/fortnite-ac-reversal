# Devirtualized pseudocode — chain driver_140400420

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140400420` |
| seed | `0x5ea8d000120d0003` |
| insns_emulated | `995` |
| expected_insns | `3192` |
| halt_reason | `cpu_fault=3 (disasm='wrmsr' va=0x14043e940)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14043e940` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 1165 |
| stmts after lifting | 2045 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 444 |
| CSE duplicate RHS avoided | 38 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x122
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x14043e940
```

## CSE common sub-expressions

```
    t1 = (v2983 ^ v2981)
    t2 = (v2985 * v2981)
    t3 = (v2996 >> 0x3c)
    t4 = (v3005 >> 0x20)
    t5 = (v3007 >> (zext<64>(extract<7:0>(v2998)) & 0x3f))
    t6 = (v3014 ^ v2992)
    t7 = (v3030 ^ v3028)
    t8 = (v3032 * v3028)
    t9 = (v3043 >> 0x3c)
   t10 = (v3052 >> 0x20)
   t11 = (v3054 >> (zext<64>(extract<7:0>(v3045)) & 0x3f))
   t12 = (v3021 * v2981)
   t13 = (v3061 ^ v3039)
   t14 = (v3072 * v3028)
   t15 = (v3085 ^ v3083)
   t16 = (v3087 * v3083)
   t17 = (v3098 >> 0x3c)
   t18 = (v3107 >> 0x20)
   t19 = (v3109 >> (zext<64>(extract<7:0>(v3100)) & 0x3f))
   t20 = (v3116 ^ v3094)
   t21 = (v3123 * v3083)
   t22 = (v3079 ^ v3068)
   t23 = (v3208 + v3190)
   t24 = (v3130 ^ v3068)
   t25 = (v3225 ^ v3218)
   t26 = concat(0x0, ((v3239 == 1) ? 0x1 : 0x0))
   t27 = (v3256 ^ v3254)
   t28 = (v3258 * v3254)
   t29 = (v3269 >> 0x3c)
   t30 = (v3278 >> 0x20)
   t31 = (v3280 >> (zext<64>(extract<7:0>(v3271)) & 0x3f))
   t32 = (v3287 ^ v3265)
   t33 = (v3294 * v3254)
   t34 = (v3301 ^ v3068)
   t35 = (v3312 ^ v3305)
   t36 = concat(0x0, ((v3326 == 1) ? 0x1 : 0x0))
   t37 = (v2844 ^ v3341)
   t38 = (v3343 * v3341)
   t39 = (v3354 >> 0x3c)
   t40 = (v3363 >> 0x20)
   t41 = (v3365 >> (zext<64>(extract<7:0>(v3356)) & 0x3f))
   t42 = zext<?>(v3379)
   t43 = (v3372 ^ v3350)
   t44 = (v3387 * v3341)
   t45 = (v3394 ^ v3068)
   t46 = (v3405 ^ v3398)
   t47 = concat(0x0, ((v3412 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v3429)
   t49 = zext<?>(v3464)
   t50 = (v3469 ^ v3467)
   t51 = (v3473 * v3467)
   t52 = (v3484 >> 0x3c)
   t53 = (v3493 >> 0x20)
   t54 = (v3495 >> (zext<64>(extract<7:0>(v3486)) & 0x3f))
   t55 = (v3502 ^ v3480)
   t56 = (v3518 ^ v3516)
   t57 = (v3520 * v3516)
   t58 = (v3531 >> 0x3c)
   t59 = (v3540 >> 0x20)
   t60 = (v3542 >> (zext<64>(extract<7:0>(v3533)) & 0x3f))
   t61 = (v3509 * v3467)
   t62 = (v3549 ^ v3527)
   t63 = (v3560 * v3516)
   t64 = (v3567 ^ v3556)
   t65 = (v3580 ^ v3578)
   t66 = (v3582 * v3578)
   t67 = (v3593 >> 0x3c)
   t68 = (v3602 >> 0x20)
   t69 = (v3604 >> (zext<64>(extract<7:0>(v3595)) & 0x3f))
   t70 = (v3618 ^ v3571)
   t71 = (v3611 ^ v3589)
   t72 = (v3627 * v3578)
   t73 = (v3634 ^ v3556)
   t74 = (v3645 ^ v3638)
   t75 = (v3658 ^ v3656)
   t76 = (v3660 * v3656)
   t77 = (v3671 >> 0x3c)
   t78 = (v3680 >> 0x20)
   t79 = (v3682 >> (zext<64>(extract<7:0>(v3673)) & 0x3f))
   t80 = (v3689 ^ v3667)
   t81 = (v3696 * v3656)
   t82 = (v3210 * v3437)
   t83 = (v3703 ^ v3556)
   t84 = (v3718 ^ v3711)
   t85 = concat(0x0, ((v3725 == 1) ? 0x1 : 0x0))
   t86 = (v3654 | v3620)
   t87 = concat(0x0, ((v3754 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v3769)
   t89 = (v3792 ^ v3790)
   t90 = (v3794 * v3790)
   t91 = (v3805 >> 0x3c)
   t92 = (v3814 >> 0x20)
   t93 = (v3816 >> (zext<64>(extract<7:0>(v3807)) & 0x3f))
   t94 = (v3823 ^ v3801)
   t95 = (v3830 * v3790)
   t96 = (v3837 ^ v3556)
   t97 = (v3859 - v3707)
   t98 = (v3869 + v3861)
   t99 = (v3871 * v3777)
  t100 = (v3943 ^ v3941)
  t101 = (v3945 * v3941)
  t102 = (v3956 >> 0x3c)
  t103 = (v3965 >> 0x20)
  t104 = (v3967 >> (zext<64>(extract<7:0>(v3958)) & 0x3f))
  t105 = (v3879 + v3707)
  t106 = (v3974 ^ v3952)
  t107 = (v3989 * v3941)
  t108 = (v4002 ^ v4000)
  t109 = (v4004 * v4000)
  t110 = (v4015 >> 0x3c)
  t111 = (v4024 >> 0x20)
  t112 = (v4026 >> (zext<64>(extract<7:0>(v4017)) & 0x3f))
  t113 = (v4033 ^ v4011)
  t114 = (v4040 * v4000)
  t115 = (v4075 - v3981)
  t116 = (v4047 ^ v3996)
  t117 = (v4096 ^ v4089)
  t118 = concat(0x0, ((v4110 == 1) ? 0x1 : 0x0))
  t119 = (v4127 ^ v4125)
  t120 = (v4129 * v4125)
  t121 = (v4140 >> 0x3c)
  t122 = (v4149 >> 0x20)
  t123 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
  t124 = (v4158 ^ v4136)
  t125 = (v4165 * v4125)
  t126 = (v4172 ^ v3996)
  t127 = (v4199 ^ v4192)
  t128 = concat(0x0, ((v4213 == 1) ? 0x1 : 0x0))
  t129 = (v4230 ^ v4228)
  t130 = (v4243 * v4228)
  t131 = (v4254 >> 0x3c)
  t132 = (v4263 >> 0x20)
  t133 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
  t134 = (v4272 ^ v4250)
  t135 = (v4279 * v4228)
  t136 = (v4286 ^ v3996)
  t137 = (v4297 ^ v4290)
  t138 = concat(0x0, ((v4304 == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v4321)
  t140 = (v4333 ^ v4331)
  t141 = (v4335 * v4331)
  t142 = (v4346 >> 0x3c)
  t143 = (v4355 >> 0x20)
  t144 = (v4357 >> (zext<64>(extract<7:0>(v4348)) & 0x3f))
  t145 = (v4364 ^ v4342)
  t146 = (v4391 * v4331)
  t147 = (v4398 ^ v3996)
  t148 = (v4420 - v3981)
  t149 = (v4442 ^ v4440)
  t150 = (v4444 * v4440)
  t151 = (v4455 >> 0x3c)
  t152 = (v4464 >> 0x20)
  t153 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
  t154 = (v4480 + v4430)
  t155 = (v4473 ^ v4451)
  t156 = (v4492 * v4440)
  t157 = (v4505 ^ v4503)
  t158 = (v4507 * v4503)
  t159 = (v4518 >> 0x3c)
  t160 = (v4527 >> 0x20)
  t161 = (v4529 >> (zext<64>(extract<7:0>(v4520)) & 0x3f))
  t162 = (v4536 ^ v4514)
  t163 = (v4543 * v4503)
  t164 = (v4499 ^ v4550)
  t165 = (v4563 ^ v4561)
  t166 = (v4565 * v4561)
  t167 = (v4576 >> 0x3c)
  t168 = (v4585 >> 0x20)
  t169 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
  t170 = (v4601 ^ v4554)
  t171 = (v4594 ^ v4572)
  t172 = (v4623 * v4561)
  t173 = (v4630 ^ v4550)
  t174 = (v4643 ^ v4641)
  t175 = (v4645 * v4641)
  t176 = (v4656 >> 0x3c)
  t177 = (v4665 >> 0x20)
  t178 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
  t179 = (v4681 ^ v4634)
  t180 = (v4674 ^ v4652)
  t181 = (v4701 * v4641)
  t182 = (v4708 ^ v4550)
  t183 = (v4719 ^ v4712)
  t184 = (v4683 | v4610)
  t185 = (v4743 | v4721)
  t186 = concat(0x0, ((v4762 == 1) ? 0x1 : 0x0))
  t187 = (v4438 ^ v4766)
  t188 = (v4768 * v4766)
  t189 = (v4779 >> 0x3c)
  t190 = (v4788 >> 0x20)
  t191 = (v4790 >> (zext<64>(extract<7:0>(v4781)) & 0x3f))
  t192 = (v4797 ^ v4775)
  t193 = (v4804 * v4766)
  t194 = (v4811 ^ v4550)
  t195 = (v4833 - v3981)
  t196 = (v4881 + v4873)
  t197 = (v4942 - v4934)
  t198 = zext<?>(v5319)
  t199 = zext<?>(v5322)
  t200 = zext<?>(v5336)
  t201 = (v5500 - v3981)
  t202 = (v5542 + v5534)
  t203 = (v3981 + v5289)
  t204 = (v5584 + v5576)
  t205 = (v5302 - v5972)
  t206 = (v6023 + v5972)
  t207 = (v6110 | v3321)
  t208 = -(v5320)
  t209 = (v6112 | v3234)
  t210 = concat(0x0, ((v6139 == 0) ? 0x1 : 0x0))
  t211 = (v6150 | v3720)
  t212 = concat(0x0, ((v6157 == 0) ? 0x1 : 0x0))
  t213 = zext<?>(v6161)
  t214 = (v6176 * v6119)
  t215 = (v6182 - v5320)
  t216 = (v6184 - v6178)
  t217 = (v6119 - v6178)
  t218 = (v6178 + v5320)
  t219 = (v6248 * v6250)
  t220 = (v6268 | v4603)
  t221 = (v6270 | v4683)
  t222 = concat(0x0, ((v6308 == 0) ? 0x1 : 0x0))
  t223 = (v6312 | v4105)
  t224 = zext<?>(v6323)
  t225 = (v6314 | v4208)
  t226 = concat(0x0, ((v6336 == 0) ? 0x1 : 0x0))
  t227 = concat(0x0, (0x1 | ((v6336 == 0) ? 0x1 : 0x0)))
  t228 = zext<?>(v6425)
  t229 = zext<?>(v6428)
  t230 = zext<?>(v6436)
  t231 = (v6444 * (v5350 - v6277))
  t232 = (v6451 + v6277)
  t233 = zext<?>(v6541)
  t234 = zext<?>(v6554)
  t235 = zext<?>(v6562)
  t236 = zext<?>(v6576)
  t237 = zext<?>(v6587)
  t238 = zext<?>(v6646)
  t239 = zext<?>(v6661)
  t240 = zext<?>(v6686)
  t241 = (v6703 ^ v6699)
  t242 = (v6705 * v6699)
  t243 = (v6716 >> 0x3c)
  t244 = (v6725 >> 0x20)
  t245 = (v6727 >> (zext<64>(extract<7:0>(v6718)) & 0x3f))
  t246 = zext<?>(v6756)
  t247 = zext<?>(v6764)
  t248 = (v6771 ^ v6769)
  t249 = (v6773 * v6769)
  t250 = (v6784 >> 0x3c)
  t251 = (v6793 >> 0x20)
  t252 = (v6795 >> (zext<64>(extract<7:0>(v6786)) & 0x3f))
  t253 = zext<?>(v6809)
  t254 = zext<?>(v6817)
  t255 = zext<?>(v6822)
  t256 = zext<?>(v6837)
  t257 = zext<?>(v6845)
  t258 = zext<?>(v6854)
  t259 = zext<?>(v6863)
  t260 = (v6870 ^ v6868)
  t261 = (v6872 * v6868)
  t262 = (v6883 >> 0x3c)
  t263 = (v6892 >> 0x20)
  t264 = (v6894 >> (zext<64>(extract<7:0>(v6885)) & 0x3f))
  t265 = zext<?>(v6908)
  t266 = (v6701 ^ v6917)
  t267 = (v6919 * v6917)
  t268 = (v6930 >> 0x3c)
  t269 = (v6939 >> 0x20)
  t270 = (v6941 >> (zext<64>(extract<7:0>(v6932)) & 0x3f))
  t271 = zext<?>(v6955)
  t272 = zext<?>(v6963)
  t273 = zext<?>(v6968)
  t274 = zext<?>(v6976)
  t275 = zext<?>(v6981)
  t276 = zext<?>(v6996)
  t277 = zext<?>(v7019)
  t278 = zext<?>(v7027)
  t279 = zext<?>(v7036)
  t280 = zext<?>(v7059)
  t281 = zext<?>(v7112)
  t282 = zext<?>(v7125)
  t283 = zext<?>(v7136)
  t284 = (v7168 + v3190)
  t285 = (v7186 + v3841)
  t286 = zext<?>(v7202)
  t287 = zext<?>(v7205)
  t288 = zext<?>(v7216)
  t289 = zext<?>(v7221)
  t290 = zext<?>(v7237)
  t291 = (v7260 + v4402)
  t292 = (v7278 + v4815)
  t293 = zext<?>(v7294)
  t294 = zext<?>(v7297)
  t295 = zext<?>(v7314)
  t296 = zext<?>(v7331)
  t297 = zext<?>(v7356)
  t298 = (v7176 >> 0x20)
  t299 = (v7194 >> 0x20)
  t300 = zext<?>(v7398)
  t301 = zext<?>(v7407)
  t302 = zext<?>(v7412)
  t303 = (v7268 >> 0x20)
  t304 = zext<?>(v7428)
  t305 = (v7286 >> 0x20)
  t306 = zext<?>(v7456)
  t307 = zext<?>(v7471)
  t308 = zext<?>(v7488)
  t309 = (v7534 * v7536)
  t310 = (v7560 + v7538)
  t311 = (v7562 * v7214)
  t312 = (v7538 - v7570)
  t313 = (v7582 + v7574)
  t314 = (v7536 * v7596)
  t315 = (v7596 + v7602)
  t316 = (v7630 + v7622)
  t317 = (v7652 + v7644)
  t318 = (v7598 + v2796)
  t319 = (v7666 + v7570)
  t320 = (v7714 + v7706)
  t321 = (v7716 + v5598)
  t322 = concat(v7510, v7511, v7512, v7513, v7378, v7379, v7380, v7381)
  t323 = extract<63:56>(v2048)
  t324 = extract<55:48>(v2048)
  t325 = extract<47:40>(v2048)
  t326 = extract<39:32>(v2048)
  t327 = extract<31:24>(v2048)
  t328 = extract<23:16>(v2048)
  t329 = extract<15:8>(v2048)
  t330 = extract<63:56>(v2050)
  t331 = extract<55:48>(v2050)
  t332 = extract<47:40>(v2050)
  t333 = extract<39:32>(v2050)
  t334 = extract<31:24>(v2050)
  t335 = extract<23:16>(v2050)
  t336 = extract<15:8>(v2050)
  t337 = extract<63:56>(v2054)
  t338 = extract<55:48>(v2054)
  t339 = extract<47:40>(v2054)
  t340 = extract<39:32>(v2054)
  t341 = extract<31:24>(v2054)
  t342 = extract<23:16>(v2054)
  t343 = extract<15:8>(v2054)
  t344 = extract<63:56>(v2058)
  t345 = extract<55:48>(v2058)
  t346 = extract<47:40>(v2058)
  t347 = extract<39:32>(v2058)
  t348 = extract<31:24>(v2058)
  t349 = extract<23:16>(v2058)
  t350 = extract<15:8>(v2058)
  t351 = extract<63:56>(v2056)
  t352 = extract<55:48>(v2056)
  t353 = extract<47:40>(v2056)
  t354 = extract<39:32>(v2056)
  t355 = extract<31:24>(v2056)
  t356 = extract<23:16>(v2056)
  t357 = extract<15:8>(v2056)
  t358 = extract<63:56>(v2051)
  t359 = extract<55:48>(v2051)
  t360 = extract<47:40>(v2051)
  t361 = extract<39:32>(v2051)
  t362 = extract<31:24>(v2051)
  t363 = extract<23:16>(v2051)
  t364 = extract<15:8>(v2051)
  t365 = extract<63:56>(v2053)
  t366 = extract<55:48>(v2053)
  t367 = extract<47:40>(v2053)
  t368 = extract<39:32>(v2053)
  t369 = extract<31:24>(v2053)
  t370 = extract<23:16>(v2053)
  t371 = extract<15:8>(v2053)
  t372 = extract<63:56>(v2055)
  t373 = extract<55:48>(v2055)
  t374 = extract<47:40>(v2055)
  t375 = extract<39:32>(v2055)
  t376 = extract<31:24>(v2055)
  t377 = extract<23:16>(v2055)
  t378 = extract<15:8>(v2055)
  t379 = extract<63:56>(v2057)
  t380 = extract<55:48>(v2057)
  t381 = extract<47:40>(v2057)
  t382 = extract<39:32>(v2057)
  t383 = extract<31:24>(v2057)
  t384 = extract<23:16>(v2057)
  t385 = extract<15:8>(v2057)
  t386 = extract<63:56>(v2403)
  t387 = extract<55:48>(v2403)
  t388 = extract<47:40>(v2403)
  t389 = extract<39:32>(v2403)
  t390 = extract<31:24>(v2403)
  t391 = extract<23:16>(v2403)
  t392 = extract<15:8>(v2403)
  t393 = extract<63:56>(v2059)
  t394 = extract<55:48>(v2059)
  t395 = extract<47:40>(v2059)
  t396 = extract<39:32>(v2059)
  t397 = extract<31:24>(v2059)
  t398 = extract<23:16>(v2059)
  t399 = extract<15:8>(v2059)
  t400 = extract<63:56>(v2049)
  t401 = extract<55:48>(v2049)
  t402 = extract<47:40>(v2049)
  t403 = extract<39:32>(v2049)
  t404 = extract<31:24>(v2049)
  t405 = extract<23:16>(v2049)
  t406 = extract<15:8>(v2049)
  t407 = extract<63:56>(v3190)
  t408 = extract<55:48>(v3190)
  t409 = extract<47:40>(v3190)
  t410 = extract<39:32>(v3190)
  t411 = extract<31:24>(v3190)
  t412 = extract<23:16>(v3190)
  t413 = extract<15:8>(v3190)
  t414 = extract<63:56>(v3234)
  t415 = extract<55:48>(v3234)
  t416 = extract<47:40>(v3234)
  t417 = extract<39:32>(v3234)
  t418 = extract<31:24>(v3234)
  t419 = extract<23:16>(v3234)
  t420 = extract<15:8>(v3234)
  t421 = extract<63:56>(v3321)
  t422 = extract<55:48>(v3321)
  t423 = extract<47:40>(v3321)
  t424 = extract<39:32>(v3321)
  t425 = extract<31:24>(v3321)
  t426 = extract<23:16>(v3321)
  t427 = extract<15:8>(v3321)
  t428 = (extract<31:0>(v3252) & extract<31:0>(v3339))
  t429 = extract<63:56>(v3407)
  t430 = extract<55:48>(v3407)
  t431 = extract<47:40>(v3407)
  t432 = extract<39:32>(v3407)
  t433 = extract<31:24>(v3407)
  t434 = extract<23:16>(v3407)
  t435 = extract<15:8>(v3407)
  t436 = (extract<31:0>(v3427) & v3379)
  t437 = extract<63:56>(v3430)
  t438 = extract<55:48>(v3430)
  t439 = extract<47:40>(v3430)
  t440 = extract<39:32>(v3430)
  t441 = extract<31:24>(v3429)
  t442 = extract<23:16>(v3429)
  t443 = extract<15:8>(v3429)
  t444 = extract<63:56>(v3450)
  t445 = extract<55:48>(v3450)
  t446 = extract<47:40>(v3450)
  t447 = extract<39:32>(v3450)
  t448 = extract<31:24>(v3450)
  t449 = extract<23:16>(v3450)
  t450 = extract<15:8>(v3450)
  t451 = extract<7:0>(v3450)
  t452 = zext<?>(v3463)
  t453 = extract<63:56>(v3720)
  t454 = extract<55:48>(v3720)
  t455 = extract<47:40>(v3720)
  t456 = extract<39:32>(v3720)
  t457 = extract<31:24>(v3720)
  t458 = extract<23:16>(v3720)
  t459 = extract<15:8>(v3720)
  t460 = extract<63:56>(v3749)
  t461 = extract<55:48>(v3749)
  t462 = extract<47:40>(v3749)
  t463 = extract<39:32>(v3749)
  t464 = extract<31:24>(v3749)
  t465 = extract<23:16>(v3749)
  t466 = extract<15:8>(v3749)
  t467 = (extract<31:0>(v3740) & extract<31:0>(v3767))
  t468 = extract<63:56>(v3770)
  t469 = extract<55:48>(v3770)
  t470 = extract<47:40>(v3770)
  t471 = extract<39:32>(v3770)
  t472 = extract<31:24>(v3769)
  t473 = extract<23:16>(v3769)
  t474 = extract<15:8>(v3769)
  t475 = extract<63:56>(v3841)
  t476 = extract<55:48>(v3841)
  t477 = extract<47:40>(v3841)
  t478 = extract<39:32>(v3841)
  t479 = extract<31:24>(v3841)
  t480 = extract<23:16>(v3841)
  t481 = extract<15:8>(v3841)
  t482 = extract<63:56>(v4105)
  t483 = extract<55:48>(v4105)
  t484 = extract<47:40>(v4105)
  t485 = extract<39:32>(v4105)
  t486 = extract<31:24>(v4105)
  t487 = extract<23:16>(v4105)
  t488 = extract<15:8>(v4105)
  t489 = extract<63:56>(v4208)
  t490 = extract<55:48>(v4208)
  t491 = extract<47:40>(v4208)
  t492 = extract<39:32>(v4208)
  t493 = extract<31:24>(v4208)
  t494 = extract<23:16>(v4208)
  t495 = extract<15:8>(v4208)
  t496 = extract<63:56>(v3471)
  t497 = extract<55:48>(v3471)
  t498 = extract<47:40>(v3471)
  t499 = extract<39:32>(v3471)
  t500 = extract<31:24>(v3464)
  t501 = extract<23:16>(v3464)
  t502 = extract<15:8>(v3464)
  t503 = extract<63:56>(v4299)
  t504 = extract<55:48>(v4299)
  t505 = extract<47:40>(v4299)
  t506 = extract<39:32>(v4299)
  t507 = extract<31:24>(v4299)
  t508 = extract<23:16>(v4299)
  t509 = extract<15:8>(v4299)
  t510 = (extract<31:0>(v4319) & extract<31:0>(v4226))
  t511 = extract<63:56>(v4402)
  t512 = extract<55:48>(v4402)
  t513 = extract<47:40>(v4402)
  t514 = extract<39:32>(v4402)
  t515 = extract<31:24>(v4402)
  t516 = extract<23:16>(v4402)
  t517 = extract<15:8>(v4402)
  t518 = extract<63:56>(v4603)
  t519 = extract<55:48>(v4603)
  t520 = extract<47:40>(v4603)
  t521 = extract<39:32>(v4603)
  t522 = extract<31:24>(v4603)
  t523 = extract<23:16>(v4603)
  t524 = extract<15:8>(v4603)
  t525 = extract<63:56>(v4683)
  t526 = extract<55:48>(v4683)
  t527 = extract<47:40>(v4683)
  t528 = extract<39:32>(v4683)
  t529 = extract<31:24>(v4683)
  t530 = extract<23:16>(v4683)
  t531 = extract<15:8>(v4683)
  t532 = extract<63:56>(v4721)
  t533 = extract<55:48>(v4721)
  t534 = extract<47:40>(v4721)
  t535 = extract<39:32>(v4721)
  t536 = extract<31:24>(v4721)
  t537 = extract<23:16>(v4721)
  t538 = extract<15:8>(v4721)
  t539 = extract<63:56>(v4815)
  t540 = extract<55:48>(v4815)
  t541 = extract<47:40>(v4815)
  t542 = extract<39:32>(v4815)
  t543 = extract<31:24>(v4815)
  t544 = extract<23:16>(v4815)
  t545 = extract<15:8>(v4815)
  t546 = extract<63:56>(v5304)
  t547 = extract<55:48>(v5304)
  t548 = extract<47:40>(v5304)
  t549 = extract<39:32>(v5304)
  t550 = extract<31:24>(v5304)
  t551 = extract<23:16>(v5304)
  t552 = extract<15:8>(v5304)
  t553 = extract<31:0>(v2054)
  t554 = extract<31:0>(v2055)
  t555 = extract<63:56>(v5323)
  t556 = extract<55:48>(v5323)
  t557 = extract<47:40>(v5323)
  t558 = extract<39:32>(v5323)
  t559 = extract<31:0>(v2057)
  t560 = extract<63:56>(v5337)
  t561 = extract<55:48>(v5337)
  t562 = extract<47:40>(v5337)
  t563 = extract<39:32>(v5337)
  t564 = extract<63:56>(v5350)
  t565 = extract<55:48>(v5350)
  t566 = extract<47:40>(v5350)
  t567 = extract<39:32>(v5350)
  t568 = extract<31:24>(v5350)
  t569 = extract<23:16>(v5350)
  t570 = extract<15:8>(v5350)
  t571 = extract<63:56>(v5598)
  t572 = extract<55:48>(v5598)
  t573 = extract<47:40>(v5598)
  t574 = extract<39:32>(v5598)
  t575 = extract<31:24>(v5598)
  t576 = extract<23:16>(v5598)
  t577 = extract<15:8>(v5598)
  t578 = (extract<31:0>(v6159) & extract<31:0>(v6141))
  t579 = extract<63:56>((v5350 - v6277))
  t580 = extract<55:48>((v5350 - v6277))
  t581 = extract<47:40>((v5350 - v6277))
  t582 = extract<39:32>((v5350 - v6277))
  t583 = extract<31:24>((v5350 - v6277))
  t584 = extract<23:16>((v5350 - v6277))
  t585 = extract<15:8>((v5350 - v6277))
  t586 = (v5350 - v6277)
  t587 = (extract<31:0>(v6310) | 0x1)
  t588 = extract<63:56>(v6340)
  t589 = extract<55:48>(v6340)
  t590 = extract<47:40>(v6340)
  t591 = extract<39:32>(v6340)
  t592 = extract<31:24>(v6340)
  t593 = extract<23:16>(v6340)
  t594 = extract<15:8>(v6340)
  t595 = extract<63:56>(v6027)
  t596 = extract<55:48>(v6027)
  t597 = extract<47:40>(v6027)
  t598 = extract<39:32>(v6027)
  t599 = extract<31:24>(v6027)
  t600 = extract<23:16>(v6027)
  t601 = extract<15:8>(v6027)
  t602 = extract<63:56>(v6240)
  t603 = extract<55:48>(v6240)
  t604 = extract<47:40>(v6240)
  t605 = extract<39:32>(v6240)
  t606 = extract<31:24>(v6240)
  t607 = extract<23:16>(v6240)
  t608 = extract<15:8>(v6240)
  t609 = extract<63:56>(v6260)
  t610 = extract<55:48>(v6260)
  t611 = extract<47:40>(v6260)
  t612 = extract<39:32>(v6260)
  t613 = extract<31:24>(v6260)
  t614 = extract<23:16>(v6260)
  t615 = extract<15:8>(v6260)
  t616 = (0x1 | ((v6336 == 0) ? 0x1 : 0x0))
  t617 = zext<?>(v6424)
  t618 = (v6425 & v6323)
  t619 = (v6428 & v6161)
  t620 = extract<63:56>(v6455)
  t621 = extract<55:48>(v6455)
  t622 = extract<47:40>(v6455)
  t623 = extract<39:32>(v6455)
  t624 = extract<31:24>(v6455)
  t625 = extract<23:16>(v6455)
  t626 = extract<15:8>(v6455)
  t627 = (v5319 - 0x403f1e76)
  t628 = (v3429 | v3769)
  t629 = (v6541 * v6554)
  t630 = (v6562 + 0x403f1e76)
  t631 = (0xb958fcf3 - v6576)
  t632 = (v5336 - v6576)
  t633 = -(v6576)
  t634 = (v6661 + 0x9d083b0f)
  t635 = extract<31:24>(v6576)
  t636 = extract<23:16>(v6576)
  t637 = extract<15:8>(v6576)
  t638 = (extract<31:0>(v6712) ^ extract<31:0>(v6734))
  t639 = (0xd8cae58d * v6756)
  t640 = (extract<31:0>(v6780) ^ extract<31:0>(v6802))
  t641 = (0xb1124e65 * v6809)
  t642 = (v6817 ^ v6764)
  t643 = (v6822 ^ 0xc63c772)
  t644 = (v6837 - 0x1)
  t645 = (v6845 + 0xf4341674)
  t646 = (v6854 * v6554)
  t647 = (v6863 + 0x1)
  t648 = (extract<31:0>(v6879) ^ extract<31:0>(v6901))
  t649 = (0xe971aea9 * v6955)
  t650 = (extract<31:0>(v6926) ^ extract<31:0>(v6948))
  t651 = (0x18bb9249 * v6968)
  t652 = (v6976 ^ v6963)
  t653 = (0xe665cf58 - v6908)
  t654 = (v6981 ^ 0x31f74c34)
  t655 = (v7019 - v6908)
  t656 = (v7027 + 0x20b05896)
  t657 = (0x16294bac - v6908)
  t658 = extract<31:24>(v6908)
  t659 = extract<23:16>(v6908)
  t660 = extract<15:8>(v6908)
  t661 = extract<7:0>(v6908)
  t662 = (v5322 - 0x40455566)
  t663 = (v7112 + 0x40455566)
  t664 = (0x38700088 - v7125)
  t665 = extract<31:24>(v7125)
  t666 = extract<23:16>(v7125)
  t667 = extract<15:8>(v7125)
  t668 = extract<7:0>(v7125)
  t669 = extract<31:0>(v7194)
  t670 = (v7202 - extract<31:0>(v7176))
  t671 = (v7205 * v3769)
  t672 = (v7216 + extract<31:0>(v7176))
  t673 = (0x1 - v7221)
  t674 = extract<31:0>(v7268)
  t675 = (v7294 - v7221)
  t676 = -(v7221)
  t677 = extract<31:0>((v7323 + v7286))
  t678 = (v7314 + 0x3adafdc5)
  t679 = extract<31:24>(v7221)
  t680 = extract<23:16>(v7221)
  t681 = extract<15:8>(v7221)
  t682 = extract<7:0>(v7221)
  t683 = (extract<31:0>(v7391) - extract<31:0>(v7384))
  t684 = (v7398 * v3769)
  t685 = (v7407 + extract<31:0>(v7384))
  t686 = (extract<31:0>(v7421) - v7412)
  t687 = (extract<31:0>(v7449) - v7412)
  t688 = -(v7412)
  t689 = (v7471 + 0x9f8c78b5)
  t690 = extract<31:24>(v7412)
  t691 = extract<23:16>(v7412)
  t692 = extract<15:8>(v7412)
  t693 = extract<7:0>(v7412)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410e7686: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b55596: mov rbp, rsp
    rbp = v2770;

    // 0x141b555a0: mov r13, r12
    r13 = v2673;

    // 0x141b555a3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141b555ab: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141b555ba: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141b555e7: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141b55616: mov rbx, rdi
    rbx = v2875;

    // 0x141b55636: mov r15, rdi
    r15 = v2904;

    // 0x141b55656: mov r11, rax
    r11 = v2933;

    // 0x141b55687: mov rdi, rdx
    rdi = v2844;

    // 0x141b5568a: xor rdi, rax
    rdi = t1;

    // 0x141b5568d: imul rdi, rax
    rdi = t2;

    // 0x141b55691: mov rcx, rdi
    rcx = v2992;

    // 0x141b55694: shr rcx, 0x3c
    rcx = t3;

    // 0x141b55698: mov rsi, rdi
    rsi = v2992;

    // 0x141b5569b: shr rsi, 0x20
    rsi = t4;

    // 0x141b5569f: shr rsi, cl
    rsi = t5;

    // 0x141b556a2: xor rsi, rdi
    rsi = t6;

    // 0x141b556af: mov r8, rdx
    r8 = v2844;

    // 0x141b556b2: xor r8, rdi
    r8 = t7;

    // 0x141b556b5: imul r8, rdi
    r8 = t8;

    // 0x141b556b9: mov rcx, r8
    rcx = v3039;

    // 0x141b556bc: shr rcx, 0x3c
    rcx = t9;

    // 0x141b556c0: mov r9, r8
    r9 = v3039;

    // 0x141b556c3: shr r9, 0x20
    r9 = t10;

    // 0x141b556c7: shr r9, cl
    r9 = t11;

    // 0x141b556ca: imul rsi, rax
    rsi = t12;

    // 0x141b556ce: xor r9, r8
    r9 = t13;

    // 0x141b556d1: imul r9, rdi
    r9 = t14;

    // 0x141b556df: mov rdi, rdx
    rdi = v2844;

    // 0x141b556e2: xor rdi, rax
    rdi = t15;

    // 0x141b556e5: imul rdi, rax
    rdi = t16;

    // 0x141b556e9: mov rcx, rdi
    rcx = v3094;

    // 0x141b556ec: shr rcx, 0x3c
    rcx = t17;

    // 0x141b556f0: mov r8, rdi
    r8 = v3094;

    // 0x141b556f3: shr r8, 0x20
    r8 = t18;

    // 0x141b556f7: shr r8, cl
    r8 = t19;

    // 0x141b556fa: xor r8, rdi
    r8 = t20;

    // 0x141b556fd: imul r8, rax
    r8 = t21;

    // 0x141b55720: xor r9, rsi
    r9 = t22;

    // 0x141b55734: add rax, r9
    rax = t23;

    // 0x141b55737: xor r8, rsi
    r8 = t24;

    // 0x141b55746: xor rcx, r8
    rcx = t25;

    // 0x141b55750: sete dil
    rdi = t26;

    // 0x141b5575e: mov r9, rdx
    r9 = v2844;

    // 0x141b55761: xor r9, r8
    r9 = t27;

    // 0x141b55764: imul r9, r8
    r9 = t28;

    // 0x141b55768: mov rcx, r9
    rcx = v3265;

    // 0x141b5576b: shr rcx, 0x3c
    rcx = t29;

    // 0x141b5576f: mov r10, r9
    r10 = v3265;

    // 0x141b55772: shr r10, 0x20
    r10 = t30;

    // 0x141b55776: shr r10, cl
    r10 = t31;

    // 0x141b55779: xor r10, r9
    r10 = t32;

    // 0x141b5577c: imul r10, r8
    r10 = t33;

    // 0x141b55780: xor r10, rsi
    r10 = t34;

    // 0x141b5578f: xor rcx, r10
    rcx = t35;

    // 0x141b55799: sete bl
    rbx = t36;

    // 0x141b557a6: xor rdx, r8
    rdx = t37;

    // 0x141b557a9: imul rdx, r8
    rdx = t38;

    // 0x141b557ad: mov rcx, rdx
    rcx = v3350;

    // 0x141b557b0: shr rcx, 0x3c
    rcx = t39;

    // 0x141b557b4: mov r9, rdx
    r9 = v3350;

    // 0x141b557b7: shr r9, 0x20
    r9 = t40;

    // 0x141b557bb: shr r9, cl
    r9 = t41;

    // 0x141b557be: and edi, ebx
    rdi = t42;

    // 0x141b557c0: xor r9, rdx
    r9 = t43;

    // 0x141b557c3: imul r9, r8
    r9 = t44;

    // 0x141b557c7: xor r9, rsi
    r9 = t45;

    // 0x141b557d4: xor rcx, r9
    rcx = t46;

    // 0x141b557e3: sete cl
    rcx = t47;

    // 0x141b557e6: and ecx, edi
    rcx = t48;

    // 0x141b557e8: mov r11, rcx
    r11 = v3430;

    // 0x141b557f2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141b55801: movzx ecx, cl
    rcx = t49;

    // 0x141b5580e: mov rdi, rcx
    rdi = v3465;

    // 0x141b55811: mov rbx, rcx
    rbx = v3465;

    // 0x141b55814: xor rdi, rsi
    rdi = t50;

    // 0x141b55817: imul rdi, rsi
    rdi = t51;

    // 0x141b5581b: mov rcx, rdi
    rcx = v3480;

    // 0x141b5581e: shr rcx, 0x3c
    rcx = t52;

    // 0x141b55822: mov rdx, rdi
    rdx = v3480;

    // 0x141b55825: shr rdx, 0x20
    rdx = t53;

    // 0x141b55829: shr rdx, cl
    rdx = t54;

    // 0x141b5582c: xor rdx, rdi
    rdx = t55;

    // 0x141b55839: mov r9, rbx
    r9 = v3471;

    // 0x141b5583c: xor r9, r8
    r9 = t56;

    // 0x141b5583f: imul r9, r8
    r9 = t57;

    // 0x141b55843: mov rcx, r9
    rcx = v3527;

    // 0x141b55846: shr rcx, 0x3c
    rcx = t58;

    // 0x141b5584a: mov rdi, r9
    rdi = v3527;

    // 0x141b5584d: shr rdi, 0x20
    rdi = t59;

    // 0x141b55851: shr rdi, cl
    rdi = t60;

    // 0x141b55854: imul rdx, rsi
    rdx = t61;

    // 0x141b55858: xor rdi, r9
    rdi = t62;

    // 0x141b5585b: imul rdi, r8
    rdi = t63;

    // 0x141b5585f: xor rdi, rdx
    rdi = t64;

    // 0x141b5586c: mov r9, rbx
    r9 = v3471;

    // 0x141b5586f: xor r9, r8
    r9 = t65;

    // 0x141b55872: imul r9, r8
    r9 = t66;

    // 0x141b55876: mov rcx, r9
    rcx = v3589;

    // 0x141b55879: shr rcx, 0x3c
    rcx = t67;

    // 0x141b5587d: mov r10, r9
    r10 = v3589;

    // 0x141b55880: shr r10, 0x20
    r10 = t68;

    // 0x141b55884: shr r10, cl
    r10 = t69;

    // 0x141b55891: xor rsi, rdi
    rsi = t70;

    // 0x141b55894: xor r10, r9
    r10 = t71;

    // 0x141b55897: imul r10, r8
    r10 = t72;

    // 0x141b5589b: xor r10, rdx
    r10 = t73;

    // 0x141b558a8: xor rcx, r10
    rcx = t74;

    // 0x141b558ab: mov r10, rcx
    r10 = v3647;

    // 0x141b558b8: mov r8, rbx
    r8 = v3471;

    // 0x141b558bb: xor r8, rdi
    r8 = t75;

    // 0x141b558be: imul r8, rdi
    r8 = t76;

    // 0x141b558c2: mov rcx, r8
    rcx = v3667;

    // 0x141b558c5: shr rcx, 0x3c
    rcx = t77;

    // 0x141b558c9: mov r9, r8
    r9 = v3667;

    // 0x141b558cc: shr r9, 0x20
    r9 = t78;

    // 0x141b558d0: shr r9, cl
    r9 = t79;

    // 0x141b558d3: xor r9, r8
    r9 = t80;

    // 0x141b558d6: imul r9, rdi
    r9 = t81;

    // 0x141b558da: imul rax, r11
    rax = t82;

    // 0x141b558de: xor r9, rdx
    r9 = t83;

    // 0x141b558eb: xor rcx, r9
    rcx = t84;

    // 0x141b558fa: sete dil
    rdi = t85;

    // 0x141b55900: or r10, rsi
    r10 = t86;

    // 0x141b5590a: sete cl
    rcx = t87;

    // 0x141b5590d: and edi, ecx
    rdi = t88;

    // 0x141b5590f: mov r8, rdi
    r8 = v3770;

    // 0x141b55923: mov rdi, rbx
    rdi = v3471;

    // 0x141b55926: xor rdi, rsi
    rdi = t89;

    // 0x141b55929: imul rdi, rsi
    rdi = t90;

    // 0x141b5592d: mov rcx, rdi
    rcx = v3801;

    // 0x141b55930: shr rcx, 0x3c
    rcx = t91;

    // 0x141b55934: mov r9, rdi
    r9 = v3801;

    // 0x141b55937: shr r9, 0x20
    r9 = t92;

    // 0x141b5593b: shr r9, cl
    r9 = t93;

    // 0x141b5593e: xor r9, rdi
    r9 = t94;

    // 0x141b55941: imul r9, rsi
    r9 = t95;

    // 0x141b55945: xor r9, rdx
    r9 = t96;

    // 0x141b5594f: mov rcx, r9
    rcx = v3841;

    // 0x141b55952: sub rcx, rax
    rcx = t97;

    // 0x141b5595f: add rdi, rcx
    rdi = t98;

    // 0x141b55962: imul rdi, r8
    rdi = t99;

    // 0x141b5599e: mov r8, rbx
    r8 = v3471;

    // 0x141b559a1: xor r8, rsi
    r8 = t100;

    // 0x141b559a4: imul r8, rsi
    r8 = t101;

    // 0x141b559a8: mov rcx, r8
    rcx = v3952;

    // 0x141b559ab: shr rcx, 0x3c
    rcx = t102;

    // 0x141b559af: mov rdx, r8
    rdx = v3952;

    // 0x141b559b2: shr rdx, 0x20
    rdx = t103;

    // 0x141b559b6: shr rdx, cl
    rdx = t104;

    // 0x141b559b9: add rdi, rax
    rdi = t105;

    // 0x141b559bc: xor rdx, r8
    rdx = t106;

    // 0x141b559bf: imul rdx, rsi
    rdx = t107;

    // 0x141b559cd: mov rsi, rbx
    rsi = v3471;

    // 0x141b559d0: xor rsi, rax
    rsi = t108;

    // 0x141b559d3: imul rsi, rax
    rsi = t109;

    // 0x141b559d7: mov rcx, rsi
    rcx = v4011;

    // 0x141b559da: shr rcx, 0x3c
    rcx = t110;

    // 0x141b559de: mov r8, rsi
    r8 = v4011;

    // 0x141b559e1: shr r8, 0x20
    r8 = t111;

    // 0x141b559e5: shr r8, cl
    r8 = t112;

    // 0x141b559e8: xor r8, rsi
    r8 = t113;

    // 0x141b559eb: imul r8, rax
    r8 = t114;

    // 0x141b55a09: sub r12, rdi
    r12 = t115;

    // 0x141b55a10: xor r8, rdx
    r8 = t116;

    // 0x141b55a1f: xor rcx, r8
    rcx = t117;

    // 0x141b55a29: sete al
    rax = t118;

    // 0x141b55a36: mov r8, rbx
    r8 = v3471;

    // 0x141b55a39: xor r8, rsi
    r8 = t119;

    // 0x141b55a3c: imul r8, rsi
    r8 = t120;

    // 0x141b55a40: mov rcx, r8
    rcx = v4136;

    // 0x141b55a43: shr rcx, 0x3c
    rcx = t121;

    // 0x141b55a47: mov r9, r8
    r9 = v4136;

    // 0x141b55a4a: shr r9, 0x20
    r9 = t122;

    // 0x141b55a4e: shr r9, cl
    r9 = t123;

    // 0x141b55a51: xor r9, r8
    r9 = t124;

    // 0x141b55a54: imul r9, rsi
    r9 = t125;

    // 0x141b55a62: xor r9, rdx
    r9 = t126;

    // 0x141b55a71: xor rcx, r9
    rcx = t127;

    // 0x141b55a7b: sete sil
    rsi = t128;

    // 0x141b55a89: mov r9, rbx
    r9 = v3471;

    // 0x141b55a93: xor r9, r8
    r9 = t129;

    // 0x141b55a96: imul r9, r8
    r9 = t130;

    // 0x141b55a9a: mov rcx, r9
    rcx = v4250;

    // 0x141b55a9d: shr rcx, 0x3c
    rcx = t131;

    // 0x141b55aa1: mov r10, r9
    r10 = v4250;

    // 0x141b55aa4: shr r10, 0x20
    r10 = t132;

    // 0x141b55aa8: shr r10, cl
    r10 = t133;

    // 0x141b55aab: xor r10, r9
    r10 = t134;

    // 0x141b55aae: imul r10, r8
    r10 = t135;

    // 0x141b55ab2: xor r10, rdx
    r10 = t136;

    // 0x141b55abf: xor rcx, r10
    rcx = t137;

    // 0x141b55ace: sete cl
    rcx = t138;

    // 0x141b55ad1: and ecx, esi
    rcx = t139;

    // 0x141b55ad3: mov r9, rcx
    r9 = v4322;

    // 0x141b55ae0: mov r8, rbx
    r8 = v3471;

    // 0x141b55ae3: xor r8, rsi
    r8 = t140;

    // 0x141b55ae6: imul r8, rsi
    r8 = t141;

    // 0x141b55aea: mov rcx, r8
    rcx = v4342;

    // 0x141b55aed: shr rcx, 0x3c
    rcx = t142;

    // 0x141b55af1: mov r10, r8
    r10 = v4342;

    // 0x141b55af4: shr r10, 0x20
    r10 = t143;

    // 0x141b55af8: shr r10, cl
    r10 = t144;

    // 0x141b55afe: mov rbx, r9
    rbx = v4371;

    // 0x141b55b05: xor r10, r8
    r10 = t145;

    // 0x141b55b08: imul r10, rsi
    r10 = t146;

    // 0x141b55b0c: xor r10, rdx
    r10 = t147;

    // 0x141b55b16: mov rdx, r10
    rdx = v4402;

    // 0x141b55b19: sub rdx, rdi
    rdx = t148;

    // 0x141b55b1c: sub rdx, r12
    rdx = v4422;

    // 0x141b55b1f: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141b55b30: mov r9, rax
    r9 = v4438;

    // 0x141b55b33: xor r9, r8
    r9 = t149;

    // 0x141b55b36: imul r9, r8
    r9 = t150;

    // 0x141b55b3a: mov rcx, r9
    rcx = v4451;

    // 0x141b55b3d: shr rcx, 0x3c
    rcx = t151;

    // 0x141b55b41: mov rsi, r9
    rsi = v4451;

    // 0x141b55b44: shr rsi, 0x20
    rsi = t152;

    // 0x141b55b48: shr rsi, cl
    rsi = t153;

    // 0x141b55b55: add rcx, rdx
    rcx = t154;

    // 0x141b55b58: mov r14, rcx
    r14 = v4482;

    // 0x141b55b5b: xor rsi, r9
    rsi = t155;

    // 0x141b55b5e: imul rsi, r8
    rsi = t156;

    // 0x141b55b6c: mov r9, rax
    r9 = v4438;

    // 0x141b55b6f: xor r9, r8
    r9 = t157;

    // 0x141b55b72: imul r9, r8
    r9 = t158;

    // 0x141b55b76: mov rcx, r9
    rcx = v4514;

    // 0x141b55b79: shr rcx, 0x3c
    rcx = t159;

    // 0x141b55b7d: mov rdx, r9
    rdx = v4514;

    // 0x141b55b80: shr rdx, 0x20
    rdx = t160;

    // 0x141b55b84: shr rdx, cl
    rdx = t161;

    // 0x141b55b87: xor rdx, r9
    rdx = t162;

    // 0x141b55b8a: imul rdx, r8
    rdx = t163;

    // 0x141b55b8e: xor rsi, rdx
    rsi = t164;

    // 0x141b55b9b: mov r11, rax
    r11 = v4438;

    // 0x141b55b9e: xor r11, r9
    r11 = t165;

    // 0x141b55ba1: imul r11, r9
    r11 = t166;

    // 0x141b55ba5: mov rcx, r11
    rcx = v4572;

    // 0x141b55ba8: shr rcx, 0x3c
    rcx = t167;

    // 0x141b55bac: mov r8, r11
    r8 = v4572;

    // 0x141b55baf: shr r8, 0x20
    r8 = t168;

    // 0x141b55bb3: shr r8, cl
    r8 = t169;

    // 0x141b55bc0: xor rcx, rsi
    rcx = t170;

    // 0x141b55bc3: mov r10, rcx
    r10 = v4603;

    // 0x141b55bcd: xor r8, r11
    r8 = t171;

    // 0x141b55bd0: imul r8, r9
    r8 = t172;

    // 0x141b55bd4: xor r8, rdx
    r8 = t173;

    // 0x141b55be1: mov r9, rax
    r9 = v4438;

    // 0x141b55be4: xor r9, rsi
    r9 = t174;

    // 0x141b55be7: imul r9, rsi
    r9 = t175;

    // 0x141b55beb: mov rcx, r9
    rcx = v4652;

    // 0x141b55bee: shr rcx, 0x3c
    rcx = t176;

    // 0x141b55bf2: mov r11, r9
    r11 = v4652;

    // 0x141b55bf5: shr r11, 0x20
    r11 = t177;

    // 0x141b55bf9: shr r11, cl
    r11 = t178;

    // 0x141b55c06: xor rcx, r8
    rcx = t179;

    // 0x141b55c10: xor r11, r9
    r11 = t180;

    // 0x141b55c13: imul r11, rsi
    r11 = t181;

    // 0x141b55c17: xor r11, rdx
    r11 = t182;

    // 0x141b55c24: xor rsi, r11
    rsi = t183;

    // 0x141b55c32: or rcx, r10
    rcx = t184;

    // 0x141b55c38: or rcx, rsi
    rcx = t185;

    // 0x141b55c3b: sete r9b
    r9 = t186;

    // 0x141b55c49: xor rax, rsi
    rax = t187;

    // 0x141b55c4c: imul rax, rsi
    rax = t188;

    // 0x141b55c50: mov rcx, rax
    rcx = v4775;

    // 0x141b55c53: shr rcx, 0x3c
    rcx = t189;

    // 0x141b55c57: mov r8, rax
    r8 = v4775;

    // 0x141b55c5a: shr r8, 0x20
    r8 = t190;

    // 0x141b55c5e: shr r8, cl
    r8 = t191;

    // 0x141b55c61: xor r8, rax
    r8 = t192;

    // 0x141b55c64: imul r8, rsi
    r8 = t193;

    // 0x141b55c68: xor r8, rdx
    r8 = t194;

    // 0x141b55c72: mov rax, r8
    rax = v4815;

    // 0x141b55c75: sub rax, rdi
    rax = t195;

    // 0x141b55c7f: sub rax, r12
    rax = v4835;

    // 0x141b55c89: sub rax, r14
    rax = v4854;

    // 0x141b55c96: add r8, rax
    r8 = t196;

    // 0x141b55caf: add rax, rdi
    rax = v3981;

    // 0x141b55cb2: add rax, r8
    rax = v4926;

    // 0x141b55cbf: sub r10, rax
    r10 = t197;

    // 0x141b55cc2: mov rbx, r13
    rbx = v2792;

    // 0x141b55cc5: mov r12, qword ptr [r13 + 0xf0]
    r12 = v2406;

    // 0x141b55cd6: mov r11, r12
    r11 = v4954;

    // 0x141b55cd9: xor r11, rdx
    r11 = v4956;

    // 0x141b55ce0: mov rcx, r11
    rcx = v4967;

    // 0x141b55ce7: mov rax, r11
    rax = v4967;

    // 0x141b55cfe: mov r14, r12
    r14 = v4954;

    // 0x141b55d01: xor r14, r11
    r14 = v5003;

    // 0x141b55d08: mov rcx, r14
    rcx = v5014;

    // 0x141b55d0f: mov r15, r14
    r15 = v5014;

    // 0x141b55d24: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2842;

    // 0x141b55d5d: mov r11, r12
    r11 = v4954;

    // 0x141b55d60: xor r11, rdx
    r11 = v5119;

    // 0x141b55d67: mov rcx, r11
    rcx = v5130;

    // 0x141b55d6e: mov r14, r11
    r14 = v5130;

    // 0x141b55da5: mov r11, r12
    r11 = v4954;

    // 0x141b55da8: xor r11, rdx
    r11 = v5210;

    // 0x141b55daf: mov rcx, r11
    rcx = v5221;

    // 0x141b55db6: mov r14, r11
    r14 = v5221;

    // 0x141b55dde: mov r9, qword ptr [rbx]
    r9 = v2710;

    // 0x141b55de5: mov r14, qword ptr [rbx + 8]
    r14 = v2048;

    // 0x141b55de9: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141b55df8: mov r15d, dword ptr [rbx + 0x50]
    r15 = t198;

    // 0x141b55dfc: mov ecx, dword ptr [rbx + 0x100]
    rcx = t199;

    // 0x141b55e06: mov ecx, dword ptr [rbx + 0x120]
    rcx = t200;

    // 0x141b55e10: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x141b55e22: mov r11, qword ptr [rbp - 0x20]
    r11 = v3145;

    // 0x141b55e2a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3160;

    // 0x141b55e44: mov rsi, rcx
    rsi = v5411;

    // 0x141b55e55: mov r13, r12
    r13 = v4954;

    // 0x141b55e58: xor r13, r11
    r13 = v5431;

    // 0x141b55e5f: mov rcx, r13
    rcx = v5442;

    // 0x141b55e66: mov rbx, r13
    rbx = v5442;

    // 0x141b55e81: mov rax, rbx
    rax = v5482;

    // 0x141b55e84: sub rax, rdi
    rax = t201;

    // 0x141b55e87: sub rax, qword ptr [rbp - 0xa8]
    rax = v5502;

    // 0x141b55e8e: sub rax, qword ptr [rbp - 0xb0]
    rax = v5510;

    // 0x141b55e95: sub rax, r8
    rax = v5518;

    // 0x141b55e98: sub rax, r10
    rax = v5526;

    // 0x141b55ea5: add rcx, rax
    rcx = t202;

    // 0x141b55ea8: add rdi, r9
    rdi = t203;

    // 0x141b55eab: add rdi, qword ptr [rbp - 0xb8]
    rdi = v5552;

    // 0x141b55eb2: add rdi, r8
    rdi = v5560;

    // 0x141b55eb5: add rdi, r10
    rdi = v5568;

    // 0x141b55ec2: add rax, rdi
    rax = t204;

    // 0x141b55ec9: add rax, rcx
    rax = v5586;

    // 0x141b55ef8: mov r8, rdx
    r8 = v5317;

    // 0x141b55eff: mov rdi, rdx
    rdi = v5317;

    // 0x141b55f1e: mov rax, qword ptr [rbp - 0x128]
    rax = v2962;

    // 0x141b55f25: mov r10, qword ptr [rbp - 0x118]
    r10 = v3175;

    // 0x141b55f5a: mov r10, rdx
    r10 = v5317;

    // 0x141b55fbd: mov rcx, qword ptr [rbp - 8]
    rcx = v2809;

    // 0x141b55fcf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5411;

    // 0x141b55fd3: or rdx, rsi
    rdx = v5999;

    // 0x141b55fd6: sub r14, rax
    r14 = t205;

    // 0x141b55fd9: imul r14, rdx
    r14 = v6015;

    // 0x141b55fdd: add r14, rax
    r14 = t206;

    // 0x141b55fe3: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5304;

    // 0x141b55fea: sub r10, rdx
    r10 = v6037;

    // 0x141b55fed: mov rdi, rsi
    rdi = v6006;

    // 0x141b55ff0: mov r9, rsi
    r9 = v6006;

    // 0x141b55ff3: or rdi, qword ptr [rbp - 0x80]
    rdi = v5069;

    // 0x141b55ff7: mov rax, rdi
    rax = v6051;

    // 0x141b55ffa: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4062;

    // 0x141b55ffe: or rax, rsi
    rax = v6060;

    // 0x141b56001: mov r8, qword ptr [rbp - 0x38]
    r8 = v4891;

    // 0x141b56005: or r8, qword ptr [rbp - 0x30]
    r8 = v4371;

    // 0x141b56009: or rax, r8
    rax = v6071;

    // 0x141b5600c: mov r11, r8
    r11 = v6071;

    // 0x141b56017: add rax, rdx
    rax = v6035;

    // 0x141b5601a: mov r8, qword ptr [rbp - 0x120]
    r8 = v3407;

    // 0x141b56021: or r8, qword ptr [rbp - 0x138]
    r8 = t207;

    // 0x141b56028: sub r12, r15
    r12 = t208;

    // 0x141b5602d: or r8, qword ptr [rbp - 0x150]
    r8 = t209;

    // 0x141b56034: setne dl
    rdx = t210;

    // 0x141b5603a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3749;

    // 0x141b56041: or r10, qword ptr [rbp - 0x108]
    r10 = t211;

    // 0x141b56048: setne r8b
    r8 = t212;

    // 0x141b5604c: and r8d, edx
    r8 = t213;

    // 0x141b5604f: or r8d, esi
    r8 = t213;

    // 0x141b56052: mov rdx, r8
    rdx = v6169;

    // 0x141b56055: imul rdx, r12
    rdx = t214;

    // 0x141b56059: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5337;

    // 0x141b5605d: sub rsi, r15
    rsi = t215;

    // 0x141b56060: sub rsi, rdx
    rsi = t216;

    // 0x141b56063: sub r12, rdx
    r12 = t217;

    // 0x141b56066: add rdx, r15
    rdx = t218;

    // 0x141b5606d: add rdx, rsi
    rdx = v6208;

    // 0x141b56070: sub r12, rsi
    r12 = v6200;

    // 0x141b56077: add r12, rdx
    r12 = v6220;

    // 0x141b56084: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3450;

    // 0x141b5608b: imul rdx, rsi
    rdx = t219;

    // 0x141b56093: add rdx, rsi
    rdx = v6250;

    // 0x141b56096: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4721;

    // 0x141b5609d: or r10, qword ptr [rbp - 0xd8]
    r10 = t220;

    // 0x141b560a4: mov r9, qword ptr [rbp - 0x58]
    r9 = v5323;

    // 0x141b560ae: or r10, qword ptr [rbp - 0xe0]
    r10 = t221;

    // 0x141b560b5: setne sil
    rsi = t222;

    // 0x141b560b9: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4299;

    // 0x141b560c0: or r10, qword ptr [rbp - 0xf8]
    r10 = t223;

    // 0x141b560cb: or esi, r11d
    rsi = t224;

    // 0x141b560ce: or r10, qword ptr [rbp - 0xf0]
    r10 = t225;

    // 0x141b560d5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4952;

    // 0x141b560dc: mov r13, qword ptr [rbp - 0x20]
    r13 = v5598;

    // 0x141b560f9: setne al
    rax = t226;

    // 0x141b56108: or cl, al
    rcx = t227;

    // 0x141b5610a: movzx eax, cl
    rax = t228;

    // 0x141b5610d: and eax, esi
    rax = t229;

    // 0x141b5610f: and eax, r8d
    rax = t230;

    // 0x141b56112: or rax, rdi
    rax = v6437;

    // 0x141b56115: imul rax, qword ptr [rbp - 0x10]
    rax = t231;

    // 0x141b5611a: add rax, r9
    rax = t232;

    // 0x141b5611d: mov rdi, r10
    rdi = v6338;

    // 0x141b5612a: mov rsi, qword ptr [rbp - 8]
    rsi = v2809;

    // 0x141b56148: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2796;

    // 0x141b56155: mov rax, qword ptr [rbp - 0x78]
    rax = v5289;

    // 0x141b5616e: sub r15d, r9d
    r15 = t233;

    // 0x141b56171: mov rax, qword ptr [rbp - 0x90]
    rax = v3430;

    // 0x141b56178: mov r10d, eax
    r10 = t48;

    // 0x141b5617b: or r10d, dword ptr [rbp - 0x88]
    r10 = t234;

    // 0x141b56182: imul r15d, r10d
    r15 = t235;

    // 0x141b5618c: add r15d, r9d
    r15 = t236;

    // 0x141b56192: sub ecx, r15d
    rcx = t237;

    // 0x141b56198: add ecx, r15d
    rcx = t236;

    // 0x141b561a9: and r13d, eax
    r13 = 0x0;

    // 0x141b561ac: mov rax, qword ptr [rbp - 0x30]
    rax = v4371;

    // 0x141b561b5: mov rax, qword ptr [rbp - 0x60]
    rax = v5337;

    // 0x141b561b9: sub eax, ecx
    rax = t238;

    // 0x141b561be: mov r11d, ecx
    r11 = t236;

    // 0x141b561c1: neg r11d
    r11 = t239;

    // 0x141b561c4: sub r11d, eax
    r11 = t239;

    // 0x141b561c7: add eax, ecx
    rax = t236;

    // 0x141b561c9: add r11d, 0x9d083b0f
    r11 = t240;

    // 0x141b561de: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3471;

    // 0x141b561e5: mov r15, rdx
    r15 = v6701;

    // 0x141b561e8: xor r15, r14
    r15 = t241;

    // 0x141b561eb: imul r15, r14
    r15 = t242;

    // 0x141b561ef: mov rcx, r15
    rcx = v6712;

    // 0x141b561f2: shr rcx, 0x3c
    rcx = t243;

    // 0x141b561f6: mov r12, r15
    r12 = v6712;

    // 0x141b561f9: shr r12, 0x20
    r12 = t244;

    // 0x141b561fd: shr r12, cl
    r12 = t245;

    // 0x141b56200: add eax, r11d
    rax = t236;

    // 0x141b56209: xor r15d, r12d
    r15 = t246;

    // 0x141b5620c: imul r14d, r15d
    r14 = t247;

    // 0x141b5621a: mov r15, rdx
    r15 = v6701;

    // 0x141b5621d: xor r15, r11
    r15 = t248;

    // 0x141b56220: imul r15, r11
    r15 = t249;

    // 0x141b56224: mov rcx, r15
    rcx = v6780;

    // 0x141b56227: shr rcx, 0x3c
    rcx = t250;

    // 0x141b5622b: mov r12, r15
    r12 = v6780;

    // 0x141b5622e: shr r12, 0x20
    r12 = t251;

    // 0x141b56232: shr r12, cl
    r12 = t252;

    // 0x141b56235: xor r15d, r12d
    r15 = t253;

    // 0x141b56238: imul r11d, r15d
    r11 = t254;

    // 0x141b5623c: xor r11d, r14d
    r11 = t255;

    // 0x141b56243: xor r11d, 0xc63c772
    r11 = t256;

    // 0x141b5624a: sub r11d, r9d
    r11 = t257;

    // 0x141b5624d: add r11d, 0xf4341674
    r11 = t258;

    // 0x141b56254: imul r11d, r10d
    r11 = t259;

    // 0x141b56262: mov r14, rdx
    r14 = v6701;

    // 0x141b56265: xor r14, r10
    r14 = t260;

    // 0x141b56268: imul r14, r10
    r14 = t261;

    // 0x141b5626c: mov rcx, r14
    rcx = v6879;

    // 0x141b5626f: shr rcx, 0x3c
    rcx = t262;

    // 0x141b56273: mov r15, r14
    r15 = v6879;

    // 0x141b56276: shr r15, 0x20
    r15 = t263;

    // 0x141b5627a: shr r15, cl
    r15 = t264;

    // 0x141b5627d: add r11d, r9d
    r11 = t265;

    // 0x141b5628a: xor rdx, r9
    rdx = t266;

    // 0x141b5628d: imul rdx, r9
    rdx = t267;

    // 0x141b56291: mov rcx, rdx
    rcx = v6926;

    // 0x141b56294: shr rcx, 0x3c
    rcx = t268;

    // 0x141b56298: mov r12, rdx
    r12 = v6926;

    // 0x141b5629b: shr r12, 0x20
    r12 = t269;

    // 0x141b5629f: shr r12, cl
    r12 = t270;

    // 0x141b562a2: xor r14d, r15d
    r14 = t271;

    // 0x141b562a5: imul r10d, r14d
    r10 = t272;

    // 0x141b562a9: xor edx, r12d
    rdx = t273;

    // 0x141b562ac: imul r9d, edx
    r9 = t274;

    // 0x141b562b0: xor r9d, r10d
    r9 = t275;

    // 0x141b562b7: sub r8d, r11d
    r8 = t276;

    // 0x141b562c2: add r8d, r11d
    r8 = t265;

    // 0x141b562c5: xor r9d, 0x31f74c34
    r9 = t277;

    // 0x141b562cc: sub r9d, r8d
    r9 = t278;

    // 0x141b562cf: add r9d, 0x20b05896
    r9 = t279;

    // 0x141b562da: add r9d, r8d
    r9 = t265;

    // 0x141b562e2: sub ecx, r9d
    rcx = t280;

    // 0x141b562e9: add ecx, r9d
    rcx = t265;

    // 0x141b562ec: mov r12, rdi
    r12 = v6463;

    // 0x141b562f7: mov rdx, qword ptr [rbp - 8]
    rdx = v6518;

    // 0x141b56310: mov rax, qword ptr [rbp - 0x58]
    rax = v5323;

    // 0x141b56314: sub eax, edi
    rax = t281;

    // 0x141b56316: imul ebx, eax
    rbx = t281;

    // 0x141b56319: add ebx, edi
    rbx = t282;

    // 0x141b56320: sub ecx, ebx
    rcx = t283;

    // 0x141b56326: add ecx, ebx
    rcx = t282;

    // 0x141b5633a: mov rax, rdx
    rax = v7096;

    // 0x141b56340: add r8, qword ptr [rbp - 0x168]
    r8 = t284;

    // 0x141b56354: add rcx, qword ptr [rbp - 0x160]
    rcx = t285;

    // 0x141b5635b: mov edx, ecx
    rdx = t286;

    // 0x141b5635d: sub edx, r8d
    rdx = t287;

    // 0x141b56360: mov r9, qword ptr [rbp - 0x88]
    r9 = v3770;

    // 0x141b56367: imul edx, r9d
    rdx = t288;

    // 0x141b5636b: add edx, r8d
    rdx = t289;

    // 0x141b56372: sub edi, edx
    rdi = t290;

    // 0x141b56378: add edi, edx
    rdi = t289;

    // 0x141b56387: add rdx, qword ptr [rbp - 0x158]
    rdx = t291;

    // 0x141b5639b: add rsi, qword ptr [rbp - 0x130]
    rsi = t292;

    // 0x141b563a2: mov eax, edx
    rax = t293;

    // 0x141b563a4: sub eax, edi
    rax = t294;

    // 0x141b563a6: mov r10, qword ptr [rbp - 0x30]
    r10 = v4371;

    // 0x141b563ae: lea ebx, [rdi + rax]
    rbx = t289;

    // 0x141b563b1: neg edi
    rdi = t295;

    // 0x141b563b3: sub edi, eax
    rdi = t295;

    // 0x141b563b5: lea eax, [rdi + rsi]
    rax = t296;

    // 0x141b563b8: mov r11, qword ptr [rbp - 0x38]
    r11 = v4891;

    // 0x141b563c0: add ebx, eax
    rbx = t289;

    // 0x141b563c2: sub edi, eax
    rdi = t295;

    // 0x141b563c4: add edi, 0x3adafdc5
    rdi = t297;

    // 0x141b563ce: add edi, ebx
    rdi = t289;

    // 0x141b563d8: shr r8, 0x20
    r8 = t298;

    // 0x141b563dc: shr rcx, 0x20
    rcx = t299;

    // 0x141b563e0: sub ecx, r8d
    rcx = t300;

    // 0x141b563e3: imul ecx, r9d
    rcx = t301;

    // 0x141b563e7: add ecx, r8d
    rcx = t302;

    // 0x141b563ea: shr rdx, 0x20
    rdx = t303;

    // 0x141b563ee: sub edx, ecx
    rdx = t304;

    // 0x141b563f4: add edx, ecx
    rdx = t302;

    // 0x141b563f6: shr rsi, 0x20
    rsi = t305;

    // 0x141b563fa: sub esi, edx
    rsi = t306;

    // 0x141b56400: lea eax, [rdx + rsi]
    rax = t302;

    // 0x141b56403: neg edx
    rdx = t307;

    // 0x141b56405: sub edx, esi
    rdx = t307;

    // 0x141b56407: add edx, 0x9f8c78b5
    rdx = t308;

    // 0x141b56411: add edx, eax
    rdx = t302;

    // 0x141b5643a: mov rax, qword ptr [rbp - 0x90]
    rax = v3430;

    // 0x141b56441: imul rdx, rax
    rdx = t309;

    // 0x141b56463: add rcx, rdx
    rcx = t310;

    // 0x141b56466: imul rcx, r9
    rcx = t311;

    // 0x141b5646a: sub rdx, rcx
    rdx = t312;

    // 0x141b56477: add rsi, rdx
    rsi = t313;

    // 0x141b5647a: imul rsi, qword ptr [rbp - 0x68]
    rsi = 0x0;

    // 0x141b56489: imul rax, rdi
    rax = t314;

    // 0x141b5648d: sub rdx, rsi
    rdx = v7574;

    // 0x141b56490: add rdi, rdx
    rdi = t315;

    // 0x141b56493: imul rdi, qword ptr [rbp - 0x28]
    rdi = 0x0;

    // 0x141b56498: sub rdx, rdi
    rdx = v7602;

    // 0x141b564a5: add r8, rdx
    r8 = t316;

    // 0x141b564a8: imul r8, qword ptr [rbp - 0x80]
    r8 = 0x0;

    // 0x141b564ad: sub rdx, r8
    rdx = v7622;

    // 0x141b564ba: add r9, rdx
    r9 = t317;

    // 0x141b564bd: imul r9, qword ptr [rbp - 0x18]
    r9 = 0x0;

    // 0x141b564c2: add rax, qword ptr [rbp - 0x98]
    rax = t318;

    // 0x141b564c9: add rax, rcx
    rax = t319;

    // 0x141b564cc: add rax, rsi
    rax = v7674;

    // 0x141b564cf: add rax, rdi
    rax = v7682;

    // 0x141b564d2: add rax, r8
    rax = v7690;

    // 0x141b564d5: add rax, r9
    rax = v7698;

    // 0x141b564e2: add rcx, rax
    rcx = t320;

    // 0x141b564e5: add rcx, qword ptr [rbp - 0x20]
    rcx = t321;

    // 0x141b564f0: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x14043e920: mov rbp, qword ptr [r12 + 0x1a4]
    rbp = t322;

    // 0x14043e928: mov eax, dword ptr [r12 + 0x198]
    rax = t236;

    // 0x14043e930: mov ecx, dword ptr [r12 + 0x19c]
    rcx = t265;

    // 0x14043e938: mov edx, dword ptr [r12 + 0x1a0]
    rdx = t282;

    // 0x140400428: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x14040042d;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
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
    *(uint8_t*)0x7fff001fee77 = t330;
    *(uint8_t*)0x7fff001fee76 = t331;
    *(uint8_t*)0x7fff001fee75 = t332;
    *(uint8_t*)0x7fff001fee74 = t333;
    *(uint8_t*)0x7fff001fee73 = t334;
    *(uint8_t*)0x7fff001fee72 = t335;
    *(uint8_t*)0x7fff001fee71 = t336;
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
    *(uint8_t*)0x7fff001fee97 = t337;
    *(uint8_t*)0x7fff001fee96 = t338;
    *(uint8_t*)0x7fff001fee95 = t339;
    *(uint8_t*)0x7fff001fee94 = t340;
    *(uint8_t*)0x7fff001fee93 = t341;
    *(uint8_t*)0x7fff001fee92 = t342;
    *(uint8_t*)0x7fff001fee91 = t343;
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
    *(uint8_t*)0x7fff001feecf = t344;
    *(uint8_t*)0x7fff001feece = t345;
    *(uint8_t*)0x7fff001feecd = t346;
    *(uint8_t*)0x7fff001feecc = t347;
    *(uint8_t*)0x7fff001feecb = t348;
    *(uint8_t*)0x7fff001feeca = t349;
    *(uint8_t*)0x7fff001feec9 = t350;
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
    *(uint8_t*)0x7fff001fee27 = t351;
    *(uint8_t*)0x7fff001fee26 = t352;
    *(uint8_t*)0x7fff001fee25 = t353;
    *(uint8_t*)0x7fff001fee24 = t354;
    *(uint8_t*)0x7fff001fee23 = t355;
    *(uint8_t*)0x7fff001fee22 = t356;
    *(uint8_t*)0x7fff001fee21 = t357;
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
    *(uint8_t*)0x7fff001fef2f = t358;
    *(uint8_t*)0x7fff001fef2e = t359;
    *(uint8_t*)0x7fff001fef2d = t360;
    *(uint8_t*)0x7fff001fef2c = t361;
    *(uint8_t*)0x7fff001fef2b = t362;
    *(uint8_t*)0x7fff001fef2a = t363;
    *(uint8_t*)0x7fff001fef29 = t364;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t365;
    *(uint8_t*)0x7fff001fef3e = t366;
    *(uint8_t*)0x7fff001fef3d = t367;
    *(uint8_t*)0x7fff001fef3c = t368;
    *(uint8_t*)0x7fff001fef3b = t369;
    *(uint8_t*)0x7fff001fef3a = t370;
    *(uint8_t*)0x7fff001fef39 = t371;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t372;
    *(uint8_t*)0x7fff001fef46 = t373;
    *(uint8_t*)0x7fff001fef45 = t374;
    *(uint8_t*)0x7fff001fef44 = t375;
    *(uint8_t*)0x7fff001fef43 = t376;
    *(uint8_t*)0x7fff001fef42 = t377;
    *(uint8_t*)0x7fff001fef41 = t378;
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
    *(uint8_t*)0x7fff001fef67 = t379;
    *(uint8_t*)0x7fff001fef66 = t380;
    *(uint8_t*)0x7fff001fef65 = t381;
    *(uint8_t*)0x7fff001fef64 = t382;
    *(uint8_t*)0x7fff001fef63 = t383;
    *(uint8_t*)0x7fff001fef62 = t384;
    *(uint8_t*)0x7fff001fef61 = t385;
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
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t393;
    *(uint8_t*)0x7fff001fef9e = t394;
    *(uint8_t*)0x7fff001fef9d = t395;
    *(uint8_t*)0x7fff001fef9c = t396;
    *(uint8_t*)0x7fff001fef9b = t397;
    *(uint8_t*)0x7fff001fef9a = t398;
    *(uint8_t*)0x7fff001fef99 = t399;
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
    *(uint8_t*)0x7fff001fefb7 = t400;
    *(uint8_t*)0x7fff001fefb6 = t401;
    *(uint8_t*)0x7fff001fefb5 = t402;
    *(uint8_t*)0x7fff001fefb4 = t403;
    *(uint8_t*)0x7fff001fefb3 = t404;
    *(uint8_t*)0x7fff001fefb2 = t405;
    *(uint8_t*)0x7fff001fefb1 = t406;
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

    // 0x140400437: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410e7697: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410e76a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b55595: push rbp
    *(uint8_t*)0x7fff001fee37 = t379;
    *(uint8_t*)0x7fff001fee36 = t380;
    *(uint8_t*)0x7fff001fee35 = t381;
    *(uint8_t*)0x7fff001fee34 = t382;
    *(uint8_t*)0x7fff001fee33 = t383;
    *(uint8_t*)0x7fff001fee32 = t384;
    *(uint8_t*)0x7fff001fee31 = t385;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b555b3: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2796;

    // 0x141b555cc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbff4edbb5379ac4f;

    // 0x141b555e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xbff4edbb5379ac50;

    // 0x141b55676: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x4c;
    *(uint8_t*)0x7fff001fed0e = 0xb8;
    *(uint8_t*)0x7fff001fed0d = 0x40;
    *(uint8_t*)0x7fff001fed0c = 0x69;
    *(uint8_t*)0x7fff001fed0b = 0x26;
    *(uint8_t*)0x7fff001fed0a = 0x7b;
    *(uint8_t*)0x7fff001fed09 = 0x54;
    *(uint64_t*)0x7fff001fed08 = v2962;

    // 0x141b55701: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2842;

    // 0x141b55709: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3145;

    // 0x141b55711: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3160;

    // 0x141b55719: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3175;

    // 0x141b55723: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t407;
    *(uint8_t*)0x7fff001fecce = t408;
    *(uint8_t*)0x7fff001feccd = t409;
    *(uint8_t*)0x7fff001feccc = t410;
    *(uint8_t*)0x7fff001feccb = t411;
    *(uint8_t*)0x7fff001fecca = t412;
    *(uint8_t*)0x7fff001fecc9 = t413;
    *(uint64_t*)0x7fff001fecc8 = v3190;

    // 0x141b55749: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t414;
    *(uint8_t*)0x7fff001fece6 = t415;
    *(uint8_t*)0x7fff001fece5 = t416;
    *(uint8_t*)0x7fff001fece4 = t417;
    *(uint8_t*)0x7fff001fece3 = t418;
    *(uint8_t*)0x7fff001fece2 = t419;
    *(uint8_t*)0x7fff001fece1 = t420;
    *(uint64_t*)0x7fff001fece0 = v3234;

    // 0x141b55792: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t421;
    *(uint8_t*)0x7fff001fecfe = t422;
    *(uint8_t*)0x7fff001fecfd = t423;
    *(uint8_t*)0x7fff001fecfc = t424;
    *(uint8_t*)0x7fff001fecfb = t425;
    *(uint8_t*)0x7fff001fecfa = t426;
    *(uint8_t*)0x7fff001fecf9 = t427;
    *(uint64_t*)0x7fff001fecf8 = v3321;

    // 0x141b557be: and edi, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x141b557d7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t429;
    *(uint8_t*)0x7fff001fed16 = t430;
    *(uint8_t*)0x7fff001fed15 = t431;
    *(uint8_t*)0x7fff001fed14 = t432;
    *(uint8_t*)0x7fff001fed13 = t433;
    *(uint8_t*)0x7fff001fed12 = t434;
    *(uint8_t*)0x7fff001fed11 = t435;
    *(uint64_t*)0x7fff001fed10 = v3407;

    // 0x141b557e6: and ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x141b557eb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t437;
    *(uint8_t*)0x7fff001feda6 = t438;
    *(uint8_t*)0x7fff001feda5 = t439;
    *(uint8_t*)0x7fff001feda4 = t440;
    *(uint8_t*)0x7fff001feda3 = t441;
    *(uint8_t*)0x7fff001feda2 = t442;
    *(uint8_t*)0x7fff001feda1 = t443;
    *(uint64_t*)0x7fff001feda0 = v3430;

    // 0x141b557fa: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t444;
    *(uint8_t*)0x7fff001fecf6 = t445;
    *(uint8_t*)0x7fff001fecf5 = t446;
    *(uint8_t*)0x7fff001fecf4 = t447;
    *(uint8_t*)0x7fff001fecf3 = t448;
    *(uint8_t*)0x7fff001fecf2 = t449;
    *(uint8_t*)0x7fff001fecf1 = t450;
    *(uint64_t*)0x7fff001fecf0 = v3450;

    // 0x141b55801: movzx ecx, cl
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x141b558ee: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t453;
    *(uint8_t*)0x7fff001fed2e = t454;
    *(uint8_t*)0x7fff001fed2d = t455;
    *(uint8_t*)0x7fff001fed2c = t456;
    *(uint8_t*)0x7fff001fed2b = t457;
    *(uint8_t*)0x7fff001fed2a = t458;
    *(uint8_t*)0x7fff001fed29 = t459;
    *(uint64_t*)0x7fff001fed28 = v3720;

    // 0x141b55903: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t460;
    *(uint8_t*)0x7fff001fed36 = t461;
    *(uint8_t*)0x7fff001fed35 = t462;
    *(uint8_t*)0x7fff001fed34 = t463;
    *(uint8_t*)0x7fff001fed33 = t464;
    *(uint8_t*)0x7fff001fed32 = t465;
    *(uint8_t*)0x7fff001fed31 = t466;
    *(uint64_t*)0x7fff001fed30 = v3749;

    // 0x141b5590d: and edi, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x141b55912: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t468;
    *(uint8_t*)0x7fff001fedae = t469;
    *(uint8_t*)0x7fff001fedad = t470;
    *(uint8_t*)0x7fff001fedac = t471;
    *(uint8_t*)0x7fff001fedab = t472;
    *(uint8_t*)0x7fff001fedaa = t473;
    *(uint8_t*)0x7fff001feda9 = t474;
    *(uint64_t*)0x7fff001feda8 = v3770;

    // 0x141b55948: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t475;
    *(uint8_t*)0x7fff001fecd6 = t476;
    *(uint8_t*)0x7fff001fecd5 = t477;
    *(uint8_t*)0x7fff001fecd4 = t478;
    *(uint8_t*)0x7fff001fecd3 = t479;
    *(uint8_t*)0x7fff001fecd2 = t480;
    *(uint8_t*)0x7fff001fecd1 = t481;
    *(uint64_t*)0x7fff001fecd0 = v3841;

    // 0x141b55972: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbe6fbc7821496d5;

    // 0x141b55978: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x141b55987: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbe6fbc7821496d6;

    // 0x141b5598a: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2809;

    // 0x141b559fb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4062;

    // 0x141b55a22: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t482;
    *(uint8_t*)0x7fff001fed3e = t483;
    *(uint8_t*)0x7fff001fed3d = t484;
    *(uint8_t*)0x7fff001fed3c = t485;
    *(uint8_t*)0x7fff001fed3b = t486;
    *(uint8_t*)0x7fff001fed3a = t487;
    *(uint8_t*)0x7fff001fed39 = t488;
    *(uint64_t*)0x7fff001fed38 = v4105;

    // 0x141b55a5e: mov dword ptr [rbp - 0x48], r10d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141b55a74: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t489;
    *(uint8_t*)0x7fff001fed46 = t490;
    *(uint8_t*)0x7fff001fed45 = t491;
    *(uint8_t*)0x7fff001fed44 = t492;
    *(uint8_t*)0x7fff001fed43 = t493;
    *(uint8_t*)0x7fff001fed42 = t494;
    *(uint8_t*)0x7fff001fed41 = t495;
    *(uint64_t*)0x7fff001fed40 = v4208;

    // 0x141b55a8c: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t496;
    *(uint8_t*)0x7fff001fecee = t497;
    *(uint8_t*)0x7fff001feced = t498;
    *(uint8_t*)0x7fff001fecec = t499;
    *(uint8_t*)0x7fff001feceb = t500;
    *(uint8_t*)0x7fff001fecea = t501;
    *(uint8_t*)0x7fff001fece9 = t502;
    *(uint64_t*)0x7fff001fece8 = v3471;

    // 0x141b55ac2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t503;
    *(uint8_t*)0x7fff001fed4e = t504;
    *(uint8_t*)0x7fff001fed4d = t505;
    *(uint8_t*)0x7fff001fed4c = t506;
    *(uint8_t*)0x7fff001fed4b = t507;
    *(uint8_t*)0x7fff001fed4a = t508;
    *(uint8_t*)0x7fff001fed49 = t509;
    *(uint64_t*)0x7fff001fed48 = v4299;

    // 0x141b55ad1: and ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x141b55b01: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4371;

    // 0x141b55b0f: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t511;
    *(uint8_t*)0x7fff001fecde = t512;
    *(uint8_t*)0x7fff001fecdd = t513;
    *(uint8_t*)0x7fff001fecdc = t514;
    *(uint8_t*)0x7fff001fecdb = t515;
    *(uint8_t*)0x7fff001fecda = t516;
    *(uint8_t*)0x7fff001fecd9 = t517;
    *(uint64_t*)0x7fff001fecd8 = v4402;

    // 0x141b55bc6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t518;
    *(uint8_t*)0x7fff001fed5e = t519;
    *(uint8_t*)0x7fff001fed5d = t520;
    *(uint8_t*)0x7fff001fed5c = t521;
    *(uint8_t*)0x7fff001fed5b = t522;
    *(uint8_t*)0x7fff001fed5a = t523;
    *(uint8_t*)0x7fff001fed59 = t524;
    *(uint64_t*)0x7fff001fed58 = v4603;

    // 0x141b55c09: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t525;
    *(uint8_t*)0x7fff001fed56 = t526;
    *(uint8_t*)0x7fff001fed55 = t527;
    *(uint8_t*)0x7fff001fed54 = t528;
    *(uint8_t*)0x7fff001fed53 = t529;
    *(uint8_t*)0x7fff001fed52 = t530;
    *(uint8_t*)0x7fff001fed51 = t531;
    *(uint64_t*)0x7fff001fed50 = v4683;

    // 0x141b55c27: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t532;
    *(uint8_t*)0x7fff001fed66 = t533;
    *(uint8_t*)0x7fff001fed65 = t534;
    *(uint8_t*)0x7fff001fed64 = t535;
    *(uint8_t*)0x7fff001fed63 = t536;
    *(uint8_t*)0x7fff001fed62 = t537;
    *(uint8_t*)0x7fff001fed61 = t538;
    *(uint64_t*)0x7fff001fed60 = v4721;

    // 0x141b55c6b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t539;
    *(uint8_t*)0x7fff001fed06 = t540;
    *(uint8_t*)0x7fff001fed05 = t541;
    *(uint8_t*)0x7fff001fed04 = t542;
    *(uint8_t*)0x7fff001fed03 = t543;
    *(uint8_t*)0x7fff001fed02 = t544;
    *(uint8_t*)0x7fff001fed01 = t545;
    *(uint64_t*)0x7fff001fed00 = v4815;

    // 0x141b55c78: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4085;

    // 0x141b55c82: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4739;

    // 0x141b55c9c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4891;

    // 0x141b55ca8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4913;

    // 0x141b55d30: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5069;

    // 0x141b55d48: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1f064c4a577d43e5;

    // 0x141b55d4f: mov dword ptr [rbp - 0x44], r13d
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x141b55d91: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd7819e75eb19a77f;

    // 0x141b55d98: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141b55dd4: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b63228ee22bfd20;

    // 0x141b55dd7: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v4952;

    // 0x141b55de1: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x21;
    *(uint8_t*)0x7fff001fedbe = 0xda;
    *(uint8_t*)0x7fff001fedbd = 0x75;
    *(uint8_t*)0x7fff001fedbc = 0x74;
    *(uint8_t*)0x7fff001fedbb = 0x27;
    *(uint8_t*)0x7fff001fedba = 0xf6;
    *(uint8_t*)0x7fff001fedb9 = 0x41;
    *(uint64_t*)0x7fff001fedb8 = v5289;

    // 0x141b55ded: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t546;
    *(uint8_t*)0x7fff001fed76 = t547;
    *(uint8_t*)0x7fff001fed75 = t548;
    *(uint8_t*)0x7fff001fed74 = t549;
    *(uint8_t*)0x7fff001fed73 = t550;
    *(uint8_t*)0x7fff001fed72 = t551;
    *(uint8_t*)0x7fff001fed71 = t552;
    *(uint64_t*)0x7fff001fed70 = v5304;

    // 0x141b55df8: mov r15d, dword ptr [rbx + 0x50]
    *(bytes<0>*)<sym> = t553;

    // 0x141b55dfc: mov ecx, dword ptr [rbx + 0x100]
    *(bytes<0>*)<sym> = t554;

    // 0x141b55e02: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t555;
    *(uint8_t*)0x7fff001fedde = t556;
    *(uint8_t*)0x7fff001feddd = t557;
    *(uint8_t*)0x7fff001feddc = t558;
    *(uint8_t*)0x7fff001feddb = t376;
    *(uint8_t*)0x7fff001fedda = t377;
    *(uint8_t*)0x7fff001fedd9 = t378;
    *(uint64_t*)0x7fff001fedd8 = v5323;

    // 0x141b55e06: mov ecx, dword ptr [rbx + 0x120]
    *(bytes<0>*)<sym> = t559;

    // 0x141b55e0c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t560;
    *(uint8_t*)0x7fff001fedd6 = t561;
    *(uint8_t*)0x7fff001fedd5 = t562;
    *(uint8_t*)0x7fff001fedd4 = t563;
    *(uint8_t*)0x7fff001fedd3 = t383;
    *(uint8_t*)0x7fff001fedd2 = t384;
    *(uint8_t*)0x7fff001fedd1 = t385;
    *(uint64_t*)0x7fff001fedd0 = v5337;

    // 0x141b55e17: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
    *(uint64_t*)0x7fff001fee20 = v5350;

    // 0x141b55e26: mov qword ptr [r11 + rcx], r12
    *(uint64_t*)0x7fff001fed90 = v4954;

    // 0x141b55e2e: mov qword ptr [r11 + rcx], rdx
    *(uint64_t*)0x7fff001fed90 = v5317;

    // 0x141b55e3a: mov dword ptr [rbp - 0x3c], ebx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint32_t*)0x7fff001fedf4 = 0x0;

    // 0x141b55e47: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5411;

    // 0x141b55e7a: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xcc;
    *(uint8_t*)0x7fff001fed26 = 0x38;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0xa9;
    *(uint8_t*)0x7fff001fed23 = 0x76;
    *(uint8_t*)0x7fff001fed22 = 0x15;
    *(uint8_t*)0x7fff001fed21 = 0x80;
    *(uint64_t*)0x7fff001fed20 = v5482;

    // 0x141b55ecc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t571;
    *(uint8_t*)0x7fff001fee16 = t572;
    *(uint8_t*)0x7fff001fee15 = t573;
    *(uint8_t*)0x7fff001fee14 = t574;
    *(uint8_t*)0x7fff001fee13 = t575;
    *(uint8_t*)0x7fff001fee12 = t576;
    *(uint8_t*)0x7fff001fee11 = t577;
    *(uint64_t*)0x7fff001fee10 = v5598;

    // 0x141b55f0f: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x400;

    // 0x141b55f18: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b55f33: mov qword ptr [r10 + r11], rax
    *(uint8_t*)0x7fff001fed97 = 0x4c;
    *(uint8_t*)0x7fff001fed96 = 0xb8;
    *(uint8_t*)0x7fff001fed95 = 0x40;
    *(uint8_t*)0x7fff001fed94 = 0x69;
    *(uint8_t*)0x7fff001fed93 = 0x26;
    *(uint8_t*)0x7fff001fed92 = 0x7b;
    *(uint8_t*)0x7fff001fed91 = 0x54;
    *(uint64_t*)0x7fff001fed90 = v5731;

    // 0x141b55f6d: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x141b55f7d: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x300000;

    // 0x141b55f89: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xffe00000;

    // 0x141b5600f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6071;

    // 0x141b5604c: and r8d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x141b560a8: sub qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t579;
    *(uint8_t*)0x7fff001fee26 = t580;
    *(uint8_t*)0x7fff001fee25 = t581;
    *(uint8_t*)0x7fff001fee24 = t582;
    *(uint8_t*)0x7fff001fee23 = t583;
    *(uint8_t*)0x7fff001fee22 = t584;
    *(uint8_t*)0x7fff001fee21 = t585;
    *(uint64_t*)0x7fff001fee20 = t586;

    // 0x141b560cb: or esi, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x141b560e0: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t588;
    *(uint8_t*)0x7fff001fee46 = t589;
    *(uint8_t*)0x7fff001fee45 = t590;
    *(uint8_t*)0x7fff001fee44 = t591;
    *(uint8_t*)0x7fff001fee43 = t592;
    *(uint8_t*)0x7fff001fee42 = t593;
    *(uint8_t*)0x7fff001fee41 = t594;
    *(uint64_t*)0x7fff001fee40 = v6340;

    // 0x141b560e3: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t595;
    *(uint8_t*)0x7fff001fee4e = t596;
    *(uint8_t*)0x7fff001fee4d = t597;
    *(uint8_t*)0x7fff001fee4c = t598;
    *(uint8_t*)0x7fff001fee4b = t599;
    *(uint8_t*)0x7fff001fee4a = t600;
    *(uint8_t*)0x7fff001fee49 = t601;
    *(uint64_t*)0x7fff001fee48 = v6027;

    // 0x141b560e7: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6102;

    // 0x141b560eb: mov qword ptr [r10 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t602;
    *(uint8_t*)0x7fff001fef36 = t603;
    *(uint8_t*)0x7fff001fef35 = t604;
    *(uint8_t*)0x7fff001fef34 = t605;
    *(uint8_t*)0x7fff001fef33 = t606;
    *(uint8_t*)0x7fff001fef32 = t607;
    *(uint8_t*)0x7fff001fef31 = t608;
    *(uint64_t*)0x7fff001fef30 = v6240;

    // 0x141b560f2: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t609;
    *(uint8_t*)0x7fff001fef96 = t610;
    *(uint8_t*)0x7fff001fef95 = t611;
    *(uint8_t*)0x7fff001fef94 = t612;
    *(uint8_t*)0x7fff001fef93 = t613;
    *(uint8_t*)0x7fff001fef92 = t614;
    *(uint8_t*)0x7fff001fef91 = t615;
    *(uint64_t*)0x7fff001fef90 = v6260;

    // 0x141b5610a: movzx eax, cl
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x141b5610d: and eax, esi
    *(bytes<0>*)<sym> = t618;

    // 0x141b5610f: and eax, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x141b56120: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t620;
    *(uint8_t*)0x7fff001fefb6 = t621;
    *(uint8_t*)0x7fff001fefb5 = t622;
    *(uint8_t*)0x7fff001fefb4 = t623;
    *(uint8_t*)0x7fff001fefb3 = t624;
    *(uint8_t*)0x7fff001fefb2 = t625;
    *(uint8_t*)0x7fff001fefb1 = t626;
    *(uint64_t*)0x7fff001fefb0 = v6455;

    // 0x141b5615c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x21;
    *(uint8_t*)0x7fff001fee2e = 0xda;
    *(uint8_t*)0x7fff001fee2d = 0x75;
    *(uint8_t*)0x7fff001fee2c = 0x75;
    *(uint8_t*)0x7fff001fee2b = 0x67;
    *(uint8_t*)0x7fff001fee2a = 0xf6;
    *(uint8_t*)0x7fff001fee29 = 0x7f;
    *(uint64_t*)0x7fff001fee28 = v6518;

    // 0x141b5616e: sub r15d, r9d
    *(bytes<0>*)<sym> = t627;

    // 0x141b5617b: or r10d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t628;

    // 0x141b56182: imul r15d, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x141b56189: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141b5618c: add r15d, r9d
    *(bytes<0>*)<sym> = t630;

    // 0x141b56192: sub ecx, r15d
    *(bytes<0>*)<sym> = t631;

    // 0x141b561b9: sub eax, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x141b561c1: neg r11d
    *(bytes<0>*)<sym> = t633;

    // 0x141b561c9: add r11d, 0x9d083b0f
    *(bytes<0>*)<sym> = t634;

    // 0x141b56203: mov dword ptr [rdi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t635;
    *(uint8_t*)0x7fff001fefda = t636;
    *(uint8_t*)0x7fff001fefd9 = t637;
    *(uint32_t*)0x7fff001fefd8 = v6576;

    // 0x141b56209: xor r15d, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x141b5620c: imul r14d, r15d
    *(bytes<0>*)<sym> = t639;

    // 0x141b56235: xor r15d, r12d
    *(bytes<0>*)<sym> = t640;

    // 0x141b56238: imul r11d, r15d
    *(bytes<0>*)<sym> = t641;

    // 0x141b5623c: xor r11d, r14d
    *(bytes<0>*)<sym> = t642;

    // 0x141b56243: xor r11d, 0xc63c772
    *(bytes<0>*)<sym> = t643;

    // 0x141b5624a: sub r11d, r9d
    *(bytes<0>*)<sym> = t644;

    // 0x141b5624d: add r11d, 0xf4341674
    *(bytes<0>*)<sym> = t645;

    // 0x141b56254: imul r11d, r10d
    *(bytes<0>*)<sym> = t646;

    // 0x141b5627d: add r11d, r9d
    *(bytes<0>*)<sym> = t647;

    // 0x141b562a2: xor r14d, r15d
    *(bytes<0>*)<sym> = t648;

    // 0x141b562a5: imul r10d, r14d
    *(bytes<0>*)<sym> = t649;

    // 0x141b562a9: xor edx, r12d
    *(bytes<0>*)<sym> = t650;

    // 0x141b562ac: imul r9d, edx
    *(bytes<0>*)<sym> = t651;

    // 0x141b562b0: xor r9d, r10d
    *(bytes<0>*)<sym> = t652;

    // 0x141b562b7: sub r8d, r11d
    *(bytes<0>*)<sym> = t653;

    // 0x141b562c5: xor r9d, 0x31f74c34
    *(bytes<0>*)<sym> = t654;

    // 0x141b562cc: sub r9d, r8d
    *(bytes<0>*)<sym> = t655;

    // 0x141b562cf: add r9d, 0x20b05896
    *(bytes<0>*)<sym> = t656;

    // 0x141b562e2: sub ecx, r9d
    *(bytes<0>*)<sym> = t657;

    // 0x141b562ef: mov dword ptr [rdi + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t658;
    *(uint8_t*)0x7fff001fefde = t659;
    *(uint8_t*)0x7fff001fefdd = t660;
    *(uint8_t*)0x7fff001fefdc = t661;
    *(uint32_t*)0x7fff001fefdc = v6908;

    // 0x141b56314: sub eax, edi
    *(bytes<0>*)<sym> = t662;

    // 0x141b56319: add ebx, edi
    *(bytes<0>*)<sym> = t663;

    // 0x141b56320: sub ecx, ebx
    *(bytes<0>*)<sym> = t664;

    // 0x141b56328: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint8_t*)0x7fff001fefe0 = t668;
    *(uint32_t*)0x7fff001fefe0 = v7125;

    // 0x141b5635b: mov edx, ecx
    *(bytes<0>*)<sym> = t669;

    // 0x141b5635d: sub edx, r8d
    *(bytes<0>*)<sym> = t670;

    // 0x141b56367: imul edx, r9d
    *(bytes<0>*)<sym> = t671;

    // 0x141b5636b: add edx, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x141b56372: sub edi, edx
    *(bytes<0>*)<sym> = t673;

    // 0x141b563a2: mov eax, edx
    *(bytes<0>*)<sym> = t674;

    // 0x141b563a4: sub eax, edi
    *(bytes<0>*)<sym> = t675;

    // 0x141b563b1: neg edi
    *(bytes<0>*)<sym> = t676;

    // 0x141b563b5: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t677;

    // 0x141b563c4: add edi, 0x3adafdc5
    *(bytes<0>*)<sym> = t678;

    // 0x141b563d0: mov dword ptr [r12 + 0x1a4], edi
    *(uint8_t*)0x7fff001fefe7 = t679;
    *(uint8_t*)0x7fff001fefe6 = t680;
    *(uint8_t*)0x7fff001fefe5 = t681;
    *(uint8_t*)0x7fff001fefe4 = t682;
    *(uint32_t*)0x7fff001fefe4 = v7221;

    // 0x141b563e0: sub ecx, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x141b563e3: imul ecx, r9d
    *(bytes<0>*)<sym> = t684;

    // 0x141b563e7: add ecx, r8d
    *(bytes<0>*)<sym> = t685;

    // 0x141b563ee: sub edx, ecx
    *(bytes<0>*)<sym> = t686;

    // 0x141b563fa: sub esi, edx
    *(bytes<0>*)<sym> = t687;

    // 0x141b56403: neg edx
    *(bytes<0>*)<sym> = t688;

    // 0x141b56407: add edx, 0x9f8c78b5
    *(bytes<0>*)<sym> = t689;

    // 0x141b56413: mov dword ptr [r12 + 0x1a8], edx
    *(uint8_t*)0x7fff001fefeb = t690;
    *(uint8_t*)0x7fff001fefea = t691;
    *(uint8_t*)0x7fff001fefe9 = t692;
    *(uint8_t*)0x7fff001fefe8 = t693;
    *(uint32_t*)0x7fff001fefe8 = v7412;

    // 0x141b56445: mov dword ptr [r12 + 0x1ac], 0x1859dbf
    *(uint8_t*)0x7fff001fefef = 0x1;
    *(uint8_t*)0x7fff001fefee = 0x85;
    *(uint8_t*)0x7fff001fefed = 0x9d;
    *(uint8_t*)0x7fff001fefec = 0xbf;
    *(uint32_t*)0x7fff001fefec = 0x1859dbf;

    // 0x141b56451: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xdb;
    *(uint8_t*)0x7fff001feff6 = 0x4e;
    *(uint8_t*)0x7fff001feff5 = 0x36;
    *(uint8_t*)0x7fff001feff4 = 0xd2;
    *(uint8_t*)0x7fff001feff3 = 0x6a;
    *(uint8_t*)0x7fff001feff2 = 0x46;
    *(uint8_t*)0x7fff001feff1 = 0x55;
    *(uint64_t*)0x7fff001feff0 = v7526;
```
