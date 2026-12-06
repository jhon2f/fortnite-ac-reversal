# Devirtualized pseudocode — chain driver_14048b380

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048b380` |
| seed | `0xf3c2dc19aa564b1e` |
| insns_emulated | `3171` |
| expected_insns | `556` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef3a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 541 |
| raw mem_writes | 5997 |
| stmts after lifting | 1516 |
| constant-only writes before fold | 733 |
| constant-only writes after fold  | 733 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 306 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef3aa
```

## CSE common sub-expressions

```
    t1 = (v3280 ^ v3276)
    t2 = (v3282 * v3276)
    t3 = (v3293 >> 0x3c)
    t4 = (v3302 >> 0x20)
    t5 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
    t6 = (v3311 ^ v3289)
    t7 = (v3341 * v3276)
    t8 = (v3354 ^ v3352)
    t9 = (v3358 * v3352)
   t10 = (v3369 >> 0x3c)
   t11 = (v3378 >> 0x20)
   t12 = (v3380 >> (zext<64>(extract<7:0>(v3371)) & 0x3f))
   t13 = (v3387 ^ v3365)
   t14 = (v3394 * v3352)
   t15 = (v3348 ^ v3401)
   t16 = (v3414 ^ v3412)
   t17 = (v3416 * v3412)
   t18 = (v3427 >> 0x3c)
   t19 = (v3436 >> 0x20)
   t20 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
   t21 = (v3452 + v3405)
   t22 = (v3445 ^ v3423)
   t23 = (v3462 * v3412)
   t24 = (v3469 ^ v3401)
   t25 = (v3482 ^ v3480)
   t26 = (v3495 * v3480)
   t27 = (v3506 >> 0x3c)
   t28 = (v3515 >> 0x20)
   t29 = (v3517 >> (zext<64>(extract<7:0>(v3508)) & 0x3f))
   t30 = (v3531 ^ v3473)
   t31 = (v3524 ^ v3502)
   t32 = (v3540 * v3480)
   t33 = (v3547 ^ v3401)
   t34 = (v3558 ^ v3551)
   t35 = (v3588 + v3569)
   t36 = (v3560 | v3533)
   t37 = concat(0x0, ((v3642 == 1) ? 0x1 : 0x0))
   t38 = (v3648 ^ v3646)
   t39 = (v3650 * v3646)
   t40 = (v3661 >> 0x3c)
   t41 = (v3670 >> 0x20)
   t42 = (v3672 >> (zext<64>(extract<7:0>(v3663)) & 0x3f))
   t43 = (v3679 ^ v3657)
   t44 = (v3686 * v3646)
   t45 = (v3693 ^ v3401)
   t46 = concat(0x0, ((v3719 == 1) ? 0x1 : 0x0))
   t47 = (v3729 ^ v3727)
   t48 = (v3733 * v3727)
   t49 = (v3744 >> 0x3c)
   t50 = (v3753 >> 0x20)
   t51 = (v3755 >> (zext<64>(extract<7:0>(v3746)) & 0x3f))
   t52 = zext<?>(v3769)
   t53 = (v3762 ^ v3740)
   t54 = (v3790 * v3727)
   t55 = (v3803 ^ v3801)
   t56 = (v3805 * v3801)
   t57 = (v3816 >> 0x3c)
   t58 = (v3825 >> 0x20)
   t59 = (v3827 >> (zext<64>(extract<7:0>(v3818)) & 0x3f))
   t60 = (v3834 ^ v3812)
   t61 = (v3841 * v3801)
   t62 = (v3797 ^ v3848)
   t63 = (v3861 ^ v3859)
   t64 = (v3865 * v3859)
   t65 = (v3876 >> 0x3c)
   t66 = (v3885 >> 0x20)
   t67 = (v3887 >> (zext<64>(extract<7:0>(v3878)) & 0x3f))
   t68 = (v3901 ^ v3852)
   t69 = (v3894 ^ v3872)
   t70 = (v3910 * v3859)
   t71 = (v3917 ^ v3848)
   t72 = (v3928 ^ v3921)
   t73 = (v3454 * v3777)
   t74 = (v3950 - v3937)
   t75 = (v3930 | v3903)
   t76 = concat(0x0, ((v3982 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v3982 == 1) ? 0x1 : 0x0) & 0x1))
   t78 = (v3995 ^ v3993)
   t79 = (v4008 * v3993)
   t80 = (v4019 >> 0x3c)
   t81 = (v4028 >> 0x20)
   t82 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t83 = (v4037 ^ v4015)
   t84 = (v4044 * v3993)
   t85 = (v4051 ^ v3848)
   t86 = concat(0x0, ((v4077 == 1) ? 0x1 : 0x0))
   t87 = (v4085 ^ v4083)
   t88 = (v4087 * v4083)
   t89 = (v4098 >> 0x3c)
   t90 = (v4107 >> 0x20)
   t91 = (v4109 >> (zext<64>(extract<7:0>(v4100)) & 0x3f))
   t92 = zext<?>(v4124)
   t93 = zext<?>(v4127)
   t94 = (v4116 ^ v4094)
   t95 = (v4146 * v4083)
   t96 = (v4153 ^ v3848)
   t97 = (v3973 + v3937)
   t98 = (v4183 - v4175)
   t99 = (v4193 + v4185)
  t100 = (v4195 * v4128)
  t101 = (v4211 ^ v4209)
  t102 = (v4215 * v4209)
  t103 = (v4226 >> 0x3c)
  t104 = (v4235 >> 0x20)
  t105 = (v4237 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
  t106 = (v4251 - v4175)
  t107 = (v4253 - v4203)
  t108 = (v4244 ^ v4222)
  t109 = (v4269 * v4209)
  t110 = (v4282 ^ v4280)
  t111 = (v4284 * v4280)
  t112 = (v4295 >> 0x3c)
  t113 = (v4304 >> 0x20)
  t114 = (v4306 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
  t115 = (v4313 ^ v4291)
  t116 = (v4320 * v4280)
  t117 = (v4276 ^ v4327)
  t118 = (v4340 ^ v4338)
  t119 = (v4344 * v4338)
  t120 = (v4355 >> 0x3c)
  t121 = (v4364 >> 0x20)
  t122 = (v4366 >> (zext<64>(extract<7:0>(v4357)) & 0x3f))
  t123 = (v4380 ^ v4331)
  t124 = (v4373 ^ v4351)
  t125 = (v4389 * v4338)
  t126 = (v4396 ^ v4327)
  t127 = (v4407 ^ v4400)
  t128 = (v4409 | v4382)
  t129 = concat(extract<63:8>(v4446), ((v4451 == 1) ? 0x1 : 0x0))
  t130 = (v4457 ^ v4455)
  t131 = (v4472 * v4455)
  t132 = (v4483 >> 0x3c)
  t133 = (v4492 >> 0x20)
  t134 = (v4494 >> (zext<64>(extract<7:0>(v4485)) & 0x3f))
  t135 = concat(extract<63:8>(v4446), (((v4451 == 1) ? 0x1 : 0x0) & 0x1))
  t136 = (v4501 ^ v4479)
  t137 = (v4580 * v4455)
  t138 = (v4587 ^ v4327)
  t139 = concat(0x0, ((v4613 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v4618)
  t141 = zext<?>(v4621)
  t142 = (v4459 ^ v4629)
  t143 = (v4631 * v4629)
  t144 = (v4642 >> 0x3c)
  t145 = (v4651 >> 0x20)
  t146 = (v4653 >> (zext<64>(extract<7:0>(v4644)) & 0x3f))
  t147 = (v4660 ^ v4638)
  t148 = (v4667 * v4629)
  t149 = (v4674 ^ v4327)
  t150 = (v4719 + v4678)
  t151 = (v4678 - v4175)
  t152 = (v4735 - v4203)
  t153 = (v4743 - v4442)
  t154 = (v4759 + v4751)
  t155 = (v4175 + v4705)
  t156 = (v4769 + v4203)
  t157 = (v4777 + v4442)
  t158 = (v4793 + v4785)
  t159 = (v4761 * v4622)
  t160 = (v4795 + v4803)
  t161 = (v4835 | v4128)
  t162 = (v4844 * v4846)
  t163 = (v4852 + v4848)
  t164 = (v4854 * v4837)
  t165 = (v4848 - v4862)
  t166 = (v4885 + v4877)
  t167 = (v4877 - v4897)
  t168 = (v4909 + v4901)
  t169 = (v4925 * v4622)
  t170 = (v4963 * v4622)
  t171 = (v4727 * v4622)
  t172 = (v4919 * v4622)
  t173 = (v4622 | v4895)
  t174 = (v5012 + v5014)
  t175 = (v5024 - v4828)
  t176 = (v5034 | v4846)
  t177 = (v5026 * v5036)
  t178 = (v5016 - v4828)
  t179 = (v5047 - v5043)
  t180 = (v5055 * v5005)
  t181 = (v5043 + v5079)
  t182 = (v5087 + v5067)
  t183 = (v5129 - v5014)
  t184 = (v5141 - v5139)
  t185 = (v5131 * v5036)
  t186 = (v5036 | v5005)
  t187 = (v5143 * v5155)
  t188 = (v5162 + v5139)
  t189 = (v5187 * v5155)
  t190 = (v5195 + v5079)
  t191 = (v4929 + v2792)
  t192 = (v4971 + v5239)
  t193 = (v5266 - v5014)
  t194 = (v5268 - v5151)
  t195 = (v5276 * v5005)
  t196 = (v5284 + v5151)
  t197 = (v5288 + v5014)
  t198 = (v5317 + v4975)
  t199 = (v5346 + v4157)
  t200 = (v5348 * v4128)
  t201 = (v5374 + v5356)
  t202 = (v5401 * v3770)
  t203 = (v5403 + v5360)
  t204 = (v5407 + v4862)
  t205 = (v5415 + v4897)
  t206 = (v5423 + v4990)
  t207 = (v5439 + v5431)
  t208 = (v5441 + v4807)
  t209 = extract<63:56>(v2048)
  t210 = extract<55:48>(v2048)
  t211 = extract<47:40>(v2048)
  t212 = extract<39:32>(v2048)
  t213 = extract<31:24>(v2048)
  t214 = extract<23:16>(v2048)
  t215 = extract<15:8>(v2048)
  t216 = extract<63:56>(v2050)
  t217 = extract<55:48>(v2050)
  t218 = extract<47:40>(v2050)
  t219 = extract<39:32>(v2050)
  t220 = extract<31:24>(v2050)
  t221 = extract<23:16>(v2050)
  t222 = extract<15:8>(v2050)
  t223 = extract<63:56>(v2054)
  t224 = extract<55:48>(v2054)
  t225 = extract<47:40>(v2054)
  t226 = extract<39:32>(v2054)
  t227 = extract<31:24>(v2054)
  t228 = extract<23:16>(v2054)
  t229 = extract<15:8>(v2054)
  t230 = extract<63:56>(v2058)
  t231 = extract<55:48>(v2058)
  t232 = extract<47:40>(v2058)
  t233 = extract<39:32>(v2058)
  t234 = extract<31:24>(v2058)
  t235 = extract<23:16>(v2058)
  t236 = extract<15:8>(v2058)
  t237 = extract<63:56>(v2056)
  t238 = extract<55:48>(v2056)
  t239 = extract<47:40>(v2056)
  t240 = extract<39:32>(v2056)
  t241 = extract<31:24>(v2056)
  t242 = extract<23:16>(v2056)
  t243 = extract<15:8>(v2056)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2053)
  t252 = extract<55:48>(v2053)
  t253 = extract<47:40>(v2053)
  t254 = extract<39:32>(v2053)
  t255 = extract<31:24>(v2053)
  t256 = extract<23:16>(v2053)
  t257 = extract<15:8>(v2053)
  t258 = extract<63:56>(v2055)
  t259 = extract<55:48>(v2055)
  t260 = extract<47:40>(v2055)
  t261 = extract<39:32>(v2055)
  t262 = extract<31:24>(v2055)
  t263 = extract<23:16>(v2055)
  t264 = extract<15:8>(v2055)
  t265 = extract<63:56>(v2057)
  t266 = extract<55:48>(v2057)
  t267 = extract<47:40>(v2057)
  t268 = extract<39:32>(v2057)
  t269 = extract<31:24>(v2057)
  t270 = extract<23:16>(v2057)
  t271 = extract<15:8>(v2057)
  t272 = extract<63:56>(v2403)
  t273 = extract<55:48>(v2403)
  t274 = extract<47:40>(v2403)
  t275 = extract<39:32>(v2403)
  t276 = extract<31:24>(v2403)
  t277 = extract<23:16>(v2403)
  t278 = extract<15:8>(v2403)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v3356)
  t294 = extract<55:48>(v3356)
  t295 = extract<47:40>(v3356)
  t296 = extract<39:32>(v3356)
  t297 = extract<31:24>(v3356)
  t298 = extract<23:16>(v3356)
  t299 = extract<15:8>(v3356)
  t300 = extract<63:56>(v3590)
  t301 = extract<55:48>(v3590)
  t302 = extract<47:40>(v3590)
  t303 = extract<39:32>(v3590)
  t304 = extract<31:24>(v3590)
  t305 = extract<23:16>(v3590)
  t306 = extract<15:8>(v3590)
  t307 = (v3697 - v3704)
  t308 = (extract<31:0>(v3723) & extract<31:0>(v3644))
  t309 = extract<63:56>(v3770)
  t310 = extract<55:48>(v3770)
  t311 = extract<47:40>(v3770)
  t312 = extract<39:32>(v3770)
  t313 = extract<31:24>(v3769)
  t314 = extract<23:16>(v3769)
  t315 = extract<15:8>(v3769)
  t316 = extract<63:56>(v3863)
  t317 = extract<55:48>(v3863)
  t318 = extract<47:40>(v3863)
  t319 = extract<39:32>(v3863)
  t320 = extract<31:24>(v3863)
  t321 = extract<23:16>(v3863)
  t322 = extract<15:8>(v3863)
  t323 = (v4055 - v4062)
  t324 = (((v3982 == 1) ? 0x1 : 0x0) & 0x1)
  t325 = zext<?>(v4123)
  t326 = (extract<31:0>(v4081) & v4124)
  t327 = extract<63:56>(v4128)
  t328 = extract<55:48>(v4128)
  t329 = extract<47:40>(v4128)
  t330 = extract<39:32>(v4128)
  t331 = extract<31:24>(v4127)
  t332 = extract<23:16>(v4127)
  t333 = extract<15:8>(v4127)
  t334 = extract<63:56>(v4157)
  t335 = extract<55:48>(v4157)
  t336 = extract<47:40>(v4157)
  t337 = extract<39:32>(v4157)
  t338 = extract<31:24>(v4157)
  t339 = extract<23:16>(v4157)
  t340 = extract<15:8>(v4157)
  t341 = extract<63:56>(v4342)
  t342 = extract<55:48>(v4342)
  t343 = extract<47:40>(v4342)
  t344 = extract<39:32>(v4342)
  t345 = extract<31:24>(v4342)
  t346 = extract<23:16>(v4342)
  t347 = extract<15:8>(v4342)
  t348 = extract<63:56>(v4521)
  t349 = extract<55:48>(v4521)
  t350 = extract<47:40>(v4521)
  t351 = extract<39:32>(v4521)
  t352 = extract<31:24>(v4521)
  t353 = extract<23:16>(v4521)
  t354 = extract<15:8>(v4521)
  t355 = extract<63:56>(v4545)
  t356 = extract<55:48>(v4545)
  t357 = extract<47:40>(v4545)
  t358 = extract<39:32>(v4545)
  t359 = extract<31:24>(v4545)
  t360 = extract<23:16>(v4545)
  t361 = extract<15:8>(v4545)
  t362 = (v4591 - v4598)
  t363 = (((v4451 == 1) ? 0x1 : 0x0) & 0x1)
  t364 = zext<?>(v4617)
  t365 = (extract<31:0>(v4615) & v4618)
  t366 = extract<63:56>(v4807)
  t367 = extract<55:48>(v4807)
  t368 = extract<47:40>(v4807)
  t369 = extract<39:32>(v4807)
  t370 = extract<31:24>(v4807)
  t371 = extract<23:16>(v4807)
  t372 = extract<15:8>(v4807)
  t373 = extract<63:56>(v4862)
  t374 = extract<55:48>(v4862)
  t375 = extract<47:40>(v4862)
  t376 = extract<39:32>(v4862)
  t377 = extract<31:24>(v4862)
  t378 = extract<23:16>(v4862)
  t379 = extract<15:8>(v4862)
  t380 = extract<63:56>(v4975)
  t381 = extract<55:48>(v4975)
  t382 = extract<47:40>(v4975)
  t383 = extract<39:32>(v4975)
  t384 = extract<31:24>(v4975)
  t385 = extract<23:16>(v4975)
  t386 = extract<15:8>(v4975)
  t387 = extract<63:56>(v4990)
  t388 = extract<55:48>(v4990)
  t389 = extract<47:40>(v4990)
  t390 = extract<39:32>(v4990)
  t391 = extract<31:24>(v4990)
  t392 = extract<23:16>(v4990)
  t393 = extract<15:8>(v4990)
  t394 = extract<63:56>(v5105)
  t395 = extract<55:48>(v5105)
  t396 = extract<47:40>(v5105)
  t397 = extract<39:32>(v5105)
  t398 = extract<31:24>(v5105)
  t399 = extract<23:16>(v5105)
  t400 = extract<15:8>(v5105)
  t401 = extract<63:56>(v5095)
  t402 = extract<55:48>(v5095)
  t403 = extract<47:40>(v5095)
  t404 = extract<39:32>(v5095)
  t405 = extract<31:24>(v5095)
  t406 = extract<23:16>(v5095)
  t407 = extract<15:8>(v5095)
  t408 = extract<63:56>(v5166)
  t409 = extract<55:48>(v5166)
  t410 = extract<47:40>(v5166)
  t411 = extract<39:32>(v5166)
  t412 = extract<31:24>(v5166)
  t413 = extract<23:16>(v5166)
  t414 = extract<15:8>(v5166)
  t415 = extract<63:56>(v5199)
  t416 = extract<55:48>(v5199)
  t417 = extract<47:40>(v5199)
  t418 = extract<39:32>(v5199)
  t419 = extract<31:24>(v5199)
  t420 = extract<23:16>(v5199)
  t421 = extract<15:8>(v5199)
  t422 = extract<63:56>(v5218)
  t423 = extract<55:48>(v5218)
  t424 = extract<47:40>(v5218)
  t425 = extract<39:32>(v5218)
  t426 = extract<31:24>(v5218)
  t427 = extract<23:16>(v5218)
  t428 = extract<15:8>(v5218)
  t429 = extract<63:56>(v5247)
  t430 = extract<55:48>(v5247)
  t431 = extract<47:40>(v5247)
  t432 = extract<39:32>(v5247)
  t433 = extract<31:24>(v5247)
  t434 = extract<23:16>(v5247)
  t435 = extract<15:8>(v5247)
  t436 = extract<63:56>(v5296)
  t437 = extract<55:48>(v5296)
  t438 = extract<47:40>(v5296)
  t439 = extract<39:32>(v5296)
  t440 = extract<31:24>(v5296)
  t441 = extract<23:16>(v5296)
  t442 = extract<15:8>(v5296)
  t443 = extract<63:56>(v5325)
  t444 = extract<55:48>(v5325)
  t445 = extract<47:40>(v5325)
  t446 = extract<39:32>(v5325)
  t447 = extract<31:24>(v5325)
  t448 = extract<23:16>(v5325)
  t449 = extract<15:8>(v5325)
  t450 = extract<63:56>(v5382)
  t451 = extract<55:48>(v5382)
  t452 = extract<47:40>(v5382)
  t453 = extract<39:32>(v5382)
  t454 = extract<31:24>(v5382)
  t455 = extract<23:16>(v5382)
  t456 = extract<15:8>(v5382)
  t457 = extract<7:0>(v5515)
  t458 = (0x2 * extract<7:0>(v5515))
  t459 = (0x3 * extract<7:0>(v5515))
  t460 = (0x4 * extract<7:0>(v5515))
  t461 = (0x5 * extract<7:0>(v5515))
  t462 = (0x6 * extract<7:0>(v5515))
  t463 = (0x7 * extract<7:0>(v5515))
  t464 = (0x8 * extract<7:0>(v5515))
  t465 = (0x9 * extract<7:0>(v5515))
  t466 = (0xa * extract<7:0>(v5515))
  t467 = (0xb * extract<7:0>(v5515))
  t468 = (0xc * extract<7:0>(v5515))
  t469 = (0xd * extract<7:0>(v5515))
  t470 = (0xe * extract<7:0>(v5515))
  t471 = (0xf * extract<7:0>(v5515))
  t472 = (0x10 * extract<7:0>(v5515))
  t473 = (0x11 * extract<7:0>(v5515))
  t474 = (0x12 * extract<7:0>(v5515))
  t475 = (0x13 * extract<7:0>(v5515))
  t476 = (0x14 * extract<7:0>(v5515))
  t477 = (0x15 * extract<7:0>(v5515))
  t478 = (0x16 * extract<7:0>(v5515))
  t479 = (0x17 * extract<7:0>(v5515))
  t480 = (0x18 * extract<7:0>(v5515))
  t481 = (0x19 * extract<7:0>(v5515))
  t482 = (0x1a * extract<7:0>(v5515))
  t483 = (0x1b * extract<7:0>(v5515))
  t484 = (0x1c * extract<7:0>(v5515))
  t485 = (0x1d * extract<7:0>(v5515))
  t486 = (0x1e * extract<7:0>(v5515))
  t487 = (0x1f * extract<7:0>(v5515))
  t488 = (0x20 * extract<7:0>(v5515))
  t489 = (0x21 * extract<7:0>(v5515))
  t490 = (0x22 * extract<7:0>(v5515))
  t491 = (0x23 * extract<7:0>(v5515))
  t492 = (0x24 * extract<7:0>(v5515))
  t493 = (0x25 * extract<7:0>(v5515))
  t494 = (0x26 * extract<7:0>(v5515))
  t495 = (0x27 * extract<7:0>(v5515))
  t496 = (0x28 * extract<7:0>(v5515))
  t497 = (0x29 * extract<7:0>(v5515))
  t498 = (0x2a * extract<7:0>(v5515))
  t499 = (0x2b * extract<7:0>(v5515))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fb237d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14143c4f9: mov rbp, rsp
    rbp = v2770;

    // 0x14143c503: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14143c50b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14143c513: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x14143c556: imul rcx, r10
    rcx = v2846;

    // 0x14143c56e: mov r9, r8
    r9 = v2875;

    // 0x14143c57e: mov r8, rdx
    r8 = v2796;

    // 0x14143c594: imul rdx, r9
    rdx = v2908;

    // 0x14143c598: mov r11, r9
    r11 = v2877;

    // 0x14143c5a2: mov r14, rdi
    r14 = v2792;

    // 0x14143c5bc: mov r15, r8
    r15 = v2888;

    // 0x14143c5de: mov rax, rsi
    rax = v3001;

    // 0x14143c5e4: mov rdi, rax
    rdi = v3012;

    // 0x14143c5fb: mov rax, rcx
    rax = v2994;

    // 0x14143c601: add rax, rdi
    rax = v3017;

    // 0x14143c611: lea rcx, [rax + rsi]
    rcx = v3048;

    // 0x14143c615: mov r8, rax
    r8 = v3040;

    // 0x14143c61b: add r8, r8
    r8 = v3062;

    // 0x14143c61e: mov rdi, rcx
    rdi = v3058;

    // 0x14143c621: sub rcx, r8
    rcx = v3058;

    // 0x14143c624: mov r8, rax
    r8 = v3040;

    // 0x14143c65a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x14143c662: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14143c688: mov rcx, rdx
    rcx = v3218;

    // 0x14143c6a8: mov r13, rcx
    r13 = v3266;

    // 0x14143c6b5: mov r9, rdi
    r9 = v3172;

    // 0x14143c6b8: mov r8, rdi
    r8 = v3172;

    // 0x14143c6bb: xor r8, rsi
    r8 = t1;

    // 0x14143c6be: imul r8, rsi
    r8 = t2;

    // 0x14143c6c2: mov rcx, r8
    rcx = v3289;

    // 0x14143c6c5: shr rcx, 0x3c
    rcx = t3;

    // 0x14143c6c9: mov rdi, r8
    rdi = v3289;

    // 0x14143c6cc: shr rdi, 0x20
    rdi = t4;

    // 0x14143c6d0: shr rdi, cl
    rdi = t5;

    // 0x14143c6d3: imul rax, r11
    rax = v3256;

    // 0x14143c6de: xor rdi, r8
    rdi = t6;

    // 0x14143c6e1: imul rdi, rsi
    rdi = t7;

    // 0x14143c6ef: mov r8, r9
    r8 = v3278;

    // 0x14143c6f2: mov r13, r9
    r13 = v3278;

    // 0x14143c6f5: xor r8, rsi
    r8 = t8;

    // 0x14143c6f8: imul r8, rsi
    r8 = t9;

    // 0x14143c6fc: mov rcx, r8
    rcx = v3365;

    // 0x14143c6ff: shr rcx, 0x3c
    rcx = t10;

    // 0x14143c703: mov rax, r8
    rax = v3365;

    // 0x14143c706: shr rax, 0x20
    rax = t11;

    // 0x14143c70a: shr rax, cl
    rax = t12;

    // 0x14143c70d: xor rax, r8
    rax = t13;

    // 0x14143c710: imul rax, rsi
    rax = t14;

    // 0x14143c714: xor rdi, rax
    rdi = t15;

    // 0x14143c721: mov r11, r13
    r11 = v3356;

    // 0x14143c724: xor r11, r9
    r11 = t16;

    // 0x14143c727: imul r11, r9
    r11 = t17;

    // 0x14143c72b: mov rcx, r11
    rcx = v3423;

    // 0x14143c72e: shr rcx, 0x3c
    rcx = t18;

    // 0x14143c732: mov r8, r11
    r8 = v3423;

    // 0x14143c735: shr r8, 0x20
    r8 = t19;

    // 0x14143c739: shr r8, cl
    r8 = t20;

    // 0x14143c746: add rsi, rdi
    rsi = t21;

    // 0x14143c749: xor r8, r11
    r8 = t22;

    // 0x14143c74c: imul r8, r9
    r8 = t23;

    // 0x14143c750: xor r8, rax
    r8 = t24;

    // 0x14143c75d: mov r9, r13
    r9 = v3356;

    // 0x14143c767: xor r9, rdi
    r9 = t25;

    // 0x14143c76a: imul r9, rdi
    r9 = t26;

    // 0x14143c76e: mov rcx, r9
    rcx = v3502;

    // 0x14143c771: shr rcx, 0x3c
    rcx = t27;

    // 0x14143c775: mov r11, r9
    r11 = v3502;

    // 0x14143c778: shr r11, 0x20
    r11 = t28;

    // 0x14143c77c: shr r11, cl
    r11 = t29;

    // 0x14143c789: xor rcx, r8
    rcx = t30;

    // 0x14143c78c: xor r11, r9
    r11 = t31;

    // 0x14143c78f: imul r11, rdi
    r11 = t32;

    // 0x14143c793: xor r11, rax
    r11 = t33;

    // 0x14143c7a0: xor r8, r11
    r8 = t34;

    // 0x14143c7b7: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x14143c7bc: add rdi, r9
    rdi = t35;

    // 0x14143c7d7: or r8, rcx
    r8 = t36;

    // 0x14143c7da: sete dil
    rdi = t37;

    // 0x14143c7e8: mov r9, r13
    r9 = v3356;

    // 0x14143c7eb: xor r9, r8
    r9 = t38;

    // 0x14143c7ee: imul r9, r8
    r9 = t39;

    // 0x14143c7f2: mov rcx, r9
    rcx = v3657;

    // 0x14143c7f5: shr rcx, 0x3c
    rcx = t40;

    // 0x14143c7f9: mov r11, r9
    r11 = v3657;

    // 0x14143c7fc: shr r11, 0x20
    r11 = t41;

    // 0x14143c800: shr r11, cl
    r11 = t42;

    // 0x14143c803: xor r11, r9
    r11 = t43;

    // 0x14143c806: imul r11, r8
    r11 = t44;

    // 0x14143c80a: xor r11, rax
    r11 = t45;

    // 0x14143c81c: sete cl
    rcx = t46;

    // 0x14143c81f: mov r14, rcx
    r14 = v3721;

    // 0x14143c822: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14143c834: mov r9, rax
    r9 = v3725;

    // 0x14143c837: mov r11, rax
    r11 = v3725;

    // 0x14143c83a: xor r9, r8
    r9 = t47;

    // 0x14143c83d: imul r9, r8
    r9 = t48;

    // 0x14143c841: mov rcx, r9
    rcx = v3740;

    // 0x14143c844: shr rcx, 0x3c
    rcx = t49;

    // 0x14143c848: mov rax, r9
    rax = v3740;

    // 0x14143c84b: shr rax, 0x20
    rax = t50;

    // 0x14143c84f: shr rax, cl
    rax = t51;

    // 0x14143c852: and r14d, edi
    r14 = t52;

    // 0x14143c855: mov r13, r14
    r13 = v3770;

    // 0x14143c85c: xor rax, r9
    rax = t53;

    // 0x14143c85f: imul rax, r8
    rax = t54;

    // 0x14143c86d: mov r9, r11
    r9 = v3731;

    // 0x14143c870: xor r9, r8
    r9 = t55;

    // 0x14143c873: imul r9, r8
    r9 = t56;

    // 0x14143c877: mov rcx, r9
    rcx = v3812;

    // 0x14143c87a: shr rcx, 0x3c
    rcx = t57;

    // 0x14143c87e: mov rdi, r9
    rdi = v3812;

    // 0x14143c881: shr rdi, 0x20
    rdi = t58;

    // 0x14143c885: shr rdi, cl
    rdi = t59;

    // 0x14143c888: xor rdi, r9
    rdi = t60;

    // 0x14143c88b: imul rdi, r8
    rdi = t61;

    // 0x14143c88f: xor rax, rdi
    rax = t62;

    // 0x14143c89c: mov r9, r11
    r9 = v3731;

    // 0x14143c89f: mov r14, r11
    r14 = v3731;

    // 0x14143c8a2: xor r9, r8
    r9 = t63;

    // 0x14143c8a5: imul r9, r8
    r9 = t64;

    // 0x14143c8a9: mov rcx, r9
    rcx = v3872;

    // 0x14143c8ac: shr rcx, 0x3c
    rcx = t65;

    // 0x14143c8b0: mov r11, r9
    r11 = v3872;

    // 0x14143c8b3: shr r11, 0x20
    r11 = t66;

    // 0x14143c8b7: shr r11, cl
    r11 = t67;

    // 0x14143c8c4: xor rcx, rax
    rcx = t68;

    // 0x14143c8c7: xor r11, r9
    r11 = t69;

    // 0x14143c8ca: imul r11, r8
    r11 = t70;

    // 0x14143c8ce: xor r11, rdi
    r11 = t71;

    // 0x14143c8db: xor r8, r11
    r8 = t72;

    // 0x14143c8de: imul rsi, r13
    rsi = t73;

    // 0x14143c8f2: sub rdx, rsi
    rdx = t74;

    // 0x14143c8fd: imul rdx, r9
    rdx = v3952;

    // 0x14143c901: or r8, rcx
    r8 = t75;

    // 0x14143c904: sete r9b
    r9 = t76;

    // 0x14143c908: and r9b, r10b
    r9 = t77;

    // 0x14143c915: mov r10, r14
    r10 = v3863;

    // 0x14143c91c: xor r10, r8
    r10 = t78;

    // 0x14143c91f: imul r10, r8
    r10 = t79;

    // 0x14143c923: mov rcx, r10
    rcx = v4015;

    // 0x14143c926: shr rcx, 0x3c
    rcx = t80;

    // 0x14143c92a: mov r11, r10
    r11 = v4015;

    // 0x14143c92d: shr r11, 0x20
    r11 = t81;

    // 0x14143c931: shr r11, cl
    r11 = t82;

    // 0x14143c934: xor r11, r10
    r11 = t83;

    // 0x14143c937: imul r11, r8
    r11 = t84;

    // 0x14143c93b: xor r11, rdi
    r11 = t85;

    // 0x14143c94e: sete r8b
    r8 = t86;

    // 0x14143c952: mov r11, r8
    r11 = v4079;

    // 0x14143c95f: mov r10, r14
    r10 = v3863;

    // 0x14143c962: xor r10, r8
    r10 = t87;

    // 0x14143c965: imul r10, r8
    r10 = t88;

    // 0x14143c969: mov rcx, r10
    rcx = v4094;

    // 0x14143c96c: shr rcx, 0x3c
    rcx = t89;

    // 0x14143c970: mov r14, r10
    r14 = v4094;

    // 0x14143c973: shr r14, 0x20
    r14 = t90;

    // 0x14143c977: shr r14, cl
    r14 = t91;

    // 0x14143c97a: movzx ecx, r9b
    rcx = t92;

    // 0x14143c97e: and r11d, ecx
    r11 = t93;

    // 0x14143c985: xor r14, r10
    r14 = t94;

    // 0x14143c988: imul r14, r8
    r14 = t95;

    // 0x14143c98c: xor r14, rdi
    r14 = t96;

    // 0x14143c996: add rdx, rsi
    rdx = t97;

    // 0x14143c999: mov rcx, r14
    rcx = v4157;

    // 0x14143c99c: sub rcx, rdx
    rcx = t98;

    // 0x14143c9a9: add rsi, rcx
    rsi = t99;

    // 0x14143c9ac: imul rsi, r11
    rsi = t100;

    // 0x14143c9b0: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14143c9c2: mov r10, rcx
    r10 = v4207;

    // 0x14143c9c5: mov r11, rcx
    r11 = v4207;

    // 0x14143c9c8: xor r10, r8
    r10 = t101;

    // 0x14143c9cb: imul r10, r8
    r10 = t102;

    // 0x14143c9cf: mov rcx, r10
    rcx = v4222;

    // 0x14143c9d2: shr rcx, 0x3c
    rcx = t103;

    // 0x14143c9d6: mov r9, r10
    r9 = v4222;

    // 0x14143c9d9: shr r9, 0x20
    r9 = t104;

    // 0x14143c9dd: shr r9, cl
    r9 = t105;

    // 0x14143c9ea: sub rdi, rdx
    rdi = t106;

    // 0x14143c9ed: sub rdi, rsi
    rdi = t107;

    // 0x14143c9f0: xor r9, r10
    r9 = t108;

    // 0x14143c9f3: imul r9, r8
    r9 = t109;

    // 0x14143ca01: mov r10, r11
    r10 = v4213;

    // 0x14143ca04: xor r10, r8
    r10 = t110;

    // 0x14143ca07: imul r10, r8
    r10 = t111;

    // 0x14143ca0b: mov rcx, r10
    rcx = v4291;

    // 0x14143ca0e: shr rcx, 0x3c
    rcx = t112;

    // 0x14143ca12: mov r14, r10
    r14 = v4291;

    // 0x14143ca15: shr r14, 0x20
    r14 = t113;

    // 0x14143ca19: shr r14, cl
    r14 = t114;

    // 0x14143ca1c: xor r14, r10
    r14 = t115;

    // 0x14143ca1f: imul r14, r8
    r14 = t116;

    // 0x14143ca23: xor r9, r14
    r9 = t117;

    // 0x14143ca30: mov r10, r11
    r10 = v4213;

    // 0x14143ca33: mov r13, r11
    r13 = v4213;

    // 0x14143ca36: xor r10, r8
    r10 = t118;

    // 0x14143ca39: imul r10, r8
    r10 = t119;

    // 0x14143ca3d: mov rcx, r10
    rcx = v4351;

    // 0x14143ca40: shr rcx, 0x3c
    rcx = t120;

    // 0x14143ca44: mov r11, r10
    r11 = v4351;

    // 0x14143ca47: shr r11, 0x20
    r11 = t121;

    // 0x14143ca4b: shr r11, cl
    r11 = t122;

    // 0x14143ca58: xor rcx, r9
    rcx = t123;

    // 0x14143ca5b: xor r11, r10
    r11 = t124;

    // 0x14143ca5e: imul r11, r8
    r11 = t125;

    // 0x14143ca62: xor r11, r14
    r11 = t126;

    // 0x14143ca6f: xor r8, r11
    r8 = t127;

    // 0x14143ca72: mov r10, r15
    r10 = v2979;

    // 0x14143ca78: mov r11, qword ptr [rbp - 0x20]
    r11 = v2877;

    // 0x14143ca87: imul rdi, rax
    rdi = v4261;

    // 0x14143ca8b: or r8, rcx
    r8 = t128;

    // 0x14143ca8e: sete r8b
    r8 = t129;

    // 0x14143ca9c: mov r15, r13
    r15 = v4342;

    // 0x14143ca9f: mov rax, r13
    rax = v4342;

    // 0x14143caa6: xor r15, r9
    r15 = t130;

    // 0x14143caa9: imul r15, r9
    r15 = t131;

    // 0x14143caad: mov rcx, r15
    rcx = v4479;

    // 0x14143cab0: shr rcx, 0x3c
    rcx = t132;

    // 0x14143cab4: mov r13, r15
    r13 = v4479;

    // 0x14143cab7: shr r13, 0x20
    r13 = t133;

    // 0x14143cabb: shr r13, cl
    r13 = t134;

    // 0x14143cabe: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14143cac6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14143cad3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14143cae9: mov r12, qword ptr [rbp - 8]
    r12 = v3322;

    // 0x14143caf1: and r8b, r11b
    r8 = t135;

    // 0x14143caf4: xor r13, r15
    r13 = t136;

    // 0x14143caf7: imul r13, r9
    r13 = t137;

    // 0x14143cafb: xor r13, r14
    r13 = t138;

    // 0x14143cb0d: sete bl
    rbx = t139;

    // 0x14143cb10: movzx ecx, r8b
    rcx = t140;

    // 0x14143cb14: and ebx, ecx
    rbx = t141;

    // 0x14143cb20: xor rax, r8
    rax = t142;

    // 0x14143cb23: imul rax, r8
    rax = t143;

    // 0x14143cb27: mov rcx, rax
    rcx = v4638;

    // 0x14143cb2a: shr rcx, 0x3c
    rcx = t144;

    // 0x14143cb2e: mov r9, rax
    r9 = v4638;

    // 0x14143cb31: shr r9, 0x20
    r9 = t145;

    // 0x14143cb35: shr r9, cl
    r9 = t146;

    // 0x14143cb38: xor r9, rax
    r9 = t147;

    // 0x14143cb3b: imul r9, r8
    r9 = t148;

    // 0x14143cb3f: xor r9, r14
    r9 = t149;

    // 0x14143cb53: mov r11, qword ptr [rbp - 0x28]
    r11 = v4508;

    // 0x14143cb57: mov rcx, r11
    rcx = v4705;

    // 0x14143cb6a: add r12, r9
    r12 = t150;

    // 0x14143cb6d: sub r9, rdx
    r9 = t151;

    // 0x14143cb70: sub r9, rsi
    r9 = t152;

    // 0x14143cb73: sub r9, rdi
    r9 = t153;

    // 0x14143cb80: add r8, r9
    r8 = t154;

    // 0x14143cb83: add rdx, r11
    rdx = t155;

    // 0x14143cb86: add rdx, rsi
    rdx = t156;

    // 0x14143cb89: add rdx, rdi
    rdx = t157;

    // 0x14143cb96: add rax, rdx
    rax = t158;

    // 0x14143cb99: imul r8, rbx
    r8 = t159;

    // 0x14143cb9d: add rax, r8
    rax = t160;

    // 0x14143cbb1: mov r9, qword ptr [rbp - 0x18]
    r9 = v3960;

    // 0x14143cbb5: or r9, qword ptr [rbp - 0x38]
    r9 = t161;

    // 0x14143cbc3: mov r10, qword ptr [rbp - 0x30]
    r10 = v3770;

    // 0x14143cbc7: imul r8, r10
    r8 = t162;

    // 0x14143cbd5: add rax, r8
    rax = t163;

    // 0x14143cbd8: imul rax, r9
    rax = t164;

    // 0x14143cbe0: sub r8, rax
    r8 = t165;

    // 0x14143cbed: add r14, r8
    r14 = t166;

    // 0x14143cbf0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4429;

    // 0x14143cbf4: imul r14, rcx
    r14 = v4887;

    // 0x14143cbf8: sub r8, r14
    r8 = t167;

    // 0x14143cc05: add rax, r8
    rax = t168;

    // 0x14143cc08: mov rdx, rax
    rdx = v4911;

    // 0x14143cc15: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2792;

    // 0x14143cc1d: imul r15, rbx
    r15 = t169;

    // 0x14143cc2b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3218;

    // 0x14143cc33: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x14143cc37: sub rdi, rax
    rdi = v4935;

    // 0x14143cc3a: imul rdi, rcx
    rdi = v4943;

    // 0x14143cc3e: sub r8, rax
    r8 = v4937;

    // 0x14143cc44: imul r8, rbx
    r8 = t170;

    // 0x14143cc48: imul r12, rbx
    r12 = t171;

    // 0x14143cc50: imul rdx, rbx
    rdx = t172;

    // 0x14143cc58: or rbx, rcx
    rbx = t173;

    // 0x14143cc5b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3569;

    // 0x14143cc62: mov r12, qword ptr [rbp - 0x58]
    r12 = v4342;

    // 0x14143cc66: add rcx, r12
    rcx = t174;

    // 0x14143cc69: mov rax, qword ptr [rbp - 0x98]
    rax = v3590;

    // 0x14143cc70: sub rax, r13
    rax = t175;

    // 0x14143cc73: mov rdx, r9
    rdx = v4837;

    // 0x14143cc76: or rdx, r10
    rdx = t176;

    // 0x14143cc79: imul rax, rdx
    rax = t177;

    // 0x14143cc7d: sub rcx, r13
    rcx = t178;

    // 0x14143cc80: sub rcx, rax
    rcx = t179;

    // 0x14143cc83: imul rcx, rbx
    rcx = t180;

    // 0x14143cc87: mov r9, rcx
    r9 = v5063;

    // 0x14143cc9a: add rax, rcx
    rax = t181;

    // 0x14143cc9d: add rax, r9
    rax = t182;

    // 0x14143cca0: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x14143cca4: mov rsi, qword ptr [rbp - 8]
    rsi = v4807;

    // 0x14143ccaf: mov r10, qword ptr [rbp - 0x80]
    r10 = v3863;

    // 0x14143ccb3: sub r10, r12
    r10 = t183;

    // 0x14143ccb6: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3356;

    // 0x14143ccbd: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4521;

    // 0x14143ccc1: sub rsi, r9
    rsi = t184;

    // 0x14143ccc4: imul r10, rdx
    r10 = t185;

    // 0x14143ccc8: or rdx, rbx
    rdx = t186;

    // 0x14143cccb: imul rsi, rdx
    rsi = t187;

    // 0x14143cccf: add rsi, r9
    rsi = t188;

    // 0x14143ccd6: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3611;

    // 0x14143cce0: imul rsi, rdx
    rsi = t189;

    // 0x14143cce4: add rsi, rcx
    rsi = t190;

    // 0x14143cceb: add r15, qword ptr [rbp - 0x40]
    r15 = t191;

    // 0x14143ccf6: mov rax, qword ptr [rbp - 0x48]
    rax = v2794;

    // 0x14143ccfa: add rax, rdi
    rax = v4951;

    // 0x14143ccfd: add r8, rax
    r8 = t192;

    // 0x14143cd07: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4545;

    // 0x14143cd0b: sub rdx, r12
    rdx = t193;

    // 0x14143cd0e: sub rdx, r10
    rdx = t194;

    // 0x14143cd11: imul rdx, rbx
    rdx = t195;

    // 0x14143cd15: add rdx, r10
    rdx = t196;

    // 0x14143cd18: add rdx, r12
    rdx = t197;

    // 0x14143cd30: add rax, qword ptr [rbp - 0x50]
    rax = t198;

    // 0x14143cd3b: mov r12, r11
    r12 = v5103;

    // 0x14143cd48: add rax, qword ptr [rbp - 0x88]
    rax = t199;

    // 0x14143cd4f: imul rax, qword ptr [rbp - 0x38]
    rax = t200;

    // 0x14143cd54: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3182;

    // 0x14143cd5b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4508;

    // 0x14143cd6f: add rcx, rax
    rcx = t201;

    // 0x14143cd83: imul rax, qword ptr [rbp - 0x30]
    rax = t202;

    // 0x14143cd88: add rax, rdx
    rax = t203;

    // 0x14143cd8b: add rax, qword ptr [rbp - 0x18]
    rax = t204;

    // 0x14143cd8f: add rax, r14
    rax = t205;

    // 0x14143cd92: add rax, qword ptr [rbp - 0x10]
    rax = t206;

    // 0x14143cda0: add rcx, rax
    rcx = t207;

    // 0x14143cda3: add rcx, qword ptr [rbp - 8]
    rcx = t208;

    // 0x14143cdae: pop rbp
    rbp = v2057;

    // 0x1403d49f6: mov rsp, r12
    rsp = v5344;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5095;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5166;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5199;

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
    rax = v5247;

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
    rdx = v5296;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d4a06: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t209;
    *(uint8_t*)0x7fff001fee4e = t210;
    *(uint8_t*)0x7fff001fee4d = t211;
    *(uint8_t*)0x7fff001fee4c = t212;
    *(uint8_t*)0x7fff001fee4b = t213;
    *(uint8_t*)0x7fff001fee4a = t214;
    *(uint8_t*)0x7fff001fee49 = t215;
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
    *(uint8_t*)0x7fff001fee77 = t216;
    *(uint8_t*)0x7fff001fee76 = t217;
    *(uint8_t*)0x7fff001fee75 = t218;
    *(uint8_t*)0x7fff001fee74 = t219;
    *(uint8_t*)0x7fff001fee73 = t220;
    *(uint8_t*)0x7fff001fee72 = t221;
    *(uint8_t*)0x7fff001fee71 = t222;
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
    *(uint8_t*)0x7fff001fee97 = t223;
    *(uint8_t*)0x7fff001fee96 = t224;
    *(uint8_t*)0x7fff001fee95 = t225;
    *(uint8_t*)0x7fff001fee94 = t226;
    *(uint8_t*)0x7fff001fee93 = t227;
    *(uint8_t*)0x7fff001fee92 = t228;
    *(uint8_t*)0x7fff001fee91 = t229;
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
    *(uint8_t*)0x7fff001feecf = t230;
    *(uint8_t*)0x7fff001feece = t231;
    *(uint8_t*)0x7fff001feecd = t232;
    *(uint8_t*)0x7fff001feecc = t233;
    *(uint8_t*)0x7fff001feecb = t234;
    *(uint8_t*)0x7fff001feeca = t235;
    *(uint8_t*)0x7fff001feec9 = t236;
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
    *(uint8_t*)0x7fff001fee27 = t237;
    *(uint8_t*)0x7fff001fee26 = t238;
    *(uint8_t*)0x7fff001fee25 = t239;
    *(uint8_t*)0x7fff001fee24 = t240;
    *(uint8_t*)0x7fff001fee23 = t241;
    *(uint8_t*)0x7fff001fee22 = t242;
    *(uint8_t*)0x7fff001fee21 = t243;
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
    *(uint8_t*)0x7fff001fef2f = t244;
    *(uint8_t*)0x7fff001fef2e = t245;
    *(uint8_t*)0x7fff001fef2d = t246;
    *(uint8_t*)0x7fff001fef2c = t247;
    *(uint8_t*)0x7fff001fef2b = t248;
    *(uint8_t*)0x7fff001fef2a = t249;
    *(uint8_t*)0x7fff001fef29 = t250;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t251;
    *(uint8_t*)0x7fff001fef3e = t252;
    *(uint8_t*)0x7fff001fef3d = t253;
    *(uint8_t*)0x7fff001fef3c = t254;
    *(uint8_t*)0x7fff001fef3b = t255;
    *(uint8_t*)0x7fff001fef3a = t256;
    *(uint8_t*)0x7fff001fef39 = t257;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t258;
    *(uint8_t*)0x7fff001fef46 = t259;
    *(uint8_t*)0x7fff001fef45 = t260;
    *(uint8_t*)0x7fff001fef44 = t261;
    *(uint8_t*)0x7fff001fef43 = t262;
    *(uint8_t*)0x7fff001fef42 = t263;
    *(uint8_t*)0x7fff001fef41 = t264;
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
    *(uint8_t*)0x7fff001fef67 = t265;
    *(uint8_t*)0x7fff001fef66 = t266;
    *(uint8_t*)0x7fff001fef65 = t267;
    *(uint8_t*)0x7fff001fef64 = t268;
    *(uint8_t*)0x7fff001fef63 = t269;
    *(uint8_t*)0x7fff001fef62 = t270;
    *(uint8_t*)0x7fff001fef61 = t271;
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
    *(uint8_t*)0x7fff001fef97 = t272;
    *(uint8_t*)0x7fff001fef96 = t273;
    *(uint8_t*)0x7fff001fef95 = t274;
    *(uint8_t*)0x7fff001fef94 = t275;
    *(uint8_t*)0x7fff001fef93 = t276;
    *(uint8_t*)0x7fff001fef92 = t277;
    *(uint8_t*)0x7fff001fef91 = t278;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t279;
    *(uint8_t*)0x7fff001fef9e = t280;
    *(uint8_t*)0x7fff001fef9d = t281;
    *(uint8_t*)0x7fff001fef9c = t282;
    *(uint8_t*)0x7fff001fef9b = t283;
    *(uint8_t*)0x7fff001fef9a = t284;
    *(uint8_t*)0x7fff001fef99 = t285;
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
    *(uint8_t*)0x7fff001fefb7 = t286;
    *(uint8_t*)0x7fff001fefb6 = t287;
    *(uint8_t*)0x7fff001fefb5 = t288;
    *(uint8_t*)0x7fff001fefb4 = t289;
    *(uint8_t*)0x7fff001fefb3 = t290;
    *(uint8_t*)0x7fff001fefb2 = t291;
    *(uint8_t*)0x7fff001fefb1 = t292;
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

    // 0x14048b397: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fb238e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fb239f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14143c4f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t265;
    *(uint8_t*)0x7fff001fee36 = t266;
    *(uint8_t*)0x7fff001fee35 = t267;
    *(uint8_t*)0x7fff001fee34 = t268;
    *(uint8_t*)0x7fff001fee33 = t269;
    *(uint8_t*)0x7fff001fee32 = t270;
    *(uint8_t*)0x7fff001fee31 = t271;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14143c535: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6a7c845b7da26f94;

    // 0x14143c567: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5b37203b145d87c;

    // 0x14143c59b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2877;

    // 0x14143c5a5: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2792;

    // 0x14143c5c9: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x14143c64d: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143c657: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14143c66a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3182;

    // 0x14143c681: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3218;

    // 0x14143c6da: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3322;

    // 0x14143c760: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t293;
    *(uint8_t*)0x7fff001fed96 = t294;
    *(uint8_t*)0x7fff001fed95 = t295;
    *(uint8_t*)0x7fff001fed94 = t296;
    *(uint8_t*)0x7fff001fed93 = t297;
    *(uint8_t*)0x7fff001fed92 = t298;
    *(uint8_t*)0x7fff001fed91 = t299;
    *(uint64_t*)0x7fff001fed90 = v3356;

    // 0x14143c7b0: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xf1;
    *(uint8_t*)0x7fff001feda6 = 0x6f;
    *(uint8_t*)0x7fff001feda5 = 0x3;
    *(uint8_t*)0x7fff001feda4 = 0x17;
    *(uint8_t*)0x7fff001feda3 = 0xb8;
    *(uint8_t*)0x7fff001feda2 = 0x98;
    *(uint8_t*)0x7fff001feda1 = 0x77;
    *(uint64_t*)0x7fff001feda0 = v3569;

    // 0x14143c7bf: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t300;
    *(uint8_t*)0x7fff001fed9e = t301;
    *(uint8_t*)0x7fff001fed9d = t302;
    *(uint8_t*)0x7fff001fed9c = t303;
    *(uint8_t*)0x7fff001fed9b = t304;
    *(uint8_t*)0x7fff001fed9a = t305;
    *(uint8_t*)0x7fff001fed99 = t306;
    *(uint64_t*)0x7fff001fed98 = v3590;

    // 0x14143c7ce: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xf1;
    *(uint8_t*)0x7fff001fed8e = 0x6f;
    *(uint8_t*)0x7fff001fed8d = 0x63;
    *(uint8_t*)0x7fff001fed8c = 0x17;
    *(uint8_t*)0x7fff001fed8b = 0xb8;
    *(uint8_t*)0x7fff001fed8a = 0x98;
    *(uint8_t*)0x7fff001fed89 = 0x7b;
    *(uint64_t*)0x7fff001fed88 = v3611;

    // 0x14143c819: cmp r11, rax
    *(bytes<0>*)<sym> = t307;

    // 0x14143c852: and r14d, edi
    *(bytes<0>*)<sym> = t308;

    // 0x14143c858: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t309;
    *(uint8_t*)0x7fff001fee06 = t310;
    *(uint8_t*)0x7fff001fee05 = t311;
    *(uint8_t*)0x7fff001fee04 = t312;
    *(uint8_t*)0x7fff001fee03 = t313;
    *(uint8_t*)0x7fff001fee02 = t314;
    *(uint8_t*)0x7fff001fee01 = t315;
    *(uint64_t*)0x7fff001fee00 = v3770;

    // 0x14143c8f9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3960;

    // 0x14143c918: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t316;
    *(uint8_t*)0x7fff001fedb6 = t317;
    *(uint8_t*)0x7fff001fedb5 = t318;
    *(uint8_t*)0x7fff001fedb4 = t319;
    *(uint8_t*)0x7fff001fedb3 = t320;
    *(uint8_t*)0x7fff001fedb2 = t321;
    *(uint8_t*)0x7fff001fedb1 = t322;
    *(uint64_t*)0x7fff001fedb0 = v3863;

    // 0x14143c94b: cmp r11, rcx
    *(bytes<0>*)<sym> = t323;

    // 0x14143c97a: movzx ecx, r9b
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x14143c97e: and r11d, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x14143c981: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t327;
    *(uint8_t*)0x7fff001fedfe = t328;
    *(uint8_t*)0x7fff001fedfd = t329;
    *(uint8_t*)0x7fff001fedfc = t330;
    *(uint8_t*)0x7fff001fedfb = t331;
    *(uint8_t*)0x7fff001fedfa = t332;
    *(uint8_t*)0x7fff001fedf9 = t333;
    *(uint64_t*)0x7fff001fedf8 = v4128;

    // 0x14143c98f: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v4157;

    // 0x14143ca83: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4429;

    // 0x14143caa2: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t341;
    *(uint8_t*)0x7fff001fedde = t342;
    *(uint8_t*)0x7fff001feddd = t343;
    *(uint8_t*)0x7fff001feddc = t344;
    *(uint8_t*)0x7fff001feddb = t345;
    *(uint8_t*)0x7fff001fedda = t346;
    *(uint8_t*)0x7fff001fedd9 = t347;
    *(uint64_t*)0x7fff001fedd8 = v4342;

    // 0x14143cac2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x49;
    *(uint8_t*)0x7fff001fee0e = 0xb9;
    *(uint8_t*)0x7fff001fee0d = 0xa8;
    *(uint8_t*)0x7fff001fee0c = 0xcb;
    *(uint8_t*)0x7fff001fee0b = 0xbe;
    *(uint8_t*)0x7fff001fee0a = 0x5a;
    *(uint8_t*)0x7fff001fee09 = 0x2f;
    *(uint64_t*)0x7fff001fee08 = v4508;

    // 0x14143cacb: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t348;
    *(uint8_t*)0x7fff001fedc6 = t349;
    *(uint8_t*)0x7fff001fedc5 = t350;
    *(uint8_t*)0x7fff001fedc4 = t351;
    *(uint8_t*)0x7fff001fedc3 = t352;
    *(uint8_t*)0x7fff001fedc2 = t353;
    *(uint8_t*)0x7fff001fedc1 = t354;
    *(uint64_t*)0x7fff001fedc0 = v4521;

    // 0x14143cacf: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x14143cadb: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v4545;

    // 0x14143caed: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v4560;

    // 0x14143cb0a: cmp r13, rcx
    *(bytes<0>*)<sym> = t362;

    // 0x14143cb10: movzx ecx, r8b
    *(bytes<0>*)<sym> = t363;
    *(bytes<0>*)<sym> = t364;

    // 0x14143cb14: and ebx, ecx
    *(bytes<0>*)<sym> = t365;

    // 0x14143cb4f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x77;
    *(uint8_t*)0x7fff001fee16 = 0xf0;
    *(uint8_t*)0x7fff001fee15 = 0xe5;
    *(uint8_t*)0x7fff001fee14 = 0x22;
    *(uint8_t*)0x7fff001fee13 = 0x53;
    *(uint8_t*)0x7fff001fee12 = 0xeb;
    *(uint8_t*)0x7fff001fee11 = 0x4;
    *(uint64_t*)0x7fff001fee10 = v4687;

    // 0x14143cba0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t366;
    *(uint8_t*)0x7fff001fee2e = t367;
    *(uint8_t*)0x7fff001fee2d = t368;
    *(uint8_t*)0x7fff001fee2c = t369;
    *(uint8_t*)0x7fff001fee2b = t370;
    *(uint8_t*)0x7fff001fee2a = t371;
    *(uint8_t*)0x7fff001fee29 = t372;
    *(uint64_t*)0x7fff001fee28 = v4807;

    // 0x14143cbdc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t373;
    *(uint8_t*)0x7fff001fee1e = t374;
    *(uint8_t*)0x7fff001fee1d = t375;
    *(uint8_t*)0x7fff001fee1c = t376;
    *(uint8_t*)0x7fff001fee1b = t377;
    *(uint8_t*)0x7fff001fee1a = t378;
    *(uint8_t*)0x7fff001fee19 = t379;
    *(uint64_t*)0x7fff001fee18 = v4862;

    // 0x14143cc4c: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t380;
    *(uint8_t*)0x7fff001fede6 = t381;
    *(uint8_t*)0x7fff001fede5 = t382;
    *(uint8_t*)0x7fff001fede4 = t383;
    *(uint8_t*)0x7fff001fede3 = t384;
    *(uint8_t*)0x7fff001fede2 = t385;
    *(uint8_t*)0x7fff001fede1 = t386;
    *(uint64_t*)0x7fff001fede0 = v4975;

    // 0x14143cc54: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t387;
    *(uint8_t*)0x7fff001fee26 = t388;
    *(uint8_t*)0x7fff001fee25 = t389;
    *(uint8_t*)0x7fff001fee24 = t390;
    *(uint8_t*)0x7fff001fee23 = t391;
    *(uint8_t*)0x7fff001fee22 = t392;
    *(uint8_t*)0x7fff001fee21 = t393;
    *(uint64_t*)0x7fff001fee20 = v4990;

    // 0x14143cca8: mov qword ptr [r11], rsi
    *(uint8_t*)0x7fff001fee47 = t394;
    *(uint8_t*)0x7fff001fee46 = t395;
    *(uint8_t*)0x7fff001fee45 = t396;
    *(uint8_t*)0x7fff001fee44 = t397;
    *(uint8_t*)0x7fff001fee43 = t398;
    *(uint8_t*)0x7fff001fee42 = t399;
    *(uint8_t*)0x7fff001fee41 = t400;
    *(uint64_t*)0x7fff001fee40 = v5105;

    // 0x14143ccab: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t401;
    *(uint8_t*)0x7fff001fee4e = t402;
    *(uint8_t*)0x7fff001fee4d = t403;
    *(uint8_t*)0x7fff001fee4c = t404;
    *(uint8_t*)0x7fff001fee4b = t405;
    *(uint8_t*)0x7fff001fee4a = t406;
    *(uint8_t*)0x7fff001fee49 = t407;
    *(uint64_t*)0x7fff001fee48 = v5095;

    // 0x14143ccd2: mov qword ptr [r11 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t408;
    *(uint8_t*)0x7fff001fee76 = t409;
    *(uint8_t*)0x7fff001fee75 = t410;
    *(uint8_t*)0x7fff001fee74 = t411;
    *(uint8_t*)0x7fff001fee73 = t412;
    *(uint8_t*)0x7fff001fee72 = t413;
    *(uint8_t*)0x7fff001fee71 = t414;
    *(uint64_t*)0x7fff001fee70 = v5166;

    // 0x14143cce7: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t415;
    *(uint8_t*)0x7fff001fee8e = t416;
    *(uint8_t*)0x7fff001fee8d = t417;
    *(uint8_t*)0x7fff001fee8c = t418;
    *(uint8_t*)0x7fff001fee8b = t419;
    *(uint8_t*)0x7fff001fee8a = t420;
    *(uint8_t*)0x7fff001fee89 = t421;
    *(uint64_t*)0x7fff001fee88 = v5199;

    // 0x14143ccef: mov qword ptr [r11 + 0xa8], r15
    *(uint8_t*)0x7fff001feeef = t422;
    *(uint8_t*)0x7fff001feeee = t423;
    *(uint8_t*)0x7fff001feeed = t424;
    *(uint8_t*)0x7fff001feeec = t425;
    *(uint8_t*)0x7fff001feeeb = t426;
    *(uint8_t*)0x7fff001feeea = t427;
    *(uint8_t*)0x7fff001feee9 = t428;
    *(uint64_t*)0x7fff001feee8 = v5218;

    // 0x14143cd00: mov qword ptr [r11 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t429;
    *(uint8_t*)0x7fff001fef36 = t430;
    *(uint8_t*)0x7fff001fef35 = t431;
    *(uint8_t*)0x7fff001fef34 = t432;
    *(uint8_t*)0x7fff001fef33 = t433;
    *(uint8_t*)0x7fff001fef32 = t434;
    *(uint8_t*)0x7fff001fef31 = t435;
    *(uint64_t*)0x7fff001fef30 = v5247;

    // 0x14143cd1b: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t436;
    *(uint8_t*)0x7fff001fefb6 = t437;
    *(uint8_t*)0x7fff001fefb5 = t438;
    *(uint8_t*)0x7fff001fefb4 = t439;
    *(uint8_t*)0x7fff001fefb3 = t440;
    *(uint8_t*)0x7fff001fefb2 = t441;
    *(uint8_t*)0x7fff001fefb1 = t442;
    *(uint64_t*)0x7fff001fefb0 = v5296;

    // 0x14143cd34: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t443;
    *(uint8_t*)0x7fff001fefde = t444;
    *(uint8_t*)0x7fff001fefdd = t445;
    *(uint8_t*)0x7fff001fefdc = t446;
    *(uint8_t*)0x7fff001fefdb = t447;
    *(uint8_t*)0x7fff001fefda = t448;
    *(uint8_t*)0x7fff001fefd9 = t449;
    *(uint64_t*)0x7fff001fefd8 = v5325;

    // 0x14143cd72: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t450;
    *(uint8_t*)0x7fff001fefe6 = t451;
    *(uint8_t*)0x7fff001fefe5 = t452;
    *(uint8_t*)0x7fff001fefe4 = t453;
    *(uint8_t*)0x7fff001fefe3 = t454;
    *(uint8_t*)0x7fff001fefe2 = t455;
    *(uint8_t*)0x7fff001fefe1 = t456;
    *(uint64_t*)0x7fff001fefe0 = v5382;

    // 0x1403d49f9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1403d49fe;

    // 0x1403d4a06: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4a0a;

    // 0x458b65c3046edfb6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t457;
    *(uint8_t*)0x458b65c3046edfb6 = t457;

    // 0x458b65c3046edfb8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t458;
    *(uint8_t*)0x458b65c3046edfb6 = t458;

    // 0x458b65c3046edfba: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t459;
    *(uint8_t*)0x458b65c3046edfb6 = t459;

    // 0x458b65c3046edfbc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t460;
    *(uint8_t*)0x458b65c3046edfb6 = t460;

    // 0x458b65c3046edfbe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t461;
    *(uint8_t*)0x458b65c3046edfb6 = t461;

    // 0x458b65c3046edfc0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t462;
    *(uint8_t*)0x458b65c3046edfb6 = t462;

    // 0x458b65c3046edfc2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t463;
    *(uint8_t*)0x458b65c3046edfb6 = t463;

    // 0x458b65c3046edfc4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t464;
    *(uint8_t*)0x458b65c3046edfb6 = t464;

    // 0x458b65c3046edfc6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t465;
    *(uint8_t*)0x458b65c3046edfb6 = t465;

    // 0x458b65c3046edfc8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t466;
    *(uint8_t*)0x458b65c3046edfb6 = t466;

    // 0x458b65c3046edfca: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t467;
    *(uint8_t*)0x458b65c3046edfb6 = t467;

    // 0x458b65c3046edfcc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t468;
    *(uint8_t*)0x458b65c3046edfb6 = t468;

    // 0x458b65c3046edfce: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t469;
    *(uint8_t*)0x458b65c3046edfb6 = t469;

    // 0x458b65c3046edfd0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t470;
    *(uint8_t*)0x458b65c3046edfb6 = t470;

    // 0x458b65c3046edfd2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t471;
    *(uint8_t*)0x458b65c3046edfb6 = t471;

    // 0x458b65c3046edfd4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t472;
    *(uint8_t*)0x458b65c3046edfb6 = t472;

    // 0x458b65c3046edfd6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t473;
    *(uint8_t*)0x458b65c3046edfb6 = t473;

    // 0x458b65c3046edfd8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t474;
    *(uint8_t*)0x458b65c3046edfb6 = t474;

    // 0x458b65c3046edfda: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t475;
    *(uint8_t*)0x458b65c3046edfb6 = t475;

    // 0x458b65c3046edfdc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t476;
    *(uint8_t*)0x458b65c3046edfb6 = t476;

    // 0x458b65c3046edfde: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t477;
    *(uint8_t*)0x458b65c3046edfb6 = t477;

    // 0x458b65c3046edfe0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t478;
    *(uint8_t*)0x458b65c3046edfb6 = t478;

    // 0x458b65c3046edfe2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t479;
    *(uint8_t*)0x458b65c3046edfb6 = t479;

    // 0x458b65c3046edfe4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t480;
    *(uint8_t*)0x458b65c3046edfb6 = t480;

    // 0x458b65c3046edfe6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t481;
    *(uint8_t*)0x458b65c3046edfb6 = t481;

    // 0x458b65c3046edfe8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t482;
    *(uint8_t*)0x458b65c3046edfb6 = t482;

    // 0x458b65c3046edfea: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t483;
    *(uint8_t*)0x458b65c3046edfb6 = t483;

    // 0x458b65c3046edfec: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t484;
    *(uint8_t*)0x458b65c3046edfb6 = t484;

    // 0x458b65c3046edfee: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t485;
    *(uint8_t*)0x458b65c3046edfb6 = t485;

    // 0x458b65c3046edff0: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t486;
    *(uint8_t*)0x458b65c3046edfb6 = t486;

    // 0x458b65c3046edff2: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t487;
    *(uint8_t*)0x458b65c3046edfb6 = t487;

    // 0x458b65c3046edff4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t488;
    *(uint8_t*)0x458b65c3046edfb6 = t488;

    // 0x458b65c3046edff6: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t489;
    *(uint8_t*)0x458b65c3046edfb6 = t489;

    // 0x458b65c3046edff8: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t490;
    *(uint8_t*)0x458b65c3046edfb6 = t490;

    // 0x458b65c3046edffa: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t491;
    *(uint8_t*)0x458b65c3046edfb6 = t491;

    // 0x458b65c3046edffc: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t492;
    *(uint8_t*)0x458b65c3046edfb6 = t492;

    // 0x458b65c3046edffe: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t493;
    *(uint8_t*)0x458b65c3046edfb6 = t493;

    // 0x458b65c3046ee000: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t494;
    *(uint8_t*)0x458b65c3046edfb6 = t494;

    // 0x458b65c3046ee002: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t495;
    *(uint8_t*)0x458b65c3046edfb6 = t495;

    // 0x458b65c3046ee004: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t496;
    *(uint8_t*)0x458b65c3046edfb6 = t496;

    // 0x458b65c3046ee006: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t497;
    *(uint8_t*)0x458b65c3046edfb6 = t497;

    // 0x458b65c3046ee008: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t498;
    *(uint8_t*)0x458b65c3046edfb6 = t498;

    // 0x458b65c3046ee00a: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = t499;
    *(uint8_t*)0x458b65c3046edfb6 = t499;
```
