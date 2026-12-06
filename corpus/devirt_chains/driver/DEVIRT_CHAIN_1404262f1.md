# Devirtualized pseudocode — chain driver_1404262f1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404262f1` |
| seed | `0xe5e08faeed795320` |
| insns_emulated | `4000` |
| expected_insns | `695` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1956` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 675 |
| raw mem_writes | 7368 |
| stmts after lifting | 8043 |
| constant-only writes before fold | 7287 |
| constant-only writes after fold  | 7287 |
| byte-stores coalesced | 81 |
| stmts killed by DCE | 6793 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1958
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v3197 - v3186)
    t3 = (v3213 + v3205)
    t4 = (v3250 ^ v3248)
    t5 = (v3252 * v3248)
    t6 = (v3263 >> 0x3c)
    t7 = (v3283 >> 0x20)
    t8 = (v3285 >> (zext<64>(extract<7:0>(v3265)) & 0x3f))
    t9 = (v3292 ^ v3259)
   t10 = (v3132 ^ v3306)
   t11 = (v3310 * v3306)
   t12 = (v3321 >> 0x3c)
   t13 = (v3330 >> 0x20)
   t14 = (v3332 >> (zext<64>(extract<7:0>(v3323)) & 0x3f))
   t15 = (v3299 * v3248)
   t16 = (v3339 ^ v3317)
   t17 = (v3350 * v3306)
   t18 = (v3363 ^ v3361)
   t19 = (v3367 * v3361)
   t20 = (v3378 >> 0x3c)
   t21 = (v3387 >> 0x20)
   t22 = (v3389 >> (zext<64>(extract<7:0>(v3380)) & 0x3f))
   t23 = (v3396 ^ v3374)
   t24 = (v3403 * v3361)
   t25 = (v3410 ^ v3357)
   t26 = (v3421 ^ v3414)
   t27 = (v3432 ^ v3430)
   t28 = (v3434 * v3430)
   t29 = (v3445 >> 0x3c)
   t30 = (v3454 >> 0x20)
   t31 = (v3456 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t32 = (v3463 ^ v3441)
   t33 = (v3470 * v3430)
   t34 = (v3477 ^ v3357)
   t35 = (v3488 ^ v3481)
   t36 = (v3346 ^ v3357)
   t37 = (v3515 + v3497)
   t38 = (v3490 | v3423)
   t39 = concat(0x0, ((v3537 == 1) ? 0x1 : 0x0))
   t40 = (v3543 ^ v3541)
   t41 = (v3547 * v3541)
   t42 = (v3558 >> 0x3c)
   t43 = (v3567 >> 0x20)
   t44 = (v3569 >> (zext<64>(extract<7:0>(v3560)) & 0x3f))
   t45 = (v3576 ^ v3554)
   t46 = (v3583 * v3541)
   t47 = (v3590 ^ v3357)
   t48 = concat(0x0, ((v3609 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3615)
   t50 = (v3638 ^ v3636)
   t51 = (v3640 * v3636)
   t52 = (v3651 >> 0x3c)
   t53 = (v3660 >> 0x20)
   t54 = (v3662 >> (zext<64>(extract<7:0>(v3653)) & 0x3f))
   t55 = (v3669 ^ v3647)
   t56 = (v3685 ^ v3683)
   t57 = (v3687 * v3683)
   t58 = (v3698 >> 0x3c)
   t59 = (v3707 >> 0x20)
   t60 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t61 = (v3676 * v3636)
   t62 = (v3716 ^ v3694)
   t63 = (v3727 * v3683)
   t64 = (v3723 ^ v3734)
   t65 = (v3747 ^ v3745)
   t66 = (v3749 * v3745)
   t67 = (v3760 >> 0x3c)
   t68 = (v3769 >> 0x20)
   t69 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t70 = (v3785 ^ v3738)
   t71 = (v3778 ^ v3756)
   t72 = (v3794 * v3745)
   t73 = (v3801 ^ v3734)
   t74 = (v3812 ^ v3805)
   t75 = (v3517 * v3623)
   t76 = (v3845 - v3821)
   t77 = (v3814 | v3787)
   t78 = concat(extract<63:8>(v3859), ((v3864 == 1) ? 0x1 : 0x0))
   t79 = (v3870 ^ v3868)
   t80 = (v3883 * v3868)
   t81 = (v3894 >> 0x3c)
   t82 = (v3903 >> 0x20)
   t83 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t84 = (v3912 ^ v3890)
   t85 = (v3919 * v3868)
   t86 = (v3926 ^ v3734)
   t87 = concat(0x0, ((v3959 == 1) ? 0x1 : 0x0))
   t88 = (v3969 ^ v3967)
   t89 = (v3971 * v3967)
   t90 = (v3982 >> 0x3c)
   t91 = (v3991 >> 0x20)
   t92 = (v3993 >> (zext<64>(extract<7:0>(v3984)) & 0x3f))
   t93 = (v4000 ^ v3978)
   t94 = (v4025 * v3967)
   t95 = (v4032 ^ v3734)
   t96 = (v4036 - v4043)
   t97 = (v4059 + v4051)
   t98 = (v4073 ^ v4069)
   t99 = (v4075 * v4069)
  t100 = (v4086 >> 0x3c)
  t101 = (v4095 >> 0x20)
  t102 = (v4097 >> (zext<64>(extract<7:0>(v4088)) & 0x3f))
  t103 = (v4104 ^ v4082)
  t104 = (v4123 * v4069)
  t105 = (v4136 ^ v4134)
  t106 = (v4138 * v4134)
  t107 = (v4149 >> 0x3c)
  t108 = (v4158 >> 0x20)
  t109 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
  t110 = (v4167 ^ v4145)
  t111 = (v4174 * v4134)
  t112 = (v4181 ^ v4130)
  t113 = (v4194 ^ v4192)
  t114 = (v4196 * v4192)
  t115 = (v4207 >> 0x3c)
  t116 = (v4216 >> 0x20)
  t117 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
  t118 = (v4232 ^ v4185)
  t119 = (v4225 ^ v4203)
  t120 = (v4241 * v4192)
  t121 = (v4248 ^ v4130)
  t122 = (v4259 ^ v4252)
  t123 = (v4303 - v4115)
  t124 = (v4261 | v4234)
  t125 = concat(0x0, ((v4335 == 1) ? 0x1 : 0x0))
  t126 = (v4354 ^ v4350)
  t127 = (v4356 * v4350)
  t128 = (v4367 >> 0x3c)
  t129 = (v4376 >> 0x20)
  t130 = (v4378 >> (zext<64>(extract<7:0>(v4369)) & 0x3f))
  t131 = (v4385 ^ v4363)
  t132 = (v4399 * v4350)
  t133 = (v4406 ^ v4130)
  t134 = (v4417 ^ v4410)
  t135 = concat(0x0, ((v4431 == 1) ? 0x1 : 0x0))
  t136 = (v4450 ^ v4448)
  t137 = (v4452 * v4448)
  t138 = (v4463 >> 0x3c)
  t139 = (v4472 >> 0x20)
  t140 = (v4474 >> (zext<64>(extract<7:0>(v4465)) & 0x3f))
  t141 = (v4481 ^ v4459)
  t142 = (v4508 * v4448)
  t143 = (v4515 ^ v4130)
  t144 = (v4519 - v4115)
  t145 = (v4546 ^ v4542)
  t146 = (v4548 * v4542)
  t147 = (v4559 >> 0x3c)
  t148 = (v4568 >> 0x20)
  t149 = (v4570 >> (zext<64>(extract<7:0>(v4561)) & 0x3f))
  t150 = (v4584 + v4534)
  t151 = (v4577 ^ v4555)
  t152 = (v4594 * v4542)
  t153 = (v4607 ^ v4605)
  t154 = (v4609 * v4605)
  t155 = (v4620 >> 0x3c)
  t156 = (v4629 >> 0x20)
  t157 = (v4631 >> (zext<64>(extract<7:0>(v4622)) & 0x3f))
  t158 = (v4638 ^ v4616)
  t159 = (v4645 * v4605)
  t160 = (v4652 ^ v4601)
  t161 = (v4663 ^ v4656)
  t162 = (v4674 ^ v4672)
  t163 = (v4676 * v4672)
  t164 = (v4687 >> 0x3c)
  t165 = (v4696 >> 0x20)
  t166 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
  t167 = (v4705 ^ v4683)
  t168 = (v4712 * v4672)
  t169 = (v4719 ^ v4601)
  t170 = (v4730 ^ v4723)
  t171 = (v4764 - v4756)
  t172 = (v4732 | v4665)
  t173 = concat(0x7554d3, ((v4796 == 1) ? 0x1 : 0x0))
  t174 = (v4802 ^ v4800)
  t175 = (v4804 * v4800)
  t176 = (v4815 >> 0x3c)
  t177 = (v4824 >> 0x20)
  t178 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
  t179 = (v4833 ^ v4811)
  t180 = (v4847 * v4800)
  t181 = (v4854 ^ v4601)
  t182 = concat(0x0, ((v4880 == 1) ? 0x1 : 0x0))
  t183 = (v4544 ^ v4884)
  t184 = (v4886 * v4884)
  t185 = (v4897 >> 0x3c)
  t186 = (v4906 >> 0x20)
  t187 = (v4908 >> (zext<64>(extract<7:0>(v4899)) & 0x3f))
  t188 = (v4915 ^ v4893)
  t189 = (v4931 * v4884)
  t190 = (v4938 ^ v4601)
  t191 = (v4949 - v4115)
  t192 = (v4983 + v4975)
  t193 = (v4756 + v3068)
  t194 = (v5009 + v5001)
  t195 = (v5031 & v5033)
  t196 = (v5035 + v5035)
  t197 = (v5050 + v5033)
  t198 = (v5052 - v5042)
  t199 = (v5070 - v5072)
  t200 = (v5091 * v5074)
  t201 = (v5113 & v5111)
  t202 = (v5060 & v5111)
  t203 = (v5129 >> 0x27)
  t204 = (v5033 >> 0x26)
  t205 = zext<?>(v5145)
  t206 = zext<?>(v5161)
  t207 = (v5062 & v5111)
  t208 = zext<?>(v5185)
  t209 = zext<?>(v5194)
  t210 = (v5195 << 0x27)
  t211 = (v5170 - v5072)
  t212 = (v5210 + v5203)
  t213 = (v5098 + v5072)
  t214 = (v5218 - v5098)
  t215 = (v5236 - v5098)
  t216 = (v5556 | v4330)
  t217 = concat(0x0, ((v5563 == 0) ? 0x1 : 0x0))
  t218 = concat(0x0, (((v5563 == 0) ? 0x1 : 0x0) | 0x1))
  t219 = concat(0x0, ((((v5563 == 0) ? 0x1 : 0x0) | 0x1) & 0x5))
  t220 = zext<?>(v5608)
  t221 = (v5618 - v5529)
  t222 = (v5620 * v5611)
  t223 = (v5628 + v5529)
  t224 = (v5694 * v5611)
  t225 = (v5702 + v5706)
  t226 = (v5655 + v3173)
  t227 = (v5803 - v5677)
  t228 = (v5811 * v5611)
  t229 = (v5819 + v5706)
  t230 = (v5851 - v5853)
  t231 = (v5844 - v5853)
  t232 = (v5879 - v5877)
  t233 = (v5895 + v5887)
  t234 = (v5853 + v5877)
  t235 = (v5921 + v5913)
  t236 = (v5954 + v4942)
  t237 = (v6007 * v6009)
  t238 = (v6015 * v6009)
  t239 = (v6021 + v6017)
  t240 = (v6043 + v6035)
  t241 = (v6065 + v6057)
  t242 = (v6087 + v6079)
  t243 = (v6109 + v6101)
  t244 = (v6011 + v5968)
  t245 = (v6171 + v6163)
  t246 = (v6173 + v5023)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v3093)
  t332 = extract<55:48>(v3093)
  t333 = extract<47:40>(v3093)
  t334 = extract<39:32>(v3093)
  t335 = extract<31:24>(v3093)
  t336 = extract<23:16>(v3093)
  t337 = extract<15:8>(v3093)
  t338 = extract<63:56>(v3106)
  t339 = extract<55:48>(v3106)
  t340 = extract<47:40>(v3106)
  t341 = extract<39:32>(v3106)
  t342 = extract<31:24>(v3106)
  t343 = extract<23:16>(v3106)
  t344 = extract<15:8>(v3106)
  t345 = extract<63:56>(v3119)
  t346 = extract<55:48>(v3119)
  t347 = extract<47:40>(v3119)
  t348 = extract<39:32>(v3119)
  t349 = extract<31:24>(v3119)
  t350 = extract<23:16>(v3119)
  t351 = extract<15:8>(v3119)
  t352 = extract<63:56>(v3160)
  t353 = extract<55:48>(v3160)
  t354 = extract<47:40>(v3160)
  t355 = extract<39:32>(v3160)
  t356 = extract<31:24>(v3160)
  t357 = extract<23:16>(v3160)
  t358 = extract<15:8>(v3160)
  t359 = extract<63:56>(v3173)
  t360 = extract<55:48>(v3173)
  t361 = extract<47:40>(v3173)
  t362 = extract<39:32>(v3173)
  t363 = extract<31:24>(v3173)
  t364 = extract<23:16>(v3173)
  t365 = extract<15:8>(v3173)
  t366 = extract<63:56>(v3497)
  t367 = extract<55:48>(v3497)
  t368 = extract<47:40>(v3497)
  t369 = extract<39:32>(v3497)
  t370 = extract<31:24>(v3497)
  t371 = extract<23:16>(v3497)
  t372 = extract<15:8>(v3497)
  t373 = (v3594 - v3601)
  t374 = (extract<31:0>(v3613) & extract<31:0>(v3539))
  t375 = extract<63:56>(v3616)
  t376 = extract<55:48>(v3616)
  t377 = extract<47:40>(v3616)
  t378 = extract<39:32>(v3616)
  t379 = extract<31:24>(v3615)
  t380 = extract<23:16>(v3615)
  t381 = extract<15:8>(v3615)
  t382 = extract<63:56>(v3545)
  t383 = extract<55:48>(v3545)
  t384 = extract<47:40>(v3545)
  t385 = extract<39:32>(v3545)
  t386 = extract<31:24>(v3545)
  t387 = extract<23:16>(v3545)
  t388 = extract<15:8>(v3545)
  t389 = (v3937 - v3944)
  t390 = extract<63:56>(v4330)
  t391 = extract<55:48>(v4330)
  t392 = extract<47:40>(v4330)
  t393 = extract<39:32>(v4330)
  t394 = extract<31:24>(v4330)
  t395 = extract<23:16>(v4330)
  t396 = extract<15:8>(v4330)
  t397 = extract<63:56>(v4426)
  t398 = extract<55:48>(v4426)
  t399 = extract<47:40>(v4426)
  t400 = extract<39:32>(v4426)
  t401 = extract<31:24>(v4426)
  t402 = extract<23:16>(v4426)
  t403 = extract<15:8>(v4426)
  t404 = (v4858 - v4865)
  t405 = (extract<31:0>(v5138) & 0x771b3b)
  t406 = (v5122 - v5115)
  t407 = (extract<31:0>(v5131) + zext<?>(v5155))
  t408 = (v5122 - v5170)
  t409 = (v5161 - (v5145 + zext<?>(v5179)))
  t410 = (v5185 + 0x3b8d9d)
  t411 = extract<63:56>(v5281)
  t412 = extract<55:48>(v5281)
  t413 = extract<47:40>(v5281)
  t414 = extract<39:32>(v5281)
  t415 = extract<31:24>(v5281)
  t416 = extract<23:16>(v5281)
  t417 = extract<15:8>(v5281)
  t418 = extract<63:56>(v5023)
  t419 = extract<55:48>(v5023)
  t420 = extract<47:40>(v5023)
  t421 = extract<39:32>(v5023)
  t422 = extract<31:24>(v5023)
  t423 = extract<23:16>(v5023)
  t424 = extract<15:8>(v5023)
  t425 = extract<63:56>(v5578)
  t426 = extract<55:48>(v5578)
  t427 = extract<47:40>(v5578)
  t428 = extract<39:32>(v5578)
  t429 = extract<31:24>(v5578)
  t430 = extract<23:16>(v5578)
  t431 = extract<15:8>(v5578)
  t432 = ((((v5563 == 0) ? 0x1 : 0x0) | 0x1) & 0x5)
  t433 = zext<?>(v5607)
  t434 = extract<63:56>(v5632)
  t435 = extract<55:48>(v5632)
  t436 = extract<47:40>(v5632)
  t437 = extract<39:32>(v5632)
  t438 = extract<31:24>(v5632)
  t439 = extract<23:16>(v5632)
  t440 = extract<15:8>(v5632)
  t441 = extract<63:56>(v5714)
  t442 = extract<55:48>(v5714)
  t443 = extract<47:40>(v5714)
  t444 = extract<39:32>(v5714)
  t445 = extract<31:24>(v5714)
  t446 = extract<23:16>(v5714)
  t447 = extract<15:8>(v5714)
  t448 = extract<63:56>(v5788)
  t449 = extract<55:48>(v5788)
  t450 = extract<47:40>(v5788)
  t451 = extract<39:32>(v5788)
  t452 = extract<31:24>(v5788)
  t453 = extract<23:16>(v5788)
  t454 = extract<15:8>(v5788)
  t455 = extract<63:56>(v5823)
  t456 = extract<55:48>(v5823)
  t457 = extract<47:40>(v5823)
  t458 = extract<39:32>(v5823)
  t459 = extract<31:24>(v5823)
  t460 = extract<23:16>(v5823)
  t461 = extract<15:8>(v5823)
  t462 = extract<63:56>(v5935)
  t463 = extract<55:48>(v5935)
  t464 = extract<47:40>(v5935)
  t465 = extract<39:32>(v5935)
  t466 = extract<31:24>(v5935)
  t467 = extract<23:16>(v5935)
  t468 = extract<15:8>(v5935)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426caf04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cccbde: mov rbp, rsp
    rbp = v2770;

    // 0x141cccbed: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141cccbf5: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141cccc31: mov rcx, rsi
    rcx = v2847;

    // 0x141cccc69: mov rdi, rdx
    rdi = v2912;

    // 0x141cccca4: sub r9, rdi
    r9 = v2968;

    // 0x141ccccd0: sub rdx, rdi
    rdx = v2912;

    // 0x141ccccd6: add rax, rdi
    rax = v3036;

    // 0x141ccccd9: sub rdx, r10
    rdx = v3028;

    // 0x141ccccdc: add rax, r10
    rax = v3044;

    // 0x141ccccdf: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141cccceb: add rax, rdx
    rax = v3060;

    // 0x141ccccee: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141ccccf7: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141cccd03: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141cccd0c: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x141cccd14: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141cccd23: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141cccd32: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141cccd41: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141cccd4d: mov rcx, qword ptr [rcx + r11]
    rcx = t1;

    // 0x141cccd61: sub rdx, rcx
    rdx = t2;

    // 0x141cccd6e: add r9, rdx
    r9 = t3;

    // 0x141cccd75: add r9, rcx
    r9 = v3186;

    // 0x141cccd90: mov rax, r10
    rax = v3132;

    // 0x141cccd93: xor rax, rdx
    rax = t4;

    // 0x141cccd96: imul rax, rdx
    rax = t5;

    // 0x141cccd9a: mov rcx, rax
    rcx = v3259;

    // 0x141cccd9d: shr rcx, 0x3c
    rcx = t6;

    // 0x141cccda8: mov rdi, rax
    rdi = v3259;

    // 0x141cccdab: shr rdi, 0x20
    rdi = t7;

    // 0x141cccdaf: shr rdi, cl
    rdi = t8;

    // 0x141cccdb2: xor rdi, rax
    rdi = t9;

    // 0x141cccdbf: mov r11, r10
    r11 = v3132;

    // 0x141cccdc2: xor r10, r9
    r10 = t10;

    // 0x141cccdc5: imul r10, r9
    r10 = t11;

    // 0x141cccdc9: mov rcx, r10
    rcx = v3317;

    // 0x141cccdcc: shr rcx, 0x3c
    rcx = t12;

    // 0x141cccdd0: mov rax, r10
    rax = v3317;

    // 0x141cccdd3: shr rax, 0x20
    rax = t13;

    // 0x141cccdd7: shr rax, cl
    rax = t14;

    // 0x141cccdda: imul rdi, rdx
    rdi = t15;

    // 0x141cccdde: xor rax, r10
    rax = t16;

    // 0x141cccde1: imul rax, r9
    rax = t17;

    // 0x141cccdef: mov r9, r11
    r9 = v3308;

    // 0x141cccdf2: mov rbx, r11
    rbx = v3308;

    // 0x141cccdf5: xor r9, rdx
    r9 = t18;

    // 0x141cccdf8: imul r9, rdx
    r9 = t19;

    // 0x141cccdfc: mov rcx, r9
    rcx = v3374;

    // 0x141cccdff: shr rcx, 0x3c
    rcx = t20;

    // 0x141ccce03: mov r11, r9
    r11 = v3374;

    // 0x141ccce06: shr r11, 0x20
    r11 = t21;

    // 0x141ccce0a: shr r11, cl
    r11 = t22;

    // 0x141ccce0d: xor r11, r9
    r11 = t23;

    // 0x141ccce10: imul r11, rdx
    r11 = t24;

    // 0x141ccce14: xor r11, rax
    r11 = t25;

    // 0x141ccce21: xor r10, r11
    r10 = t26;

    // 0x141ccce2e: mov r9, rbx
    r9 = v3365;

    // 0x141ccce31: xor r9, rdx
    r9 = t27;

    // 0x141ccce34: imul r9, rdx
    r9 = t28;

    // 0x141ccce38: mov rcx, r9
    rcx = v3441;

    // 0x141ccce3b: shr rcx, 0x3c
    rcx = t29;

    // 0x141ccce3f: mov r11, r9
    r11 = v3441;

    // 0x141ccce42: shr r11, 0x20
    r11 = t30;

    // 0x141ccce46: shr r11, cl
    r11 = t31;

    // 0x141ccce49: xor r11, r9
    r11 = t32;

    // 0x141ccce4c: imul r11, rdx
    r11 = t33;

    // 0x141ccce50: xor r11, rax
    r11 = t34;

    // 0x141ccce5d: xor rcx, r11
    rcx = t35;

    // 0x141ccce60: xor rdi, rax
    rdi = t36;

    // 0x141ccce74: add r9, rdi
    r9 = t37;

    // 0x141ccce79: or rcx, r10
    rcx = t38;

    // 0x141ccce7c: sete dl
    rdx = t39;

    // 0x141ccce89: mov r11, rbx
    r11 = v3365;

    // 0x141ccce8c: mov r15, rbx
    r15 = v3365;

    // 0x141ccce8f: xor r11, r10
    r11 = t40;

    // 0x141ccce92: imul r11, r10
    r11 = t41;

    // 0x141ccce96: mov rcx, r11
    rcx = v3554;

    // 0x141ccce99: shr rcx, 0x3c
    rcx = t42;

    // 0x141ccce9d: mov rbx, r11
    rbx = v3554;

    // 0x141cccea0: shr rbx, 0x20
    rbx = t43;

    // 0x141cccea4: shr rbx, cl
    rbx = t44;

    // 0x141cccea7: xor rbx, r11
    rbx = t45;

    // 0x141ccceaa: imul rbx, r10
    rbx = t46;

    // 0x141ccceae: xor rbx, rax
    rbx = t47;

    // 0x141cccec3: sete al
    rax = t48;

    // 0x141cccec6: and eax, edx
    rax = t49;

    // 0x141cccec8: mov rdi, rax
    rdi = v3616;

    // 0x141ccced9: mov rax, r15
    rax = v3545;

    // 0x141cccedc: xor rax, r10
    rax = t50;

    // 0x141cccedf: imul rax, r10
    rax = t51;

    // 0x141cccee3: mov rcx, rax
    rcx = v3647;

    // 0x141cccee6: shr rcx, 0x3c
    rcx = t52;

    // 0x141ccceea: mov rdx, rax
    rdx = v3647;

    // 0x141ccceed: shr rdx, 0x20
    rdx = t53;

    // 0x141cccef1: shr rdx, cl
    rdx = t54;

    // 0x141cccef4: xor rdx, rax
    rdx = t55;

    // 0x141cccf01: mov rbx, r15
    rbx = v3545;

    // 0x141cccf04: xor rbx, r11
    rbx = t56;

    // 0x141cccf07: imul rbx, r11
    rbx = t57;

    // 0x141cccf0b: mov rcx, rbx
    rcx = v3694;

    // 0x141cccf0e: shr rcx, 0x3c
    rcx = t58;

    // 0x141cccf12: mov rax, rbx
    rax = v3694;

    // 0x141cccf15: shr rax, 0x20
    rax = t59;

    // 0x141cccf19: shr rax, cl
    rax = t60;

    // 0x141cccf1c: imul rdx, r10
    rdx = t61;

    // 0x141cccf20: xor rax, rbx
    rax = t62;

    // 0x141cccf23: imul rax, r11
    rax = t63;

    // 0x141cccf27: xor rdx, rax
    rdx = t64;

    // 0x141cccf34: mov r11, r15
    r11 = v3545;

    // 0x141cccf37: xor r11, r10
    r11 = t65;

    // 0x141cccf3a: imul r11, r10
    r11 = t66;

    // 0x141cccf3e: mov rcx, r11
    rcx = v3756;

    // 0x141cccf41: shr rcx, 0x3c
    rcx = t67;

    // 0x141cccf45: mov rbx, r11
    rbx = v3756;

    // 0x141cccf48: shr rbx, 0x20
    rbx = t68;

    // 0x141cccf4c: shr rbx, cl
    rbx = t69;

    // 0x141cccf59: xor rcx, rdx
    rcx = t70;

    // 0x141cccf5c: xor rbx, r11
    rbx = t71;

    // 0x141cccf5f: imul rbx, r10
    rbx = t72;

    // 0x141cccf63: xor rbx, rax
    rbx = t73;

    // 0x141cccf70: xor rdx, rbx
    rdx = t74;

    // 0x141cccf73: imul r9, rdi
    r9 = t75;

    // 0x141cccf8b: sub r11, r9
    r11 = t76;

    // 0x141cccf92: or rdx, rcx
    rdx = t77;

    // 0x141cccf95: sete dl
    rdx = t78;

    // 0x141cccfa2: mov rbx, r15
    rbx = v3545;

    // 0x141cccfa9: xor rbx, r10
    rbx = t79;

    // 0x141cccfac: imul rbx, r10
    rbx = t80;

    // 0x141cccfb0: mov rcx, rbx
    rcx = v3890;

    // 0x141cccfb3: shr rcx, 0x3c
    rcx = t81;

    // 0x141cccfb7: mov r13, rbx
    r13 = v3890;

    // 0x141cccfba: shr r13, 0x20
    r13 = t82;

    // 0x141cccfbe: shr r13, cl
    r13 = t83;

    // 0x141cccfc1: xor r13, rbx
    r13 = t84;

    // 0x141cccfc4: imul r13, r10
    r13 = t85;

    // 0x141cccfcb: xor r13, rax
    r13 = t86;

    // 0x141cccfdd: sete dl
    rdx = t87;

    // 0x141cccfe0: mov rdi, rdx
    rdi = v3961;

    // 0x141cccff1: mov r10, r15
    r10 = v3545;

    // 0x141cccff4: xor r10, r8
    r10 = t88;

    // 0x141cccff7: imul r10, r8
    r10 = t89;

    // 0x141cccffb: mov rcx, r10
    rcx = v3978;

    // 0x141cccffe: shr rcx, 0x3c
    rcx = t90;

    // 0x141ccd002: mov rbx, r10
    rbx = v3978;

    // 0x141ccd005: shr rbx, 0x20
    rbx = t91;

    // 0x141ccd009: shr rbx, cl
    rbx = t92;

    // 0x141ccd012: xor rbx, r10
    rbx = t93;

    // 0x141ccd015: imul rbx, r8
    rbx = t94;

    // 0x141ccd019: xor rbx, rax
    rbx = t95;

    // 0x141ccd01c: add r11, r9
    r11 = v3821;

    // 0x141ccd01f: sub rbx, r11
    rbx = t96;

    // 0x141ccd02c: add r15, rbx
    r15 = t97;

    // 0x141ccd039: mov r9, qword ptr [rbp - 0x20]
    r9 = v3119;

    // 0x141ccd03d: mov rdx, r9
    rdx = v4071;

    // 0x141ccd040: xor rdx, rax
    rdx = t98;

    // 0x141ccd043: imul rdx, rax
    rdx = t99;

    // 0x141ccd047: mov rcx, rdx
    rcx = v4082;

    // 0x141ccd04a: shr rcx, 0x3c
    rcx = t100;

    // 0x141ccd04e: mov r10, rdx
    r10 = v4082;

    // 0x141ccd051: shr r10, 0x20
    r10 = t101;

    // 0x141ccd055: shr r10, cl
    r10 = t102;

    // 0x141ccd05c: add r15, r11
    r15 = v4043;

    // 0x141ccd05f: xor r10, rdx
    r10 = t103;

    // 0x141ccd062: imul r10, rax
    r10 = t104;

    // 0x141ccd070: mov r8, r9
    r8 = v4071;

    // 0x141ccd073: xor r8, rdx
    r8 = t105;

    // 0x141ccd076: imul r8, rdx
    r8 = t106;

    // 0x141ccd07a: mov rcx, r8
    rcx = v4145;

    // 0x141ccd07d: shr rcx, 0x3c
    rcx = t107;

    // 0x141ccd081: mov rax, r8
    rax = v4145;

    // 0x141ccd084: shr rax, 0x20
    rax = t108;

    // 0x141ccd088: shr rax, cl
    rax = t109;

    // 0x141ccd08b: xor rax, r8
    rax = t110;

    // 0x141ccd08e: imul rax, rdx
    rax = t111;

    // 0x141ccd092: xor rax, r10
    rax = t112;

    // 0x141ccd09f: mov r8, r9
    r8 = v4071;

    // 0x141ccd0a2: xor r8, rdx
    r8 = t113;

    // 0x141ccd0a5: imul r8, rdx
    r8 = t114;

    // 0x141ccd0a9: mov rcx, r8
    rcx = v4203;

    // 0x141ccd0ac: shr rcx, 0x3c
    rcx = t115;

    // 0x141ccd0b0: mov r11, r8
    r11 = v4203;

    // 0x141ccd0b3: shr r11, 0x20
    r11 = t116;

    // 0x141ccd0b7: shr r11, cl
    r11 = t117;

    // 0x141ccd0c4: xor rcx, rax
    rcx = t118;

    // 0x141ccd0c7: xor r11, r8
    r11 = t119;

    // 0x141ccd0ca: imul r11, rdx
    r11 = t120;

    // 0x141ccd0ce: xor r11, r10
    r11 = t121;

    // 0x141ccd0db: xor rdx, r11
    rdx = t122;

    // 0x141ccd0e9: mov r12, r14
    r12 = v2796;

    // 0x141ccd0fd: sub r8, r15
    r8 = t123;

    // 0x141ccd10b: or rdx, rcx
    rdx = t124;

    // 0x141ccd112: sete al
    rax = t125;

    // 0x141ccd11f: mov r14, r9
    r14 = v4071;

    // 0x141ccd122: mov r11, r9
    r11 = v4071;

    // 0x141ccd125: xor r11, rdx
    r11 = t126;

    // 0x141ccd128: imul r11, rdx
    r11 = t127;

    // 0x141ccd12c: mov rcx, r11
    rcx = v4363;

    // 0x141ccd12f: shr rcx, 0x3c
    rcx = t128;

    // 0x141ccd133: mov rbx, r11
    rbx = v4363;

    // 0x141ccd136: shr rbx, 0x20
    rbx = t129;

    // 0x141ccd13a: shr rbx, cl
    rbx = t130;

    // 0x141ccd140: xor rbx, r11
    rbx = t131;

    // 0x141ccd143: imul rbx, rdx
    rbx = t132;

    // 0x141ccd147: xor rbx, r10
    rbx = t133;

    // 0x141ccd156: xor rdx, rbx
    rdx = t134;

    // 0x141ccd15d: sete cl
    rcx = t135;

    // 0x141ccd160: mov r9, rcx
    r9 = v4444;

    // 0x141ccd16d: mov r11, r14
    r11 = v4352;

    // 0x141ccd170: xor r11, rsi
    r11 = t136;

    // 0x141ccd173: imul r11, rsi
    r11 = t137;

    // 0x141ccd177: mov rcx, r11
    rcx = v4459;

    // 0x141ccd17a: shr rcx, 0x3c
    rcx = t138;

    // 0x141ccd17e: mov rdx, r11
    rdx = v4459;

    // 0x141ccd181: shr rdx, 0x20
    rdx = t139;

    // 0x141ccd185: shr rdx, cl
    rdx = t140;

    // 0x141ccd192: xor rdx, r11
    rdx = t141;

    // 0x141ccd195: imul rdx, rsi
    rdx = t142;

    // 0x141ccd199: xor rdx, r10
    rdx = t143;

    // 0x141ccd19c: sub rdx, r15
    rdx = t144;

    // 0x141ccd19f: sub rdx, r8
    rdx = v4526;

    // 0x141ccd1ac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3173;

    // 0x141ccd1b0: mov r10, rdi
    r10 = v4544;

    // 0x141ccd1b3: xor r10, rsi
    r10 = t145;

    // 0x141ccd1b6: imul r10, rsi
    r10 = t146;

    // 0x141ccd1ba: mov rcx, r10
    rcx = v4555;

    // 0x141ccd1bd: shr rcx, 0x3c
    rcx = t147;

    // 0x141ccd1c1: mov rax, r10
    rax = v4555;

    // 0x141ccd1c4: shr rax, 0x20
    rax = t148;

    // 0x141ccd1c8: shr rax, cl
    rax = t149;

    // 0x141ccd1d5: add r13, rdx
    r13 = t150;

    // 0x141ccd1d8: xor rax, r10
    rax = t151;

    // 0x141ccd1db: imul rax, rsi
    rax = t152;

    // 0x141ccd1e9: mov rsi, rdi
    rsi = v4544;

    // 0x141ccd1ec: xor rsi, rdx
    rsi = t153;

    // 0x141ccd1ef: imul rsi, rdx
    rsi = t154;

    // 0x141ccd1f3: mov rcx, rsi
    rcx = v4616;

    // 0x141ccd1f6: shr rcx, 0x3c
    rcx = t155;

    // 0x141ccd1fa: mov r10, rsi
    r10 = v4616;

    // 0x141ccd1fd: shr r10, 0x20
    r10 = t156;

    // 0x141ccd201: shr r10, cl
    r10 = t157;

    // 0x141ccd204: xor r10, rsi
    r10 = t158;

    // 0x141ccd207: imul r10, rdx
    r10 = t159;

    // 0x141ccd20b: xor r10, rax
    r10 = t160;

    // 0x141ccd218: xor rsi, r10
    rsi = t161;

    // 0x141ccd225: mov r10, rdi
    r10 = v4544;

    // 0x141ccd228: xor r10, rdx
    r10 = t162;

    // 0x141ccd22b: imul r10, rdx
    r10 = t163;

    // 0x141ccd22f: mov rcx, r10
    rcx = v4683;

    // 0x141ccd232: shr rcx, 0x3c
    rcx = t164;

    // 0x141ccd236: mov r11, r10
    r11 = v4683;

    // 0x141ccd239: shr r11, 0x20
    r11 = t165;

    // 0x141ccd23d: shr r11, cl
    r11 = t166;

    // 0x141ccd240: xor r11, r10
    r11 = t167;

    // 0x141ccd243: imul r11, rdx
    r11 = t168;

    // 0x141ccd247: xor r11, rax
    r11 = t169;

    // 0x141ccd254: xor rcx, r11
    rcx = t170;

    // 0x141ccd25e: mov r9, qword ptr [rbp - 0x80]
    r9 = v3015;

    // 0x141ccd269: add r10, r15
    r10 = v4115;

    // 0x141ccd276: sub rdx, r10
    rdx = t171;

    // 0x141ccd285: or rcx, rsi
    rcx = t172;

    // 0x141ccd288: sete bl
    rbx = t173;

    // 0x141ccd295: mov r14, rdi
    r14 = v4544;

    // 0x141ccd298: xor r14, rsi
    r14 = t174;

    // 0x141ccd29b: imul r14, rsi
    r14 = t175;

    // 0x141ccd29f: mov rcx, r14
    rcx = v4811;

    // 0x141ccd2a2: shr rcx, 0x3c
    rcx = t176;

    // 0x141ccd2a6: mov r11, r14
    r11 = v4811;

    // 0x141ccd2a9: shr r11, 0x20
    r11 = t177;

    // 0x141ccd2ad: shr r11, cl
    r11 = t178;

    // 0x141ccd2b3: xor r11, r14
    r11 = t179;

    // 0x141ccd2b6: imul r11, rsi
    r11 = t180;

    // 0x141ccd2ba: xor r11, rax
    r11 = t181;

    // 0x141ccd2cd: sete r12b
    r12 = t182;

    // 0x141ccd2db: xor rdi, r11
    rdi = t183;

    // 0x141ccd2de: imul rdi, r11
    rdi = t184;

    // 0x141ccd2e2: mov rcx, rdi
    rcx = v4893;

    // 0x141ccd2e5: shr rcx, 0x3c
    rcx = t185;

    // 0x141ccd2e9: mov r9, rdi
    r9 = v4893;

    // 0x141ccd2ec: shr r9, 0x20
    r9 = t186;

    // 0x141ccd2f0: shr r9, cl
    r9 = t187;

    // 0x141ccd2f9: xor r9, rdi
    r9 = t188;

    // 0x141ccd2fc: imul r9, r11
    r9 = t189;

    // 0x141ccd300: xor r9, rax
    r9 = t190;

    // 0x141ccd303: mov rax, r9
    rax = v4942;

    // 0x141ccd306: sub rax, r15
    rax = t191;

    // 0x141ccd309: sub rax, r8
    rax = v4951;

    // 0x141ccd30c: sub rax, r13
    rax = v4959;

    // 0x141ccd30f: sub rax, rdx
    rax = v4967;

    // 0x141ccd31c: add rcx, rax
    rcx = t192;

    // 0x141ccd31f: add r10, qword ptr [rbp - 0x50]
    r10 = t193;

    // 0x141ccd323: add r10, rdx
    r10 = v4993;

    // 0x141ccd330: add r11, r10
    r11 = t194;

    // 0x141ccd337: add r11, rcx
    r11 = v5011;

    // 0x141ccd344: mov r14, qword ptr [rbp - 0x68]
    r14 = v3545;

    // 0x141ccd348: and rcx, r14
    rcx = t195;

    // 0x141ccd34b: add rcx, rcx
    rcx = t196;

    // 0x141ccd358: add rax, r14
    rax = t197;

    // 0x141ccd35b: mov rdx, rax
    rdx = v5052;

    // 0x141ccd35e: sub rax, rcx
    rax = t198;

    // 0x141ccd361: mov r10, qword ptr [rbp - 0x10]
    r10 = v3093;

    // 0x141ccd365: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3160;

    // 0x141ccd36c: sub r10, rbx
    r10 = t199;

    // 0x141ccd36f: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3616;

    // 0x141ccd373: or rcx, qword ptr [rbp - 0x40]
    rcx = v5082;

    // 0x141ccd377: or rcx, qword ptr [rbp - 0x30]
    rcx = v5084;

    // 0x141ccd37b: imul rcx, r10
    rcx = t200;

    // 0x141ccd37f: mov r13, qword ptr [rbp - 0x18]
    r13 = v4490;

    // 0x141ccd383: or r13, qword ptr [rbp - 0x38]
    r13 = v4313;

    // 0x141ccd391: mov rsi, r14
    rsi = v5033;

    // 0x141ccd394: and rsi, r8
    rsi = t201;

    // 0x141ccd397: and rdx, r8
    rdx = t202;

    // 0x141ccd39a: mov rdi, r14
    rdi = v5033;

    // 0x141ccd39d: shr rdi, 0x27
    rdi = t203;

    // 0x141ccd3a1: shr r14, 0x26
    r14 = t204;

    // 0x141ccd3a5: and r14d, 0x771b3b
    r14 = t205;

    // 0x141ccd3af: adc edi, 0
    rdi = t206;

    // 0x141ccd3b2: and rax, r8
    rax = t207;

    // 0x141ccd3b8: sbb edi, r14d
    rdi = t208;

    // 0x141ccd3bb: add edi, 0x3b8d9d
    rdi = t209;

    // 0x141ccd3c1: shl rdi, 0x27
    rdi = t210;

    // 0x141ccd3c5: sub rax, rbx
    rax = t211;

    // 0x141ccd3c8: add rax, rdi
    rax = t212;

    // 0x141ccd3cb: lea rdx, [rcx + rbx]
    rdx = t213;

    // 0x141ccd3cf: sub rax, rcx
    rax = t214;

    // 0x141ccd3d2: mov rsi, r10
    rsi = v5074;

    // 0x141ccd3d5: sub rsi, rcx
    rsi = t215;

    // 0x141ccd3dc: add rdx, rax
    rdx = v5226;

    // 0x141ccd3df: sub rsi, rax
    rsi = v5238;

    // 0x141ccd3e2: mov r14, r12
    r14 = v4924;

    // 0x141ccd3e5: mov r10, qword ptr [rbp - 0x58]
    r10 = v4774;

    // 0x141ccd3e9: or r14, r10
    r14 = v5268;

    // 0x141ccd3f0: add rsi, rdx
    rsi = v5250;

    // 0x141ccd401: mov rax, qword ptr [rbp - 0x98]
    rax = v3147;

    // 0x141ccd419: mov rsi, rax
    rsi = v5311;

    // 0x141ccd41f: mov rdi, rax
    rdi = v5322;

    // 0x141ccd42e: mov rax, rcx
    rax = v5304;

    // 0x141ccd434: add rax, rdi
    rax = v5327;

    // 0x141ccd443: mov rsi, rax
    rsi = v5346;

    // 0x141ccd449: add rsi, rsi
    rsi = v5366;

    // 0x141ccd44c: add rcx, rax
    rcx = v5362;

    // 0x141ccd44f: mov rdi, rcx
    rdi = v5381;

    // 0x141ccd452: sub rcx, rsi
    rcx = v5381;

    // 0x141ccd458: mov rsi, rax
    rsi = v5346;

    // 0x141ccd464: mov rsi, rax
    rsi = v5346;

    // 0x141ccd4a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4426;

    // 0x141ccd4ac: or rdi, qword ptr [rbp - 0x78]
    rdi = t216;

    // 0x141ccd4b0: mov r15, qword ptr [rbp - 0xa0]
    r15 = v2673;

    // 0x141ccd4ba: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5281;

    // 0x141ccd4c2: setne bl
    rbx = t217;

    // 0x141ccd4c5: or bl, sil
    rbx = t218;

    // 0x141ccd4c8: and bl, al
    rbx = t219;

    // 0x141ccd4ca: movzx eax, bl
    rax = t220;

    // 0x141ccd4cd: or rax, r14
    rax = v5609;

    // 0x141ccd4d0: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3106;

    // 0x141ccd4d7: sub rsi, rdx
    rsi = t221;

    // 0x141ccd4da: imul rsi, rax
    rsi = t222;

    // 0x141ccd4de: add rsi, rdx
    rsi = t223;

    // 0x141ccd4ef: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2794;

    // 0x141ccd510: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2796;

    // 0x141ccd517: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x141ccd524: imul rsi, rax
    rsi = t224;

    // 0x141ccd52b: add rsi, rdi
    rsi = t225;

    // 0x141ccd532: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2815;

    // 0x141ccd539: or rsi, rcx
    rsi = v5733;

    // 0x141ccd53c: or rsi, r10
    rsi = v5735;

    // 0x141ccd53f: mov r10, qword ptr [rbp - 0x30]
    r10 = v4007;

    // 0x141ccd543: or rsi, r10
    rsi = v5742;

    // 0x141ccd546: or rsi, r12
    rsi = v5751;

    // 0x141ccd549: or rsi, r13
    rsi = v5758;

    // 0x141ccd556: imul rcx, rsi
    rcx = v5772;

    // 0x141ccd567: imul rsi, qword ptr [rbp - 0x20]
    rsi = v3119;

    // 0x141ccd570: add rdx, qword ptr [rbp - 0x28]
    rdx = t226;

    // 0x141ccd574: sub rdx, r8
    rdx = t227;

    // 0x141ccd577: imul rdx, rax
    rdx = t228;

    // 0x141ccd57b: add rdx, rdi
    rdx = t229;

    // 0x141ccd59c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3497;

    // 0x141ccd5a3: sub rcx, r8
    rcx = t230;

    // 0x141ccd5a6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3827;

    // 0x141ccd5ae: sub rax, r8
    rax = t231;

    // 0x141ccd5b1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3068;

    // 0x141ccd5b5: sub rax, rcx
    rax = v5869;

    // 0x141ccd5b8: sub rax, rsi
    rax = t232;

    // 0x141ccd5c5: add rdx, rax
    rdx = t233;

    // 0x141ccd5c8: add r8, rsi
    r8 = t234;

    // 0x141ccd5cb: add r8, rcx
    r8 = v5905;

    // 0x141ccd5d8: add rax, r8
    rax = t235;

    // 0x141ccd5df: add rax, rdx
    rax = v5923;

    // 0x141ccd5f3: add rax, r9
    rax = t236;

    // 0x141ccd5fa: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3134;

    // 0x141ccd611: add rcx, rax
    rcx = v5980;

    // 0x141ccd625: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3616;

    // 0x141ccd629: imul rax, rcx
    rax = t237;

    // 0x141ccd637: imul rdx, rcx
    rdx = t238;

    // 0x141ccd645: add rcx, rdx
    rcx = t239;

    // 0x141ccd64c: sub rdx, rcx
    rdx = v6017;

    // 0x141ccd659: add rsi, rdx
    rsi = t240;

    // 0x141ccd660: sub rdx, rsi
    rdx = v6035;

    // 0x141ccd66d: add rdi, rdx
    rdi = t241;

    // 0x141ccd675: sub rdx, rdi
    rdx = v6057;

    // 0x141ccd682: add r8, rdx
    r8 = t242;

    // 0x141ccd68a: sub rdx, r8
    rdx = v6079;

    // 0x141ccd697: add r9, rdx
    r9 = t243;

    // 0x141ccd69e: add rax, rbx
    rax = t244;

    // 0x141ccd6a1: add rax, rcx
    rax = v6123;

    // 0x141ccd6a4: add rax, rsi
    rax = v6131;

    // 0x141ccd6a7: add rax, rdi
    rax = v6139;

    // 0x141ccd6aa: add rax, r8
    rax = v6147;

    // 0x141ccd6ad: add rax, r9
    rax = v6155;

    // 0x141ccd6ba: add rcx, rax
    rcx = t245;

    // 0x141ccd6bd: add rcx, r11
    rcx = t246;

    // 0x141ccd6c0: mov r12, r15
    r12 = v5565;

    // 0x141ccd6ca: pop rbp
    rbp = v2057;

    // 0x14049a130: mov rsp, r12
    rsp = v6189;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5578;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5632;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5714;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5788;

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
    rax = v2406;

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
    rdx = v5823;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14049a140: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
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
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x140426308: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426caf15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426caf26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141cccbdd: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cccc09: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdeac0266bbafba87;

    // 0x141cccc0f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2815;

    // 0x141cccc23: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdeac0266bbafba88;

    // 0x141cccc37: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x141cccc52: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x141cccc7a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xd65b5dafc6d2d26b;

    // 0x141cccc7d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141cccc8d: cmp r14, r9
    *(bytes<0>*)<sym> = 0xd65b5dafc6d2d26c;

    // 0x141ccccc5: cmp r14, r9
    *(bytes<0>*)<sym> = 0x80c0d17c6f60ac4c;

    // 0x141cccccc: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3015;

    // 0x141cccce3: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0xe7;
    *(uint8_t*)0x7fff001fede6 = 0x47;
    *(uint8_t*)0x7fff001fede5 = 0xf3;
    *(uint8_t*)0x7fff001fede4 = 0x3b;
    *(uint8_t*)0x7fff001fede3 = 0x65;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0x7e;
    *(uint64_t*)0x7fff001fede0 = v3068;

    // 0x141ccccf3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t331;
    *(uint8_t*)0x7fff001fee26 = t332;
    *(uint8_t*)0x7fff001fee25 = t333;
    *(uint8_t*)0x7fff001fee24 = t334;
    *(uint8_t*)0x7fff001fee23 = t335;
    *(uint8_t*)0x7fff001fee22 = t336;
    *(uint8_t*)0x7fff001fee21 = t337;
    *(uint64_t*)0x7fff001fee20 = v3093;

    // 0x141ccccfc: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t338;
    *(uint8_t*)0x7fff001fed8e = t339;
    *(uint8_t*)0x7fff001fed8d = t340;
    *(uint8_t*)0x7fff001fed8c = t341;
    *(uint8_t*)0x7fff001fed8b = t342;
    *(uint8_t*)0x7fff001fed8a = t343;
    *(uint8_t*)0x7fff001fed89 = t344;
    *(uint64_t*)0x7fff001fed88 = v3106;

    // 0x141cccd08: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t345;
    *(uint8_t*)0x7fff001fee16 = t346;
    *(uint8_t*)0x7fff001fee15 = t347;
    *(uint8_t*)0x7fff001fee14 = t348;
    *(uint8_t*)0x7fff001fee13 = t349;
    *(uint8_t*)0x7fff001fee12 = t350;
    *(uint8_t*)0x7fff001fee11 = t351;
    *(uint64_t*)0x7fff001fee10 = v3119;

    // 0x141cccd1c: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v3134;

    // 0x141cccd2b: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3147;

    // 0x141cccd3a: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t352;
    *(uint8_t*)0x7fff001feda6 = t353;
    *(uint8_t*)0x7fff001feda5 = t354;
    *(uint8_t*)0x7fff001feda4 = t355;
    *(uint8_t*)0x7fff001feda3 = t356;
    *(uint8_t*)0x7fff001feda2 = t357;
    *(uint8_t*)0x7fff001feda1 = t358;
    *(uint64_t*)0x7fff001feda0 = v3160;

    // 0x141cccd49: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t359;
    *(uint8_t*)0x7fff001fee0e = t360;
    *(uint8_t*)0x7fff001fee0d = t361;
    *(uint8_t*)0x7fff001fee0c = t362;
    *(uint8_t*)0x7fff001fee0b = t363;
    *(uint8_t*)0x7fff001fee0a = t364;
    *(uint8_t*)0x7fff001fee09 = t365;
    *(uint64_t*)0x7fff001fee08 = v3173;

    // 0x141cccd82: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = v1039;
    *(uint8_t*)0x7fff001ff00e = v1037;
    *(uint8_t*)0x7fff001ff00d = v1035;
    *(uint8_t*)0x7fff001ff00c = v1033;
    *(uint8_t*)0x7fff001ff00b = v1031;
    *(uint8_t*)0x7fff001ff00a = v1029;
    *(uint8_t*)0x7fff001ff009 = v1027;
    *(uint64_t*)0x7fff001ff008 = v3227;

    // 0x141cccda1: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x141ccce63: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t366;
    *(uint8_t*)0x7fff001fedae = t367;
    *(uint8_t*)0x7fff001fedad = t368;
    *(uint8_t*)0x7fff001fedac = t369;
    *(uint8_t*)0x7fff001fedab = t370;
    *(uint8_t*)0x7fff001fedaa = t371;
    *(uint8_t*)0x7fff001feda9 = t372;
    *(uint64_t*)0x7fff001feda8 = v3497;

    // 0x141cccebb: cmp rbx, rax
    *(bytes<0>*)<sym> = t373;

    // 0x141cccec6: and eax, edx
    *(bytes<0>*)<sym> = t374;

    // 0x141cccecb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t375;
    *(uint8_t*)0x7fff001fedee = t376;
    *(uint8_t*)0x7fff001feded = t377;
    *(uint8_t*)0x7fff001fedec = t378;
    *(uint8_t*)0x7fff001fedeb = t379;
    *(uint8_t*)0x7fff001fedea = t380;
    *(uint8_t*)0x7fff001fede9 = t381;
    *(uint64_t*)0x7fff001fede8 = v3616;

    // 0x141cccf7d: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3827;

    // 0x141cccfa5: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t382;
    *(uint8_t*)0x7fff001fedce = t383;
    *(uint8_t*)0x7fff001fedcd = t384;
    *(uint8_t*)0x7fff001fedcc = t385;
    *(uint8_t*)0x7fff001fedcb = t386;
    *(uint8_t*)0x7fff001fedca = t387;
    *(uint8_t*)0x7fff001fedc9 = t388;
    *(uint64_t*)0x7fff001fedc8 = v3545;

    // 0x141cccfda: cmp r13, rcx
    *(bytes<0>*)<sym> = t389;

    // 0x141ccd00e: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4007;

    // 0x141ccd0e3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x4;

    // 0x141ccd0ec: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x3c;
    *(uint8_t*)0x7fff001fedd6 = 0x81;
    *(uint8_t*)0x7fff001fedd5 = 0xe6;
    *(uint8_t*)0x7fff001fedd4 = 0x3e;
    *(uint8_t*)0x7fff001fedd3 = 0x75;
    *(uint8_t*)0x7fff001fedd2 = 0x54;
    *(uint8_t*)0x7fff001fedd1 = 0xd3;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x141ccd103: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4313;

    // 0x141ccd10e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t390;
    *(uint8_t*)0x7fff001fedbe = t391;
    *(uint8_t*)0x7fff001fedbd = t392;
    *(uint8_t*)0x7fff001fedbc = t393;
    *(uint8_t*)0x7fff001fedbb = t394;
    *(uint8_t*)0x7fff001fedba = t395;
    *(uint8_t*)0x7fff001fedb9 = t396;
    *(uint64_t*)0x7fff001fedb8 = v4330;

    // 0x141ccd159: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t397;
    *(uint8_t*)0x7fff001fedc6 = t398;
    *(uint8_t*)0x7fff001fedc5 = t399;
    *(uint8_t*)0x7fff001fedc4 = t400;
    *(uint8_t*)0x7fff001fedc3 = t401;
    *(uint8_t*)0x7fff001fedc2 = t402;
    *(uint8_t*)0x7fff001fedc1 = t403;
    *(uint64_t*)0x7fff001fedc0 = v4426;

    // 0x141ccd18e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4490;

    // 0x141ccd27d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4774;

    // 0x141ccd2ca: cmp r11, rcx
    *(bytes<0>*)<sym> = t404;

    // 0x141ccd3a5: and r14d, 0x771b3b
    *(bytes<0>*)<sym> = t405;

    // 0x141ccd3ac: cmp rdx, rsi
    *(bytes<0>*)<sym> = t406;

    // 0x141ccd3af: adc edi, 0
    *(bytes<0>*)<sym> = t407;

    // 0x141ccd3b5: cmp rdx, rax
    *(bytes<0>*)<sym> = t408;

    // 0x141ccd3b8: sbb edi, r14d
    *(bytes<0>*)<sym> = t409;

    // 0x141ccd3bb: add edi, 0x3b8d9d
    *(bytes<0>*)<sym> = t410;

    // 0x141ccd3f3: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t411;
    *(uint8_t*)0x7fff001fee26 = t412;
    *(uint8_t*)0x7fff001fee25 = t413;
    *(uint8_t*)0x7fff001fee24 = t414;
    *(uint8_t*)0x7fff001fee23 = t415;
    *(uint8_t*)0x7fff001fee22 = t416;
    *(uint8_t*)0x7fff001fee21 = t417;
    *(uint64_t*)0x7fff001fee20 = v5281;

    // 0x141ccd47b: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ccd483: cmp rdi, rsi
    *(bytes<0>*)<sym> = v5438;

    // 0x141ccd4b7: mov qword ptr [r15], r11
    *(uint8_t*)0x7fff001fee47 = t418;
    *(uint8_t*)0x7fff001fee46 = t419;
    *(uint8_t*)0x7fff001fee45 = t420;
    *(uint8_t*)0x7fff001fee44 = t421;
    *(uint8_t*)0x7fff001fee43 = t422;
    *(uint8_t*)0x7fff001fee42 = t423;
    *(uint8_t*)0x7fff001fee41 = t424;
    *(uint64_t*)0x7fff001fee40 = v5023;

    // 0x141ccd4be: mov qword ptr [r15 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v5578;

    // 0x141ccd4ca: movzx eax, bl
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x141ccd4e1: mov qword ptr [r15 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t434;
    *(uint8_t*)0x7fff001fee76 = t435;
    *(uint8_t*)0x7fff001fee75 = t436;
    *(uint8_t*)0x7fff001fee74 = t437;
    *(uint8_t*)0x7fff001fee73 = t438;
    *(uint8_t*)0x7fff001fee72 = t439;
    *(uint8_t*)0x7fff001fee71 = t440;
    *(uint64_t*)0x7fff001fee70 = v5632;

    // 0x141ccd52e: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t441;
    *(uint8_t*)0x7fff001fee8e = t442;
    *(uint8_t*)0x7fff001fee8d = t443;
    *(uint8_t*)0x7fff001fee8c = t444;
    *(uint8_t*)0x7fff001fee8b = t445;
    *(uint8_t*)0x7fff001fee8a = t446;
    *(uint8_t*)0x7fff001fee89 = t447;
    *(uint64_t*)0x7fff001fee88 = v5714;

    // 0x141ccd56c: mov qword ptr [r15 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t448;
    *(uint8_t*)0x7fff001fee96 = t449;
    *(uint8_t*)0x7fff001fee95 = t450;
    *(uint8_t*)0x7fff001fee94 = t451;
    *(uint8_t*)0x7fff001fee93 = t452;
    *(uint8_t*)0x7fff001fee92 = t453;
    *(uint8_t*)0x7fff001fee91 = t454;
    *(uint64_t*)0x7fff001fee90 = v5788;

    // 0x141ccd57e: mov qword ptr [r15 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t455;
    *(uint8_t*)0x7fff001fefb6 = t456;
    *(uint8_t*)0x7fff001fefb5 = t457;
    *(uint8_t*)0x7fff001fefb4 = t458;
    *(uint8_t*)0x7fff001fefb3 = t459;
    *(uint8_t*)0x7fff001fefb2 = t460;
    *(uint8_t*)0x7fff001fefb1 = t461;
    *(uint64_t*)0x7fff001fefb0 = v5823;

    // 0x141ccd5e2: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t462;
    *(uint8_t*)0x7fff001fefde = t463;
    *(uint8_t*)0x7fff001fefdd = t464;
    *(uint8_t*)0x7fff001fefdc = t465;
    *(uint8_t*)0x7fff001fefdb = t466;
    *(uint8_t*)0x7fff001fefda = t467;
    *(uint8_t*)0x7fff001fefd9 = t468;
    *(uint64_t*)0x7fff001fefd8 = v5935;

    // 0x141ccd614: mov qword ptr [r15 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x39;
    *(uint64_t*)0x7fff001fefe0 = v5988;

    // 0x14049a133: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x14049a138;

    // 0x14049a140: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x14049a144;

    // 0x1956: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
