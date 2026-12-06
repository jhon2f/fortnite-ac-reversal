# Devirtualized pseudocode — chain driver_1403bb082

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bb082` |
| seed | `0x555de234b1d15a78` |
| insns_emulated | `3114` |
| expected_insns | `658` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x3f2f58633fec56f9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 637 |
| raw mem_writes | 5659 |
| stmts after lifting | 1592 |
| constant-only writes before fold | 793 |
| constant-only writes after fold  | 793 |
| byte-stores coalesced | 83 |
| stmts killed by DCE | 323 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x3f2f58633fec4445
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x3f2f58633fec56fb
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3305 ^ v3303)
    t3 = (v3307 * v3303)
    t4 = (v3318 >> 0x3c)
    t5 = (v3327 >> 0x20)
    t6 = (v3329 >> (zext<64>(extract<7:0>(v3320)) & 0x3f))
    t7 = (v3336 ^ v3314)
    t8 = (v3352 ^ v3350)
    t9 = (v3354 * v3350)
   t10 = (v3365 >> 0x3c)
   t11 = (v3374 >> 0x20)
   t12 = (v3376 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t13 = (v3343 * v3303)
   t14 = (v3383 ^ v3361)
   t15 = (v3394 * v3350)
   t16 = (v3390 ^ v3401)
   t17 = (v3414 ^ v3412)
   t18 = (v3418 * v3412)
   t19 = (v3429 >> 0x3c)
   t20 = (v3438 >> 0x20)
   t21 = (v3440 >> (zext<64>(extract<7:0>(v3431)) & 0x3f))
   t22 = (v3454 + v3405)
   t23 = (v3447 ^ v3425)
   t24 = (v3464 * v3412)
   t25 = (v3471 ^ v3401)
   t26 = (v3482 ^ v3475)
   t27 = (v3493 ^ v3491)
   t28 = (v3506 * v3491)
   t29 = (v3517 >> 0x3c)
   t30 = (v3526 >> 0x20)
   t31 = (v3528 >> (zext<64>(extract<7:0>(v3519)) & 0x3f))
   t32 = (v3535 ^ v3513)
   t33 = (v3542 * v3491)
   t34 = (v3549 ^ v3401)
   t35 = (v3560 ^ v3553)
   t36 = (v3562 | v3484)
   t37 = concat(0x0, ((v3581 == 1) ? 0x1 : 0x0))
   t38 = (v3587 ^ v3585)
   t39 = (v3589 * v3585)
   t40 = (v3600 >> 0x3c)
   t41 = (v3609 >> 0x20)
   t42 = (v3611 >> (zext<64>(extract<7:0>(v3602)) & 0x3f))
   t43 = (v3618 ^ v3596)
   t44 = (v3625 * v3585)
   t45 = (v3632 ^ v3401)
   t46 = concat(0x0, ((v3658 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3664)
   t48 = (v3665 * v3456)
   t49 = (v3676 + v3672)
   t50 = (v3729 ^ v3727)
   t51 = (v3731 * v3727)
   t52 = (v3742 >> 0x3c)
   t53 = (v3751 >> 0x20)
   t54 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t55 = (v3760 ^ v3738)
   t56 = (v3767 * v3727)
   t57 = (v3780 ^ v3778)
   t58 = (v3782 * v3778)
   t59 = (v3793 >> 0x3c)
   t60 = (v3802 >> 0x20)
   t61 = (v3804 >> (zext<64>(extract<7:0>(v3795)) & 0x3f))
   t62 = (v3811 ^ v3789)
   t63 = (v3818 * v3778)
   t64 = (v3825 ^ v3774)
   t65 = (v3836 ^ v3829)
   t66 = (v3860 ^ v3858)
   t67 = (v3862 * v3858)
   t68 = (v3873 >> 0x3c)
   t69 = (v3882 >> 0x20)
   t70 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
   t71 = (v3891 ^ v3869)
   t72 = (v3898 * v3858)
   t73 = (v3905 ^ v3774)
   t74 = (v3916 ^ v3909)
   t75 = -(v3958)
   t76 = (v3979 - v3672)
   t77 = (v3993 | v3925)
   t78 = concat(0x0, ((v4000 == 1) ? 0x1 : 0x0))
   t79 = (v4006 ^ v4004)
   t80 = (v4008 * v4004)
   t81 = (v4019 >> 0x3c)
   t82 = (v4028 >> 0x20)
   t83 = (v4030 >> (zext<64>(extract<7:0>(v4021)) & 0x3f))
   t84 = (v4037 ^ v4015)
   t85 = (v4044 * v4004)
   t86 = concat(0x0, (0x1 & ((v4000 == 1) ? 0x1 : 0x0)))
   t87 = (v4051 ^ v3774)
   t88 = (v4069 ^ v4062)
   t89 = concat(0x0, ((v4076 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4094)
   t91 = zext<?>(v4097)
   t92 = (v3660 ^ v4118)
   t93 = (v4120 * v4118)
   t94 = (v4131 >> 0x3c)
   t95 = (v4140 >> 0x20)
   t96 = (v4142 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t97 = (v4149 ^ v4127)
   t98 = (v4156 * v4118)
   t99 = (v4163 ^ v3774)
  t100 = (v4178 ^ v4176)
  t101 = (v4180 * v4176)
  t102 = (v4191 >> 0x3c)
  t103 = (v4200 >> 0x20)
  t104 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
  t105 = (v4227 + v4167)
  t106 = (v4209 ^ v4187)
  t107 = (v4237 * v4176)
  t108 = (v4250 ^ v4248)
  t109 = (v4252 * v4248)
  t110 = (v4263 >> 0x3c)
  t111 = (v4272 >> 0x20)
  t112 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
  t113 = (v4281 ^ v4259)
  t114 = (v4297 ^ v4295)
  t115 = (v4299 * v4295)
  t116 = (v4310 >> 0x3c)
  t117 = (v4319 >> 0x20)
  t118 = (v4321 >> (zext<64>(extract<7:0>(v4312)) & 0x3f))
  t119 = (v4288 * v4248)
  t120 = (v4328 ^ v4306)
  t121 = (v4339 * v4295)
  t122 = (v4352 ^ v4350)
  t123 = (v4354 * v4350)
  t124 = (v4365 >> 0x3c)
  t125 = (v4374 >> 0x20)
  t126 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
  t127 = (v4383 ^ v4361)
  t128 = (v4390 * v4350)
  t129 = (v4401 - v3989)
  t130 = (v4229 + v4403)
  t131 = (v4411 * v4105)
  t132 = (v4403 - v4419)
  t133 = (v4442 + v4434)
  t134 = (v4335 ^ v4244)
  t135 = (v4346 ^ v4244)
  t136 = (v4397 ^ v4244)
  t137 = concat(0x0, ((v4514 == 0) ? 0x1 : 0x0))
  t138 = concat(0x0, ((v4514 == 1) ? 0x1 : 0x0))
  t139 = (v4533 ^ v4478)
  t140 = concat(0x0, ((v4547 == 0) ? 0x1 : 0x0))
  t141 = (v4551 ^ v4471)
  t142 = concat(0x0, ((v4565 == 0) ? 0x1 : 0x0))
  t143 = (v4560 | v4542)
  t144 = concat(0x0, ((v4585 == 1) ? 0x1 : 0x0))
  t145 = concat(0x0, (((v4585 == 1) ? 0x1 : 0x0) & 0x1))
  t146 = (v4174 ^ v4596)
  t147 = (v4598 * v4596)
  t148 = (v4609 >> 0x3c)
  t149 = (v4618 >> 0x20)
  t150 = (v4620 >> (zext<64>(extract<7:0>(v4611)) & 0x3f))
  t151 = zext<?>(v4635)
  t152 = zext<?>(v4638)
  t153 = (v4627 ^ v4605)
  t154 = (v4657 * v4596)
  t155 = (v4664 ^ v4244)
  t156 = (v4668 - v3672)
  t157 = (v4419 + v3989)
  t158 = (v4702 - v4694)
  t159 = (v4704 - v4469)
  t160 = (v4731 + v4723)
  t161 = (v4733 * v4639)
  t162 = (v4469 + v4741)
  t163 = (v4758 - v4745)
  t164 = (v4810 + v4760)
  t165 = concat(extract<63:8>(v4760), 0x0)
  t166 = zext<?>(v4967)
  t167 = concat(extract<63:8>(v4968), 0x0)
  t168 = (v5196 + v4434)
  t169 = (v5203 - v4469)
  t170 = (v5211 - v4741)
  t171 = (v5235 + v5227)
  t172 = (v4694 + v3678)
  t173 = (v5245 + v4745)
  t174 = (v5269 + v5261)
  t175 = (v5115 + v5283)
  t176 = (v5087 - v5326)
  t177 = (v5341 + v5333)
  t178 = (v5353 | v5355)
  t179 = (v5364 | v5357)
  t180 = concat(0x0, (((v4565 == 0) ? 0x1 : 0x0) | ((v4514 == 0) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v5261), 0x0)
  t182 = concat(0x0, (((v4547 == 0) ? 0x1 : 0x0) | (((v4565 == 0) ? 0x1 : 0x0) | ((v4514 == 0) ? 0x1 : 0x0))))
  t183 = concat(0x0, ((((v4547 == 0) ? 0x1 : 0x0) | (((v4565 == 0) ? 0x1 : 0x0) | ((v4514 == 0) ? 0x1 : 0x0))) & 0x6))
  t184 = zext<?>(v5435)
  t185 = (v5438 * v5343)
  t186 = (v5451 + v5445)
  t187 = (v5492 * v5485)
  t188 = (v5498 + v5494)
  t189 = (v5500 * v3416)
  t190 = (v5539 * v5530)
  t191 = (v5547 + v5537)
  t192 = (v5561 | v3838)
  t193 = (v5570 - v5572)
  t194 = (v5563 | v3918)
  t195 = concat(extract<63:8>(v5283), ((v5594 == 0) ? 0x1 : 0x0))
  t196 = concat(extract<63:8>(v5283), (((v5594 == 0) ? 0x1 : 0x0) & 0x6))
  t197 = zext<?>(v5668)
  t198 = (v5669 | v5521)
  t199 = (v5671 | v5660)
  t200 = (v5678 * v5574)
  t201 = (v5685 + v5572)
  t202 = (v5708 + v4675)
  t203 = (v5710 * v5521)
  t204 = (v5722 - v5718)
  t205 = (v5732 + v5724)
  t206 = (v5718 + v3678)
  t207 = (v5750 + v5742)
  t208 = (v5783 | v3940)
  t209 = (v5792 * v5785)
  t210 = (v5800 * v5785)
  t211 = (v5812 + v5808)
  t212 = (v5808 - v5822)
  t213 = (v5834 + v5826)
  t214 = (v5836 * v5521)
  t215 = (v5826 - v5844)
  t216 = (v5856 + v5848)
  t217 = (v5880 + v5878)
  t218 = (v5822 + v5794)
  t219 = (v5894 + v5844)
  t220 = (v5926 + v5918)
  t221 = (v5928 + v5291)
  t222 = extract<63:56>(v2048)
  t223 = extract<55:48>(v2048)
  t224 = extract<47:40>(v2048)
  t225 = extract<39:32>(v2048)
  t226 = extract<31:24>(v2048)
  t227 = extract<23:16>(v2048)
  t228 = extract<15:8>(v2048)
  t229 = extract<63:56>(v2050)
  t230 = extract<55:48>(v2050)
  t231 = extract<47:40>(v2050)
  t232 = extract<39:32>(v2050)
  t233 = extract<31:24>(v2050)
  t234 = extract<23:16>(v2050)
  t235 = extract<15:8>(v2050)
  t236 = extract<63:56>(v2054)
  t237 = extract<55:48>(v2054)
  t238 = extract<47:40>(v2054)
  t239 = extract<39:32>(v2054)
  t240 = extract<31:24>(v2054)
  t241 = extract<23:16>(v2054)
  t242 = extract<15:8>(v2054)
  t243 = extract<63:56>(v2058)
  t244 = extract<55:48>(v2058)
  t245 = extract<47:40>(v2058)
  t246 = extract<39:32>(v2058)
  t247 = extract<31:24>(v2058)
  t248 = extract<23:16>(v2058)
  t249 = extract<15:8>(v2058)
  t250 = extract<63:56>(v2056)
  t251 = extract<55:48>(v2056)
  t252 = extract<47:40>(v2056)
  t253 = extract<39:32>(v2056)
  t254 = extract<31:24>(v2056)
  t255 = extract<23:16>(v2056)
  t256 = extract<15:8>(v2056)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2053)
  t265 = extract<55:48>(v2053)
  t266 = extract<47:40>(v2053)
  t267 = extract<39:32>(v2053)
  t268 = extract<31:24>(v2053)
  t269 = extract<23:16>(v2053)
  t270 = extract<15:8>(v2053)
  t271 = extract<63:56>(v2055)
  t272 = extract<55:48>(v2055)
  t273 = extract<47:40>(v2055)
  t274 = extract<39:32>(v2055)
  t275 = extract<31:24>(v2055)
  t276 = extract<23:16>(v2055)
  t277 = extract<15:8>(v2055)
  t278 = extract<63:56>(v2057)
  t279 = extract<55:48>(v2057)
  t280 = extract<47:40>(v2057)
  t281 = extract<39:32>(v2057)
  t282 = extract<31:24>(v2057)
  t283 = extract<23:16>(v2057)
  t284 = extract<15:8>(v2057)
  t285 = extract<63:56>(v2403)
  t286 = extract<55:48>(v2403)
  t287 = extract<47:40>(v2403)
  t288 = extract<39:32>(v2403)
  t289 = extract<31:24>(v2403)
  t290 = extract<23:16>(v2403)
  t291 = extract<15:8>(v2403)
  t292 = extract<63:56>(v2059)
  t293 = extract<55:48>(v2059)
  t294 = extract<47:40>(v2059)
  t295 = extract<39:32>(v2059)
  t296 = extract<31:24>(v2059)
  t297 = extract<23:16>(v2059)
  t298 = extract<15:8>(v2059)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v3416)
  t307 = extract<55:48>(v3416)
  t308 = extract<47:40>(v3416)
  t309 = extract<39:32>(v3416)
  t310 = extract<31:24>(v3416)
  t311 = extract<23:16>(v3416)
  t312 = extract<15:8>(v3416)
  t313 = (v3636 - v3643)
  t314 = (extract<31:0>(v3662) & extract<31:0>(v3583))
  t315 = extract<63:56>(v3678)
  t316 = extract<55:48>(v3678)
  t317 = extract<47:40>(v3678)
  t318 = extract<39:32>(v3678)
  t319 = extract<31:24>(v3678)
  t320 = extract<23:16>(v3678)
  t321 = extract<15:8>(v3678)
  t322 = extract<63:56>(v3838)
  t323 = extract<55:48>(v3838)
  t324 = extract<47:40>(v3838)
  t325 = extract<39:32>(v3838)
  t326 = extract<31:24>(v3838)
  t327 = extract<23:16>(v3838)
  t328 = extract<15:8>(v3838)
  t329 = extract<63:56>(v3918)
  t330 = extract<55:48>(v3918)
  t331 = extract<47:40>(v3918)
  t332 = extract<39:32>(v3918)
  t333 = extract<31:24>(v3918)
  t334 = extract<23:16>(v3918)
  t335 = extract<15:8>(v3918)
  t336 = extract<63:56>(v3960)
  t337 = extract<55:48>(v3960)
  t338 = extract<47:40>(v3960)
  t339 = extract<39:32>(v3960)
  t340 = extract<31:24>(v3960)
  t341 = extract<23:16>(v3960)
  t342 = extract<15:8>(v3960)
  t343 = extract<63:56>(v4071)
  t344 = extract<55:48>(v4071)
  t345 = extract<47:40>(v4071)
  t346 = extract<39:32>(v4071)
  t347 = extract<31:24>(v4071)
  t348 = extract<23:16>(v4071)
  t349 = extract<15:8>(v4071)
  t350 = (0x1 & ((v4000 == 1) ? 0x1 : 0x0))
  t351 = zext<?>(v4093)
  t352 = (extract<31:0>(v4091) & v4094)
  t353 = extract<63:56>(v4098)
  t354 = extract<55:48>(v4098)
  t355 = extract<47:40>(v4098)
  t356 = extract<39:32>(v4098)
  t357 = extract<31:24>(v4097)
  t358 = extract<23:16>(v4097)
  t359 = extract<15:8>(v4097)
  t360 = (v4485 - v4492)
  t361 = (((v4585 == 1) ? 0x1 : 0x0) & 0x1)
  t362 = zext<?>(v4634)
  t363 = (extract<31:0>(v4531) & v4635)
  t364 = extract<63:56>(v4639)
  t365 = extract<55:48>(v4639)
  t366 = extract<47:40>(v4639)
  t367 = extract<39:32>(v4639)
  t368 = extract<31:24>(v4638)
  t369 = extract<23:16>(v4638)
  t370 = extract<15:8>(v4638)
  t371 = extract<63:56>(v4675)
  t372 = extract<55:48>(v4675)
  t373 = extract<47:40>(v4675)
  t374 = extract<39:32>(v4675)
  t375 = extract<31:24>(v4675)
  t376 = extract<23:16>(v4675)
  t377 = extract<15:8>(v4675)
  t378 = extract<63:56>(v4469)
  t379 = extract<55:48>(v4469)
  t380 = extract<47:40>(v4469)
  t381 = extract<39:32>(v4469)
  t382 = extract<31:24>(v4469)
  t383 = extract<23:16>(v4469)
  t384 = extract<15:8>(v4469)
  t385 = extract<63:56>(v4745)
  t386 = extract<55:48>(v4745)
  t387 = extract<47:40>(v4745)
  t388 = extract<39:32>(v4745)
  t389 = extract<31:24>(v4745)
  t390 = extract<23:16>(v4745)
  t391 = extract<15:8>(v4745)
  t392 = extract<31:0>(v4965)
  t393 = extract<63:56>(v5089)
  t394 = extract<55:48>(v5089)
  t395 = extract<47:40>(v5089)
  t396 = extract<39:32>(v5089)
  t397 = extract<31:24>(v5089)
  t398 = extract<23:16>(v5089)
  t399 = extract<15:8>(v5089)
  t400 = extract<63:56>(v5291)
  t401 = extract<55:48>(v5291)
  t402 = extract<47:40>(v5291)
  t403 = extract<39:32>(v5291)
  t404 = extract<31:24>(v5291)
  t405 = extract<23:16>(v5291)
  t406 = extract<15:8>(v5291)
  t407 = ((((v4547 == 0) ? 0x1 : 0x0) | (((v4565 == 0) ? 0x1 : 0x0) | ((v4514 == 0) ? 0x1 : 0x0))) & 0x6)
  t408 = zext<?>(v5434)
  t409 = extract<63:56>(v5283)
  t410 = extract<55:48>(v5283)
  t411 = extract<47:40>(v5283)
  t412 = extract<39:32>(v5283)
  t413 = extract<31:24>(v5283)
  t414 = extract<23:16>(v5283)
  t415 = extract<15:8>(v5283)
  t416 = extract<63:56>(v5459)
  t417 = extract<55:48>(v5459)
  t418 = extract<47:40>(v5459)
  t419 = extract<39:32>(v5459)
  t420 = extract<31:24>(v5459)
  t421 = extract<23:16>(v5459)
  t422 = extract<15:8>(v5459)
  t423 = extract<63:56>(v5508)
  t424 = extract<55:48>(v5508)
  t425 = extract<47:40>(v5508)
  t426 = extract<39:32>(v5508)
  t427 = extract<31:24>(v5508)
  t428 = extract<23:16>(v5508)
  t429 = extract<15:8>(v5508)
  t430 = extract<63:56>(v5559)
  t431 = extract<55:48>(v5559)
  t432 = extract<47:40>(v5559)
  t433 = extract<39:32>(v5559)
  t434 = extract<31:24>(v5559)
  t435 = extract<23:16>(v5559)
  t436 = extract<15:8>(v5559)
  t437 = (((v5594 == 0) ? 0x1 : 0x0) & 0x6)
  t438 = zext<?>(v5667)
  t439 = extract<63:56>(v5689)
  t440 = extract<55:48>(v5689)
  t441 = extract<47:40>(v5689)
  t442 = extract<39:32>(v5689)
  t443 = extract<31:24>(v5689)
  t444 = extract<23:16>(v5689)
  t445 = extract<15:8>(v5689)
  t446 = extract<63:56>(v5764)
  t447 = extract<55:48>(v5764)
  t448 = extract<47:40>(v5764)
  t449 = extract<39:32>(v5764)
  t450 = extract<31:24>(v5764)
  t451 = extract<23:16>(v5764)
  t452 = extract<15:8>(v5764)
  t453 = extract<7:0>(v6002)
  t454 = (0x2 * extract<7:0>(v6002))
  t455 = (0x3 * extract<7:0>(v6002))
  t456 = (0x4 * extract<7:0>(v6002))
  t457 = (0x5 * extract<7:0>(v6002))
  t458 = (0x6 * extract<7:0>(v6002))
  t459 = (0x7 * extract<7:0>(v6002))
  t460 = (0x8 * extract<7:0>(v6002))
  t461 = (0x9 * extract<7:0>(v6002))
  t462 = (0xa * extract<7:0>(v6002))
  t463 = (0xb * extract<7:0>(v6002))
  t464 = (0xc * extract<7:0>(v6002))
  t465 = (0xd * extract<7:0>(v6002))
  t466 = (0xe * extract<7:0>(v6002))
  t467 = (0xf * extract<7:0>(v6002))
  t468 = (0x10 * extract<7:0>(v6002))
  t469 = (0x11 * extract<7:0>(v6002))
  t470 = (0x12 * extract<7:0>(v6002))
  t471 = (0x13 * extract<7:0>(v6002))
  t472 = (0x14 * extract<7:0>(v6002))
  t473 = (0x15 * extract<7:0>(v6002))
  t474 = (0x16 * extract<7:0>(v6002))
  t475 = (0x17 * extract<7:0>(v6002))
  t476 = (0x18 * extract<7:0>(v6002))
  t477 = (0x19 * extract<7:0>(v6002))
  t478 = (0x1a * extract<7:0>(v6002))
  t479 = (0x1b * extract<7:0>(v6002))
  t480 = (0x1c * extract<7:0>(v6002))
  t481 = (0x1d * extract<7:0>(v6002))
  t482 = (0x1e * extract<7:0>(v6002))
  t483 = (0x1f * extract<7:0>(v6002))
  t484 = (0x20 * extract<7:0>(v6002))
  t485 = (0x21 * extract<7:0>(v6002))
  t486 = (0x22 * extract<7:0>(v6002))
  t487 = (0x23 * extract<7:0>(v6002))
  t488 = (0x24 * extract<7:0>(v6002))
  t489 = (0x25 * extract<7:0>(v6002))
  t490 = (0x26 * extract<7:0>(v6002))
  t491 = (0x27 * extract<7:0>(v6002))
  t492 = (0x28 * extract<7:0>(v6002))
  t493 = (0x29 * extract<7:0>(v6002))
  t494 = (0x2a * extract<7:0>(v6002))
  t495 = (0x2b * extract<7:0>(v6002))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428a026e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14188dc1b: mov rbp, rsp
    rbp = v2783;

    // 0x14188dc25: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14188dc2d: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14188dc4f: seta bl
    rbx = t1;

    // 0x14188dca1: add rdi, rax
    rdi = v2873;

    // 0x14188dcad: mov r10, rsi
    r10 = v2805;

    // 0x14188dcba: mov r11, rsi
    r11 = v2805;

    // 0x14188dcbd: mov r14, rsi
    r14 = v2805;

    // 0x14188dcd5: mov rax, r8
    rax = v2968;

    // 0x14188dce3: mov rdi, r9
    rdi = v2981;

    // 0x14188dcea: add rdi, rcx
    rdi = v2935;

    // 0x14188dced: mov rsi, rdi
    rsi = v2994;

    // 0x14188dcf0: add rdi, rax
    rdi = v2974;

    // 0x14188dcfb: add rbx, rbx
    rbx = v3014;

    // 0x14188dd08: add rax, rdi
    rax = v3029;

    // 0x14188dd0b: mov rdx, rax
    rdx = v3031;

    // 0x14188dd0e: sub rax, rbx
    rax = v3031;

    // 0x14188dd2d: mov r10, r14
    r10 = v2941;

    // 0x14188dd51: mov r9, rdi
    r9 = v3004;

    // 0x14188dd64: mov r11, r8
    r11 = v3125;

    // 0x14188dd96: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x14188ddc6: mov rax, r9
    rax = v3237;

    // 0x14188ddc9: xor rax, rdx
    rax = t2;

    // 0x14188ddcc: imul rax, rdx
    rax = t3;

    // 0x14188ddd0: mov rcx, rax
    rcx = v3314;

    // 0x14188ddd3: shr rcx, 0x3c
    rcx = t4;

    // 0x14188ddd7: mov rsi, rax
    rsi = v3314;

    // 0x14188ddda: shr rsi, 0x20
    rsi = t5;

    // 0x14188ddde: shr rsi, cl
    rsi = t6;

    // 0x14188dde1: xor rsi, rax
    rsi = t7;

    // 0x14188ddee: mov r8, r9
    r8 = v3237;

    // 0x14188ddf1: xor r8, rdi
    r8 = t8;

    // 0x14188ddf4: imul r8, rdi
    r8 = t9;

    // 0x14188ddf8: mov rcx, r8
    rcx = v3361;

    // 0x14188ddfb: shr rcx, 0x3c
    rcx = t10;

    // 0x14188ddff: mov rax, r8
    rax = v3361;

    // 0x14188de02: shr rax, 0x20
    rax = t11;

    // 0x14188de06: shr rax, cl
    rax = t12;

    // 0x14188de09: imul rsi, rdx
    rsi = t13;

    // 0x14188de0d: xor rax, r8
    rax = t14;

    // 0x14188de10: imul rax, rdi
    rax = t15;

    // 0x14188de14: xor rsi, rax
    rsi = t16;

    // 0x14188de21: mov r8, r9
    r8 = v3237;

    // 0x14188de24: mov r10, r9
    r10 = v3237;

    // 0x14188de27: xor r8, rdi
    r8 = t17;

    // 0x14188de2a: imul r8, rdi
    r8 = t18;

    // 0x14188de2e: mov rcx, r8
    rcx = v3425;

    // 0x14188de31: shr rcx, 0x3c
    rcx = t19;

    // 0x14188de35: mov r9, r8
    r9 = v3425;

    // 0x14188de38: shr r9, 0x20
    r9 = t20;

    // 0x14188de3c: shr r9, cl
    r9 = t21;

    // 0x14188de49: add rdx, rsi
    rdx = t22;

    // 0x14188de4c: xor r9, r8
    r9 = t23;

    // 0x14188de4f: imul r9, rdi
    r9 = t24;

    // 0x14188de53: xor r9, rax
    r9 = t25;

    // 0x14188de60: xor rdi, r9
    rdi = t26;

    // 0x14188de6d: mov r8, r10
    r8 = v3416;

    // 0x14188de77: xor r8, rsi
    r8 = t27;

    // 0x14188de7a: imul r8, rsi
    r8 = t28;

    // 0x14188de7e: mov rcx, r8
    rcx = v3513;

    // 0x14188de81: shr rcx, 0x3c
    rcx = t29;

    // 0x14188de85: mov r9, r8
    r9 = v3513;

    // 0x14188de88: shr r9, 0x20
    r9 = t30;

    // 0x14188de8c: shr r9, cl
    r9 = t31;

    // 0x14188de8f: xor r9, r8
    r9 = t32;

    // 0x14188de92: imul r9, rsi
    r9 = t33;

    // 0x14188de96: xor r9, rax
    r9 = t34;

    // 0x14188dea3: xor rcx, r9
    rcx = t35;

    // 0x14188dea8: or rcx, rdi
    rcx = t36;

    // 0x14188deab: sete sil
    rsi = t37;

    // 0x14188deb9: mov r8, r10
    r8 = v3416;

    // 0x14188debc: xor r8, rdi
    r8 = t38;

    // 0x14188debf: imul r8, rdi
    r8 = t39;

    // 0x14188dec3: mov rcx, r8
    rcx = v3596;

    // 0x14188dec6: shr rcx, 0x3c
    rcx = t40;

    // 0x14188deca: mov r9, r8
    r9 = v3596;

    // 0x14188decd: shr r9, 0x20
    r9 = t41;

    // 0x14188ded1: shr r9, cl
    r9 = t42;

    // 0x14188ded4: xor r9, r8
    r9 = t43;

    // 0x14188ded7: imul r9, rdi
    r9 = t44;

    // 0x14188dedb: xor r9, rax
    r9 = t45;

    // 0x14188deee: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14188def6: sete r15b
    r15 = t46;

    // 0x14188defa: and r15d, esi
    r15 = t47;

    // 0x14188defd: imul r15, rdx
    r15 = t48;

    // 0x14188df01: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14188df05: add rcx, r15
    rcx = t49;

    // 0x14188df2c: mov r8, rax
    r8 = v3660;

    // 0x14188df2f: xor r8, rdi
    r8 = t50;

    // 0x14188df32: imul r8, rdi
    r8 = t51;

    // 0x14188df36: mov rcx, r8
    rcx = v3738;

    // 0x14188df39: shr rcx, 0x3c
    rcx = t52;

    // 0x14188df3d: mov rsi, r8
    rsi = v3738;

    // 0x14188df40: shr rsi, 0x20
    rsi = t53;

    // 0x14188df44: shr rsi, cl
    rsi = t54;

    // 0x14188df47: xor rsi, r8
    rsi = t55;

    // 0x14188df4a: imul rsi, rdi
    rsi = t56;

    // 0x14188df58: mov r8, rax
    r8 = v3660;

    // 0x14188df5b: xor r8, rdi
    r8 = t57;

    // 0x14188df5e: imul r8, rdi
    r8 = t58;

    // 0x14188df62: mov rcx, r8
    rcx = v3789;

    // 0x14188df65: shr rcx, 0x3c
    rcx = t59;

    // 0x14188df69: mov r9, r8
    r9 = v3789;

    // 0x14188df6c: shr r9, 0x20
    r9 = t60;

    // 0x14188df70: shr r9, cl
    r9 = t61;

    // 0x14188df73: xor r9, r8
    r9 = t62;

    // 0x14188df76: imul r9, rdi
    r9 = t63;

    // 0x14188df7a: xor r9, rsi
    r9 = t64;

    // 0x14188df87: xor rcx, r9
    rcx = t65;

    // 0x14188df8a: mov r10, rcx
    r10 = v3838;

    // 0x14188df9e: mov r8, rax
    r8 = v3660;

    // 0x14188dfa1: xor r8, rdi
    r8 = t66;

    // 0x14188dfa4: imul r8, rdi
    r8 = t67;

    // 0x14188dfa8: mov rcx, r8
    rcx = v3869;

    // 0x14188dfab: shr rcx, 0x3c
    rcx = t68;

    // 0x14188dfaf: mov r9, r8
    r9 = v3869;

    // 0x14188dfb2: shr r9, 0x20
    r9 = t69;

    // 0x14188dfb6: shr r9, cl
    r9 = t70;

    // 0x14188dfb9: xor r9, r8
    r9 = t71;

    // 0x14188dfbc: imul r9, rdi
    r9 = t72;

    // 0x14188dfc0: xor r9, rsi
    r9 = t73;

    // 0x14188dfcd: xor rcx, r9
    rcx = t74;

    // 0x14188dfd0: mov r8, rcx
    r8 = v3918;

    // 0x14188dfe6: mov r14, r15
    r14 = v3672;

    // 0x14188dfe9: neg r14
    r14 = t75;

    // 0x14188dffd: sub r13, r15
    r13 = t76;

    // 0x14188e000: imul r13, rcx
    r13 = v3981;

    // 0x14188e004: mov rcx, r10
    rcx = v3845;

    // 0x14188e007: or rcx, r8
    rcx = t77;

    // 0x14188e00a: sete bl
    rbx = t78;

    // 0x14188e017: mov r8, rax
    r8 = v3660;

    // 0x14188e01a: xor r8, rdi
    r8 = t79;

    // 0x14188e01d: imul r8, rdi
    r8 = t80;

    // 0x14188e021: mov rcx, r8
    rcx = v4015;

    // 0x14188e024: shr rcx, 0x3c
    rcx = t81;

    // 0x14188e028: mov r9, r8
    r9 = v4015;

    // 0x14188e02b: shr r9, 0x20
    r9 = t82;

    // 0x14188e02f: shr r9, cl
    r9 = t83;

    // 0x14188e032: xor r9, r8
    r9 = t84;

    // 0x14188e035: imul r9, rdi
    r9 = t85;

    // 0x14188e039: and dl, bl
    rdx = t86;

    // 0x14188e03b: xor r9, rsi
    r9 = t87;

    // 0x14188e048: xor rcx, r9
    rcx = t88;

    // 0x14188e057: sete dil
    rdi = t89;

    // 0x14188e05b: movzx ecx, dl
    rcx = t90;

    // 0x14188e05e: and edi, ecx
    rdi = t91;

    // 0x14188e060: mov rbx, rdi
    rbx = v4098;

    // 0x14188e074: xor rax, rdx
    rax = t92;

    // 0x14188e077: imul rax, rdx
    rax = t93;

    // 0x14188e07b: mov rcx, rax
    rcx = v4127;

    // 0x14188e07e: shr rcx, 0x3c
    rcx = t94;

    // 0x14188e082: mov rdi, rax
    rdi = v4127;

    // 0x14188e085: shr rdi, 0x20
    rdi = t95;

    // 0x14188e089: shr rdi, cl
    rdi = t96;

    // 0x14188e08c: xor rdi, rax
    rdi = t97;

    // 0x14188e08f: imul rdi, rdx
    rdi = t98;

    // 0x14188e093: xor rdi, rsi
    rdi = t99;

    // 0x14188e096: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x14188e0a8: mov r8, r9
    r8 = v4174;

    // 0x14188e0ab: xor r8, rsi
    r8 = t100;

    // 0x14188e0ae: imul r8, rsi
    r8 = t101;

    // 0x14188e0b2: mov rcx, r8
    rcx = v4187;

    // 0x14188e0b5: shr rcx, 0x3c
    rcx = t102;

    // 0x14188e0b9: mov rax, r8
    rax = v4187;

    // 0x14188e0bc: shr rax, 0x20
    rax = t103;

    // 0x14188e0c0: shr rax, cl
    rax = t104;

    // 0x14188e0d1: add r12, rdi
    r12 = t105;

    // 0x14188e0d4: xor rax, r8
    rax = t106;

    // 0x14188e0d7: imul rax, rsi
    rax = t107;

    // 0x14188e0e5: mov r8, r9
    r8 = v4174;

    // 0x14188e0e8: xor r8, rdi
    r8 = t108;

    // 0x14188e0eb: imul r8, rdi
    r8 = t109;

    // 0x14188e0ef: mov rcx, r8
    rcx = v4259;

    // 0x14188e0f2: shr rcx, 0x3c
    rcx = t110;

    // 0x14188e0f6: mov rsi, r8
    rsi = v4259;

    // 0x14188e0f9: shr rsi, 0x20
    rsi = t111;

    // 0x14188e0fd: shr rsi, cl
    rsi = t112;

    // 0x14188e100: xor rsi, r8
    rsi = t113;

    // 0x14188e10d: mov r11, r9
    r11 = v4174;

    // 0x14188e110: xor r11, r10
    r11 = t114;

    // 0x14188e113: imul r11, r10
    r11 = t115;

    // 0x14188e117: mov rcx, r11
    rcx = v4306;

    // 0x14188e11a: shr rcx, 0x3c
    rcx = t116;

    // 0x14188e11e: mov r8, r11
    r8 = v4306;

    // 0x14188e121: shr r8, 0x20
    r8 = t117;

    // 0x14188e125: shr r8, cl
    r8 = t118;

    // 0x14188e128: imul rsi, rdi
    rsi = t119;

    // 0x14188e12c: xor r8, r11
    r8 = t120;

    // 0x14188e12f: imul r8, r10
    r8 = t121;

    // 0x14188e13d: mov r10, r9
    r10 = v4174;

    // 0x14188e140: xor r10, rdi
    r10 = t122;

    // 0x14188e143: imul r10, rdi
    r10 = t123;

    // 0x14188e147: mov rcx, r10
    rcx = v4361;

    // 0x14188e14a: shr rcx, 0x3c
    rcx = t124;

    // 0x14188e14e: mov r11, r10
    r11 = v4361;

    // 0x14188e151: shr r11, 0x20
    r11 = t125;

    // 0x14188e155: shr r11, cl
    r11 = t126;

    // 0x14188e158: xor r11, r10
    r11 = t127;

    // 0x14188e15b: imul r11, rdi
    r11 = t128;

    // 0x14188e15f: mov r10, r14
    r10 = v3960;

    // 0x14188e162: sub r10, r13
    r10 = t129;

    // 0x14188e165: add r12, r10
    r12 = t130;

    // 0x14188e168: imul r12, rbx
    r12 = t131;

    // 0x14188e16c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2807;

    // 0x14188e175: sub r10, r12
    r10 = t132;

    // 0x14188e182: add rdi, r10
    rdi = t133;

    // 0x14188e18c: imul rdi, rcx
    rdi = v4444;

    // 0x14188e190: mov r14, rdi
    r14 = v4465;

    // 0x14188e193: xor rsi, rax
    rsi = t134;

    // 0x14188e196: xor r8, rax
    r8 = t135;

    // 0x14188e199: xor r11, rax
    r11 = t136;

    // 0x14188e1ad: setne bl
    rbx = t137;

    // 0x14188e1b4: sete dil
    rdi = t138;

    // 0x14188e1b8: mov r11, rdi
    r11 = v4529;

    // 0x14188e1c7: xor rcx, r8
    rcx = t139;

    // 0x14188e1ca: setne dil
    rdi = t140;

    // 0x14188e1da: xor r8, rsi
    r8 = t141;

    // 0x14188e1dd: setne bl
    rbx = t142;

    // 0x14188e1e4: or r8, rcx
    r8 = t143;

    // 0x14188e1e7: sete bl
    rbx = t144;

    // 0x14188e1ea: and bl, dl
    rbx = t145;

    // 0x14188e1f6: xor r9, r8
    r9 = t146;

    // 0x14188e1f9: imul r9, r8
    r9 = t147;

    // 0x14188e1fd: mov rcx, r9
    rcx = v4605;

    // 0x14188e200: shr rcx, 0x3c
    rcx = t148;

    // 0x14188e204: mov rdx, r9
    rdx = v4605;

    // 0x14188e207: shr rdx, 0x20
    rdx = t149;

    // 0x14188e20b: shr rdx, cl
    rdx = t150;

    // 0x14188e20e: movzx ecx, bl
    rcx = t151;

    // 0x14188e211: and r11d, ecx
    r11 = t152;

    // 0x14188e218: xor rdx, r9
    rdx = t153;

    // 0x14188e21b: imul rdx, r8
    rdx = t154;

    // 0x14188e21f: xor rdx, rax
    rdx = t155;

    // 0x14188e222: sub rdx, r15
    rdx = t156;

    // 0x14188e229: add r12, r13
    r12 = t157;

    // 0x14188e22c: mov rax, rdx
    rax = v4675;

    // 0x14188e22f: sub rax, r12
    rax = t158;

    // 0x14188e236: sub rax, r14
    rax = t159;

    // 0x14188e243: add r8, rax
    r8 = t160;

    // 0x14188e246: imul r8, r11
    r8 = t161;

    // 0x14188e24a: lea rcx, [r14 + r8]
    rcx = t162;

    // 0x14188e252: mov rax, r10
    rax = v4434;

    // 0x14188e255: sub rax, rcx
    rax = t163;

    // 0x14188e262: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2805;

    // 0x14188e269: mov rbx, rsi
    rbx = v4770;

    // 0x14188e26c: xor rbx, r11
    rbx = v4768;

    // 0x14188e273: mov rcx, rbx
    rcx = v4781;

    // 0x14188e27a: mov r9, rbx
    r9 = v4781;

    // 0x14188e28e: add r13, rax
    r13 = t164;

    // 0x14188e2a2: mov rbx, rsi
    rbx = v4770;

    // 0x14188e2a5: xor rbx, r11
    rbx = v4831;

    // 0x14188e2ac: mov rcx, rbx
    rcx = v4842;

    // 0x14188e2b3: mov rdx, rbx
    rdx = v4842;

    // 0x14188e2de: mov rbx, rsi
    rbx = v4770;

    // 0x14188e2e1: xor rbx, r9
    rbx = v4898;

    // 0x14188e2e8: mov rcx, rbx
    rcx = v4909;

    // 0x14188e2ef: mov r15, rbx
    r15 = v4909;

    // 0x14188e310: mov al, byte ptr [rbp - 0x18]
    rax = t165;

    // 0x14188e313: mov ebx, eax
    rbx = t166;

    // 0x14188e315: and bl, byte ptr [rbp - 0x28]
    rbx = t167;

    // 0x14188e327: sete bl
    rbx = t167;

    // 0x14188e334: mov r14, rsi
    r14 = v4770;

    // 0x14188e337: xor r14, r9
    r14 = v5003;

    // 0x14188e33e: mov rcx, r14
    rcx = v5014;

    // 0x14188e345: mov r11, r14
    r11 = v5014;

    // 0x14188e356: and bl, al
    rbx = t167;

    // 0x14188e36b: mov rax, qword ptr [rbp - 0x30]
    rax = v2673;

    // 0x14188e36f: mov r9, qword ptr [rax + 8]
    r9 = v2048;

    // 0x14188e373: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14188e37e: mov rcx, qword ptr [rax + 0x198]
    rcx = v2729;

    // 0x14188e389: mov r15, qword ptr [rax + 0xc0]
    r15 = v2390;

    // 0x14188e39a: mov rax, qword ptr [rbp - 0x20]
    rax = v2905;

    // 0x14188e39e: mov r11, qword ptr [rbp - 0x38]
    r11 = v3285;

    // 0x14188e3ba: mov rax, rsi
    rax = v4770;

    // 0x14188e3bd: xor rax, r11
    rax = v5145;

    // 0x14188e3c4: mov rcx, rax
    rcx = v5156;

    // 0x14188e3cb: mov rbx, rax
    rbx = v5156;

    // 0x14188e3df: add rbx, r10
    rbx = t168;

    // 0x14188e3e2: sub rbx, qword ptr [rbp - 0x50]
    rbx = t169;

    // 0x14188e3e6: sub rbx, r8
    rbx = t170;

    // 0x14188e3e9: sub rbx, r13
    rbx = v5219;

    // 0x14188e3f6: add rcx, rbx
    rcx = t171;

    // 0x14188e3f9: add r12, qword ptr [rbp - 0x40]
    r12 = t172;

    // 0x14188e3fd: add r12, qword ptr [rbp - 0x58]
    r12 = t173;

    // 0x14188e401: add r12, r13
    r12 = v5253;

    // 0x14188e40e: add rax, r12
    rax = t174;

    // 0x14188e415: add rax, rcx
    rax = v5271;

    // 0x14188e418: add r15, rax
    r15 = t175;

    // 0x14188e429: mov r8, qword ptr [rbp - 0x28]
    r8 = v2807;

    // 0x14188e440: sub r9, r10
    r9 = t176;

    // 0x14188e44d: add rbx, r9
    rbx = t177;

    // 0x14188e450: mov r15, qword ptr [rbp - 0x70]
    r15 = v4567;

    // 0x14188e454: mov rdx, r15
    rdx = v5351;

    // 0x14188e457: mov r11, qword ptr [rbp - 0x78]
    r11 = v4516;

    // 0x14188e45b: or rdx, r11
    rdx = t178;

    // 0x14188e45e: mov r9, rdi
    r9 = v4549;

    // 0x14188e461: or r9, rdx
    r9 = t179;

    // 0x14188e464: or r15b, r11b
    r15 = t180;

    // 0x14188e467: mov r12b, byte ptr [rbp - 1]
    r12 = t181;

    // 0x14188e46b: or dil, r12b
    rdi = t140;

    // 0x14188e46e: or dil, r15b
    rdi = t182;

    // 0x14188e481: and dil, dl
    rdi = t183;

    // 0x14188e484: mov rdx, r14
    rdx = v5138;

    // 0x14188e487: mov r15, qword ptr [rbp - 0x48]
    r15 = v4977;

    // 0x14188e48b: or rdx, r15
    rdx = v5425;

    // 0x14188e48e: movzx r11d, dil
    r11 = t184;

    // 0x14188e492: or r11, rdx
    r11 = v5436;

    // 0x14188e495: imul r11, rbx
    r11 = t185;

    // 0x14188e4a6: add rdi, r11
    rdi = t186;

    // 0x14188e4b3: or r10, r14
    r10 = v5138;

    // 0x14188e4b6: or r9, r10
    r9 = v5366;

    // 0x14188e4c3: imul r11, r9
    r11 = t187;

    // 0x14188e4d1: add r9, r11
    r9 = t188;

    // 0x14188e4d4: imul r9, qword ptr [rbp - 0xc0]
    r9 = t189;

    // 0x14188e4e3: mov r13, qword ptr [rbp - 0x10]
    r13 = v4639;

    // 0x14188e4e7: or r11, r13
    r11 = v5521;

    // 0x14188e4ea: or r11, r10
    r11 = v5523;

    // 0x14188e4ed: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3285;

    // 0x14188e4f4: imul rsi, r11
    rsi = t190;

    // 0x14188e4f8: add rsi, rbx
    rsi = t191;

    // 0x14188e4fb: mov r10, rsi
    r10 = v5551;

    // 0x14188e4fe: mov r11, qword ptr [rbp - 0x98]
    r11 = v4071;

    // 0x14188e505: or r11, qword ptr [rbp - 0xa8]
    r11 = t192;

    // 0x14188e50c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5089;

    // 0x14188e510: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5102;

    // 0x14188e514: sub rbx, rsi
    rbx = t193;

    // 0x14188e51a: or r11, qword ptr [rbp - 0xb0]
    r11 = t194;

    // 0x14188e521: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x14188e53e: setne al
    rax = t195;

    // 0x14188e541: or al, cl
    rax = t195;

    // 0x14188e543: and al, r8b
    rax = t196;

    // 0x14188e546: mov r8, qword ptr [rbp - 0x80]
    r8 = v4452;

    // 0x14188e54a: or rdx, r8
    rdx = v5658;

    // 0x14188e54d: movzx eax, al
    rax = t197;

    // 0x14188e550: or rax, r13
    rax = t198;

    // 0x14188e553: or rax, rdx
    rax = t199;

    // 0x14188e556: imul rax, rbx
    rax = t200;

    // 0x14188e55a: add rax, rsi
    rax = t201;

    // 0x14188e56f: add rax, qword ptr [rbp - 0x68]
    rax = t202;

    // 0x14188e573: imul rax, r13
    rax = t203;

    // 0x14188e577: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3960;

    // 0x14188e57e: sub rdx, rax
    rdx = t204;

    // 0x14188e58b: add rcx, rdx
    rcx = t205;

    // 0x14188e58e: add rax, qword ptr [rbp - 0x40]
    rax = t206;

    // 0x14188e59c: add rdx, rax
    rdx = t207;

    // 0x14188e5a3: add rdx, rcx
    rdx = v5752;

    // 0x14188e5ae: mov rax, qword ptr [rbp - 0x90]
    rax = v4098;

    // 0x14188e5b5: or rax, qword ptr [rbp - 0xb8]
    rax = t208;

    // 0x14188e5c6: imul rcx, rax
    rcx = t209;

    // 0x14188e5db: imul rdi, rax
    rdi = t210;

    // 0x14188e5e9: add rax, rdi
    rax = t211;

    // 0x14188e5ec: imul rax, r8
    rax = v5814;

    // 0x14188e5f0: sub rdi, rax
    rdi = t212;

    // 0x14188e5fd: add rdx, rdi
    rdx = t213;

    // 0x14188e600: imul rdx, r13
    rdx = t214;

    // 0x14188e604: sub rdi, rdx
    rdi = t215;

    // 0x14188e611: add rsi, rdi
    rsi = t216;

    // 0x14188e618: sub rdi, rsi
    rdi = v5848;

    // 0x14188e61b: mov r8, rdi
    r8 = v5870;

    // 0x14188e628: add rdi, r8
    rdi = t217;

    // 0x14188e62f: add rax, rcx
    rax = t218;

    // 0x14188e632: add rax, rdx
    rax = t219;

    // 0x14188e635: add rax, rsi
    rax = v5902;

    // 0x14188e638: add rax, rdi
    rax = v5910;

    // 0x14188e645: add rcx, rax
    rcx = t220;

    // 0x14188e648: add rcx, qword ptr [rbp - 0x20]
    rcx = t221;

    // 0x14188e653: pop rbp
    rbp = v2057;

    // 0x1403f6f43: mov rsp, r12
    rsp = v5596;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5459;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rsi = v5508;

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
    rax = v5559;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5689;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f6f53: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t222;
    *(uint8_t*)0x7fff001fee4e = t223;
    *(uint8_t*)0x7fff001fee4d = t224;
    *(uint8_t*)0x7fff001fee4c = t225;
    *(uint8_t*)0x7fff001fee4b = t226;
    *(uint8_t*)0x7fff001fee4a = t227;
    *(uint8_t*)0x7fff001fee49 = t228;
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
    *(uint8_t*)0x7fff001fee77 = t229;
    *(uint8_t*)0x7fff001fee76 = t230;
    *(uint8_t*)0x7fff001fee75 = t231;
    *(uint8_t*)0x7fff001fee74 = t232;
    *(uint8_t*)0x7fff001fee73 = t233;
    *(uint8_t*)0x7fff001fee72 = t234;
    *(uint8_t*)0x7fff001fee71 = t235;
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
    *(uint8_t*)0x7fff001fee97 = t236;
    *(uint8_t*)0x7fff001fee96 = t237;
    *(uint8_t*)0x7fff001fee95 = t238;
    *(uint8_t*)0x7fff001fee94 = t239;
    *(uint8_t*)0x7fff001fee93 = t240;
    *(uint8_t*)0x7fff001fee92 = t241;
    *(uint8_t*)0x7fff001fee91 = t242;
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
    *(uint8_t*)0x7fff001feecf = t243;
    *(uint8_t*)0x7fff001feece = t244;
    *(uint8_t*)0x7fff001feecd = t245;
    *(uint8_t*)0x7fff001feecc = t246;
    *(uint8_t*)0x7fff001feecb = t247;
    *(uint8_t*)0x7fff001feeca = t248;
    *(uint8_t*)0x7fff001feec9 = t249;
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
    *(uint8_t*)0x7fff001fee27 = t250;
    *(uint8_t*)0x7fff001fee26 = t251;
    *(uint8_t*)0x7fff001fee25 = t252;
    *(uint8_t*)0x7fff001fee24 = t253;
    *(uint8_t*)0x7fff001fee23 = t254;
    *(uint8_t*)0x7fff001fee22 = t255;
    *(uint8_t*)0x7fff001fee21 = t256;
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
    *(uint8_t*)0x7fff001fef2f = t257;
    *(uint8_t*)0x7fff001fef2e = t258;
    *(uint8_t*)0x7fff001fef2d = t259;
    *(uint8_t*)0x7fff001fef2c = t260;
    *(uint8_t*)0x7fff001fef2b = t261;
    *(uint8_t*)0x7fff001fef2a = t262;
    *(uint8_t*)0x7fff001fef29 = t263;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t264;
    *(uint8_t*)0x7fff001fef3e = t265;
    *(uint8_t*)0x7fff001fef3d = t266;
    *(uint8_t*)0x7fff001fef3c = t267;
    *(uint8_t*)0x7fff001fef3b = t268;
    *(uint8_t*)0x7fff001fef3a = t269;
    *(uint8_t*)0x7fff001fef39 = t270;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t271;
    *(uint8_t*)0x7fff001fef46 = t272;
    *(uint8_t*)0x7fff001fef45 = t273;
    *(uint8_t*)0x7fff001fef44 = t274;
    *(uint8_t*)0x7fff001fef43 = t275;
    *(uint8_t*)0x7fff001fef42 = t276;
    *(uint8_t*)0x7fff001fef41 = t277;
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
    *(uint8_t*)0x7fff001fef67 = t278;
    *(uint8_t*)0x7fff001fef66 = t279;
    *(uint8_t*)0x7fff001fef65 = t280;
    *(uint8_t*)0x7fff001fef64 = t281;
    *(uint8_t*)0x7fff001fef63 = t282;
    *(uint8_t*)0x7fff001fef62 = t283;
    *(uint8_t*)0x7fff001fef61 = t284;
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
    *(uint8_t*)0x7fff001fef97 = t285;
    *(uint8_t*)0x7fff001fef96 = t286;
    *(uint8_t*)0x7fff001fef95 = t287;
    *(uint8_t*)0x7fff001fef94 = t288;
    *(uint8_t*)0x7fff001fef93 = t289;
    *(uint8_t*)0x7fff001fef92 = t290;
    *(uint8_t*)0x7fff001fef91 = t291;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t292;
    *(uint8_t*)0x7fff001fef9e = t293;
    *(uint8_t*)0x7fff001fef9d = t294;
    *(uint8_t*)0x7fff001fef9c = t295;
    *(uint8_t*)0x7fff001fef9b = t296;
    *(uint8_t*)0x7fff001fef9a = t297;
    *(uint8_t*)0x7fff001fef99 = t298;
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
    *(uint8_t*)0x7fff001fefb7 = t299;
    *(uint8_t*)0x7fff001fefb6 = t300;
    *(uint8_t*)0x7fff001fefb5 = t301;
    *(uint8_t*)0x7fff001fefb4 = t302;
    *(uint8_t*)0x7fff001fefb3 = t303;
    *(uint8_t*)0x7fff001fefb2 = t304;
    *(uint8_t*)0x7fff001fefb1 = t305;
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

    // 0x1403bb099: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428a027f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428a028d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1428a02a2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xcd;
    *(uint8_t*)0x7fff001fefe6 = 0x6d;
    *(uint8_t*)0x7fff001fefe5 = 0xfa;
    *(uint8_t*)0x7fff001fefe4 = 0x44;
    *(uint8_t*)0x7fff001fefe3 = 0x5;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0x97;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14188dc1a: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14188dc4c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xf3dca791dcf13fa4;

    // 0x14188dc5f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x388d63e396353d48;

    // 0x14188dc70: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x388d63e396353d47;

    // 0x14188dc76: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14188dca4: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2905;

    // 0x14188dcc0: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14188dd6e: cmp rcx, rsi
    *(bytes<0>*)<sym> = v2935;

    // 0x14188dd75: cmp r8, rsi
    *(bytes<0>*)<sym> = v3125;

    // 0x14188dd93: cmp rdx, r9
    *(bytes<0>*)<sym> = v3143;

    // 0x14188dda4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14188ddb8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x3f;
    *(uint8_t*)0x7fff001fedfe = 0x2f;
    *(uint8_t*)0x7fff001fedfd = 0x58;
    *(uint8_t*)0x7fff001fedfc = 0x63;
    *(uint8_t*)0x7fff001fedfb = 0x3f;
    *(uint8_t*)0x7fff001fedfa = 0xec;
    *(uint8_t*)0x7fff001fedf9 = 0x44;
    *(uint64_t*)0x7fff001fedf8 = v3285;

    // 0x14188de70: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t306;
    *(uint8_t*)0x7fff001fed76 = t307;
    *(uint8_t*)0x7fff001fed75 = t308;
    *(uint8_t*)0x7fff001fed74 = t309;
    *(uint8_t*)0x7fff001fed73 = t310;
    *(uint8_t*)0x7fff001fed72 = t311;
    *(uint8_t*)0x7fff001fed71 = t312;
    *(uint64_t*)0x7fff001fed70 = v3416;

    // 0x14188deeb: cmp r9, rax
    *(bytes<0>*)<sym> = t313;

    // 0x14188defa: and r15d, esi
    *(bytes<0>*)<sym> = t314;

    // 0x14188df08: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t315;
    *(uint8_t*)0x7fff001fedf6 = t316;
    *(uint8_t*)0x7fff001fedf5 = t317;
    *(uint8_t*)0x7fff001fedf4 = t318;
    *(uint8_t*)0x7fff001fedf3 = t319;
    *(uint8_t*)0x7fff001fedf2 = t320;
    *(uint8_t*)0x7fff001fedf1 = t321;
    *(uint64_t*)0x7fff001fedf0 = v3678;

    // 0x14188df18: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xcd;
    *(uint8_t*)0x7fff001fee0e = 0x6d;
    *(uint8_t*)0x7fff001fee0d = 0xfa;
    *(uint8_t*)0x7fff001fee0c = 0x44;
    *(uint8_t*)0x7fff001fee0b = 0x5;
    *(uint8_t*)0x7fff001fee0a = 0x3a;
    *(uint8_t*)0x7fff001fee09 = 0x97;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x14188df1c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x608094b72ff5ea80;

    // 0x14188df8d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t322;
    *(uint8_t*)0x7fff001fed8e = t323;
    *(uint8_t*)0x7fff001fed8d = t324;
    *(uint8_t*)0x7fff001fed8c = t325;
    *(uint8_t*)0x7fff001fed8b = t326;
    *(uint8_t*)0x7fff001fed8a = t327;
    *(uint8_t*)0x7fff001fed89 = t328;
    *(uint64_t*)0x7fff001fed88 = v3838;

    // 0x14188dfd3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t329;
    *(uint8_t*)0x7fff001fed86 = t330;
    *(uint8_t*)0x7fff001fed85 = t331;
    *(uint8_t*)0x7fff001fed84 = t332;
    *(uint8_t*)0x7fff001fed83 = t333;
    *(uint8_t*)0x7fff001fed82 = t334;
    *(uint8_t*)0x7fff001fed81 = t335;
    *(uint64_t*)0x7fff001fed80 = v3918;

    // 0x14188dfdf: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3940;

    // 0x14188dfec: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t336;
    *(uint8_t*)0x7fff001fedae = t337;
    *(uint8_t*)0x7fff001fedad = t338;
    *(uint8_t*)0x7fff001fedac = t339;
    *(uint8_t*)0x7fff001fedab = t340;
    *(uint8_t*)0x7fff001fedaa = t341;
    *(uint8_t*)0x7fff001feda9 = t342;
    *(uint64_t*)0x7fff001feda8 = v3960;

    // 0x14188e04b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t343;
    *(uint8_t*)0x7fff001fed9e = t344;
    *(uint8_t*)0x7fff001fed9d = t345;
    *(uint8_t*)0x7fff001fed9c = t346;
    *(uint8_t*)0x7fff001fed9b = t347;
    *(uint8_t*)0x7fff001fed9a = t348;
    *(uint8_t*)0x7fff001fed99 = t349;
    *(uint64_t*)0x7fff001fed98 = v4071;

    // 0x14188e05b: movzx ecx, dl
    *(bytes<0>*)<sym> = t350;
    *(bytes<0>*)<sym> = t351;

    // 0x14188e05e: and edi, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x14188e063: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t353;
    *(uint8_t*)0x7fff001feda6 = t354;
    *(uint8_t*)0x7fff001feda5 = t355;
    *(uint8_t*)0x7fff001feda4 = t356;
    *(uint8_t*)0x7fff001feda3 = t357;
    *(uint8_t*)0x7fff001feda2 = t358;
    *(uint8_t*)0x7fff001feda1 = t359;
    *(uint64_t*)0x7fff001feda0 = v4098;

    // 0x14188e0c3: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14188e188: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4452;

    // 0x14188e1aa: cmp r11, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x14188e1b0: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4516;

    // 0x14188e1e0: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4567;

    // 0x14188e20e: movzx ecx, bl
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x14188e211: and r11d, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x14188e214: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
    *(uint64_t*)0x7fff001fee20 = v4639;

    // 0x14188e225: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v4675;

    // 0x14188e232: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t378;
    *(uint8_t*)0x7fff001fede6 = t379;
    *(uint8_t*)0x7fff001fede5 = t380;
    *(uint8_t*)0x7fff001fede4 = t381;
    *(uint8_t*)0x7fff001fede3 = t382;
    *(uint8_t*)0x7fff001fede2 = t383;
    *(uint8_t*)0x7fff001fede1 = t384;
    *(uint64_t*)0x7fff001fede0 = v4469;

    // 0x14188e24e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t385;
    *(uint8_t*)0x7fff001fedde = t386;
    *(uint8_t*)0x7fff001feddd = t387;
    *(uint8_t*)0x7fff001feddc = t388;
    *(uint8_t*)0x7fff001feddb = t389;
    *(uint8_t*)0x7fff001fedda = t390;
    *(uint8_t*)0x7fff001fedd9 = t391;
    *(uint64_t*)0x7fff001fedd8 = v4745;

    // 0x14188e313: mov ebx, eax
    *(bytes<0>*)<sym> = t392;

    // 0x14188e31c: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4977;

    // 0x14188e368: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3424ef5723762f50;

    // 0x14188e37a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v5089;

    // 0x14188e385: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb3;
    *(uint8_t*)0x7fff001fedd6 = 0x7;
    *(uint8_t*)0x7fff001fedd5 = 0x5b;
    *(uint8_t*)0x7fff001fedd4 = 0x26;
    *(uint8_t*)0x7fff001fedd3 = 0x15;
    *(uint8_t*)0x7fff001fedd2 = 0x30;
    *(uint8_t*)0x7fff001fedd1 = 0xa5;
    *(uint64_t*)0x7fff001fedd0 = v5102;

    // 0x14188e3a2: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x3f;
    *(uint8_t*)0x7fff001ff00e = 0x2f;
    *(uint8_t*)0x7fff001ff00d = 0x58;
    *(uint8_t*)0x7fff001ff00c = 0x63;
    *(uint8_t*)0x7fff001ff00b = 0x3f;
    *(uint8_t*)0x7fff001ff00a = 0xec;
    *(uint8_t*)0x7fff001ff009 = 0x44;
    *(uint64_t*)0x7fff001ff008 = v5121;

    // 0x14188e41b: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t400;
    *(uint8_t*)0x7fff001fee16 = t401;
    *(uint8_t*)0x7fff001fee15 = t402;
    *(uint8_t*)0x7fff001fee14 = t403;
    *(uint8_t*)0x7fff001fee13 = t404;
    *(uint8_t*)0x7fff001fee12 = t405;
    *(uint8_t*)0x7fff001fee11 = t406;
    *(uint64_t*)0x7fff001fee10 = v5291;

    // 0x14188e42d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x608094b72ff5ea7f;

    // 0x14188e48e: movzx r11d, dil
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x14188e525: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t409;
    *(uint8_t*)0x7fff001fee46 = t410;
    *(uint8_t*)0x7fff001fee45 = t411;
    *(uint8_t*)0x7fff001fee44 = t412;
    *(uint8_t*)0x7fff001fee43 = t413;
    *(uint8_t*)0x7fff001fee42 = t414;
    *(uint8_t*)0x7fff001fee41 = t415;
    *(uint64_t*)0x7fff001fee40 = v5283;

    // 0x14188e529: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v5459;

    // 0x14188e52e: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t423;
    *(uint8_t*)0x7fff001feece = t424;
    *(uint8_t*)0x7fff001feecd = t425;
    *(uint8_t*)0x7fff001feecc = t426;
    *(uint8_t*)0x7fff001feecb = t427;
    *(uint8_t*)0x7fff001feeca = t428;
    *(uint8_t*)0x7fff001feec9 = t429;
    *(uint64_t*)0x7fff001feec8 = v5508;

    // 0x14188e536: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t430;
    *(uint8_t*)0x7fff001fef36 = t431;
    *(uint8_t*)0x7fff001fef35 = t432;
    *(uint8_t*)0x7fff001fef34 = t433;
    *(uint8_t*)0x7fff001fef33 = t434;
    *(uint8_t*)0x7fff001fef32 = t435;
    *(uint8_t*)0x7fff001fef31 = t436;
    *(uint64_t*)0x7fff001fef30 = v5559;

    // 0x14188e54d: movzx eax, al
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x14188e55d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t439;
    *(uint8_t*)0x7fff001fef46 = t440;
    *(uint8_t*)0x7fff001fef45 = t441;
    *(uint8_t*)0x7fff001fef44 = t442;
    *(uint8_t*)0x7fff001fef43 = t443;
    *(uint8_t*)0x7fff001fef42 = t444;
    *(uint8_t*)0x7fff001fef41 = t445;
    *(uint64_t*)0x7fff001fef40 = v5689;

    // 0x14188e5a6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t446;
    *(uint8_t*)0x7fff001fefde = t447;
    *(uint8_t*)0x7fff001fefdd = t448;
    *(uint8_t*)0x7fff001fefdc = t449;
    *(uint8_t*)0x7fff001fefdb = t450;
    *(uint8_t*)0x7fff001fefda = t451;
    *(uint8_t*)0x7fff001fefd9 = t452;
    *(uint64_t*)0x7fff001fefd8 = v5764;

    // 0x1403f6f46: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x6f;
    *(uint64_t*)0x7fff001fee38 = 0x1403f6f4b;

    // 0x1403f6f53: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x6f;
    *(uint64_t*)0x7fff001feff8 = 0x1403f6f57;

    // 0x3f2f58633fec4445: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t453;
    *(uint8_t*)0x3f2f58633fec4445 = t453;

    // 0x3f2f58633fec4447: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t454;
    *(uint8_t*)0x3f2f58633fec4445 = t454;

    // 0x3f2f58633fec4449: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t455;
    *(uint8_t*)0x3f2f58633fec4445 = t455;

    // 0x3f2f58633fec444b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t456;
    *(uint8_t*)0x3f2f58633fec4445 = t456;

    // 0x3f2f58633fec444d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t457;
    *(uint8_t*)0x3f2f58633fec4445 = t457;

    // 0x3f2f58633fec444f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t458;
    *(uint8_t*)0x3f2f58633fec4445 = t458;

    // 0x3f2f58633fec4451: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t459;
    *(uint8_t*)0x3f2f58633fec4445 = t459;

    // 0x3f2f58633fec4453: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t460;
    *(uint8_t*)0x3f2f58633fec4445 = t460;

    // 0x3f2f58633fec4455: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t461;
    *(uint8_t*)0x3f2f58633fec4445 = t461;

    // 0x3f2f58633fec4457: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t462;
    *(uint8_t*)0x3f2f58633fec4445 = t462;

    // 0x3f2f58633fec4459: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t463;
    *(uint8_t*)0x3f2f58633fec4445 = t463;

    // 0x3f2f58633fec445b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t464;
    *(uint8_t*)0x3f2f58633fec4445 = t464;

    // 0x3f2f58633fec445d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t465;
    *(uint8_t*)0x3f2f58633fec4445 = t465;

    // 0x3f2f58633fec445f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t466;
    *(uint8_t*)0x3f2f58633fec4445 = t466;

    // 0x3f2f58633fec4461: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t467;
    *(uint8_t*)0x3f2f58633fec4445 = t467;

    // 0x3f2f58633fec4463: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t468;
    *(uint8_t*)0x3f2f58633fec4445 = t468;

    // 0x3f2f58633fec4465: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t469;
    *(uint8_t*)0x3f2f58633fec4445 = t469;

    // 0x3f2f58633fec4467: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t470;
    *(uint8_t*)0x3f2f58633fec4445 = t470;

    // 0x3f2f58633fec4469: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t471;
    *(uint8_t*)0x3f2f58633fec4445 = t471;

    // 0x3f2f58633fec446b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t472;
    *(uint8_t*)0x3f2f58633fec4445 = t472;

    // 0x3f2f58633fec446d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t473;
    *(uint8_t*)0x3f2f58633fec4445 = t473;

    // 0x3f2f58633fec446f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t474;
    *(uint8_t*)0x3f2f58633fec4445 = t474;

    // 0x3f2f58633fec4471: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t475;
    *(uint8_t*)0x3f2f58633fec4445 = t475;

    // 0x3f2f58633fec4473: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t476;
    *(uint8_t*)0x3f2f58633fec4445 = t476;

    // 0x3f2f58633fec4475: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t477;
    *(uint8_t*)0x3f2f58633fec4445 = t477;

    // 0x3f2f58633fec4477: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t478;
    *(uint8_t*)0x3f2f58633fec4445 = t478;

    // 0x3f2f58633fec4479: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t479;
    *(uint8_t*)0x3f2f58633fec4445 = t479;

    // 0x3f2f58633fec447b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t480;
    *(uint8_t*)0x3f2f58633fec4445 = t480;

    // 0x3f2f58633fec447d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t481;
    *(uint8_t*)0x3f2f58633fec4445 = t481;

    // 0x3f2f58633fec447f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t482;
    *(uint8_t*)0x3f2f58633fec4445 = t482;

    // 0x3f2f58633fec4481: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t483;
    *(uint8_t*)0x3f2f58633fec4445 = t483;

    // 0x3f2f58633fec4483: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t484;
    *(uint8_t*)0x3f2f58633fec4445 = t484;

    // 0x3f2f58633fec4485: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t485;
    *(uint8_t*)0x3f2f58633fec4445 = t485;

    // 0x3f2f58633fec4487: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t486;
    *(uint8_t*)0x3f2f58633fec4445 = t486;

    // 0x3f2f58633fec4489: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t487;
    *(uint8_t*)0x3f2f58633fec4445 = t487;

    // 0x3f2f58633fec448b: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t488;
    *(uint8_t*)0x3f2f58633fec4445 = t488;

    // 0x3f2f58633fec448d: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t489;
    *(uint8_t*)0x3f2f58633fec4445 = t489;

    // 0x3f2f58633fec448f: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t490;
    *(uint8_t*)0x3f2f58633fec4445 = t490;

    // 0x3f2f58633fec4491: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t491;
    *(uint8_t*)0x3f2f58633fec4445 = t491;

    // 0x3f2f58633fec4493: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t492;
    *(uint8_t*)0x3f2f58633fec4445 = t492;

    // 0x3f2f58633fec4495: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t493;
    *(uint8_t*)0x3f2f58633fec4445 = t493;

    // 0x3f2f58633fec4497: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t494;
    *(uint8_t*)0x3f2f58633fec4445 = t494;

    // 0x3f2f58633fec4499: add byte ptr [rax], al
    *(uint8_t*)0x3f2f58633fec4445 = t495;
    *(uint8_t*)0x3f2f58633fec4445 = t495;
```
