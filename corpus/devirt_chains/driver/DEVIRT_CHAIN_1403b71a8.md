# Devirtualized pseudocode — chain driver_1403b71a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b71a8` |
| seed | `0xeb1479f14410f49e` |
| insns_emulated | `4000` |
| expected_insns | `966` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7f6bb8f620b6ab0f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 7108 |
| stmts after lifting | 8058 |
| constant-only writes before fold | 6862 |
| constant-only writes after fold  | 6862 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6327 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.24 |

## Final register state (meta.final_regs)

```
   rax = 0xa84f624e8f4060ea
   rcx = 0x0
   rdx = 0x149dd1eec31980c1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x7f6bb8f620b6ab11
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
  t126 = zext<?>(v4176)
  t127 = (v4172 ^ v3996)
  t128 = (v4200 ^ v4193)
  t129 = concat(0x0, ((v4214 == 1) ? 0x1 : 0x0))
  t130 = (v4231 ^ v4229)
  t131 = (v4244 * v4229)
  t132 = (v4255 >> 0x3c)
  t133 = (v4264 >> 0x20)
  t134 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
  t135 = (v4273 ^ v4251)
  t136 = (v4280 * v4229)
  t137 = (v4287 ^ v3996)
  t138 = (v4298 ^ v4291)
  t139 = concat(0x0, ((v4305 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4322)
  t141 = (v4334 ^ v4332)
  t142 = (v4336 * v4332)
  t143 = (v4347 >> 0x3c)
  t144 = (v4356 >> 0x20)
  t145 = (v4358 >> (zext<64>(extract<7:0>(v4349)) & 0x3f))
  t146 = zext<?>(v4372)
  t147 = (v4365 ^ v4343)
  t148 = (v4393 * v4332)
  t149 = (v4400 ^ v3996)
  t150 = (v4422 - v3981)
  t151 = (v4424 - v4085)
  t152 = (v4444 ^ v4442)
  t153 = (v4446 * v4442)
  t154 = (v4457 >> 0x3c)
  t155 = (v4466 >> 0x20)
  t156 = (v4468 >> (zext<64>(extract<7:0>(v4459)) & 0x3f))
  t157 = (v4482 + v4432)
  t158 = (v4475 ^ v4453)
  t159 = (v4494 * v4442)
  t160 = (v4507 ^ v4505)
  t161 = (v4509 * v4505)
  t162 = (v4520 >> 0x3c)
  t163 = (v4529 >> 0x20)
  t164 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
  t165 = (v4538 ^ v4516)
  t166 = (v4545 * v4505)
  t167 = (v4501 ^ v4552)
  t168 = (v4565 ^ v4563)
  t169 = (v4567 * v4563)
  t170 = (v4578 >> 0x3c)
  t171 = (v4587 >> 0x20)
  t172 = (v4589 >> (zext<64>(extract<7:0>(v4580)) & 0x3f))
  t173 = (v4603 ^ v4556)
  t174 = (v4596 ^ v4574)
  t175 = (v4625 * v4563)
  t176 = (v4632 ^ v4552)
  t177 = (v4645 ^ v4643)
  t178 = (v4647 * v4643)
  t179 = (v4658 >> 0x3c)
  t180 = (v4667 >> 0x20)
  t181 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
  t182 = (v4683 ^ v4636)
  t183 = (v4676 ^ v4654)
  t184 = (v4703 * v4643)
  t185 = (v4710 ^ v4552)
  t186 = (v4721 ^ v4714)
  t187 = (v4492 * v4380)
  t188 = (v4685 | v4612)
  t189 = (v4745 | v4723)
  t190 = concat(0x0, ((v4764 == 1) ? 0x1 : 0x0))
  t191 = (v4440 ^ v4768)
  t192 = (v4770 * v4768)
  t193 = (v4781 >> 0x3c)
  t194 = (v4790 >> 0x20)
  t195 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
  t196 = (v4799 ^ v4777)
  t197 = (v4806 * v4768)
  t198 = (v4813 ^ v4552)
  t199 = (v4835 - v3981)
  t200 = (v4837 - v4085)
  t201 = (v4856 - v4741)
  t202 = (v4883 + v4875)
  t203 = zext<?>(v4893)
  t204 = (v4885 * v4894)
  t205 = (v4085 + v4741)
  t206 = (v4916 + v3981)
  t207 = (v4929 + v4912)
  t208 = (v4945 - v4937)
  t209 = zext<?>(v5322)
  t210 = zext<?>(v5325)
  t211 = zext<?>(v5339)
  t212 = (v5503 - v3981)
  t213 = (v5505 - v4085)
  t214 = (v5513 - v4741)
  t215 = (v5521 - v4912)
  t216 = (v5529 - v5085)
  t217 = (v5545 + v5537)
  t218 = (v3981 + v5292)
  t219 = (v5555 + v4916)
  t220 = (v5563 + v4912)
  t221 = (v5571 + v5085)
  t222 = (v5587 + v5579)
  t223 = (v5305 - v5975)
  t224 = (v6072 | v4373)
  t225 = (v6065 | v6074)
  t226 = (v6081 * v6042)
  t227 = (v6113 | v3321)
  t228 = -(v5323)
  t229 = (v6115 | v3234)
  t230 = concat(0x0, ((v6142 == 0) ? 0x1 : 0x0))
  t231 = (v6153 | v3720)
  t232 = concat(0x0, ((v6160 == 0) ? 0x1 : 0x0))
  t233 = zext<?>(v6164)
  t234 = zext<?>(v6172)
  t235 = (v6180 * v6122)
  t236 = (v6186 - v5323)
  t237 = (v6188 - v6182)
  t238 = (v6122 - v6182)
  t239 = (v6182 + v5323)
  t240 = (v6196 * v6088)
  t241 = (v6212 + v6220)
  t242 = (v6204 - v6220)
  t243 = (v6240 + v6224)
  t244 = (v6252 * v6254)
  t245 = (v6272 | v4605)
  t246 = (v6274 | v4685)
  t247 = concat(0x0, ((v6312 == 0) ? 0x1 : 0x0))
  t248 = (v6316 | v4105)
  t249 = zext<?>(v6327)
  t250 = (v6318 | v4209)
  t251 = concat(extract<63:8>(v6105), ((v6340 == 0) ? 0x1 : 0x0))
  t252 = concat(0x0, ((v6340 == 0) ? 0x1 : 0x0))
  t253 = zext<?>(v6429)
  t254 = zext<?>(v6432)
  t255 = zext<?>(v6440)
  t256 = (v6441 | v6054)
  t257 = (v6448 * (v5353 - v6281))
  t258 = (v6455 + v6281)
  t259 = zext<?>(v6545)
  t260 = zext<?>(v6558)
  t261 = zext<?>(v6566)
  t262 = zext<?>(v6580)
  t263 = zext<?>(v6591)
  t264 = zext<?>(v6604)
  t265 = zext<?>(v6642)
  t266 = zext<?>(v6652)
  t267 = zext<?>(v6661)
  t268 = zext<?>(v6668)
  t269 = zext<?>(v6677)
  t270 = zext<?>(v6686)
  t271 = zext<?>(v6695)
  t272 = (v6712 ^ v6708)
  t273 = (v6714 * v6708)
  t274 = (v6725 >> 0x3c)
  t275 = (v6734 >> 0x20)
  t276 = (v6736 >> (zext<64>(extract<7:0>(v6727)) & 0x3f))
  t277 = zext<?>(v6765)
  t278 = zext<?>(v6773)
  t279 = (v6780 ^ v6778)
  t280 = (v6782 * v6778)
  t281 = (v6793 >> 0x3c)
  t282 = (v6802 >> 0x20)
  t283 = (v6804 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t284 = zext<?>(v6818)
  t285 = zext<?>(v6826)
  t286 = zext<?>(v6831)
  t287 = zext<?>(v6846)
  t288 = zext<?>(v6854)
  t289 = zext<?>(v6863)
  t290 = zext<?>(v6872)
  t291 = (v6879 ^ v6877)
  t292 = (v6881 * v6877)
  t293 = (v6892 >> 0x3c)
  t294 = (v6901 >> 0x20)
  t295 = (v6903 >> (zext<64>(extract<7:0>(v6894)) & 0x3f))
  t296 = zext<?>(v6917)
  t297 = (v6710 ^ v6926)
  t298 = (v6928 * v6926)
  t299 = (v6939 >> 0x3c)
  t300 = (v6948 >> 0x20)
  t301 = (v6950 >> (zext<64>(extract<7:0>(v6941)) & 0x3f))
  t302 = zext<?>(v6964)
  t303 = zext<?>(v6972)
  t304 = zext<?>(v6977)
  t305 = zext<?>(v6985)
  t306 = zext<?>(v6990)
  t307 = zext<?>(v7005)
  t308 = zext<?>(v7020)
  t309 = zext<?>(v7029)
  t310 = zext<?>(v7037)
  t311 = zext<?>(v7046)
  t312 = zext<?>(v7055)
  t313 = zext<?>(v7060)
  t314 = zext<?>(v7071)
  t315 = zext<?>(v7124)
  t316 = zext<?>(v7133)
  t317 = zext<?>(v7138)
  t318 = zext<?>(v7149)
  t319 = (v7181 + v3190)
  t320 = (v7199 + v3841)
  t321 = zext<?>(v7215)
  t322 = zext<?>(v7218)
  t323 = zext<?>(v7229)
  t324 = zext<?>(v7234)
  t325 = zext<?>(v7250)
  t326 = zext<?>(v7263)
  t327 = (v7274 + v4404)
  t328 = (v7292 + v4817)
  t329 = zext<?>(v7308)
  t330 = zext<?>(v7311)
  t331 = zext<?>(v7322)
  t332 = zext<?>(v7327)
  t333 = zext<?>(v7330)
  t334 = zext<?>(v7339)
  t335 = zext<?>(v7348)
  t336 = zext<?>(v7353)
  t337 = zext<?>(v7358)
  t338 = zext<?>(v7367)
  t339 = zext<?>(v7376)
  t340 = (v7189 >> 0x20)
  t341 = (v7207 >> 0x20)
  t342 = zext<?>(v7418)
  t343 = zext<?>(v7427)
  t344 = zext<?>(v7432)
  t345 = (v7282 >> 0x20)
  t346 = zext<?>(v7448)
  t347 = zext<?>(v7457)
  t348 = zext<?>(v7462)
  t349 = (v7300 >> 0x20)
  t350 = zext<?>(v7478)
  t351 = zext<?>(v7487)
  t352 = zext<?>(v7492)
  t353 = zext<?>(v7495)
  t354 = zext<?>(v7504)
  t355 = zext<?>(v7513)
  t356 = (v7559 * v7561)
  t357 = (v7585 + v7563)
  t358 = (v7587 * v7227)
  t359 = (v7563 - v7595)
  t360 = (v7607 + v7599)
  t361 = (v7561 * v7621)
  t362 = (v7599 - v7617)
  t363 = (v7621 + v7627)
  t364 = (v7635 * v6074)
  t365 = (v7627 - v7643)
  t366 = (v7655 + v7647)
  t367 = (v7647 - v7665)
  t368 = (v7677 + v7669)
  t369 = (v7623 + v2796)
  t370 = (v7691 + v7595)
  t371 = (v7699 + v7617)
  t372 = (v7707 + v7643)
  t373 = (v7715 + v7665)
  t374 = (v7739 + v7731)
  t375 = (v7741 + v5601)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = extract<63:56>(v3190)
  t461 = extract<55:48>(v3190)
  t462 = extract<47:40>(v3190)
  t463 = extract<39:32>(v3190)
  t464 = extract<31:24>(v3190)
  t465 = extract<23:16>(v3190)
  t466 = extract<15:8>(v3190)
  t467 = extract<63:56>(v3234)
  t468 = extract<55:48>(v3234)
  t469 = extract<47:40>(v3234)
  t470 = extract<39:32>(v3234)
  t471 = extract<31:24>(v3234)
  t472 = extract<23:16>(v3234)
  t473 = extract<15:8>(v3234)
  t474 = extract<63:56>(v3321)
  t475 = extract<55:48>(v3321)
  t476 = extract<47:40>(v3321)
  t477 = extract<39:32>(v3321)
  t478 = extract<31:24>(v3321)
  t479 = extract<23:16>(v3321)
  t480 = extract<15:8>(v3321)
  t481 = (extract<31:0>(v3252) & extract<31:0>(v3339))
  t482 = extract<63:56>(v3407)
  t483 = extract<55:48>(v3407)
  t484 = extract<47:40>(v3407)
  t485 = extract<39:32>(v3407)
  t486 = extract<31:24>(v3407)
  t487 = extract<23:16>(v3407)
  t488 = extract<15:8>(v3407)
  t489 = (extract<31:0>(v3427) & v3379)
  t490 = extract<63:56>(v3430)
  t491 = extract<55:48>(v3430)
  t492 = extract<47:40>(v3430)
  t493 = extract<39:32>(v3430)
  t494 = extract<31:24>(v3429)
  t495 = extract<23:16>(v3429)
  t496 = extract<15:8>(v3429)
  t497 = extract<63:56>(v3450)
  t498 = extract<55:48>(v3450)
  t499 = extract<47:40>(v3450)
  t500 = extract<39:32>(v3450)
  t501 = extract<31:24>(v3450)
  t502 = extract<23:16>(v3450)
  t503 = extract<15:8>(v3450)
  t504 = extract<7:0>(v3450)
  t505 = zext<?>(v3463)
  t506 = extract<63:56>(v3720)
  t507 = extract<55:48>(v3720)
  t508 = extract<47:40>(v3720)
  t509 = extract<39:32>(v3720)
  t510 = extract<31:24>(v3720)
  t511 = extract<23:16>(v3720)
  t512 = extract<15:8>(v3720)
  t513 = extract<63:56>(v3749)
  t514 = extract<55:48>(v3749)
  t515 = extract<47:40>(v3749)
  t516 = extract<39:32>(v3749)
  t517 = extract<31:24>(v3749)
  t518 = extract<23:16>(v3749)
  t519 = extract<15:8>(v3749)
  t520 = (extract<31:0>(v3740) & extract<31:0>(v3767))
  t521 = extract<63:56>(v3770)
  t522 = extract<55:48>(v3770)
  t523 = extract<47:40>(v3770)
  t524 = extract<39:32>(v3770)
  t525 = extract<31:24>(v3769)
  t526 = extract<23:16>(v3769)
  t527 = extract<15:8>(v3769)
  t528 = extract<63:56>(v3841)
  t529 = extract<55:48>(v3841)
  t530 = extract<47:40>(v3841)
  t531 = extract<39:32>(v3841)
  t532 = extract<31:24>(v3841)
  t533 = extract<23:16>(v3841)
  t534 = extract<15:8>(v3841)
  t535 = extract<63:56>(v4105)
  t536 = extract<55:48>(v4105)
  t537 = extract<47:40>(v4105)
  t538 = extract<39:32>(v4105)
  t539 = extract<31:24>(v4105)
  t540 = extract<23:16>(v4105)
  t541 = extract<15:8>(v4105)
  t542 = (extract<31:0>(v4123) & 0x1)
  t543 = extract<63:56>(v4209)
  t544 = extract<55:48>(v4209)
  t545 = extract<47:40>(v4209)
  t546 = extract<39:32>(v4209)
  t547 = extract<31:24>(v4209)
  t548 = extract<23:16>(v4209)
  t549 = extract<15:8>(v4209)
  t550 = extract<63:56>(v3471)
  t551 = extract<55:48>(v3471)
  t552 = extract<47:40>(v3471)
  t553 = extract<39:32>(v3471)
  t554 = extract<31:24>(v3464)
  t555 = extract<23:16>(v3464)
  t556 = extract<15:8>(v3464)
  t557 = extract<63:56>(v4300)
  t558 = extract<55:48>(v4300)
  t559 = extract<47:40>(v4300)
  t560 = extract<39:32>(v4300)
  t561 = extract<31:24>(v4300)
  t562 = extract<23:16>(v4300)
  t563 = extract<15:8>(v4300)
  t564 = (extract<31:0>(v4320) & extract<31:0>(v4227))
  t565 = (v4322 & v4176)
  t566 = extract<63:56>(v4373)
  t567 = extract<55:48>(v4373)
  t568 = extract<47:40>(v4373)
  t569 = extract<39:32>(v4373)
  t570 = extract<31:24>(v4372)
  t571 = extract<23:16>(v4372)
  t572 = extract<15:8>(v4372)
  t573 = extract<63:56>(v4404)
  t574 = extract<55:48>(v4404)
  t575 = extract<47:40>(v4404)
  t576 = extract<39:32>(v4404)
  t577 = extract<31:24>(v4404)
  t578 = extract<23:16>(v4404)
  t579 = extract<15:8>(v4404)
  t580 = extract<63:56>(v4605)
  t581 = extract<55:48>(v4605)
  t582 = extract<47:40>(v4605)
  t583 = extract<39:32>(v4605)
  t584 = extract<31:24>(v4605)
  t585 = extract<23:16>(v4605)
  t586 = extract<15:8>(v4605)
  t587 = extract<63:56>(v4685)
  t588 = extract<55:48>(v4685)
  t589 = extract<47:40>(v4685)
  t590 = extract<39:32>(v4685)
  t591 = extract<31:24>(v4685)
  t592 = extract<23:16>(v4685)
  t593 = extract<15:8>(v4685)
  t594 = extract<63:56>(v4723)
  t595 = extract<55:48>(v4723)
  t596 = extract<47:40>(v4723)
  t597 = extract<39:32>(v4723)
  t598 = extract<31:24>(v4723)
  t599 = extract<23:16>(v4723)
  t600 = extract<15:8>(v4723)
  t601 = extract<63:56>(v4817)
  t602 = extract<55:48>(v4817)
  t603 = extract<47:40>(v4817)
  t604 = extract<39:32>(v4817)
  t605 = extract<31:24>(v4817)
  t606 = extract<23:16>(v4817)
  t607 = extract<15:8>(v4817)
  t608 = extract<63:56>(v4085)
  t609 = extract<55:48>(v4085)
  t610 = extract<47:40>(v4085)
  t611 = extract<39:32>(v4085)
  t612 = extract<31:24>(v4085)
  t613 = extract<23:16>(v4085)
  t614 = extract<15:8>(v4085)
  t615 = extract<63:56>(v4741)
  t616 = extract<55:48>(v4741)
  t617 = extract<47:40>(v4741)
  t618 = extract<39:32>(v4741)
  t619 = extract<31:24>(v4741)
  t620 = extract<23:16>(v4741)
  t621 = extract<15:8>(v4741)
  t622 = (extract<31:0>(v4766) & 0x1)
  t623 = extract<63:56>(v4894)
  t624 = extract<55:48>(v4894)
  t625 = extract<47:40>(v4894)
  t626 = extract<39:32>(v4894)
  t627 = extract<31:24>(v4893)
  t628 = extract<23:16>(v4893)
  t629 = extract<15:8>(v4893)
  t630 = extract<63:56>(v4916)
  t631 = extract<55:48>(v4916)
  t632 = extract<47:40>(v4916)
  t633 = extract<39:32>(v4916)
  t634 = extract<31:24>(v4916)
  t635 = extract<23:16>(v4916)
  t636 = extract<15:8>(v4916)
  t637 = extract<63:56>(v5307)
  t638 = extract<55:48>(v5307)
  t639 = extract<47:40>(v5307)
  t640 = extract<39:32>(v5307)
  t641 = extract<31:24>(v5307)
  t642 = extract<23:16>(v5307)
  t643 = extract<15:8>(v5307)
  t644 = extract<31:0>(v2054)
  t645 = extract<31:0>(v2055)
  t646 = extract<63:56>(v5326)
  t647 = extract<55:48>(v5326)
  t648 = extract<47:40>(v5326)
  t649 = extract<39:32>(v5326)
  t650 = extract<31:0>(v2057)
  t651 = extract<63:56>(v5340)
  t652 = extract<55:48>(v5340)
  t653 = extract<47:40>(v5340)
  t654 = extract<39:32>(v5340)
  t655 = extract<63:56>(v5353)
  t656 = extract<55:48>(v5353)
  t657 = extract<47:40>(v5353)
  t658 = extract<39:32>(v5353)
  t659 = extract<31:24>(v5353)
  t660 = extract<23:16>(v5353)
  t661 = extract<15:8>(v5353)
  t662 = extract<63:56>(v5601)
  t663 = extract<55:48>(v5601)
  t664 = extract<47:40>(v5601)
  t665 = extract<39:32>(v5601)
  t666 = extract<31:24>(v5601)
  t667 = extract<23:16>(v5601)
  t668 = extract<15:8>(v5601)
  t669 = extract<63:56>(v6074)
  t670 = extract<55:48>(v6074)
  t671 = extract<47:40>(v6074)
  t672 = extract<39:32>(v6074)
  t673 = extract<31:24>(v6074)
  t674 = extract<23:16>(v6074)
  t675 = extract<15:8>(v6074)
  t676 = (extract<31:0>(v6162) & extract<31:0>(v6144))
  t677 = (v6164 | 0x1)
  t678 = extract<63:56>((v5353 - v6281))
  t679 = extract<55:48>((v5353 - v6281))
  t680 = extract<47:40>((v5353 - v6281))
  t681 = extract<39:32>((v5353 - v6281))
  t682 = extract<31:24>((v5353 - v6281))
  t683 = extract<23:16>((v5353 - v6281))
  t684 = extract<15:8>((v5353 - v6281))
  t685 = (v5353 - v6281)
  t686 = extract<31:0>(v6314)
  t687 = extract<63:56>(v6344)
  t688 = extract<55:48>(v6344)
  t689 = extract<47:40>(v6344)
  t690 = extract<39:32>(v6344)
  t691 = extract<31:24>(v6344)
  t692 = extract<23:16>(v6344)
  t693 = extract<15:8>(v6344)
  t694 = extract<63:56>(v6105)
  t695 = extract<55:48>(v6105)
  t696 = extract<47:40>(v6105)
  t697 = extract<39:32>(v6105)
  t698 = extract<31:24>(v6105)
  t699 = extract<23:16>(v6105)
  t700 = extract<15:8>(v6105)
  t701 = extract<63:56>(v6244)
  t702 = extract<55:48>(v6244)
  t703 = extract<47:40>(v6244)
  t704 = extract<39:32>(v6244)
  t705 = extract<31:24>(v6244)
  t706 = extract<23:16>(v6244)
  t707 = extract<15:8>(v6244)
  t708 = extract<63:56>(v6264)
  t709 = extract<55:48>(v6264)
  t710 = extract<47:40>(v6264)
  t711 = extract<39:32>(v6264)
  t712 = extract<31:24>(v6264)
  t713 = extract<23:16>(v6264)
  t714 = extract<15:8>(v6264)
  t715 = ((v6340 == 0) ? 0x1 : 0x0)
  t716 = zext<?>(v6428)
  t717 = (v6429 & v6327)
  t718 = (v6432 & v6172)
  t719 = extract<63:56>(v6459)
  t720 = extract<55:48>(v6459)
  t721 = extract<47:40>(v6459)
  t722 = extract<39:32>(v6459)
  t723 = extract<31:24>(v6459)
  t724 = extract<23:16>(v6459)
  t725 = extract<15:8>(v6459)
  t726 = (v5322 - 0x403f1e76)
  t727 = (v3429 | v3769)
  t728 = (v6545 * v6558)
  t729 = (v6566 + 0x403f1e76)
  t730 = (0xa3c8612b - v6580)
  t731 = (v6591 + v6580)
  t732 = (v4372 | v4893)
  t733 = (v5339 - v6604)
  t734 = (v6652 * v6642)
  t735 = -(v6604)
  t736 = (v6668 - v6661)
  t737 = (v6661 + v6604)
  t738 = (v6677 + 0x9d083b0f)
  t739 = extract<31:24>(v6686)
  t740 = extract<23:16>(v6686)
  t741 = extract<15:8>(v6686)
  t742 = (extract<31:0>(v6721) ^ extract<31:0>(v6743))
  t743 = (0xd8cae58d * v6765)
  t744 = (extract<31:0>(v6789) ^ extract<31:0>(v6811))
  t745 = (0xb1124e65 * v6818)
  t746 = (v6826 ^ v6773)
  t747 = (v6831 ^ 0xc63c772)
  t748 = (v6846 - 0x1)
  t749 = (v6854 + 0xf4341674)
  t750 = (v6863 * v6558)
  t751 = (v6872 + 0x1)
  t752 = (extract<31:0>(v6888) ^ extract<31:0>(v6910))
  t753 = (0xe971aea9 * v6964)
  t754 = (extract<31:0>(v6935) ^ extract<31:0>(v6957))
  t755 = (0x18bb9249 * v6977)
  t756 = (v6985 ^ v6972)
  t757 = (0x1b9d8fe0 - v6917)
  t758 = (v7005 + v6917)
  t759 = (v6990 ^ 0x31f74c34)
  t760 = (v7029 - v7020)
  t761 = (v7037 + 0x20b05896)
  t762 = (v7046 * v6642)
  t763 = (v7055 + v7020)
  t764 = (0x16294bac - v7060)
  t765 = extract<31:24>(v7060)
  t766 = extract<23:16>(v7060)
  t767 = extract<15:8>(v7060)
  t768 = extract<7:0>(v7060)
  t769 = (v5325 - 0x40455566)
  t770 = (v6642 * v7124)
  t771 = (v7133 + 0x40455566)
  t772 = (0x38700088 - v7138)
  t773 = extract<31:24>(v7138)
  t774 = extract<23:16>(v7138)
  t775 = extract<15:8>(v7138)
  t776 = extract<31:0>(v7207)
  t777 = (v7215 - extract<31:0>(v7189))
  t778 = (v7218 * v3769)
  t779 = (v7229 + extract<31:0>(v7189))
  t780 = (0x1 - v7234)
  t781 = (v7250 + v7234)
  t782 = extract<31:0>(v7282)
  t783 = (v7308 - v7263)
  t784 = (v7311 * v4372)
  t785 = extract<31:0>((v7264 + v7323))
  t786 = -(v7263)
  t787 = (v7330 - v7322)
  t788 = extract<31:0>((v7340 + v7300))
  t789 = (v7348 * v4893)
  t790 = (v7327 + v7353)
  t791 = (v7339 - v7353)
  t792 = (v7367 + 0x3adafdc5)
  t793 = extract<31:24>(v7358)
  t794 = extract<23:16>(v7358)
  t795 = extract<15:8>(v7358)
  t796 = extract<7:0>(v7358)
  t797 = (extract<31:0>(v7411) - extract<31:0>(v7404))
  t798 = (v7418 * v3769)
  t799 = (v7427 + extract<31:0>(v7404))
  t800 = (extract<31:0>(v7441) - v7432)
  t801 = (v7448 * v4372)
  t802 = (v7457 + v7432)
  t803 = (extract<31:0>(v7471) - v7462)
  t804 = (v7478 * v4893)
  t805 = extract<31:0>((v7463 + v7488))
  t806 = -(v7462)
  t807 = (v7495 - v7487)
  t808 = (v7504 + 0x9f8c78b5)
  t809 = extract<31:24>((v7463 + v7488))
  t810 = extract<23:16>((v7463 + v7488))
  t811 = extract<15:8>((v7463 + v7488))
  t812 = extract<63:56>(v7803)
  t813 = extract<55:48>(v7803)
  t814 = extract<47:40>(v7803)
  t815 = extract<39:32>(v7803)
  t816 = extract<31:24>(v7803)
  t817 = extract<23:16>(v7803)
  t818 = extract<15:8>(v7803)
  t819 = extract<63:56>(v7835)
  t820 = extract<55:48>(v7835)
  t821 = extract<47:40>(v7835)
  t822 = extract<39:32>(v7835)
  t823 = extract<31:24>(v7835)
  t824 = extract<23:16>(v7835)
  t825 = extract<15:8>(v7835)
  t826 = extract<63:56>(v7833)
  t827 = extract<55:48>(v7833)
  t828 = extract<47:40>(v7833)
  t829 = extract<39:32>(v7833)
  t830 = extract<31:24>(v7833)
  t831 = extract<23:16>(v7833)
  t832 = extract<15:8>(v7833)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b0bb7: mov rax, qword ptr [r12]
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

    // 0x141b55705: imul rbx, r10
    rbx = v2883;

    // 0x141b5570d: imul r15, r10
    r15 = v2912;

    // 0x141b55715: imul r11, r10
    r11 = v2941;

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

    // 0x141b55a0c: imul r12, rax
    r12 = v4077;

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

    // 0x141b55a58: and eax, r10d
    rax = t126;

    // 0x141b55a62: xor r9, rdx
    r9 = t127;

    // 0x141b55a71: xor rcx, r9
    rcx = t128;

    // 0x141b55a7b: sete sil
    rsi = t129;

    // 0x141b55a89: mov r9, rbx
    r9 = v3471;

    // 0x141b55a93: xor r9, r8
    r9 = t130;

    // 0x141b55a96: imul r9, r8
    r9 = t131;

    // 0x141b55a9a: mov rcx, r9
    rcx = v4251;

    // 0x141b55a9d: shr rcx, 0x3c
    rcx = t132;

    // 0x141b55aa1: mov r10, r9
    r10 = v4251;

    // 0x141b55aa4: shr r10, 0x20
    r10 = t133;

    // 0x141b55aa8: shr r10, cl
    r10 = t134;

    // 0x141b55aab: xor r10, r9
    r10 = t135;

    // 0x141b55aae: imul r10, r8
    r10 = t136;

    // 0x141b55ab2: xor r10, rdx
    r10 = t137;

    // 0x141b55abf: xor rcx, r10
    rcx = t138;

    // 0x141b55ace: sete cl
    rcx = t139;

    // 0x141b55ad1: and ecx, esi
    rcx = t140;

    // 0x141b55ad3: mov r9, rcx
    r9 = v4323;

    // 0x141b55ae0: mov r8, rbx
    r8 = v3471;

    // 0x141b55ae3: xor r8, rsi
    r8 = t141;

    // 0x141b55ae6: imul r8, rsi
    r8 = t142;

    // 0x141b55aea: mov rcx, r8
    rcx = v4343;

    // 0x141b55aed: shr rcx, 0x3c
    rcx = t143;

    // 0x141b55af1: mov r10, r8
    r10 = v4343;

    // 0x141b55af4: shr r10, 0x20
    r10 = t144;

    // 0x141b55af8: shr r10, cl
    r10 = t145;

    // 0x141b55afb: and r9d, eax
    r9 = t146;

    // 0x141b55afe: mov rbx, r9
    rbx = v4373;

    // 0x141b55b05: xor r10, r8
    r10 = t147;

    // 0x141b55b08: imul r10, rsi
    r10 = t148;

    // 0x141b55b0c: xor r10, rdx
    r10 = t149;

    // 0x141b55b16: mov rdx, r10
    rdx = v4404;

    // 0x141b55b19: sub rdx, rdi
    rdx = t150;

    // 0x141b55b1c: sub rdx, r12
    rdx = t151;

    // 0x141b55b1f: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x141b55b30: mov r9, rax
    r9 = v4440;

    // 0x141b55b33: xor r9, r8
    r9 = t152;

    // 0x141b55b36: imul r9, r8
    r9 = t153;

    // 0x141b55b3a: mov rcx, r9
    rcx = v4453;

    // 0x141b55b3d: shr rcx, 0x3c
    rcx = t154;

    // 0x141b55b41: mov rsi, r9
    rsi = v4453;

    // 0x141b55b44: shr rsi, 0x20
    rsi = t155;

    // 0x141b55b48: shr rsi, cl
    rsi = t156;

    // 0x141b55b55: add rcx, rdx
    rcx = t157;

    // 0x141b55b58: mov r14, rcx
    r14 = v4484;

    // 0x141b55b5b: xor rsi, r9
    rsi = t158;

    // 0x141b55b5e: imul rsi, r8
    rsi = t159;

    // 0x141b55b6c: mov r9, rax
    r9 = v4440;

    // 0x141b55b6f: xor r9, r8
    r9 = t160;

    // 0x141b55b72: imul r9, r8
    r9 = t161;

    // 0x141b55b76: mov rcx, r9
    rcx = v4516;

    // 0x141b55b79: shr rcx, 0x3c
    rcx = t162;

    // 0x141b55b7d: mov rdx, r9
    rdx = v4516;

    // 0x141b55b80: shr rdx, 0x20
    rdx = t163;

    // 0x141b55b84: shr rdx, cl
    rdx = t164;

    // 0x141b55b87: xor rdx, r9
    rdx = t165;

    // 0x141b55b8a: imul rdx, r8
    rdx = t166;

    // 0x141b55b8e: xor rsi, rdx
    rsi = t167;

    // 0x141b55b9b: mov r11, rax
    r11 = v4440;

    // 0x141b55b9e: xor r11, r9
    r11 = t168;

    // 0x141b55ba1: imul r11, r9
    r11 = t169;

    // 0x141b55ba5: mov rcx, r11
    rcx = v4574;

    // 0x141b55ba8: shr rcx, 0x3c
    rcx = t170;

    // 0x141b55bac: mov r8, r11
    r8 = v4574;

    // 0x141b55baf: shr r8, 0x20
    r8 = t171;

    // 0x141b55bb3: shr r8, cl
    r8 = t172;

    // 0x141b55bc0: xor rcx, rsi
    rcx = t173;

    // 0x141b55bc3: mov r10, rcx
    r10 = v4605;

    // 0x141b55bcd: xor r8, r11
    r8 = t174;

    // 0x141b55bd0: imul r8, r9
    r8 = t175;

    // 0x141b55bd4: xor r8, rdx
    r8 = t176;

    // 0x141b55be1: mov r9, rax
    r9 = v4440;

    // 0x141b55be4: xor r9, rsi
    r9 = t177;

    // 0x141b55be7: imul r9, rsi
    r9 = t178;

    // 0x141b55beb: mov rcx, r9
    rcx = v4654;

    // 0x141b55bee: shr rcx, 0x3c
    rcx = t179;

    // 0x141b55bf2: mov r11, r9
    r11 = v4654;

    // 0x141b55bf5: shr r11, 0x20
    r11 = t180;

    // 0x141b55bf9: shr r11, cl
    r11 = t181;

    // 0x141b55c06: xor rcx, r8
    rcx = t182;

    // 0x141b55c10: xor r11, r9
    r11 = t183;

    // 0x141b55c13: imul r11, rsi
    r11 = t184;

    // 0x141b55c17: xor r11, rdx
    r11 = t185;

    // 0x141b55c24: xor rsi, r11
    rsi = t186;

    // 0x141b55c2e: imul r14, rbx
    r14 = t187;

    // 0x141b55c32: or rcx, r10
    rcx = t188;

    // 0x141b55c38: or rcx, rsi
    rcx = t189;

    // 0x141b55c3b: sete r9b
    r9 = t190;

    // 0x141b55c49: xor rax, rsi
    rax = t191;

    // 0x141b55c4c: imul rax, rsi
    rax = t192;

    // 0x141b55c50: mov rcx, rax
    rcx = v4777;

    // 0x141b55c53: shr rcx, 0x3c
    rcx = t193;

    // 0x141b55c57: mov r8, rax
    r8 = v4777;

    // 0x141b55c5a: shr r8, 0x20
    r8 = t194;

    // 0x141b55c5e: shr r8, cl
    r8 = t195;

    // 0x141b55c61: xor r8, rax
    r8 = t196;

    // 0x141b55c64: imul r8, rsi
    r8 = t197;

    // 0x141b55c68: xor r8, rdx
    r8 = t198;

    // 0x141b55c72: mov rax, r8
    rax = v4817;

    // 0x141b55c75: sub rax, rdi
    rax = t199;

    // 0x141b55c7f: sub rax, r12
    rax = t200;

    // 0x141b55c89: sub rax, r14
    rax = t201;

    // 0x141b55c96: add r8, rax
    r8 = t202;

    // 0x141b55c99: and r9d, r15d
    r9 = t203;

    // 0x141b55ca0: imul r8, r9
    r8 = t204;

    // 0x141b55ca4: lea rax, [r12 + r14]
    rax = t205;

    // 0x141b55caf: add rax, rdi
    rax = t206;

    // 0x141b55cb2: add rax, r8
    rax = t207;

    // 0x141b55cbf: sub r10, rax
    r10 = t208;

    // 0x141b55cc2: mov rbx, r13
    rbx = v2792;

    // 0x141b55cc5: mov r12, qword ptr [r13 + 0xf0]
    r12 = v2406;

    // 0x141b55cd6: mov r11, r12
    r11 = v4957;

    // 0x141b55cd9: xor r11, rdx
    r11 = v4959;

    // 0x141b55ce0: mov rcx, r11
    rcx = v4970;

    // 0x141b55ce7: mov rax, r11
    rax = v4970;

    // 0x141b55cfe: mov r14, r12
    r14 = v4957;

    // 0x141b55d01: xor r14, r11
    r14 = v5006;

    // 0x141b55d08: mov rcx, r14
    rcx = v5017;

    // 0x141b55d0f: mov r15, r14
    r15 = v5017;

    // 0x141b55d24: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2842;

    // 0x141b55d34: imul r10, rcx
    r10 = v4947;

    // 0x141b55d5d: mov r11, r12
    r11 = v4957;

    // 0x141b55d60: xor r11, rdx
    r11 = v5122;

    // 0x141b55d67: mov rcx, r11
    rcx = v5133;

    // 0x141b55d6e: mov r14, r11
    r14 = v5133;

    // 0x141b55da5: mov r11, r12
    r11 = v4957;

    // 0x141b55da8: xor r11, rdx
    r11 = v5213;

    // 0x141b55daf: mov rcx, r11
    rcx = v5224;

    // 0x141b55db6: mov r14, r11
    r14 = v5224;

    // 0x141b55dde: mov r9, qword ptr [rbx]
    r9 = v2710;

    // 0x141b55de5: mov r14, qword ptr [rbx + 8]
    r14 = v2048;

    // 0x141b55de9: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141b55df8: mov r15d, dword ptr [rbx + 0x50]
    r15 = t209;

    // 0x141b55dfc: mov ecx, dword ptr [rbx + 0x100]
    rcx = t210;

    // 0x141b55e06: mov ecx, dword ptr [rbx + 0x120]
    rcx = t211;

    // 0x141b55e10: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x141b55e22: mov r11, qword ptr [rbp - 0x20]
    r11 = v3145;

    // 0x141b55e2a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3160;

    // 0x141b55e44: mov rsi, rcx
    rsi = v5414;

    // 0x141b55e55: mov r13, r12
    r13 = v4957;

    // 0x141b55e58: xor r13, r11
    r13 = v5434;

    // 0x141b55e5f: mov rcx, r13
    rcx = v5445;

    // 0x141b55e66: mov rbx, r13
    rbx = v5445;

    // 0x141b55e81: mov rax, rbx
    rax = v5485;

    // 0x141b55e84: sub rax, rdi
    rax = t212;

    // 0x141b55e87: sub rax, qword ptr [rbp - 0xa8]
    rax = t213;

    // 0x141b55e8e: sub rax, qword ptr [rbp - 0xb0]
    rax = t214;

    // 0x141b55e95: sub rax, r8
    rax = t215;

    // 0x141b55e98: sub rax, r10
    rax = t216;

    // 0x141b55ea5: add rcx, rax
    rcx = t217;

    // 0x141b55ea8: add rdi, r9
    rdi = t218;

    // 0x141b55eab: add rdi, qword ptr [rbp - 0xb8]
    rdi = t219;

    // 0x141b55eb2: add rdi, r8
    rdi = t220;

    // 0x141b55eb5: add rdi, r10
    rdi = t221;

    // 0x141b55ec2: add rax, rdi
    rax = t222;

    // 0x141b55ec9: add rax, rcx
    rax = v5589;

    // 0x141b55ef8: mov r8, rdx
    r8 = v5320;

    // 0x141b55eff: mov rdi, rdx
    rdi = v5320;

    // 0x141b55f1e: mov rax, qword ptr [rbp - 0x128]
    rax = v2962;

    // 0x141b55f25: mov r10, qword ptr [rbp - 0x118]
    r10 = v3175;

    // 0x141b55f5a: mov r10, rdx
    r10 = v5320;

    // 0x141b55fbd: mov rcx, qword ptr [rbp - 8]
    rcx = v2809;

    // 0x141b55fcf: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5414;

    // 0x141b55fd3: or rdx, rsi
    rdx = v6009;

    // 0x141b55fd6: sub r14, rax
    r14 = t223;

    // 0x141b55fdd: add r14, rax
    r14 = v5975;

    // 0x141b55fe3: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5307;

    // 0x141b55fea: sub r10, rdx
    r10 = v6040;

    // 0x141b55fed: mov rdi, rsi
    rdi = v6009;

    // 0x141b55ff0: mov r9, rsi
    r9 = v6009;

    // 0x141b55ff3: or rdi, qword ptr [rbp - 0x80]
    rdi = v5072;

    // 0x141b55ff7: mov rax, rdi
    rax = v6054;

    // 0x141b55ffa: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4062;

    // 0x141b56001: mov r8, qword ptr [rbp - 0x38]
    r8 = v4894;

    // 0x141b56005: or r8, qword ptr [rbp - 0x30]
    r8 = t224;

    // 0x141b56009: or rax, r8
    rax = t225;

    // 0x141b5600c: mov r11, r8
    r11 = v6074;

    // 0x141b56013: imul rax, r10
    rax = t226;

    // 0x141b56017: add rax, rdx
    rax = v6101;

    // 0x141b5601a: mov r8, qword ptr [rbp - 0x120]
    r8 = v3407;

    // 0x141b56021: or r8, qword ptr [rbp - 0x138]
    r8 = t227;

    // 0x141b56028: sub r12, r15
    r12 = t228;

    // 0x141b5602d: or r8, qword ptr [rbp - 0x150]
    r8 = t229;

    // 0x141b56034: setne dl
    rdx = t230;

    // 0x141b5603a: mov r10, qword ptr [rbp - 0x100]
    r10 = v3749;

    // 0x141b56041: or r10, qword ptr [rbp - 0x108]
    r10 = t231;

    // 0x141b56048: setne r8b
    r8 = t232;

    // 0x141b5604c: and r8d, edx
    r8 = t233;

    // 0x141b5604f: or r8d, esi
    r8 = t234;

    // 0x141b56052: mov rdx, r8
    rdx = v6173;

    // 0x141b56055: imul rdx, r12
    rdx = t235;

    // 0x141b56059: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5340;

    // 0x141b5605d: sub rsi, r15
    rsi = t236;

    // 0x141b56060: sub rsi, rdx
    rsi = t237;

    // 0x141b56063: sub r12, rdx
    r12 = t238;

    // 0x141b56066: add rdx, r15
    rdx = t239;

    // 0x141b56069: imul rsi, r11
    rsi = t240;

    // 0x141b5606d: add rdx, rsi
    rdx = t241;

    // 0x141b56070: sub r12, rsi
    r12 = t242;

    // 0x141b56073: imul r12, rdi
    r12 = v6232;

    // 0x141b56077: add r12, rdx
    r12 = t243;

    // 0x141b56084: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3450;

    // 0x141b5608b: imul rdx, rsi
    rdx = t244;

    // 0x141b56093: add rdx, rsi
    rdx = v6254;

    // 0x141b56096: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4723;

    // 0x141b5609d: or r10, qword ptr [rbp - 0xd8]
    r10 = t245;

    // 0x141b560a4: mov r9, qword ptr [rbp - 0x58]
    r9 = v5326;

    // 0x141b560ae: or r10, qword ptr [rbp - 0xe0]
    r10 = t246;

    // 0x141b560b5: setne sil
    rsi = t247;

    // 0x141b560b9: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4300;

    // 0x141b560c0: or r10, qword ptr [rbp - 0xf8]
    r10 = t248;

    // 0x141b560cb: or esi, r11d
    rsi = t249;

    // 0x141b560ce: or r10, qword ptr [rbp - 0xf0]
    r10 = t250;

    // 0x141b560d5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4955;

    // 0x141b560dc: mov r13, qword ptr [rbp - 0x20]
    r13 = v5601;

    // 0x141b560f9: setne al
    rax = t251;

    // 0x141b56108: or cl, al
    rcx = t252;

    // 0x141b5610a: movzx eax, cl
    rax = t253;

    // 0x141b5610d: and eax, esi
    rax = t254;

    // 0x141b5610f: and eax, r8d
    rax = t255;

    // 0x141b56112: or rax, rdi
    rax = t256;

    // 0x141b56115: imul rax, qword ptr [rbp - 0x10]
    rax = t257;

    // 0x141b5611a: add rax, r9
    rax = t258;

    // 0x141b5611d: mov rdi, r10
    rdi = v6342;

    // 0x141b5612a: mov rsi, qword ptr [rbp - 8]
    rsi = v2809;

    // 0x141b56148: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2796;

    // 0x141b56155: mov rax, qword ptr [rbp - 0x78]
    rax = v5292;

    // 0x141b5616e: sub r15d, r9d
    r15 = t259;

    // 0x141b56171: mov rax, qword ptr [rbp - 0x90]
    rax = v3430;

    // 0x141b56178: mov r10d, eax
    r10 = t48;

    // 0x141b5617b: or r10d, dword ptr [rbp - 0x88]
    r10 = t260;

    // 0x141b56182: imul r15d, r10d
    r15 = t261;

    // 0x141b5618c: add r15d, r9d
    r15 = t262;

    // 0x141b56192: sub ecx, r15d
    rcx = t263;

    // 0x141b56195: imul ecx, eax
    rcx = t263;

    // 0x141b56198: add ecx, r15d
    rcx = t264;

    // 0x141b561ac: mov rax, qword ptr [rbp - 0x30]
    rax = v4373;

    // 0x141b561b0: mov esi, eax
    rsi = t146;

    // 0x141b561b2: or esi, dword ptr [rbp - 0x38]
    rsi = t265;

    // 0x141b561b5: mov rax, qword ptr [rbp - 0x60]
    rax = v5340;

    // 0x141b561b9: sub eax, ecx
    rax = t266;

    // 0x141b561bb: imul eax, esi
    rax = t267;

    // 0x141b561be: mov r11d, ecx
    r11 = t264;

    // 0x141b561c1: neg r11d
    r11 = t268;

    // 0x141b561c4: sub r11d, eax
    r11 = t269;

    // 0x141b561c7: add eax, ecx
    rax = t270;

    // 0x141b561c9: add r11d, 0x9d083b0f
    r11 = t271;

    // 0x141b561de: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3471;

    // 0x141b561e5: mov r15, rdx
    r15 = v6710;

    // 0x141b561e8: xor r15, r14
    r15 = t272;

    // 0x141b561eb: imul r15, r14
    r15 = t273;

    // 0x141b561ef: mov rcx, r15
    rcx = v6721;

    // 0x141b561f2: shr rcx, 0x3c
    rcx = t274;

    // 0x141b561f6: mov r12, r15
    r12 = v6721;

    // 0x141b561f9: shr r12, 0x20
    r12 = t275;

    // 0x141b561fd: shr r12, cl
    r12 = t276;

    // 0x141b56200: add eax, r11d
    rax = t270;

    // 0x141b56209: xor r15d, r12d
    r15 = t277;

    // 0x141b5620c: imul r14d, r15d
    r14 = t278;

    // 0x141b5621a: mov r15, rdx
    r15 = v6710;

    // 0x141b5621d: xor r15, r11
    r15 = t279;

    // 0x141b56220: imul r15, r11
    r15 = t280;

    // 0x141b56224: mov rcx, r15
    rcx = v6789;

    // 0x141b56227: shr rcx, 0x3c
    rcx = t281;

    // 0x141b5622b: mov r12, r15
    r12 = v6789;

    // 0x141b5622e: shr r12, 0x20
    r12 = t282;

    // 0x141b56232: shr r12, cl
    r12 = t283;

    // 0x141b56235: xor r15d, r12d
    r15 = t284;

    // 0x141b56238: imul r11d, r15d
    r11 = t285;

    // 0x141b5623c: xor r11d, r14d
    r11 = t286;

    // 0x141b56243: xor r11d, 0xc63c772
    r11 = t287;

    // 0x141b5624a: sub r11d, r9d
    r11 = t288;

    // 0x141b5624d: add r11d, 0xf4341674
    r11 = t289;

    // 0x141b56254: imul r11d, r10d
    r11 = t290;

    // 0x141b56262: mov r14, rdx
    r14 = v6710;

    // 0x141b56265: xor r14, r10
    r14 = t291;

    // 0x141b56268: imul r14, r10
    r14 = t292;

    // 0x141b5626c: mov rcx, r14
    rcx = v6888;

    // 0x141b5626f: shr rcx, 0x3c
    rcx = t293;

    // 0x141b56273: mov r15, r14
    r15 = v6888;

    // 0x141b56276: shr r15, 0x20
    r15 = t294;

    // 0x141b5627a: shr r15, cl
    r15 = t295;

    // 0x141b5627d: add r11d, r9d
    r11 = t296;

    // 0x141b5628a: xor rdx, r9
    rdx = t297;

    // 0x141b5628d: imul rdx, r9
    rdx = t298;

    // 0x141b56291: mov rcx, rdx
    rcx = v6935;

    // 0x141b56294: shr rcx, 0x3c
    rcx = t299;

    // 0x141b56298: mov r12, rdx
    r12 = v6935;

    // 0x141b5629b: shr r12, 0x20
    r12 = t300;

    // 0x141b5629f: shr r12, cl
    r12 = t301;

    // 0x141b562a2: xor r14d, r15d
    r14 = t302;

    // 0x141b562a5: imul r10d, r14d
    r10 = t303;

    // 0x141b562a9: xor edx, r12d
    rdx = t304;

    // 0x141b562ac: imul r9d, edx
    r9 = t305;

    // 0x141b562b0: xor r9d, r10d
    r9 = t306;

    // 0x141b562b7: sub r8d, r11d
    r8 = t307;

    // 0x141b562be: imul r8d, r10d
    r8 = t307;

    // 0x141b562c2: add r8d, r11d
    r8 = t308;

    // 0x141b562c5: xor r9d, 0x31f74c34
    r9 = t309;

    // 0x141b562cc: sub r9d, r8d
    r9 = t310;

    // 0x141b562cf: add r9d, 0x20b05896
    r9 = t311;

    // 0x141b562d6: imul r9d, esi
    r9 = t312;

    // 0x141b562da: add r9d, r8d
    r9 = t313;

    // 0x141b562e2: sub ecx, r9d
    rcx = t314;

    // 0x141b562e9: add ecx, r9d
    rcx = t313;

    // 0x141b562ec: mov r12, rdi
    r12 = v6467;

    // 0x141b562f5: or ebx, esi
    rbx = t265;

    // 0x141b562f7: mov rdx, qword ptr [rbp - 8]
    rdx = v6522;

    // 0x141b56310: mov rax, qword ptr [rbp - 0x58]
    rax = v5326;

    // 0x141b56314: sub eax, edi
    rax = t315;

    // 0x141b56316: imul ebx, eax
    rbx = t316;

    // 0x141b56319: add ebx, edi
    rbx = t317;

    // 0x141b56320: sub ecx, ebx
    rcx = t318;

    // 0x141b56326: add ecx, ebx
    rcx = t317;

    // 0x141b5633a: mov rax, rdx
    rax = v7108;

    // 0x141b56340: add r8, qword ptr [rbp - 0x168]
    r8 = t319;

    // 0x141b56354: add rcx, qword ptr [rbp - 0x160]
    rcx = t320;

    // 0x141b5635b: mov edx, ecx
    rdx = t321;

    // 0x141b5635d: sub edx, r8d
    rdx = t322;

    // 0x141b56360: mov r9, qword ptr [rbp - 0x88]
    r9 = v3770;

    // 0x141b56367: imul edx, r9d
    rdx = t323;

    // 0x141b5636b: add edx, r8d
    rdx = t324;

    // 0x141b56372: sub edi, edx
    rdi = t325;

    // 0x141b56374: imul edi, r10d
    rdi = t325;

    // 0x141b56378: add edi, edx
    rdi = t326;

    // 0x141b56387: add rdx, qword ptr [rbp - 0x158]
    rdx = t327;

    // 0x141b5639b: add rsi, qword ptr [rbp - 0x130]
    rsi = t328;

    // 0x141b563a2: mov eax, edx
    rax = t329;

    // 0x141b563a4: sub eax, edi
    rax = t330;

    // 0x141b563a6: mov r10, qword ptr [rbp - 0x30]
    r10 = v4373;

    // 0x141b563aa: imul eax, r10d
    rax = t331;

    // 0x141b563ae: lea ebx, [rdi + rax]
    rbx = t332;

    // 0x141b563b1: neg edi
    rdi = t333;

    // 0x141b563b3: sub edi, eax
    rdi = t334;

    // 0x141b563b5: lea eax, [rdi + rsi]
    rax = t335;

    // 0x141b563b8: mov r11, qword ptr [rbp - 0x38]
    r11 = v4894;

    // 0x141b563bc: imul eax, r11d
    rax = t336;

    // 0x141b563c0: add ebx, eax
    rbx = t337;

    // 0x141b563c2: sub edi, eax
    rdi = t338;

    // 0x141b563c4: add edi, 0x3adafdc5
    rdi = t339;

    // 0x141b563ce: add edi, ebx
    rdi = t337;

    // 0x141b563d8: shr r8, 0x20
    r8 = t340;

    // 0x141b563dc: shr rcx, 0x20
    rcx = t341;

    // 0x141b563e0: sub ecx, r8d
    rcx = t342;

    // 0x141b563e3: imul ecx, r9d
    rcx = t343;

    // 0x141b563e7: add ecx, r8d
    rcx = t344;

    // 0x141b563ea: shr rdx, 0x20
    rdx = t345;

    // 0x141b563ee: sub edx, ecx
    rdx = t346;

    // 0x141b563f0: imul edx, r10d
    rdx = t347;

    // 0x141b563f4: add edx, ecx
    rdx = t348;

    // 0x141b563f6: shr rsi, 0x20
    rsi = t349;

    // 0x141b563fa: sub esi, edx
    rsi = t350;

    // 0x141b563fc: imul esi, r11d
    rsi = t351;

    // 0x141b56400: lea eax, [rdx + rsi]
    rax = t352;

    // 0x141b56403: neg edx
    rdx = t353;

    // 0x141b56405: sub edx, esi
    rdx = t354;

    // 0x141b56407: add edx, 0x9f8c78b5
    rdx = t355;

    // 0x141b56411: add edx, eax
    rdx = t352;

    // 0x141b5643a: mov rax, qword ptr [rbp - 0x90]
    rax = v3430;

    // 0x141b56441: imul rdx, rax
    rdx = t356;

    // 0x141b56463: add rcx, rdx
    rcx = t357;

    // 0x141b56466: imul rcx, r9
    rcx = t358;

    // 0x141b5646a: sub rdx, rcx
    rdx = t359;

    // 0x141b56477: add rsi, rdx
    rsi = t360;

    // 0x141b5647a: imul rsi, qword ptr [rbp - 0x68]
    rsi = v7609;

    // 0x141b56489: imul rax, rdi
    rax = t361;

    // 0x141b5648d: sub rdx, rsi
    rdx = t362;

    // 0x141b56490: add rdi, rdx
    rdi = t363;

    // 0x141b56493: imul rdi, qword ptr [rbp - 0x28]
    rdi = t364;

    // 0x141b56498: sub rdx, rdi
    rdx = t365;

    // 0x141b564a5: add r8, rdx
    r8 = t366;

    // 0x141b564a8: imul r8, qword ptr [rbp - 0x80]
    r8 = v7657;

    // 0x141b564ad: sub rdx, r8
    rdx = t367;

    // 0x141b564ba: add r9, rdx
    r9 = t368;

    // 0x141b564c2: add rax, qword ptr [rbp - 0x98]
    rax = t369;

    // 0x141b564c9: add rax, rcx
    rax = t370;

    // 0x141b564cc: add rax, rsi
    rax = t371;

    // 0x141b564cf: add rax, rdi
    rax = t372;

    // 0x141b564d2: add rax, r8
    rax = t373;

    // 0x141b564d5: add rax, r9
    rax = v7723;

    // 0x141b564e2: add rcx, rax
    rcx = t374;

    // 0x141b564e5: add rcx, qword ptr [rbp - 0x20]
    rcx = t375;

    // 0x141b564f0: pop rbp
    rbp = v2057;

    // 0x1403a5be3: mov rsp, r12
    rsp = v7092;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6030;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6105;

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
    rax = v6244;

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
    rbx = v6264;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6459;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400cb87f: mov rsi, rcx
    rsi = v7783;

    // 0x1400cb896: mov rdx, rcx
    rdx = v7783;

    // 0x1400cb89d: mov rbx, rdx
    rbx = v7913;

    // 0x1400cb8a4: mov rcx, rdx
    rcx = v7913;

    // 0x1400cb8b5: xor rbx, rsi
    rbx = 0x47e7fa3186cdd909;

    // 0x1400cb8c3: neg rdi
    rdi = 0xf4fb5b1d29de3e97;

    // 0x1400cb913: xor rdx, rax
    rdx = 0x149dd1eec31980c1;

    // 0x1400cb91d: xor r8d, 0x6df3b34b
    r8 = 0x2bdaf16f;

    // 0x1400cb92e: imul rax, rbx
    rax = 0xa84f624e8f4060ea;

    // 0x1400cb939: sub r9, rax
    r9 = 0x7f6bb8f620b6942b;

    // 0x1400cb93c: xor ecx, ecx
    rcx = 0x0;

    // 0x1400cb93e: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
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
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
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
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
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

    // 0x1403b71bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b0bc8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b0bd9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b55595: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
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
    *(bytes<0>*)<sym> = 0x131cae52f8ea0777;

    // 0x141b555e0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x131cae52f8ea0778;

    // 0x141b55676: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0xc;
    *(uint8_t*)0x7fff001fed09 = 0xb8;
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
    *(uint8_t*)0x7fff001fed19 = 0x2;
    *(uint64_t*)0x7fff001fed18 = v3175;

    // 0x141b55723: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t460;
    *(uint8_t*)0x7fff001fecce = t461;
    *(uint8_t*)0x7fff001feccd = t462;
    *(uint8_t*)0x7fff001feccc = t463;
    *(uint8_t*)0x7fff001feccb = t464;
    *(uint8_t*)0x7fff001fecca = t465;
    *(uint8_t*)0x7fff001fecc9 = t466;
    *(uint64_t*)0x7fff001fecc8 = v3190;

    // 0x141b55749: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t467;
    *(uint8_t*)0x7fff001fece6 = t468;
    *(uint8_t*)0x7fff001fece5 = t469;
    *(uint8_t*)0x7fff001fece4 = t470;
    *(uint8_t*)0x7fff001fece3 = t471;
    *(uint8_t*)0x7fff001fece2 = t472;
    *(uint8_t*)0x7fff001fece1 = t473;
    *(uint64_t*)0x7fff001fece0 = v3234;

    // 0x141b55792: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t474;
    *(uint8_t*)0x7fff001fecfe = t475;
    *(uint8_t*)0x7fff001fecfd = t476;
    *(uint8_t*)0x7fff001fecfc = t477;
    *(uint8_t*)0x7fff001fecfb = t478;
    *(uint8_t*)0x7fff001fecfa = t479;
    *(uint8_t*)0x7fff001fecf9 = t480;
    *(uint64_t*)0x7fff001fecf8 = v3321;

    // 0x141b557be: and edi, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x141b557d7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t482;
    *(uint8_t*)0x7fff001fed16 = t483;
    *(uint8_t*)0x7fff001fed15 = t484;
    *(uint8_t*)0x7fff001fed14 = t485;
    *(uint8_t*)0x7fff001fed13 = t486;
    *(uint8_t*)0x7fff001fed12 = t487;
    *(uint8_t*)0x7fff001fed11 = t488;
    *(uint64_t*)0x7fff001fed10 = v3407;

    // 0x141b557e6: and ecx, edi
    *(bytes<0>*)<sym> = t489;

    // 0x141b557eb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t490;
    *(uint8_t*)0x7fff001feda6 = t491;
    *(uint8_t*)0x7fff001feda5 = t492;
    *(uint8_t*)0x7fff001feda4 = t493;
    *(uint8_t*)0x7fff001feda3 = t494;
    *(uint8_t*)0x7fff001feda2 = t495;
    *(uint8_t*)0x7fff001feda1 = t496;
    *(uint64_t*)0x7fff001feda0 = v3430;

    // 0x141b557fa: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t497;
    *(uint8_t*)0x7fff001fecf6 = t498;
    *(uint8_t*)0x7fff001fecf5 = t499;
    *(uint8_t*)0x7fff001fecf4 = t500;
    *(uint8_t*)0x7fff001fecf3 = t501;
    *(uint8_t*)0x7fff001fecf2 = t502;
    *(uint8_t*)0x7fff001fecf1 = t503;
    *(uint64_t*)0x7fff001fecf0 = v3450;

    // 0x141b55801: movzx ecx, cl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x141b558ee: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t506;
    *(uint8_t*)0x7fff001fed2e = t507;
    *(uint8_t*)0x7fff001fed2d = t508;
    *(uint8_t*)0x7fff001fed2c = t509;
    *(uint8_t*)0x7fff001fed2b = t510;
    *(uint8_t*)0x7fff001fed2a = t511;
    *(uint8_t*)0x7fff001fed29 = t512;
    *(uint64_t*)0x7fff001fed28 = v3720;

    // 0x141b55903: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t513;
    *(uint8_t*)0x7fff001fed36 = t514;
    *(uint8_t*)0x7fff001fed35 = t515;
    *(uint8_t*)0x7fff001fed34 = t516;
    *(uint8_t*)0x7fff001fed33 = t517;
    *(uint8_t*)0x7fff001fed32 = t518;
    *(uint8_t*)0x7fff001fed31 = t519;
    *(uint64_t*)0x7fff001fed30 = v3749;

    // 0x141b5590d: and edi, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x141b55912: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t521;
    *(uint8_t*)0x7fff001fedae = t522;
    *(uint8_t*)0x7fff001fedad = t523;
    *(uint8_t*)0x7fff001fedac = t524;
    *(uint8_t*)0x7fff001fedab = t525;
    *(uint8_t*)0x7fff001fedaa = t526;
    *(uint8_t*)0x7fff001feda9 = t527;
    *(uint64_t*)0x7fff001feda8 = v3770;

    // 0x141b55948: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t528;
    *(uint8_t*)0x7fff001fecd6 = t529;
    *(uint8_t*)0x7fff001fecd5 = t530;
    *(uint8_t*)0x7fff001fecd4 = t531;
    *(uint8_t*)0x7fff001fecd3 = t532;
    *(uint8_t*)0x7fff001fecd2 = t533;
    *(uint8_t*)0x7fff001fecd1 = t534;
    *(uint64_t*)0x7fff001fecd0 = v3841;

    // 0x141b55972: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2f0ebc5f2784f1fd;

    // 0x141b55978: mov dword ptr [rbp - 0x4c], edx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x141b55987: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2f0ebc5f2784f1fe;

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
    *(uint8_t*)0x7fff001fed3f = t535;
    *(uint8_t*)0x7fff001fed3e = t536;
    *(uint8_t*)0x7fff001fed3d = t537;
    *(uint8_t*)0x7fff001fed3c = t538;
    *(uint8_t*)0x7fff001fed3b = t539;
    *(uint8_t*)0x7fff001fed3a = t540;
    *(uint8_t*)0x7fff001fed39 = t541;
    *(uint64_t*)0x7fff001fed38 = v4105;

    // 0x141b55a58: and eax, r10d
    *(bytes<0>*)<sym> = t542;

    // 0x141b55a5e: mov dword ptr [rbp - 0x48], r10d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x141b55a74: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t543;
    *(uint8_t*)0x7fff001fed46 = t544;
    *(uint8_t*)0x7fff001fed45 = t545;
    *(uint8_t*)0x7fff001fed44 = t546;
    *(uint8_t*)0x7fff001fed43 = t547;
    *(uint8_t*)0x7fff001fed42 = t548;
    *(uint8_t*)0x7fff001fed41 = t549;
    *(uint64_t*)0x7fff001fed40 = v4209;

    // 0x141b55a8c: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = t550;
    *(uint8_t*)0x7fff001fecee = t551;
    *(uint8_t*)0x7fff001feced = t552;
    *(uint8_t*)0x7fff001fecec = t553;
    *(uint8_t*)0x7fff001feceb = t554;
    *(uint8_t*)0x7fff001fecea = t555;
    *(uint8_t*)0x7fff001fece9 = t556;
    *(uint64_t*)0x7fff001fece8 = v3471;

    // 0x141b55ac2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t557;
    *(uint8_t*)0x7fff001fed4e = t558;
    *(uint8_t*)0x7fff001fed4d = t559;
    *(uint8_t*)0x7fff001fed4c = t560;
    *(uint8_t*)0x7fff001fed4b = t561;
    *(uint8_t*)0x7fff001fed4a = t562;
    *(uint8_t*)0x7fff001fed49 = t563;
    *(uint64_t*)0x7fff001fed48 = v4300;

    // 0x141b55ad1: and ecx, esi
    *(bytes<0>*)<sym> = t564;

    // 0x141b55afb: and r9d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x141b55b01: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t566;
    *(uint8_t*)0x7fff001fee06 = t567;
    *(uint8_t*)0x7fff001fee05 = t568;
    *(uint8_t*)0x7fff001fee04 = t569;
    *(uint8_t*)0x7fff001fee03 = t570;
    *(uint8_t*)0x7fff001fee02 = t571;
    *(uint8_t*)0x7fff001fee01 = t572;
    *(uint64_t*)0x7fff001fee00 = v4373;

    // 0x141b55b0f: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t573;
    *(uint8_t*)0x7fff001fecde = t574;
    *(uint8_t*)0x7fff001fecdd = t575;
    *(uint8_t*)0x7fff001fecdc = t576;
    *(uint8_t*)0x7fff001fecdb = t577;
    *(uint8_t*)0x7fff001fecda = t578;
    *(uint8_t*)0x7fff001fecd9 = t579;
    *(uint64_t*)0x7fff001fecd8 = v4404;

    // 0x141b55bc6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t580;
    *(uint8_t*)0x7fff001fed5e = t581;
    *(uint8_t*)0x7fff001fed5d = t582;
    *(uint8_t*)0x7fff001fed5c = t583;
    *(uint8_t*)0x7fff001fed5b = t584;
    *(uint8_t*)0x7fff001fed5a = t585;
    *(uint8_t*)0x7fff001fed59 = t586;
    *(uint64_t*)0x7fff001fed58 = v4605;

    // 0x141b55c09: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t587;
    *(uint8_t*)0x7fff001fed56 = t588;
    *(uint8_t*)0x7fff001fed55 = t589;
    *(uint8_t*)0x7fff001fed54 = t590;
    *(uint8_t*)0x7fff001fed53 = t591;
    *(uint8_t*)0x7fff001fed52 = t592;
    *(uint8_t*)0x7fff001fed51 = t593;
    *(uint64_t*)0x7fff001fed50 = v4685;

    // 0x141b55c27: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t594;
    *(uint8_t*)0x7fff001fed66 = t595;
    *(uint8_t*)0x7fff001fed65 = t596;
    *(uint8_t*)0x7fff001fed64 = t597;
    *(uint8_t*)0x7fff001fed63 = t598;
    *(uint8_t*)0x7fff001fed62 = t599;
    *(uint8_t*)0x7fff001fed61 = t600;
    *(uint64_t*)0x7fff001fed60 = v4723;

    // 0x141b55c6b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t601;
    *(uint8_t*)0x7fff001fed06 = t602;
    *(uint8_t*)0x7fff001fed05 = t603;
    *(uint8_t*)0x7fff001fed04 = t604;
    *(uint8_t*)0x7fff001fed03 = t605;
    *(uint8_t*)0x7fff001fed02 = t606;
    *(uint8_t*)0x7fff001fed01 = t607;
    *(uint64_t*)0x7fff001fed00 = v4817;

    // 0x141b55c78: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = t608;
    *(uint8_t*)0x7fff001fed8e = t609;
    *(uint8_t*)0x7fff001fed8d = t610;
    *(uint8_t*)0x7fff001fed8c = t611;
    *(uint8_t*)0x7fff001fed8b = t612;
    *(uint8_t*)0x7fff001fed8a = t613;
    *(uint8_t*)0x7fff001fed89 = t614;
    *(uint64_t*)0x7fff001fed88 = v4085;

    // 0x141b55c82: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t615;
    *(uint8_t*)0x7fff001fed86 = t616;
    *(uint8_t*)0x7fff001fed85 = t617;
    *(uint8_t*)0x7fff001fed84 = t618;
    *(uint8_t*)0x7fff001fed83 = t619;
    *(uint8_t*)0x7fff001fed82 = t620;
    *(uint8_t*)0x7fff001fed81 = t621;
    *(uint64_t*)0x7fff001fed80 = v4741;

    // 0x141b55c99: and r9d, r15d
    *(bytes<0>*)<sym> = t622;

    // 0x141b55c9c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t623;
    *(uint8_t*)0x7fff001fedfe = t624;
    *(uint8_t*)0x7fff001fedfd = t625;
    *(uint8_t*)0x7fff001fedfc = t626;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = v4894;

    // 0x141b55ca8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t630;
    *(uint8_t*)0x7fff001fed7e = t631;
    *(uint8_t*)0x7fff001fed7d = t632;
    *(uint8_t*)0x7fff001fed7c = t633;
    *(uint8_t*)0x7fff001fed7b = t634;
    *(uint8_t*)0x7fff001fed7a = t635;
    *(uint8_t*)0x7fff001fed79 = t636;
    *(uint64_t*)0x7fff001fed78 = v4916;

    // 0x141b55d30: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5072;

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
    *(uint64_t*)0x7fff001fed68 = v4955;

    // 0x141b55de1: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x21;
    *(uint8_t*)0x7fff001fedbe = 0xda;
    *(uint8_t*)0x7fff001fedbd = 0x75;
    *(uint8_t*)0x7fff001fedbc = 0x74;
    *(uint8_t*)0x7fff001fedbb = 0x27;
    *(uint8_t*)0x7fff001fedba = 0xf6;
    *(uint8_t*)0x7fff001fedb9 = 0x41;
    *(uint64_t*)0x7fff001fedb8 = v5292;

    // 0x141b55ded: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t637;
    *(uint8_t*)0x7fff001fed76 = t638;
    *(uint8_t*)0x7fff001fed75 = t639;
    *(uint8_t*)0x7fff001fed74 = t640;
    *(uint8_t*)0x7fff001fed73 = t641;
    *(uint8_t*)0x7fff001fed72 = t642;
    *(uint8_t*)0x7fff001fed71 = t643;
    *(uint64_t*)0x7fff001fed70 = v5307;

    // 0x141b55df8: mov r15d, dword ptr [rbx + 0x50]
    *(bytes<0>*)<sym> = t644;

    // 0x141b55dfc: mov ecx, dword ptr [rbx + 0x100]
    *(bytes<0>*)<sym> = t645;

    // 0x141b55e02: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t646;
    *(uint8_t*)0x7fff001fedde = t647;
    *(uint8_t*)0x7fff001feddd = t648;
    *(uint8_t*)0x7fff001feddc = t649;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v5326;

    // 0x141b55e06: mov ecx, dword ptr [rbx + 0x120]
    *(bytes<0>*)<sym> = t650;

    // 0x141b55e0c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t651;
    *(uint8_t*)0x7fff001fedd6 = t652;
    *(uint8_t*)0x7fff001fedd5 = t653;
    *(uint8_t*)0x7fff001fedd4 = t654;
    *(uint8_t*)0x7fff001fedd3 = t436;
    *(uint8_t*)0x7fff001fedd2 = t437;
    *(uint8_t*)0x7fff001fedd1 = t438;
    *(uint64_t*)0x7fff001fedd0 = v5340;

    // 0x141b55e17: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t655;
    *(uint8_t*)0x7fff001fee26 = t656;
    *(uint8_t*)0x7fff001fee25 = t657;
    *(uint8_t*)0x7fff001fee24 = t658;
    *(uint8_t*)0x7fff001fee23 = t659;
    *(uint8_t*)0x7fff001fee22 = t660;
    *(uint8_t*)0x7fff001fee21 = t661;
    *(uint64_t*)0x7fff001fee20 = v5353;

    // 0x141b55e26: mov qword ptr [r11 + rcx], r12
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v4957;

    // 0x141b55e2e: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x60;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x4;
    *(uint64_t*)0x7fff001ff068 = v5320;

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
    *(uint64_t*)0x7fff001fee18 = v5414;

    // 0x141b55e7a: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0xcc;
    *(uint8_t*)0x7fff001fed26 = 0x38;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0xa9;
    *(uint8_t*)0x7fff001fed23 = 0x76;
    *(uint8_t*)0x7fff001fed22 = 0x15;
    *(uint8_t*)0x7fff001fed21 = 0x80;
    *(uint64_t*)0x7fff001fed20 = v5485;

    // 0x141b55ecc: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v5601;

    // 0x141b55f0f: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x400;

    // 0x141b55f18: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b55f33: mov qword ptr [r10 + r11], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
    *(uint64_t*)0x7fff001ff008 = v5734;

    // 0x141b55f6d: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x300000;

    // 0x141b55f7d: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x300000;

    // 0x141b55f89: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0xffe00000;

    // 0x141b5600f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t669;
    *(uint8_t*)0x7fff001fee0e = t670;
    *(uint8_t*)0x7fff001fee0d = t671;
    *(uint8_t*)0x7fff001fee0c = t672;
    *(uint8_t*)0x7fff001fee0b = t673;
    *(uint8_t*)0x7fff001fee0a = t674;
    *(uint8_t*)0x7fff001fee09 = t675;
    *(uint64_t*)0x7fff001fee08 = v6074;

    // 0x141b5604c: and r8d, edx
    *(bytes<0>*)<sym> = t676;

    // 0x141b5604f: or r8d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x141b560a8: sub qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t678;
    *(uint8_t*)0x7fff001fee26 = t679;
    *(uint8_t*)0x7fff001fee25 = t680;
    *(uint8_t*)0x7fff001fee24 = t681;
    *(uint8_t*)0x7fff001fee23 = t682;
    *(uint8_t*)0x7fff001fee22 = t683;
    *(uint8_t*)0x7fff001fee21 = t684;
    *(uint64_t*)0x7fff001fee20 = t685;

    // 0x141b560cb: or esi, r11d
    *(bytes<0>*)<sym> = t686;

    // 0x141b560e0: mov qword ptr [r10], r13
    *(uint8_t*)0x7fff001fee47 = t687;
    *(uint8_t*)0x7fff001fee46 = t688;
    *(uint8_t*)0x7fff001fee45 = t689;
    *(uint8_t*)0x7fff001fee44 = t690;
    *(uint8_t*)0x7fff001fee43 = t691;
    *(uint8_t*)0x7fff001fee42 = t692;
    *(uint8_t*)0x7fff001fee41 = t693;
    *(uint64_t*)0x7fff001fee40 = v6344;

    // 0x141b560e3: mov qword ptr [r10 + 8], r14
    *(uint8_t*)0x7fff001fee4f = 0x52;
    *(uint8_t*)0x7fff001fee4e = 0x96;
    *(uint8_t*)0x7fff001fee4d = 0x4c;
    *(uint8_t*)0x7fff001fee4c = 0x9e;
    *(uint8_t*)0x7fff001fee4b = 0xe9;
    *(uint8_t*)0x7fff001fee4a = 0x99;
    *(uint8_t*)0x7fff001fee49 = 0xd5;
    *(uint64_t*)0x7fff001fee48 = v6030;

    // 0x141b560e7: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t694;
    *(uint8_t*)0x7fff001fee76 = t695;
    *(uint8_t*)0x7fff001fee75 = t696;
    *(uint8_t*)0x7fff001fee74 = t697;
    *(uint8_t*)0x7fff001fee73 = t698;
    *(uint8_t*)0x7fff001fee72 = t699;
    *(uint8_t*)0x7fff001fee71 = t700;
    *(uint64_t*)0x7fff001fee70 = v6105;

    // 0x141b560eb: mov qword ptr [r10 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t701;
    *(uint8_t*)0x7fff001fef36 = t702;
    *(uint8_t*)0x7fff001fef35 = t703;
    *(uint8_t*)0x7fff001fef34 = t704;
    *(uint8_t*)0x7fff001fef33 = t705;
    *(uint8_t*)0x7fff001fef32 = t706;
    *(uint8_t*)0x7fff001fef31 = t707;
    *(uint64_t*)0x7fff001fef30 = v6244;

    // 0x141b560f2: mov qword ptr [r10 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t708;
    *(uint8_t*)0x7fff001fef96 = t709;
    *(uint8_t*)0x7fff001fef95 = t710;
    *(uint8_t*)0x7fff001fef94 = t711;
    *(uint8_t*)0x7fff001fef93 = t712;
    *(uint8_t*)0x7fff001fef92 = t713;
    *(uint8_t*)0x7fff001fef91 = t714;
    *(uint64_t*)0x7fff001fef90 = v6264;

    // 0x141b5610a: movzx eax, cl
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x141b5610d: and eax, esi
    *(bytes<0>*)<sym> = t717;

    // 0x141b5610f: and eax, r8d
    *(bytes<0>*)<sym> = t718;

    // 0x141b56120: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t719;
    *(uint8_t*)0x7fff001fefb6 = t720;
    *(uint8_t*)0x7fff001fefb5 = t721;
    *(uint8_t*)0x7fff001fefb4 = t722;
    *(uint8_t*)0x7fff001fefb3 = t723;
    *(uint8_t*)0x7fff001fefb2 = t724;
    *(uint8_t*)0x7fff001fefb1 = t725;
    *(uint64_t*)0x7fff001fefb0 = v6459;

    // 0x141b5615c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x21;
    *(uint8_t*)0x7fff001fee2e = 0xda;
    *(uint8_t*)0x7fff001fee2d = 0x75;
    *(uint8_t*)0x7fff001fee2c = 0x75;
    *(uint8_t*)0x7fff001fee2b = 0x67;
    *(uint8_t*)0x7fff001fee2a = 0xf6;
    *(uint8_t*)0x7fff001fee29 = 0x7f;
    *(uint64_t*)0x7fff001fee28 = v6522;

    // 0x141b5616e: sub r15d, r9d
    *(bytes<0>*)<sym> = t726;

    // 0x141b5617b: or r10d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t727;

    // 0x141b56182: imul r15d, r10d
    *(bytes<0>*)<sym> = t728;

    // 0x141b56189: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x141b5618c: add r15d, r9d
    *(bytes<0>*)<sym> = t729;

    // 0x141b56192: sub ecx, r15d
    *(bytes<0>*)<sym> = t730;

    // 0x141b56198: add ecx, r15d
    *(bytes<0>*)<sym> = t731;

    // 0x141b561b2: or esi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t732;

    // 0x141b561b9: sub eax, ecx
    *(bytes<0>*)<sym> = t733;

    // 0x141b561bb: imul eax, esi
    *(bytes<0>*)<sym> = t734;

    // 0x141b561c1: neg r11d
    *(bytes<0>*)<sym> = t735;

    // 0x141b561c4: sub r11d, eax
    *(bytes<0>*)<sym> = t736;

    // 0x141b561c7: add eax, ecx
    *(bytes<0>*)<sym> = t737;

    // 0x141b561c9: add r11d, 0x9d083b0f
    *(bytes<0>*)<sym> = t738;

    // 0x141b56203: mov dword ptr [rdi + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t739;
    *(uint8_t*)0x7fff001fefda = t740;
    *(uint8_t*)0x7fff001fefd9 = t741;
    *(uint32_t*)0x7fff001fefd8 = v6686;

    // 0x141b56209: xor r15d, r12d
    *(bytes<0>*)<sym> = t742;

    // 0x141b5620c: imul r14d, r15d
    *(bytes<0>*)<sym> = t743;

    // 0x141b56235: xor r15d, r12d
    *(bytes<0>*)<sym> = t744;

    // 0x141b56238: imul r11d, r15d
    *(bytes<0>*)<sym> = t745;

    // 0x141b5623c: xor r11d, r14d
    *(bytes<0>*)<sym> = t746;

    // 0x141b56243: xor r11d, 0xc63c772
    *(bytes<0>*)<sym> = t747;

    // 0x141b5624a: sub r11d, r9d
    *(bytes<0>*)<sym> = t748;

    // 0x141b5624d: add r11d, 0xf4341674
    *(bytes<0>*)<sym> = t749;

    // 0x141b56254: imul r11d, r10d
    *(bytes<0>*)<sym> = t750;

    // 0x141b5627d: add r11d, r9d
    *(bytes<0>*)<sym> = t751;

    // 0x141b562a2: xor r14d, r15d
    *(bytes<0>*)<sym> = t752;

    // 0x141b562a5: imul r10d, r14d
    *(bytes<0>*)<sym> = t753;

    // 0x141b562a9: xor edx, r12d
    *(bytes<0>*)<sym> = t754;

    // 0x141b562ac: imul r9d, edx
    *(bytes<0>*)<sym> = t755;

    // 0x141b562b0: xor r9d, r10d
    *(bytes<0>*)<sym> = t756;

    // 0x141b562b7: sub r8d, r11d
    *(bytes<0>*)<sym> = t757;

    // 0x141b562c2: add r8d, r11d
    *(bytes<0>*)<sym> = t758;

    // 0x141b562c5: xor r9d, 0x31f74c34
    *(bytes<0>*)<sym> = t759;

    // 0x141b562cc: sub r9d, r8d
    *(bytes<0>*)<sym> = t760;

    // 0x141b562cf: add r9d, 0x20b05896
    *(bytes<0>*)<sym> = t761;

    // 0x141b562d6: imul r9d, esi
    *(bytes<0>*)<sym> = t762;

    // 0x141b562da: add r9d, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x141b562e2: sub ecx, r9d
    *(bytes<0>*)<sym> = t764;

    // 0x141b562ef: mov dword ptr [rdi + 0x19c], ecx
    *(uint8_t*)0x7fff001fefdf = t765;
    *(uint8_t*)0x7fff001fefde = t766;
    *(uint8_t*)0x7fff001fefdd = t767;
    *(uint8_t*)0x7fff001fefdc = t768;
    *(uint32_t*)0x7fff001fefdc = v7060;

    // 0x141b56314: sub eax, edi
    *(bytes<0>*)<sym> = t769;

    // 0x141b56316: imul ebx, eax
    *(bytes<0>*)<sym> = t770;

    // 0x141b56319: add ebx, edi
    *(bytes<0>*)<sym> = t771;

    // 0x141b56320: sub ecx, ebx
    *(bytes<0>*)<sym> = t772;

    // 0x141b56328: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t773;
    *(uint8_t*)0x7fff001fefe2 = t774;
    *(uint8_t*)0x7fff001fefe1 = t775;
    *(uint32_t*)0x7fff001fefe0 = v7138;

    // 0x141b5635b: mov edx, ecx
    *(bytes<0>*)<sym> = t776;

    // 0x141b5635d: sub edx, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x141b56367: imul edx, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x141b5636b: add edx, r8d
    *(bytes<0>*)<sym> = t779;

    // 0x141b56372: sub edi, edx
    *(bytes<0>*)<sym> = t780;

    // 0x141b56378: add edi, edx
    *(bytes<0>*)<sym> = t781;

    // 0x141b563a2: mov eax, edx
    *(bytes<0>*)<sym> = t782;

    // 0x141b563a4: sub eax, edi
    *(bytes<0>*)<sym> = t783;

    // 0x141b563aa: imul eax, r10d
    *(bytes<0>*)<sym> = t784;

    // 0x141b563ae: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t785;

    // 0x141b563b1: neg edi
    *(bytes<0>*)<sym> = t786;

    // 0x141b563b3: sub edi, eax
    *(bytes<0>*)<sym> = t787;

    // 0x141b563b5: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t788;

    // 0x141b563bc: imul eax, r11d
    *(bytes<0>*)<sym> = t789;

    // 0x141b563c0: add ebx, eax
    *(bytes<0>*)<sym> = t790;

    // 0x141b563c2: sub edi, eax
    *(bytes<0>*)<sym> = t791;

    // 0x141b563c4: add edi, 0x3adafdc5
    *(bytes<0>*)<sym> = t792;

    // 0x141b563d0: mov dword ptr [r12 + 0x1a4], edi
    *(uint8_t*)0x7fff001fefe7 = t793;
    *(uint8_t*)0x7fff001fefe6 = t794;
    *(uint8_t*)0x7fff001fefe5 = t795;
    *(uint8_t*)0x7fff001fefe4 = t796;
    *(uint32_t*)0x7fff001fefe4 = v7358;

    // 0x141b563e0: sub ecx, r8d
    *(bytes<0>*)<sym> = t797;

    // 0x141b563e3: imul ecx, r9d
    *(bytes<0>*)<sym> = t798;

    // 0x141b563e7: add ecx, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x141b563ee: sub edx, ecx
    *(bytes<0>*)<sym> = t800;

    // 0x141b563f0: imul edx, r10d
    *(bytes<0>*)<sym> = t801;

    // 0x141b563f4: add edx, ecx
    *(bytes<0>*)<sym> = t802;

    // 0x141b563fa: sub esi, edx
    *(bytes<0>*)<sym> = t803;

    // 0x141b563fc: imul esi, r11d
    *(bytes<0>*)<sym> = t804;

    // 0x141b56400: lea eax, [rdx + rsi]
    *(bytes<0>*)<sym> = t805;

    // 0x141b56403: neg edx
    *(bytes<0>*)<sym> = t806;

    // 0x141b56405: sub edx, esi
    *(bytes<0>*)<sym> = t807;

    // 0x141b56407: add edx, 0x9f8c78b5
    *(bytes<0>*)<sym> = t808;

    // 0x141b56413: mov dword ptr [r12 + 0x1a8], edx
    *(uint8_t*)0x7fff001fefeb = t809;
    *(uint8_t*)0x7fff001fefea = t810;
    *(uint8_t*)0x7fff001fefe9 = t811;
    *(uint32_t*)0x7fff001fefe8 = v7492;

    // 0x141b56445: mov dword ptr [r12 + 0x1ac], 0x1859dbf
    *(uint32_t*)0x7fff001fefec = 0x1859dbf;

    // 0x141b56451: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7551;

    // 0x1403a5be6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x5b;
    *(uint64_t*)0x7fff001fee38 = 0x1403a5beb;

    // 0x1403a5bf3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x5b;
    *(uint64_t*)0x7fff001feff8 = 0x1403a5bf7;

    // 0x1400cb878: push rsi
    *(uint8_t*)0x7fff001feff7 = t812;
    *(uint8_t*)0x7fff001feff6 = t813;
    *(uint8_t*)0x7fff001feff5 = t814;
    *(uint8_t*)0x7fff001feff4 = t815;
    *(uint8_t*)0x7fff001feff3 = t816;
    *(uint8_t*)0x7fff001feff2 = t817;
    *(uint8_t*)0x7fff001feff1 = t818;
    *(uint64_t*)0x7fff001feff0 = v7803;

    // 0x1400cb879: push rdi
    *(uint8_t*)0x7fff001fefef = t819;
    *(uint8_t*)0x7fff001fefee = t820;
    *(uint8_t*)0x7fff001fefed = t821;
    *(uint8_t*)0x7fff001fefec = t822;
    *(uint8_t*)0x7fff001fefeb = t823;
    *(uint8_t*)0x7fff001fefea = t824;
    *(uint8_t*)0x7fff001fefe9 = t825;
    *(uint64_t*)0x7fff001fefe8 = v7835;

    // 0x1400cb87a: push rbx
    *(uint8_t*)0x7fff001fefe7 = t826;
    *(uint8_t*)0x7fff001fefe6 = t827;
    *(uint8_t*)0x7fff001fefe5 = t828;
    *(uint8_t*)0x7fff001fefe4 = t829;
    *(uint8_t*)0x7fff001fefe3 = t830;
    *(uint8_t*)0x7fff001fefe2 = t831;
    *(uint8_t*)0x7fff001fefe1 = t832;
    *(uint64_t*)0x7fff001fefe0 = v7833;

    // 0x1400cb8c6: cmp dword ptr [rax + rdi], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cb8ef: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cb93e: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xb9;
    *(uint64_t*)0x7fff001fefb8 = 0x1400cb941;

    // 0x7f6bb8f620b6ab0f: add byte ptr [rax], al
    *(uint8_t*)0xa84f624e8f4060ea = 0x1e;
```
