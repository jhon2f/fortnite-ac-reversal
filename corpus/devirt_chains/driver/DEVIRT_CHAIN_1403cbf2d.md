# Devirtualized pseudocode — chain driver_1403cbf2d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cbf2d` |
| seed | `0xd10480e1defd6051` |
| insns_emulated | `3229` |
| expected_insns | `704` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x133e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 684 |
| raw mem_writes | 5836 |
| stmts after lifting | 1678 |
| constant-only writes before fold | 833 |
| constant-only writes after fold  | 833 |
| byte-stores coalesced | 85 |
| stmts killed by DCE | 320 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.73 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x52414d44
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1340
```

## CSE common sub-expressions

```
    t1 = (v2948 & v2946)
    t2 = (v2959 >> 0x25)
    t3 = (v3017 & v3015)
    t4 = (v2813 >> 0x20)
    t5 = (v3089 & v2946)
    t6 = (v3122 >> 0x21)
    t7 = zext<?>(v3167)
    t8 = (v3091 & v2946)
    t9 = (v3204 << 0x21)
   t10 = (v3221 ^ v3219)
   t11 = (v3223 * v3219)
   t12 = (v3234 >> 0x3c)
   t13 = (v3243 >> 0x20)
   t14 = (v3245 >> (zext<64>(extract<7:0>(v3236)) & 0x3f))
   t15 = (v3212 | v3176)
   t16 = (v3252 ^ v3230)
   t17 = (v3277 * v3219)
   t18 = (v3290 ^ v3288)
   t19 = (v3292 * v3288)
   t20 = (v3303 >> 0x3c)
   t21 = (v3312 >> 0x20)
   t22 = (v3314 >> (zext<64>(extract<7:0>(v3305)) & 0x3f))
   t23 = (v3321 ^ v3299)
   t24 = (v3328 * v3288)
   t25 = (v3335 ^ v3284)
   t26 = (v3346 + v3339)
   t27 = (v3358 ^ v3356)
   t28 = (v3360 * v3356)
   t29 = (v3371 >> 0x3c)
   t30 = (v3380 >> 0x20)
   t31 = (v3382 >> (zext<64>(extract<7:0>(v3373)) & 0x3f))
   t32 = (v3389 ^ v3367)
   t33 = (v3396 * v3356)
   t34 = (v3403 ^ v3284)
   t35 = (v3416 ^ v3414)
   t36 = (v3418 * v3414)
   t37 = (v3429 >> 0x3c)
   t38 = (v3438 >> 0x20)
   t39 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t40 = (v3454 ^ v3407)
   t41 = (v3447 ^ v3425)
   t42 = (v3463 * v3414)
   t43 = (v3470 ^ v3284)
   t44 = (v3481 ^ v3474)
   t45 = (v3483 | v3456)
   t46 = concat(0x0, ((v3502 == 1) ? 0x1 : 0x0))
   t47 = (v3183 ^ v3506)
   t48 = (v3508 * v3506)
   t49 = (v3519 >> 0x3c)
   t50 = (v3528 >> 0x20)
   t51 = (v3530 >> (zext<64>(extract<7:0>(v3521)) & 0x3f))
   t52 = (v3537 ^ v3515)
   t53 = (v3544 * v3506)
   t54 = (v3551 ^ v3284)
   t55 = concat(0x0, ((v3577 == 1) ? 0x1 : 0x0))
   t56 = (v3585 ^ v3583)
   t57 = (v3587 * v3583)
   t58 = (v3598 >> 0x3c)
   t59 = (v3607 >> 0x20)
   t60 = (v3609 >> (zext<64>(extract<7:0>(v3600)) & 0x3f))
   t61 = zext<?>(v3623)
   t62 = (v3624 * v3348)
   t63 = (v3616 ^ v3594)
   t64 = (v3635 * v3583)
   t65 = (v3648 ^ v3646)
   t66 = (v3650 * v3646)
   t67 = (v3661 >> 0x3c)
   t68 = (v3670 >> 0x20)
   t69 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t70 = (v3679 ^ v3657)
   t71 = (v3686 * v3646)
   t72 = (v3642 ^ v3693)
   t73 = (v3706 ^ v3704)
   t74 = (v3708 * v3704)
   t75 = (v3719 >> 0x3c)
   t76 = (v3728 >> 0x20)
   t77 = (v3730 >> (zext<64>(extract<7:0>(v3721)) & 0x3f))
   t78 = (v3744 ^ v3697)
   t79 = (v3737 ^ v3715)
   t80 = (v3766 * v3704)
   t81 = (v3773 ^ v3693)
   t82 = (v3786 ^ v3784)
   t83 = (v3788 * v3784)
   t84 = (v3799 >> 0x3c)
   t85 = (v3808 >> 0x20)
   t86 = (v3810 >> (zext<64>(extract<7:0>(v3801)) & 0x3f))
   t87 = (v3824 ^ v3777)
   t88 = (v3817 ^ v3795)
   t89 = (v3846 * v3784)
   t90 = (v3853 ^ v3693)
   t91 = (v3864 ^ v3857)
   t92 = (v3906 - v3631)
   t93 = (v3908 + 0xafbef)
   t94 = (v3928 | v3753)
   t95 = (v3930 | v3873)
   t96 = concat(0x0, ((v3942 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v3948)
   t98 = (v3971 ^ v3969)
   t99 = (v3973 * v3969)
  t100 = (v3984 >> 0x3c)
  t101 = (v3993 >> 0x20)
  t102 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
  t103 = (v4002 ^ v3980)
  t104 = (v4009 * v3969)
  t105 = (v4016 ^ v3693)
  t106 = (v3924 + v3631)
  t107 = (v4020 - v4027)
  t108 = (v4043 + v4035)
  t109 = (v4045 * v3956)
  t110 = (v4059 ^ v4057)
  t111 = (v4061 * v4057)
  t112 = (v4072 >> 0x3c)
  t113 = (v4081 >> 0x20)
  t114 = (v4083 >> (zext<64>(extract<7:0>(v4074)) & 0x3f))
  t115 = (v4053 + v4027)
  t116 = (v4090 ^ v4068)
  t117 = (v4105 * v4057)
  t118 = (v4118 ^ v4116)
  t119 = (v4120 * v4116)
  t120 = (v4131 >> 0x3c)
  t121 = (v4140 >> 0x20)
  t122 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
  t123 = (v4149 ^ v4127)
  t124 = (v4156 * v4116)
  t125 = (v4112 ^ v4163)
  t126 = (v4174 ^ v4167)
  t127 = (v4185 ^ v4183)
  t128 = (v4187 * v4183)
  t129 = (v4198 >> 0x3c)
  t130 = (v4207 >> 0x20)
  t131 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
  t132 = (v4216 ^ v4194)
  t133 = (v4223 * v4183)
  t134 = (v4230 ^ v4163)
  t135 = (v4243 ^ v4241)
  t136 = (v4245 * v4241)
  t137 = (v4256 >> 0x3c)
  t138 = (v4265 >> 0x20)
  t139 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
  t140 = (v4281 ^ v4234)
  t141 = (v4283 | v4176)
  t142 = (v4274 ^ v4252)
  t143 = (v4297 * v4241)
  t144 = (v4304 ^ v4163)
  t145 = (v4315 ^ v4308)
  t146 = (v4333 - v4097)
  t147 = (v4317 | v4290)
  t148 = concat(0x0, ((v4372 == 1) ? 0x1 : 0x0))
  t149 = (v3579 ^ v4394)
  t150 = (v4396 * v4394)
  t151 = (v4407 >> 0x3c)
  t152 = (v4416 >> 0x20)
  t153 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
  t154 = (v4425 ^ v4403)
  t155 = (v4432 * v4394)
  t156 = (v4439 ^ v4163)
  t157 = (v4461 - v4097)
  t158 = (v4479 + v4471)
  t159 = (v4520 ^ v4518)
  t160 = (v4522 * v4518)
  t161 = (v4533 >> 0x3c)
  t162 = (v4542 >> 0x20)
  t163 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
  t164 = (v4551 ^ v4529)
  t165 = (v4567 ^ v4565)
  t166 = (v4569 * v4565)
  t167 = (v4580 >> 0x3c)
  t168 = (v4589 >> 0x20)
  t169 = (v4591 >> (zext<64>(extract<7:0>(v4582)) & 0x3f))
  t170 = (v4558 * v4518)
  t171 = (v4598 ^ v4576)
  t172 = (v4609 * v4565)
  t173 = (v4605 ^ v4616)
  t174 = (v4629 ^ v4627)
  t175 = (v4631 * v4627)
  t176 = (v4642 >> 0x3c)
  t177 = (v4651 >> 0x20)
  t178 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
  t179 = (v4667 ^ v4620)
  t180 = (v4660 ^ v4638)
  t181 = (v4676 * v4627)
  t182 = (v4683 ^ v4616)
  t183 = (v4694 ^ v4687)
  t184 = (v4696 | v4669)
  t185 = (v4712 ^ v4710)
  t186 = (v4725 * v4710)
  t187 = (v4736 >> 0x3c)
  t188 = (v4745 >> 0x20)
  t189 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
  t190 = (v4754 ^ v4732)
  t191 = (v4761 * v4710)
  t192 = (v4768 ^ v4616)
  t193 = (v4779 ^ v4772)
  t194 = (v4809 - v4801)
  t195 = (v4781 | v4703)
  t196 = concat(0x0, ((v4848 == 1) ? 0x1 : 0x0))
  t197 = (v4516 ^ v4852)
  t198 = (v4854 * v4852)
  t199 = (v4865 >> 0x3c)
  t200 = (v4874 >> 0x20)
  t201 = (v4876 >> (zext<64>(extract<7:0>(v4867)) & 0x3f))
  t202 = (v4883 ^ v4861)
  t203 = (v4897 * v4852)
  t204 = (v4904 ^ v4616)
  t205 = (v4915 - v4097)
  t206 = (v4949 + v4941)
  t207 = (v4801 + v4961)
  t208 = (v4990 + v4982)
  t209 = -(v5077)
  t210 = (v5089 | v3888)
  t211 = (v5081 * v5091)
  t212 = (v5077 + v5109)
  t213 = concat(extract<63:8>(v5017), 0x0)
  t214 = concat(extract<63:8>(v5017), 0x1)
  t215 = concat(extract<63:8>(v5017), 0x40)
  t216 = (v5413 - v5113)
  t217 = -(v5439)
  t218 = -(v5322)
  t219 = (v5480 * v5488)
  t220 = (v5496 - v5322)
  t221 = (v5500 - v5490)
  t222 = (v5322 + v5520)
  t223 = -(v5520)
  t224 = (v5556 - v5049)
  t225 = (v5566 + v5558)
  t226 = (v5576 | v3826)
  t227 = (v5578 | v3746)
  t228 = concat(extract<63:8>(v5470), ((v5603 == 0) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v5470), (((v5603 == 0) ? 0x1 : 0x0) & 0xac))
  t230 = zext<?>(v5666)
  t231 = (v5678 * v5568)
  t232 = (v5714 * v5488)
  t233 = (v5734 - v5722)
  t234 = -(v5754)
  t235 = (v5819 - v5826)
  t236 = (v5836 + v5828)
  t237 = (v5838 * v5488)
  t238 = (v5864 - v5808)
  t239 = (v5857 * v5866)
  t240 = (v5874 + v5808)
  t241 = (v5899 - v5826)
  t242 = (v5903 - v5846)
  t243 = (v5826 + v5923)
  t244 = -(v5923)
  t245 = (v5970 + v4443)
  t246 = (v6054 + v4908)
  t247 = (v6125 * v3949)
  t248 = (v6119 - v6133)
  t249 = (v6145 + v6137)
  t250 = (v6169 + v6167)
  t251 = (v6183 + v6133)
  t252 = (v6215 + v6207)
  t253 = (v6217 + v5605)
  t254 = extract<63:56>(v2048)
  t255 = extract<55:48>(v2048)
  t256 = extract<47:40>(v2048)
  t257 = extract<39:32>(v2048)
  t258 = extract<31:24>(v2048)
  t259 = extract<23:16>(v2048)
  t260 = extract<15:8>(v2048)
  t261 = extract<63:56>(v2050)
  t262 = extract<55:48>(v2050)
  t263 = extract<47:40>(v2050)
  t264 = extract<39:32>(v2050)
  t265 = extract<31:24>(v2050)
  t266 = extract<23:16>(v2050)
  t267 = extract<15:8>(v2050)
  t268 = extract<63:56>(v2054)
  t269 = extract<55:48>(v2054)
  t270 = extract<47:40>(v2054)
  t271 = extract<39:32>(v2054)
  t272 = extract<31:24>(v2054)
  t273 = extract<23:16>(v2054)
  t274 = extract<15:8>(v2054)
  t275 = extract<63:56>(v2058)
  t276 = extract<55:48>(v2058)
  t277 = extract<47:40>(v2058)
  t278 = extract<39:32>(v2058)
  t279 = extract<31:24>(v2058)
  t280 = extract<23:16>(v2058)
  t281 = extract<15:8>(v2058)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2051)
  t290 = extract<55:48>(v2051)
  t291 = extract<47:40>(v2051)
  t292 = extract<39:32>(v2051)
  t293 = extract<31:24>(v2051)
  t294 = extract<23:16>(v2051)
  t295 = extract<15:8>(v2051)
  t296 = extract<63:56>(v2053)
  t297 = extract<55:48>(v2053)
  t298 = extract<47:40>(v2053)
  t299 = extract<39:32>(v2053)
  t300 = extract<31:24>(v2053)
  t301 = extract<23:16>(v2053)
  t302 = extract<15:8>(v2053)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2057)
  t311 = extract<55:48>(v2057)
  t312 = extract<47:40>(v2057)
  t313 = extract<39:32>(v2057)
  t314 = extract<31:24>(v2057)
  t315 = extract<23:16>(v2057)
  t316 = extract<15:8>(v2057)
  t317 = extract<63:56>(v2403)
  t318 = extract<55:48>(v2403)
  t319 = extract<47:40>(v2403)
  t320 = extract<39:32>(v2403)
  t321 = extract<31:24>(v2403)
  t322 = extract<23:16>(v2403)
  t323 = extract<15:8>(v2403)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2049)
  t332 = extract<55:48>(v2049)
  t333 = extract<47:40>(v2049)
  t334 = extract<39:32>(v2049)
  t335 = extract<31:24>(v2049)
  t336 = extract<23:16>(v2049)
  t337 = extract<15:8>(v2049)
  t338 = extract<63:56>(v2957)
  t339 = extract<55:48>(v2957)
  t340 = extract<47:40>(v2957)
  t341 = extract<39:32>(v2957)
  t342 = extract<31:24>(v2957)
  t343 = extract<23:16>(v2957)
  t344 = extract<15:8>(v2957)
  t345 = (v3145 - v2950)
  t346 = (extract<31:0>(v3152) + zext<?>(v3161))
  t347 = extract<63:56>(v3259)
  t348 = extract<55:48>(v3259)
  t349 = extract<47:40>(v3259)
  t350 = extract<39:32>(v3259)
  t351 = extract<31:24>(v3259)
  t352 = extract<23:16>(v3259)
  t353 = extract<15:8>(v3259)
  t354 = (v3555 - v3562)
  t355 = (extract<31:0>(v3581) & extract<31:0>(v3504))
  t356 = extract<63:56>(v3746)
  t357 = extract<55:48>(v3746)
  t358 = extract<47:40>(v3746)
  t359 = extract<39:32>(v3746)
  t360 = extract<31:24>(v3746)
  t361 = extract<23:16>(v3746)
  t362 = extract<15:8>(v3746)
  t363 = extract<63:56>(v3826)
  t364 = extract<55:48>(v3826)
  t365 = extract<47:40>(v3826)
  t366 = extract<39:32>(v3826)
  t367 = extract<31:24>(v3826)
  t368 = extract<23:16>(v3826)
  t369 = extract<15:8>(v3826)
  t370 = extract<63:56>(v3866)
  t371 = extract<55:48>(v3866)
  t372 = extract<47:40>(v3866)
  t373 = extract<39:32>(v3866)
  t374 = extract<31:24>(v3866)
  t375 = extract<23:16>(v3866)
  t376 = extract<15:8>(v3866)
  t377 = (extract<31:0>(v3946) & 0x1)
  t378 = extract<63:56>(v3949)
  t379 = extract<55:48>(v3949)
  t380 = extract<47:40>(v3949)
  t381 = extract<39:32>(v3949)
  t382 = extract<31:24>(v3948)
  t383 = extract<23:16>(v3948)
  t384 = extract<15:8>(v3948)
  t385 = extract<63:56>(v4443)
  t386 = extract<55:48>(v4443)
  t387 = extract<47:40>(v4443)
  t388 = extract<39:32>(v4443)
  t389 = extract<31:24>(v4443)
  t390 = extract<23:16>(v4443)
  t391 = extract<15:8>(v4443)
  t392 = extract<63:56>(v4516)
  t393 = extract<55:48>(v4516)
  t394 = extract<47:40>(v4516)
  t395 = extract<39:32>(v4516)
  t396 = extract<31:24>(v4516)
  t397 = extract<23:16>(v4516)
  t398 = extract<15:8>(v4516)
  t399 = extract<63:56>(v5017)
  t400 = extract<55:48>(v5017)
  t401 = extract<47:40>(v5017)
  t402 = extract<39:32>(v5017)
  t403 = extract<31:24>(v5017)
  t404 = extract<23:16>(v5017)
  t405 = extract<15:8>(v5017)
  t406 = extract<63:56>(v5091)
  t407 = extract<55:48>(v5091)
  t408 = extract<47:40>(v5091)
  t409 = extract<39:32>(v5091)
  t410 = extract<31:24>(v5091)
  t411 = extract<23:16>(v5091)
  t412 = extract<15:8>(v5091)
  t413 = extract<63:56>(v5337)
  t414 = extract<55:48>(v5337)
  t415 = extract<47:40>(v5337)
  t416 = extract<39:32>(v5337)
  t417 = extract<31:24>(v5337)
  t418 = extract<23:16>(v5337)
  t419 = extract<15:8>(v5337)
  t420 = extract<63:56>(v5382)
  t421 = extract<55:48>(v5382)
  t422 = extract<47:40>(v5382)
  t423 = extract<39:32>(v5382)
  t424 = extract<31:24>(v5382)
  t425 = extract<23:16>(v5382)
  t426 = extract<15:8>(v5382)
  t427 = extract<63:56>(v5605)
  t428 = extract<55:48>(v5605)
  t429 = extract<47:40>(v5605)
  t430 = extract<39:32>(v5605)
  t431 = extract<31:24>(v5605)
  t432 = extract<23:16>(v5605)
  t433 = extract<15:8>(v5605)
  t434 = extract<63:56>(v5470)
  t435 = extract<55:48>(v5470)
  t436 = extract<47:40>(v5470)
  t437 = extract<39:32>(v5470)
  t438 = extract<31:24>(v5470)
  t439 = extract<23:16>(v5470)
  t440 = extract<15:8>(v5470)
  t441 = extract<63:56>(v5548)
  t442 = extract<55:48>(v5548)
  t443 = extract<47:40>(v5548)
  t444 = extract<39:32>(v5548)
  t445 = extract<31:24>(v5548)
  t446 = extract<23:16>(v5548)
  t447 = extract<15:8>(v5548)
  t448 = (((v5603 == 0) ? 0x1 : 0x0) & 0xac)
  t449 = zext<?>(v5665)
  t450 = extract<63:56>(v5691)
  t451 = extract<55:48>(v5691)
  t452 = extract<47:40>(v5691)
  t453 = extract<39:32>(v5691)
  t454 = extract<31:24>(v5691)
  t455 = extract<23:16>(v5691)
  t456 = extract<15:8>(v5691)
  t457 = extract<63:56>(v5782)
  t458 = extract<55:48>(v5782)
  t459 = extract<47:40>(v5782)
  t460 = extract<39:32>(v5782)
  t461 = extract<31:24>(v5782)
  t462 = extract<23:16>(v5782)
  t463 = extract<15:8>(v5782)
  t464 = extract<63:56>(v5878)
  t465 = extract<55:48>(v5878)
  t466 = extract<47:40>(v5878)
  t467 = extract<39:32>(v5878)
  t468 = extract<31:24>(v5878)
  t469 = extract<23:16>(v5878)
  t470 = extract<15:8>(v5878)
  t471 = extract<63:56>(v5951)
  t472 = extract<55:48>(v5951)
  t473 = extract<47:40>(v5951)
  t474 = extract<39:32>(v5951)
  t475 = extract<31:24>(v5951)
  t476 = extract<23:16>(v5951)
  t477 = extract<15:8>(v5951)
  t478 = extract<7:0>(v6291)
  t479 = (0x2 * extract<7:0>(v6291))
  t480 = (0x3 * extract<7:0>(v6291))
  t481 = (0x4 * extract<7:0>(v6291))
  t482 = (0x5 * extract<7:0>(v6291))
  t483 = (0x6 * extract<7:0>(v6291))
  t484 = (0x7 * extract<7:0>(v6291))
  t485 = (0x8 * extract<7:0>(v6291))
  t486 = (0x9 * extract<7:0>(v6291))
  t487 = (0xa * extract<7:0>(v6291))
  t488 = (0xb * extract<7:0>(v6291))
  t489 = (0xc * extract<7:0>(v6291))
  t490 = (0xd * extract<7:0>(v6291))
  t491 = (0xe * extract<7:0>(v6291))
  t492 = (0xf * extract<7:0>(v6291))
  t493 = (0x10 * extract<7:0>(v6291))
  t494 = (0x11 * extract<7:0>(v6291))
  t495 = (0x12 * extract<7:0>(v6291))
  t496 = (0x13 * extract<7:0>(v6291))
  t497 = (0x14 * extract<7:0>(v6291))
  t498 = (0x15 * extract<7:0>(v6291))
  t499 = (0x16 * extract<7:0>(v6291))
  t500 = (0x17 * extract<7:0>(v6291))
  t501 = (0x18 * extract<7:0>(v6291))
  t502 = (0x19 * extract<7:0>(v6291))
  t503 = (0x1a * extract<7:0>(v6291))
  t504 = (0x1b * extract<7:0>(v6291))
  t505 = (0x1c * extract<7:0>(v6291))
  t506 = (0x1d * extract<7:0>(v6291))
  t507 = (0x1e * extract<7:0>(v6291))
  t508 = (0x1f * extract<7:0>(v6291))
  t509 = (0x20 * extract<7:0>(v6291))
  t510 = (0x21 * extract<7:0>(v6291))
  t511 = (0x22 * extract<7:0>(v6291))
  t512 = (0x23 * extract<7:0>(v6291))
  t513 = (0x24 * extract<7:0>(v6291))
  t514 = (0x25 * extract<7:0>(v6291))
  t515 = (0x26 * extract<7:0>(v6291))
  t516 = (0x27 * extract<7:0>(v6291))
  t517 = (0x28 * extract<7:0>(v6291))
  t518 = (0x29 * extract<7:0>(v6291))
  t519 = (0x2a * extract<7:0>(v6291))
  t520 = (0x2b * extract<7:0>(v6291))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b7cb38: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414a86af: mov rbp, rsp
    rbp = v2791;

    // 0x1414a86b9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1414a86be: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1414a86c6: mov r13, qword ptr [r12 + 0x1a8]
    r13 = v2752;

    // 0x1414a870e: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x1414a873f: mov r14, r9
    r14 = v2873;

    // 0x1414a8749: add rdx, rax
    rdx = v2828;

    // 0x1414a875d: mov r8, rcx
    r8 = v2813;

    // 0x1414a8760: and r8, rdi
    r8 = t1;

    // 0x1414a8763: mov rdx, r10
    rdx = v2875;

    // 0x1414a8766: mov rax, r10
    rax = v2875;

    // 0x1414a8769: shr rax, 0x25
    rax = t2;

    // 0x1414a8771: mov r9, r11
    r9 = v2815;

    // 0x1414a878a: add r9, rax
    r9 = v2968;

    // 0x1414a8797: mov rax, r10
    rax = v2875;

    // 0x1414a879a: and rax, rdx
    rax = t3;

    // 0x1414a87a3: mov r11, r9
    r11 = v3007;

    // 0x1414a87ae: add r9, rax
    r9 = v3033;

    // 0x1414a87b9: add rax, rax
    rax = v3072;

    // 0x1414a87bc: lea r10, [r9 + rcx]
    r10 = v2813;

    // 0x1414a87c0: mov rdx, r10
    rdx = v3087;

    // 0x1414a87c3: sub r10, rax
    r10 = v3087;

    // 0x1414a87ca: mov rbx, r9
    rbx = v3054;

    // 0x1414a87d4: mov rax, rcx
    rax = v2813;

    // 0x1414a87d7: shr rcx, 0x20
    rcx = t4;

    // 0x1414a87e2: and rdx, rdi
    rdx = t5;

    // 0x1414a87e5: shr rax, 0x21
    rax = t6;

    // 0x1414a87ec: adc ebx, eax
    rbx = t7;

    // 0x1414a87ee: and r10, rdi
    r10 = t8;

    // 0x1414a87f1: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1414a8800: sbb ebx, r9d
    rbx = t7;

    // 0x1414a8803: shl rbx, 0x21
    rbx = t9;

    // 0x1414a8811: mov r8, rax
    r8 = v3183;

    // 0x1414a8814: xor r8, rdi
    r8 = t10;

    // 0x1414a8817: imul r8, rdi
    r8 = t11;

    // 0x1414a881b: mov rcx, r8
    rcx = v3230;

    // 0x1414a881e: shr rcx, 0x3c
    rcx = t12;

    // 0x1414a8822: mov rdx, r8
    rdx = v3230;

    // 0x1414a8825: shr rdx, 0x20
    rdx = t13;

    // 0x1414a8829: shr rdx, cl
    rdx = t14;

    // 0x1414a882c: or rbx, r10
    rbx = t15;

    // 0x1414a8833: xor rdx, r8
    rdx = t16;

    // 0x1414a8836: imul rdx, rdi
    rdx = t17;

    // 0x1414a8844: mov r8, rax
    r8 = v3183;

    // 0x1414a8847: xor r8, rdi
    r8 = t18;

    // 0x1414a884a: imul r8, rdi
    r8 = t19;

    // 0x1414a884e: mov rcx, r8
    rcx = v3299;

    // 0x1414a8851: shr rcx, 0x3c
    rcx = t20;

    // 0x1414a8855: mov r9, r8
    r9 = v3299;

    // 0x1414a8858: shr r9, 0x20
    r9 = t21;

    // 0x1414a885c: shr r9, cl
    r9 = t22;

    // 0x1414a885f: xor r9, r8
    r9 = t23;

    // 0x1414a8862: imul r9, rdi
    r9 = t24;

    // 0x1414a8866: xor r9, rdx
    r9 = t25;

    // 0x1414a8873: add rdi, r9
    rdi = t26;

    // 0x1414a8880: mov r10, rax
    r10 = v3183;

    // 0x1414a8883: xor r10, r9
    r10 = t27;

    // 0x1414a8886: imul r10, r9
    r10 = t28;

    // 0x1414a888a: mov rcx, r10
    rcx = v3367;

    // 0x1414a888d: shr rcx, 0x3c
    rcx = t29;

    // 0x1414a8891: mov r8, r10
    r8 = v3367;

    // 0x1414a8894: shr r8, 0x20
    r8 = t30;

    // 0x1414a8898: shr r8, cl
    r8 = t31;

    // 0x1414a889b: xor r8, r10
    r8 = t32;

    // 0x1414a889e: imul r8, r9
    r8 = t33;

    // 0x1414a88a2: xor r8, rdx
    r8 = t34;

    // 0x1414a88af: mov r10, rax
    r10 = v3183;

    // 0x1414a88b2: xor r10, r9
    r10 = t35;

    // 0x1414a88b5: imul r10, r9
    r10 = t36;

    // 0x1414a88b9: mov rcx, r10
    rcx = v3425;

    // 0x1414a88bc: shr rcx, 0x3c
    rcx = t37;

    // 0x1414a88c0: mov r11, r10
    r11 = v3425;

    // 0x1414a88c3: shr r11, 0x20
    r11 = t38;

    // 0x1414a88c7: shr r11, cl
    r11 = t39;

    // 0x1414a88d4: xor rcx, r8
    rcx = t40;

    // 0x1414a88d7: xor r11, r10
    r11 = t41;

    // 0x1414a88da: imul r11, r9
    r11 = t42;

    // 0x1414a88de: xor r11, rdx
    r11 = t43;

    // 0x1414a88eb: xor r8, r11
    r8 = t44;

    // 0x1414a88f0: or r8, rcx
    r8 = t45;

    // 0x1414a88f3: sete bl
    rbx = t46;

    // 0x1414a8900: xor rax, r8
    rax = t47;

    // 0x1414a8903: imul rax, r8
    rax = t48;

    // 0x1414a8907: mov rcx, rax
    rcx = v3515;

    // 0x1414a890a: shr rcx, 0x3c
    rcx = t49;

    // 0x1414a890e: mov r9, rax
    r9 = v3515;

    // 0x1414a8911: shr r9, 0x20
    r9 = t50;

    // 0x1414a8915: shr r9, cl
    r9 = t51;

    // 0x1414a8918: xor r9, rax
    r9 = t52;

    // 0x1414a891b: imul r9, r8
    r9 = t53;

    // 0x1414a891f: xor r9, rdx
    r9 = t54;

    // 0x1414a8931: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1414a8939: sete dl
    rdx = t55;

    // 0x1414a8946: mov r10, rax
    r10 = v3579;

    // 0x1414a8949: xor r10, r9
    r10 = t56;

    // 0x1414a894c: imul r10, r9
    r10 = t57;

    // 0x1414a8950: mov rcx, r10
    rcx = v3594;

    // 0x1414a8953: shr rcx, 0x3c
    rcx = t58;

    // 0x1414a8957: mov r8, r10
    r8 = v3594;

    // 0x1414a895a: shr r8, 0x20
    r8 = t59;

    // 0x1414a895e: shr r8, cl
    r8 = t60;

    // 0x1414a8961: and edx, ebx
    rdx = t61;

    // 0x1414a8963: imul rdx, rdi
    rdx = t62;

    // 0x1414a8967: xor r8, r10
    r8 = t63;

    // 0x1414a896a: imul r8, r9
    r8 = t64;

    // 0x1414a8978: mov r10, rax
    r10 = v3579;

    // 0x1414a897b: xor r10, r9
    r10 = t65;

    // 0x1414a897e: imul r10, r9
    r10 = t66;

    // 0x1414a8982: mov rcx, r10
    rcx = v3657;

    // 0x1414a8985: shr rcx, 0x3c
    rcx = t67;

    // 0x1414a8989: mov rdi, r10
    rdi = v3657;

    // 0x1414a898c: shr rdi, 0x20
    rdi = t68;

    // 0x1414a8990: shr rdi, cl
    rdi = t69;

    // 0x1414a8993: xor rdi, r10
    rdi = t70;

    // 0x1414a8996: imul rdi, r9
    rdi = t71;

    // 0x1414a899a: xor r8, rdi
    r8 = t72;

    // 0x1414a89a7: mov r11, rax
    r11 = v3579;

    // 0x1414a89aa: xor r11, r10
    r11 = t73;

    // 0x1414a89ad: imul r11, r10
    r11 = t74;

    // 0x1414a89b1: mov rcx, r11
    rcx = v3715;

    // 0x1414a89b4: shr rcx, 0x3c
    rcx = t75;

    // 0x1414a89b8: mov r9, r11
    r9 = v3715;

    // 0x1414a89bb: shr r9, 0x20
    r9 = t76;

    // 0x1414a89bf: shr r9, cl
    r9 = t77;

    // 0x1414a89cc: xor rcx, r8
    rcx = t78;

    // 0x1414a89cf: mov rbx, rcx
    rbx = v3746;

    // 0x1414a89d9: xor r9, r11
    r9 = t79;

    // 0x1414a89dc: imul r9, r10
    r9 = t80;

    // 0x1414a89e0: xor r9, rdi
    r9 = t81;

    // 0x1414a89ed: mov r10, rax
    r10 = v3579;

    // 0x1414a89f0: xor r10, r8
    r10 = t82;

    // 0x1414a89f3: imul r10, r8
    r10 = t83;

    // 0x1414a89f7: mov rcx, r10
    rcx = v3795;

    // 0x1414a89fa: shr rcx, 0x3c
    rcx = t84;

    // 0x1414a89fe: mov r11, r10
    r11 = v3795;

    // 0x1414a8a01: shr r11, 0x20
    r11 = t85;

    // 0x1414a8a05: shr r11, cl
    r11 = t86;

    // 0x1414a8a12: xor rcx, r9
    rcx = t87;

    // 0x1414a8a15: mov r9, rcx
    r9 = v3826;

    // 0x1414a8a1f: xor r11, r10
    r11 = t88;

    // 0x1414a8a22: imul r11, r8
    r11 = t89;

    // 0x1414a8a26: xor r11, rdi
    r11 = t90;

    // 0x1414a8a33: xor rcx, r11
    rcx = t91;

    // 0x1414a8a36: mov r10, rcx
    r10 = v3866;

    // 0x1414a8a53: sub r8, rdx
    r8 = t92;

    // 0x1414a8a56: add r8, 0xafbef
    r8 = t93;

    // 0x1414a8a5d: imul r8, rcx
    r8 = v3916;

    // 0x1414a8a61: mov rcx, r9
    rcx = v3833;

    // 0x1414a8a64: or rcx, rbx
    rcx = t94;

    // 0x1414a8a67: or rcx, r10
    rcx = t95;

    // 0x1414a8a6f: sete cl
    rcx = t96;

    // 0x1414a8a72: and ecx, esi
    rcx = t97;

    // 0x1414a8a74: mov r11, rcx
    r11 = v3949;

    // 0x1414a8a85: mov r9, rax
    r9 = v3579;

    // 0x1414a8a88: xor r9, rsi
    r9 = t98;

    // 0x1414a8a8b: imul r9, rsi
    r9 = t99;

    // 0x1414a8a8f: mov rcx, r9
    rcx = v3980;

    // 0x1414a8a92: shr rcx, 0x3c
    rcx = t100;

    // 0x1414a8a96: mov r10, r9
    r10 = v3980;

    // 0x1414a8a99: shr r10, 0x20
    r10 = t101;

    // 0x1414a8a9d: shr r10, cl
    r10 = t102;

    // 0x1414a8aa0: xor r10, r9
    r10 = t103;

    // 0x1414a8aa3: imul r10, rsi
    r10 = t104;

    // 0x1414a8aa7: xor r10, rdi
    r10 = t105;

    // 0x1414a8aaa: add r8, rdx
    r8 = t106;

    // 0x1414a8aad: sub r10, r8
    r10 = t107;

    // 0x1414a8aba: add r12, r10
    r12 = t108;

    // 0x1414a8abd: imul r12, r11
    r12 = t109;

    // 0x1414a8acb: mov rsi, rax
    rsi = v3579;

    // 0x1414a8ace: xor rsi, rdx
    rsi = t110;

    // 0x1414a8ad1: imul rsi, rdx
    rsi = t111;

    // 0x1414a8ad5: mov rcx, rsi
    rcx = v4068;

    // 0x1414a8ad8: shr rcx, 0x3c
    rcx = t112;

    // 0x1414a8adc: mov r9, rsi
    r9 = v4068;

    // 0x1414a8adf: shr r9, 0x20
    r9 = t113;

    // 0x1414a8ae3: shr r9, cl
    r9 = t114;

    // 0x1414a8ae6: add r12, r8
    r12 = t115;

    // 0x1414a8ae9: xor r9, rsi
    r9 = t116;

    // 0x1414a8aec: imul r9, rdx
    r9 = t117;

    // 0x1414a8afa: mov r8, rax
    r8 = v3579;

    // 0x1414a8afd: xor r8, rsi
    r8 = t118;

    // 0x1414a8b00: imul r8, rsi
    r8 = t119;

    // 0x1414a8b04: mov rcx, r8
    rcx = v4127;

    // 0x1414a8b07: shr rcx, 0x3c
    rcx = t120;

    // 0x1414a8b0b: mov rdx, r8
    rdx = v4127;

    // 0x1414a8b0e: shr rdx, 0x20
    rdx = t121;

    // 0x1414a8b12: shr rdx, cl
    rdx = t122;

    // 0x1414a8b15: xor rdx, r8
    rdx = t123;

    // 0x1414a8b18: imul rdx, rsi
    rdx = t124;

    // 0x1414a8b1c: xor r9, rdx
    r9 = t125;

    // 0x1414a8b29: xor rsi, r9
    rsi = t126;

    // 0x1414a8b36: mov r10, rax
    r10 = v3579;

    // 0x1414a8b39: xor r10, r9
    r10 = t127;

    // 0x1414a8b3c: imul r10, r9
    r10 = t128;

    // 0x1414a8b40: mov rcx, r10
    rcx = v4194;

    // 0x1414a8b43: shr rcx, 0x3c
    rcx = t129;

    // 0x1414a8b47: mov r8, r10
    r8 = v4194;

    // 0x1414a8b4a: shr r8, 0x20
    r8 = t130;

    // 0x1414a8b4e: shr r8, cl
    r8 = t131;

    // 0x1414a8b51: xor r8, r10
    r8 = t132;

    // 0x1414a8b54: imul r8, r9
    r8 = t133;

    // 0x1414a8b58: xor r8, rdx
    r8 = t134;

    // 0x1414a8b65: mov r10, rax
    r10 = v3579;

    // 0x1414a8b68: xor r10, r9
    r10 = t135;

    // 0x1414a8b6b: imul r10, r9
    r10 = t136;

    // 0x1414a8b6f: mov rcx, r10
    rcx = v4252;

    // 0x1414a8b72: shr rcx, 0x3c
    rcx = t137;

    // 0x1414a8b76: mov r11, r10
    r11 = v4252;

    // 0x1414a8b79: shr r11, 0x20
    r11 = t138;

    // 0x1414a8b7d: shr r11, cl
    r11 = t139;

    // 0x1414a8b8a: xor rcx, r8
    rcx = t140;

    // 0x1414a8b8d: or rcx, rsi
    rcx = t141;

    // 0x1414a8b90: xor r11, r10
    r11 = t142;

    // 0x1414a8b93: imul r11, r9
    r11 = t143;

    // 0x1414a8b97: xor r11, rdx
    r11 = t144;

    // 0x1414a8ba4: xor rsi, r11
    rsi = t145;

    // 0x1414a8bb7: sub r15, r12
    r15 = t146;

    // 0x1414a8bc7: or rsi, rcx
    rsi = t147;

    // 0x1414a8bca: sete bl
    rbx = t148;

    // 0x1414a8bde: xor rax, rsi
    rax = t149;

    // 0x1414a8be1: imul rax, rsi
    rax = t150;

    // 0x1414a8be5: mov rcx, rax
    rcx = v4403;

    // 0x1414a8be8: shr rcx, 0x3c
    rcx = t151;

    // 0x1414a8bec: mov r8, rax
    r8 = v4403;

    // 0x1414a8bef: shr r8, 0x20
    r8 = t152;

    // 0x1414a8bf3: shr r8, cl
    r8 = t153;

    // 0x1414a8bf6: xor r8, rax
    r8 = t154;

    // 0x1414a8bf9: imul r8, rsi
    r8 = t155;

    // 0x1414a8bfd: xor r8, rdx
    r8 = t156;

    // 0x1414a8c07: mov rax, r8
    rax = v4443;

    // 0x1414a8c0a: sub rax, r12
    rax = t157;

    // 0x1414a8c0d: sub rax, r15
    rax = v4463;

    // 0x1414a8c1a: add r10, rax
    r10 = t158;

    // 0x1414a8c33: mov r14, rcx
    r14 = v4510;

    // 0x1414a8c36: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x1414a8c3a: mov rdi, qword ptr [rax + 0xe8]
    rdi = v2051;

    // 0x1414a8c4b: mov rax, rdi
    rax = v4516;

    // 0x1414a8c4e: xor rax, r8
    rax = t159;

    // 0x1414a8c51: imul rax, r8
    rax = t160;

    // 0x1414a8c55: mov rcx, rax
    rcx = v4529;

    // 0x1414a8c58: shr rcx, 0x3c
    rcx = t161;

    // 0x1414a8c5c: mov rsi, rax
    rsi = v4529;

    // 0x1414a8c5f: shr rsi, 0x20
    rsi = t162;

    // 0x1414a8c63: shr rsi, cl
    rsi = t163;

    // 0x1414a8c66: xor rsi, rax
    rsi = t164;

    // 0x1414a8c73: mov r11, rdi
    r11 = v4516;

    // 0x1414a8c76: xor r11, r9
    r11 = t165;

    // 0x1414a8c79: imul r11, r9
    r11 = t166;

    // 0x1414a8c7d: mov rcx, r11
    rcx = v4576;

    // 0x1414a8c80: shr rcx, 0x3c
    rcx = t167;

    // 0x1414a8c84: mov rax, r11
    rax = v4576;

    // 0x1414a8c87: shr rax, 0x20
    rax = t168;

    // 0x1414a8c8b: shr rax, cl
    rax = t169;

    // 0x1414a8c8e: imul rsi, r8
    rsi = t170;

    // 0x1414a8c92: xor rax, r11
    rax = t171;

    // 0x1414a8c95: imul rax, r9
    rax = t172;

    // 0x1414a8c99: xor rsi, rax
    rsi = t173;

    // 0x1414a8ca6: mov r9, rdi
    r9 = v4516;

    // 0x1414a8ca9: xor r9, r8
    r9 = t174;

    // 0x1414a8cac: imul r9, r8
    r9 = t175;

    // 0x1414a8cb0: mov rcx, r9
    rcx = v4638;

    // 0x1414a8cb3: shr rcx, 0x3c
    rcx = t176;

    // 0x1414a8cb7: mov r11, r9
    r11 = v4638;

    // 0x1414a8cba: shr r11, 0x20
    r11 = t177;

    // 0x1414a8cbe: shr r11, cl
    r11 = t178;

    // 0x1414a8ccb: xor rcx, rsi
    rcx = t179;

    // 0x1414a8cce: xor r11, r9
    r11 = t180;

    // 0x1414a8cd1: imul r11, r8
    r11 = t181;

    // 0x1414a8cd5: xor r11, rax
    r11 = t182;

    // 0x1414a8ce2: xor r9, r11
    r9 = t183;

    // 0x1414a8ce5: or r9, rcx
    r9 = t184;

    // 0x1414a8cf2: mov r8, rdi
    r8 = v4516;

    // 0x1414a8cfc: xor r8, rsi
    r8 = t185;

    // 0x1414a8cff: imul r8, rsi
    r8 = t186;

    // 0x1414a8d03: mov rcx, r8
    rcx = v4732;

    // 0x1414a8d06: shr rcx, 0x3c
    rcx = t187;

    // 0x1414a8d0a: mov r11, r8
    r11 = v4732;

    // 0x1414a8d0d: shr r11, 0x20
    r11 = t188;

    // 0x1414a8d11: shr r11, cl
    r11 = t189;

    // 0x1414a8d14: xor r11, r8
    r11 = t190;

    // 0x1414a8d17: imul r11, rsi
    r11 = t191;

    // 0x1414a8d1b: xor r11, rax
    r11 = t192;

    // 0x1414a8d28: xor rcx, r11
    rcx = t193;

    // 0x1414a8d2e: mov rdx, r14
    rdx = v4512;

    // 0x1414a8d37: add rsi, r12
    rsi = v4097;

    // 0x1414a8d44: sub r8, rsi
    r8 = t194;

    // 0x1414a8d55: or rcx, r9
    rcx = t195;

    // 0x1414a8d58: sete bl
    rbx = t196;

    // 0x1414a8d65: xor rdi, r11
    rdi = t197;

    // 0x1414a8d68: imul rdi, r11
    rdi = t198;

    // 0x1414a8d6c: mov rcx, rdi
    rcx = v4861;

    // 0x1414a8d6f: shr rcx, 0x3c
    rcx = t199;

    // 0x1414a8d73: mov r9, rdi
    r9 = v4861;

    // 0x1414a8d76: shr r9, 0x20
    r9 = t200;

    // 0x1414a8d7a: shr r9, cl
    r9 = t201;

    // 0x1414a8d7f: xor r9, rdi
    r9 = t202;

    // 0x1414a8d82: imul r9, r11
    r9 = t203;

    // 0x1414a8d86: xor r9, rax
    r9 = t204;

    // 0x1414a8d89: mov rax, r9
    rax = v4908;

    // 0x1414a8d8c: sub rax, r12
    rax = t205;

    // 0x1414a8d8f: sub rax, r15
    rax = v4917;

    // 0x1414a8d92: sub rax, r10
    rax = v4925;

    // 0x1414a8d95: sub rax, r8
    rax = v4933;

    // 0x1414a8da2: add rcx, rax
    rcx = t206;

    // 0x1414a8da5: mov r12, qword ptr [rbp - 0x20]
    r12 = v2673;

    // 0x1414a8da9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1414a8db4: add rsi, rax
    rsi = t207;

    // 0x1414a8db7: add rsi, r8
    rsi = v4974;

    // 0x1414a8dc4: add rax, rsi
    rax = t208;

    // 0x1414a8dcb: mov r11, rdx
    r11 = v4890;

    // 0x1414a8dd2: add rax, rcx
    rax = v4992;

    // 0x1414a8dfb: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1414a8e00: mov r10, r15
    r10 = v5069;

    // 0x1414a8e03: sub r10, r8
    r10 = t209;

    // 0x1414a8e06: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3949;

    // 0x1414a8e0a: or rcx, qword ptr [rbp - 0x38]
    rcx = t210;

    // 0x1414a8e12: imul r10, rcx
    r10 = t211;

    // 0x1414a8e16: add r8, r10
    r8 = t212;

    // 0x1414a8e19: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4343;

    // 0x1414a8e1d: or rcx, qword ptr [rbp - 0x28]
    rcx = v4376;

    // 0x1414a8e76: sete al
    rax = t213;

    // 0x1414a8e79: and al, bl
    rax = t213;

    // 0x1414a8e7b: or al, r14b
    rax = t214;

    // 0x1414a8e81: adc al, r13b
    rax = t214;

    // 0x1414a8e88: shl al, 6
    rax = t215;

    // 0x1414a8e93: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1414a8e98: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1414a8ea7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1414a8edd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2927;

    // 0x1414a8ee4: mov r14, qword ptr [rbp - 0x40]
    r14 = v3259;

    // 0x1414a8ef6: or rdx, rsi
    rdx = v5395;

    // 0x1414a8f07: sub rax, r8
    rax = t216;

    // 0x1414a8f0a: mov r14, qword ptr [rbp - 0x10]
    r14 = v5123;

    // 0x1414a8f12: add r8, rax
    r8 = v5113;

    // 0x1414a8f15: add rax, r10
    rax = v5109;

    // 0x1414a8f18: mov r10, r11
    r10 = v5004;

    // 0x1414a8f1b: mov r11, qword ptr [rbp - 0x80]
    r11 = v4819;

    // 0x1414a8f1f: or r10, r11
    r10 = v5449;

    // 0x1414a8f22: neg rax
    rax = t217;

    // 0x1414a8f29: add rax, r8
    rax = v5431;

    // 0x1414a8f2c: mov rsi, r15
    rsi = v5069;

    // 0x1414a8f2f: sub rsi, rcx
    rsi = t218;

    // 0x1414a8f32: mov r13, qword ptr [rbp - 0x50]
    r13 = v5091;

    // 0x1414a8f36: imul rsi, r13
    rsi = t219;

    // 0x1414a8f48: sub rdx, rcx
    rdx = t220;

    // 0x1414a8f4b: sub rdx, rsi
    rdx = t221;

    // 0x1414a8f52: add rdx, rsi
    rdx = v5490;

    // 0x1414a8f55: add rcx, rdx
    rcx = t222;

    // 0x1414a8f58: neg rdx
    rdx = t223;

    // 0x1414a8f5f: add rdx, rcx
    rdx = v5528;

    // 0x1414a8f62: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4516;

    // 0x1414a8f69: sub rsi, qword ptr [rbp - 0x60]
    rsi = t224;

    // 0x1414a8f77: add rcx, rsi
    rcx = t225;

    // 0x1414a8f7a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3866;

    // 0x1414a8f81: or r8, qword ptr [rbp - 0xb0]
    r8 = t226;

    // 0x1414a8f88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2817;

    // 0x1414a8f96: or r8, qword ptr [rbp - 0xb8]
    r8 = t227;

    // 0x1414a8f9d: mov r8, qword ptr [rbp - 0x70]
    r8 = v5017;

    // 0x1414a8faf: setne al
    rax = t228;

    // 0x1414a8fb2: or al, dil
    rax = t228;

    // 0x1414a8fb5: and al, sil
    rax = t229;

    // 0x1414a8fb8: mov rdi, r14
    rdi = v5425;

    // 0x1414a8fbb: or r11, r14
    r11 = v5425;

    // 0x1414a8fbe: movzx eax, al
    rax = t230;

    // 0x1414a8fc1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4890;

    // 0x1414a8fc5: or rax, rsi
    rax = v5667;

    // 0x1414a8fc8: or rax, r11
    rax = v5671;

    // 0x1414a8fcb: mov r14, r11
    r14 = v5658;

    // 0x1414a8fce: imul rax, rcx
    rax = t231;

    // 0x1414a8fd2: add rax, r15
    rax = v5687;

    // 0x1414a8fdd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2815;

    // 0x1414a8fe4: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3259;

    // 0x1414a8fe8: sub rdx, rcx
    rdx = v5712;

    // 0x1414a8feb: imul rdx, r13
    rdx = t232;

    // 0x1414a8ff9: mov r15, qword ptr [rbp - 0x58]
    r15 = v5350;

    // 0x1414a9001: sub rax, rcx
    rax = v5730;

    // 0x1414a9004: sub rax, rdx
    rax = t233;

    // 0x1414a900b: add rax, rdx
    rax = v5722;

    // 0x1414a900e: add rcx, rax
    rcx = v5754;

    // 0x1414a9011: neg rax
    rax = t234;

    // 0x1414a9018: add rax, rcx
    rax = v5762;

    // 0x1414a9034: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2817;

    // 0x1414a903b: mov r11, qword ptr [rbp - 0x68]
    r11 = v5337;

    // 0x1414a903f: sub rax, r11
    rax = t235;

    // 0x1414a904c: add rcx, rax
    rcx = t236;

    // 0x1414a904f: imul rcx, r13
    rcx = t237;

    // 0x1414a9053: or r13, rsi
    r13 = v5488;

    // 0x1414a9056: or r13, r14
    r13 = v5850;

    // 0x1414a9059: mov rax, qword ptr [rbp - 0xd0]
    rax = v2957;

    // 0x1414a9060: sub rax, rbx
    rax = t238;

    // 0x1414a9063: imul r13, rax
    r13 = t239;

    // 0x1414a9067: add r13, rbx
    r13 = t240;

    // 0x1414a9081: sub rax, r11
    rax = t241;

    // 0x1414a9084: sub rax, rcx
    rax = t242;

    // 0x1414a908b: add rax, rcx
    rax = v5846;

    // 0x1414a908e: add r11, rax
    r11 = t243;

    // 0x1414a9091: neg rax
    rax = t244;

    // 0x1414a9098: add rax, r11
    rax = v5931;

    // 0x1414a90ad: add rax, qword ptr [rbp - 0xa0]
    rax = t245;

    // 0x1414a90c6: mov r11, qword ptr [rbp - 0x98]
    r11 = v4961;

    // 0x1414a90cd: add rax, r11
    rax = v5993;

    // 0x1414a90f1: add rcx, rdx
    rcx = v6023;

    // 0x1414a9106: add rax, r9
    rax = t246;

    // 0x1414a910d: mov rdx, r11
    rdx = v5993;

    // 0x1414a9110: mov r9, qword ptr [rbp - 0x90]
    r9 = v5324;

    // 0x1414a9127: add rcx, rax
    rcx = v6082;

    // 0x1414a913c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3888;

    // 0x1414a9140: imul rax, rsi
    rax = v6109;

    // 0x1414a914e: imul rsi, rcx
    rsi = v6117;

    // 0x1414a915f: imul rcx, qword ptr [rbp - 0x30]
    rcx = t247;

    // 0x1414a9164: sub rsi, rcx
    rsi = t248;

    // 0x1414a9171: add rdx, rsi
    rdx = t249;

    // 0x1414a9178: sub rsi, rdx
    rsi = v6137;

    // 0x1414a917b: mov rdi, rsi
    rdi = v6159;

    // 0x1414a9188: add rsi, rdi
    rsi = t250;

    // 0x1414a9192: add rax, rcx
    rax = t251;

    // 0x1414a9195: add rax, rdx
    rax = v6191;

    // 0x1414a9198: add rax, rsi
    rax = v6199;

    // 0x1414a91a5: add rcx, rax
    rcx = t252;

    // 0x1414a91a8: add rcx, r8
    rcx = t253;

    // 0x1414a91b2: pop rbp
    rbp = v2057;

    // 0x1404702f3: mov rsp, r12
    rsp = v4959;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5470;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5548;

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
    r9 = v5691;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5782;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5878;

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
    rdx = v5951;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140470303: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t254;
    *(uint8_t*)0x7fff001fee4e = t255;
    *(uint8_t*)0x7fff001fee4d = t256;
    *(uint8_t*)0x7fff001fee4c = t257;
    *(uint8_t*)0x7fff001fee4b = t258;
    *(uint8_t*)0x7fff001fee4a = t259;
    *(uint8_t*)0x7fff001fee49 = t260;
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
    *(uint8_t*)0x7fff001fee77 = t261;
    *(uint8_t*)0x7fff001fee76 = t262;
    *(uint8_t*)0x7fff001fee75 = t263;
    *(uint8_t*)0x7fff001fee74 = t264;
    *(uint8_t*)0x7fff001fee73 = t265;
    *(uint8_t*)0x7fff001fee72 = t266;
    *(uint8_t*)0x7fff001fee71 = t267;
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
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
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
    *(uint8_t*)0x7fff001feecf = t275;
    *(uint8_t*)0x7fff001feece = t276;
    *(uint8_t*)0x7fff001feecd = t277;
    *(uint8_t*)0x7fff001feecc = t278;
    *(uint8_t*)0x7fff001feecb = t279;
    *(uint8_t*)0x7fff001feeca = t280;
    *(uint8_t*)0x7fff001feec9 = t281;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001fef2f = t289;
    *(uint8_t*)0x7fff001fef2e = t290;
    *(uint8_t*)0x7fff001fef2d = t291;
    *(uint8_t*)0x7fff001fef2c = t292;
    *(uint8_t*)0x7fff001fef2b = t293;
    *(uint8_t*)0x7fff001fef2a = t294;
    *(uint8_t*)0x7fff001fef29 = t295;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t296;
    *(uint8_t*)0x7fff001fef3e = t297;
    *(uint8_t*)0x7fff001fef3d = t298;
    *(uint8_t*)0x7fff001fef3c = t299;
    *(uint8_t*)0x7fff001fef3b = t300;
    *(uint8_t*)0x7fff001fef3a = t301;
    *(uint8_t*)0x7fff001fef39 = t302;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t303;
    *(uint8_t*)0x7fff001fef46 = t304;
    *(uint8_t*)0x7fff001fef45 = t305;
    *(uint8_t*)0x7fff001fef44 = t306;
    *(uint8_t*)0x7fff001fef43 = t307;
    *(uint8_t*)0x7fff001fef42 = t308;
    *(uint8_t*)0x7fff001fef41 = t309;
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
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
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
    *(uint8_t*)0x7fff001fef97 = t317;
    *(uint8_t*)0x7fff001fef96 = t318;
    *(uint8_t*)0x7fff001fef95 = t319;
    *(uint8_t*)0x7fff001fef94 = t320;
    *(uint8_t*)0x7fff001fef93 = t321;
    *(uint8_t*)0x7fff001fef92 = t322;
    *(uint8_t*)0x7fff001fef91 = t323;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t324;
    *(uint8_t*)0x7fff001fef9e = t325;
    *(uint8_t*)0x7fff001fef9d = t326;
    *(uint8_t*)0x7fff001fef9c = t327;
    *(uint8_t*)0x7fff001fef9b = t328;
    *(uint8_t*)0x7fff001fef9a = t329;
    *(uint8_t*)0x7fff001fef99 = t330;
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
    *(uint8_t*)0x7fff001fefb7 = t331;
    *(uint8_t*)0x7fff001fefb6 = t332;
    *(uint8_t*)0x7fff001fefb5 = t333;
    *(uint8_t*)0x7fff001fefb4 = t334;
    *(uint8_t*)0x7fff001fefb3 = t335;
    *(uint8_t*)0x7fff001fefb2 = t336;
    *(uint8_t*)0x7fff001fefb1 = t337;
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

    // 0x1403cbf44: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b7cb49: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b7cb54: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0xa47dccf4c2877a0aa8a08e4c40f1f057;

    // 0x141b7cb6a: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x8b;
    *(uint8_t*)0x7fff001fefee = 0x76;
    *(uint8_t*)0x7fff001fefed = 0xa8;
    *(uint8_t*)0x7fff001fefec = 0xb7;
    *(uint8_t*)0x7fff001fefeb = 0xef;
    *(uint8_t*)0x7fff001fefea = 0x8f;
    *(uint8_t*)0x7fff001fefe9 = 0x41;
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1414a86ae: push rbp
    *(uint8_t*)0x7fff001fee37 = t310;
    *(uint8_t*)0x7fff001fee36 = t311;
    *(uint8_t*)0x7fff001fee35 = t312;
    *(uint8_t*)0x7fff001fee34 = t313;
    *(uint8_t*)0x7fff001fee33 = t314;
    *(uint8_t*)0x7fff001fee32 = t315;
    *(uint8_t*)0x7fff001fee31 = t316;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414a8707: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xea3f0c3a17f52d36;

    // 0x1414a8722: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x997277fcc9c1f6e;

    // 0x1414a8733: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x997277fcc9c1f6d;

    // 0x1414a8739: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1414a874c: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0xf8;
    *(uint8_t*)0x7fff001fed76 = 0x80;
    *(uint8_t*)0x7fff001fed75 = 0xb0;
    *(uint8_t*)0x7fff001fed74 = 0x2c;
    *(uint8_t*)0x7fff001fed73 = 0xe7;
    *(uint8_t*)0x7fff001fed72 = 0xed;
    *(uint8_t*)0x7fff001fed71 = 0x79;
    *(uint64_t*)0x7fff001fed70 = v2927;

    // 0x1414a8774: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2815;

    // 0x1414a8783: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t338;
    *(uint8_t*)0x7fff001fed66 = t339;
    *(uint8_t*)0x7fff001fed65 = t340;
    *(uint8_t*)0x7fff001fed64 = t341;
    *(uint8_t*)0x7fff001fed63 = t342;
    *(uint8_t*)0x7fff001fed62 = t343;
    *(uint8_t*)0x7fff001fed61 = t344;
    *(uint64_t*)0x7fff001fed60 = v2957;

    // 0x1414a87e9: cmp rdx, r8
    *(bytes<0>*)<sym> = t345;

    // 0x1414a87ec: adc ebx, eax
    *(bytes<0>*)<sym> = t346;

    // 0x1414a87f9: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x1414a87fd: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a882f: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t347;
    *(uint8_t*)0x7fff001fedf6 = t348;
    *(uint8_t*)0x7fff001fedf5 = t349;
    *(uint8_t*)0x7fff001fedf4 = t350;
    *(uint8_t*)0x7fff001fedf3 = t351;
    *(uint8_t*)0x7fff001fedf2 = t352;
    *(uint8_t*)0x7fff001fedf1 = t353;
    *(uint64_t*)0x7fff001fedf0 = v3259;

    // 0x1414a892e: cmp r9, rax
    *(bytes<0>*)<sym> = t354;

    // 0x1414a8961: and edx, ebx
    *(bytes<0>*)<sym> = t355;

    // 0x1414a89d2: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t356;
    *(uint8_t*)0x7fff001fed7e = t357;
    *(uint8_t*)0x7fff001fed7d = t358;
    *(uint8_t*)0x7fff001fed7c = t359;
    *(uint8_t*)0x7fff001fed7b = t360;
    *(uint8_t*)0x7fff001fed7a = t361;
    *(uint8_t*)0x7fff001fed79 = t362;
    *(uint64_t*)0x7fff001fed78 = v3746;

    // 0x1414a8a18: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v3826;

    // 0x1414a8a39: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t370;
    *(uint8_t*)0x7fff001fed8e = t371;
    *(uint8_t*)0x7fff001fed8d = t372;
    *(uint8_t*)0x7fff001fed8c = t373;
    *(uint8_t*)0x7fff001fed8b = t374;
    *(uint8_t*)0x7fff001fed8a = t375;
    *(uint8_t*)0x7fff001fed89 = t376;
    *(uint64_t*)0x7fff001fed88 = v3866;

    // 0x1414a8a45: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3888;

    // 0x1414a8a72: and ecx, esi
    *(bytes<0>*)<sym> = t377;

    // 0x1414a8a77: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t378;
    *(uint8_t*)0x7fff001fee06 = t379;
    *(uint8_t*)0x7fff001fee05 = t380;
    *(uint8_t*)0x7fff001fee04 = t381;
    *(uint8_t*)0x7fff001fee03 = t382;
    *(uint8_t*)0x7fff001fee02 = t383;
    *(uint8_t*)0x7fff001fee01 = t384;
    *(uint64_t*)0x7fff001fee00 = v3949;

    // 0x1414a8bbd: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4343;

    // 0x1414a8bd0: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4376;

    // 0x1414a8c00: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t385;
    *(uint8_t*)0x7fff001fed96 = t386;
    *(uint8_t*)0x7fff001fed95 = t387;
    *(uint8_t*)0x7fff001fed94 = t388;
    *(uint8_t*)0x7fff001fed93 = t389;
    *(uint8_t*)0x7fff001fed92 = t390;
    *(uint8_t*)0x7fff001fed91 = t391;
    *(uint64_t*)0x7fff001fed90 = v4443;

    // 0x1414a8c2d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xa6be323c7c72c4ee;

    // 0x1414a8cf5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t392;
    *(uint8_t*)0x7fff001fedae = t393;
    *(uint8_t*)0x7fff001fedad = t394;
    *(uint8_t*)0x7fff001fedac = t395;
    *(uint8_t*)0x7fff001fedab = t396;
    *(uint8_t*)0x7fff001fedaa = t397;
    *(uint8_t*)0x7fff001feda9 = t398;
    *(uint64_t*)0x7fff001feda8 = v4516;

    // 0x1414a8d4b: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4819;

    // 0x1414a8dad: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xff;
    *(uint8_t*)0x7fff001fed9e = 0xb3;
    *(uint8_t*)0x7fff001fed9d = 0x42;
    *(uint8_t*)0x7fff001fed9c = 0xad;
    *(uint8_t*)0x7fff001fed9b = 0x39;
    *(uint8_t*)0x7fff001fed9a = 0xf1;
    *(uint8_t*)0x7fff001fed99 = 0xc2;
    *(uint64_t*)0x7fff001fed98 = v4961;

    // 0x1414a8dce: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4890;

    // 0x1414a8dd5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v5017;

    // 0x1414a8de3: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x8b;
    *(uint8_t*)0x7fff001fee1e = 0x76;
    *(uint8_t*)0x7fff001fee1d = 0xa8;
    *(uint8_t*)0x7fff001fee1c = 0xb7;
    *(uint8_t*)0x7fff001fee1b = 0xef;
    *(uint8_t*)0x7fff001fee1a = 0x8f;
    *(uint8_t*)0x7fff001fee19 = 0x41;
    *(uint64_t*)0x7fff001fee18 = v2817;

    // 0x1414a8dea: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xec;
    *(uint8_t*)0x7fff001fedd6 = 0xe5;
    *(uint8_t*)0x7fff001fedd5 = 0x68;
    *(uint8_t*)0x7fff001fedd4 = 0xbe;
    *(uint8_t*)0x7fff001fedd3 = 0x3c;
    *(uint8_t*)0x7fff001fedd2 = 0x1a;
    *(uint8_t*)0x7fff001fedd1 = 0xd6;
    *(uint64_t*)0x7fff001fedd0 = v5049;

    // 0x1414a8e0e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t406;
    *(uint8_t*)0x7fff001fede6 = t407;
    *(uint8_t*)0x7fff001fede5 = t408;
    *(uint8_t*)0x7fff001fede4 = t409;
    *(uint8_t*)0x7fff001fede3 = t410;
    *(uint8_t*)0x7fff001fede2 = t411;
    *(uint8_t*)0x7fff001fede1 = t412;
    *(uint64_t*)0x7fff001fede0 = v5091;

    // 0x1414a8e21: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5123;

    // 0x1414a8e6e: test r14b, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1414a8e7e: cmp cl, 1
    *(bytes<0>*)<sym> = 0x4;

    // 0x1414a8ea0: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v5324;

    // 0x1414a8eaf: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t413;
    *(uint8_t*)0x7fff001fedce = t414;
    *(uint8_t*)0x7fff001fedcd = t415;
    *(uint8_t*)0x7fff001fedcc = t416;
    *(uint8_t*)0x7fff001fedcb = t417;
    *(uint8_t*)0x7fff001fedca = t418;
    *(uint8_t*)0x7fff001fedc9 = t419;
    *(uint64_t*)0x7fff001fedc8 = v5337;

    // 0x1414a8ebb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0xf1;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v5350;

    // 0x1414a8ecf: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xa4;
    *(uint8_t*)0x7fff001fedba = 0x7d;
    *(uint8_t*)0x7fff001fedb9 = 0xcc;
    *(uint64_t*)0x7fff001fedb8 = v5365;

    // 0x1414a8ee8: mov qword ptr [rax + rdx], r14
    *(uint8_t*)0x7fff001ff00f = t420;
    *(uint8_t*)0x7fff001ff00e = t421;
    *(uint8_t*)0x7fff001ff00d = t422;
    *(uint8_t*)0x7fff001ff00c = t423;
    *(uint8_t*)0x7fff001ff00b = t424;
    *(uint8_t*)0x7fff001ff00a = t425;
    *(uint8_t*)0x7fff001ff009 = t426;
    *(uint64_t*)0x7fff001ff008 = v5382;

    // 0x1414a8fa1: mov qword ptr [r12], r8
    *(uint8_t*)0x7fff001fee47 = t427;
    *(uint8_t*)0x7fff001fee46 = t428;
    *(uint8_t*)0x7fff001fee45 = t429;
    *(uint8_t*)0x7fff001fee44 = t430;
    *(uint8_t*)0x7fff001fee43 = t431;
    *(uint8_t*)0x7fff001fee42 = t432;
    *(uint8_t*)0x7fff001fee41 = t433;
    *(uint64_t*)0x7fff001fee40 = v5605;

    // 0x1414a8fa5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t434;
    *(uint8_t*)0x7fff001fee4e = t435;
    *(uint8_t*)0x7fff001fee4d = t436;
    *(uint8_t*)0x7fff001fee4c = t437;
    *(uint8_t*)0x7fff001fee4b = t438;
    *(uint8_t*)0x7fff001fee4a = t439;
    *(uint8_t*)0x7fff001fee49 = t440;
    *(uint64_t*)0x7fff001fee48 = v5470;

    // 0x1414a8faa: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t441;
    *(uint8_t*)0x7fff001fee76 = t442;
    *(uint8_t*)0x7fff001fee75 = t443;
    *(uint8_t*)0x7fff001fee74 = t444;
    *(uint8_t*)0x7fff001fee73 = t445;
    *(uint8_t*)0x7fff001fee72 = t446;
    *(uint8_t*)0x7fff001fee71 = t447;
    *(uint64_t*)0x7fff001fee70 = v5548;

    // 0x1414a8fbe: movzx eax, al
    *(bytes<0>*)<sym> = t448;
    *(bytes<0>*)<sym> = t449;

    // 0x1414a8fd5: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t450;
    *(uint8_t*)0x7fff001fef2e = t451;
    *(uint8_t*)0x7fff001fef2d = t452;
    *(uint8_t*)0x7fff001fef2c = t453;
    *(uint8_t*)0x7fff001fef2b = t454;
    *(uint8_t*)0x7fff001fef2a = t455;
    *(uint8_t*)0x7fff001fef29 = t456;
    *(uint64_t*)0x7fff001fef28 = v5691;

    // 0x1414a901b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t457;
    *(uint8_t*)0x7fff001fef36 = t458;
    *(uint8_t*)0x7fff001fef35 = t459;
    *(uint8_t*)0x7fff001fef34 = t460;
    *(uint8_t*)0x7fff001fef33 = t461;
    *(uint8_t*)0x7fff001fef32 = t462;
    *(uint8_t*)0x7fff001fef31 = t463;
    *(uint64_t*)0x7fff001fef30 = v5782;

    // 0x1414a906a: mov qword ptr [r12 + 0x100], r13
    *(uint8_t*)0x7fff001fef47 = t464;
    *(uint8_t*)0x7fff001fef46 = t465;
    *(uint8_t*)0x7fff001fef45 = t466;
    *(uint8_t*)0x7fff001fef44 = t467;
    *(uint8_t*)0x7fff001fef43 = t468;
    *(uint8_t*)0x7fff001fef42 = t469;
    *(uint8_t*)0x7fff001fef41 = t470;
    *(uint64_t*)0x7fff001fef40 = v5878;

    // 0x1414a909b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t471;
    *(uint8_t*)0x7fff001fefb6 = t472;
    *(uint8_t*)0x7fff001fefb5 = t473;
    *(uint8_t*)0x7fff001fefb4 = t474;
    *(uint8_t*)0x7fff001fefb3 = t475;
    *(uint8_t*)0x7fff001fefb2 = t476;
    *(uint8_t*)0x7fff001fefb1 = t477;
    *(uint64_t*)0x7fff001fefb0 = v5951;

    // 0x1414a90f4: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x65;
    *(uint8_t*)0x7fff001fefde = 0x3c;
    *(uint8_t*)0x7fff001fefdd = 0x29;
    *(uint8_t*)0x7fff001fefdc = 0x94;
    *(uint8_t*)0x7fff001fefdb = 0x90;
    *(uint8_t*)0x7fff001fefda = 0x4a;
    *(uint8_t*)0x7fff001fefd9 = 0x69;
    *(uint64_t*)0x7fff001fefd8 = v6035;

    // 0x1414a912a: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3f;
    *(uint8_t*)0x7fff001fefe1 = 0xdd;
    *(uint64_t*)0x7fff001fefe0 = v6090;

    // 0x1404702f6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x2;
    *(uint64_t*)0x7fff001fee38 = 0x1404702fb;

    // 0x140470303: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x140470307;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;
```
