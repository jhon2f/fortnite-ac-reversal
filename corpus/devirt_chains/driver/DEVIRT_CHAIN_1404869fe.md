# Devirtualized pseudocode — chain driver_1404869fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404869fe` |
| seed | `0x762abb50035944e1` |
| insns_emulated | `3769` |
| expected_insns | `1066` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d62121cd6adec36` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 6541 |
| stmts after lifting | 2440 |
| constant-only writes before fold | 1113 |
| constant-only writes after fold  | 1113 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 577 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x8d62121cd6add7d6
   rcx = 0xa44575641161e80
   rdx = 0x2e0642f03f0b80e0
   r12 = 0x7fff001ff0d0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8d62121cd6adec38
```

## CSE common sub-expressions

```
    t1 = (v3333 ^ v3331)
    t2 = (v3335 * v3331)
    t3 = (v3346 >> 0x3c)
    t4 = (v3355 >> 0x20)
    t5 = (v3357 >> (zext<64>(extract<7:0>(v3348)) & 0x3f))
    t6 = (v3384 ^ v3371)
    t7 = (v3386 * v3371)
    t8 = (v3397 >> 0x3c)
    t9 = (v3406 >> 0x20)
   t10 = (v3408 >> (zext<64>(extract<7:0>(v3399)) & 0x3f))
   t11 = (v3364 ^ v3342)
   t12 = (v3422 * v3331)
   t13 = (v3415 ^ v3393)
   t14 = (v3433 * v3371)
   t15 = (v3429 ^ v3440)
   t16 = (v3451 ^ v3444)
   t17 = (v3473 ^ v3460)
   t18 = (v3475 * v3460)
   t19 = (v3486 >> 0x3c)
   t20 = (v3495 >> 0x20)
   t21 = (v3497 >> (zext<64>(extract<7:0>(v3488)) & 0x3f))
   t22 = (v3504 ^ v3482)
   t23 = (v3511 * v3460)
   t24 = (v3518 ^ v3440)
   t25 = (v3540 ^ v3522)
   t26 = (v3542 | v3453)
   t27 = concat(0x172456968b4635, ((v3565 == 1) ? 0x1 : 0x0))
   t28 = (v3329 ^ v3569)
   t29 = (v3571 * v3569)
   t30 = (v3582 >> 0x3c)
   t31 = (v3591 >> 0x20)
   t32 = (v3593 >> (zext<64>(extract<7:0>(v3584)) & 0x3f))
   t33 = (v3600 ^ v3578)
   t34 = (v3607 * v3569)
   t35 = (v3614 ^ v3440)
   t36 = concat(0x0, ((v3640 == 1) ? 0x1 : 0x0))
   t37 = (v3899 - v3891)
   t38 = (v3893 + v3901)
   t39 = (v3950 * v3891)
   t40 = (v3969 & v3939)
   t41 = (v3985 >> 0x29)
   t42 = zext<?>(v4002)
   t43 = (v4003 << 0x29)
   t44 = (v4011 | v3971)
   t45 = (v4027 - v4018)
   t46 = (v4111 & v3939)
   t47 = zext<?>(v4141)
   t48 = (v4142 << 0x29)
   t49 = (v4150 | v4119)
   t50 = (v4164 * v3826)
   t51 = zext<?>(v4179)
   t52 = zext<?>(v4224)
   t53 = zext<?>(v4232)
   t54 = (v4240 - v4157)
   t55 = zext<?>(v4261)
   t56 = concat(extract<63:16>(v4262), (extract<15:0>(v4261) + zext<?>(v4294)))
   t57 = zext<?>(v4308)
   t58 = zext<?>(v4317)
   t59 = zext<?>(v4325)
   t60 = (v4362 * v3956)
   t61 = (v4370 ^ v4368)
   t62 = (v4372 * v4368)
   t63 = (v4383 >> 0x3c)
   t64 = (v4392 >> 0x20)
   t65 = (v4394 >> (zext<64>(extract<7:0>(v4385)) & 0x3f))
   t66 = (v4401 ^ v4379)
   t67 = (v4418 * v4368)
   t68 = (v4431 ^ v4429)
   t69 = (v4433 * v4429)
   t70 = (v4444 >> 0x3c)
   t71 = (v4453 >> 0x20)
   t72 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t73 = (v4462 ^ v4440)
   t74 = (v4469 * v4429)
   t75 = (v4425 ^ v4476)
   t76 = (v4487 ^ v4480)
   t77 = (v4498 ^ v4496)
   t78 = (v4500 * v4496)
   t79 = (v4511 >> 0x3c)
   t80 = (v4520 >> 0x20)
   t81 = (v4522 >> (zext<64>(extract<7:0>(v4513)) & 0x3f))
   t82 = (v4529 ^ v4507)
   t83 = (v4536 * v4496)
   t84 = (v4543 ^ v4476)
   t85 = (v4554 ^ v4547)
   t86 = (v4556 | v4489)
   t87 = concat(0x0, ((v4575 == 1) ? 0x1 : 0x0))
   t88 = (v4581 ^ v4579)
   t89 = (v4583 * v4579)
   t90 = (v4594 >> 0x3c)
   t91 = (v4603 >> 0x20)
   t92 = (v4605 >> (zext<64>(extract<7:0>(v4596)) & 0x3f))
   t93 = (v4612 ^ v4590)
   t94 = (v4626 * v4579)
   t95 = (v4633 ^ v4476)
   t96 = concat(0x0, ((v4652 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v4658)
   t98 = (v4687 * v4666)
   t99 = (v4710 - v4695)
  t100 = (v4726 + v4718)
  t101 = (v4736 * v4666)
  t102 = (v4767 - v4738)
  t103 = (v4792 * v3813)
  t104 = (v4843 - v4695)
  t105 = (v4695 + v4809)
  t106 = (v4851 - v4809)
  t107 = (v4875 + v4867)
  t108 = (v4885 - v4859)
  t109 = (v4859 + v2782)
  t110 = (v4895 + 0xffffffffffffff68)
  t111 = (v4903 + v4911)
  t112 = (v4887 - v4911)
  t113 = (v4364 ^ v5066)
  t114 = (v5068 * v5066)
  t115 = (v5079 >> 0x3c)
  t116 = (v5088 >> 0x20)
  t117 = (v5090 >> (zext<64>(extract<7:0>(v5081)) & 0x3f))
  t118 = (v5097 ^ v5075)
  t119 = (v5104 * v5066)
  t120 = (v5117 * v3852)
  t121 = (v5125 ^ v5123)
  t122 = (v5129 * v5123)
  t123 = (v5140 >> 0x3c)
  t124 = (v5149 >> 0x20)
  t125 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
  t126 = (v5115 ^ v4476)
  t127 = (v5158 ^ v5136)
  t128 = (v5185 * v5123)
  t129 = (v5198 ^ v5196)
  t130 = (v5200 * v5196)
  t131 = (v5211 >> 0x3c)
  t132 = (v5220 >> 0x20)
  t133 = (v5222 >> (zext<64>(extract<7:0>(v5213)) & 0x3f))
  t134 = (v5229 ^ v5207)
  t135 = (v5236 * v5196)
  t136 = (v5192 ^ v5243)
  t137 = (v5254 ^ v5247)
  t138 = (v5278 ^ v5276)
  t139 = (v5280 * v5276)
  t140 = (v5291 >> 0x3c)
  t141 = (v5300 >> 0x20)
  t142 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
  t143 = (v5309 ^ v5287)
  t144 = (v5316 * v5276)
  t145 = (v5323 ^ v5243)
  t146 = (v5336 ^ v5334)
  t147 = (v5351 * v5334)
  t148 = (v5362 >> 0x3c)
  t149 = (v5371 >> 0x20)
  t150 = (v5373 >> (zext<64>(extract<7:0>(v5364)) & 0x3f))
  t151 = (v5387 ^ v5327)
  t152 = (v5380 ^ v5358)
  t153 = (v5407 * v5334)
  t154 = (v5414 ^ v5243)
  t155 = (v5425 ^ v5418)
  t156 = (v5447 + v5172)
  t157 = (v5449 * v4753)
  t158 = (v5483 - v5457)
  t159 = (v5510 | v5263)
  t160 = (v5512 | v5434)
  t161 = concat(0x0, ((v5531 == 1) ? 0x1 : 0x0))
  t162 = (v5539 ^ v5537)
  t163 = (v5541 * v5537)
  t164 = (v5552 >> 0x3c)
  t165 = (v5561 >> 0x20)
  t166 = (v5563 >> (zext<64>(extract<7:0>(v5554)) & 0x3f))
  t167 = zext<?>(v5577)
  t168 = (v5570 ^ v5548)
  t169 = (v5596 * v5537)
  t170 = (v5603 ^ v5243)
  t171 = (v5506 + v5457)
  t172 = (v5607 - v5614)
  t173 = (v5630 + v5622)
  t174 = (v5632 * v5578)
  t175 = (v5640 + v5614)
  t176 = (v5661 - v5644)
  t177 = (v5699 + v5697)
  t178 = (v5803 - v5644)
  t179 = (v5805 - v5684)
  t180 = (v5821 + v5813)
  t181 = (v5835 + v5644)
  t182 = (v5845 - v5837)
  t183 = (v5861 ^ v5859)
  t184 = (v5863 * v5859)
  t185 = (v5874 >> 0x3c)
  t186 = (v5883 >> 0x20)
  t187 = (v5885 >> (zext<64>(extract<7:0>(v5876)) & 0x3f))
  t188 = (v5892 ^ v5870)
  t189 = (v5899 * v5859)
  t190 = (v5906 ^ v3440)
  t191 = (v5928 - v5644)
  t192 = (v5930 - v5684)
  t193 = (v5837 + v3800)
  t194 = (v5978 + v5970)
  t195 = (v6011 - v6013)
  t196 = (v6015 * v5461)
  t197 = (v6013 + v6023)
  t198 = zext<?>(v6050)
  t199 = zext<?>(v6053)
  t200 = zext<?>(v6061)
  t201 = zext<?>(v6070)
  t202 = zext<?>(v6075)
  t203 = zext<?>(v6083)
  t204 = zext<?>(v6092)
  t205 = zext<?>(v6095)
  t206 = zext<?>(v6104)
  t207 = (v6112 >> 0x16)
  t208 = (v6121 >> 0x15)
  t209 = zext<?>(v6130)
  t210 = concat(0x0, ((v6147 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v6164) & ~(v6168)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6187)
  t213 = zext<?>(v6198)
  t214 = zext<?>(v6203)
  t215 = zext<?>(v6211)
  t216 = zext<?>(v6220)
  t217 = zext<?>(v6229)
  t218 = (v6221 << 0x16)
  t219 = (v6105 | v6237)
  t220 = (v6251 >> 0x2c)
  t221 = (v6260 >> 0x2b)
  t222 = zext<?>(v6269)
  t223 = concat(0x0, ((v6289 == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6293)
  t225 = concat(0x0, ((v6310 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6318)
  t227 = concat(0x0, (((~(v6335) & ~(v6339)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v6360)
  t229 = zext<?>(v6368)
  t230 = concat(0x0, ((v6389 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v6393)
  t232 = zext<?>(v6401)
  t233 = zext<?>(v6409)
  t234 = zext<?>(v6418)
  t235 = zext<?>(v6427)
  t236 = (v6436 & v6244)
  t237 = zext<?>(v6445)
  t238 = (v6446 << 0x2c)
  t239 = (v6438 - v6461)
  t240 = (v6463 + v6454)
  t241 = (v6492 ^ v6048)
  t242 = (v6513 * v6500)
  t243 = (v6500 - v6461)
  t244 = (v6515 - v6461)
  t245 = (v6461 + v6509)
  t246 = (v6023 + v6509)
  t247 = (v6519 - v6509)
  t248 = (v6527 - v6509)
  t249 = -(v6537)
  t250 = (v6569 * v6571)
  t251 = (v6545 - v6573)
  t252 = (v6553 - v6573)
  t253 = (v6573 + v6585)
  t254 = (v6589 - v6585)
  t255 = (v6535 + v6597)
  t256 = (v6561 - v6597)
  t257 = zext<?>(v6652)
  t258 = zext<?>(v6655)
  t259 = zext<?>(v6663)
  t260 = zext<?>(v6690)
  t261 = zext<?>(v6714)
  t262 = zext<?>(v6747)
  t263 = zext<?>(v6763)
  t264 = zext<?>(v6788)
  t265 = (v6793 * v6789)
  t266 = (v6799 * v6789)
  t267 = (v6805 + v6801)
  t268 = (v6807 * v4753)
  t269 = (v6795 + v6815)
  t270 = (v6801 - v6815)
  t271 = (v6571 | v6507)
  t272 = (v6887 + v6827)
  t273 = (v6897 * v6869)
  t274 = (v6827 - v6899)
  t275 = (v7075 + v7082)
  t276 = (v7092 + v7082)
  t277 = (v6899 + v7114)
  t278 = (v7104 - v7114)
  t279 = (v6819 + v7118)
  t280 = (v7142 - v7118)
  t281 = (v7303 | v5256)
  t282 = (v7305 | v5389)
  t283 = (v7405 - v7418)
  t284 = (v7414 - v7418)
  t285 = (v7432 - v7428)
  t286 = (v7462 - v3891)
  t287 = (v7477 + v7469)
  t288 = (v7479 * v7487)
  t289 = (v7493 - v7489)
  t290 = (v7533 + v7546)
  t291 = (v7542 + v7546)
  t292 = (v7548 - v7489)
  t293 = (v7556 - v7489)
  t294 = (v7489 + v7503)
  t295 = (v7564 - v7503)
  t296 = (v7572 - v7503)
  t297 = (v7598 + v5165)
  t298 = (v7600 * v7487)
  t299 = (v7614 - v7610)
  t300 = (v7624 + v7616)
  t301 = (v7509 - v7610)
  t302 = (v7649 - v7659)
  t303 = (v7675 + v7667)
  t304 = (v7685 * v7608)
  t305 = (v7691 + v7687)
  t306 = (v7693 * v6869)
  t307 = (v7687 - v7701)
  t308 = (v7724 + v7716)
  t309 = (v7716 - v7736)
  t310 = (v7748 + v7740)
  t311 = (v7770 + v7762)
  t312 = -(v7452)
  t313 = (v7811 - v7580)
  t314 = (v7821 * v7813)
  t315 = (v7582 - v7823)
  t316 = (v7590 - v7823)
  t317 = (v7839 - v7835)
  t318 = (v7813 - v7823)
  t319 = (v7859 - v7835)
  t320 = concat(0x0, ((v7332 == 0) ? 0x1 : 0x0))
  t321 = concat(0x0, (((v7332 == 0) ? 0x1 : 0x0) & 0xda))
  t322 = zext<?>(v7948)
  t323 = (v7924 | v7949)
  t324 = (v7958 * v3852)
  t325 = (v7960 * v7951)
  t326 = (v7964 + v5127)
  t327 = (v3329 + v7452)
  t328 = (v7580 + v3891)
  t329 = (v8100 + v7823)
  t330 = (v8108 + v7835)
  t331 = (v8132 + v8124)
  t332 = (v7610 + v8161)
  t333 = (v8179 + v8171)
  t334 = (v8208 + v5910)
  t335 = (v8261 * v4753)
  t336 = (v8263 + v8222)
  t337 = (v8267 + v7701)
  t338 = (v8275 + v7736)
  t339 = (v8299 + v5992)
  t340 = (v8232 + v8307)
  t341 = (v8315 + 0x1edc5)
  t342 = (v8491 * v8489)
  t343 = (v8497 >> 0x20)
  t344 = (v8506 >> 0x3c)
  t345 = (v8499 >> (zext<64>(extract<7:0>(v8508)) & 0x3f))
  t346 = (v8515 ^ v8493)
  t347 = (v8524 * v8489)
  t348 = (v8531 ^ v8487)
  t349 = (v8485 << 0x24)
  t350 = (v8542 | v8381)
  t351 = (v8569 * v8535)
  t352 = (v8575 ^ v8487)
  t353 = (v8577 ^ v8571)
  t354 = (v8535 * v8522)
  t355 = (v8595 - v8591)
  t356 = extract<63:56>(v2048)
  t357 = extract<55:48>(v2048)
  t358 = extract<47:40>(v2048)
  t359 = extract<39:32>(v2048)
  t360 = extract<31:24>(v2048)
  t361 = extract<23:16>(v2048)
  t362 = extract<15:8>(v2048)
  t363 = extract<63:56>(v2050)
  t364 = extract<55:48>(v2050)
  t365 = extract<47:40>(v2050)
  t366 = extract<39:32>(v2050)
  t367 = extract<31:24>(v2050)
  t368 = extract<23:16>(v2050)
  t369 = extract<15:8>(v2050)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2058)
  t378 = extract<55:48>(v2058)
  t379 = extract<47:40>(v2058)
  t380 = extract<39:32>(v2058)
  t381 = extract<31:24>(v2058)
  t382 = extract<23:16>(v2058)
  t383 = extract<15:8>(v2058)
  t384 = extract<63:56>(v2056)
  t385 = extract<55:48>(v2056)
  t386 = extract<47:40>(v2056)
  t387 = extract<39:32>(v2056)
  t388 = extract<31:24>(v2056)
  t389 = extract<23:16>(v2056)
  t390 = extract<15:8>(v2056)
  t391 = extract<63:56>(v2051)
  t392 = extract<55:48>(v2051)
  t393 = extract<47:40>(v2051)
  t394 = extract<39:32>(v2051)
  t395 = extract<31:24>(v2051)
  t396 = extract<23:16>(v2051)
  t397 = extract<15:8>(v2051)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2055)
  t406 = extract<55:48>(v2055)
  t407 = extract<47:40>(v2055)
  t408 = extract<39:32>(v2055)
  t409 = extract<31:24>(v2055)
  t410 = extract<23:16>(v2055)
  t411 = extract<15:8>(v2055)
  t412 = extract<63:56>(v2057)
  t413 = extract<55:48>(v2057)
  t414 = extract<47:40>(v2057)
  t415 = extract<39:32>(v2057)
  t416 = extract<31:24>(v2057)
  t417 = extract<23:16>(v2057)
  t418 = extract<15:8>(v2057)
  t419 = extract<63:56>(v2403)
  t420 = extract<55:48>(v2403)
  t421 = extract<47:40>(v2403)
  t422 = extract<39:32>(v2403)
  t423 = extract<31:24>(v2403)
  t424 = extract<23:16>(v2403)
  t425 = extract<15:8>(v2403)
  t426 = extract<63:56>(v2059)
  t427 = extract<55:48>(v2059)
  t428 = extract<47:40>(v2059)
  t429 = extract<39:32>(v2059)
  t430 = extract<31:24>(v2059)
  t431 = extract<23:16>(v2059)
  t432 = extract<15:8>(v2059)
  t433 = extract<63:56>(v2049)
  t434 = extract<55:48>(v2049)
  t435 = extract<47:40>(v2049)
  t436 = extract<39:32>(v2049)
  t437 = extract<31:24>(v2049)
  t438 = extract<23:16>(v2049)
  t439 = extract<15:8>(v2049)
  t440 = extract<63:56>(v3329)
  t441 = extract<55:48>(v3329)
  t442 = extract<47:40>(v3329)
  t443 = extract<39:32>(v3329)
  t444 = extract<31:24>(v3329)
  t445 = extract<23:16>(v3329)
  t446 = extract<15:8>(v3329)
  t447 = extract<63:56>(v3440)
  t448 = extract<55:48>(v3440)
  t449 = extract<47:40>(v3440)
  t450 = extract<39:32>(v3440)
  t451 = extract<31:24>(v3440)
  t452 = extract<23:16>(v3440)
  t453 = extract<15:8>(v3440)
  t454 = (v3625 - v3632)
  t455 = extract<63:56>(v3754)
  t456 = extract<55:48>(v3754)
  t457 = extract<47:40>(v3754)
  t458 = extract<39:32>(v3754)
  t459 = extract<31:24>(v3754)
  t460 = extract<23:16>(v3754)
  t461 = extract<15:8>(v3754)
  t462 = extract<63:56>(v3785)
  t463 = extract<55:48>(v3785)
  t464 = extract<47:40>(v3785)
  t465 = extract<39:32>(v3785)
  t466 = extract<31:24>(v3785)
  t467 = extract<23:16>(v3785)
  t468 = extract<15:8>(v3785)
  t469 = extract<63:56>(v3813)
  t470 = extract<55:48>(v3813)
  t471 = extract<47:40>(v3813)
  t472 = extract<39:32>(v3813)
  t473 = extract<31:24>(v3813)
  t474 = extract<23:16>(v3813)
  t475 = extract<15:8>(v3813)
  t476 = extract<63:56>(v3826)
  t477 = extract<55:48>(v3826)
  t478 = extract<47:40>(v3826)
  t479 = extract<39:32>(v3826)
  t480 = extract<31:24>(v3826)
  t481 = extract<23:16>(v3826)
  t482 = extract<15:8>(v3826)
  t483 = extract<63:56>(v3852)
  t484 = extract<55:48>(v3852)
  t485 = extract<47:40>(v3852)
  t486 = extract<39:32>(v3852)
  t487 = extract<31:24>(v3852)
  t488 = extract<23:16>(v3852)
  t489 = extract<15:8>(v3852)
  t490 = extract<63:56>(v3878)
  t491 = extract<55:48>(v3878)
  t492 = extract<47:40>(v3878)
  t493 = extract<39:32>(v3878)
  t494 = extract<31:24>(v3878)
  t495 = extract<23:16>(v3878)
  t496 = extract<15:8>(v3878)
  t497 = extract<63:56>(v3901)
  t498 = extract<55:48>(v3901)
  t499 = extract<47:40>(v3901)
  t500 = extract<39:32>(v3901)
  t501 = extract<31:24>(v3901)
  t502 = extract<23:16>(v3901)
  t503 = extract<15:8>(v3901)
  t504 = extract<63:56>(v3920)
  t505 = extract<55:48>(v3920)
  t506 = extract<47:40>(v3920)
  t507 = extract<39:32>(v3920)
  t508 = extract<31:24>(v3920)
  t509 = extract<23:16>(v3920)
  t510 = extract<15:8>(v3920)
  t511 = extract<63:56>(v3891)
  t512 = extract<55:48>(v3891)
  t513 = extract<47:40>(v3891)
  t514 = extract<39:32>(v3891)
  t515 = extract<31:24>(v3891)
  t516 = extract<23:16>(v3891)
  t517 = extract<15:8>(v3891)
  t518 = (extract<31:0>(v3987) + zext<?>(v3996))
  t519 = (extract<31:0>(v3987) + zext<?>(v4135))
  t520 = extract<31:0>(v4166)
  t521 = extract<63:56>(v4166)
  t522 = extract<55:48>(v4166)
  t523 = extract<47:40>(v4166)
  t524 = extract<39:32>(v4166)
  t525 = extract<31:24>(v4166)
  t526 = extract<23:16>(v4166)
  t527 = extract<15:8>(v4166)
  t528 = (v4179 & 0xfffff)
  t529 = (extract<31:0>(v4182) >> 0x14)
  t530 = extract<31:0>(v4300)
  t531 = (v4308 << 0x14)
  t532 = (v4317 | v4232)
  t533 = extract<31:24>(v4325)
  t534 = extract<23:16>(v4325)
  t535 = extract<15:8>(v4325)
  t536 = (v4637 - v4644)
  t537 = (extract<31:0>(v4656) & extract<31:0>(v4577))
  t538 = extract<63:56>(v4738)
  t539 = extract<55:48>(v4738)
  t540 = extract<47:40>(v4738)
  t541 = extract<39:32>(v4738)
  t542 = extract<31:24>(v4738)
  t543 = extract<23:16>(v4738)
  t544 = extract<15:8>(v4738)
  t545 = extract<63:56>(v4777)
  t546 = extract<55:48>(v4777)
  t547 = extract<47:40>(v4777)
  t548 = extract<39:32>(v4777)
  t549 = extract<31:24>(v4777)
  t550 = extract<23:16>(v4777)
  t551 = extract<15:8>(v4777)
  t552 = extract<63:56>(v4794)
  t553 = extract<55:48>(v4794)
  t554 = extract<47:40>(v4794)
  t555 = extract<39:32>(v4794)
  t556 = extract<31:24>(v4794)
  t557 = extract<23:16>(v4794)
  t558 = extract<15:8>(v4794)
  t559 = extract<63:56>(v4915)
  t560 = extract<55:48>(v4915)
  t561 = extract<47:40>(v4915)
  t562 = extract<39:32>(v4915)
  t563 = extract<31:24>(v4915)
  t564 = extract<23:16>(v4915)
  t565 = extract<15:8>(v4915)
  t566 = extract<63:56>(v5165)
  t567 = extract<55:48>(v5165)
  t568 = extract<47:40>(v5165)
  t569 = extract<39:32>(v5165)
  t570 = extract<31:24>(v5165)
  t571 = extract<23:16>(v5165)
  t572 = extract<15:8>(v5165)
  t573 = extract<63:56>(v5256)
  t574 = extract<55:48>(v5256)
  t575 = extract<47:40>(v5256)
  t576 = extract<39:32>(v5256)
  t577 = extract<31:24>(v5256)
  t578 = extract<23:16>(v5256)
  t579 = extract<15:8>(v5256)
  t580 = extract<63:56>(v5127)
  t581 = extract<55:48>(v5127)
  t582 = extract<47:40>(v5127)
  t583 = extract<39:32>(v5127)
  t584 = extract<31:24>(v5127)
  t585 = extract<23:16>(v5127)
  t586 = extract<15:8>(v5127)
  t587 = extract<63:56>(v5389)
  t588 = extract<55:48>(v5389)
  t589 = extract<47:40>(v5389)
  t590 = extract<39:32>(v5389)
  t591 = extract<31:24>(v5389)
  t592 = extract<23:16>(v5389)
  t593 = extract<15:8>(v5389)
  t594 = extract<63:56>(v5427)
  t595 = extract<55:48>(v5427)
  t596 = extract<47:40>(v5427)
  t597 = extract<39:32>(v5427)
  t598 = extract<31:24>(v5427)
  t599 = extract<23:16>(v5427)
  t600 = extract<15:8>(v5427)
  t601 = extract<63:56>(v4753)
  t602 = extract<55:48>(v4753)
  t603 = extract<47:40>(v4753)
  t604 = extract<39:32>(v4753)
  t605 = extract<31:24>(v4658)
  t606 = extract<23:16>(v4658)
  t607 = extract<15:8>(v4658)
  t608 = (extract<31:0>(v5535) & 0x1)
  t609 = extract<63:56>(v5578)
  t610 = extract<55:48>(v5578)
  t611 = extract<47:40>(v5578)
  t612 = extract<39:32>(v5578)
  t613 = extract<31:24>(v5577)
  t614 = extract<23:16>(v5577)
  t615 = extract<15:8>(v5577)
  t616 = extract<63:56>(v5910)
  t617 = extract<55:48>(v5910)
  t618 = extract<47:40>(v5910)
  t619 = extract<39:32>(v5910)
  t620 = extract<31:24>(v5910)
  t621 = extract<23:16>(v5910)
  t622 = extract<15:8>(v5910)
  t623 = extract<63:56>(v5992)
  t624 = extract<55:48>(v5992)
  t625 = extract<47:40>(v5992)
  t626 = extract<39:32>(v5992)
  t627 = extract<31:24>(v5992)
  t628 = extract<23:16>(v5992)
  t629 = extract<15:8>(v5992)
  t630 = extract<63:56>(v6027)
  t631 = extract<55:48>(v6027)
  t632 = extract<47:40>(v6027)
  t633 = extract<39:32>(v6027)
  t634 = extract<31:24>(v6027)
  t635 = extract<23:16>(v6027)
  t636 = extract<15:8>(v6027)
  t637 = extract<31:0>(v6048)
  t638 = (v6050 & 0x8ee44)
  t639 = (v6053 + v6053)
  t640 = extract<31:0>((v6048 + v6046))
  t641 = (v6070 & 0x3fffff)
  t642 = -(v6061)
  t643 = extract<31:0>((v6048 + v6084))
  t644 = (v6092 + 0x8ee44)
  t645 = (v6095 & 0x3fffff)
  t646 = (extract<31:0>(v6123) & 0x1732d6)
  t647 = (v6075 - 0x8ee44)
  t648 = (v6104 - v6075)
  t649 = extract<63:56>(v6174)
  t650 = extract<55:48>(v6174)
  t651 = extract<47:40>(v6174)
  t652 = extract<39:32>(v6174)
  t653 = extract<31:24>(v6174)
  t654 = extract<23:16>(v6174)
  t655 = extract<15:8>(v6174)
  t656 = (extract<31:0>(v6114) + extract<31:0>(v6153))
  t657 = extract<31:0>((v6188 + v6196))
  t658 = (v6198 & 0x3fffff)
  t659 = (v6198 - v6130)
  t660 = (v6211 - extract<31:0>(v6170))
  t661 = (0x3fffff & v6220)
  t662 = (extract<31:0>(v6262) & 0x629)
  t663 = (v6187 & 0x3fffff)
  t664 = (extract<31:0>(v6291) & extract<31:0>(v6153))
  t665 = (v6203 - 0x2b996b)
  t666 = (extract<31:0>(v6316) | v6293)
  t667 = (v6229 - v6203)
  t668 = (v6130 | extract<31:0>(v6170))
  t669 = -(v6360)
  t670 = (v6368 & 0x3fffff)
  t671 = (extract<31:0>(v6391) & extract<31:0>(v6170))
  t672 = (v6393 | extract<31:0>(v6341))
  t673 = (v6401 + v6269)
  t674 = (v6318 + extract<31:0>(v6253))
  t675 = (v6418 - v6409)
  t676 = (v6427 + 0x80314)
  t677 = extract<31:0>(v6650)
  t678 = (v6652 << 0x7)
  t679 = (v6655 ^ extract<31:0>(v6650))
  t680 = (v6663 >> 0x5)
  t681 = (v6690 ^ v6663)
  t682 = (v6714 << 0x13)
  t683 = (v6747 ^ v6714)
  t684 = (v6763 * 0xeb720cbd)
  t685 = extract<63:56>(v6869)
  t686 = extract<55:48>(v6869)
  t687 = extract<47:40>(v6869)
  t688 = extract<39:32>(v6869)
  t689 = extract<31:24>(v6869)
  t690 = extract<23:16>(v6869)
  t691 = extract<15:8>(v6869)
  t692 = extract<63:56>(v7336)
  t693 = extract<55:48>(v7336)
  t694 = extract<47:40>(v7336)
  t695 = extract<39:32>(v7336)
  t696 = extract<31:24>(v7336)
  t697 = extract<23:16>(v7336)
  t698 = extract<15:8>(v7336)
  t699 = extract<63:56>(v6755)
  t700 = extract<55:48>(v6755)
  t701 = extract<47:40>(v6755)
  t702 = extract<39:32>(v6755)
  t703 = extract<31:24>(v6755)
  t704 = extract<23:16>(v6755)
  t705 = extract<15:8>(v6755)
  t706 = extract<63:56>(v7178)
  t707 = extract<55:48>(v7178)
  t708 = extract<47:40>(v7178)
  t709 = extract<39:32>(v7178)
  t710 = extract<31:24>(v7178)
  t711 = extract<23:16>(v7178)
  t712 = extract<15:8>(v7178)
  t713 = extract<63:56>(v7701)
  t714 = extract<55:48>(v7701)
  t715 = extract<47:40>(v7701)
  t716 = extract<39:32>(v7701)
  t717 = extract<31:24>(v7701)
  t718 = extract<23:16>(v7701)
  t719 = extract<15:8>(v7701)
  t720 = extract<63:56>((v3329 + v7452))
  t721 = extract<55:48>((v3329 + v7452))
  t722 = extract<47:40>((v3329 + v7452))
  t723 = extract<39:32>((v3329 + v7452))
  t724 = extract<31:24>((v3329 + v7452))
  t725 = extract<23:16>((v3329 + v7452))
  t726 = extract<15:8>((v3329 + v7452))
  t727 = (((v7332 == 0) ? 0x1 : 0x0) & 0xda)
  t728 = zext<?>(v7947)
  t729 = extract<63:56>(v7968)
  t730 = extract<55:48>(v7968)
  t731 = extract<47:40>(v7968)
  t732 = extract<39:32>(v7968)
  t733 = extract<31:24>(v7968)
  t734 = extract<23:16>(v7968)
  t735 = extract<15:8>(v7968)
  t736 = extract<63:56>(v8022)
  t737 = extract<55:48>(v8022)
  t738 = extract<47:40>(v8022)
  t739 = extract<39:32>(v8022)
  t740 = extract<31:24>(v8022)
  t741 = extract<23:16>(v8022)
  t742 = extract<15:8>(v8022)
  t743 = extract<63:56>(v8072)
  t744 = extract<55:48>(v8072)
  t745 = extract<47:40>(v8072)
  t746 = extract<39:32>(v8072)
  t747 = extract<31:24>(v8072)
  t748 = extract<23:16>(v8072)
  t749 = extract<15:8>(v8072)
  t750 = extract<63:56>(v8085)
  t751 = extract<55:48>(v8085)
  t752 = extract<47:40>(v8085)
  t753 = extract<39:32>(v8085)
  t754 = extract<31:24>(v8085)
  t755 = extract<23:16>(v8085)
  t756 = extract<15:8>(v8085)
  t757 = extract<63:56>(v8142)
  t758 = extract<55:48>(v8142)
  t759 = extract<47:40>(v8142)
  t760 = extract<39:32>(v8142)
  t761 = extract<31:24>(v8142)
  t762 = extract<23:16>(v8142)
  t763 = extract<15:8>(v8142)
  t764 = extract<63:56>(v8189)
  t765 = extract<55:48>(v8189)
  t766 = extract<47:40>(v8189)
  t767 = extract<39:32>(v8189)
  t768 = extract<31:24>(v8189)
  t769 = extract<23:16>(v8189)
  t770 = extract<15:8>(v8189)
  t771 = extract<63:56>(v8363)
  t772 = extract<55:48>(v8363)
  t773 = extract<47:40>(v8363)
  t774 = extract<39:32>(v8363)
  t775 = extract<31:24>(v8363)
  t776 = extract<23:16>(v8363)
  t777 = extract<15:8>(v8363)
  t778 = extract<63:56>(v8371)
  t779 = extract<55:48>(v8371)
  t780 = extract<47:40>(v8371)
  t781 = extract<39:32>(v8371)
  t782 = extract<31:24>(v8371)
  t783 = extract<23:16>(v8371)
  t784 = extract<15:8>(v8371)
  t785 = extract<63:56>(v8403)
  t786 = extract<55:48>(v8403)
  t787 = extract<47:40>(v8403)
  t788 = extract<39:32>(v8403)
  t789 = extract<31:24>(v8403)
  t790 = extract<23:16>(v8403)
  t791 = extract<15:8>(v8403)
  t792 = extract<63:56>(v8401)
  t793 = extract<55:48>(v8401)
  t794 = extract<47:40>(v8401)
  t795 = extract<39:32>(v8401)
  t796 = extract<31:24>(v8401)
  t797 = extract<23:16>(v8401)
  t798 = extract<15:8>(v8401)
  t799 = extract<63:56>(v8357)
  t800 = extract<55:48>(v8357)
  t801 = extract<47:40>(v8357)
  t802 = extract<39:32>(v8357)
  t803 = extract<31:24>(v8357)
  t804 = extract<23:16>(v8357)
  t805 = extract<15:8>(v8357)
  t806 = extract<7:0>(v8597)
  t807 = (0x2 * extract<7:0>(v8597))
  t808 = (0x3 * extract<7:0>(v8597))
  t809 = (0x4 * extract<7:0>(v8597))
  t810 = (0x5 * extract<7:0>(v8597))
  t811 = (0x6 * extract<7:0>(v8597))
  t812 = (0x7 * extract<7:0>(v8597))
  t813 = (0x8 * extract<7:0>(v8597))
  t814 = (0x9 * extract<7:0>(v8597))
  t815 = (0xa * extract<7:0>(v8597))
  t816 = (0xb * extract<7:0>(v8597))
  t817 = (0xc * extract<7:0>(v8597))
  t818 = (0xd * extract<7:0>(v8597))
  t819 = (0xe * extract<7:0>(v8597))
  t820 = (0xf * extract<7:0>(v8597))
  t821 = (0x10 * extract<7:0>(v8597))
  t822 = (0x11 * extract<7:0>(v8597))
  t823 = (0x12 * extract<7:0>(v8597))
  t824 = (0x13 * extract<7:0>(v8597))
  t825 = (0x14 * extract<7:0>(v8597))
  t826 = (0x15 * extract<7:0>(v8597))
  t827 = (0x16 * extract<7:0>(v8597))
  t828 = (0x17 * extract<7:0>(v8597))
  t829 = (0x18 * extract<7:0>(v8597))
  t830 = (0x19 * extract<7:0>(v8597))
  t831 = (0x1a * extract<7:0>(v8597))
  t832 = (0x1b * extract<7:0>(v8597))
  t833 = (0x1c * extract<7:0>(v8597))
  t834 = (0x1d * extract<7:0>(v8597))
  t835 = (0x1e * extract<7:0>(v8597))
  t836 = (0x1f * extract<7:0>(v8597))
  t837 = (0x20 * extract<7:0>(v8597))
  t838 = (0x21 * extract<7:0>(v8597))
  t839 = (0x22 * extract<7:0>(v8597))
  t840 = (0x23 * extract<7:0>(v8597))
  t841 = (0x24 * extract<7:0>(v8597))
  t842 = (0x25 * extract<7:0>(v8597))
  t843 = (0x26 * extract<7:0>(v8597))
  t844 = (0x27 * extract<7:0>(v8597))
  t845 = (0x28 * extract<7:0>(v8597))
  t846 = (0x29 * extract<7:0>(v8597))
  t847 = (0x2a * extract<7:0>(v8597))
  t848 = (0x2b * extract<7:0>(v8597))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413b6f41: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b96192: mov rbp, rsp
    rbp = v2770;

    // 0x140b9619c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140b961a8: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140b961b0: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x140b961e5: mov rax, rcx
    rax = v2807;

    // 0x140b961f9: mov rcx, r13
    rcx = v2866;

    // 0x140b9620c: imul rsi, rdx
    rsi = v2886;

    // 0x140b96250: mov rdi, r8
    rdi = v2805;

    // 0x140b96253: xor rdi, r9
    rdi = v2985;

    // 0x140b9625a: mov rcx, rdi
    rcx = v2996;

    // 0x140b96261: mov rsi, rdi
    rsi = v2996;

    // 0x140b96278: mov r11, r8
    r11 = v2805;

    // 0x140b9627b: xor r11, r10
    r11 = v3032;

    // 0x140b96282: mov rcx, r11
    rcx = v3043;

    // 0x140b96289: mov rax, r11
    rax = v3043;

    // 0x140b962c3: mov r9, r8
    r9 = v2805;

    // 0x140b962ca: xor r9, rsi
    r9 = v3123;

    // 0x140b962d1: mov rcx, r9
    rcx = v3145;

    // 0x140b962d8: mov r11, r9
    r11 = v3145;

    // 0x140b96311: mov r11, r8
    r11 = v2805;

    // 0x140b96314: xor r11, r9
    r11 = v3232;

    // 0x140b9631b: mov rcx, r11
    rcx = v3243;

    // 0x140b96322: mov rbx, r11
    rbx = v3243;

    // 0x140b96353: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x140b96365: mov rbx, rdx
    rbx = v3329;

    // 0x140b96368: xor rbx, r11
    rbx = t1;

    // 0x140b9636b: imul rbx, r11
    rbx = t2;

    // 0x140b9636f: mov rcx, rbx
    rcx = v3342;

    // 0x140b96372: shr rcx, 0x3c
    rcx = t3;

    // 0x140b96376: mov r9, rbx
    r9 = v3342;

    // 0x140b96379: shr r9, 0x20
    r9 = t4;

    // 0x140b9637d: shr r9, cl
    r9 = t5;

    // 0x140b96391: mov rax, rdx
    rax = v3329;

    // 0x140b96394: xor rax, r14
    rax = t6;

    // 0x140b96397: imul rax, r14
    rax = t7;

    // 0x140b9639b: mov rcx, rax
    rcx = v3393;

    // 0x140b9639e: shr rcx, 0x3c
    rcx = t8;

    // 0x140b963a2: mov rsi, rax
    rsi = v3393;

    // 0x140b963a5: shr rsi, 0x20
    rsi = t9;

    // 0x140b963a9: shr rsi, cl
    rsi = t10;

    // 0x140b963ac: xor r9, rbx
    r9 = t11;

    // 0x140b963af: imul r9, r11
    r9 = t12;

    // 0x140b963b3: xor rsi, rax
    rsi = t13;

    // 0x140b963b6: imul rsi, r14
    rsi = t14;

    // 0x140b963ba: xor r9, rsi
    r9 = t15;

    // 0x140b963c7: xor r11, r9
    r11 = t16;

    // 0x140b963d8: mov rbx, rdx
    rbx = v3329;

    // 0x140b963db: xor rbx, r9
    rbx = t17;

    // 0x140b963de: imul rbx, r9
    rbx = t18;

    // 0x140b963e2: mov rcx, rbx
    rcx = v3482;

    // 0x140b963e5: shr rcx, 0x3c
    rcx = t19;

    // 0x140b963e9: mov r14, rbx
    r14 = v3482;

    // 0x140b963ec: shr r14, 0x20
    r14 = t20;

    // 0x140b963f0: shr r14, cl
    r14 = t21;

    // 0x140b963f3: xor r14, rbx
    r14 = t22;

    // 0x140b963f6: imul r14, r9
    r14 = t23;

    // 0x140b963fa: xor r14, rsi
    r14 = t24;

    // 0x140b9640e: xor rcx, r14
    rcx = t25;

    // 0x140b96411: mov rax, qword ptr [rbp - 0x20]
    rax = v2972;

    // 0x140b9641a: or rcx, r11
    rcx = t26;

    // 0x140b9641d: sete r9b
    r9 = t27;

    // 0x140b9642b: xor rdx, r11
    rdx = t28;

    // 0x140b9642e: imul rdx, r11
    rdx = t29;

    // 0x140b96432: mov rcx, rdx
    rcx = v3578;

    // 0x140b96435: shr rcx, 0x3c
    rcx = t30;

    // 0x140b96439: mov r12, rdx
    r12 = v3578;

    // 0x140b9643c: shr r12, 0x20
    r12 = t31;

    // 0x140b96440: shr r12, cl
    r12 = t32;

    // 0x140b96443: xor r12, rdx
    r12 = t33;

    // 0x140b96446: imul r12, r11
    r12 = t34;

    // 0x140b9644d: xor r12, rsi
    r12 = t35;

    // 0x140b96463: sete r11b
    r11 = t36;

    // 0x140b96475: or r10, qword ptr [rbp - 0x10]
    r10 = v3121;

    // 0x140b9647c: or r8, rdi
    r8 = v3327;

    // 0x140b96489: or r11, rcx
    r11 = v3687;

    // 0x140b96493: or r8, r11
    r8 = v3680;

    // 0x140b964a0: imul rcx, r8
    rcx = v3725;

    // 0x140b964b8: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2673;

    // 0x140b964bf: imul rax, qword ptr [rdi + 0x150]
    rax = v2403;

    // 0x140b964d8: imul rcx, r8
    rcx = v3769;

    // 0x140b964e9: imul rax, qword ptr [rdi + 0x158]
    rax = v2059;

    // 0x140b964f8: mov rax, qword ptr [rdi]
    rax = v2710;

    // 0x140b96502: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x140b9650a: mov rbx, qword ptr [rdi + 0x30]
    rbx = v2050;

    // 0x140b9651a: mov rax, qword ptr [rdi + 0x88]
    rax = v2058;

    // 0x140b96528: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x140b96536: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x140b96544: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x140b9654b: mov rsi, qword ptr [rdi + 0x50]
    rsi = v2054;

    // 0x140b96567: sub rdx, rax
    rdx = t37;

    // 0x140b96571: add rsi, rdx
    rsi = t38;

    // 0x140b96585: mov r9, rcx
    r9 = v3897;

    // 0x140b96595: imul rdx, rax
    rdx = t39;

    // 0x140b96599: mov rdi, rax
    rdi = v3891;

    // 0x140b965a3: lea r10, [rcx + rdx]
    r10 = v3952;

    // 0x140b965a7: and r10, rsi
    r10 = t40;

    // 0x140b965ae: mov r8, rdx
    r8 = v3952;

    // 0x140b965b1: shr r8, 0x29
    r8 = t41;

    // 0x140b965b8: adc ecx, r8d
    rcx = t42;

    // 0x140b965bb: shl rcx, 0x29
    rcx = t43;

    // 0x140b965bf: or rcx, r10
    rcx = t44;

    // 0x140b965c9: mov r9, r14
    r9 = v4025;

    // 0x140b965cc: sub r9, rcx
    r9 = t45;

    // 0x140b965cf: mov rax, qword ptr [rbp - 0x18]
    rax = v2851;

    // 0x140b965d3: imul r9, rax
    r9 = v4029;

    // 0x140b965e5: mov r15, qword ptr [rbp - 0x28]
    r15 = v2849;

    // 0x140b965fc: imul r10, rax
    r10 = v4066;

    // 0x140b96600: mov r13, rax
    r13 = v4037;

    // 0x140b96603: mov r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x140b9661b: mov r9, rax
    r9 = v4100;

    // 0x140b96621: add rdx, rax
    rdx = v3952;

    // 0x140b96624: and rdx, rsi
    rdx = t46;

    // 0x140b9662e: adc eax, r8d
    rax = t47;

    // 0x140b96631: shl rax, 0x29
    rax = t48;

    // 0x140b96635: or rax, rdx
    rax = t49;

    // 0x140b96642: imul r8, rbx
    r8 = t50;

    // 0x140b9664b: lea edx, [rcx + r8]
    rdx = t51;

    // 0x140b9664f: mov r10, r8
    r10 = v4166;

    // 0x140b96659: mov ebx, edx
    rbx = t51;

    // 0x140b9665b: sub edx, esi
    rdx = t51;

    // 0x140b9665d: sub edx, esi
    rdx = t51;

    // 0x140b9666b: and ebx, r8d
    rbx = t52;

    // 0x140b9666e: and edx, r8d
    rdx = t53;

    // 0x140b96671: mov r8, r14
    r8 = v4025;

    // 0x140b96674: sub r8, rax
    r8 = t54;

    // 0x140b96677: imul r8, r13
    r8 = v4242;

    // 0x140b9667e: shr r10d, 0x14
    r10 = t55;

    // 0x140b9668e: adc r10w, cx
    r10 = t56;

    // 0x140b96692: sub r10d, esi
    r10 = t57;

    // 0x140b96695: shl r10d, 0x14
    r10 = t58;

    // 0x140b96699: or r10d, edx
    r10 = t59;

    // 0x140b966a3: mov rsi, r11
    rsi = v4080;

    // 0x140b966c3: imul rdx, rdi
    rdx = t60;

    // 0x140b966d1: mov r12, rdx
    r12 = v4364;

    // 0x140b966d4: xor r12, rbx
    r12 = t61;

    // 0x140b966d7: imul r12, rbx
    r12 = t62;

    // 0x140b966db: mov rcx, r12
    rcx = v4379;

    // 0x140b966de: shr rcx, 0x3c
    rcx = t63;

    // 0x140b966e2: mov r9, r12
    r9 = v4379;

    // 0x140b966e5: shr r9, 0x20
    r9 = t64;

    // 0x140b966e9: shr r9, cl
    r9 = t65;

    // 0x140b966f9: xor r9, r12
    r9 = t66;

    // 0x140b966fc: imul r9, rbx
    r9 = t67;

    // 0x140b9670a: mov r12, rdx
    r12 = v4364;

    // 0x140b9670d: xor r12, rbx
    r12 = t68;

    // 0x140b96710: imul r12, rbx
    r12 = t69;

    // 0x140b96714: mov rcx, r12
    rcx = v4440;

    // 0x140b96717: shr rcx, 0x3c
    rcx = t70;

    // 0x140b9671b: mov r11, r12
    r11 = v4440;

    // 0x140b9671e: shr r11, 0x20
    r11 = t71;

    // 0x140b96722: shr r11, cl
    r11 = t72;

    // 0x140b96725: xor r11, r12
    r11 = t73;

    // 0x140b96728: imul r11, rbx
    r11 = t74;

    // 0x140b9672c: xor r9, r11
    r9 = t75;

    // 0x140b96739: xor r12, r9
    r12 = t76;

    // 0x140b96746: mov r14, rdx
    r14 = v4364;

    // 0x140b96749: xor r14, r9
    r14 = t77;

    // 0x140b9674c: imul r14, r9
    r14 = t78;

    // 0x140b96750: mov rcx, r14
    rcx = v4507;

    // 0x140b96753: shr rcx, 0x3c
    rcx = t79;

    // 0x140b96757: mov rbx, r14
    rbx = v4507;

    // 0x140b9675a: shr rbx, 0x20
    rbx = t80;

    // 0x140b9675e: shr rbx, cl
    rbx = t81;

    // 0x140b96761: xor rbx, r14
    rbx = t82;

    // 0x140b96764: imul rbx, r9
    rbx = t83;

    // 0x140b96768: xor rbx, r11
    rbx = t84;

    // 0x140b96775: xor rcx, rbx
    rcx = t85;

    // 0x140b9677a: or rcx, r12
    rcx = t86;

    // 0x140b9677d: sete bl
    rbx = t87;

    // 0x140b9678a: mov r14, rdx
    r14 = v4364;

    // 0x140b9678d: xor r14, r9
    r14 = t88;

    // 0x140b96790: imul r14, r9
    r14 = t89;

    // 0x140b96794: mov rcx, r14
    rcx = v4590;

    // 0x140b96797: shr rcx, 0x3c
    rcx = t90;

    // 0x140b9679b: mov r12, r14
    r12 = v4590;

    // 0x140b9679e: shr r12, 0x20
    r12 = t91;

    // 0x140b967a2: shr r12, cl
    r12 = t92;

    // 0x140b967a9: xor r12, r14
    r12 = t93;

    // 0x140b967ac: imul r12, r9
    r12 = t94;

    // 0x140b967b0: xor r12, r11
    r12 = t95;

    // 0x140b967c5: sete al
    rax = t96;

    // 0x140b967c8: and eax, ebx
    rax = t97;

    // 0x140b967ca: mov r10, rax
    r10 = v4659;

    // 0x140b967ea: imul rax, r10
    rax = t98;

    // 0x140b967fb: mov rbx, r15
    rbx = v4047;

    // 0x140b96801: sub r8, rax
    r8 = t99;

    // 0x140b9680e: add rcx, r8
    rcx = t100;

    // 0x140b96811: mov r8, rdi
    r8 = v4410;

    // 0x140b96814: imul r8, r10
    r8 = t101;

    // 0x140b9681f: mov r15, r10
    r15 = v4666;

    // 0x140b96833: mov rdi, r9
    rdi = v4759;

    // 0x140b96836: sub rdi, r8
    rdi = t102;

    // 0x140b96839: imul rdi, r13
    rdi = v4769;

    // 0x140b9684e: imul rdi, qword ptr [rbp - 0x10]
    rdi = t103;

    // 0x140b9685a: imul rcx, r13
    rcx = v4728;

    // 0x140b9686b: mov rdi, rbx
    rdi = v4708;

    // 0x140b96885: sub r8, rax
    r8 = t104;

    // 0x140b96888: add rax, rcx
    rax = t105;

    // 0x140b9688b: sub r8, rcx
    r8 = t106;

    // 0x140b96898: add rcx, r8
    rcx = t107;

    // 0x140b9689b: mov rsi, r9
    rsi = v4759;

    // 0x140b9689e: sub rsi, rax
    rsi = t108;

    // 0x140b968a1: add rax, rbp
    rax = t109;

    // 0x140b968a4: add rax, -0x98
    rax = t110;

    // 0x140b968aa: imul rcx, r10
    rcx = v4877;

    // 0x140b968ae: add rax, rcx
    rax = t111;

    // 0x140b968b8: sub rsi, rcx
    rsi = t112;

    // 0x140b968c7: mov rax, qword ptr [rbp - 0xb8]
    rax = v3865;

    // 0x140b968ce: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x140b968d2: sub rax, r8
    rax = v4957;

    // 0x140b96902: imul rsi, r13
    rsi = v4988;

    // 0x140b96916: add rsi, r8
    rsi = v5013;

    // 0x140b96919: imul rax, r10
    rax = v5027;

    // 0x140b96931: xor rdx, rax
    rdx = t113;

    // 0x140b96934: imul rdx, rax
    rdx = t114;

    // 0x140b96938: mov rcx, rdx
    rcx = v5075;

    // 0x140b9693b: shr rcx, 0x3c
    rcx = t115;

    // 0x140b9693f: mov rsi, rdx
    rsi = v5075;

    // 0x140b96942: shr rsi, 0x20
    rsi = t116;

    // 0x140b96946: shr rsi, cl
    rsi = t117;

    // 0x140b96949: xor rsi, rdx
    rsi = t118;

    // 0x140b9694c: imul rsi, rax
    rsi = t119;

    // 0x140b96950: mov r8, rsi
    r8 = v5111;

    // 0x140b9695d: imul rax, qword ptr [rbp - 0xb0]
    rax = t120;

    // 0x140b9696f: mov rsi, rax
    rsi = v5119;

    // 0x140b96972: mov r9, rax
    r9 = v5119;

    // 0x140b96975: xor rsi, rdx
    rsi = t121;

    // 0x140b96978: imul rsi, rdx
    rsi = t122;

    // 0x140b9697c: mov rcx, rsi
    rcx = v5136;

    // 0x140b9697f: shr rcx, 0x3c
    rcx = t123;

    // 0x140b96983: mov rax, rsi
    rax = v5136;

    // 0x140b96986: shr rax, 0x20
    rax = t124;

    // 0x140b9698a: shr rax, cl
    rax = t125;

    // 0x140b9698d: xor r8, r11
    r8 = t126;

    // 0x140b96990: mov rbx, r8
    rbx = v5165;

    // 0x140b9699a: xor rax, rsi
    rax = t127;

    // 0x140b9699d: imul rax, rdx
    rax = t128;

    // 0x140b969ab: mov r8, r9
    r8 = v5127;

    // 0x140b969ae: xor r8, rsi
    r8 = t129;

    // 0x140b969b1: imul r8, rsi
    r8 = t130;

    // 0x140b969b5: mov rcx, r8
    rcx = v5207;

    // 0x140b969b8: shr rcx, 0x3c
    rcx = t131;

    // 0x140b969bc: mov rdx, r8
    rdx = v5207;

    // 0x140b969bf: shr rdx, 0x20
    rdx = t132;

    // 0x140b969c3: shr rdx, cl
    rdx = t133;

    // 0x140b969c6: xor rdx, r8
    rdx = t134;

    // 0x140b969c9: imul rdx, rsi
    rdx = t135;

    // 0x140b969cd: xor rax, rdx
    rax = t136;

    // 0x140b969da: xor rcx, rax
    rcx = t137;

    // 0x140b969dd: mov r12, rcx
    r12 = v5256;

    // 0x140b969f1: mov rsi, r9
    rsi = v5127;

    // 0x140b969f4: xor rsi, rax
    rsi = t138;

    // 0x140b969f7: imul rsi, rax
    rsi = t139;

    // 0x140b969fb: mov rcx, rsi
    rcx = v5287;

    // 0x140b969fe: shr rcx, 0x3c
    rcx = t140;

    // 0x140b96a02: mov r8, rsi
    r8 = v5287;

    // 0x140b96a05: shr r8, 0x20
    r8 = t141;

    // 0x140b96a09: shr r8, cl
    r8 = t142;

    // 0x140b96a0c: xor r8, rsi
    r8 = t143;

    // 0x140b96a0f: imul r8, rax
    r8 = t144;

    // 0x140b96a13: xor r8, rdx
    r8 = t145;

    // 0x140b96a20: mov rsi, r9
    rsi = v5127;

    // 0x140b96a23: mov r14, r9
    r14 = v5127;

    // 0x140b96a2d: xor rsi, rax
    rsi = t146;

    // 0x140b96a30: imul rsi, rax
    rsi = t147;

    // 0x140b96a34: mov rcx, rsi
    rcx = v5358;

    // 0x140b96a37: shr rcx, 0x3c
    rcx = t148;

    // 0x140b96a3b: mov r9, rsi
    r9 = v5358;

    // 0x140b96a3e: shr r9, 0x20
    r9 = t149;

    // 0x140b96a42: shr r9, cl
    r9 = t150;

    // 0x140b96a4f: xor rcx, r8
    rcx = t151;

    // 0x140b96a59: xor r9, rsi
    r9 = t152;

    // 0x140b96a5c: imul r9, rax
    r9 = t153;

    // 0x140b96a60: xor r9, rdx
    r9 = t154;

    // 0x140b96a6d: xor rax, r9
    rax = t155;

    // 0x140b96a70: mov rsi, rax
    rsi = v5427;

    // 0x140b96a84: add r11, rbx
    r11 = t156;

    // 0x140b96a87: imul r11, r15
    r11 = t157;

    // 0x140b96a8b: mov rbx, r15
    rbx = v4753;

    // 0x140b96aa2: sub r8, r11
    r8 = t158;

    // 0x140b96aac: imul r8, rax
    r8 = v5485;

    // 0x140b96ab0: mov rax, rcx
    rax = v5389;

    // 0x140b96ab3: or rax, r12
    rax = t159;

    // 0x140b96ab8: or rax, rsi
    rax = t160;

    // 0x140b96abb: sete cl
    rcx = t161;

    // 0x140b96abe: mov r15, rcx
    r15 = v5533;

    // 0x140b96acb: mov rsi, r14
    rsi = v5338;

    // 0x140b96ace: xor rsi, rax
    rsi = t162;

    // 0x140b96ad1: imul rsi, rax
    rsi = t163;

    // 0x140b96ad5: mov rcx, rsi
    rcx = v5548;

    // 0x140b96ad8: shr rcx, 0x3c
    rcx = t164;

    // 0x140b96adc: mov r9, rsi
    r9 = v5548;

    // 0x140b96adf: shr r9, 0x20
    r9 = t165;

    // 0x140b96ae3: shr r9, cl
    r9 = t166;

    // 0x140b96ae6: and r15d, r13d
    r15 = t167;

    // 0x140b96aed: xor r9, rsi
    r9 = t168;

    // 0x140b96af0: imul r9, rax
    r9 = t169;

    // 0x140b96af4: xor r9, rdx
    r9 = t170;

    // 0x140b96af7: add r8, r11
    r8 = t171;

    // 0x140b96afa: sub r9, r8
    r9 = t172;

    // 0x140b96b07: add r14, r9
    r14 = t173;

    // 0x140b96b0a: imul r14, r15
    r14 = t174;

    // 0x140b96b0e: add r14, r8
    r14 = t175;

    // 0x140b96b20: sub r13, r14
    r13 = t176;

    // 0x140b96b2a: imul r13, rax
    r13 = v5663;

    // 0x140b96b2e: mov rax, qword ptr [rbp - 0x58]
    rax = v3212;

    // 0x140b96b3d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4738;

    // 0x140b96b44: lea rdx, [rcx + rax]
    rdx = t177;

    // 0x140b96b58: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x140b96b5c: xor rdi, rsi
    rdi = v5712;

    // 0x140b96b63: mov rcx, rdi
    rcx = v5723;

    // 0x140b96b6a: mov r8, rdi
    r8 = v5723;

    // 0x140b96b77: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3314;

    // 0x140b96b90: mov rax, r8
    rax = v5785;

    // 0x140b96b93: sub rax, r14
    rax = t178;

    // 0x140b96b96: sub rax, r13
    rax = t179;

    // 0x140b96ba3: add rdi, rax
    rdi = t180;

    // 0x140b96baa: lea rsi, [rdi + r13]
    rsi = v5684;

    // 0x140b96bae: add rsi, r14
    rsi = t181;

    // 0x140b96bbb: sub rax, rsi
    rax = t182;

    // 0x140b96bd0: mov r9, qword ptr [rbp - 0x50]
    r9 = v3329;

    // 0x140b96bd4: xor r9, r8
    r9 = t183;

    // 0x140b96bd7: imul r9, r8
    r9 = t184;

    // 0x140b96bdb: mov rcx, r9
    rcx = v5870;

    // 0x140b96bde: shr rcx, 0x3c
    rcx = t185;

    // 0x140b96be2: mov r10, r9
    r10 = v5870;

    // 0x140b96be5: shr r10, 0x20
    r10 = t186;

    // 0x140b96be9: shr r10, cl
    r10 = t187;

    // 0x140b96bec: xor r10, r9
    r10 = t188;

    // 0x140b96bef: imul r10, r8
    r10 = t189;

    // 0x140b96bf3: xor r10, qword ptr [rbp - 0x128]
    r10 = t190;

    // 0x140b96bfe: mov rcx, r10
    rcx = v5910;

    // 0x140b96c01: sub rcx, r14
    rcx = t191;

    // 0x140b96c04: sub rcx, r13
    rcx = t192;

    // 0x140b96c07: sub rcx, rdi
    rcx = v5938;

    // 0x140b96c0a: add rsi, qword ptr [rbp - 0x90]
    rsi = t193;

    // 0x140b96c11: add rsi, rax
    rsi = v5954;

    // 0x140b96c14: sub rcx, rax
    rcx = v5946;

    // 0x140b96c21: add rax, rcx
    rax = t194;

    // 0x140b96c2c: add rax, rsi
    rax = v5962;

    // 0x140b96c3d: mov rax, qword ptr [rbp - 0x10]
    rax = v3813;

    // 0x140b96c41: sub r12, rax
    r12 = t195;

    // 0x140b96c44: imul r12, rbx
    r12 = t196;

    // 0x140b96c48: add rax, r12
    rax = t197;

    // 0x140b96c54: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3878;

    // 0x140b96c5b: mov ecx, ebx
    rcx = t198;

    // 0x140b96c5d: and ecx, eax
    rcx = t199;

    // 0x140b96c5f: add ecx, ecx
    rcx = t200;

    // 0x140b96c61: lea r9d, [rbx + rax]
    r9 = t201;

    // 0x140b96c6a: and r9d, edi
    r9 = t202;

    // 0x140b96c6d: neg ecx
    rcx = t203;

    // 0x140b96c6f: lea r8d, [rbx + rcx]
    r8 = t204;

    // 0x140b96c73: add r8d, 0x8ee44
    r8 = t205;

    // 0x140b96c7a: and r8d, edi
    r8 = t206;

    // 0x140b96c7d: mov r14, rbx
    r14 = v6048;

    // 0x140b96c80: shr r14, 0x16
    r14 = t207;

    // 0x140b96c84: mov r10, rbx
    r10 = v6048;

    // 0x140b96c87: shr r10, 0x15
    r10 = t208;

    // 0x140b96c8b: and r10d, 0x1732d6
    r10 = t209;

    // 0x140b96c98: setb r15b
    r15 = t210;

    // 0x140b96ca2: seta r11b
    r11 = t211;

    // 0x140b96ca6: mov rax, qword ptr [rbp - 0xe8]
    rax = v4777;

    // 0x140b96cad: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4794;

    // 0x140b96cb8: add r14d, r15d
    r14 = t212;

    // 0x140b96cc1: lea eax, [r14 + r9]
    rax = t213;

    // 0x140b96cc5: mov esi, eax
    rsi = t213;

    // 0x140b96cc7: and esi, edi
    rsi = t214;

    // 0x140b96cc9: sub eax, r10d
    rax = t215;

    // 0x140b96ccc: sub eax, r11d
    rax = t216;

    // 0x140b96ccf: and edi, eax
    rdi = t217;

    // 0x140b96cd1: shl rax, 0x16
    rax = t218;

    // 0x140b96cd5: or r8, rax
    r8 = t219;

    // 0x140b96cd8: mov r13, rbx
    r13 = v6048;

    // 0x140b96cdb: shr r13, 0x2c
    r13 = t220;

    // 0x140b96cdf: mov rcx, rbx
    rcx = v6048;

    // 0x140b96ce2: shr rcx, 0x2b
    rcx = t221;

    // 0x140b96ce6: and ecx, 0x629
    rcx = t222;

    // 0x140b96cf5: sete al
    rax = t223;

    // 0x140b96cf8: and eax, r15d
    rax = t224;

    // 0x140b96d00: setb dl
    rdx = t225;

    // 0x140b96d03: or edx, eax
    rdx = t226;

    // 0x140b96d09: seta al
    rax = t227;

    // 0x140b96d0c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4915;

    // 0x140b96d13: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4942;

    // 0x140b96d1a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5047;

    // 0x140b96d25: or r10d, r11d
    r10 = t228;

    // 0x140b96d28: neg r10d
    r10 = t229;

    // 0x140b96d34: sete sil
    rsi = t230;

    // 0x140b96d38: and esi, r11d
    rsi = t231;

    // 0x140b96d3b: or esi, eax
    rsi = t232;

    // 0x140b96d3d: add esi, ecx
    rsi = t233;

    // 0x140b96d3f: add edx, r13d
    rdx = t234;

    // 0x140b96d42: sub edx, esi
    rdx = t235;

    // 0x140b96d4e: and rsi, r8
    rsi = t236;

    // 0x140b96d51: add edx, 0x80314
    rdx = t237;

    // 0x140b96d57: shl rdx, 0x2c
    rdx = t238;

    // 0x140b96d5b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6027;

    // 0x140b96d5f: sub rsi, rdi
    rsi = t239;

    // 0x140b96d62: add rsi, rdx
    rsi = t240;

    // 0x140b96d6f: mov r15, qword ptr [rbp - 0x28]
    r15 = v2849;

    // 0x140b96d83: xor rcx, rbx
    rcx = t241;

    // 0x140b96d86: mov r10, qword ptr [rbp - 0x30]
    r10 = v5493;

    // 0x140b96d8a: imul rsi, r10
    rsi = v6471;

    // 0x140b96d98: imul rdx, rcx
    rdx = t242;

    // 0x140b96d9c: sub rcx, rdi
    rcx = t243;

    // 0x140b96d9f: sub rdx, rdi
    rdx = t244;

    // 0x140b96da2: lea rax, [rdi + rsi]
    rax = t245;

    // 0x140b96da6: add r12, rsi
    r12 = t246;

    // 0x140b96da9: sub rcx, rsi
    rcx = t247;

    // 0x140b96dac: sub rdx, rsi
    rdx = t248;

    // 0x140b96daf: neg r12
    r12 = t249;

    // 0x140b96db2: mov rsi, r12
    rsi = v6561;

    // 0x140b96db5: mov r9, qword ptr [rbp - 0x18]
    r9 = v5578;

    // 0x140b96db9: imul rsi, r9
    rsi = t250;

    // 0x140b96dbd: sub rcx, rsi
    rcx = t251;

    // 0x140b96dc0: imul rcx, qword ptr [rbp - 0x20]
    rcx = v6577;

    // 0x140b96dc5: sub rdx, rsi
    rdx = t252;

    // 0x140b96dc8: add rsi, rcx
    rsi = t253;

    // 0x140b96dcb: sub rdx, rcx
    rdx = t254;

    // 0x140b96dce: add rax, rsi
    rax = t255;

    // 0x140b96dd1: sub r12, rsi
    r12 = t256;

    // 0x140b96de2: mov r8, qword ptr [rbp - 0x130]
    r8 = v4166;

    // 0x140b96de9: mov esi, r8d
    rsi = t257;

    // 0x140b96dec: shl esi, cl
    rsi = t258;

    // 0x140b96dee: xor esi, r8d
    rsi = t259;

    // 0x140b96dfa: mov edi, esi
    rdi = t259;

    // 0x140b96dfc: shr edi, cl
    rdi = t260;

    // 0x140b96dfe: add rax, rdx
    rax = v6613;

    // 0x140b96e01: sub r12, rdx
    r12 = v6621;

    // 0x140b96e04: xor edi, esi
    rdi = t261;

    // 0x140b96e06: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3700;

    // 0x140b96e1a: mov edx, edi
    rdx = t261;

    // 0x140b96e1c: shl edx, cl
    rdx = t262;

    // 0x140b96e1e: add r12, rax
    r12 = v6698;

    // 0x140b96e21: xor edx, edi
    rdx = t263;

    // 0x140b96e30: imul edx, eax
    rdx = t264;

    // 0x140b96e3d: imul r14, rdx
    r14 = t265;

    // 0x140b96e4b: imul rsi, rdx
    rsi = t266;

    // 0x140b96e4f: mov rax, r8
    rax = v6650;

    // 0x140b96e52: add rax, rsi
    rax = t267;

    // 0x140b96e55: imul rax, qword ptr [rbp - 0x78]
    rax = t268;

    // 0x140b96e5a: add r14, rax
    r14 = t269;

    // 0x140b96e5d: sub rsi, rax
    rsi = t270;

    // 0x140b96e60: mov r8, qword ptr [rbp - 0x40]
    r8 = v2805;

    // 0x140b96e64: mov rcx, r8
    rcx = v6835;

    // 0x140b96e75: mov rax, rcx
    rax = v6839;

    // 0x140b96e7b: mov rbx, rax
    rbx = v6850;

    // 0x140b96e86: or r9, r10
    r9 = t271;

    // 0x140b96e8d: mov r13, qword ptr [rbp - 0x68]
    r13 = v3826;

    // 0x140b96e91: add r13, rsi
    r13 = t272;

    // 0x140b96e94: mov rcx, r13
    rcx = v6889;

    // 0x140b96e97: imul rcx, r9
    rcx = t273;

    // 0x140b96eb5: add rax, rbx
    rax = v6855;

    // 0x140b96ec4: lea r10, [rax + rdi]
    r10 = v6935;

    // 0x140b96ed5: add rdi, rdi
    rdi = v6941;

    // 0x140b96ed8: mov r8, r10
    r8 = v6937;

    // 0x140b96edb: sub r10, rdi
    r10 = v6937;

    // 0x140b96ede: mov rdi, rax
    rdi = v6919;

    // 0x140b96ef4: mov r9, rax
    r9 = v6919;

    // 0x140b96f21: sub rsi, rcx
    rsi = t274;

    // 0x140b96f32: add rdx, rsi
    rdx = t275;

    // 0x140b96f35: add rax, rsi
    rax = t276;

    // 0x140b96f38: mov r9, qword ptr [rbp - 0x20]
    r9 = v5671;

    // 0x140b96f3c: imul rdx, r9
    rdx = v7096;

    // 0x140b96f40: add rcx, rdx
    rcx = t277;

    // 0x140b96f43: sub rax, rdx
    rax = t278;

    // 0x140b96f46: add r14, rcx
    r14 = t279;

    // 0x140b96f49: mov rdi, r13
    rdi = v6889;

    // 0x140b96f4c: sub rdi, rcx
    rdi = t280;

    // 0x140b96f4f: mov r10, qword ptr [rbp - 0x48]
    r10 = v5756;

    // 0x140b96f57: add r14, rax
    r14 = v7134;

    // 0x140b96f5a: sub rdi, rax
    rdi = v7144;

    // 0x140b96f61: add rdi, r14
    rdi = v7158;

    // 0x140b96f7b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x140b96f85: mov rax, rbx
    rax = v7207;

    // 0x140b96f88: mov r8, qword ptr [rbp - 0x70]
    r8 = v3839;

    // 0x140b96f8f: imul rax, r9
    rax = v7219;

    // 0x140b96fb8: add rdx, rax
    rdx = v7227;

    // 0x140b96fc5: add rdx, r8
    rdx = v7275;

    // 0x140b96fc8: mov rax, qword ptr [rbp - 0x100]
    rax = v5427;

    // 0x140b96fcf: or rax, qword ptr [rbp - 0x108]
    rax = t281;

    // 0x140b96fe1: or rax, qword ptr [rbp - 0x110]
    rax = t282;

    // 0x140b96fe8: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x140b96fef: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5992;

    // 0x140b97031: mov rax, qword ptr [rbp - 0x50]
    rax = v3329;

    // 0x140b97035: sub rcx, rax
    rcx = t283;

    // 0x140b97038: imul rcx, r9
    rcx = v7420;

    // 0x140b9703c: sub rsi, rax
    rsi = t284;

    // 0x140b9703f: sub rsi, rcx
    rsi = t285;

    // 0x140b97046: add rsi, rcx
    rsi = v7428;

    // 0x140b97056: sub rax, qword ptr [rbp - 0xa8]
    rax = t286;

    // 0x140b97067: add r9, rax
    r9 = t287;

    // 0x140b9706a: mov r12, qword ptr [rbp - 0x78]
    r12 = v4753;

    // 0x140b9706e: imul r9, r12
    r9 = t288;

    // 0x140b97072: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3920;

    // 0x140b97079: sub rdx, r9
    rdx = t289;

    // 0x140b9707c: imul rdx, qword ptr [rbp - 0x30]
    rdx = v7495;

    // 0x140b970a8: mov r8, qword ptr [rbp - 0x150]
    r8 = v3901;

    // 0x140b970af: add rbx, r8
    rbx = t290;

    // 0x140b970b2: add rdi, r8
    rdi = t291;

    // 0x140b970b5: sub rbx, r9
    rbx = t292;

    // 0x140b970b8: sub rdi, r9
    rdi = t293;

    // 0x140b970bb: lea r14, [r9 + rdx]
    r14 = t294;

    // 0x140b970bf: sub rbx, rdx
    rbx = t295;

    // 0x140b970c2: sub rdi, rdx
    rdi = t296;

    // 0x140b970cf: add r9, qword ptr [rbp - 0x138]
    r9 = t297;

    // 0x140b970d6: mov r8, r12
    r8 = v7487;

    // 0x140b970d9: imul r9, r12
    r9 = t298;

    // 0x140b970dd: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5785;

    // 0x140b970e1: sub rcx, r9
    rcx = t299;

    // 0x140b970ee: add r15, rcx
    r15 = t300;

    // 0x140b970f9: sub rax, r9
    rax = t301;

    // 0x140b970fc: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3800;

    // 0x140b97103: add rdx, r15
    rdx = v7657;

    // 0x140b97106: sub rax, rdx
    rax = t302;

    // 0x140b97113: add r11, rax
    r11 = t303;

    // 0x140b97120: imul r12, r8
    r12 = t304;

    // 0x140b9712e: add rax, r12
    rax = t305;

    // 0x140b97131: imul rax, qword ptr [rbp - 0x10]
    rax = t306;

    // 0x140b9713a: sub r12, rax
    r12 = t307;

    // 0x140b97147: add r15, r12
    r15 = t308;

    // 0x140b9714a: mov r13, qword ptr [rbp - 0x20]
    r13 = v5671;

    // 0x140b9714e: imul r15, r13
    r15 = v7726;

    // 0x140b97152: sub r12, r15
    r12 = t309;

    // 0x140b9715f: add r8, r12
    r8 = t310;

    // 0x140b97166: sub r12, r8
    r12 = v7740;

    // 0x140b97173: add rdx, r12
    rdx = t311;

    // 0x140b9717a: neg rsi
    rsi = t312;

    // 0x140b9717d: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3700;

    // 0x140b97192: sub rax, r14
    rax = t313;

    // 0x140b97195: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5578;

    // 0x140b97199: imul rcx, rax
    rcx = t314;

    // 0x140b9719d: sub rbx, rcx
    rbx = t315;

    // 0x140b971a0: imul rbx, r13
    rbx = v7827;

    // 0x140b971a4: sub rdi, rcx
    rdi = t316;

    // 0x140b971a7: sub rdi, rbx
    rdi = t317;

    // 0x140b971ae: sub rax, rcx
    rax = t318;

    // 0x140b971b1: sub rax, rbx
    rax = t319;

    // 0x140b971b4: sub rax, rdi
    rax = v7867;

    // 0x140b971cb: or r12, r13
    r12 = v7734;

    // 0x140b971ce: or r12, r10
    r12 = v7917;

    // 0x140b971d1: mov al, byte ptr [rbp - 0x68]
    rax = t320;

    // 0x140b971d4: or al, byte ptr [rbp - 1]
    rax = t320;

    // 0x140b971d7: and al, byte ptr [rbp - 0x70]
    rax = t321;

    // 0x140b971da: movzx r10d, al
    r10 = t322;

    // 0x140b971de: or r12, r10
    r12 = t323;

    // 0x140b971eb: imul r10, qword ptr [rbp - 0xb0]
    r10 = t324;

    // 0x140b971f3: imul r10, r12
    r10 = t325;

    // 0x140b971f7: add r10, qword ptr [rbp - 0x140]
    r10 = t326;

    // 0x140b971fe: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x140b97216: mov r12, qword ptr [rbp - 0x158]
    r12 = v3718;

    // 0x140b9721d: imul r10, r12
    r10 = v7989;

    // 0x140b9722e: imul r11, qword ptr [rbp - 0x80]
    r11 = v2792;

    // 0x140b9723a: add rsi, qword ptr [rbp - 0x50]
    rsi = t327;

    // 0x140b9724f: imul rsi, r12
    rsi = v8041;

    // 0x140b9726c: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3754;

    // 0x140b9727a: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3785;

    // 0x140b97288: mov r12, rax
    r12 = v7976;

    // 0x140b9728b: add r14, qword ptr [rbp - 0xa8]
    r14 = t328;

    // 0x140b97292: add r14, rcx
    r14 = t329;

    // 0x140b97295: add r14, rbx
    r14 = t330;

    // 0x140b97298: add r14, rdi
    r14 = v8116;

    // 0x140b972a5: add rcx, r14
    rcx = t331;

    // 0x140b972a8: add rcx, qword ptr [rbp - 0x30]
    rcx = v8134;

    // 0x140b972b3: mov r10, qword ptr [rbp - 0x90]
    r10 = v3800;

    // 0x140b972ba: add r9, r10
    r9 = t332;

    // 0x140b972bd: add r9, qword ptr [rbp - 0x28]
    r9 = v8163;

    // 0x140b972cb: add rcx, r9
    rcx = t333;

    // 0x140b972ce: add rcx, qword ptr [rbp - 0x18]
    rcx = v8181;

    // 0x140b972e3: add rcx, qword ptr [rbp - 0x60]
    rcx = t334;

    // 0x140b972ef: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3865;

    // 0x140b97306: add r10, rcx
    r10 = v8234;

    // 0x140b9731a: imul rcx, qword ptr [rbp - 0x78]
    rcx = t335;

    // 0x140b9731f: add rcx, rdi
    rcx = t336;

    // 0x140b97322: add rcx, qword ptr [rbp - 0x10]
    rcx = t337;

    // 0x140b97326: add rcx, r15
    rcx = t338;

    // 0x140b97329: add rcx, r8
    rcx = v8283;

    // 0x140b9732c: add rcx, rdx
    rcx = v8291;

    // 0x140b9732f: add rcx, qword ptr [rbp - 0x38]
    rcx = t339;

    // 0x140b97333: lea rax, [rsi + rcx]
    rax = t340;

    // 0x140b97337: add rax, 0x1edc5
    rax = t341;

    // 0x140b97344: pop rbp
    rbp = v2057;

    // 0x1403efdf3: mov rsp, r12
    rsp = v8098;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6755;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7178;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7295;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7968;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8022;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8057;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8072;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8085;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8142;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023595: mov rsi, rdx
    rsi = v8407;

    // 0x140023598: mov rax, rcx
    rax = v8351;

    // 0x1400235a5: mov r10, rcx
    r10 = v8351;

    // 0x1400235a8: imul r10, rdx
    r10 = t342;

    // 0x1400235ac: mov rbx, r10
    rbx = v8493;

    // 0x1400235af: shr rbx, 0x20
    rbx = t343;

    // 0x1400235b3: mov rcx, r10
    rcx = v8493;

    // 0x1400235b6: shr rcx, 0x3c
    rcx = t344;

    // 0x1400235ba: shr rbx, cl
    rbx = t345;

    // 0x1400235c7: xor rbx, r10
    rbx = t346;

    // 0x1400235ca: imul rbx, rdx
    rbx = t347;

    // 0x1400235ce: xor rbx, rax
    rbx = t348;

    // 0x1400235d1: shl rsi, 0x24
    rsi = t349;

    // 0x1400235d5: or rsi, r9
    rsi = t350;

    // 0x1400235db: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400235ee: imul rdx, rbx
    rdx = t351;

    // 0x1400235fc: xor rdi, rax
    rdi = t352;

    // 0x1400235ff: xor rdi, rdx
    rdi = t353;

    // 0x140023602: imul rbx, rcx
    rbx = t354;

    // 0x14002360d: sub rax, rbx
    rax = t355;

    // 0x140023610: mov rcx, rdi
    rcx = v8584;

    // 0x140023613: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t356;
    *(uint8_t*)0x7fff001fee4e = t357;
    *(uint8_t*)0x7fff001fee4d = t358;
    *(uint8_t*)0x7fff001fee4c = t359;
    *(uint8_t*)0x7fff001fee4b = t360;
    *(uint8_t*)0x7fff001fee4a = t361;
    *(uint8_t*)0x7fff001fee49 = t362;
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
    *(uint8_t*)0x7fff001fee77 = t363;
    *(uint8_t*)0x7fff001fee76 = t364;
    *(uint8_t*)0x7fff001fee75 = t365;
    *(uint8_t*)0x7fff001fee74 = t366;
    *(uint8_t*)0x7fff001fee73 = t367;
    *(uint8_t*)0x7fff001fee72 = t368;
    *(uint8_t*)0x7fff001fee71 = t369;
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
    *(uint8_t*)0x7fff001fee97 = t370;
    *(uint8_t*)0x7fff001fee96 = t371;
    *(uint8_t*)0x7fff001fee95 = t372;
    *(uint8_t*)0x7fff001fee94 = t373;
    *(uint8_t*)0x7fff001fee93 = t374;
    *(uint8_t*)0x7fff001fee92 = t375;
    *(uint8_t*)0x7fff001fee91 = t376;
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
    *(uint8_t*)0x7fff001feecf = t377;
    *(uint8_t*)0x7fff001feece = t378;
    *(uint8_t*)0x7fff001feecd = t379;
    *(uint8_t*)0x7fff001feecc = t380;
    *(uint8_t*)0x7fff001feecb = t381;
    *(uint8_t*)0x7fff001feeca = t382;
    *(uint8_t*)0x7fff001feec9 = t383;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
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
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t398;
    *(uint8_t*)0x7fff001fef3e = t399;
    *(uint8_t*)0x7fff001fef3d = t400;
    *(uint8_t*)0x7fff001fef3c = t401;
    *(uint8_t*)0x7fff001fef3b = t402;
    *(uint8_t*)0x7fff001fef3a = t403;
    *(uint8_t*)0x7fff001fef39 = t404;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t405;
    *(uint8_t*)0x7fff001fef46 = t406;
    *(uint8_t*)0x7fff001fef45 = t407;
    *(uint8_t*)0x7fff001fef44 = t408;
    *(uint8_t*)0x7fff001fef43 = t409;
    *(uint8_t*)0x7fff001fef42 = t410;
    *(uint8_t*)0x7fff001fef41 = t411;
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
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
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
    *(uint8_t*)0x7fff001fef97 = t419;
    *(uint8_t*)0x7fff001fef96 = t420;
    *(uint8_t*)0x7fff001fef95 = t421;
    *(uint8_t*)0x7fff001fef94 = t422;
    *(uint8_t*)0x7fff001fef93 = t423;
    *(uint8_t*)0x7fff001fef92 = t424;
    *(uint8_t*)0x7fff001fef91 = t425;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t426;
    *(uint8_t*)0x7fff001fef9e = t427;
    *(uint8_t*)0x7fff001fef9d = t428;
    *(uint8_t*)0x7fff001fef9c = t429;
    *(uint8_t*)0x7fff001fef9b = t430;
    *(uint8_t*)0x7fff001fef9a = t431;
    *(uint8_t*)0x7fff001fef99 = t432;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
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

    // 0x140486a15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413b6f52: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413b6f63: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b96191: push rbp
    *(uint8_t*)0x7fff001fee37 = t412;
    *(uint8_t*)0x7fff001fee36 = t413;
    *(uint8_t*)0x7fff001fee35 = t414;
    *(uint8_t*)0x7fff001fee34 = t415;
    *(uint8_t*)0x7fff001fee33 = t416;
    *(uint8_t*)0x7fff001fee32 = t417;
    *(uint8_t*)0x7fff001fee31 = t418;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b961a4: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140b961cf: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6e497a89e8dc4183;

    // 0x140b961d2: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140b961e2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x6e497a89e8dc4184;

    // 0x140b961eb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x140b96222: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2849;

    // 0x140b96226: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1028444349ba01bd;

    // 0x140b9622c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2942;

    // 0x140b9623c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xff92f49cbd657ab4;

    // 0x140b96242: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x140b962b1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3103;

    // 0x140b962c6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140b962ec: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3083;

    // 0x140b962ff: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3212;

    // 0x140b96345: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xbf48164b82b26f75;

    // 0x140b9634b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3314;

    // 0x140b9638a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140b963d4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t440;
    *(uint8_t*)0x7fff001fede6 = t441;
    *(uint8_t*)0x7fff001fede5 = t442;
    *(uint8_t*)0x7fff001fede4 = t443;
    *(uint8_t*)0x7fff001fede3 = t444;
    *(uint8_t*)0x7fff001fede2 = t445;
    *(uint8_t*)0x7fff001fede1 = t446;
    *(uint64_t*)0x7fff001fede0 = v3329;

    // 0x140b963fd: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t447;
    *(uint8_t*)0x7fff001fed0e = t448;
    *(uint8_t*)0x7fff001fed0d = t449;
    *(uint8_t*)0x7fff001fed0c = t450;
    *(uint8_t*)0x7fff001fed0b = t451;
    *(uint8_t*)0x7fff001fed0a = t452;
    *(uint8_t*)0x7fff001fed09 = t453;
    *(uint64_t*)0x7fff001fed08 = v3440;

    // 0x140b9645a: cmp r12, rcx
    *(bytes<0>*)<sym> = t454;

    // 0x140b9646e: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3648;

    // 0x140b96482: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3687;

    // 0x140b9648c: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3700;

    // 0x140b964a4: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3718;

    // 0x140b964c7: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t455;
    *(uint8_t*)0x7fff001fecce = t456;
    *(uint8_t*)0x7fff001feccd = t457;
    *(uint8_t*)0x7fff001feccc = t458;
    *(uint8_t*)0x7fff001feccb = t459;
    *(uint8_t*)0x7fff001fecca = t460;
    *(uint8_t*)0x7fff001fecc9 = t461;
    *(uint64_t*)0x7fff001fecc8 = v3754;

    // 0x140b964f1: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t462;
    *(uint8_t*)0x7fff001fecd6 = t463;
    *(uint8_t*)0x7fff001fecd5 = t464;
    *(uint8_t*)0x7fff001fecd4 = t465;
    *(uint8_t*)0x7fff001fecd3 = t466;
    *(uint8_t*)0x7fff001fecd2 = t467;
    *(uint8_t*)0x7fff001fecd1 = t468;
    *(uint64_t*)0x7fff001fecd0 = v3785;

    // 0x140b964fb: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x69;
    *(uint8_t*)0x7fff001feda6 = 0x6;
    *(uint8_t*)0x7fff001feda5 = 0xa5;
    *(uint8_t*)0x7fff001feda4 = 0x68;
    *(uint8_t*)0x7fff001feda3 = 0x75;
    *(uint8_t*)0x7fff001feda2 = 0xa8;
    *(uint8_t*)0x7fff001feda1 = 0xd1;
    *(uint64_t*)0x7fff001feda0 = v3800;

    // 0x140b96506: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = v3813;

    // 0x140b9650e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t476;
    *(uint8_t*)0x7fff001fedce = t477;
    *(uint8_t*)0x7fff001fedcd = t478;
    *(uint8_t*)0x7fff001fedcc = t479;
    *(uint8_t*)0x7fff001fedcb = t480;
    *(uint8_t*)0x7fff001fedca = t481;
    *(uint8_t*)0x7fff001fedc9 = t482;
    *(uint64_t*)0x7fff001fedc8 = v3826;

    // 0x140b96516: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3839;

    // 0x140b96521: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t483;
    *(uint8_t*)0x7fff001fed86 = t484;
    *(uint8_t*)0x7fff001fed85 = t485;
    *(uint8_t*)0x7fff001fed84 = t486;
    *(uint8_t*)0x7fff001fed83 = t487;
    *(uint8_t*)0x7fff001fed82 = t488;
    *(uint8_t*)0x7fff001fed81 = t489;
    *(uint64_t*)0x7fff001fed80 = v3852;

    // 0x140b9652f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3865;

    // 0x140b9653d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t490;
    *(uint8_t*)0x7fff001fed16 = t491;
    *(uint8_t*)0x7fff001fed15 = t492;
    *(uint8_t*)0x7fff001fed14 = t493;
    *(uint8_t*)0x7fff001fed13 = t494;
    *(uint8_t*)0x7fff001fed12 = t495;
    *(uint8_t*)0x7fff001fed11 = t496;
    *(uint64_t*)0x7fff001fed10 = v3878;

    // 0x140b9656a: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t497;
    *(uint8_t*)0x7fff001fece6 = t498;
    *(uint8_t*)0x7fff001fece5 = t499;
    *(uint8_t*)0x7fff001fece4 = t500;
    *(uint8_t*)0x7fff001fece3 = t501;
    *(uint8_t*)0x7fff001fece2 = t502;
    *(uint8_t*)0x7fff001fece1 = t503;
    *(uint64_t*)0x7fff001fece0 = v3901;

    // 0x140b96574: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t504;
    *(uint8_t*)0x7fff001fecee = t505;
    *(uint8_t*)0x7fff001feced = t506;
    *(uint8_t*)0x7fff001fecec = t507;
    *(uint8_t*)0x7fff001feceb = t508;
    *(uint8_t*)0x7fff001fecea = t509;
    *(uint8_t*)0x7fff001fece9 = t510;
    *(uint64_t*)0x7fff001fece8 = v3920;

    // 0x140b9659c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t511;
    *(uint8_t*)0x7fff001fed8e = t512;
    *(uint8_t*)0x7fff001fed8d = t513;
    *(uint8_t*)0x7fff001fed8c = t514;
    *(uint8_t*)0x7fff001fed8b = t515;
    *(uint8_t*)0x7fff001fed8a = t516;
    *(uint8_t*)0x7fff001fed89 = t517;
    *(uint64_t*)0x7fff001fed88 = v3891;

    // 0x140b965b5: cmp r10, r9
    *(bytes<0>*)<sym> = v3971;

    // 0x140b965b8: adc ecx, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x140b9662b: cmp rdx, r9
    *(bytes<0>*)<sym> = v4119;

    // 0x140b9662e: adc eax, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x140b9664b: lea edx, [rcx + r8]
    *(bytes<0>*)<sym> = t520;

    // 0x140b96652: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t521;
    *(uint8_t*)0x7fff001fed06 = t522;
    *(uint8_t*)0x7fff001fed05 = t523;
    *(uint8_t*)0x7fff001fed04 = t524;
    *(uint8_t*)0x7fff001fed03 = t525;
    *(uint8_t*)0x7fff001fed02 = t526;
    *(uint8_t*)0x7fff001fed01 = t527;
    *(uint64_t*)0x7fff001fed00 = v4166;

    // 0x140b9666b: and ebx, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x140b9666e: and edx, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x140b9667e: shr r10d, 0x14
    *(bytes<0>*)<sym> = t529;

    // 0x140b96685: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b9668b: cmp ebx, r9d
    *(bytes<0>*)<sym> = v4224;

    // 0x140b96692: sub r10d, esi
    *(bytes<0>*)<sym> = t530;

    // 0x140b96695: shl r10d, 0x14
    *(bytes<0>*)<sym> = t531;

    // 0x140b96699: or r10d, edx
    *(bytes<0>*)<sym> = t532;

    // 0x140b967a5: mov dword ptr [r8 + rax], r10d
    *(uint8_t*)0x7fff001fed6b = t533;
    *(uint8_t*)0x7fff001fed6a = t534;
    *(uint8_t*)0x7fff001fed69 = t535;
    *(uint32_t*)0x7fff001fed68 = v4325;

    // 0x140b967bd: cmp r12, rax
    *(bytes<0>*)<sym> = t536;

    // 0x140b967c8: and eax, ebx
    *(bytes<0>*)<sym> = t537;

    // 0x140b96818: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t538;
    *(uint8_t*)0x7fff001fed66 = t539;
    *(uint8_t*)0x7fff001fed65 = t540;
    *(uint8_t*)0x7fff001fed64 = t541;
    *(uint8_t*)0x7fff001fed63 = t542;
    *(uint8_t*)0x7fff001fed62 = t543;
    *(uint8_t*)0x7fff001fed61 = t544;
    *(uint64_t*)0x7fff001fed60 = v4738;

    // 0x140b9683d: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t545;
    *(uint8_t*)0x7fff001fed4e = t546;
    *(uint8_t*)0x7fff001fed4d = t547;
    *(uint8_t*)0x7fff001fed4c = t548;
    *(uint8_t*)0x7fff001fed4b = t549;
    *(uint8_t*)0x7fff001fed4a = t550;
    *(uint8_t*)0x7fff001fed49 = t551;
    *(uint64_t*)0x7fff001fed48 = v4777;

    // 0x140b96853: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t552;
    *(uint8_t*)0x7fff001fed56 = t553;
    *(uint8_t*)0x7fff001fed55 = t554;
    *(uint8_t*)0x7fff001fed54 = t555;
    *(uint8_t*)0x7fff001fed53 = t556;
    *(uint8_t*)0x7fff001fed52 = t557;
    *(uint8_t*)0x7fff001fed51 = t558;
    *(uint64_t*)0x7fff001fed50 = v4794;

    // 0x140b9686e: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x1028444349ba01be;

    // 0x140b968b1: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t559;
    *(uint8_t*)0x7fff001fed3e = t560;
    *(uint8_t*)0x7fff001fed3d = t561;
    *(uint8_t*)0x7fff001fed3c = t562;
    *(uint8_t*)0x7fff001fed3b = t563;
    *(uint8_t*)0x7fff001fed3a = t564;
    *(uint8_t*)0x7fff001fed39 = t565;
    *(uint64_t*)0x7fff001fed38 = v4915;

    // 0x140b968c0: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4942;

    // 0x140b96920: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x2;
    *(uint8_t*)0x7fff001fed59 = 0x35;
    *(uint64_t*)0x7fff001fed58 = v5047;

    // 0x140b96993: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t566;
    *(uint8_t*)0x7fff001fecfe = t567;
    *(uint8_t*)0x7fff001fecfd = t568;
    *(uint8_t*)0x7fff001fecfc = t569;
    *(uint8_t*)0x7fff001fecfb = t570;
    *(uint8_t*)0x7fff001fecfa = t571;
    *(uint8_t*)0x7fff001fecf9 = t572;
    *(uint64_t*)0x7fff001fecf8 = v5165;

    // 0x140b969e0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t573;
    *(uint8_t*)0x7fff001fed2e = t574;
    *(uint8_t*)0x7fff001fed2d = t575;
    *(uint8_t*)0x7fff001fed2c = t576;
    *(uint8_t*)0x7fff001fed2b = t577;
    *(uint8_t*)0x7fff001fed2a = t578;
    *(uint8_t*)0x7fff001fed29 = t579;
    *(uint64_t*)0x7fff001fed28 = v5256;

    // 0x140b96a26: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t580;
    *(uint8_t*)0x7fff001fecf6 = t581;
    *(uint8_t*)0x7fff001fecf5 = t582;
    *(uint8_t*)0x7fff001fecf4 = t583;
    *(uint8_t*)0x7fff001fecf3 = t584;
    *(uint8_t*)0x7fff001fecf2 = t585;
    *(uint8_t*)0x7fff001fecf1 = t586;
    *(uint64_t*)0x7fff001fecf0 = v5127;

    // 0x140b96a52: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t587;
    *(uint8_t*)0x7fff001fed26 = t588;
    *(uint8_t*)0x7fff001fed25 = t589;
    *(uint8_t*)0x7fff001fed24 = t590;
    *(uint8_t*)0x7fff001fed23 = t591;
    *(uint8_t*)0x7fff001fed22 = t592;
    *(uint8_t*)0x7fff001fed21 = t593;
    *(uint64_t*)0x7fff001fed20 = v5389;

    // 0x140b96a73: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t594;
    *(uint8_t*)0x7fff001fed36 = t595;
    *(uint8_t*)0x7fff001fed35 = t596;
    *(uint8_t*)0x7fff001fed34 = t597;
    *(uint8_t*)0x7fff001fed33 = t598;
    *(uint8_t*)0x7fff001fed32 = t599;
    *(uint8_t*)0x7fff001fed31 = t600;
    *(uint64_t*)0x7fff001fed30 = v5427;

    // 0x140b96a8e: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t601;
    *(uint8_t*)0x7fff001fedbe = t602;
    *(uint8_t*)0x7fff001fedbd = t603;
    *(uint8_t*)0x7fff001fedbc = t604;
    *(uint8_t*)0x7fff001fedbb = t605;
    *(uint8_t*)0x7fff001fedba = t606;
    *(uint8_t*)0x7fff001fedb9 = t607;
    *(uint64_t*)0x7fff001fedb8 = v4753;

    // 0x140b96aa8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5493;

    // 0x140b96ae6: and r15d, r13d
    *(bytes<0>*)<sym> = t608;

    // 0x140b96ae9: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t609;
    *(uint8_t*)0x7fff001fee1e = t610;
    *(uint8_t*)0x7fff001fee1d = t611;
    *(uint8_t*)0x7fff001fee1c = t612;
    *(uint8_t*)0x7fff001fee1b = t613;
    *(uint8_t*)0x7fff001fee1a = t614;
    *(uint8_t*)0x7fff001fee19 = t615;
    *(uint64_t*)0x7fff001fee18 = v5578;

    // 0x140b96b26: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5671;

    // 0x140b96b7d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5756;

    // 0x140b96b8c: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xf3;
    *(uint8_t*)0x7fff001fedde = 0xbf;
    *(uint8_t*)0x7fff001feddd = 0x40;
    *(uint8_t*)0x7fff001feddc = 0x32;
    *(uint8_t*)0x7fff001feddb = 0x18;
    *(uint8_t*)0x7fff001fedda = 0x2;
    *(uint8_t*)0x7fff001fedd9 = 0x6a;
    *(uint64_t*)0x7fff001fedd8 = v5785;

    // 0x140b96bfa: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v5910;

    // 0x140b96c2f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t623;
    *(uint8_t*)0x7fff001fedfe = t624;
    *(uint8_t*)0x7fff001fedfd = t625;
    *(uint8_t*)0x7fff001fedfc = t626;
    *(uint8_t*)0x7fff001fedfb = t627;
    *(uint8_t*)0x7fff001fedfa = t628;
    *(uint8_t*)0x7fff001fedf9 = t629;
    *(uint64_t*)0x7fff001fedf8 = v5992;

    // 0x140b96c4b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t630;
    *(uint8_t*)0x7fff001fee26 = t631;
    *(uint8_t*)0x7fff001fee25 = t632;
    *(uint8_t*)0x7fff001fee24 = t633;
    *(uint8_t*)0x7fff001fee23 = t634;
    *(uint8_t*)0x7fff001fee22 = t635;
    *(uint8_t*)0x7fff001fee21 = t636;
    *(uint64_t*)0x7fff001fee20 = v6027;

    // 0x140b96c5b: mov ecx, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x140b96c5d: and ecx, eax
    *(bytes<0>*)<sym> = t638;

    // 0x140b96c5f: add ecx, ecx
    *(bytes<0>*)<sym> = t639;

    // 0x140b96c61: lea r9d, [rbx + rax]
    *(bytes<0>*)<sym> = t640;

    // 0x140b96c6a: and r9d, edi
    *(bytes<0>*)<sym> = t641;

    // 0x140b96c6d: neg ecx
    *(bytes<0>*)<sym> = t642;

    // 0x140b96c6f: lea r8d, [rbx + rcx]
    *(bytes<0>*)<sym> = t643;

    // 0x140b96c73: add r8d, 0x8ee44
    *(bytes<0>*)<sym> = t644;

    // 0x140b96c7a: and r8d, edi
    *(bytes<0>*)<sym> = t645;

    // 0x140b96c8b: and r10d, 0x1732d6
    *(bytes<0>*)<sym> = t646;

    // 0x140b96c95: cmp r9d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x140b96c9f: cmp r8d, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x140b96cb4: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001fed6f = t649;
    *(uint8_t*)0x7fff001fed6e = t650;
    *(uint8_t*)0x7fff001fed6d = t651;
    *(uint8_t*)0x7fff001fed6c = t652;
    *(uint8_t*)0x7fff001fed6b = t653;
    *(uint8_t*)0x7fff001fed6a = t654;
    *(uint8_t*)0x7fff001fed69 = t655;
    *(uint64_t*)0x7fff001fed68 = v6174;

    // 0x140b96cb8: add r14d, r15d
    *(bytes<0>*)<sym> = t656;

    // 0x140b96cc1: lea eax, [r14 + r9]
    *(bytes<0>*)<sym> = t657;

    // 0x140b96cc7: and esi, edi
    *(bytes<0>*)<sym> = t658;

    // 0x140b96cc9: sub eax, r10d
    *(bytes<0>*)<sym> = t659;

    // 0x140b96ccc: sub eax, r11d
    *(bytes<0>*)<sym> = t660;

    // 0x140b96ccf: and edi, eax
    *(bytes<0>*)<sym> = t661;

    // 0x140b96ce6: and ecx, 0x629
    *(bytes<0>*)<sym> = t662;

    // 0x140b96cee: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = t663;

    // 0x140b96cf8: and eax, r15d
    *(bytes<0>*)<sym> = t664;

    // 0x140b96cfd: cmp esi, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x140b96d03: or edx, eax
    *(bytes<0>*)<sym> = t666;

    // 0x140b96d07: cmp edi, esi
    *(bytes<0>*)<sym> = t667;

    // 0x140b96d21: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x35;
    *(uint64_t*)0x7fff001ff008 = v6347;

    // 0x140b96d25: or r10d, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x140b96d28: neg r10d
    *(bytes<0>*)<sym> = t669;

    // 0x140b96d2d: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t670;

    // 0x140b96d38: and esi, r11d
    *(bytes<0>*)<sym> = t671;

    // 0x140b96d3b: or esi, eax
    *(bytes<0>*)<sym> = t672;

    // 0x140b96d3d: add esi, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x140b96d3f: add edx, r13d
    *(bytes<0>*)<sym> = t674;

    // 0x140b96d42: sub edx, esi
    *(bytes<0>*)<sym> = t675;

    // 0x140b96d51: add edx, 0x80314
    *(bytes<0>*)<sym> = t676;

    // 0x140b96de9: mov esi, r8d
    *(bytes<0>*)<sym> = t677;

    // 0x140b96dec: shl esi, cl
    *(bytes<0>*)<sym> = t678;

    // 0x140b96dee: xor esi, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x140b96dfc: shr edi, cl
    *(bytes<0>*)<sym> = t680;

    // 0x140b96e04: xor edi, esi
    *(bytes<0>*)<sym> = t681;

    // 0x140b96e1c: shl edx, cl
    *(bytes<0>*)<sym> = t682;

    // 0x140b96e21: xor edx, edi
    *(bytes<0>*)<sym> = t683;

    // 0x140b96e30: imul edx, eax
    *(bytes<0>*)<sym> = t684;

    // 0x140b96e89: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t685;
    *(uint8_t*)0x7fff001fee26 = t686;
    *(uint8_t*)0x7fff001fee25 = t687;
    *(uint8_t*)0x7fff001fee24 = t688;
    *(uint8_t*)0x7fff001fee23 = t689;
    *(uint8_t*)0x7fff001fee22 = t690;
    *(uint8_t*)0x7fff001fee21 = t691;
    *(uint64_t*)0x7fff001fee20 = v6869;

    // 0x140b96f06: cmp r8, r9
    *(bytes<0>*)<sym> = v7000;

    // 0x140b96f0f: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b96ff3: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v7336;

    // 0x140b96ff6: mov qword ptr [rax + 8], r12
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v6755;

    // 0x140b96ffa: mov qword ptr [rax + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t706;
    *(uint8_t*)0x7fff001fee76 = t707;
    *(uint8_t*)0x7fff001fee75 = t708;
    *(uint8_t*)0x7fff001fee74 = t709;
    *(uint8_t*)0x7fff001fee73 = t710;
    *(uint8_t*)0x7fff001fee72 = t711;
    *(uint8_t*)0x7fff001fee71 = t712;
    *(uint64_t*)0x7fff001fee70 = v7178;

    // 0x140b96ffe: mov qword ptr [rax + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v7295;

    // 0x140b970f5: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7634;

    // 0x140b97136: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t713;
    *(uint8_t*)0x7fff001fee26 = t714;
    *(uint8_t*)0x7fff001fee25 = t715;
    *(uint8_t*)0x7fff001fee24 = t716;
    *(uint8_t*)0x7fff001fee23 = t717;
    *(uint8_t*)0x7fff001fee22 = t718;
    *(uint8_t*)0x7fff001fee21 = t719;
    *(uint64_t*)0x7fff001fee20 = v7701;

    // 0x140b97176: add qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t720;
    *(uint8_t*)0x7fff001fede6 = t721;
    *(uint8_t*)0x7fff001fede5 = t722;
    *(uint8_t*)0x7fff001fede4 = t723;
    *(uint8_t*)0x7fff001fede3 = t724;
    *(uint8_t*)0x7fff001fede2 = t725;
    *(uint8_t*)0x7fff001fede1 = t726;
    *(uint64_t*)0x7fff001fede0 = t327;

    // 0x140b971bb: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7883;

    // 0x140b971c3: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7898;

    // 0x140b971da: movzx r10d, al
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x140b97205: mov qword ptr [rax + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t729;
    *(uint8_t*)0x7fff001feece = t730;
    *(uint8_t*)0x7fff001feecd = t731;
    *(uint8_t*)0x7fff001feecc = t732;
    *(uint8_t*)0x7fff001feecb = t733;
    *(uint8_t*)0x7fff001feeca = t734;
    *(uint8_t*)0x7fff001feec9 = t735;
    *(uint64_t*)0x7fff001feec8 = v7968;

    // 0x140b97233: mov qword ptr [rax + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8007;

    // 0x140b9723e: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t736;
    *(uint8_t*)0x7fff001fef2e = t737;
    *(uint8_t*)0x7fff001fef2d = t738;
    *(uint8_t*)0x7fff001fef2c = t739;
    *(uint8_t*)0x7fff001fef2b = t740;
    *(uint8_t*)0x7fff001fef2a = t741;
    *(uint8_t*)0x7fff001fef29 = t742;
    *(uint64_t*)0x7fff001fef28 = v8022;

    // 0x140b97265: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8057;

    // 0x140b97273: mov qword ptr [rax + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t743;
    *(uint8_t*)0x7fff001fef96 = t744;
    *(uint8_t*)0x7fff001fef95 = t745;
    *(uint8_t*)0x7fff001fef94 = t746;
    *(uint8_t*)0x7fff001fef93 = t747;
    *(uint8_t*)0x7fff001fef92 = t748;
    *(uint8_t*)0x7fff001fef91 = t749;
    *(uint64_t*)0x7fff001fef90 = v8072;

    // 0x140b97281: mov qword ptr [rax + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t750;
    *(uint8_t*)0x7fff001fef9e = t751;
    *(uint8_t*)0x7fff001fef9d = t752;
    *(uint8_t*)0x7fff001fef9c = t753;
    *(uint8_t*)0x7fff001fef9b = t754;
    *(uint8_t*)0x7fff001fef9a = t755;
    *(uint8_t*)0x7fff001fef99 = t756;
    *(uint64_t*)0x7fff001fef98 = v8085;

    // 0x140b972ac: mov qword ptr [rax + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v8142;

    // 0x140b972d2: mov qword ptr [rax + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t764;
    *(uint8_t*)0x7fff001fefde = t765;
    *(uint8_t*)0x7fff001fefdd = t766;
    *(uint8_t*)0x7fff001fefdc = t767;
    *(uint8_t*)0x7fff001fefdb = t768;
    *(uint8_t*)0x7fff001fefda = t769;
    *(uint8_t*)0x7fff001fefd9 = t770;
    *(uint64_t*)0x7fff001fefd8 = v8189;

    // 0x140b97309: mov qword ptr [rax + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v8242;

    // 0x1403efdf6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xfd;
    *(uint64_t*)0x7fff001fee38 = 0x1403efdfb;

    // 0x1403efe03: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xfe;
    *(uint64_t*)0x7fff001feff8 = 0x1403efe07;

    // 0x14002358c: push r14
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v8363;

    // 0x14002358e: push rsi
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v8371;

    // 0x14002358f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v8403;

    // 0x140023590: push rbx
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v8401;

    // 0x1400235d8: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0d7 = t799;
    *(uint8_t*)0x7fff001ff0d6 = t800;
    *(uint8_t*)0x7fff001ff0d5 = t801;
    *(uint8_t*)0x7fff001ff0d4 = t802;
    *(uint8_t*)0x7fff001ff0d3 = t803;
    *(uint8_t*)0x7fff001ff0d2 = t804;
    *(uint8_t*)0x7fff001ff0d1 = t805;
    *(uint64_t*)0x7fff001ff0d0 = v8357;

    // 0x140023613: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x36;
    *(uint64_t*)0x7fff001fefa8 = 0x140023615;

    // 0x8d62121cd6add7d6: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t806;
    *(uint8_t*)0x8d62121cd6add7d6 = t806;

    // 0x8d62121cd6add7d8: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t807;
    *(uint8_t*)0x8d62121cd6add7d6 = t807;

    // 0x8d62121cd6add7da: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t808;
    *(uint8_t*)0x8d62121cd6add7d6 = t808;

    // 0x8d62121cd6add7dc: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t809;
    *(uint8_t*)0x8d62121cd6add7d6 = t809;

    // 0x8d62121cd6add7de: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t810;
    *(uint8_t*)0x8d62121cd6add7d6 = t810;

    // 0x8d62121cd6add7e0: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t811;
    *(uint8_t*)0x8d62121cd6add7d6 = t811;

    // 0x8d62121cd6add7e2: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t812;
    *(uint8_t*)0x8d62121cd6add7d6 = t812;

    // 0x8d62121cd6add7e4: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t813;
    *(uint8_t*)0x8d62121cd6add7d6 = t813;

    // 0x8d62121cd6add7e6: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t814;
    *(uint8_t*)0x8d62121cd6add7d6 = t814;

    // 0x8d62121cd6add7e8: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t815;
    *(uint8_t*)0x8d62121cd6add7d6 = t815;

    // 0x8d62121cd6add7ea: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t816;
    *(uint8_t*)0x8d62121cd6add7d6 = t816;

    // 0x8d62121cd6add7ec: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t817;
    *(uint8_t*)0x8d62121cd6add7d6 = t817;

    // 0x8d62121cd6add7ee: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t818;
    *(uint8_t*)0x8d62121cd6add7d6 = t818;

    // 0x8d62121cd6add7f0: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t819;
    *(uint8_t*)0x8d62121cd6add7d6 = t819;

    // 0x8d62121cd6add7f2: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t820;
    *(uint8_t*)0x8d62121cd6add7d6 = t820;

    // 0x8d62121cd6add7f4: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t821;
    *(uint8_t*)0x8d62121cd6add7d6 = t821;

    // 0x8d62121cd6add7f6: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t822;
    *(uint8_t*)0x8d62121cd6add7d6 = t822;

    // 0x8d62121cd6add7f8: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t823;
    *(uint8_t*)0x8d62121cd6add7d6 = t823;

    // 0x8d62121cd6add7fa: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t824;
    *(uint8_t*)0x8d62121cd6add7d6 = t824;

    // 0x8d62121cd6add7fc: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t825;
    *(uint8_t*)0x8d62121cd6add7d6 = t825;

    // 0x8d62121cd6add7fe: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t826;
    *(uint8_t*)0x8d62121cd6add7d6 = t826;

    // 0x8d62121cd6add800: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t827;
    *(uint8_t*)0x8d62121cd6add7d6 = t827;

    // 0x8d62121cd6add802: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t828;
    *(uint8_t*)0x8d62121cd6add7d6 = t828;

    // 0x8d62121cd6add804: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t829;
    *(uint8_t*)0x8d62121cd6add7d6 = t829;

    // 0x8d62121cd6add806: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t830;
    *(uint8_t*)0x8d62121cd6add7d6 = t830;

    // 0x8d62121cd6add808: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t831;
    *(uint8_t*)0x8d62121cd6add7d6 = t831;

    // 0x8d62121cd6add80a: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t832;
    *(uint8_t*)0x8d62121cd6add7d6 = t832;

    // 0x8d62121cd6add80c: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t833;
    *(uint8_t*)0x8d62121cd6add7d6 = t833;

    // 0x8d62121cd6add80e: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t834;
    *(uint8_t*)0x8d62121cd6add7d6 = t834;

    // 0x8d62121cd6add810: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t835;
    *(uint8_t*)0x8d62121cd6add7d6 = t835;

    // 0x8d62121cd6add812: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t836;
    *(uint8_t*)0x8d62121cd6add7d6 = t836;

    // 0x8d62121cd6add814: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t837;
    *(uint8_t*)0x8d62121cd6add7d6 = t837;

    // 0x8d62121cd6add816: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t838;
    *(uint8_t*)0x8d62121cd6add7d6 = t838;

    // 0x8d62121cd6add818: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t839;
    *(uint8_t*)0x8d62121cd6add7d6 = t839;

    // 0x8d62121cd6add81a: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t840;
    *(uint8_t*)0x8d62121cd6add7d6 = t840;

    // 0x8d62121cd6add81c: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t841;
    *(uint8_t*)0x8d62121cd6add7d6 = t841;

    // 0x8d62121cd6add81e: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t842;
    *(uint8_t*)0x8d62121cd6add7d6 = t842;

    // 0x8d62121cd6add820: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t843;
    *(uint8_t*)0x8d62121cd6add7d6 = t843;

    // 0x8d62121cd6add822: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t844;
    *(uint8_t*)0x8d62121cd6add7d6 = t844;

    // 0x8d62121cd6add824: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t845;
    *(uint8_t*)0x8d62121cd6add7d6 = t845;

    // 0x8d62121cd6add826: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t846;
    *(uint8_t*)0x8d62121cd6add7d6 = t846;

    // 0x8d62121cd6add828: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t847;
    *(uint8_t*)0x8d62121cd6add7d6 = t847;

    // 0x8d62121cd6add82a: add byte ptr [rax], al
    *(uint8_t*)0x8d62121cd6add7d6 = t848;
    *(uint8_t*)0x8d62121cd6add7d6 = t848;
```
