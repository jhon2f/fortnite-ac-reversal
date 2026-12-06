# Devirtualized pseudocode — chain driver_1403ff291

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff291` |
| seed | `0x8d2189b5ac107697` |
| insns_emulated | `3304` |
| expected_insns | `767` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1356` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 736 |
| raw mem_writes | 5917 |
| stmts after lifting | 1787 |
| constant-only writes before fold | 925 |
| constant-only writes after fold  | 925 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 441 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0x3433c47e009e76aa
   rcx = 0x0
   rdx = 0x3433c47e009e76aa
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1358
```

## CSE common sub-expressions

```
    t1 = (v3148 ^ v3146)
    t2 = (v3152 * v3146)
    t3 = (v3163 >> 0x3c)
    t4 = (v3172 >> 0x20)
    t5 = (v3174 >> (zext<64>(extract<7:0>(v3165)) & 0x3f))
    t6 = (v3181 ^ v3159)
    t7 = (v3197 ^ v3195)
    t8 = (v3199 * v3195)
    t9 = (v3210 >> 0x3c)
   t10 = (v3219 >> 0x20)
   t11 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t12 = (v3188 * v3146)
   t13 = (v3228 ^ v3206)
   t14 = (v3239 * v3195)
   t15 = (v3235 ^ v3246)
   t16 = (v3259 ^ v3257)
   t17 = (v3263 * v3257)
   t18 = (v3274 >> 0x3c)
   t19 = (v3283 >> 0x20)
   t20 = (v3285 >> (zext<64>(extract<7:0>(v3276)) & 0x3f))
   t21 = (v3299 + v3250)
   t22 = (v3292 ^ v3270)
   t23 = (v3309 * v3257)
   t24 = (v3316 ^ v3246)
   t25 = (v3327 ^ v3320)
   t26 = (v3338 ^ v3336)
   t27 = (v3351 * v3336)
   t28 = (v3362 >> 0x3c)
   t29 = (v3371 >> 0x20)
   t30 = (v3373 >> (zext<64>(extract<7:0>(v3364)) & 0x3f))
   t31 = (v3380 ^ v3358)
   t32 = (v3387 * v3336)
   t33 = (v3394 ^ v3246)
   t34 = (v3405 ^ v3398)
   t35 = (v3407 | v3329)
   t36 = concat(0x0, ((v3493 == 1) ? 0x1 : 0x0))
   t37 = (v3499 ^ v3497)
   t38 = (v3501 * v3497)
   t39 = (v3512 >> 0x3c)
   t40 = (v3521 >> 0x20)
   t41 = (v3523 >> (zext<64>(extract<7:0>(v3514)) & 0x3f))
   t42 = (v3530 ^ v3508)
   t43 = (v3537 * v3497)
   t44 = (v3544 ^ v3246)
   t45 = concat(0x0, ((v3570 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3614)
   t47 = (v3615 * v3301)
   t48 = (v3793 - v3622)
   t49 = (v3795 + 0x91cd7)
   t50 = (v4010 + v3622)
   t51 = (v3622 + v3811)
   t52 = (v4050 - v4042)
   t53 = (v4064 ^ v4062)
   t54 = (v4066 * v4062)
   t55 = (v4077 >> 0x3c)
   t56 = (v4086 >> 0x20)
   t57 = (v4088 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
   t58 = (v4102 + v4052)
   t59 = (v4095 ^ v4073)
   t60 = (v4112 * v4062)
   t61 = (v4125 ^ v4123)
   t62 = (v4127 * v4123)
   t63 = (v4138 >> 0x3c)
   t64 = (v4147 >> 0x20)
   t65 = (v4149 >> (zext<64>(extract<7:0>(v4140)) & 0x3f))
   t66 = (v4156 ^ v4134)
   t67 = (v4163 * v4123)
   t68 = (v4170 ^ v4119)
   t69 = (v4181 ^ v4174)
   t70 = (v4205 ^ v4203)
   t71 = (v4207 * v4203)
   t72 = (v4218 >> 0x3c)
   t73 = (v4227 >> 0x20)
   t74 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t75 = (v4236 ^ v4214)
   t76 = (v4243 * v4203)
   t77 = (v4250 ^ v4119)
   t78 = (v4263 ^ v4261)
   t79 = (v4265 * v4261)
   t80 = (v4276 >> 0x3c)
   t81 = (v4285 >> 0x20)
   t82 = (v4287 >> (zext<64>(extract<7:0>(v4278)) & 0x3f))
   t83 = (v4301 ^ v4254)
   t84 = (v4294 ^ v4272)
   t85 = (v4323 * v4261)
   t86 = (v4330 ^ v4119)
   t87 = (v4341 ^ v4334)
   t88 = (v4421 - v4413)
   t89 = (v4448 | v4190)
   t90 = (v4450 | v4350)
   t91 = concat(0x0, ((v4469 == 1) ? 0x1 : 0x0))
   t92 = (v4060 ^ v4473)
   t93 = (v4475 * v4473)
   t94 = (v4486 >> 0x3c)
   t95 = (v4495 >> 0x20)
   t96 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t97 = zext<?>(v4511)
   t98 = (v4504 ^ v4482)
   t99 = (v4530 * v4473)
  t100 = (v4537 ^ v4119)
  t101 = (v4541 - v4413)
  t102 = (v4548 - v4444)
  t103 = (v4568 ^ v4564)
  t104 = (v4570 * v4564)
  t105 = (v4581 >> 0x3c)
  t106 = (v4590 >> 0x20)
  t107 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
  t108 = (v4606 + v4556)
  t109 = (v4608 * v4512)
  t110 = (v4444 + v4616)
  t111 = (v4620 + v4413)
  t112 = (v4641 - v4633)
  t113 = (v4599 ^ v4577)
  t114 = (v4651 * v4564)
  t115 = (v4664 ^ v4662)
  t116 = (v4666 * v4662)
  t117 = (v4677 >> 0x3c)
  t118 = (v4686 >> 0x20)
  t119 = (v4688 >> (zext<64>(extract<7:0>(v4679)) & 0x3f))
  t120 = (v4695 ^ v4673)
  t121 = (v4702 * v4662)
  t122 = (v4658 ^ v4709)
  t123 = (v4733 ^ v4720)
  t124 = (v4735 * v4720)
  t125 = (v4746 >> 0x3c)
  t126 = (v4755 >> 0x20)
  t127 = (v4757 >> (zext<64>(extract<7:0>(v4748)) & 0x3f))
  t128 = (v4771 ^ v4713)
  t129 = (v4764 ^ v4742)
  t130 = (v4780 * v4720)
  t131 = (v4787 ^ v4709)
  t132 = (v4798 ^ v4791)
  t133 = (v4800 | v4773)
  t134 = concat(extract<63:8>(v4837), ((v4842 == 1) ? 0x1 : 0x0))
  t135 = (v4848 ^ v4846)
  t136 = (v4850 * v4846)
  t137 = (v4861 >> 0x3c)
  t138 = (v4870 >> 0x20)
  t139 = (v4872 >> (zext<64>(extract<7:0>(v4863)) & 0x3f))
  t140 = concat(extract<63:8>(v4837), (((v4842 == 1) ? 0x1 : 0x0) & 0x1))
  t141 = (v4879 ^ v4857)
  t142 = (v4893 * v4846)
  t143 = (v4900 ^ v4709)
  t144 = concat(0x0, ((v4926 == 1) ? 0x1 : 0x0))
  t145 = (v4566 ^ v4930)
  t146 = (v4932 * v4930)
  t147 = (v4943 >> 0x3c)
  t148 = (v4952 >> 0x20)
  t149 = (v4954 >> (zext<64>(extract<7:0>(v4945)) & 0x3f))
  t150 = zext<?>(v4969)
  t151 = zext<?>(v4972)
  t152 = (v4961 ^ v4939)
  t153 = (v4980 * v4930)
  t154 = (v4987 ^ v4709)
  t155 = (v4991 - v4413)
  t156 = (v4998 - v4444)
  t157 = (v5006 - v4616)
  t158 = (v5014 - v4833)
  t159 = (v5030 + v5022)
  t160 = (v3811 + v4023)
  t161 = (v5048 + v4620)
  t162 = (v5056 + v4833)
  t163 = (v5072 + v5064)
  t164 = (v5032 * v4973)
  t165 = (v5074 + v5093)
  t166 = (v5120 - v5118)
  t167 = (v4973 | v4820)
  t168 = (v5122 * v5130)
  t169 = (v5137 + v5118)
  t170 = (v5171 - v5173)
  t171 = (v5175 + v5162)
  t172 = (v5191 + v5183)
  t173 = (v5193 * v5130)
  t174 = (v5201 + v5173)
  t175 = (v5471 * v5205)
  t176 = (v5504 | v4303)
  t177 = (v5515 - v5517)
  t178 = (v5506 | v4183)
  t179 = concat(extract<63:8>(v5205), ((v5552 == 0) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v5205), (((v5552 == 0) ? 0x1 : 0x0) & 0xf8))
  t181 = zext<?>(v5571)
  t182 = (v5572 | v5479)
  t183 = (v5574 * v5519)
  t184 = (v5581 + v5517)
  t185 = (v5595 & 0xffffffffffffff00)
  t186 = (v5604 | v5597)
  t187 = (v5613 * v5606)
  t188 = (v5619 * v5606)
  t189 = (v5621 + v5593)
  t190 = (v5633 | v4431)
  t191 = (v5667 | v5635)
  t192 = (v5674 | v4973)
  t193 = (v5681 * v5625)
  t194 = (v5688 + v5615)
  t195 = (v5462 - v5778)
  t196 = (v6224 * v5205)
  t197 = (v6232 + v5778)
  t198 = (v6365 + v4023)
  t199 = (v6432 * v5635)
  t200 = (v6428 - v6440)
  t201 = (v6452 + v6444)
  t202 = (v6444 - v6462)
  t203 = (v6474 + v6466)
  t204 = (v6476 * v4973)
  t205 = (v6496 + v6440)
  t206 = (v6504 + v6462)
  t207 = (v6512 + v6484)
  t208 = (v6528 + v6520)
  t209 = (v6530 + v6139)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = extract<63:56>(v3261)
  t295 = extract<55:48>(v3261)
  t296 = extract<47:40>(v3261)
  t297 = extract<39:32>(v3261)
  t298 = extract<31:24>(v3261)
  t299 = extract<23:16>(v3261)
  t300 = extract<15:8>(v3261)
  t301 = extract<63:56>(v3416)
  t302 = extract<55:48>(v3416)
  t303 = extract<47:40>(v3416)
  t304 = extract<39:32>(v3416)
  t305 = extract<31:24>(v3416)
  t306 = extract<23:16>(v3416)
  t307 = extract<15:8>(v3416)
  t308 = extract<63:56>(v3441)
  t309 = extract<55:48>(v3441)
  t310 = extract<47:40>(v3441)
  t311 = extract<39:32>(v3441)
  t312 = extract<31:24>(v3441)
  t313 = extract<23:16>(v3441)
  t314 = extract<15:8>(v3441)
  t315 = (v3548 - v3555)
  t316 = (extract<31:0>(v3572) & extract<31:0>(v3495))
  t317 = extract<63:56>(v4023)
  t318 = extract<55:48>(v4023)
  t319 = extract<47:40>(v4023)
  t320 = extract<39:32>(v4023)
  t321 = extract<31:24>(v4023)
  t322 = extract<23:16>(v4023)
  t323 = extract<15:8>(v4023)
  t324 = extract<63:56>(v4183)
  t325 = extract<55:48>(v4183)
  t326 = extract<47:40>(v4183)
  t327 = extract<39:32>(v4183)
  t328 = extract<31:24>(v4183)
  t329 = extract<23:16>(v4183)
  t330 = extract<15:8>(v4183)
  t331 = extract<63:56>(v4303)
  t332 = extract<55:48>(v4303)
  t333 = extract<47:40>(v4303)
  t334 = extract<39:32>(v4303)
  t335 = extract<31:24>(v4303)
  t336 = extract<23:16>(v4303)
  t337 = extract<15:8>(v4303)
  t338 = extract<63:56>(v4343)
  t339 = extract<55:48>(v4343)
  t340 = extract<47:40>(v4343)
  t341 = extract<39:32>(v4343)
  t342 = extract<31:24>(v4343)
  t343 = extract<23:16>(v4343)
  t344 = extract<15:8>(v4343)
  t345 = (0x1 & extract<31:0>(v4471))
  t346 = extract<63:56>(v4512)
  t347 = extract<55:48>(v4512)
  t348 = extract<47:40>(v4512)
  t349 = extract<39:32>(v4512)
  t350 = extract<31:24>(v4511)
  t351 = extract<23:16>(v4511)
  t352 = extract<15:8>(v4511)
  t353 = extract<63:56>(v4620)
  t354 = extract<55:48>(v4620)
  t355 = extract<47:40>(v4620)
  t356 = extract<39:32>(v4620)
  t357 = extract<31:24>(v4620)
  t358 = extract<23:16>(v4620)
  t359 = extract<15:8>(v4620)
  t360 = (v4904 - v4911)
  t361 = (((v4842 == 1) ? 0x1 : 0x0) & 0x1)
  t362 = zext<?>(v4968)
  t363 = (extract<31:0>(v4928) & v4969)
  t364 = extract<63:56>(v4973)
  t365 = extract<55:48>(v4973)
  t366 = extract<47:40>(v4973)
  t367 = extract<39:32>(v4973)
  t368 = extract<31:24>(v4972)
  t369 = extract<23:16>(v4972)
  t370 = extract<15:8>(v4972)
  t371 = extract<63:56>(v5097)
  t372 = extract<55:48>(v5097)
  t373 = extract<47:40>(v5097)
  t374 = extract<39:32>(v5097)
  t375 = extract<31:24>(v5097)
  t376 = extract<23:16>(v5097)
  t377 = extract<15:8>(v5097)
  t378 = extract<63:56>(v5141)
  t379 = extract<55:48>(v5141)
  t380 = extract<47:40>(v5141)
  t381 = extract<39:32>(v5141)
  t382 = extract<31:24>(v5141)
  t383 = extract<23:16>(v5141)
  t384 = extract<15:8>(v5141)
  t385 = extract<63:56>(v5207)
  t386 = extract<55:48>(v5207)
  t387 = extract<47:40>(v5207)
  t388 = extract<39:32>(v5207)
  t389 = extract<31:24>(v5207)
  t390 = extract<23:16>(v5207)
  t391 = extract<15:8>(v5207)
  t392 = extract<63:56>(v5205)
  t393 = extract<55:48>(v5205)
  t394 = extract<47:40>(v5205)
  t395 = extract<39:32>(v5205)
  t396 = extract<31:24>(v5205)
  t397 = extract<23:16>(v5205)
  t398 = extract<15:8>(v5205)
  t399 = (((v5552 == 0) ? 0x1 : 0x0) & 0xf8)
  t400 = zext<?>(v5570)
  t401 = extract<63:56>(v5635)
  t402 = extract<55:48>(v5635)
  t403 = extract<47:40>(v5635)
  t404 = extract<39:32>(v5635)
  t405 = extract<31:24>(v5635)
  t406 = extract<23:16>(v5635)
  t407 = extract<15:8>(v5635)
  t408 = extract<63:56>(v5778)
  t409 = extract<55:48>(v5778)
  t410 = extract<47:40>(v5778)
  t411 = extract<39:32>(v5778)
  t412 = extract<31:24>(v5778)
  t413 = extract<23:16>(v5778)
  t414 = extract<15:8>(v5778)
  t415 = extract<63:56>(v5880)
  t416 = extract<55:48>(v5880)
  t417 = extract<47:40>(v5880)
  t418 = extract<39:32>(v5880)
  t419 = extract<31:24>(v5880)
  t420 = extract<23:16>(v5880)
  t421 = extract<15:8>(v5880)
  t422 = extract<63:56>(v6139)
  t423 = extract<55:48>(v6139)
  t424 = extract<47:40>(v6139)
  t425 = extract<39:32>(v6139)
  t426 = extract<31:24>(v6139)
  t427 = extract<23:16>(v6139)
  t428 = extract<15:8>(v6139)
  t429 = extract<63:56>(v6152)
  t430 = extract<55:48>(v6152)
  t431 = extract<47:40>(v6152)
  t432 = extract<39:32>(v6152)
  t433 = extract<31:24>(v6152)
  t434 = extract<23:16>(v6152)
  t435 = extract<15:8>(v6152)
  t436 = extract<63:56>(v6165)
  t437 = extract<55:48>(v6165)
  t438 = extract<47:40>(v6165)
  t439 = extract<39:32>(v6165)
  t440 = extract<31:24>(v6165)
  t441 = extract<23:16>(v6165)
  t442 = extract<15:8>(v6165)
  t443 = extract<63:56>(v5496)
  t444 = extract<55:48>(v5496)
  t445 = extract<47:40>(v5496)
  t446 = extract<39:32>(v5496)
  t447 = extract<31:24>(v5496)
  t448 = extract<23:16>(v5496)
  t449 = extract<15:8>(v5496)
  t450 = extract<63:56>(v5585)
  t451 = extract<55:48>(v5585)
  t452 = extract<47:40>(v5585)
  t453 = extract<39:32>(v5585)
  t454 = extract<31:24>(v5585)
  t455 = extract<23:16>(v5585)
  t456 = extract<15:8>(v5585)
  t457 = extract<63:56>(v5692)
  t458 = extract<55:48>(v5692)
  t459 = extract<47:40>(v5692)
  t460 = extract<39:32>(v5692)
  t461 = extract<31:24>(v5692)
  t462 = extract<23:16>(v5692)
  t463 = extract<15:8>(v5692)
  t464 = extract<63:56>(v6236)
  t465 = extract<55:48>(v6236)
  t466 = extract<47:40>(v6236)
  t467 = extract<39:32>(v6236)
  t468 = extract<31:24>(v6236)
  t469 = extract<23:16>(v6236)
  t470 = extract<15:8>(v6236)
  t471 = extract<63:56>(v6373)
  t472 = extract<55:48>(v6373)
  t473 = extract<47:40>(v6373)
  t474 = extract<39:32>(v6373)
  t475 = extract<31:24>(v6373)
  t476 = extract<23:16>(v6373)
  t477 = extract<15:8>(v6373)
  t478 = extract<7:0>(v6604)
  t479 = (0x2 * extract<7:0>(v6604))
  t480 = (0x3 * extract<7:0>(v6604))
  t481 = (0x4 * extract<7:0>(v6604))
  t482 = (0x5 * extract<7:0>(v6604))
  t483 = (0x6 * extract<7:0>(v6604))
  t484 = (0x7 * extract<7:0>(v6604))
  t485 = (0x8 * extract<7:0>(v6604))
  t486 = (0x9 * extract<7:0>(v6604))
  t487 = (0xa * extract<7:0>(v6604))
  t488 = (0xb * extract<7:0>(v6604))
  t489 = (0xc * extract<7:0>(v6604))
  t490 = (0xd * extract<7:0>(v6604))
  t491 = (0xe * extract<7:0>(v6604))
  t492 = (0xf * extract<7:0>(v6604))
  t493 = (0x10 * extract<7:0>(v6604))
  t494 = (0x11 * extract<7:0>(v6604))
  t495 = (0x12 * extract<7:0>(v6604))
  t496 = (0x13 * extract<7:0>(v6604))
  t497 = (0x14 * extract<7:0>(v6604))
  t498 = (0x15 * extract<7:0>(v6604))
  t499 = (0x16 * extract<7:0>(v6604))
  t500 = (0x17 * extract<7:0>(v6604))
  t501 = (0x18 * extract<7:0>(v6604))
  t502 = (0x19 * extract<7:0>(v6604))
  t503 = (0x1a * extract<7:0>(v6604))
  t504 = (0x1b * extract<7:0>(v6604))
  t505 = (0x1c * extract<7:0>(v6604))
  t506 = (0x1d * extract<7:0>(v6604))
  t507 = (0x1e * extract<7:0>(v6604))
  t508 = (0x1f * extract<7:0>(v6604))
  t509 = (0x20 * extract<7:0>(v6604))
  t510 = (0x21 * extract<7:0>(v6604))
  t511 = (0x22 * extract<7:0>(v6604))
  t512 = (0x23 * extract<7:0>(v6604))
  t513 = (0x24 * extract<7:0>(v6604))
  t514 = (0x25 * extract<7:0>(v6604))
  t515 = (0x26 * extract<7:0>(v6604))
  t516 = (0x27 * extract<7:0>(v6604))
  t517 = (0x28 * extract<7:0>(v6604))
  t518 = (0x29 * extract<7:0>(v6604))
  t519 = (0x2a * extract<7:0>(v6604))
  t520 = (0x2b * extract<7:0>(v6604))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fff9b7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142535e47: mov rbp, rsp
    rbp = v2783;

    // 0x142535e51: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142535e59: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x142535e78: mov rdx, rax
    rdx = v2820;

    // 0x142535ee4: imul rcx, rdx
    rcx = v2840;

    // 0x142535efb: mov r11, rdi
    r11 = v2966;

    // 0x142535f0b: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142535f2c: imul rsi, r11
    rsi = v3015;

    // 0x142535f30: mov r14, r11
    r14 = v2968;

    // 0x142535f68: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142535f6d: imul rcx, rdx
    rcx = v3105;

    // 0x142535f88: mov rax, rdi
    rax = v3113;

    // 0x142535f8b: mov r9, rdi
    r9 = v3113;

    // 0x142535f8e: xor rax, rsi
    rax = t1;

    // 0x142535f91: imul rax, rsi
    rax = t2;

    // 0x142535f95: mov rcx, rax
    rcx = v3159;

    // 0x142535f98: shr rcx, 0x3c
    rcx = t3;

    // 0x142535f9c: mov rdx, rax
    rdx = v3159;

    // 0x142535f9f: shr rdx, 0x20
    rdx = t4;

    // 0x142535fa3: shr rdx, cl
    rdx = t5;

    // 0x142535fa6: xor rdx, rax
    rdx = t6;

    // 0x142535fb3: mov r8, r9
    r8 = v3150;

    // 0x142535fb6: xor r8, rdi
    r8 = t7;

    // 0x142535fb9: imul r8, rdi
    r8 = t8;

    // 0x142535fbd: mov rcx, r8
    rcx = v3206;

    // 0x142535fc0: shr rcx, 0x3c
    rcx = t9;

    // 0x142535fc4: mov rax, r8
    rax = v3206;

    // 0x142535fc7: shr rax, 0x20
    rax = t10;

    // 0x142535fcb: shr rax, cl
    rax = t11;

    // 0x142535fce: imul rdx, rsi
    rdx = t12;

    // 0x142535fd2: xor rax, r8
    rax = t13;

    // 0x142535fd5: imul rax, rdi
    rax = t14;

    // 0x142535fd9: xor rdx, rax
    rdx = t15;

    // 0x142535fe6: mov r8, r9
    r8 = v3150;

    // 0x142535fe9: mov r11, r9
    r11 = v3150;

    // 0x142535fec: xor r8, rdi
    r8 = t16;

    // 0x142535fef: imul r8, rdi
    r8 = t17;

    // 0x142535ff3: mov rcx, r8
    rcx = v3270;

    // 0x142535ff6: shr rcx, 0x3c
    rcx = t18;

    // 0x142535ffa: mov r9, r8
    r9 = v3270;

    // 0x142535ffd: shr r9, 0x20
    r9 = t19;

    // 0x142536001: shr r9, cl
    r9 = t20;

    // 0x14253600e: add rsi, rdx
    rsi = t21;

    // 0x142536011: xor r9, r8
    r9 = t22;

    // 0x142536014: imul r9, rdi
    r9 = t23;

    // 0x142536018: xor r9, rax
    r9 = t24;

    // 0x142536025: xor rdi, r9
    rdi = t25;

    // 0x142536032: mov r8, r11
    r8 = v3261;

    // 0x142536039: xor r8, rdx
    r8 = t26;

    // 0x14253603c: imul r8, rdx
    r8 = t27;

    // 0x142536040: mov rcx, r8
    rcx = v3358;

    // 0x142536043: shr rcx, 0x3c
    rcx = t28;

    // 0x142536047: mov r9, r8
    r9 = v3358;

    // 0x14253604a: shr r9, 0x20
    r9 = t29;

    // 0x14253604e: shr r9, cl
    r9 = t30;

    // 0x142536051: xor r9, r8
    r9 = t31;

    // 0x142536054: imul r9, rdx
    r9 = t32;

    // 0x142536058: xor r9, rax
    r9 = t33;

    // 0x142536065: xor rcx, r9
    rcx = t34;

    // 0x142536068: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142536070: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14253607c: sub rdx, r9
    rdx = v3416;

    // 0x14253607f: imul rdx, r14
    rdx = v3429;

    // 0x142536083: add rdx, r9
    rdx = v3437;

    // 0x14253609b: or rcx, rdi
    rcx = t35;

    // 0x14253609e: sete dl
    rdx = t36;

    // 0x1425360ab: mov r8, r11
    r8 = v3261;

    // 0x1425360ae: xor r8, rdi
    r8 = t37;

    // 0x1425360b1: imul r8, rdi
    r8 = t38;

    // 0x1425360b5: mov rcx, r8
    rcx = v3508;

    // 0x1425360b8: shr rcx, 0x3c
    rcx = t39;

    // 0x1425360bc: mov r11, r8
    r11 = v3508;

    // 0x1425360bf: shr r11, 0x20
    r11 = t40;

    // 0x1425360c3: shr r11, cl
    r11 = t41;

    // 0x1425360c6: xor r11, r8
    r11 = t42;

    // 0x1425360c9: imul r11, rdi
    r11 = t43;

    // 0x1425360cd: xor r11, rax
    r11 = t44;

    // 0x1425360e0: sete r13b
    r13 = t45;

    // 0x1425360ee: mov r8, r9
    r8 = v3414;

    // 0x1425360f1: xor r8, rdi
    r8 = v3574;

    // 0x1425360f8: mov rcx, r8
    rcx = v3585;

    // 0x1425360ff: mov rax, r8
    rax = v3585;

    // 0x142536109: and r13d, edx
    r13 = t46;

    // 0x14253610c: imul r13, rsi
    r13 = t47;

    // 0x142536121: mov rdi, r9
    rdi = v3414;

    // 0x142536124: xor rdi, rsi
    rdi = v3637;

    // 0x14253612b: mov rcx, rdi
    rcx = v3648;

    // 0x142536132: mov rdx, rdi
    rdx = v3648;

    // 0x142536150: mov rdi, r9
    rdi = v3414;

    // 0x142536153: xor rdi, rsi
    rdi = v3695;

    // 0x14253615a: mov rcx, rdi
    rcx = v3706;

    // 0x142536161: mov r8, rdi
    r8 = v3706;

    // 0x1425361a9: sub r15, r13
    r15 = t48;

    // 0x1425361ac: add r15, 0x91cd7
    r15 = t49;

    // 0x1425361b3: imul r15, rsi
    r15 = v3803;

    // 0x1425361ce: mov r8, r9
    r8 = v3414;

    // 0x1425361d1: xor r8, rsi
    r8 = v3824;

    // 0x1425361d8: mov rcx, r8
    rcx = v3846;

    // 0x1425361df: mov r11, r8
    r11 = v3846;

    // 0x142536207: mov rdi, rdx
    rdi = v3917;

    // 0x142536214: mov rsi, r9
    rsi = v3414;

    // 0x142536217: xor rsi, rdx
    rsi = v3921;

    // 0x14253621e: mov rcx, rsi
    rcx = v3932;

    // 0x142536225: mov r8, rsi
    r8 = v3932;

    // 0x142536249: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142536254: add rax, r13
    rax = t50;

    // 0x14253625b: add r13, r15
    r13 = t51;

    // 0x14253625e: mov rdx, r8
    rdx = v3992;

    // 0x142536261: sub rdx, r13
    rdx = t52;

    // 0x142536264: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x142536276: mov r8, rbx
    r8 = v4060;

    // 0x142536279: xor r8, rsi
    r8 = t53;

    // 0x14253627c: imul r8, rsi
    r8 = t54;

    // 0x142536280: mov rcx, r8
    rcx = v4073;

    // 0x142536283: shr rcx, 0x3c
    rcx = t55;

    // 0x142536287: mov rax, r8
    rax = v4073;

    // 0x14253628a: shr rax, 0x20
    rax = t56;

    // 0x14253628e: shr rax, cl
    rax = t57;

    // 0x14253629b: add r11, rdx
    r11 = t58;

    // 0x14253629e: xor rax, r8
    rax = t59;

    // 0x1425362a1: imul rax, rsi
    rax = t60;

    // 0x1425362af: mov rsi, rbx
    rsi = v4060;

    // 0x1425362b2: xor rsi, rdx
    rsi = t61;

    // 0x1425362b5: imul rsi, rdx
    rsi = t62;

    // 0x1425362b9: mov rcx, rsi
    rcx = v4134;

    // 0x1425362bc: shr rcx, 0x3c
    rcx = t63;

    // 0x1425362c0: mov r8, rsi
    r8 = v4134;

    // 0x1425362c3: shr r8, 0x20
    r8 = t64;

    // 0x1425362c7: shr r8, cl
    r8 = t65;

    // 0x1425362ca: xor r8, rsi
    r8 = t66;

    // 0x1425362cd: imul r8, rdx
    r8 = t67;

    // 0x1425362d1: xor r8, rax
    r8 = t68;

    // 0x1425362de: xor rcx, r8
    rcx = t69;

    // 0x1425362e1: mov r9, rcx
    r9 = v4183;

    // 0x1425362f5: mov r8, rbx
    r8 = v4060;

    // 0x1425362f8: xor r8, rsi
    r8 = t70;

    // 0x1425362fb: imul r8, rsi
    r8 = t71;

    // 0x1425362ff: mov rcx, r8
    rcx = v4214;

    // 0x142536302: shr rcx, 0x3c
    rcx = t72;

    // 0x142536306: mov rdx, r8
    rdx = v4214;

    // 0x142536309: shr rdx, 0x20
    rdx = t73;

    // 0x14253630d: shr rdx, cl
    rdx = t74;

    // 0x142536310: xor rdx, r8
    rdx = t75;

    // 0x142536313: imul rdx, rsi
    rdx = t76;

    // 0x142536317: xor rdx, rax
    rdx = t77;

    // 0x142536324: mov r8, rbx
    r8 = v4060;

    // 0x142536327: xor r8, rsi
    r8 = t78;

    // 0x14253632a: imul r8, rsi
    r8 = t79;

    // 0x14253632e: mov rcx, r8
    rcx = v4272;

    // 0x142536331: shr rcx, 0x3c
    rcx = t80;

    // 0x142536335: mov r14, r8
    r14 = v4272;

    // 0x142536338: shr r14, 0x20
    r14 = t81;

    // 0x14253633c: shr r14, cl
    r14 = t82;

    // 0x142536349: xor rcx, rdx
    rcx = t83;

    // 0x14253634c: mov rdx, rcx
    rdx = v4303;

    // 0x142536353: xor r14, r8
    r14 = t84;

    // 0x142536356: imul r14, rsi
    r14 = t85;

    // 0x14253635a: xor r14, rax
    r14 = t86;

    // 0x142536367: xor rcx, r14
    rcx = t87;

    // 0x14253636a: mov r8, rcx
    r8 = v4343;

    // 0x142536389: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2879;

    // 0x142536390: add r13, r11
    r13 = v4042;

    // 0x14253639d: sub r10, r13
    r10 = t88;

    // 0x1425363aa: imul r10, rcx
    r10 = v4423;

    // 0x1425363ae: mov rcx, rdx
    rcx = v4310;

    // 0x1425363b1: or rcx, r9
    rcx = t89;

    // 0x1425363b6: or rcx, r8
    rcx = t90;

    // 0x1425363b9: sete sil
    rsi = t91;

    // 0x1425363c7: xor rbx, r14
    rbx = t92;

    // 0x1425363ca: imul rbx, r14
    rbx = t93;

    // 0x1425363ce: mov rcx, rbx
    rcx = v4482;

    // 0x1425363d1: shr rcx, 0x3c
    rcx = t94;

    // 0x1425363d5: mov rdx, rbx
    rdx = v4482;

    // 0x1425363d8: shr rdx, 0x20
    rdx = t95;

    // 0x1425363dc: shr rdx, cl
    rdx = t96;

    // 0x1425363df: and edi, esi
    rdi = t97;

    // 0x1425363e5: xor rdx, rbx
    rdx = t98;

    // 0x1425363e8: imul rdx, r14
    rdx = t99;

    // 0x1425363ec: xor rdx, rax
    rdx = t100;

    // 0x1425363ef: sub rdx, r13
    rdx = t101;

    // 0x1425363f2: sub rdx, r10
    rdx = t102;

    // 0x1425363ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v3416;

    // 0x142536403: mov rax, r11
    rax = v4566;

    // 0x142536406: xor rax, r8
    rax = t103;

    // 0x142536409: imul rax, r8
    rax = t104;

    // 0x14253640d: mov rcx, rax
    rcx = v4577;

    // 0x142536410: shr rcx, 0x3c
    rcx = t105;

    // 0x142536414: mov rsi, rax
    rsi = v4577;

    // 0x142536417: shr rsi, 0x20
    rsi = t106;

    // 0x14253641b: shr rsi, cl
    rsi = t107;

    // 0x142536428: add r14, rdx
    r14 = t108;

    // 0x14253642b: imul r14, rdi
    r14 = t109;

    // 0x14253642f: lea rcx, [r10 + r14]
    rcx = t110;

    // 0x142536437: add rcx, r13
    rcx = t111;

    // 0x142536444: sub r9, rcx
    r9 = t112;

    // 0x142536447: xor rsi, rax
    rsi = t113;

    // 0x14253644a: imul rsi, r8
    rsi = t114;

    // 0x142536458: mov r8, r11
    r8 = v4566;

    // 0x14253645b: xor r8, rax
    r8 = t115;

    // 0x14253645e: imul r8, rax
    r8 = t116;

    // 0x142536462: mov rcx, r8
    rcx = v4673;

    // 0x142536465: shr rcx, 0x3c
    rcx = t117;

    // 0x142536469: mov rdx, r8
    rdx = v4673;

    // 0x14253646c: shr rdx, 0x20
    rdx = t118;

    // 0x142536470: shr rdx, cl
    rdx = t119;

    // 0x142536473: xor rdx, r8
    rdx = t120;

    // 0x142536476: imul rdx, rax
    rdx = t121;

    // 0x14253647a: xor rsi, rdx
    rsi = t122;

    // 0x14253648b: mov r12, r11
    r12 = v4566;

    // 0x14253648e: xor r12, rax
    r12 = t123;

    // 0x142536491: imul r12, rax
    r12 = t124;

    // 0x142536495: mov rcx, r12
    rcx = v4742;

    // 0x142536498: shr rcx, 0x3c
    rcx = t125;

    // 0x14253649c: mov r8, r12
    r8 = v4742;

    // 0x14253649f: shr r8, 0x20
    r8 = t126;

    // 0x1425364a3: shr r8, cl
    r8 = t127;

    // 0x1425364b0: xor rcx, rsi
    rcx = t128;

    // 0x1425364b3: xor r8, r12
    r8 = t129;

    // 0x1425364b6: imul r8, rax
    r8 = t130;

    // 0x1425364ba: xor r8, rdx
    r8 = t131;

    // 0x1425364c7: xor rax, r8
    rax = t132;

    // 0x1425364ca: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2807;

    // 0x1425364d0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2968;

    // 0x1425364df: imul r9, rsi
    r9 = v4643;

    // 0x1425364e3: or rax, rcx
    rax = t133;

    // 0x1425364e6: sete al
    rax = t134;

    // 0x1425364f3: mov r8, r11
    r8 = v4566;

    // 0x1425364f6: xor r8, rsi
    r8 = t135;

    // 0x1425364f9: imul r8, rsi
    r8 = t136;

    // 0x1425364fd: mov rcx, r8
    rcx = v4857;

    // 0x142536500: shr rcx, 0x3c
    rcx = t137;

    // 0x142536504: mov r12, r8
    r12 = v4857;

    // 0x142536507: shr r12, 0x20
    r12 = t138;

    // 0x14253650b: shr r12, cl
    r12 = t139;

    // 0x14253650e: and al, dil
    rax = t140;

    // 0x142536511: xor r12, r8
    r12 = t141;

    // 0x142536514: imul r12, rsi
    r12 = t142;

    // 0x142536518: xor r12, rdx
    r12 = t143;

    // 0x14253652a: sete sil
    rsi = t144;

    // 0x142536538: xor r11, r12
    r11 = t145;

    // 0x14253653b: imul r11, r12
    r11 = t146;

    // 0x14253653f: mov rcx, r11
    rcx = v4939;

    // 0x142536542: shr rcx, 0x3c
    rcx = t147;

    // 0x142536546: mov r8, r11
    r8 = v4939;

    // 0x142536549: shr r8, 0x20
    r8 = t148;

    // 0x14253654d: shr r8, cl
    r8 = t149;

    // 0x142536550: movzx eax, al
    rax = t150;

    // 0x142536553: and esi, eax
    rsi = t151;

    // 0x142536555: xor r8, r11
    r8 = t152;

    // 0x142536558: imul r8, r12
    r8 = t153;

    // 0x14253655c: xor r8, rdx
    r8 = t154;

    // 0x14253655f: sub r8, r13
    r8 = t155;

    // 0x142536562: sub r8, r10
    r8 = t156;

    // 0x142536565: sub r8, r14
    r8 = t157;

    // 0x142536568: sub r8, r9
    r8 = t158;

    // 0x142536575: add rax, r8
    rax = t159;

    // 0x142536578: add r15, qword ptr [rbp - 0x70]
    r15 = t160;

    // 0x14253657c: add r15, qword ptr [rbp - 0x28]
    r15 = v5040;

    // 0x142536580: add r15, qword ptr [rbp - 0x20]
    r15 = t161;

    // 0x142536584: add r15, r9
    r15 = t162;

    // 0x142536591: add rcx, r15
    rcx = t163;

    // 0x142536598: imul rax, rsi
    rax = t164;

    // 0x14253659c: add rcx, rax
    rcx = t165;

    // 0x1425365a3: mov r11, qword ptr [rbp - 0x58]
    r11 = v2673;

    // 0x1425365a7: mov rax, qword ptr [r11 + 8]
    rax = v2048;

    // 0x1425365ab: mov rdx, qword ptr [r11 + 0x150]
    rdx = v2403;

    // 0x1425365b2: sub rdx, rax
    rdx = t166;

    // 0x1425365b5: or rsi, qword ptr [rbp - 0x50]
    rsi = t167;

    // 0x1425365b9: imul rdx, rsi
    rdx = t168;

    // 0x1425365bd: add rdx, rax
    rdx = t169;

    // 0x1425365d1: mov r13, qword ptr [rbp - 0x68]
    r13 = v2805;

    // 0x1425365d5: mov rcx, r13
    rcx = v5169;

    // 0x1425365d8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3261;

    // 0x1425365dc: sub rcx, rdx
    rcx = t170;

    // 0x1425365df: add rcx, rax
    rcx = t171;

    // 0x1425365ec: add rax, rcx
    rax = t172;

    // 0x1425365ef: imul rax, rsi
    rax = t173;

    // 0x1425365f3: mov r15, rsi
    r15 = v5130;

    // 0x1425365f6: add rax, rdx
    rax = t174;

    // 0x1425365fd: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3414;

    // 0x142536604: mov rsi, rdi
    rsi = v5226;

    // 0x142536615: mov rax, rsi
    rax = v5230;

    // 0x14253661b: mov rcx, rax
    rcx = v5241;

    // 0x142536630: mov rdx, rdi
    rdx = v5226;

    // 0x142536633: mov rax, rdi
    rax = v5226;

    // 0x14253663e: mov r9, rdx
    r9 = v5262;

    // 0x142536650: add rax, rcx
    rax = v5246;

    // 0x142536662: add rcx, rcx
    rcx = v5323;

    // 0x14253666f: lea r10, [rax + rsi]
    r10 = v5338;

    // 0x142536673: mov r8, r10
    r8 = v5340;

    // 0x142536676: sub r10, rcx
    r10 = v5340;

    // 0x14253667c: mov rcx, rax
    rcx = v5305;

    // 0x142536699: mov rax, r10
    rax = v5344;

    // 0x1425366ab: mov rbx, rcx
    rbx = v5445;

    // 0x1425366b5: mov r14, rbx
    r14 = v5462;

    // 0x1425366b8: sub r14, r9
    r14 = v5469;

    // 0x1425366bb: mov r12, r15
    r12 = v5205;

    // 0x1425366c2: imul r14, r15
    r14 = t175;

    // 0x1425366c6: add r14, r9
    r14 = v5492;

    // 0x1425366c9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4343;

    // 0x1425366cd: or rsi, qword ptr [rbp - 0x80]
    rsi = t176;

    // 0x1425366d1: mov rdi, r11
    rdi = v5116;

    // 0x1425366d4: mov rax, qword ptr [r11 + 0x100]
    rax = v2055;

    // 0x1425366db: mov r11, qword ptr [r11 + 0x198]
    r11 = v2729;

    // 0x1425366e2: sub rax, r11
    rax = t177;

    // 0x1425366f7: or rsi, qword ptr [rbp - 0x88]
    rsi = t178;

    // 0x1425366fe: setne r15b
    r15 = t179;

    // 0x142536702: or r15b, dl
    r15 = t179;

    // 0x142536705: and r15b, r9b
    r15 = t180;

    // 0x142536708: movzx r9d, r15b
    r9 = t181;

    // 0x14253670c: or r9, r12
    r9 = t182;

    // 0x14253670f: imul r9, rax
    r9 = t183;

    // 0x142536713: add r9, r11
    r9 = t184;

    // 0x142536716: mov rax, qword ptr [rdi + 0x120]
    rax = v2057;

    // 0x14253671d: mov r11, rax
    r11 = v5593;

    // 0x142536720: and r11, 0xffffffffffffff00
    r11 = t185;

    // 0x14253672c: or r15, r11
    r15 = t186;

    // 0x142536739: imul r11, r15
    r11 = t187;

    // 0x142536747: imul r12, r15
    r12 = t188;

    // 0x14253674b: add r12, rax
    r12 = t189;

    // 0x14253674e: mov rax, qword ptr [rbp - 0x10]
    rax = v4512;

    // 0x142536752: or rax, qword ptr [rbp - 0x98]
    rax = t190;

    // 0x14253675d: or r8, qword ptr [rbp - 0x40]
    r8 = v2923;

    // 0x142536761: or r8, qword ptr [rbp - 0x50]
    r8 = v4820;

    // 0x142536765: or r8, qword ptr [rbp - 0x60]
    r8 = v5660;

    // 0x142536769: or r8, rax
    r8 = t191;

    // 0x14253676c: or r8, qword ptr [rbp - 0x18]
    r8 = t192;

    // 0x142536770: imul r8, r12
    r8 = t193;

    // 0x142536774: add r8, r11
    r8 = t194;

    // 0x142536781: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2807;

    // 0x1425367b6: mov r12, rsi
    r12 = v5748;

    // 0x1425367cc: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x1425367d7: sub rbx, rax
    rbx = t195;

    // 0x1425367f4: mov r12, rsi
    r12 = v5829;

    // 0x1425367fe: mov rcx, r12
    rcx = v5847;

    // 0x142536805: mov r13, r12
    r13 = v5847;

    // 0x142536819: mov rax, qword ptr [rbp - 0xc0]
    rax = v3067;

    // 0x142536820: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3441;

    // 0x14253683c: mov rax, rsi
    rax = v5829;

    // 0x142536846: mov rcx, rax
    rcx = v5915;

    // 0x14253684d: mov rdi, rax
    rdi = v5915;

    // 0x14253686b: mov rdx, rsi
    rdx = v5829;

    // 0x142536875: mov rcx, rdx
    rcx = v5973;

    // 0x14253687c: mov r12, rdx
    r12 = v5973;

    // 0x1425368c5: mov rcx, rsi
    rcx = v6063;

    // 0x1425368cc: mov rdx, rsi
    rdx = v6063;

    // 0x1425368e0: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3127;

    // 0x142536908: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x14253690c: mov r15, qword ptr [rbp - 0x30]
    r15 = v5097;

    // 0x142536914: mov rax, qword ptr [rbp - 0x28]
    rax = v5141;

    // 0x14253691d: mov rax, qword ptr [rbp - 0x38]
    rax = v5207;

    // 0x142536948: add rcx, rbx
    rcx = v5791;

    // 0x14253694b: imul rcx, qword ptr [rbp - 0x20]
    rcx = t196;

    // 0x142536950: add rcx, qword ptr [rbp - 0x40]
    rcx = t197;

    // 0x14253696a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4010;

    // 0x142536988: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3780;

    // 0x14253698f: imul rcx, rsi
    rcx = v6276;

    // 0x142536996: mov rdi, rdx
    rdi = v6298;

    // 0x1425369b6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3963;

    // 0x1425369be: add rax, rdx
    rax = v6328;

    // 0x1425369d3: mov r8, qword ptr [rbp - 0x68]
    r8 = v2805;

    // 0x1425369da: add rax, qword ptr [rbp - 0x70]
    rax = t198;

    // 0x1425369f0: mov rdx, rsi
    rdx = v6292;

    // 0x1425369f3: imul rax, rsi
    rax = v6392;

    // 0x142536a01: imul rdx, rcx
    rdx = v6400;

    // 0x142536a16: sub rdx, rcx
    rdx = v6402;

    // 0x142536a19: mov r9, rdx
    r9 = v6420;

    // 0x142536a29: imul rdx, qword ptr [rbp - 0x10]
    rdx = t199;

    // 0x142536a2e: sub r9, rdx
    r9 = t200;

    // 0x142536a3b: add rsi, r9
    rsi = t201;

    // 0x142536a3e: imul rsi, qword ptr [rbp - 0x50]
    rsi = v6454;

    // 0x142536a43: sub r9, rsi
    r9 = t202;

    // 0x142536a50: add rdi, r9
    rdi = t203;

    // 0x142536a53: imul rdi, qword ptr [rbp - 0x18]
    rdi = t204;

    // 0x142536a5b: add rax, rcx
    rax = v6488;

    // 0x142536a5e: add rax, rdx
    rax = t205;

    // 0x142536a61: add rax, rsi
    rax = t206;

    // 0x142536a64: add rax, rdi
    rax = t207;

    // 0x142536a71: add rcx, rax
    rcx = t208;

    // 0x142536a74: add rcx, r15
    rcx = t209;

    // 0x142536a7e: pop rbp
    rbp = v2057;

    // 0x14048d177: mov rsp, r12
    rsp = v6137;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6152;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6165;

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
    rax = v5496;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5585;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5692;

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
    rdx = v6236;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048d187: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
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

    // 0x1403ff2a8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fff9c8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fff9d6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141fff9eb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x142535e46: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142535e95: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x59a781434e04707b;

    // 0x142535e98: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142535ea8: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x59a781434e04707c;

    // 0x142535eaf: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x142535ebf: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x99b996bbe8606610;

    // 0x142535ecf: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x99b996bbe860660f;

    // 0x142535eda: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2923;

    // 0x142535ef4: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x2b8a317dbbf2efae;

    // 0x142535f33: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2968;

    // 0x142535f37: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x142535f44: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xa5;
    *(uint8_t*)0x7fff001fed76 = 0x1a;
    *(uint8_t*)0x7fff001fed75 = 0xdb;
    *(uint8_t*)0x7fff001fed74 = 0xf9;
    *(uint8_t*)0x7fff001fed73 = 0xf0;
    *(uint8_t*)0x7fff001fed72 = 0xb9;
    *(uint8_t*)0x7fff001fed71 = 0x1a;
    *(uint64_t*)0x7fff001fed70 = v3067;

    // 0x142535f77: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x5d;
    *(uint8_t*)0x7fff001fed6e = 0x23;
    *(uint8_t*)0x7fff001fed6d = 0x3c;
    *(uint8_t*)0x7fff001fed6c = 0xb7;
    *(uint8_t*)0x7fff001fed6b = 0xe4;
    *(uint8_t*)0x7fff001fed6a = 0x28;
    *(uint8_t*)0x7fff001fed69 = 0xb7;
    *(uint64_t*)0x7fff001fed68 = v3127;

    // 0x142536035: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t294;
    *(uint8_t*)0x7fff001fedfe = t295;
    *(uint8_t*)0x7fff001fedfd = t296;
    *(uint8_t*)0x7fff001fedfc = t297;
    *(uint8_t*)0x7fff001fedfb = t298;
    *(uint8_t*)0x7fff001fedfa = t299;
    *(uint8_t*)0x7fff001fedf9 = t300;
    *(uint64_t*)0x7fff001fedf8 = v3261;

    // 0x142536078: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t301;
    *(uint8_t*)0x7fff001fee06 = t302;
    *(uint8_t*)0x7fff001fee05 = t303;
    *(uint8_t*)0x7fff001fee04 = t304;
    *(uint8_t*)0x7fff001fee03 = t305;
    *(uint8_t*)0x7fff001fee02 = t306;
    *(uint8_t*)0x7fff001fee01 = t307;
    *(uint64_t*)0x7fff001fee00 = v3416;

    // 0x142536086: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t308;
    *(uint8_t*)0x7fff001fed7e = t309;
    *(uint8_t*)0x7fff001fed7d = t310;
    *(uint8_t*)0x7fff001fed7c = t311;
    *(uint8_t*)0x7fff001fed7b = t312;
    *(uint8_t*)0x7fff001fed7a = t313;
    *(uint8_t*)0x7fff001fed79 = t314;
    *(uint64_t*)0x7fff001fed78 = v3441;

    // 0x142536096: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xe7;

    // 0x1425360dd: cmp r11, rax
    *(bytes<0>*)<sym> = t315;

    // 0x142536109: and r13d, edx
    *(bytes<0>*)<sym> = t316;

    // 0x142536198: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3780;

    // 0x1425361c7: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3414;

    // 0x142536201: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xae4597e913dffeba;

    // 0x142536234: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3963;

    // 0x142536242: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x67;
    *(uint8_t*)0x7fff001fed8e = 0x77;
    *(uint8_t*)0x7fff001fed8d = 0x5c;
    *(uint8_t*)0x7fff001fed8c = 0x32;
    *(uint8_t*)0x7fff001fed8b = 0x8a;
    *(uint8_t*)0x7fff001fed8a = 0x32;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v3992;

    // 0x14253624d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x6e;
    *(uint8_t*)0x7fff001fed96 = 0xa1;
    *(uint8_t*)0x7fff001fed95 = 0xda;
    *(uint8_t*)0x7fff001fed94 = 0xab;
    *(uint8_t*)0x7fff001fed93 = 0xdb;
    *(uint8_t*)0x7fff001fed92 = 0xf8;
    *(uint8_t*)0x7fff001fed91 = 0x1b;
    *(uint64_t*)0x7fff001fed90 = v4010;

    // 0x142536257: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t317;
    *(uint8_t*)0x7fff001fedc6 = t318;
    *(uint8_t*)0x7fff001fedc5 = t319;
    *(uint8_t*)0x7fff001fedc4 = t320;
    *(uint8_t*)0x7fff001fedc3 = t321;
    *(uint8_t*)0x7fff001fedc2 = t322;
    *(uint8_t*)0x7fff001fedc1 = t323;
    *(uint64_t*)0x7fff001fedc0 = v4023;

    // 0x1425362e4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v4183;

    // 0x14253634f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t331;
    *(uint8_t*)0x7fff001fedb6 = t332;
    *(uint8_t*)0x7fff001fedb5 = t333;
    *(uint8_t*)0x7fff001fedb4 = t334;
    *(uint8_t*)0x7fff001fedb3 = t335;
    *(uint8_t*)0x7fff001fedb2 = t336;
    *(uint8_t*)0x7fff001fedb1 = t337;
    *(uint64_t*)0x7fff001fedb0 = v4303;

    // 0x14253636d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t338;
    *(uint8_t*)0x7fff001fedbe = t339;
    *(uint8_t*)0x7fff001fedbd = t340;
    *(uint8_t*)0x7fff001fedbc = t341;
    *(uint8_t*)0x7fff001fedbb = t342;
    *(uint8_t*)0x7fff001fedba = t343;
    *(uint8_t*)0x7fff001fedb9 = t344;
    *(uint64_t*)0x7fff001fedb8 = v4343;

    // 0x142536375: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4363;

    // 0x142536379: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xe0;
    *(uint8_t*)0x7fff001fedee = 0x5;
    *(uint8_t*)0x7fff001feded = 0xd;
    *(uint8_t*)0x7fff001fedec = 0xd3;
    *(uint8_t*)0x7fff001fedeb = 0x77;
    *(uint8_t*)0x7fff001fedea = 0xd1;
    *(uint8_t*)0x7fff001fede9 = 0x48;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x142536383: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0xf8;

    // 0x1425363a3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4431;

    // 0x1425363df: and edi, esi
    *(bytes<0>*)<sym> = t345;

    // 0x1425363e1: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
    *(uint64_t*)0x7fff001fee20 = v4512;

    // 0x142536433: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t353;
    *(uint8_t*)0x7fff001fee16 = t354;
    *(uint8_t*)0x7fff001fee15 = t355;
    *(uint8_t*)0x7fff001fee14 = t356;
    *(uint8_t*)0x7fff001fee13 = t357;
    *(uint8_t*)0x7fff001fee12 = t358;
    *(uint8_t*)0x7fff001fee11 = t359;
    *(uint64_t*)0x7fff001fee10 = v4620;

    // 0x142536487: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1425364db: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4820;

    // 0x142536527: cmp r12, rcx
    *(bytes<0>*)<sym> = t360;

    // 0x142536550: movzx eax, al
    *(bytes<0>*)<sym> = t361;
    *(bytes<0>*)<sym> = t362;

    // 0x142536553: and esi, eax
    *(bytes<0>*)<sym> = t363;

    // 0x142536594: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v4973;

    // 0x14253659f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t371;
    *(uint8_t*)0x7fff001fee06 = t372;
    *(uint8_t*)0x7fff001fee05 = t373;
    *(uint8_t*)0x7fff001fee04 = t374;
    *(uint8_t*)0x7fff001fee03 = t375;
    *(uint8_t*)0x7fff001fee02 = t376;
    *(uint8_t*)0x7fff001fee01 = t377;
    *(uint64_t*)0x7fff001fee00 = v5097;

    // 0x1425365c0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t378;
    *(uint8_t*)0x7fff001fee0e = t379;
    *(uint8_t*)0x7fff001fee0d = t380;
    *(uint8_t*)0x7fff001fee0c = t381;
    *(uint8_t*)0x7fff001fee0b = t382;
    *(uint8_t*)0x7fff001fee0a = t383;
    *(uint8_t*)0x7fff001fee09 = t384;
    *(uint64_t*)0x7fff001fee08 = v5141;

    // 0x1425365f9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v5207;

    // 0x142536693: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14253669f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425366be: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t392;
    *(uint8_t*)0x7fff001fee16 = t393;
    *(uint8_t*)0x7fff001fee15 = t394;
    *(uint8_t*)0x7fff001fee14 = t395;
    *(uint8_t*)0x7fff001fee13 = t396;
    *(uint8_t*)0x7fff001fee12 = t397;
    *(uint8_t*)0x7fff001fee11 = t398;
    *(uint64_t*)0x7fff001fee10 = v5205;

    // 0x142536708: movzx r9d, r15b
    *(bytes<0>*)<sym> = t399;
    *(bytes<0>*)<sym> = t400;

    // 0x142536759: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v5635;

    // 0x1425367d3: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t408;
    *(uint8_t*)0x7fff001fedf6 = t409;
    *(uint8_t*)0x7fff001fedf5 = t410;
    *(uint8_t*)0x7fff001fedf4 = t411;
    *(uint8_t*)0x7fff001fedf3 = t412;
    *(uint8_t*)0x7fff001fedf2 = t413;
    *(uint8_t*)0x7fff001fedf1 = t414;
    *(uint64_t*)0x7fff001fedf0 = v5778;

    // 0x1425367de: cmp r10, r12
    *(bytes<0>*)<sym> = 0xfffffffe009e76aa;

    // 0x142536827: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t415;
    *(uint8_t*)0x7fff001ff00e = t416;
    *(uint8_t*)0x7fff001ff00d = t417;
    *(uint8_t*)0x7fff001ff00c = t418;
    *(uint8_t*)0x7fff001ff00b = t419;
    *(uint8_t*)0x7fff001ff00a = t420;
    *(uint8_t*)0x7fff001ff009 = t421;
    *(uint64_t*)0x7fff001ff008 = v5880;

    // 0x1425368eb: mov byte ptr [rcx + r12], r15b
    *(uint8_t*)0x7fff001fed60 = 0xe7;

    // 0x142536905: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7f26a358823f7315;

    // 0x142536910: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t422;
    *(uint8_t*)0x7fff001fee46 = t423;
    *(uint8_t*)0x7fff001fee45 = t424;
    *(uint8_t*)0x7fff001fee44 = t425;
    *(uint8_t*)0x7fff001fee43 = t426;
    *(uint8_t*)0x7fff001fee42 = t427;
    *(uint8_t*)0x7fff001fee41 = t428;
    *(uint64_t*)0x7fff001fee40 = v6139;

    // 0x142536918: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v6152;

    // 0x142536921: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
    *(uint64_t*)0x7fff001fee70 = v6165;

    // 0x142536926: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t443;
    *(uint8_t*)0x7fff001fef36 = t444;
    *(uint8_t*)0x7fff001fef35 = t445;
    *(uint8_t*)0x7fff001fef34 = t446;
    *(uint8_t*)0x7fff001fef33 = t447;
    *(uint8_t*)0x7fff001fef32 = t448;
    *(uint8_t*)0x7fff001fef31 = t449;
    *(uint64_t*)0x7fff001fef30 = v5496;

    // 0x14253692e: mov qword ptr [r12 + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t450;
    *(uint8_t*)0x7fff001fef46 = t451;
    *(uint8_t*)0x7fff001fef45 = t452;
    *(uint8_t*)0x7fff001fef44 = t453;
    *(uint8_t*)0x7fff001fef43 = t454;
    *(uint8_t*)0x7fff001fef42 = t455;
    *(uint8_t*)0x7fff001fef41 = t456;
    *(uint64_t*)0x7fff001fef40 = v5585;

    // 0x142536936: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t457;
    *(uint8_t*)0x7fff001fef66 = t458;
    *(uint8_t*)0x7fff001fef65 = t459;
    *(uint8_t*)0x7fff001fef64 = t460;
    *(uint8_t*)0x7fff001fef63 = t461;
    *(uint8_t*)0x7fff001fef62 = t462;
    *(uint8_t*)0x7fff001fef61 = t463;
    *(uint64_t*)0x7fff001fef60 = v5692;

    // 0x142536954: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t464;
    *(uint8_t*)0x7fff001fefb6 = t465;
    *(uint8_t*)0x7fff001fefb5 = t466;
    *(uint8_t*)0x7fff001fefb4 = t467;
    *(uint8_t*)0x7fff001fefb3 = t468;
    *(uint8_t*)0x7fff001fefb2 = t469;
    *(uint8_t*)0x7fff001fefb1 = t470;
    *(uint64_t*)0x7fff001fefb0 = v6236;

    // 0x1425369c1: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x66;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0x82;
    *(uint8_t*)0x7fff001fefdc = 0xef;
    *(uint8_t*)0x7fff001fefdb = 0x9b;
    *(uint8_t*)0x7fff001fefda = 0x6b;
    *(uint8_t*)0x7fff001fefd9 = 0xf5;
    *(uint64_t*)0x7fff001fefd8 = v6342;

    // 0x1425369de: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t471;
    *(uint8_t*)0x7fff001fefe6 = t472;
    *(uint8_t*)0x7fff001fefe5 = t473;
    *(uint8_t*)0x7fff001fefe4 = t474;
    *(uint8_t*)0x7fff001fefe3 = t475;
    *(uint8_t*)0x7fff001fefe2 = t476;
    *(uint8_t*)0x7fff001fefe1 = t477;
    *(uint64_t*)0x7fff001fefe0 = v6373;

    // 0x14048d17a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14048d17f;

    // 0x14048d187: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14048d18b;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t478;
    *(uint8_t*)0x3433c47e009e76aa = t478;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t479;
    *(uint8_t*)0x3433c47e009e76aa = t479;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t480;
    *(uint8_t*)0x3433c47e009e76aa = t480;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t481;
    *(uint8_t*)0x3433c47e009e76aa = t481;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t482;
    *(uint8_t*)0x3433c47e009e76aa = t482;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t483;
    *(uint8_t*)0x3433c47e009e76aa = t483;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t484;
    *(uint8_t*)0x3433c47e009e76aa = t484;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t485;
    *(uint8_t*)0x3433c47e009e76aa = t485;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t486;
    *(uint8_t*)0x3433c47e009e76aa = t486;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t487;
    *(uint8_t*)0x3433c47e009e76aa = t487;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t488;
    *(uint8_t*)0x3433c47e009e76aa = t488;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t489;
    *(uint8_t*)0x3433c47e009e76aa = t489;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t490;
    *(uint8_t*)0x3433c47e009e76aa = t490;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t491;
    *(uint8_t*)0x3433c47e009e76aa = t491;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t492;
    *(uint8_t*)0x3433c47e009e76aa = t492;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t493;
    *(uint8_t*)0x3433c47e009e76aa = t493;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t494;
    *(uint8_t*)0x3433c47e009e76aa = t494;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t495;
    *(uint8_t*)0x3433c47e009e76aa = t495;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t496;
    *(uint8_t*)0x3433c47e009e76aa = t496;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t497;
    *(uint8_t*)0x3433c47e009e76aa = t497;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t498;
    *(uint8_t*)0x3433c47e009e76aa = t498;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t499;
    *(uint8_t*)0x3433c47e009e76aa = t499;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t500;
    *(uint8_t*)0x3433c47e009e76aa = t500;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t501;
    *(uint8_t*)0x3433c47e009e76aa = t501;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t502;
    *(uint8_t*)0x3433c47e009e76aa = t502;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t503;
    *(uint8_t*)0x3433c47e009e76aa = t503;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t504;
    *(uint8_t*)0x3433c47e009e76aa = t504;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t505;
    *(uint8_t*)0x3433c47e009e76aa = t505;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t506;
    *(uint8_t*)0x3433c47e009e76aa = t506;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t507;
    *(uint8_t*)0x3433c47e009e76aa = t507;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t508;
    *(uint8_t*)0x3433c47e009e76aa = t508;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t509;
    *(uint8_t*)0x3433c47e009e76aa = t509;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t510;
    *(uint8_t*)0x3433c47e009e76aa = t510;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t511;
    *(uint8_t*)0x3433c47e009e76aa = t511;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t512;
    *(uint8_t*)0x3433c47e009e76aa = t512;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t513;
    *(uint8_t*)0x3433c47e009e76aa = t513;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t514;
    *(uint8_t*)0x3433c47e009e76aa = t514;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t515;
    *(uint8_t*)0x3433c47e009e76aa = t515;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t516;
    *(uint8_t*)0x3433c47e009e76aa = t516;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t517;
    *(uint8_t*)0x3433c47e009e76aa = t517;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t518;
    *(uint8_t*)0x3433c47e009e76aa = t518;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t519;
    *(uint8_t*)0x3433c47e009e76aa = t519;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x3433c47e009e76aa = t520;
    *(uint8_t*)0x3433c47e009e76aa = t520;
```
