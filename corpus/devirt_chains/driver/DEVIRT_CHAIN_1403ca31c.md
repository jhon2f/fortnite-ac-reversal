# Devirtualized pseudocode — chain driver_1403ca31c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ca31c` |
| seed | `0x171f759501e9c26c` |
| insns_emulated | `3555` |
| expected_insns | `1021` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe444203c6642823d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1008 |
| raw mem_writes | 6010 |
| stmts after lifting | 2224 |
| constant-only writes before fold | 1222 |
| constant-only writes after fold  | 1222 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 645 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0xe444203c66426f2f
   rcx = 0xe631308f9732a0d7
   rdx = 0xf134c999cd8d7900
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xe444203c6642823f
```

## CSE common sub-expressions

```
    t1 = (v3283 ^ v3281)
    t2 = (v3285 * v3281)
    t3 = (v3296 >> 0x3c)
    t4 = zext<?>(v3333)
    t5 = (v3326 >> (zext<64>(extract<7:0>(v3298)) & 0x3f))
    t6 = (v3336 ^ v3292)
    t7 = (v3352 ^ v3350)
    t8 = (v3354 * v3350)
    t9 = (v3365 >> 0x3c)
   t10 = zext<?>(v3385)
   t11 = (v3378 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t12 = (v3343 * v3281)
   t13 = (v3388 ^ v3361)
   t14 = (v3399 * v3350)
   t15 = (v3395 ^ v3406)
   t16 = (v3432 ^ v3417)
   t17 = (v3434 * v3417)
   t18 = (v3445 >> 0x3c)
   t19 = zext<?>(v3465)
   t20 = (v3458 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t21 = (v3475 + v3410)
   t22 = (v3468 ^ v3441)
   t23 = (v3485 * v3417)
   t24 = (v3492 ^ v3406)
   t25 = (v3505 ^ v3503)
   t26 = (v3507 * v3503)
   t27 = (v3518 >> 0x3c)
   t28 = zext<?>(v3538)
   t29 = (v3531 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t30 = (v3548 ^ v3496)
   t31 = (v3541 ^ v3514)
   t32 = (v3557 * v3503)
   t33 = (v3564 ^ v3406)
   t34 = (v3575 ^ v3568)
   t35 = (v3577 | v3550)
   t36 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t37 = (v3279 ^ v3615)
   t38 = (v3617 * v3615)
   t39 = (v3628 >> 0x3c)
   t40 = zext<?>(v3648)
   t41 = (v3641 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t42 = (v3651 ^ v3624)
   t43 = (v3658 * v3615)
   t44 = (v3665 ^ v3406)
   t45 = concat(0x0, ((v3691 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3695)
   t47 = (v3696 * v3477)
   t48 = (v3960 - v3703)
   t49 = (v3962 + 0x5b3df)
   t50 = (v3978 + v3703)
   t51 = (v4180 - v4172)
   t52 = (v4190 + v4182)
   t53 = (v4206 ^ v4204)
   t54 = (v4208 * v4204)
   t55 = (v4219 >> 0x3c)
   t56 = (v4245 >> 0x20)
   t57 = zext<?>(v4256)
   t58 = (v4249 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
   t59 = (v4259 ^ v4215)
   t60 = (v4278 * v4204)
   t61 = (v4291 ^ v4289)
   t62 = (v4293 * v4289)
   t63 = (v4304 >> 0x3c)
   t64 = (v4313 >> 0x20)
   t65 = zext<?>(v4324)
   t66 = (v4317 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t67 = (v4327 ^ v4300)
   t68 = (v4334 * v4289)
   t69 = (v4285 ^ v4341)
   t70 = (v4352 ^ v4345)
   t71 = (v4376 ^ v4374)
   t72 = (v4378 * v4374)
   t73 = (v4389 >> 0x3c)
   t74 = (v4398 >> 0x20)
   t75 = zext<?>(v4409)
   t76 = (v4402 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t77 = (v4412 ^ v4385)
   t78 = (v4419 * v4374)
   t79 = (v4426 ^ v4341)
   t80 = (v4437 ^ v4430)
   t81 = (v4470 - v4270)
   t82 = (v4497 | v4439)
   t83 = concat(0x33b3b2d1a4c975, ((v4504 == 1) ? 0x1 : 0x0))
   t84 = (v4510 ^ v4508)
   t85 = (v4512 * v4508)
   t86 = (v4523 >> 0x3c)
   t87 = (v4532 >> 0x20)
   t88 = zext<?>(v4543)
   t89 = (v4536 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t90 = concat(0x33b3b2d1a4c975, (((v4504 == 1) ? 0x1 : 0x0) & 0x1))
   t91 = (v4546 ^ v4519)
   t92 = (v4560 * v4508)
   t93 = (v4567 ^ v4341)
   t94 = (v4578 ^ v4571)
   t95 = concat(0x0, ((v4585 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4603)
   t97 = zext<?>(v4606)
   t98 = (v4202 ^ v4627)
   t99 = (v4629 * v4627)
  t100 = (v4640 >> 0x3c)
  t101 = (v4649 >> 0x20)
  t102 = zext<?>(v4660)
  t103 = (v4653 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
  t104 = (v4663 ^ v4636)
  t105 = (v4670 * v4627)
  t106 = (v4677 ^ v4341)
  t107 = (v4699 - v4270)
  t108 = (v4701 - v4493)
  t109 = (v4717 + v4709)
  t110 = (v4719 * v4614)
  t111 = (v4493 + v4956)
  t112 = (v4971 + v4270)
  t113 = (v4981 - v4973)
  t114 = (v5184 - v4270)
  t115 = (v5186 - v4493)
  t116 = (v5194 - v4956)
  t117 = (v5218 + v5210)
  t118 = (v4973 + v5230)
  t119 = (v5259 + v5251)
  t120 = (v5493 - v5563)
  t121 = (v5565 + v5556)
  t122 = (v5585 | v4480)
  t123 = zext<?>(v5611)
  t124 = zext<?>(v5614)
  t125 = zext<?>(v5622)
  t126 = zext<?>(v5625)
  t127 = zext<?>(v5633)
  t128 = zext<?>(v5642)
  t129 = zext<?>(v5645)
  t130 = zext<?>(v5653)
  t131 = zext<?>(v5662)
  t132 = zext<?>(v5671)
  t133 = zext<?>(v5680)
  t134 = (v5688 >> 0x1a)
  t135 = zext<?>(v5697)
  t136 = zext<?>(v5700)
  t137 = (v5708 >> 0x19)
  t138 = zext<?>(v5730)
  t139 = concat(0x0, (((~(v5747) & ~(v5751)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5763)
  t141 = zext<?>(v5774)
  t142 = zext<?>(v5783)
  t143 = (v5784 << 0x1a)
  t144 = (v5681 | v5794)
  t145 = zext<?>(v5808)
  t146 = (v5816 >> 0x34)
  t147 = (v5710 >> 0x33)
  t148 = zext<?>(v5832)
  t149 = zext<?>(v5840)
  t150 = zext<?>(v5848)
  t151 = zext<?>(v5857)
  t152 = concat(0x0, ((v5878 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v5882)
  t154 = concat(0x0, (((~(v5899) & ~(v5903)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5907)
  t156 = zext<?>(v5915)
  t157 = concat(extract<63:16>(v5818), (extract<15:0>(v5818) + zext<?>(v5926)))
  t158 = zext<?>(v5940)
  t159 = zext<?>(v5949)
  t160 = (v5950 << 0x34)
  t161 = (v5801 & v5965)
  t162 = (v5967 - v5563)
  t163 = (v5974 + v5958)
  t164 = (v5990 * v5563)
  t165 = (v5563 + v5581)
  t166 = (v5982 - v5581)
  t167 = (v5992 - v5581)
  t168 = (v6004 * v5594)
  t169 = (v5996 + v6020)
  t170 = (v6012 - v6020)
  t171 = (v6203 - v6224)
  t172 = (v6224 + v6234)
  t173 = (v6582 - v6238)
  t174 = (v6604 + v6597)
  t175 = (v6612 * v5587)
  t176 = (v6626 - v6238)
  t177 = (v6633 - v6620)
  t178 = (v6649 + v6641)
  t179 = (v6238 + v6620)
  t180 = (v6620 + v6234)
  t181 = -(v6689)
  t182 = (v6765 | v4354)
  t183 = (v6783 - v6774)
  t184 = (v6767 | v4439)
  t185 = concat(0x0, ((v6829 == 0) ? 0x1 : 0x0))
  t186 = concat(0x0, (((v6829 == 0) ? 0x1 : 0x0) & 0xc))
  t187 = zext<?>(v6848)
  t188 = (v6853 * v6785)
  t189 = (v6860 + v6774)
  t190 = (v6995 - v6997)
  t191 = (v6997 + v7009)
  t192 = (v7015 - v7009)
  t193 = (v6999 - v7009)
  t194 = (v7031 * v5587)
  t195 = (v7023 + v7047)
  t196 = (v7039 - v7047)
  t197 = (v7079 - v6182)
  t198 = (v7089 + v7081)
  t199 = (v6942 | v4607)
  t200 = (v7099 * v7091)
  t201 = (v7106 + v6203)
  t202 = (v7257 & v7253)
  t203 = (v7259 + v7259)
  t204 = (v7255 + v7253)
  t205 = (v7274 - v7266)
  t206 = (v7276 & v7286)
  t207 = (v7278 & v7286)
  t208 = (v7302 >> 0x2a)
  t209 = (v7255 >> 0x29)
  t210 = zext<?>(v7318)
  t211 = concat(0x0, (((~(v7335) & ~(v7339)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v7343)
  t213 = zext<?>(v7466)
  t214 = zext<?>(v7475)
  t215 = zext<?>(v7484)
  t216 = (v7485 << 0x2a)
  t217 = (v7295 - v7234)
  t218 = (v7500 + v7493)
  t219 = (v7234 + v7516)
  t220 = (v7554 - v7531)
  t221 = (v7561 * v5587)
  t222 = (v7524 - v7531)
  t223 = (v7573 - v7569)
  t224 = (v7589 + v7581)
  t225 = (v7531 + v7569)
  t226 = (v7569 + v7516)
  t227 = -(v7629)
  t228 = (v7672 - v7670)
  t229 = (v7682 + v7674)
  t230 = (v7684 * v7692)
  t231 = (v7700 - v7694)
  t232 = (v7718 + v7716)
  t233 = (v7728 + v7694)
  t234 = (v7744 + v7736)
  t235 = (v7829 * v7692)
  t236 = (v7821 - v7837)
  t237 = (v7849 + v7841)
  t238 = (v7873 + v7871)
  t239 = (v7903 + v7837)
  t240 = (v7935 + v7927)
  t241 = (v7937 + v7359)
  t242 = (v8121 * v8119)
  t243 = (v8127 >> 0x20)
  t244 = (v8136 >> 0x3c)
  t245 = (v8129 >> (zext<64>(extract<7:0>(v8138)) & 0x3f))
  t246 = (v8145 ^ v8123)
  t247 = (v8154 * v8119)
  t248 = (v8161 ^ v8117)
  t249 = (v8115 << 0x24)
  t250 = (v8172 | v8011)
  t251 = (v8199 * v8165)
  t252 = (v8205 ^ v8117)
  t253 = (v8207 ^ v8201)
  t254 = (v8165 * v8152)
  t255 = (v8225 - v8221)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2050)
  t264 = extract<55:48>(v2050)
  t265 = extract<47:40>(v2050)
  t266 = extract<39:32>(v2050)
  t267 = extract<31:24>(v2050)
  t268 = extract<23:16>(v2050)
  t269 = extract<15:8>(v2050)
  t270 = extract<63:56>(v2054)
  t271 = extract<55:48>(v2054)
  t272 = extract<47:40>(v2054)
  t273 = extract<39:32>(v2054)
  t274 = extract<31:24>(v2054)
  t275 = extract<23:16>(v2054)
  t276 = extract<15:8>(v2054)
  t277 = extract<63:56>(v2058)
  t278 = extract<55:48>(v2058)
  t279 = extract<47:40>(v2058)
  t280 = extract<39:32>(v2058)
  t281 = extract<31:24>(v2058)
  t282 = extract<23:16>(v2058)
  t283 = extract<15:8>(v2058)
  t284 = extract<63:56>(v2056)
  t285 = extract<55:48>(v2056)
  t286 = extract<47:40>(v2056)
  t287 = extract<39:32>(v2056)
  t288 = extract<31:24>(v2056)
  t289 = extract<23:16>(v2056)
  t290 = extract<15:8>(v2056)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2053)
  t299 = extract<55:48>(v2053)
  t300 = extract<47:40>(v2053)
  t301 = extract<39:32>(v2053)
  t302 = extract<31:24>(v2053)
  t303 = extract<23:16>(v2053)
  t304 = extract<15:8>(v2053)
  t305 = extract<63:56>(v2055)
  t306 = extract<55:48>(v2055)
  t307 = extract<47:40>(v2055)
  t308 = extract<39:32>(v2055)
  t309 = extract<31:24>(v2055)
  t310 = extract<23:16>(v2055)
  t311 = extract<15:8>(v2055)
  t312 = extract<63:56>(v2057)
  t313 = extract<55:48>(v2057)
  t314 = extract<47:40>(v2057)
  t315 = extract<39:32>(v2057)
  t316 = extract<31:24>(v2057)
  t317 = extract<23:16>(v2057)
  t318 = extract<15:8>(v2057)
  t319 = extract<63:56>(v2403)
  t320 = extract<55:48>(v2403)
  t321 = extract<47:40>(v2403)
  t322 = extract<39:32>(v2403)
  t323 = extract<31:24>(v2403)
  t324 = extract<23:16>(v2403)
  t325 = extract<15:8>(v2403)
  t326 = extract<63:56>(v2059)
  t327 = extract<55:48>(v2059)
  t328 = extract<47:40>(v2059)
  t329 = extract<39:32>(v2059)
  t330 = extract<31:24>(v2059)
  t331 = extract<23:16>(v2059)
  t332 = extract<15:8>(v2059)
  t333 = extract<63:56>(v2049)
  t334 = extract<55:48>(v2049)
  t335 = extract<47:40>(v2049)
  t336 = extract<39:32>(v2049)
  t337 = extract<31:24>(v2049)
  t338 = extract<23:16>(v2049)
  t339 = extract<15:8>(v2049)
  t340 = extract<31:0>(v3298)
  t341 = extract<31:0>(v3367)
  t342 = extract<31:0>(v3447)
  t343 = extract<31:0>(v3520)
  t344 = extract<31:0>(v3630)
  t345 = (v3669 - v3676)
  t346 = (extract<31:0>(v3693) & extract<31:0>(v3613))
  t347 = extract<31:0>(v4221)
  t348 = extract<31:0>(v4306)
  t349 = extract<63:56>(v4354)
  t350 = extract<55:48>(v4354)
  t351 = extract<47:40>(v4354)
  t352 = extract<39:32>(v4354)
  t353 = extract<31:24>(v4354)
  t354 = extract<23:16>(v4354)
  t355 = extract<15:8>(v4354)
  t356 = extract<31:0>(v4391)
  t357 = extract<63:56>(v4439)
  t358 = extract<55:48>(v4439)
  t359 = extract<47:40>(v4439)
  t360 = extract<39:32>(v4439)
  t361 = extract<31:24>(v4439)
  t362 = extract<23:16>(v4439)
  t363 = extract<15:8>(v4439)
  t364 = extract<31:0>(v4525)
  t365 = extract<63:56>(v4580)
  t366 = extract<55:48>(v4580)
  t367 = extract<47:40>(v4580)
  t368 = extract<39:32>(v4580)
  t369 = extract<31:24>(v4580)
  t370 = extract<23:16>(v4580)
  t371 = extract<15:8>(v4580)
  t372 = (((v4504 == 1) ? 0x1 : 0x0) & 0x1)
  t373 = zext<?>(v4602)
  t374 = (extract<31:0>(v4600) & v4603)
  t375 = extract<63:56>(v4607)
  t376 = extract<55:48>(v4607)
  t377 = extract<47:40>(v4607)
  t378 = extract<39:32>(v4607)
  t379 = extract<31:24>(v4606)
  t380 = extract<23:16>(v4606)
  t381 = extract<15:8>(v4606)
  t382 = extract<31:0>(v4642)
  t383 = extract<63:56>(v4681)
  t384 = extract<55:48>(v4681)
  t385 = extract<47:40>(v4681)
  t386 = extract<39:32>(v4681)
  t387 = extract<31:24>(v4681)
  t388 = extract<23:16>(v4681)
  t389 = extract<15:8>(v4681)
  t390 = extract<63:56>(v5286)
  t391 = extract<55:48>(v5286)
  t392 = extract<47:40>(v5286)
  t393 = extract<39:32>(v5286)
  t394 = extract<31:24>(v5286)
  t395 = extract<23:16>(v5286)
  t396 = extract<15:8>(v5286)
  t397 = extract<63:56>(v5587)
  t398 = extract<55:48>(v5587)
  t399 = extract<47:40>(v5587)
  t400 = extract<39:32>(v5587)
  t401 = extract<31:24>(v5587)
  t402 = extract<23:16>(v5587)
  t403 = extract<15:8>(v5587)
  t404 = extract<31:0>(v5607)
  t405 = (v5611 & 0x3ffffff)
  t406 = (v5622 & 0x2b36b6)
  t407 = (v5625 + v5625)
  t408 = extract<31:0>((0x22b36b6 + v5607))
  t409 = (v5642 & 0x3ffffff)
  t410 = -(v5633)
  t411 = (v5653 + extract<31:0>(v5607))
  t412 = (v5662 + 0x22b36b6)
  t413 = (v5671 & 0x3ffffff)
  t414 = extract<31:0>(v5690)
  t415 = (v5697 & 0x3ffffff)
  t416 = extract<63:56>(v5607)
  t417 = extract<55:48>(v5607)
  t418 = extract<47:40>(v5607)
  t419 = extract<39:32>(v5607)
  t420 = extract<31:24>(v5607)
  t421 = extract<23:16>(v5607)
  t422 = extract<15:8>(v5607)
  t423 = (extract<31:0>(v5723) & 0x37b0aaf)
  t424 = (v5680 - v5645)
  t425 = (v5645 - v5614)
  t426 = ((extract<31:0>(v5690) + 0x3bd8557) + zext<?>(v5757))
  t427 = (v5763 - v5730)
  t428 = (v5774 - extract<31:0>(v5753))
  t429 = (v5783 & 0x3ffffff)
  t430 = (extract<31:0>(v5825) & 0x4cf)
  t431 = (v5763 & 0x3ffffff)
  t432 = (v5730 + extract<31:0>(v5753))
  t433 = -(v5848)
  t434 = (v5857 & 0x3ffffff)
  t435 = (extract<31:0>(v5880) & extract<31:0>(v5753))
  t436 = (v5808 - v5840)
  t437 = (extract<31:0>(v5905) | v5882)
  t438 = (v5907 + v5832)
  t439 = (v5840 - v5700)
  t440 = (extract<31:0>(v5932) - v5915)
  t441 = (v5940 + 0x267)
  t442 = extract<63:56>(v6064)
  t443 = extract<55:48>(v6064)
  t444 = extract<47:40>(v6064)
  t445 = extract<39:32>(v6064)
  t446 = extract<31:24>(v6064)
  t447 = extract<23:16>(v6064)
  t448 = extract<15:8>(v6064)
  t449 = (((v6829 == 0) ? 0x1 : 0x0) & 0xc)
  t450 = zext<?>(v6847)
  t451 = extract<63:56>(v6864)
  t452 = extract<55:48>(v6864)
  t453 = extract<47:40>(v6864)
  t454 = extract<39:32>(v6864)
  t455 = extract<31:24>(v6864)
  t456 = extract<23:16>(v6864)
  t457 = extract<15:8>(v6864)
  t458 = (extract<31:0>(v7311) & 0x1f2cde)
  t459 = (v7295 - v7288)
  t460 = (extract<31:0>(v7341) | v7318)
  t461 = (v7288 - v7253)
  t462 = extract<63:56>(v7359)
  t463 = extract<55:48>(v7359)
  t464 = extract<47:40>(v7359)
  t465 = extract<39:32>(v7359)
  t466 = extract<31:24>(v7359)
  t467 = extract<23:16>(v7359)
  t468 = extract<15:8>(v7359)
  t469 = extract<63:56>(v7372)
  t470 = extract<55:48>(v7372)
  t471 = extract<47:40>(v7372)
  t472 = extract<39:32>(v7372)
  t473 = extract<31:24>(v7372)
  t474 = extract<23:16>(v7372)
  t475 = extract<15:8>(v7372)
  t476 = extract<63:56>(v6711)
  t477 = extract<55:48>(v6711)
  t478 = extract<47:40>(v6711)
  t479 = extract<39:32>(v6711)
  t480 = extract<31:24>(v6711)
  t481 = extract<23:16>(v6711)
  t482 = extract<15:8>(v6711)
  t483 = extract<63:56>(v7396)
  t484 = extract<55:48>(v7396)
  t485 = extract<47:40>(v7396)
  t486 = extract<39:32>(v7396)
  t487 = extract<31:24>(v7396)
  t488 = extract<23:16>(v7396)
  t489 = extract<15:8>(v7396)
  t490 = extract<63:56>(v7071)
  t491 = extract<55:48>(v7071)
  t492 = extract<47:40>(v7071)
  t493 = extract<39:32>(v7071)
  t494 = extract<31:24>(v7071)
  t495 = extract<23:16>(v7071)
  t496 = extract<15:8>(v7071)
  t497 = extract<63:56>(v7110)
  t498 = extract<55:48>(v7110)
  t499 = extract<47:40>(v7110)
  t500 = extract<39:32>(v7110)
  t501 = extract<31:24>(v7110)
  t502 = extract<23:16>(v7110)
  t503 = extract<15:8>(v7110)
  t504 = (extract<31:0>(v7304) + zext<?>(v7353))
  t505 = (v7466 - v7343)
  t506 = (v7475 + 0x2f966f)
  t507 = extract<63:56>(v7651)
  t508 = extract<55:48>(v7651)
  t509 = extract<47:40>(v7651)
  t510 = extract<39:32>(v7651)
  t511 = extract<31:24>(v7651)
  t512 = extract<23:16>(v7651)
  t513 = extract<15:8>(v7651)
  t514 = extract<63:56>(v7758)
  t515 = extract<55:48>(v7758)
  t516 = extract<47:40>(v7758)
  t517 = extract<39:32>(v7758)
  t518 = extract<31:24>(v7758)
  t519 = extract<23:16>(v7758)
  t520 = extract<15:8>(v7758)
  t521 = extract<63:56>(v7993)
  t522 = extract<55:48>(v7993)
  t523 = extract<47:40>(v7993)
  t524 = extract<39:32>(v7993)
  t525 = extract<31:24>(v7993)
  t526 = extract<23:16>(v7993)
  t527 = extract<15:8>(v7993)
  t528 = extract<63:56>(v8001)
  t529 = extract<55:48>(v8001)
  t530 = extract<47:40>(v8001)
  t531 = extract<39:32>(v8001)
  t532 = extract<31:24>(v8001)
  t533 = extract<23:16>(v8001)
  t534 = extract<15:8>(v8001)
  t535 = extract<63:56>(v8033)
  t536 = extract<55:48>(v8033)
  t537 = extract<47:40>(v8033)
  t538 = extract<39:32>(v8033)
  t539 = extract<31:24>(v8033)
  t540 = extract<23:16>(v8033)
  t541 = extract<15:8>(v8033)
  t542 = extract<63:56>(v8031)
  t543 = extract<55:48>(v8031)
  t544 = extract<47:40>(v8031)
  t545 = extract<39:32>(v8031)
  t546 = extract<31:24>(v8031)
  t547 = extract<23:16>(v8031)
  t548 = extract<15:8>(v8031)
  t549 = extract<63:56>(v7987)
  t550 = extract<55:48>(v7987)
  t551 = extract<47:40>(v7987)
  t552 = extract<39:32>(v7987)
  t553 = extract<31:24>(v7987)
  t554 = extract<23:16>(v7987)
  t555 = extract<15:8>(v7987)
  t556 = extract<7:0>(v8227)
  t557 = (0x2 * extract<7:0>(v8227))
  t558 = (0x3 * extract<7:0>(v8227))
  t559 = (0x4 * extract<7:0>(v8227))
  t560 = (0x5 * extract<7:0>(v8227))
  t561 = (0x6 * extract<7:0>(v8227))
  t562 = (0x7 * extract<7:0>(v8227))
  t563 = (0x8 * extract<7:0>(v8227))
  t564 = (0x9 * extract<7:0>(v8227))
  t565 = (0xa * extract<7:0>(v8227))
  t566 = (0xb * extract<7:0>(v8227))
  t567 = (0xc * extract<7:0>(v8227))
  t568 = (0xd * extract<7:0>(v8227))
  t569 = (0xe * extract<7:0>(v8227))
  t570 = (0xf * extract<7:0>(v8227))
  t571 = (0x10 * extract<7:0>(v8227))
  t572 = (0x11 * extract<7:0>(v8227))
  t573 = (0x12 * extract<7:0>(v8227))
  t574 = (0x13 * extract<7:0>(v8227))
  t575 = (0x14 * extract<7:0>(v8227))
  t576 = (0x15 * extract<7:0>(v8227))
  t577 = (0x16 * extract<7:0>(v8227))
  t578 = (0x17 * extract<7:0>(v8227))
  t579 = (0x18 * extract<7:0>(v8227))
  t580 = (0x19 * extract<7:0>(v8227))
  t581 = (0x1a * extract<7:0>(v8227))
  t582 = (0x1b * extract<7:0>(v8227))
  t583 = (0x1c * extract<7:0>(v8227))
  t584 = (0x1d * extract<7:0>(v8227))
  t585 = (0x1e * extract<7:0>(v8227))
  t586 = (0x1f * extract<7:0>(v8227))
  t587 = (0x20 * extract<7:0>(v8227))
  t588 = (0x21 * extract<7:0>(v8227))
  t589 = (0x22 * extract<7:0>(v8227))
  t590 = (0x23 * extract<7:0>(v8227))
  t591 = (0x24 * extract<7:0>(v8227))
  t592 = (0x25 * extract<7:0>(v8227))
  t593 = (0x26 * extract<7:0>(v8227))
  t594 = (0x27 * extract<7:0>(v8227))
  t595 = (0x28 * extract<7:0>(v8227))
  t596 = (0x29 * extract<7:0>(v8227))
  t597 = (0x2a * extract<7:0>(v8227))
  t598 = (0x2b * extract<7:0>(v8227))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14253f701: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405efdbb: mov rbp, rsp
    rbp = v2783;

    // 0x1405efdc5: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x1405efe1f: mov r10, rdx
    r10 = v2898;

    // 0x1405efe22: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1405efe40: mov r8, rdx
    r8 = v2932;

    // 0x1405efe59: mov rdi, rdx
    rdi = v2964;

    // 0x1405efe87: imul rax, rdi
    rax = v3008;

    // 0x1405efebe: imul rsi, r8
    rsi = v3047;

    // 0x1405eff09: imul rdx, r8
    rdx = v3157;

    // 0x1405eff2d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405eff53: mov r8, r10
    r8 = v2900;

    // 0x1405eff5a: add rcx, rsi
    rcx = v3235;

    // 0x1405eff64: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x1405eff76: mov r10, r9
    r10 = v3279;

    // 0x1405eff79: xor r10, rsi
    r10 = t1;

    // 0x1405eff7c: imul r10, rsi
    r10 = t2;

    // 0x1405eff80: mov rdx, r10
    rdx = v3292;

    // 0x1405eff83: shr rdx, 0x3c
    rdx = t3;

    // 0x1405eff8e: mov r11, r10
    r11 = v3292;

    // 0x1405eff93: shr r11, cl
    r11 = v3322;

    // 0x1405eff96: mov ecx, edx
    rcx = t4;

    // 0x1405eff98: shr r11, cl
    r11 = t5;

    // 0x1405eff9b: xor r11, r10
    r11 = t6;

    // 0x1405effa8: mov r15, r9
    r15 = v3279;

    // 0x1405effab: xor r15, rbx
    r15 = t7;

    // 0x1405effae: imul r15, rbx
    r15 = t8;

    // 0x1405effb2: mov rdx, r15
    rdx = v3361;

    // 0x1405effb5: shr rdx, 0x3c
    rdx = t9;

    // 0x1405effb9: mov r10, r15
    r10 = v3361;

    // 0x1405effbe: shr r10, cl
    r10 = v3374;

    // 0x1405effc1: mov ecx, edx
    rcx = t10;

    // 0x1405effc3: shr r10, cl
    r10 = t11;

    // 0x1405effc6: imul r11, rsi
    r11 = t12;

    // 0x1405effca: xor r10, r15
    r10 = t13;

    // 0x1405effcd: imul r10, rbx
    r10 = t14;

    // 0x1405effd1: xor r11, r10
    r11 = t15;

    // 0x1405effde: mov r14, r12
    r14 = v2673;

    // 0x1405effe5: mov r12, r9
    r12 = v3279;

    // 0x1405effe8: xor r12, r15
    r12 = t16;

    // 0x1405effeb: imul r12, r15
    r12 = t17;

    // 0x1405effef: mov rdx, r12
    rdx = v3441;

    // 0x1405efff2: shr rdx, 0x3c
    rdx = t18;

    // 0x1405efff6: mov rbx, r12
    rbx = v3441;

    // 0x1405efffb: shr rbx, cl
    rbx = v3454;

    // 0x1405efffe: mov ecx, edx
    rcx = t19;

    // 0x1405f0000: shr rbx, cl
    rbx = t20;

    // 0x1405f000d: add rsi, r11
    rsi = t21;

    // 0x1405f0010: xor rbx, r12
    rbx = t22;

    // 0x1405f0013: imul rbx, r15
    rbx = t23;

    // 0x1405f0017: xor rbx, r10
    rbx = t24;

    // 0x1405f0024: mov r15, r9
    r15 = v3279;

    // 0x1405f0027: xor r15, r11
    r15 = t25;

    // 0x1405f002a: imul r15, r11
    r15 = t26;

    // 0x1405f002e: mov rdx, r15
    rdx = v3514;

    // 0x1405f0031: shr rdx, 0x3c
    rdx = t27;

    // 0x1405f0035: mov r12, r15
    r12 = v3514;

    // 0x1405f003a: shr r12, cl
    r12 = v3527;

    // 0x1405f003d: mov ecx, edx
    rcx = t28;

    // 0x1405f003f: shr r12, cl
    r12 = t29;

    // 0x1405f004c: xor rcx, rbx
    rcx = t30;

    // 0x1405f004f: xor r12, r15
    r12 = t31;

    // 0x1405f0052: imul r12, r11
    r12 = t32;

    // 0x1405f0056: xor r12, r10
    r12 = t33;

    // 0x1405f0063: xor rdx, r12
    rdx = t34;

    // 0x1405f0073: or rdx, rcx
    rdx = t35;

    // 0x1405f0076: sete bl
    rbx = t36;

    // 0x1405f0083: xor r9, r11
    r9 = t37;

    // 0x1405f0086: imul r9, r11
    r9 = t38;

    // 0x1405f008a: mov rdx, r9
    rdx = v3624;

    // 0x1405f008d: shr rdx, 0x3c
    rdx = t39;

    // 0x1405f0091: mov r15, r9
    r15 = v3624;

    // 0x1405f0096: shr r15, cl
    r15 = v3637;

    // 0x1405f0099: mov ecx, edx
    rcx = t40;

    // 0x1405f009b: shr r15, cl
    r15 = t41;

    // 0x1405f009e: xor r15, r9
    r15 = t42;

    // 0x1405f00a1: imul r15, r11
    r15 = t43;

    // 0x1405f00a5: xor r15, r10
    r15 = t44;

    // 0x1405f00b8: sete r9b
    r9 = t45;

    // 0x1405f00bc: and r9d, ebx
    r9 = t46;

    // 0x1405f00bf: imul r9, rsi
    r9 = t47;

    // 0x1405f00d1: mov r11, r10
    r11 = v3707;

    // 0x1405f00db: mov rdx, r11
    rdx = v3720;

    // 0x1405f00e9: mov rsi, r11
    rsi = v3720;

    // 0x1405f0103: mov r12, r10
    r12 = v3707;

    // 0x1405f010d: mov rdx, r12
    rdx = v3788;

    // 0x1405f0114: mov r11, r12
    r11 = v3788;

    // 0x1405f0139: mov r15, r10
    r15 = v3707;

    // 0x1405f0143: mov rdx, r15
    rdx = v3854;

    // 0x1405f014a: mov r12, r15
    r12 = v3854;

    // 0x1405f017b: mov r14, r13
    r14 = v2805;

    // 0x1405f018a: mov r8, qword ptr [rbp - 0x20]
    r8 = v2964;

    // 0x1405f019f: sub rbx, r9
    rbx = t48;

    // 0x1405f01a2: add rbx, 0x5b3df
    rbx = t49;

    // 0x1405f01a9: imul rbx, rsi
    rbx = v3970;

    // 0x1405f01be: mov r12, r10
    r12 = v3707;

    // 0x1405f01c8: mov rdx, r12
    rdx = v4002;

    // 0x1405f01cf: mov r13, r12
    r13 = v4002;

    // 0x1405f01fb: mov rdi, rdx
    rdi = v4077;

    // 0x1405f0213: mov rdx, r10
    rdx = v4092;

    // 0x1405f021a: mov r15, r10
    r15 = v4092;

    // 0x1405f023e: add rbx, r9
    rbx = t50;

    // 0x1405f0241: mov rax, r15
    rax = v4154;

    // 0x1405f0244: sub rax, rbx
    rax = t51;

    // 0x1405f0251: add r8, rax
    r8 = t52;

    // 0x1405f0254: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1405f0258: mov r9, qword ptr [rax + 0x50]
    r9 = v2054;

    // 0x1405f0266: mov r11, r9
    r11 = v4202;

    // 0x1405f0269: xor r11, r10
    r11 = t53;

    // 0x1405f026c: imul r11, r10
    r11 = t54;

    // 0x1405f0270: mov rdx, r11
    rdx = v4215;

    // 0x1405f0273: shr rdx, 0x3c
    rdx = t55;

    // 0x1405f027e: mov rsi, r11
    rsi = v4215;

    // 0x1405f0283: shr rsi, cl
    rsi = t56;

    // 0x1405f0286: mov ecx, edx
    rcx = t57;

    // 0x1405f0288: shr rsi, cl
    rsi = t58;

    // 0x1405f028f: add r8, rbx
    r8 = v4172;

    // 0x1405f0292: xor rsi, r11
    rsi = t59;

    // 0x1405f0295: imul rsi, r10
    rsi = t60;

    // 0x1405f02a3: mov rbx, r9
    rbx = v4202;

    // 0x1405f02a6: xor rbx, r11
    rbx = t61;

    // 0x1405f02a9: imul rbx, r11
    rbx = t62;

    // 0x1405f02ad: mov rdx, rbx
    rdx = v4300;

    // 0x1405f02b0: shr rdx, 0x3c
    rdx = t63;

    // 0x1405f02b4: mov r10, rbx
    r10 = v4300;

    // 0x1405f02b9: shr r10, cl
    r10 = t64;

    // 0x1405f02bc: mov ecx, edx
    rcx = t65;

    // 0x1405f02be: shr r10, cl
    r10 = t66;

    // 0x1405f02c1: xor r10, rbx
    r10 = t67;

    // 0x1405f02c4: imul r10, r11
    r10 = t68;

    // 0x1405f02c8: xor rsi, r10
    rsi = t69;

    // 0x1405f02d5: xor rcx, rsi
    rcx = t70;

    // 0x1405f02d8: mov rdi, rcx
    rdi = v4354;

    // 0x1405f02ec: mov r11, r9
    r11 = v4202;

    // 0x1405f02ef: xor r11, rsi
    r11 = t71;

    // 0x1405f02f2: imul r11, rsi
    r11 = t72;

    // 0x1405f02f6: mov rdx, r11
    rdx = v4385;

    // 0x1405f02f9: shr rdx, 0x3c
    rdx = t73;

    // 0x1405f02fd: mov rbx, r11
    rbx = v4385;

    // 0x1405f0302: shr rbx, cl
    rbx = t74;

    // 0x1405f0305: mov ecx, edx
    rcx = t75;

    // 0x1405f0307: shr rbx, cl
    rbx = t76;

    // 0x1405f030a: xor rbx, r11
    rbx = t77;

    // 0x1405f030d: imul rbx, rsi
    rbx = t78;

    // 0x1405f0311: xor rbx, r10
    rbx = t79;

    // 0x1405f031e: xor rdx, rbx
    rdx = t80;

    // 0x1405f032b: mov r13, r14
    r13 = v3923;

    // 0x1405f032e: mov r14, qword ptr [rbp - 0x18]
    r14 = v2932;

    // 0x1405f033f: sub rbx, r8
    rbx = t81;

    // 0x1405f0349: imul rbx, rcx
    rbx = v4472;

    // 0x1405f034d: mov rcx, rdi
    rcx = v4361;

    // 0x1405f0350: or rcx, rdx
    rcx = t82;

    // 0x1405f0353: sete sil
    rsi = t83;

    // 0x1405f0361: mov r15, r9
    r15 = v4202;

    // 0x1405f0364: xor r15, r11
    r15 = t84;

    // 0x1405f0367: imul r15, r11
    r15 = t85;

    // 0x1405f036b: mov rdx, r15
    rdx = v4519;

    // 0x1405f036e: shr rdx, 0x3c
    rdx = t86;

    // 0x1405f0372: mov r12, r15
    r12 = v4519;

    // 0x1405f0377: shr r12, cl
    r12 = t87;

    // 0x1405f037a: mov ecx, edx
    rcx = t88;

    // 0x1405f037c: shr r12, cl
    r12 = t89;

    // 0x1405f037f: and sil, r14b
    rsi = t90;

    // 0x1405f0382: xor r12, r15
    r12 = t91;

    // 0x1405f0385: imul r12, r11
    r12 = t92;

    // 0x1405f0389: xor r12, r10
    r12 = t93;

    // 0x1405f0396: xor rcx, r12
    rcx = t94;

    // 0x1405f03a5: sete dl
    rdx = t95;

    // 0x1405f03a8: movzx ecx, sil
    rcx = t96;

    // 0x1405f03ac: and edx, ecx
    rdx = t97;

    // 0x1405f03ae: mov r14, rdx
    r14 = v4607;

    // 0x1405f03bf: xor r9, rsi
    r9 = t98;

    // 0x1405f03c2: imul r9, rsi
    r9 = t99;

    // 0x1405f03c6: mov rdx, r9
    rdx = v4636;

    // 0x1405f03c9: shr rdx, 0x3c
    rdx = t100;

    // 0x1405f03cd: mov rdi, r9
    rdi = v4636;

    // 0x1405f03d2: shr rdi, cl
    rdi = t101;

    // 0x1405f03d5: mov ecx, edx
    rcx = t102;

    // 0x1405f03d7: shr rdi, cl
    rdi = t103;

    // 0x1405f03da: xor rdi, r9
    rdi = t104;

    // 0x1405f03dd: imul rdi, rsi
    rdi = t105;

    // 0x1405f03e1: xor rdi, r10
    rdi = t106;

    // 0x1405f03eb: mov rax, rdi
    rax = v4681;

    // 0x1405f03ee: sub rax, r8
    rax = t107;

    // 0x1405f03f1: sub rax, rbx
    rax = t108;

    // 0x1405f03fe: add rdi, rax
    rdi = t109;

    // 0x1405f0401: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1405f0405: mov r10, qword ptr [rax + 0xf0]
    r10 = v2406;

    // 0x1405f0416: mov r11, r10
    r11 = v4729;

    // 0x1405f0419: xor r11, rsi
    r11 = v4731;

    // 0x1405f0420: mov rdx, r11
    rdx = v4742;

    // 0x1405f0432: mov r9, r11
    r9 = v4742;

    // 0x1405f0450: mov r11, r10
    r11 = v4729;

    // 0x1405f0453: xor r11, rsi
    r11 = v4814;

    // 0x1405f045a: mov rdx, r11
    rdx = v4825;

    // 0x1405f0461: mov r12, r11
    r12 = v4825;

    // 0x1405f048f: mov r11, r10
    r11 = v4729;

    // 0x1405f0492: xor r11, rsi
    r11 = v4885;

    // 0x1405f0499: mov rdx, r11
    rdx = v4896;

    // 0x1405f04a0: mov r12, r11
    r12 = v4896;

    // 0x1405f04c4: imul rdi, r14
    rdi = t110;

    // 0x1405f04cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2900;

    // 0x1405f04d2: lea r11, [rbx + rdi]
    r11 = t111;

    // 0x1405f04d6: add r11, r8
    r11 = t112;

    // 0x1405f04e3: sub rsi, r11
    rsi = t113;

    // 0x1405f0505: mov r12, r10
    r12 = v4729;

    // 0x1405f0508: xor r12, r14
    r12 = v5024;

    // 0x1405f050f: mov rdx, r12
    rdx = v5035;

    // 0x1405f0516: mov r13, r12
    r13 = v5035;

    // 0x1405f0548: mov r13, rdx
    r13 = v5102;

    // 0x1405f0555: mov r15, r10
    r15 = v4729;

    // 0x1405f0558: xor r15, r14
    r15 = v5111;

    // 0x1405f055f: mov rdx, r15
    rdx = v5122;

    // 0x1405f0566: mov r12, r15
    r12 = v5122;

    // 0x1405f0584: mov rax, r12
    rax = v5166;

    // 0x1405f0587: sub rax, r8
    rax = t114;

    // 0x1405f058a: sub rax, rbx
    rax = t115;

    // 0x1405f058d: sub rax, rdi
    rax = t116;

    // 0x1405f0590: sub rax, rsi
    rax = v5202;

    // 0x1405f059d: add rcx, rax
    rcx = t117;

    // 0x1405f05a0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2673;

    // 0x1405f05a4: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x1405f05ae: add r11, rax
    r11 = t118;

    // 0x1405f05b1: add r11, rsi
    r11 = v5243;

    // 0x1405f05be: add rax, r11
    rax = t119;

    // 0x1405f05c5: mov r14, r13
    r14 = v5109;

    // 0x1405f05cc: add rax, rcx
    rax = v5261;

    // 0x1405f05d6: mov rsi, r10
    rsi = v4729;

    // 0x1405f05e7: mov rax, rsi
    rax = v5307;

    // 0x1405f05ed: mov rcx, rax
    rcx = v5318;

    // 0x1405f061d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4125;

    // 0x1405f0621: or rdi, qword ptr [rbp - 0x70]
    rdi = v3942;

    // 0x1405f0625: mov r9, rdi
    r9 = v5380;

    // 0x1405f062c: add rax, rcx
    rax = v5323;

    // 0x1405f063b: mov rsi, rax
    rsi = v5400;

    // 0x1405f0641: add rsi, rsi
    rsi = v5420;

    // 0x1405f0644: lea rcx, [rax + rdi]
    rcx = v5416;

    // 0x1405f0648: mov r8, rcx
    r8 = v5435;

    // 0x1405f064b: sub rcx, rsi
    rcx = v5435;

    // 0x1405f0651: mov rsi, rax
    rsi = v5400;

    // 0x1405f068f: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x1405f0693: sub rcx, rax
    rcx = t120;

    // 0x1405f0696: add rcx, rsi
    rcx = t121;

    // 0x1405f0699: imul rcx, r9
    rcx = v5573;

    // 0x1405f069d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4607;

    // 0x1405f06a1: or rsi, qword ptr [rbp - 0x60]
    rsi = t122;

    // 0x1405f06a5: mov r11, rsi
    r11 = v5587;

    // 0x1405f06ac: mov rbx, qword ptr [rbx + 0x88]
    rbx = v2058;

    // 0x1405f06b9: mov r8d, ebx
    r8 = t123;

    // 0x1405f06bc: and r8d, r13d
    r8 = t124;

    // 0x1405f06bf: mov edx, ebx
    rdx = t125;

    // 0x1405f06c1: and edx, 0x2b36b6
    rdx = t126;

    // 0x1405f06c7: add edx, edx
    rdx = t127;

    // 0x1405f06c9: lea r15d, [rbx + 0x22b36b6]
    r15 = t128;

    // 0x1405f06d0: and r15d, r13d
    r15 = t129;

    // 0x1405f06d3: neg edx
    rdx = t130;

    // 0x1405f06d5: add edx, ebx
    rdx = t131;

    // 0x1405f06d7: add edx, 0x22b36b6
    rdx = t132;

    // 0x1405f06dd: and edx, r13d
    rdx = t133;

    // 0x1405f06e0: mov rsi, rbx
    rsi = v5607;

    // 0x1405f06e3: shr rsi, 0x1a
    rsi = t134;

    // 0x1405f06e7: mov edi, esi
    rdi = t135;

    // 0x1405f06e9: and edi, r13d
    rdi = t136;

    // 0x1405f06ec: mov r9, rbx
    r9 = v5607;

    // 0x1405f06ef: mov r12, rbx
    r12 = v5607;

    // 0x1405f06f9: shr r9, 0x19
    r9 = t137;

    // 0x1405f06fd: and r9d, 0x37b0aaf
    r9 = t138;

    // 0x1405f0709: seta bl
    rbx = t139;

    // 0x1405f070f: adc esi, 0x3bd8557
    rsi = t140;

    // 0x1405f0715: mov r8d, esi
    r8 = t140;

    // 0x1405f0718: sub r8d, r9d
    r8 = t141;

    // 0x1405f071b: sub r8d, ebx
    r8 = t142;

    // 0x1405f071e: mov r15d, r8d
    r15 = t142;

    // 0x1405f0721: shl r8, 0x1a
    r8 = t143;

    // 0x1405f0725: or rdx, r8
    rdx = t144;

    // 0x1405f0728: and r15d, r13d
    r15 = t145;

    // 0x1405f072b: mov r8, r12
    r8 = v5710;

    // 0x1405f072e: shr r8, 0x34
    r8 = t146;

    // 0x1405f0732: shr r12, 0x33
    r12 = t147;

    // 0x1405f0736: and r12d, 0x4cf
    r12 = t148;

    // 0x1405f073d: and esi, r13d
    rsi = t149;

    // 0x1405f0740: add r9d, ebx
    r9 = t150;

    // 0x1405f0743: neg r9d
    r9 = t151;

    // 0x1405f0750: sete r13b
    r13 = t152;

    // 0x1405f0754: and r13d, ebx
    r13 = t153;

    // 0x1405f075c: seta bl
    rbx = t154;

    // 0x1405f075f: or ebx, r13d
    rbx = t155;

    // 0x1405f0762: add ebx, r12d
    rbx = t156;

    // 0x1405f0767: adc r8w, 0
    r8 = t157;

    // 0x1405f076c: sub r8d, ebx
    r8 = t158;

    // 0x1405f076f: add r8d, 0x267
    r8 = t159;

    // 0x1405f0776: shl r8, 0x34
    r8 = t160;

    // 0x1405f0784: and rdx, rsi
    rdx = t161;

    // 0x1405f0787: sub rdx, rax
    rdx = t162;

    // 0x1405f078a: add rdx, r8
    rdx = t163;

    // 0x1405f0797: imul rsi, rax
    rsi = t164;

    // 0x1405f079b: add rax, rcx
    rax = t165;

    // 0x1405f079e: sub rdx, rcx
    rdx = t166;

    // 0x1405f07a1: sub rsi, rcx
    rsi = t167;

    // 0x1405f07a4: imul rdx, r11
    rdx = t168;

    // 0x1405f07a8: add rax, rdx
    rax = t169;

    // 0x1405f07ab: sub rsi, rdx
    rsi = t170;

    // 0x1405f07ae: mov rcx, r14
    rcx = v5273;

    // 0x1405f07b1: or rcx, qword ptr [rbp - 0x58]
    rcx = v4991;

    // 0x1405f07bd: add rsi, rax
    rsi = v6024;

    // 0x1405f07c7: mov rsi, r10
    rsi = v4729;

    // 0x1405f07d8: mov rax, rsi
    rax = v6085;

    // 0x1405f07de: mov rcx, rax
    rcx = v6096;

    // 0x1405f0810: mov rdi, rax
    rdi = v6154;

    // 0x1405f0813: mov r8, rdx
    r8 = v6155;

    // 0x1405f0823: mov r13, qword ptr [rbp - 0x48]
    r13 = v4459;

    // 0x1405f0849: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1405f084d: mov r10, qword ptr [rax + 0x30]
    r10 = v2050;

    // 0x1405f0851: sub r11, r10
    r11 = t171;

    // 0x1405f0854: imul r11, qword ptr [rbp - 0x10]
    r11 = v6226;

    // 0x1405f0859: add r10, r11
    r10 = t172;

    // 0x1405f085c: add rdi, rcx
    rdi = v6101;

    // 0x1405f0889: mov rcx, rdi
    rcx = v6246;

    // 0x1405f089c: mov rsi, rdi
    rsi = v6246;

    // 0x1405f08d2: mov rax, rdi
    rax = v6246;

    // 0x1405f0929: sub r12, r10
    r12 = t173;

    // 0x1405f092c: add r12, rax
    r12 = t174;

    // 0x1405f092f: imul r12, qword ptr [rbp - 0x50]
    r12 = t175;

    // 0x1405f0941: sub rax, r10
    rax = t176;

    // 0x1405f0944: sub rax, r12
    rax = t177;

    // 0x1405f0951: add rcx, rax
    rcx = t178;

    // 0x1405f0954: add r10, r12
    r10 = t179;

    // 0x1405f0957: add r12, r11
    r12 = t180;

    // 0x1405f095a: mov r11, qword ptr [rbp - 0x58]
    r11 = v4991;

    // 0x1405f0962: add r10, rcx
    r10 = v6659;

    // 0x1405f0965: add r12, rcx
    r12 = v6667;

    // 0x1405f0968: neg r12
    r12 = t181;

    // 0x1405f096b: mov r15, qword ptr [rbp - 0x68]
    r15 = v5109;

    // 0x1405f0973: add r12, r10
    r12 = v6681;

    // 0x1405f09ae: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4580;

    // 0x1405f09b5: or r10, qword ptr [rbp - 0xb8]
    r10 = t182;

    // 0x1405f09bf: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x1405f09c3: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x1405f09ca: sub r8, rcx
    r8 = t183;

    // 0x1405f09e1: or r10, qword ptr [rbp - 0xc0]
    r10 = t184;

    // 0x1405f09e8: setne bl
    rbx = t185;

    // 0x1405f09eb: or bl, r9b
    rbx = t185;

    // 0x1405f09ee: and bl, dl
    rbx = t186;

    // 0x1405f09f0: movzx edx, bl
    rdx = t187;

    // 0x1405f09f3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6042;

    // 0x1405f09f7: or rdx, rsi
    rdx = v6849;

    // 0x1405f09fa: imul rdx, r8
    rdx = t188;

    // 0x1405f09fe: add rdx, rcx
    rdx = t189;

    // 0x1405f0a12: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4729;

    // 0x1405f0a26: or rax, r15
    rax = v6705;

    // 0x1405f0a29: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2824;

    // 0x1405f0a2d: or rdx, qword ptr [rbp - 0x60]
    rdx = v4480;

    // 0x1405f0a31: or rdx, r11
    rdx = v6921;

    // 0x1405f0a34: or rdx, qword ptr [rbp - 0x20]
    rdx = v6928;

    // 0x1405f0a38: or rdx, rax
    rdx = v6935;

    // 0x1405f0a3b: mov r8, rax
    r8 = v6912;

    // 0x1405f0a3e: mov rax, qword ptr [rbp - 0xf8]
    rax = v2854;

    // 0x1405f0a45: or r8, rax
    r8 = v6951;

    // 0x1405f0a48: imul r8, rbx
    r8 = v6904;

    // 0x1405f0a60: mov r13, r14
    r13 = v6781;

    // 0x1405f0a63: mov r10, qword ptr [r14 + 0x100]
    r10 = v2055;

    // 0x1405f0a6a: mov rcx, qword ptr [r14 + 0x198]
    rcx = v2729;

    // 0x1405f0a71: sub r10, rcx
    r10 = t190;

    // 0x1405f0a74: mov r8, qword ptr [rbp - 0x10]
    r8 = v5380;

    // 0x1405f0a78: imul r8, r10
    r8 = v6999;

    // 0x1405f0a7c: mov r9, rdi
    r9 = v6757;

    // 0x1405f0a82: add rcx, r8
    rcx = t191;

    // 0x1405f0a85: sub r9, r8
    r9 = t192;

    // 0x1405f0a88: sub r10, r8
    r10 = t193;

    // 0x1405f0a8b: imul r9, qword ptr [rbp - 0x50]
    r9 = t194;

    // 0x1405f0a90: add rcx, r9
    rcx = t195;

    // 0x1405f0a93: sub r10, r9
    r10 = t196;

    // 0x1405f0a9a: add r10, rcx
    r10 = v7051;

    // 0x1405f0a9d: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x1405f0aa4: sub rcx, qword ptr [rbp - 0x88]
    rcx = t197;

    // 0x1405f0ab5: add r8, rcx
    r8 = t198;

    // 0x1405f0ab8: or rdx, qword ptr [rbp - 0x18]
    rdx = t199;

    // 0x1405f0abc: imul rdx, r8
    rdx = t200;

    // 0x1405f0ac0: add rdx, qword ptr [rbp - 0x90]
    rdx = t201;

    // 0x1405f0b0c: or rsi, r15
    rsi = v7176;

    // 0x1405f0b13: imul rsi, rbx
    rsi = v7151;

    // 0x1405f0b1a: adc r9, r11
    r9 = v7139;

    // 0x1405f0b37: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x1405f0b3e: mov rax, qword ptr [rbp - 0x100]
    rax = v3084;

    // 0x1405f0b45: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3260;

    // 0x1405f0b4c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3584;

    // 0x1405f0b61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5607;

    // 0x1405f0b68: mov r9, rcx
    r9 = v7255;

    // 0x1405f0b6b: and r9, rbx
    r9 = t202;

    // 0x1405f0b6e: add r9, r9
    r9 = t203;

    // 0x1405f0b71: lea r11, [rcx + rbx]
    r11 = t204;

    // 0x1405f0b75: mov r15, r11
    r15 = v7274;

    // 0x1405f0b78: sub r11, r9
    r11 = t205;

    // 0x1405f0b85: and r15, rax
    r15 = t206;

    // 0x1405f0b88: and r11, rax
    r11 = t207;

    // 0x1405f0b8b: mov r9, rcx
    r9 = v7255;

    // 0x1405f0b8e: shr r9, 0x2a
    r9 = t208;

    // 0x1405f0b92: shr rcx, 0x29
    rcx = t209;

    // 0x1405f0b96: and ecx, 0x1f2cde
    rcx = t210;

    // 0x1405f0ba1: seta al
    rax = t211;

    // 0x1405f0ba4: or eax, ecx
    rax = t212;

    // 0x1405f0ba9: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5286;

    // 0x1405f0bb4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6064;

    // 0x1405f0bc3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6864;

    // 0x1405f0bce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6974;

    // 0x1405f0bf5: adc r9d, 0
    r9 = t213;

    // 0x1405f0bf9: sub r9d, eax
    r9 = t214;

    // 0x1405f0bfc: add r9d, 0x2f966f
    r9 = t215;

    // 0x1405f0c03: shl r9, 0x2a
    r9 = t216;

    // 0x1405f0c07: sub r11, rsi
    r11 = t217;

    // 0x1405f0c0a: add r11, r9
    r11 = t218;

    // 0x1405f0c0d: imul r11, qword ptr [rbp - 0x10]
    r11 = v7508;

    // 0x1405f0c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4459;

    // 0x1405f0c23: add rsi, r11
    rsi = t219;

    // 0x1405f0c2f: sub rdi, rsi
    rdi = t220;

    // 0x1405f0c32: imul rdi, qword ptr [rbp - 0x50]
    rdi = t221;

    // 0x1405f0c37: sub rax, rsi
    rax = t222;

    // 0x1405f0c3a: sub rax, rdi
    rax = t223;

    // 0x1405f0c47: add rcx, rax
    rcx = t224;

    // 0x1405f0c4a: add rsi, rdi
    rsi = t225;

    // 0x1405f0c4d: add rdi, r11
    rdi = t226;

    // 0x1405f0c50: mov r9, qword ptr [rbp - 0x58]
    r9 = v4991;

    // 0x1405f0c58: add rsi, rcx
    rsi = v7599;

    // 0x1405f0c5b: add rdi, rcx
    rdi = v7607;

    // 0x1405f0c5e: neg rdi
    rdi = t227;

    // 0x1405f0c61: mov r10, qword ptr [rbp - 0x68]
    r10 = v5109;

    // 0x1405f0c69: add rdi, rsi
    rdi = v7621;

    // 0x1405f0c73: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4154;

    // 0x1405f0c7a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4681;

    // 0x1405f0c81: sub rcx, rdx
    rcx = t228;

    // 0x1405f0c8e: add rax, rcx
    rax = t229;

    // 0x1405f0c91: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4607;

    // 0x1405f0c95: imul rax, rdi
    rax = t230;

    // 0x1405f0c99: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5166;

    // 0x1405f0ca3: sub rcx, rax
    rcx = t231;

    // 0x1405f0ca6: mov rsi, rcx
    rsi = v7708;

    // 0x1405f0cb3: add rcx, rsi
    rcx = t232;

    // 0x1405f0cbd: add rdx, rax
    rdx = t233;

    // 0x1405f0cca: add rax, rdx
    rax = t234;

    // 0x1405f0cd1: add rax, rcx
    rax = v7746;

    // 0x1405f0ce5: mov r8, qword ptr [rbp - 0x70]
    r8 = v3942;

    // 0x1405f0ce9: imul rax, r8
    rax = v7777;

    // 0x1405f0cf7: imul r8, rcx
    r8 = v7785;

    // 0x1405f0d0e: sub r8, rdx
    r8 = v7787;

    // 0x1405f0d1e: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7809;

    // 0x1405f0d29: imul rcx, rdi
    rcx = t235;

    // 0x1405f0d2d: sub r8, rcx
    r8 = t236;

    // 0x1405f0d3a: add rdi, r8
    rdi = t237;

    // 0x1405f0d41: sub r8, rdi
    r8 = v7841;

    // 0x1405f0d44: mov r9, r8
    r9 = v7863;

    // 0x1405f0d51: add r8, r9
    r8 = t238;

    // 0x1405f0d5f: add rax, rdx
    rax = v7887;

    // 0x1405f0d65: add rax, rcx
    rax = t239;

    // 0x1405f0d68: add rax, rdi
    rax = v7911;

    // 0x1405f0d6b: add rax, r8
    rax = v7919;

    // 0x1405f0d78: add rcx, rax
    rcx = t240;

    // 0x1405f0d7b: add rcx, r15
    rcx = t241;

    // 0x1405f0d7e: mov r12, r13
    r12 = v6993;

    // 0x1405f0d88: pop rbp
    rbp = v2057;

    // 0x14040d4e3: mov rsp, r12
    rsp = v7953;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7372;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6711;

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
    r9 = v7396;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7409;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7071;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7110;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7651;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v8037;

    // 0x140023598: mov rax, rcx
    rax = v7981;

    // 0x1400235a5: mov r10, rcx
    r10 = v7981;

    // 0x1400235a8: imul r10, rdx
    r10 = t242;

    // 0x1400235ac: mov rbx, r10
    rbx = v8123;

    // 0x1400235af: shr rbx, 0x20
    rbx = t243;

    // 0x1400235b3: mov rcx, r10
    rcx = v8123;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t244;

    // 0x1400235ba: shr rbx, cl
    rbx = t245;

    // 0x1400235c7: xor rbx, r10
    rbx = t246;

    // 0x1400235ca: imul rbx, rdx
    rbx = t247;

    // 0x1400235ce: xor rbx, rax
    rbx = t248;

    // 0x1400235d1: shl rsi, 0x24
    rsi = t249;

    // 0x1400235d5: or rsi, r9
    rsi = t250;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t251;

    // 0x1400235fc: xor rdi, rax
    rdi = t252;

    // 0x1400235ff: xor rdi, rdx
    rdi = t253;

    // 0x140023602: imul rbx, rcx
    rbx = t254;

    // 0x14002360d: sub rax, rbx
    rax = t255;

    // 0x140023610: mov rcx, rdi
    rcx = v8214;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t256;
    *(uint8_t*)0x7fff001fee4e = t257;
    *(uint8_t*)0x7fff001fee4d = t258;
    *(uint8_t*)0x7fff001fee4c = t259;
    *(uint8_t*)0x7fff001fee4b = t260;
    *(uint8_t*)0x7fff001fee4a = t261;
    *(uint8_t*)0x7fff001fee49 = t262;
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
    *(uint8_t*)0x7fff001fee77 = t263;
    *(uint8_t*)0x7fff001fee76 = t264;
    *(uint8_t*)0x7fff001fee75 = t265;
    *(uint8_t*)0x7fff001fee74 = t266;
    *(uint8_t*)0x7fff001fee73 = t267;
    *(uint8_t*)0x7fff001fee72 = t268;
    *(uint8_t*)0x7fff001fee71 = t269;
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
    *(uint8_t*)0x7fff001fee97 = t270;
    *(uint8_t*)0x7fff001fee96 = t271;
    *(uint8_t*)0x7fff001fee95 = t272;
    *(uint8_t*)0x7fff001fee94 = t273;
    *(uint8_t*)0x7fff001fee93 = t274;
    *(uint8_t*)0x7fff001fee92 = t275;
    *(uint8_t*)0x7fff001fee91 = t276;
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
    *(uint8_t*)0x7fff001feecf = t277;
    *(uint8_t*)0x7fff001feece = t278;
    *(uint8_t*)0x7fff001feecd = t279;
    *(uint8_t*)0x7fff001feecc = t280;
    *(uint8_t*)0x7fff001feecb = t281;
    *(uint8_t*)0x7fff001feeca = t282;
    *(uint8_t*)0x7fff001feec9 = t283;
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
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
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
    *(uint8_t*)0x7fff001fef2f = t291;
    *(uint8_t*)0x7fff001fef2e = t292;
    *(uint8_t*)0x7fff001fef2d = t293;
    *(uint8_t*)0x7fff001fef2c = t294;
    *(uint8_t*)0x7fff001fef2b = t295;
    *(uint8_t*)0x7fff001fef2a = t296;
    *(uint8_t*)0x7fff001fef29 = t297;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t298;
    *(uint8_t*)0x7fff001fef3e = t299;
    *(uint8_t*)0x7fff001fef3d = t300;
    *(uint8_t*)0x7fff001fef3c = t301;
    *(uint8_t*)0x7fff001fef3b = t302;
    *(uint8_t*)0x7fff001fef3a = t303;
    *(uint8_t*)0x7fff001fef39 = t304;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t305;
    *(uint8_t*)0x7fff001fef46 = t306;
    *(uint8_t*)0x7fff001fef45 = t307;
    *(uint8_t*)0x7fff001fef44 = t308;
    *(uint8_t*)0x7fff001fef43 = t309;
    *(uint8_t*)0x7fff001fef42 = t310;
    *(uint8_t*)0x7fff001fef41 = t311;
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
    *(uint8_t*)0x7fff001fef67 = t312;
    *(uint8_t*)0x7fff001fef66 = t313;
    *(uint8_t*)0x7fff001fef65 = t314;
    *(uint8_t*)0x7fff001fef64 = t315;
    *(uint8_t*)0x7fff001fef63 = t316;
    *(uint8_t*)0x7fff001fef62 = t317;
    *(uint8_t*)0x7fff001fef61 = t318;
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
    *(uint8_t*)0x7fff001fef97 = t319;
    *(uint8_t*)0x7fff001fef96 = t320;
    *(uint8_t*)0x7fff001fef95 = t321;
    *(uint8_t*)0x7fff001fef94 = t322;
    *(uint8_t*)0x7fff001fef93 = t323;
    *(uint8_t*)0x7fff001fef92 = t324;
    *(uint8_t*)0x7fff001fef91 = t325;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t326;
    *(uint8_t*)0x7fff001fef9e = t327;
    *(uint8_t*)0x7fff001fef9d = t328;
    *(uint8_t*)0x7fff001fef9c = t329;
    *(uint8_t*)0x7fff001fef9b = t330;
    *(uint8_t*)0x7fff001fef9a = t331;
    *(uint8_t*)0x7fff001fef99 = t332;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t333;
    *(uint8_t*)0x7fff001fefb6 = t334;
    *(uint8_t*)0x7fff001fefb5 = t335;
    *(uint8_t*)0x7fff001fefb4 = t336;
    *(uint8_t*)0x7fff001fefb3 = t337;
    *(uint8_t*)0x7fff001fefb2 = t338;
    *(uint8_t*)0x7fff001fefb1 = t339;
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

    // 0x1403ca333: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14253f712: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14253f720: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14253f735: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1405efdba: push rbp
    *(uint8_t*)0x7fff001fee37 = t312;
    *(uint8_t*)0x7fff001fee36 = t313;
    *(uint8_t*)0x7fff001fee35 = t314;
    *(uint8_t*)0x7fff001fee34 = t315;
    *(uint8_t*)0x7fff001fee33 = t316;
    *(uint8_t*)0x7fff001fee32 = t317;
    *(uint8_t*)0x7fff001fee31 = t318;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405efdd9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x85a181e6a3929d99;

    // 0x1405efddf: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2824;

    // 0x1405efdef: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef3393cca5f40e87;

    // 0x1405efdf5: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2854;

    // 0x1405efe06: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f04d331d3810789;

    // 0x1405efe09: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1405efe19: cmp r13, rax
    *(bytes<0>*)<sym> = 0xef3393cca5f40e88;

    // 0x1405efe2a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2902;

    // 0x1405efe3a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1f04d331d381078a;

    // 0x1405efe43: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x1405efe53: cmp r13, rax
    *(bytes<0>*)<sym> = 0x85a181e6a3929d9a;

    // 0x1405efe5c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2964;

    // 0x1405efec5: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3084;

    // 0x1405eff35: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3204;

    // 0x1405eff56: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x1405eff5d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x2;
    *(uint8_t*)0x7fff001fed41 = 0x35;
    *(uint64_t*)0x7fff001fed40 = v3260;

    // 0x1405eff96: mov ecx, edx
    *(bytes<0>*)<sym> = t340;

    // 0x1405effc1: mov ecx, edx
    *(bytes<0>*)<sym> = t341;

    // 0x1405effe1: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1405efffe: mov ecx, edx
    *(bytes<0>*)<sym> = t342;

    // 0x1405f003d: mov ecx, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1405f006a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3584;

    // 0x1405f0099: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x1405f00b5: cmp r15, rax
    *(bytes<0>*)<sym> = t345;

    // 0x1405f00bc: and r9d, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x1405f0191: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3942;

    // 0x1405f01f5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x51369ac0383ed330;

    // 0x1405f0229: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4125;

    // 0x1405f0237: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x3f;
    *(uint8_t*)0x7fff001fed56 = 0x7;
    *(uint8_t*)0x7fff001fed55 = 0x3a;
    *(uint8_t*)0x7fff001fed54 = 0x22;
    *(uint8_t*)0x7fff001fed53 = 0xab;
    *(uint8_t*)0x7fff001fed52 = 0x18;
    *(uint8_t*)0x7fff001fed51 = 0x4c;
    *(uint64_t*)0x7fff001fed50 = v4154;

    // 0x1405f0286: mov ecx, edx
    *(bytes<0>*)<sym> = t347;

    // 0x1405f02bc: mov ecx, edx
    *(bytes<0>*)<sym> = t348;

    // 0x1405f02db: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t349;
    *(uint8_t*)0x7fff001fed7e = t350;
    *(uint8_t*)0x7fff001fed7d = t351;
    *(uint8_t*)0x7fff001fed7c = t352;
    *(uint8_t*)0x7fff001fed7b = t353;
    *(uint8_t*)0x7fff001fed7a = t354;
    *(uint8_t*)0x7fff001fed79 = t355;
    *(uint64_t*)0x7fff001fed78 = v4354;

    // 0x1405f0305: mov ecx, edx
    *(bytes<0>*)<sym> = t356;

    // 0x1405f0321: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t357;
    *(uint8_t*)0x7fff001fed76 = t358;
    *(uint8_t*)0x7fff001fed75 = t359;
    *(uint8_t*)0x7fff001fed74 = t360;
    *(uint8_t*)0x7fff001fed73 = t361;
    *(uint8_t*)0x7fff001fed72 = t362;
    *(uint8_t*)0x7fff001fed71 = t363;
    *(uint64_t*)0x7fff001fed70 = v4439;

    // 0x1405f0345: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4480;

    // 0x1405f037a: mov ecx, edx
    *(bytes<0>*)<sym> = t364;

    // 0x1405f0399: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t365;
    *(uint8_t*)0x7fff001fed86 = t366;
    *(uint8_t*)0x7fff001fed85 = t367;
    *(uint8_t*)0x7fff001fed84 = t368;
    *(uint8_t*)0x7fff001fed83 = t369;
    *(uint8_t*)0x7fff001fed82 = t370;
    *(uint8_t*)0x7fff001fed81 = t371;
    *(uint64_t*)0x7fff001fed80 = v4580;

    // 0x1405f03a8: movzx ecx, sil
    *(bytes<0>*)<sym> = t372;
    *(bytes<0>*)<sym> = t373;

    // 0x1405f03ac: and edx, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x1405f03b1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t375;
    *(uint8_t*)0x7fff001fee1e = t376;
    *(uint8_t*)0x7fff001fee1d = t377;
    *(uint8_t*)0x7fff001fee1c = t378;
    *(uint8_t*)0x7fff001fee1b = t379;
    *(uint8_t*)0x7fff001fee1a = t380;
    *(uint8_t*)0x7fff001fee19 = t381;
    *(uint64_t*)0x7fff001fee18 = v4607;

    // 0x1405f03d5: mov ecx, edx
    *(bytes<0>*)<sym> = t382;

    // 0x1405f03e4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t383;
    *(uint8_t*)0x7fff001fed5e = t384;
    *(uint8_t*)0x7fff001fed5d = t385;
    *(uint8_t*)0x7fff001fed5c = t386;
    *(uint8_t*)0x7fff001fed5b = t387;
    *(uint8_t*)0x7fff001fed5a = t388;
    *(uint8_t*)0x7fff001fed59 = t389;
    *(uint64_t*)0x7fff001fed58 = v4681;

    // 0x1405f042a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xe6;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0x91;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x1e;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0xd6;
    *(uint64_t*)0x7fff001fede8 = v4459;

    // 0x1405f04e9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4991;

    // 0x1405f0537: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xeaf6ad4b9dd997f0;

    // 0x1405f057d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x55;
    *(uint8_t*)0x7fff001fed66 = 0x9a;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x2b;
    *(uint8_t*)0x7fff001fed63 = 0x48;
    *(uint8_t*)0x7fff001fed62 = 0x39;
    *(uint8_t*)0x7fff001fed61 = 0xad;
    *(uint64_t*)0x7fff001fed60 = v5166;

    // 0x1405f05a7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xd1;
    *(uint8_t*)0x7fff001fed6e = 0x9d;
    *(uint8_t*)0x7fff001fed6d = 0xdd;
    *(uint8_t*)0x7fff001fed6c = 0x3d;
    *(uint8_t*)0x7fff001fed6b = 0xae;
    *(uint8_t*)0x7fff001fed6a = 0xd1;
    *(uint8_t*)0x7fff001fed69 = 0x51;
    *(uint64_t*)0x7fff001fed68 = v5230;

    // 0x1405f05c8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5109;

    // 0x1405f05cf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t390;
    *(uint8_t*)0x7fff001fed8e = t391;
    *(uint8_t*)0x7fff001fed8d = t392;
    *(uint8_t*)0x7fff001fed8c = t393;
    *(uint8_t*)0x7fff001fed8b = t394;
    *(uint8_t*)0x7fff001fed8a = t395;
    *(uint8_t*)0x7fff001fed89 = t396;
    *(uint64_t*)0x7fff001fed88 = v5286;

    // 0x1405f0628: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5380;

    // 0x1405f0675: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f067d: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f06a8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t397;
    *(uint8_t*)0x7fff001fede6 = t398;
    *(uint8_t*)0x7fff001fede5 = t399;
    *(uint8_t*)0x7fff001fede4 = t400;
    *(uint8_t*)0x7fff001fede3 = t401;
    *(uint8_t*)0x7fff001fede2 = t402;
    *(uint8_t*)0x7fff001fede1 = t403;
    *(uint64_t*)0x7fff001fede0 = v5587;

    // 0x1405f06b9: mov r8d, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x1405f06bc: and r8d, r13d
    *(bytes<0>*)<sym> = t405;

    // 0x1405f06bf: mov edx, ebx
    *(bytes<0>*)<sym> = t404;

    // 0x1405f06c1: and edx, 0x2b36b6
    *(bytes<0>*)<sym> = t406;

    // 0x1405f06c7: add edx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1405f06c9: lea r15d, [rbx + 0x22b36b6]
    *(bytes<0>*)<sym> = t408;

    // 0x1405f06d0: and r15d, r13d
    *(bytes<0>*)<sym> = t409;

    // 0x1405f06d3: neg edx
    *(bytes<0>*)<sym> = t410;

    // 0x1405f06d5: add edx, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x1405f06d7: add edx, 0x22b36b6
    *(bytes<0>*)<sym> = t412;

    // 0x1405f06dd: and edx, r13d
    *(bytes<0>*)<sym> = t413;

    // 0x1405f06e7: mov edi, esi
    *(bytes<0>*)<sym> = t414;

    // 0x1405f06e9: and edi, r13d
    *(bytes<0>*)<sym> = t415;

    // 0x1405f06f2: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t416;
    *(uint8_t*)0x7fff001fed96 = t417;
    *(uint8_t*)0x7fff001fed95 = t418;
    *(uint8_t*)0x7fff001fed94 = t419;
    *(uint8_t*)0x7fff001fed93 = t420;
    *(uint8_t*)0x7fff001fed92 = t421;
    *(uint8_t*)0x7fff001fed91 = t422;
    *(uint64_t*)0x7fff001fed90 = v5607;

    // 0x1405f06fd: and r9d, 0x37b0aaf
    *(bytes<0>*)<sym> = t423;

    // 0x1405f0706: cmp edx, r15d
    *(bytes<0>*)<sym> = t424;

    // 0x1405f070c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x1405f070f: adc esi, 0x3bd8557
    *(bytes<0>*)<sym> = t426;

    // 0x1405f0718: sub r8d, r9d
    *(bytes<0>*)<sym> = t427;

    // 0x1405f071b: sub r8d, ebx
    *(bytes<0>*)<sym> = t428;

    // 0x1405f0728: and r15d, r13d
    *(bytes<0>*)<sym> = t429;

    // 0x1405f0736: and r12d, 0x4cf
    *(bytes<0>*)<sym> = t430;

    // 0x1405f073d: and esi, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x1405f0740: add r9d, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x1405f0743: neg r9d
    *(bytes<0>*)<sym> = t433;

    // 0x1405f0749: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t434;

    // 0x1405f0754: and r13d, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1405f0759: cmp r15d, esi
    *(bytes<0>*)<sym> = t436;

    // 0x1405f075f: or ebx, r13d
    *(bytes<0>*)<sym> = t437;

    // 0x1405f0762: add ebx, r12d
    *(bytes<0>*)<sym> = t438;

    // 0x1405f0765: cmp esi, edi
    *(bytes<0>*)<sym> = t439;

    // 0x1405f076c: sub r8d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x1405f076f: add r8d, 0x267
    *(bytes<0>*)<sym> = t441;

    // 0x1405f07b5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6042;

    // 0x1405f07c0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t442;
    *(uint8_t*)0x7fff001fed9e = t443;
    *(uint8_t*)0x7fff001fed9d = t444;
    *(uint8_t*)0x7fff001fed9c = t445;
    *(uint8_t*)0x7fff001fed9b = t446;
    *(uint8_t*)0x7fff001fed9a = t447;
    *(uint8_t*)0x7fff001fed99 = t448;
    *(uint64_t*)0x7fff001fed98 = v6064;

    // 0x1405f07f3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4729;

    // 0x1405f082e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0x3;
    *(uint8_t*)0x7fff001fedad = 0x70;
    *(uint8_t*)0x7fff001fedac = 0xf2;
    *(uint8_t*)0x7fff001fedab = 0x3b;
    *(uint8_t*)0x7fff001fedaa = 0x49;
    *(uint8_t*)0x7fff001feda9 = 0x6e;
    *(uint64_t*)0x7fff001feda8 = v6182;

    // 0x1405f0842: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x80;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0xcf;
    *(uint8_t*)0x7fff001feda4 = 0xdc;
    *(uint8_t*)0x7fff001feda3 = 0xaa;
    *(uint8_t*)0x7fff001feda2 = 0xdc;
    *(uint8_t*)0x7fff001feda1 = 0x9b;
    *(uint64_t*)0x7fff001feda0 = v6203;

    // 0x1405f08ac: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f08b2: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x125d31a;

    // 0x1405f08ee: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f08fa: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f090a: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x3e0b97c;

    // 0x1405f09d1: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6793;

    // 0x1405f09f0: movzx edx, bl
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x1405f0a01: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t451;
    *(uint8_t*)0x7fff001fee06 = t452;
    *(uint8_t*)0x7fff001fee05 = t453;
    *(uint8_t*)0x7fff001fee04 = t454;
    *(uint8_t*)0x7fff001fee03 = t455;
    *(uint8_t*)0x7fff001fee02 = t456;
    *(uint8_t*)0x7fff001fee01 = t457;
    *(uint64_t*)0x7fff001fee00 = v6864;

    // 0x1405f0a5c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6974;

    // 0x1405f0b53: mov qword ptr [r11 + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v7238;

    // 0x1405f0b96: and ecx, 0x1f2cde
    *(bytes<0>*)<sym> = t458;

    // 0x1405f0b9e: cmp r11, r15
    *(bytes<0>*)<sym> = t459;

    // 0x1405f0ba4: or eax, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x1405f0ba6: cmp r15, rbx
    *(bytes<0>*)<sym> = t461;

    // 0x1405f0bb0: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t462;
    *(uint8_t*)0x7fff001fee46 = t463;
    *(uint8_t*)0x7fff001fee45 = t464;
    *(uint8_t*)0x7fff001fee44 = t465;
    *(uint8_t*)0x7fff001fee43 = t466;
    *(uint8_t*)0x7fff001fee42 = t467;
    *(uint8_t*)0x7fff001fee41 = t468;
    *(uint64_t*)0x7fff001fee40 = v7359;

    // 0x1405f0bbb: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t469;
    *(uint8_t*)0x7fff001fee4e = t470;
    *(uint8_t*)0x7fff001fee4d = t471;
    *(uint8_t*)0x7fff001fee4c = t472;
    *(uint8_t*)0x7fff001fee4b = t473;
    *(uint8_t*)0x7fff001fee4a = t474;
    *(uint8_t*)0x7fff001fee49 = t475;
    *(uint64_t*)0x7fff001fee48 = v7372;

    // 0x1405f0bbf: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t476;
    *(uint8_t*)0x7fff001fee76 = t477;
    *(uint8_t*)0x7fff001fee75 = t478;
    *(uint8_t*)0x7fff001fee74 = t479;
    *(uint8_t*)0x7fff001fee73 = t480;
    *(uint8_t*)0x7fff001fee72 = t481;
    *(uint8_t*)0x7fff001fee71 = t482;
    *(uint64_t*)0x7fff001fee70 = v6711;

    // 0x1405f0bc7: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t483;
    *(uint8_t*)0x7fff001fef2e = t484;
    *(uint8_t*)0x7fff001fef2d = t485;
    *(uint8_t*)0x7fff001fef2c = t486;
    *(uint8_t*)0x7fff001fef2b = t487;
    *(uint8_t*)0x7fff001fef2a = t488;
    *(uint8_t*)0x7fff001fef29 = t489;
    *(uint64_t*)0x7fff001fef28 = v7396;

    // 0x1405f0bd2: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7409;

    // 0x1405f0bd9: mov qword ptr [r13 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
    *(uint64_t*)0x7fff001fef40 = v7071;

    // 0x1405f0be0: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t497;
    *(uint8_t*)0x7fff001fef96 = t498;
    *(uint8_t*)0x7fff001fef95 = t499;
    *(uint8_t*)0x7fff001fef94 = t500;
    *(uint8_t*)0x7fff001fef93 = t501;
    *(uint8_t*)0x7fff001fef92 = t502;
    *(uint8_t*)0x7fff001fef91 = t503;
    *(uint64_t*)0x7fff001fef90 = v7110;

    // 0x1405f0be7: mov qword ptr [r13 + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7216;

    // 0x1405f0bee: mov qword ptr [r13 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v7226;

    // 0x1405f0bf5: adc r9d, 0
    *(bytes<0>*)<sym> = t504;

    // 0x1405f0bf9: sub r9d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1405f0bfc: add r9d, 0x2f966f
    *(bytes<0>*)<sym> = t506;

    // 0x1405f0c6c: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v7651;

    // 0x1405f0cd4: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v7758;

    // 0x14040d4e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x14040d4eb;

    // 0x14040d4f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xd4;
    *(uint64_t*)0x7fff001feff8 = 0x14040d4f7;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t521;
    *(uint8_t*)0x7fff001feff6 = t522;
    *(uint8_t*)0x7fff001feff5 = t523;
    *(uint8_t*)0x7fff001feff4 = t524;
    *(uint8_t*)0x7fff001feff3 = t525;
    *(uint8_t*)0x7fff001feff2 = t526;
    *(uint8_t*)0x7fff001feff1 = t527;
    *(uint64_t*)0x7fff001feff0 = v7993;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v8001;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t535;
    *(uint8_t*)0x7fff001fefe6 = t536;
    *(uint8_t*)0x7fff001fefe5 = t537;
    *(uint8_t*)0x7fff001fefe4 = t538;
    *(uint8_t*)0x7fff001fefe3 = t539;
    *(uint8_t*)0x7fff001fefe2 = t540;
    *(uint8_t*)0x7fff001fefe1 = t541;
    *(uint64_t*)0x7fff001fefe0 = v8033;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t542;
    *(uint8_t*)0x7fff001fefde = t543;
    *(uint8_t*)0x7fff001fefdd = t544;
    *(uint8_t*)0x7fff001fefdc = t545;
    *(uint8_t*)0x7fff001fefdb = t546;
    *(uint8_t*)0x7fff001fefda = t547;
    *(uint8_t*)0x7fff001fefd9 = t548;
    *(uint64_t*)0x7fff001fefd8 = v8031;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff077 = t549;
    *(uint8_t*)0x7fff001ff076 = t550;
    *(uint8_t*)0x7fff001ff075 = t551;
    *(uint8_t*)0x7fff001ff074 = t552;
    *(uint8_t*)0x7fff001ff073 = t553;
    *(uint8_t*)0x7fff001ff072 = t554;
    *(uint8_t*)0x7fff001ff071 = t555;
    *(uint64_t*)0x7fff001ff070 = v7987;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0xe444203c66426f2f: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t556;
    *(uint8_t*)0xe444203c66426f2f = t556;

    // 0xe444203c66426f31: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t557;
    *(uint8_t*)0xe444203c66426f2f = t557;

    // 0xe444203c66426f33: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t558;
    *(uint8_t*)0xe444203c66426f2f = t558;

    // 0xe444203c66426f35: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t559;
    *(uint8_t*)0xe444203c66426f2f = t559;

    // 0xe444203c66426f37: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t560;
    *(uint8_t*)0xe444203c66426f2f = t560;

    // 0xe444203c66426f39: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t561;
    *(uint8_t*)0xe444203c66426f2f = t561;

    // 0xe444203c66426f3b: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t562;
    *(uint8_t*)0xe444203c66426f2f = t562;

    // 0xe444203c66426f3d: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t563;
    *(uint8_t*)0xe444203c66426f2f = t563;

    // 0xe444203c66426f3f: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t564;
    *(uint8_t*)0xe444203c66426f2f = t564;

    // 0xe444203c66426f41: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t565;
    *(uint8_t*)0xe444203c66426f2f = t565;

    // 0xe444203c66426f43: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t566;
    *(uint8_t*)0xe444203c66426f2f = t566;

    // 0xe444203c66426f45: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t567;
    *(uint8_t*)0xe444203c66426f2f = t567;

    // 0xe444203c66426f47: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t568;
    *(uint8_t*)0xe444203c66426f2f = t568;

    // 0xe444203c66426f49: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t569;
    *(uint8_t*)0xe444203c66426f2f = t569;

    // 0xe444203c66426f4b: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t570;
    *(uint8_t*)0xe444203c66426f2f = t570;

    // 0xe444203c66426f4d: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t571;
    *(uint8_t*)0xe444203c66426f2f = t571;

    // 0xe444203c66426f4f: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t572;
    *(uint8_t*)0xe444203c66426f2f = t572;

    // 0xe444203c66426f51: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t573;
    *(uint8_t*)0xe444203c66426f2f = t573;

    // 0xe444203c66426f53: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t574;
    *(uint8_t*)0xe444203c66426f2f = t574;

    // 0xe444203c66426f55: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t575;
    *(uint8_t*)0xe444203c66426f2f = t575;

    // 0xe444203c66426f57: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t576;
    *(uint8_t*)0xe444203c66426f2f = t576;

    // 0xe444203c66426f59: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t577;
    *(uint8_t*)0xe444203c66426f2f = t577;

    // 0xe444203c66426f5b: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t578;
    *(uint8_t*)0xe444203c66426f2f = t578;

    // 0xe444203c66426f5d: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t579;
    *(uint8_t*)0xe444203c66426f2f = t579;

    // 0xe444203c66426f5f: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t580;
    *(uint8_t*)0xe444203c66426f2f = t580;

    // 0xe444203c66426f61: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t581;
    *(uint8_t*)0xe444203c66426f2f = t581;

    // 0xe444203c66426f63: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t582;
    *(uint8_t*)0xe444203c66426f2f = t582;

    // 0xe444203c66426f65: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t583;
    *(uint8_t*)0xe444203c66426f2f = t583;

    // 0xe444203c66426f67: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t584;
    *(uint8_t*)0xe444203c66426f2f = t584;

    // 0xe444203c66426f69: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t585;
    *(uint8_t*)0xe444203c66426f2f = t585;

    // 0xe444203c66426f6b: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t586;
    *(uint8_t*)0xe444203c66426f2f = t586;

    // 0xe444203c66426f6d: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t587;
    *(uint8_t*)0xe444203c66426f2f = t587;

    // 0xe444203c66426f6f: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t588;
    *(uint8_t*)0xe444203c66426f2f = t588;

    // 0xe444203c66426f71: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t589;
    *(uint8_t*)0xe444203c66426f2f = t589;

    // 0xe444203c66426f73: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t590;
    *(uint8_t*)0xe444203c66426f2f = t590;

    // 0xe444203c66426f75: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t591;
    *(uint8_t*)0xe444203c66426f2f = t591;

    // 0xe444203c66426f77: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t592;
    *(uint8_t*)0xe444203c66426f2f = t592;

    // 0xe444203c66426f79: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t593;
    *(uint8_t*)0xe444203c66426f2f = t593;

    // 0xe444203c66426f7b: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t594;
    *(uint8_t*)0xe444203c66426f2f = t594;

    // 0xe444203c66426f7d: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t595;
    *(uint8_t*)0xe444203c66426f2f = t595;

    // 0xe444203c66426f7f: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t596;
    *(uint8_t*)0xe444203c66426f2f = t596;

    // 0xe444203c66426f81: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t597;
    *(uint8_t*)0xe444203c66426f2f = t597;

    // 0xe444203c66426f83: add byte ptr [rax], al
    *(uint8_t*)0xe444203c66426f2f = t598;
    *(uint8_t*)0xe444203c66426f2f = t598;
```
