# Devirtualized pseudocode — chain driver_1403c2980

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c2980` |
| seed | `0x7eb1d62d130822ba` |
| insns_emulated | `3413` |
| expected_insns | `1021` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x46e90ba2922c686d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1006 |
| raw mem_writes | 5727 |
| stmts after lifting | 2219 |
| constant-only writes before fold | 1277 |
| constant-only writes after fold  | 1277 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 666 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0x46e90ba2922c5677
   rcx = 0xbe468eccaa9c4110
   rdx = 0xbe59bc25deebf567
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x46e90ba2922c686f
```

## CSE common sub-expressions

```
    t1 = (v3283 ^ v3281)
    t2 = (v3285 * v3281)
    t3 = (v3296 >> 0x3c)
    t4 = (v3322 >> 0x10)
    t5 = zext<?>(v3333)
    t6 = (v3326 >> (zext<64>(extract<7:0>(v3298)) & 0x3f))
    t7 = (v3336 ^ v3292)
    t8 = (v3352 ^ v3350)
    t9 = (v3354 * v3350)
   t10 = (v3365 >> 0x3c)
   t11 = (v3374 >> 0x10)
   t12 = zext<?>(v3385)
   t13 = (v3378 >> (zext<64>(extract<7:0>(v3367)) & 0x3f))
   t14 = (v3343 * v3281)
   t15 = (v3388 ^ v3361)
   t16 = (v3399 * v3350)
   t17 = (v3395 ^ v3406)
   t18 = (v3432 ^ v3417)
   t19 = (v3434 * v3417)
   t20 = (v3445 >> 0x3c)
   t21 = (v3454 >> 0x10)
   t22 = zext<?>(v3465)
   t23 = (v3458 >> (zext<64>(extract<7:0>(v3447)) & 0x3f))
   t24 = (v3475 + v3410)
   t25 = (v3468 ^ v3441)
   t26 = (v3485 * v3417)
   t27 = (v3492 ^ v3406)
   t28 = (v3505 ^ v3503)
   t29 = (v3507 * v3503)
   t30 = (v3518 >> 0x3c)
   t31 = (v3527 >> 0x10)
   t32 = zext<?>(v3538)
   t33 = (v3531 >> (zext<64>(extract<7:0>(v3520)) & 0x3f))
   t34 = (v3548 ^ v3496)
   t35 = (v3541 ^ v3514)
   t36 = (v3557 * v3503)
   t37 = (v3564 ^ v3406)
   t38 = (v3575 ^ v3568)
   t39 = (v3577 | v3550)
   t40 = concat(0x0, ((v3611 == 1) ? 0x1 : 0x0))
   t41 = (v3279 ^ v3615)
   t42 = (v3617 * v3615)
   t43 = (v3628 >> 0x3c)
   t44 = (v3637 >> 0x10)
   t45 = zext<?>(v3648)
   t46 = (v3641 >> (zext<64>(extract<7:0>(v3630)) & 0x3f))
   t47 = (v3651 ^ v3624)
   t48 = (v3658 * v3615)
   t49 = (v3665 ^ v3406)
   t50 = concat(0x0, ((v3691 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v3695)
   t52 = (v3696 * v3477)
   t53 = (v3960 - v3703)
   t54 = (v3962 + 0x5b3df)
   t55 = (v3978 + v3703)
   t56 = (v4180 - v4172)
   t57 = (v4190 + v4182)
   t58 = (v4206 ^ v4204)
   t59 = (v4208 * v4204)
   t60 = (v4219 >> 0x3c)
   t61 = (v4245 >> 0x30)
   t62 = zext<?>(v4256)
   t63 = (v4249 >> (zext<64>(extract<7:0>(v4221)) & 0x3f))
   t64 = (v4259 ^ v4215)
   t65 = (v4278 * v4204)
   t66 = (v4291 ^ v4289)
   t67 = (v4293 * v4289)
   t68 = (v4304 >> 0x3c)
   t69 = (v4313 >> 0x30)
   t70 = zext<?>(v4324)
   t71 = (v4317 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t72 = (v4327 ^ v4300)
   t73 = (v4334 * v4289)
   t74 = (v4285 ^ v4341)
   t75 = (v4352 ^ v4345)
   t76 = (v4376 ^ v4374)
   t77 = (v4378 * v4374)
   t78 = (v4389 >> 0x3c)
   t79 = (v4398 >> 0x30)
   t80 = zext<?>(v4409)
   t81 = (v4402 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t82 = (v4412 ^ v4385)
   t83 = (v4419 * v4374)
   t84 = (v4426 ^ v4341)
   t85 = (v4437 ^ v4430)
   t86 = (v4470 - v4270)
   t87 = (v4497 | v4439)
   t88 = concat(0x33b3b2d1a4c975, ((v4504 == 1) ? 0x1 : 0x0))
   t89 = (v4510 ^ v4508)
   t90 = (v4512 * v4508)
   t91 = (v4523 >> 0x3c)
   t92 = (v4532 >> 0x30)
   t93 = zext<?>(v4543)
   t94 = (v4536 >> (zext<64>(extract<7:0>(v4525)) & 0x3f))
   t95 = (v4546 ^ v4519)
   t96 = (v4560 * v4508)
   t97 = (v4567 ^ v4341)
   t98 = (v4578 ^ v4571)
   t99 = concat(0x0, ((v4585 == 1) ? 0x1 : 0x0))
  t100 = (v4202 ^ v4624)
  t101 = (v4626 * v4624)
  t102 = (v4637 >> 0x3c)
  t103 = (v4646 >> 0x30)
  t104 = zext<?>(v4657)
  t105 = (v4650 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
  t106 = (v4660 ^ v4633)
  t107 = (v4667 * v4624)
  t108 = (v4674 ^ v4341)
  t109 = (v4696 - v4270)
  t110 = (v4714 + v4706)
  t111 = (v4978 - v4970)
  t112 = (v5181 - v4270)
  t113 = (v5215 + v5207)
  t114 = (v4970 + v5227)
  t115 = (v5256 + v5248)
  t116 = (v5490 - v5560)
  t117 = (v5562 + v5553)
  t118 = zext<?>(v5608)
  t119 = zext<?>(v5611)
  t120 = zext<?>(v5619)
  t121 = zext<?>(v5622)
  t122 = zext<?>(v5630)
  t123 = zext<?>(v5639)
  t124 = zext<?>(v5642)
  t125 = zext<?>(v5650)
  t126 = zext<?>(v5659)
  t127 = zext<?>(v5668)
  t128 = zext<?>(v5677)
  t129 = (v5685 >> 0x1a)
  t130 = zext<?>(v5694)
  t131 = zext<?>(v5697)
  t132 = (v5705 >> 0x19)
  t133 = zext<?>(v5727)
  t134 = concat(0x0, (((~(v5744) & ~(v5748)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v5760)
  t136 = zext<?>(v5771)
  t137 = zext<?>(v5780)
  t138 = (v5781 << 0x1a)
  t139 = (v5678 | v5791)
  t140 = zext<?>(v5805)
  t141 = (v5813 >> 0x34)
  t142 = (v5707 >> 0x33)
  t143 = zext<?>(v5829)
  t144 = zext<?>(v5837)
  t145 = zext<?>(v5845)
  t146 = zext<?>(v5854)
  t147 = concat(0x0, ((v5875 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5879)
  t149 = concat(0x0, (((~(v5896) & ~(v5900)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5904)
  t151 = zext<?>(v5912)
  t152 = concat(extract<63:16>(v5815), (extract<15:0>(v5815) + zext<?>(v5923)))
  t153 = zext<?>(v5937)
  t154 = zext<?>(v5946)
  t155 = (v5947 << 0x34)
  t156 = (v5798 & v5962)
  t157 = (v5964 - v5560)
  t158 = (v5971 + v5955)
  t159 = (v5987 * v5560)
  t160 = (v5560 + v5578)
  t161 = (v5979 - v5578)
  t162 = (v5989 - v5578)
  t163 = (v6200 - v6221)
  t164 = (v6221 + v6231)
  t165 = (v6579 - v6235)
  t166 = (v6601 + v6594)
  t167 = (v6623 - v6235)
  t168 = (v6646 + v6638)
  t169 = -(v6686)
  t170 = (v6762 | v4354)
  t171 = (v6780 - v6771)
  t172 = (v6764 | v4439)
  t173 = concat(0x0, ((v6826 == 0) ? 0x1 : 0x0))
  t174 = concat(0x0, (((v6826 == 0) ? 0x1 : 0x0) | 0x1))
  t175 = concat(0x0, ((((v6826 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd))
  t176 = zext<?>(v6845)
  t177 = (v6850 * v6782)
  t178 = (v6857 + v6771)
  t179 = (v6992 - v6994)
  t180 = (v6994 + v7006)
  t181 = (v7012 - v7006)
  t182 = (v6996 - v7006)
  t183 = (v7076 - v6179)
  t184 = (v7086 + v7078)
  t185 = (v7254 & v7250)
  t186 = (v7256 + v7256)
  t187 = (v7252 + v7250)
  t188 = (v7271 - v7263)
  t189 = (v7273 & v7283)
  t190 = (v7275 & v7283)
  t191 = (v7299 >> 0x2a)
  t192 = (v7252 >> 0x29)
  t193 = zext<?>(v7315)
  t194 = concat(0x0, (((~(v7332) & ~(v7336)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v7340)
  t196 = zext<?>(v7463)
  t197 = zext<?>(v7472)
  t198 = zext<?>(v7481)
  t199 = (v7482 << 0x2a)
  t200 = (v7292 - v7231)
  t201 = (v7497 + v7490)
  t202 = (v7231 + v7513)
  t203 = (v7551 - v7528)
  t204 = (v7521 - v7528)
  t205 = (v7586 + v7578)
  t206 = -(v7626)
  t207 = (v7669 - v7667)
  t208 = (v7679 + v7671)
  t209 = (v7934 + v7356)
  t210 = (v8120 * v8118)
  t211 = (v8126 >> 0x20)
  t212 = (v8135 >> 0x3c)
  t213 = (v8128 >> (zext<64>(extract<7:0>(v8137)) & 0x3f))
  t214 = (v8144 ^ v8122)
  t215 = (v8151 * v8118)
  t216 = (v8158 ^ v8034)
  t217 = (v8182 * v8162)
  t218 = (v8188 ^ v8034)
  t219 = (v8190 ^ v8184)
  t220 = (v8162 * v8116)
  t221 = (v8208 - v8204)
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
  t306 = extract<31:0>(v3298)
  t307 = extract<31:0>(v3367)
  t308 = extract<31:0>(v3447)
  t309 = extract<31:0>(v3520)
  t310 = extract<31:0>(v3630)
  t311 = (v3669 - v3676)
  t312 = (extract<31:0>(v3693) & extract<31:0>(v3613))
  t313 = extract<31:0>(v4221)
  t314 = extract<31:0>(v4306)
  t315 = extract<63:56>(v4354)
  t316 = extract<55:48>(v4354)
  t317 = extract<47:40>(v4354)
  t318 = extract<39:32>(v4354)
  t319 = extract<31:24>(v4354)
  t320 = extract<23:16>(v4354)
  t321 = extract<15:8>(v4354)
  t322 = extract<31:0>(v4391)
  t323 = extract<63:56>(v4439)
  t324 = extract<55:48>(v4439)
  t325 = extract<47:40>(v4439)
  t326 = extract<39:32>(v4439)
  t327 = extract<31:24>(v4439)
  t328 = extract<23:16>(v4439)
  t329 = extract<15:8>(v4439)
  t330 = extract<31:0>(v4525)
  t331 = extract<63:56>(v4580)
  t332 = extract<55:48>(v4580)
  t333 = extract<47:40>(v4580)
  t334 = extract<39:32>(v4580)
  t335 = extract<31:24>(v4580)
  t336 = extract<23:16>(v4580)
  t337 = extract<15:8>(v4580)
  t338 = extract<31:0>(v4639)
  t339 = extract<63:56>(v4678)
  t340 = extract<55:48>(v4678)
  t341 = extract<47:40>(v4678)
  t342 = extract<39:32>(v4678)
  t343 = extract<31:24>(v4678)
  t344 = extract<23:16>(v4678)
  t345 = extract<15:8>(v4678)
  t346 = extract<63:56>(v5283)
  t347 = extract<55:48>(v5283)
  t348 = extract<47:40>(v5283)
  t349 = extract<39:32>(v5283)
  t350 = extract<31:24>(v5283)
  t351 = extract<23:16>(v5283)
  t352 = extract<15:8>(v5283)
  t353 = extract<31:0>(v5604)
  t354 = (v5608 & 0x3ffffff)
  t355 = (v5619 & 0x2b36b6)
  t356 = (v5622 + v5622)
  t357 = extract<31:0>((0x22b36b6 + v5604))
  t358 = (v5639 & 0x3ffffff)
  t359 = -(v5630)
  t360 = (v5650 + extract<31:0>(v5604))
  t361 = (v5659 + 0x22b36b6)
  t362 = (v5668 & 0x3ffffff)
  t363 = extract<31:0>(v5687)
  t364 = (v5694 & 0x3ffffff)
  t365 = extract<63:56>(v5604)
  t366 = extract<55:48>(v5604)
  t367 = extract<47:40>(v5604)
  t368 = extract<39:32>(v5604)
  t369 = extract<31:24>(v5604)
  t370 = extract<23:16>(v5604)
  t371 = extract<15:8>(v5604)
  t372 = (extract<31:0>(v5720) & 0x37b0aaf)
  t373 = (v5677 - v5642)
  t374 = (v5642 - v5611)
  t375 = ((extract<31:0>(v5687) + 0x3bd8557) + zext<?>(v5754))
  t376 = (v5760 - v5727)
  t377 = (v5771 - extract<31:0>(v5750))
  t378 = (v5780 & 0x3ffffff)
  t379 = (extract<31:0>(v5822) & 0x4cf)
  t380 = (v5760 & 0x3ffffff)
  t381 = (v5727 + extract<31:0>(v5750))
  t382 = -(v5845)
  t383 = (v5854 & 0x3ffffff)
  t384 = (extract<31:0>(v5877) & extract<31:0>(v5750))
  t385 = (v5805 - v5837)
  t386 = (extract<31:0>(v5902) | v5879)
  t387 = (v5904 + v5829)
  t388 = (v5837 - v5697)
  t389 = (extract<31:0>(v5929) - v5912)
  t390 = (v5937 + 0x267)
  t391 = extract<63:56>(v6061)
  t392 = extract<55:48>(v6061)
  t393 = extract<47:40>(v6061)
  t394 = extract<39:32>(v6061)
  t395 = extract<31:24>(v6061)
  t396 = extract<23:16>(v6061)
  t397 = extract<15:8>(v6061)
  t398 = ((((v6826 == 0) ? 0x1 : 0x0) | 0x1) & 0xdd)
  t399 = zext<?>(v6844)
  t400 = extract<63:56>(v6861)
  t401 = extract<55:48>(v6861)
  t402 = extract<47:40>(v6861)
  t403 = extract<39:32>(v6861)
  t404 = extract<31:24>(v6861)
  t405 = extract<23:16>(v6861)
  t406 = extract<15:8>(v6861)
  t407 = (extract<31:0>(v7308) & 0x1f2cde)
  t408 = (v7292 - v7285)
  t409 = (extract<31:0>(v7338) | v7315)
  t410 = (v7285 - v7250)
  t411 = extract<63:56>(v7356)
  t412 = extract<55:48>(v7356)
  t413 = extract<47:40>(v7356)
  t414 = extract<39:32>(v7356)
  t415 = extract<31:24>(v7356)
  t416 = extract<23:16>(v7356)
  t417 = extract<15:8>(v7356)
  t418 = extract<63:56>(v7369)
  t419 = extract<55:48>(v7369)
  t420 = extract<47:40>(v7369)
  t421 = extract<39:32>(v7369)
  t422 = extract<31:24>(v7369)
  t423 = extract<23:16>(v7369)
  t424 = extract<15:8>(v7369)
  t425 = extract<63:56>(v6708)
  t426 = extract<55:48>(v6708)
  t427 = extract<47:40>(v6708)
  t428 = extract<39:32>(v6708)
  t429 = extract<31:24>(v6708)
  t430 = extract<23:16>(v6708)
  t431 = extract<15:8>(v6708)
  t432 = extract<63:56>(v7393)
  t433 = extract<55:48>(v7393)
  t434 = extract<47:40>(v7393)
  t435 = extract<39:32>(v7393)
  t436 = extract<31:24>(v7393)
  t437 = extract<23:16>(v7393)
  t438 = extract<15:8>(v7393)
  t439 = extract<63:56>(v7068)
  t440 = extract<55:48>(v7068)
  t441 = extract<47:40>(v7068)
  t442 = extract<39:32>(v7068)
  t443 = extract<31:24>(v7068)
  t444 = extract<23:16>(v7068)
  t445 = extract<15:8>(v7068)
  t446 = (extract<31:0>(v7301) + zext<?>(v7350))
  t447 = (v7463 - v7340)
  t448 = (v7472 + 0x2f966f)
  t449 = extract<63:56>(v7648)
  t450 = extract<55:48>(v7648)
  t451 = extract<47:40>(v7648)
  t452 = extract<39:32>(v7648)
  t453 = extract<31:24>(v7648)
  t454 = extract<23:16>(v7648)
  t455 = extract<15:8>(v7648)
  t456 = extract<63:56>(v7990)
  t457 = extract<55:48>(v7990)
  t458 = extract<47:40>(v7990)
  t459 = extract<39:32>(v7990)
  t460 = extract<31:24>(v7990)
  t461 = extract<23:16>(v7990)
  t462 = extract<15:8>(v7990)
  t463 = extract<63:56>(v7998)
  t464 = extract<55:48>(v7998)
  t465 = extract<47:40>(v7998)
  t466 = extract<39:32>(v7998)
  t467 = extract<31:24>(v7998)
  t468 = extract<23:16>(v7998)
  t469 = extract<15:8>(v7998)
  t470 = extract<63:56>(v8030)
  t471 = extract<55:48>(v8030)
  t472 = extract<47:40>(v8030)
  t473 = extract<39:32>(v8030)
  t474 = extract<31:24>(v8030)
  t475 = extract<23:16>(v8030)
  t476 = extract<15:8>(v8030)
  t477 = extract<63:56>(v8114)
  t478 = extract<55:48>(v8114)
  t479 = extract<47:40>(v8114)
  t480 = extract<39:32>(v8114)
  t481 = extract<31:24>(v8114)
  t482 = extract<23:16>(v8114)
  t483 = extract<15:8>(v8114)
  t484 = extract<7:0>(v8210)
  t485 = (0x2 * extract<7:0>(v8210))
  t486 = (0x3 * extract<7:0>(v8210))
  t487 = (0x4 * extract<7:0>(v8210))
  t488 = (0x5 * extract<7:0>(v8210))
  t489 = (0x6 * extract<7:0>(v8210))
  t490 = (0x7 * extract<7:0>(v8210))
  t491 = (0x8 * extract<7:0>(v8210))
  t492 = (0x9 * extract<7:0>(v8210))
  t493 = (0xa * extract<7:0>(v8210))
  t494 = (0xb * extract<7:0>(v8210))
  t495 = (0xc * extract<7:0>(v8210))
  t496 = (0xd * extract<7:0>(v8210))
  t497 = (0xe * extract<7:0>(v8210))
  t498 = (0xf * extract<7:0>(v8210))
  t499 = (0x10 * extract<7:0>(v8210))
  t500 = (0x11 * extract<7:0>(v8210))
  t501 = (0x12 * extract<7:0>(v8210))
  t502 = (0x13 * extract<7:0>(v8210))
  t503 = (0x14 * extract<7:0>(v8210))
  t504 = (0x15 * extract<7:0>(v8210))
  t505 = (0x16 * extract<7:0>(v8210))
  t506 = (0x17 * extract<7:0>(v8210))
  t507 = (0x18 * extract<7:0>(v8210))
  t508 = (0x19 * extract<7:0>(v8210))
  t509 = (0x1a * extract<7:0>(v8210))
  t510 = (0x1b * extract<7:0>(v8210))
  t511 = (0x1c * extract<7:0>(v8210))
  t512 = (0x1d * extract<7:0>(v8210))
  t513 = (0x1e * extract<7:0>(v8210))
  t514 = (0x1f * extract<7:0>(v8210))
  t515 = (0x20 * extract<7:0>(v8210))
  t516 = (0x21 * extract<7:0>(v8210))
  t517 = (0x22 * extract<7:0>(v8210))
  t518 = (0x23 * extract<7:0>(v8210))
  t519 = (0x24 * extract<7:0>(v8210))
  t520 = (0x25 * extract<7:0>(v8210))
  t521 = (0x26 * extract<7:0>(v8210))
  t522 = (0x27 * extract<7:0>(v8210))
  t523 = (0x28 * extract<7:0>(v8210))
  t524 = (0x29 * extract<7:0>(v8210))
  t525 = (0x2a * extract<7:0>(v8210))
  t526 = (0x2b * extract<7:0>(v8210))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426d6b35: mov rax, qword ptr [r12]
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

    // 0x1405efec2: add r9, rsi
    r9 = v3072;

    // 0x1405efecf: sub rdx, rsi
    rdx = v3103;

    // 0x1405eff1d: sub rcx, rdx
    rcx = v3178;

    // 0x1405eff2d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1405eff3f: add rax, rdx
    rax = v3217;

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
    r11 = t4;

    // 0x1405eff96: mov ecx, edx
    rcx = t5;

    // 0x1405eff98: shr r11, cl
    r11 = t6;

    // 0x1405eff9b: xor r11, r10
    r11 = t7;

    // 0x1405effa8: mov r15, r9
    r15 = v3279;

    // 0x1405effab: xor r15, rbx
    r15 = t8;

    // 0x1405effae: imul r15, rbx
    r15 = t9;

    // 0x1405effb2: mov rdx, r15
    rdx = v3361;

    // 0x1405effb5: shr rdx, 0x3c
    rdx = t10;

    // 0x1405effb9: mov r10, r15
    r10 = v3361;

    // 0x1405effbe: shr r10, cl
    r10 = t11;

    // 0x1405effc1: mov ecx, edx
    rcx = t12;

    // 0x1405effc3: shr r10, cl
    r10 = t13;

    // 0x1405effc6: imul r11, rsi
    r11 = t14;

    // 0x1405effca: xor r10, r15
    r10 = t15;

    // 0x1405effcd: imul r10, rbx
    r10 = t16;

    // 0x1405effd1: xor r11, r10
    r11 = t17;

    // 0x1405effde: mov r14, r12
    r14 = v2673;

    // 0x1405effe5: mov r12, r9
    r12 = v3279;

    // 0x1405effe8: xor r12, r15
    r12 = t18;

    // 0x1405effeb: imul r12, r15
    r12 = t19;

    // 0x1405effef: mov rdx, r12
    rdx = v3441;

    // 0x1405efff2: shr rdx, 0x3c
    rdx = t20;

    // 0x1405efff6: mov rbx, r12
    rbx = v3441;

    // 0x1405efffb: shr rbx, cl
    rbx = t21;

    // 0x1405efffe: mov ecx, edx
    rcx = t22;

    // 0x1405f0000: shr rbx, cl
    rbx = t23;

    // 0x1405f000d: add rsi, r11
    rsi = t24;

    // 0x1405f0010: xor rbx, r12
    rbx = t25;

    // 0x1405f0013: imul rbx, r15
    rbx = t26;

    // 0x1405f0017: xor rbx, r10
    rbx = t27;

    // 0x1405f0024: mov r15, r9
    r15 = v3279;

    // 0x1405f0027: xor r15, r11
    r15 = t28;

    // 0x1405f002a: imul r15, r11
    r15 = t29;

    // 0x1405f002e: mov rdx, r15
    rdx = v3514;

    // 0x1405f0031: shr rdx, 0x3c
    rdx = t30;

    // 0x1405f0035: mov r12, r15
    r12 = v3514;

    // 0x1405f003a: shr r12, cl
    r12 = t31;

    // 0x1405f003d: mov ecx, edx
    rcx = t32;

    // 0x1405f003f: shr r12, cl
    r12 = t33;

    // 0x1405f004c: xor rcx, rbx
    rcx = t34;

    // 0x1405f004f: xor r12, r15
    r12 = t35;

    // 0x1405f0052: imul r12, r11
    r12 = t36;

    // 0x1405f0056: xor r12, r10
    r12 = t37;

    // 0x1405f0063: xor rdx, r12
    rdx = t38;

    // 0x1405f0073: or rdx, rcx
    rdx = t39;

    // 0x1405f0076: sete bl
    rbx = t40;

    // 0x1405f0083: xor r9, r11
    r9 = t41;

    // 0x1405f0086: imul r9, r11
    r9 = t42;

    // 0x1405f008a: mov rdx, r9
    rdx = v3624;

    // 0x1405f008d: shr rdx, 0x3c
    rdx = t43;

    // 0x1405f0091: mov r15, r9
    r15 = v3624;

    // 0x1405f0096: shr r15, cl
    r15 = t44;

    // 0x1405f0099: mov ecx, edx
    rcx = t45;

    // 0x1405f009b: shr r15, cl
    r15 = t46;

    // 0x1405f009e: xor r15, r9
    r15 = t47;

    // 0x1405f00a1: imul r15, r11
    r15 = t48;

    // 0x1405f00a5: xor r15, r10
    r15 = t49;

    // 0x1405f00b8: sete r9b
    r9 = t50;

    // 0x1405f00bc: and r9d, ebx
    r9 = t51;

    // 0x1405f00bf: imul r9, rsi
    r9 = t52;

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
    rbx = t53;

    // 0x1405f01a2: add rbx, 0x5b3df
    rbx = t54;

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
    rbx = t55;

    // 0x1405f0241: mov rax, r15
    rax = v4154;

    // 0x1405f0244: sub rax, rbx
    rax = t56;

    // 0x1405f0251: add r8, rax
    r8 = t57;

    // 0x1405f0254: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1405f0258: mov r9, qword ptr [rax + 0x50]
    r9 = v2054;

    // 0x1405f0266: mov r11, r9
    r11 = v4202;

    // 0x1405f0269: xor r11, r10
    r11 = t58;

    // 0x1405f026c: imul r11, r10
    r11 = t59;

    // 0x1405f0270: mov rdx, r11
    rdx = v4215;

    // 0x1405f0273: shr rdx, 0x3c
    rdx = t60;

    // 0x1405f027e: mov rsi, r11
    rsi = v4215;

    // 0x1405f0283: shr rsi, cl
    rsi = t61;

    // 0x1405f0286: mov ecx, edx
    rcx = t62;

    // 0x1405f0288: shr rsi, cl
    rsi = t63;

    // 0x1405f028f: add r8, rbx
    r8 = v4172;

    // 0x1405f0292: xor rsi, r11
    rsi = t64;

    // 0x1405f0295: imul rsi, r10
    rsi = t65;

    // 0x1405f02a3: mov rbx, r9
    rbx = v4202;

    // 0x1405f02a6: xor rbx, r11
    rbx = t66;

    // 0x1405f02a9: imul rbx, r11
    rbx = t67;

    // 0x1405f02ad: mov rdx, rbx
    rdx = v4300;

    // 0x1405f02b0: shr rdx, 0x3c
    rdx = t68;

    // 0x1405f02b4: mov r10, rbx
    r10 = v4300;

    // 0x1405f02b9: shr r10, cl
    r10 = t69;

    // 0x1405f02bc: mov ecx, edx
    rcx = t70;

    // 0x1405f02be: shr r10, cl
    r10 = t71;

    // 0x1405f02c1: xor r10, rbx
    r10 = t72;

    // 0x1405f02c4: imul r10, r11
    r10 = t73;

    // 0x1405f02c8: xor rsi, r10
    rsi = t74;

    // 0x1405f02d5: xor rcx, rsi
    rcx = t75;

    // 0x1405f02d8: mov rdi, rcx
    rdi = v4354;

    // 0x1405f02ec: mov r11, r9
    r11 = v4202;

    // 0x1405f02ef: xor r11, rsi
    r11 = t76;

    // 0x1405f02f2: imul r11, rsi
    r11 = t77;

    // 0x1405f02f6: mov rdx, r11
    rdx = v4385;

    // 0x1405f02f9: shr rdx, 0x3c
    rdx = t78;

    // 0x1405f02fd: mov rbx, r11
    rbx = v4385;

    // 0x1405f0302: shr rbx, cl
    rbx = t79;

    // 0x1405f0305: mov ecx, edx
    rcx = t80;

    // 0x1405f0307: shr rbx, cl
    rbx = t81;

    // 0x1405f030a: xor rbx, r11
    rbx = t82;

    // 0x1405f030d: imul rbx, rsi
    rbx = t83;

    // 0x1405f0311: xor rbx, r10
    rbx = t84;

    // 0x1405f031e: xor rdx, rbx
    rdx = t85;

    // 0x1405f032b: mov r13, r14
    r13 = v3923;

    // 0x1405f032e: mov r14, qword ptr [rbp - 0x18]
    r14 = v2932;

    // 0x1405f033f: sub rbx, r8
    rbx = t86;

    // 0x1405f034d: mov rcx, rdi
    rcx = v4361;

    // 0x1405f0350: or rcx, rdx
    rcx = t87;

    // 0x1405f0353: sete sil
    rsi = t88;

    // 0x1405f0361: mov r15, r9
    r15 = v4202;

    // 0x1405f0364: xor r15, r11
    r15 = t89;

    // 0x1405f0367: imul r15, r11
    r15 = t90;

    // 0x1405f036b: mov rdx, r15
    rdx = v4519;

    // 0x1405f036e: shr rdx, 0x3c
    rdx = t91;

    // 0x1405f0372: mov r12, r15
    r12 = v4519;

    // 0x1405f0377: shr r12, cl
    r12 = t92;

    // 0x1405f037a: mov ecx, edx
    rcx = t93;

    // 0x1405f037c: shr r12, cl
    r12 = t94;

    // 0x1405f0382: xor r12, r15
    r12 = t95;

    // 0x1405f0385: imul r12, r11
    r12 = t96;

    // 0x1405f0389: xor r12, r10
    r12 = t97;

    // 0x1405f0396: xor rcx, r12
    rcx = t98;

    // 0x1405f03a5: sete dl
    rdx = t99;

    // 0x1405f03ae: mov r14, rdx
    r14 = v4604;

    // 0x1405f03bf: xor r9, rsi
    r9 = t100;

    // 0x1405f03c2: imul r9, rsi
    r9 = t101;

    // 0x1405f03c6: mov rdx, r9
    rdx = v4633;

    // 0x1405f03c9: shr rdx, 0x3c
    rdx = t102;

    // 0x1405f03cd: mov rdi, r9
    rdi = v4633;

    // 0x1405f03d2: shr rdi, cl
    rdi = t103;

    // 0x1405f03d5: mov ecx, edx
    rcx = t104;

    // 0x1405f03d7: shr rdi, cl
    rdi = t105;

    // 0x1405f03da: xor rdi, r9
    rdi = t106;

    // 0x1405f03dd: imul rdi, rsi
    rdi = t107;

    // 0x1405f03e1: xor rdi, r10
    rdi = t108;

    // 0x1405f03eb: mov rax, rdi
    rax = v4678;

    // 0x1405f03ee: sub rax, r8
    rax = t109;

    // 0x1405f03f1: sub rax, rbx
    rax = v4698;

    // 0x1405f03fe: add rdi, rax
    rdi = t110;

    // 0x1405f0401: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1405f0405: mov r10, qword ptr [rax + 0xf0]
    r10 = v2406;

    // 0x1405f0416: mov r11, r10
    r11 = v4726;

    // 0x1405f0419: xor r11, rsi
    r11 = v4728;

    // 0x1405f0420: mov rdx, r11
    rdx = v4739;

    // 0x1405f0432: mov r9, r11
    r9 = v4739;

    // 0x1405f0450: mov r11, r10
    r11 = v4726;

    // 0x1405f0453: xor r11, rsi
    r11 = v4811;

    // 0x1405f045a: mov rdx, r11
    rdx = v4822;

    // 0x1405f0461: mov r12, r11
    r12 = v4822;

    // 0x1405f048f: mov r11, r10
    r11 = v4726;

    // 0x1405f0492: xor r11, rsi
    r11 = v4882;

    // 0x1405f0499: mov rdx, r11
    rdx = v4893;

    // 0x1405f04a0: mov r12, r11
    r12 = v4893;

    // 0x1405f04cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2900;

    // 0x1405f04d6: add r11, r8
    r11 = v4270;

    // 0x1405f04e3: sub rsi, r11
    rsi = t111;

    // 0x1405f0505: mov r12, r10
    r12 = v4726;

    // 0x1405f0508: xor r12, r14
    r12 = v5021;

    // 0x1405f050f: mov rdx, r12
    rdx = v5032;

    // 0x1405f0516: mov r13, r12
    r13 = v5032;

    // 0x1405f0548: mov r13, rdx
    r13 = v5099;

    // 0x1405f0555: mov r15, r10
    r15 = v4726;

    // 0x1405f0558: xor r15, r14
    r15 = v5108;

    // 0x1405f055f: mov rdx, r15
    rdx = v5119;

    // 0x1405f0566: mov r12, r15
    r12 = v5119;

    // 0x1405f0584: mov rax, r12
    rax = v5163;

    // 0x1405f0587: sub rax, r8
    rax = t112;

    // 0x1405f058a: sub rax, rbx
    rax = v5183;

    // 0x1405f058d: sub rax, rdi
    rax = v5191;

    // 0x1405f0590: sub rax, rsi
    rax = v5199;

    // 0x1405f059d: add rcx, rax
    rcx = t113;

    // 0x1405f05a0: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2673;

    // 0x1405f05a4: mov rax, qword ptr [rbx]
    rax = v2710;

    // 0x1405f05ae: add r11, rax
    r11 = t114;

    // 0x1405f05b1: add r11, rsi
    r11 = v5240;

    // 0x1405f05be: add rax, r11
    rax = t115;

    // 0x1405f05c5: mov r14, r13
    r14 = v5106;

    // 0x1405f05cc: add rax, rcx
    rax = v5258;

    // 0x1405f05d6: mov rsi, r10
    rsi = v4726;

    // 0x1405f05e7: mov rax, rsi
    rax = v5304;

    // 0x1405f05ed: mov rcx, rax
    rcx = v5315;

    // 0x1405f061d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4125;

    // 0x1405f0621: or rdi, qword ptr [rbp - 0x70]
    rdi = v3942;

    // 0x1405f0625: mov r9, rdi
    r9 = v5377;

    // 0x1405f062c: add rax, rcx
    rax = v5320;

    // 0x1405f063b: mov rsi, rax
    rsi = v5397;

    // 0x1405f0641: add rsi, rsi
    rsi = v5417;

    // 0x1405f0644: lea rcx, [rax + rdi]
    rcx = v5413;

    // 0x1405f0648: mov r8, rcx
    r8 = v5432;

    // 0x1405f064b: sub rcx, rsi
    rcx = v5432;

    // 0x1405f0651: mov rsi, rax
    rsi = v5397;

    // 0x1405f068f: mov rax, qword ptr [rbx + 8]
    rax = v2048;

    // 0x1405f0693: sub rcx, rax
    rcx = t116;

    // 0x1405f0696: add rcx, rsi
    rcx = t117;

    // 0x1405f0699: imul rcx, r9
    rcx = v5570;

    // 0x1405f069d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4604;

    // 0x1405f06a1: or rsi, qword ptr [rbp - 0x60]
    rsi = v4480;

    // 0x1405f06a5: mov r11, rsi
    r11 = v5584;

    // 0x1405f06ac: mov rbx, qword ptr [rbx + 0x88]
    rbx = v2058;

    // 0x1405f06b9: mov r8d, ebx
    r8 = t118;

    // 0x1405f06bc: and r8d, r13d
    r8 = t119;

    // 0x1405f06bf: mov edx, ebx
    rdx = t120;

    // 0x1405f06c1: and edx, 0x2b36b6
    rdx = t121;

    // 0x1405f06c7: add edx, edx
    rdx = t122;

    // 0x1405f06c9: lea r15d, [rbx + 0x22b36b6]
    r15 = t123;

    // 0x1405f06d0: and r15d, r13d
    r15 = t124;

    // 0x1405f06d3: neg edx
    rdx = t125;

    // 0x1405f06d5: add edx, ebx
    rdx = t126;

    // 0x1405f06d7: add edx, 0x22b36b6
    rdx = t127;

    // 0x1405f06dd: and edx, r13d
    rdx = t128;

    // 0x1405f06e0: mov rsi, rbx
    rsi = v5604;

    // 0x1405f06e3: shr rsi, 0x1a
    rsi = t129;

    // 0x1405f06e7: mov edi, esi
    rdi = t130;

    // 0x1405f06e9: and edi, r13d
    rdi = t131;

    // 0x1405f06ec: mov r9, rbx
    r9 = v5604;

    // 0x1405f06ef: mov r12, rbx
    r12 = v5604;

    // 0x1405f06f9: shr r9, 0x19
    r9 = t132;

    // 0x1405f06fd: and r9d, 0x37b0aaf
    r9 = t133;

    // 0x1405f0709: seta bl
    rbx = t134;

    // 0x1405f070f: adc esi, 0x3bd8557
    rsi = t135;

    // 0x1405f0715: mov r8d, esi
    r8 = t135;

    // 0x1405f0718: sub r8d, r9d
    r8 = t136;

    // 0x1405f071b: sub r8d, ebx
    r8 = t137;

    // 0x1405f071e: mov r15d, r8d
    r15 = t137;

    // 0x1405f0721: shl r8, 0x1a
    r8 = t138;

    // 0x1405f0725: or rdx, r8
    rdx = t139;

    // 0x1405f0728: and r15d, r13d
    r15 = t140;

    // 0x1405f072b: mov r8, r12
    r8 = v5707;

    // 0x1405f072e: shr r8, 0x34
    r8 = t141;

    // 0x1405f0732: shr r12, 0x33
    r12 = t142;

    // 0x1405f0736: and r12d, 0x4cf
    r12 = t143;

    // 0x1405f073d: and esi, r13d
    rsi = t144;

    // 0x1405f0740: add r9d, ebx
    r9 = t145;

    // 0x1405f0743: neg r9d
    r9 = t146;

    // 0x1405f0750: sete r13b
    r13 = t147;

    // 0x1405f0754: and r13d, ebx
    r13 = t148;

    // 0x1405f075c: seta bl
    rbx = t149;

    // 0x1405f075f: or ebx, r13d
    rbx = t150;

    // 0x1405f0762: add ebx, r12d
    rbx = t151;

    // 0x1405f0767: adc r8w, 0
    r8 = t152;

    // 0x1405f076c: sub r8d, ebx
    r8 = t153;

    // 0x1405f076f: add r8d, 0x267
    r8 = t154;

    // 0x1405f0776: shl r8, 0x34
    r8 = t155;

    // 0x1405f0784: and rdx, rsi
    rdx = t156;

    // 0x1405f0787: sub rdx, rax
    rdx = t157;

    // 0x1405f078a: add rdx, r8
    rdx = t158;

    // 0x1405f0797: imul rsi, rax
    rsi = t159;

    // 0x1405f079b: add rax, rcx
    rax = t160;

    // 0x1405f079e: sub rdx, rcx
    rdx = t161;

    // 0x1405f07a1: sub rsi, rcx
    rsi = t162;

    // 0x1405f07a8: add rax, rdx
    rax = v5993;

    // 0x1405f07ab: sub rsi, rdx
    rsi = v6009;

    // 0x1405f07ae: mov rcx, r14
    rcx = v5270;

    // 0x1405f07b1: or rcx, qword ptr [rbp - 0x58]
    rcx = v4988;

    // 0x1405f07bd: add rsi, rax
    rsi = v6021;

    // 0x1405f07c7: mov rsi, r10
    rsi = v4726;

    // 0x1405f07d8: mov rax, rsi
    rax = v6082;

    // 0x1405f07de: mov rcx, rax
    rcx = v6093;

    // 0x1405f0810: mov rdi, rax
    rdi = v6151;

    // 0x1405f0813: mov r8, rdx
    r8 = v6152;

    // 0x1405f0823: mov r13, qword ptr [rbp - 0x48]
    r13 = v4459;

    // 0x1405f0849: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x1405f084d: mov r10, qword ptr [rax + 0x30]
    r10 = v2050;

    // 0x1405f0851: sub r11, r10
    r11 = t163;

    // 0x1405f0854: imul r11, qword ptr [rbp - 0x10]
    r11 = v6223;

    // 0x1405f0859: add r10, r11
    r10 = t164;

    // 0x1405f085c: add rdi, rcx
    rdi = v6098;

    // 0x1405f0889: mov rcx, rdi
    rcx = v6243;

    // 0x1405f089c: mov rsi, rdi
    rsi = v6243;

    // 0x1405f08d2: mov rax, rdi
    rax = v6243;

    // 0x1405f0929: sub r12, r10
    r12 = t165;

    // 0x1405f092c: add r12, rax
    r12 = t166;

    // 0x1405f0941: sub rax, r10
    rax = t167;

    // 0x1405f0944: sub rax, r12
    rax = v6630;

    // 0x1405f0951: add rcx, rax
    rcx = t168;

    // 0x1405f0954: add r10, r12
    r10 = v6235;

    // 0x1405f0957: add r12, r11
    r12 = v6231;

    // 0x1405f095a: mov r11, qword ptr [rbp - 0x58]
    r11 = v4988;

    // 0x1405f0962: add r10, rcx
    r10 = v6656;

    // 0x1405f0965: add r12, rcx
    r12 = v6664;

    // 0x1405f0968: neg r12
    r12 = t169;

    // 0x1405f096b: mov r15, qword ptr [rbp - 0x68]
    r15 = v5106;

    // 0x1405f0973: add r12, r10
    r12 = v6678;

    // 0x1405f09ae: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4580;

    // 0x1405f09b5: or r10, qword ptr [rbp - 0xb8]
    r10 = t170;

    // 0x1405f09bf: mov r14, qword ptr [rbp - 0x28]
    r14 = v2673;

    // 0x1405f09c3: mov r8, qword ptr [r14 + 0xe8]
    r8 = v2051;

    // 0x1405f09ca: sub r8, rcx
    r8 = t171;

    // 0x1405f09e1: or r10, qword ptr [rbp - 0xc0]
    r10 = t172;

    // 0x1405f09e8: setne bl
    rbx = t173;

    // 0x1405f09eb: or bl, r9b
    rbx = t174;

    // 0x1405f09ee: and bl, dl
    rbx = t175;

    // 0x1405f09f0: movzx edx, bl
    rdx = t176;

    // 0x1405f09f3: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6039;

    // 0x1405f09f7: or rdx, rsi
    rdx = v6846;

    // 0x1405f09fa: imul rdx, r8
    rdx = t177;

    // 0x1405f09fe: add rdx, rcx
    rdx = t178;

    // 0x1405f0a12: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4726;

    // 0x1405f0a26: or rax, r15
    rax = v6702;

    // 0x1405f0a29: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2824;

    // 0x1405f0a2d: or rdx, qword ptr [rbp - 0x60]
    rdx = v4480;

    // 0x1405f0a31: or rdx, r11
    rdx = v6672;

    // 0x1405f0a34: or rdx, qword ptr [rbp - 0x20]
    rdx = v4125;

    // 0x1405f0a38: or rdx, rax
    rdx = v6909;

    // 0x1405f0a3b: mov r8, rax
    r8 = v6909;

    // 0x1405f0a3e: mov rax, qword ptr [rbp - 0xf8]
    rax = v2854;

    // 0x1405f0a45: or r8, rax
    r8 = v6948;

    // 0x1405f0a48: imul r8, rbx
    r8 = v6901;

    // 0x1405f0a60: mov r13, r14
    r13 = v6778;

    // 0x1405f0a63: mov r10, qword ptr [r14 + 0x100]
    r10 = v2055;

    // 0x1405f0a6a: mov rcx, qword ptr [r14 + 0x198]
    rcx = v2729;

    // 0x1405f0a71: sub r10, rcx
    r10 = t179;

    // 0x1405f0a74: mov r8, qword ptr [rbp - 0x10]
    r8 = v5377;

    // 0x1405f0a78: imul r8, r10
    r8 = v6996;

    // 0x1405f0a7c: mov r9, rdi
    r9 = v6754;

    // 0x1405f0a82: add rcx, r8
    rcx = t180;

    // 0x1405f0a85: sub r9, r8
    r9 = t181;

    // 0x1405f0a88: sub r10, r8
    r10 = t182;

    // 0x1405f0a90: add rcx, r9
    rcx = v7020;

    // 0x1405f0a93: sub r10, r9
    r10 = v7036;

    // 0x1405f0a9a: add r10, rcx
    r10 = v7048;

    // 0x1405f0a9d: mov rcx, qword ptr [r14 + 0x150]
    rcx = v2403;

    // 0x1405f0aa4: sub rcx, qword ptr [rbp - 0x88]
    rcx = t183;

    // 0x1405f0ab5: add r8, rcx
    r8 = t184;

    // 0x1405f0ab8: or rdx, qword ptr [rbp - 0x18]
    rdx = v4604;

    // 0x1405f0ac0: add rdx, qword ptr [rbp - 0x90]
    rdx = v6200;

    // 0x1405f0b0c: or rsi, r15
    rsi = v7173;

    // 0x1405f0b0f: imul r9, rsi
    r9 = v7156;

    // 0x1405f0b13: imul rsi, rbx
    rsi = v7148;

    // 0x1405f0b37: mov rsi, qword ptr [r13 + 0x170]
    rsi = v2049;

    // 0x1405f0b3e: mov rax, qword ptr [rbp - 0x100]
    rax = v3084;

    // 0x1405f0b45: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3260;

    // 0x1405f0b4c: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3584;

    // 0x1405f0b61: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5604;

    // 0x1405f0b68: mov r9, rcx
    r9 = v7252;

    // 0x1405f0b6b: and r9, rbx
    r9 = t185;

    // 0x1405f0b6e: add r9, r9
    r9 = t186;

    // 0x1405f0b71: lea r11, [rcx + rbx]
    r11 = t187;

    // 0x1405f0b75: mov r15, r11
    r15 = v7271;

    // 0x1405f0b78: sub r11, r9
    r11 = t188;

    // 0x1405f0b85: and r15, rax
    r15 = t189;

    // 0x1405f0b88: and r11, rax
    r11 = t190;

    // 0x1405f0b8b: mov r9, rcx
    r9 = v7252;

    // 0x1405f0b8e: shr r9, 0x2a
    r9 = t191;

    // 0x1405f0b92: shr rcx, 0x29
    rcx = t192;

    // 0x1405f0b96: and ecx, 0x1f2cde
    rcx = t193;

    // 0x1405f0ba1: seta al
    rax = t194;

    // 0x1405f0ba4: or eax, ecx
    rax = t195;

    // 0x1405f0ba9: mov r15, qword ptr [rbp - 0xa8]
    r15 = v5283;

    // 0x1405f0bb4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6061;

    // 0x1405f0bc3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6861;

    // 0x1405f0bce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6971;

    // 0x1405f0bf5: adc r9d, 0
    r9 = t196;

    // 0x1405f0bf9: sub r9d, eax
    r9 = t197;

    // 0x1405f0bfc: add r9d, 0x2f966f
    r9 = t198;

    // 0x1405f0c03: shl r9, 0x2a
    r9 = t199;

    // 0x1405f0c07: sub r11, rsi
    r11 = t200;

    // 0x1405f0c0a: add r11, r9
    r11 = t201;

    // 0x1405f0c0d: imul r11, qword ptr [rbp - 0x10]
    r11 = v7505;

    // 0x1405f0c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4459;

    // 0x1405f0c23: add rsi, r11
    rsi = t202;

    // 0x1405f0c2f: sub rdi, rsi
    rdi = t203;

    // 0x1405f0c37: sub rax, rsi
    rax = t204;

    // 0x1405f0c3a: sub rax, rdi
    rax = v7570;

    // 0x1405f0c47: add rcx, rax
    rcx = t205;

    // 0x1405f0c4a: add rsi, rdi
    rsi = v7528;

    // 0x1405f0c4d: add rdi, r11
    rdi = v7513;

    // 0x1405f0c50: mov r9, qword ptr [rbp - 0x58]
    r9 = v4988;

    // 0x1405f0c58: add rsi, rcx
    rsi = v7596;

    // 0x1405f0c5b: add rdi, rcx
    rdi = v7604;

    // 0x1405f0c5e: neg rdi
    rdi = t206;

    // 0x1405f0c61: mov r10, qword ptr [rbp - 0x68]
    r10 = v5106;

    // 0x1405f0c69: add rdi, rsi
    rdi = v7618;

    // 0x1405f0c73: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4154;

    // 0x1405f0c7a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4678;

    // 0x1405f0c81: sub rcx, rdx
    rcx = t207;

    // 0x1405f0c8e: add rax, rcx
    rax = t208;

    // 0x1405f0c91: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4604;

    // 0x1405f0c99: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5163;

    // 0x1405f0ca3: sub rcx, rax
    rcx = v7697;

    // 0x1405f0ca6: mov rsi, rcx
    rsi = v7705;

    // 0x1405f0cbd: add rdx, rax
    rdx = v7725;

    // 0x1405f0cd1: add rax, rcx
    rax = v7743;

    // 0x1405f0ce5: mov r8, qword ptr [rbp - 0x70]
    r8 = v3942;

    // 0x1405f0ce9: imul rax, r8
    rax = v7774;

    // 0x1405f0cf7: imul r8, rcx
    r8 = v7782;

    // 0x1405f0d0e: sub r8, rdx
    r8 = v7784;

    // 0x1405f0d23: sub r8, rsi
    r8 = v7796;

    // 0x1405f0d2d: sub r8, rcx
    r8 = v7818;

    // 0x1405f0d41: sub r8, rdi
    r8 = v7838;

    // 0x1405f0d44: mov r9, r8
    r9 = v7860;

    // 0x1405f0d5f: add rax, rdx
    rax = v7884;

    // 0x1405f0d62: add rax, rsi
    rax = v7892;

    // 0x1405f0d65: add rax, rcx
    rax = v7900;

    // 0x1405f0d68: add rax, rdi
    rax = v7908;

    // 0x1405f0d6b: add rax, r8
    rax = v7916;

    // 0x1405f0d7b: add rcx, r15
    rcx = t209;

    // 0x1405f0d7e: mov r12, r13
    r12 = v6990;

    // 0x1405f0d88: pop rbp
    rbp = v2057;

    // 0x14040bef0: mov rsp, r12
    rsp = v7950;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7369;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6708;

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
    r9 = v7393;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7068;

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
    rbx = v7107;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7648;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ec85: mov rsi, r8
    rsi = v7984;

    // 0x14008ec88: mov rax, rcx
    rax = v7978;

    // 0x14008ec8b: movabs r8, 0xb28ddc4173785ab
    r8 = 0xb28ddc4173785ab;

    // 0x14008ec95: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008ec9f: mov r10, rdx
    r10 = v8034;

    // 0x14008eca2: imul r10, r9
    r10 = t210;

    // 0x14008eca6: mov rbx, r10
    rbx = v8122;

    // 0x14008eca9: shr rbx, 0x20
    rbx = t211;

    // 0x14008ecad: mov rcx, r10
    rcx = v8122;

    // 0x14008ecb0: shr rcx, 0x3c
    rcx = t212;

    // 0x14008ecb4: shr rbx, cl
    rbx = t213;

    // 0x14008ecb7: xor rbx, r10
    rbx = t214;

    // 0x14008ecba: imul rbx, r9
    rbx = t215;

    // 0x14008ecbe: xor rbx, rdx
    rbx = t216;

    // 0x14008ecc4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008ecd7: imul rax, rbx
    rax = t217;

    // 0x14008ece5: xor rdi, rdx
    rdi = t218;

    // 0x14008ece8: xor rdi, rax
    rdi = t219;

    // 0x14008eceb: imul rbx, r8
    rbx = t220;

    // 0x14008ecf6: sub rax, rbx
    rax = t221;

    // 0x14008ecf9: mov rcx, rdi
    rcx = v8197;

    // 0x14008ecfc: call rax
    rsp = 0x7fff001fefa8;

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

    // 0x1403c2997: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426d6b46: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426d6b54: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1426d6b69: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1405efdba: push rbp
    *(uint8_t*)0x7fff001fee37 = t278;
    *(uint8_t*)0x7fff001fee36 = t279;
    *(uint8_t*)0x7fff001fee35 = t280;
    *(uint8_t*)0x7fff001fee34 = t281;
    *(uint8_t*)0x7fff001fee33 = t282;
    *(uint8_t*)0x7fff001fee32 = t283;
    *(uint8_t*)0x7fff001fee31 = t284;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405efdd9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5a1b0453acd4269;

    // 0x1405efddf: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2824;

    // 0x1405efdef: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6f33c22b3d2eb357;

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
    *(bytes<0>*)<sym> = 0x9f0501906abbac59;

    // 0x1405efe09: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1405efe19: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6f33c22b3d2eb358;

    // 0x1405efe2a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2902;

    // 0x1405efe3a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9f0501906abbac5a;

    // 0x1405efe43: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2932;

    // 0x1405efe53: cmp r13, rax
    *(bytes<0>*)<sym> = 0x5a1b0453acd426a;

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
    *(uint8_t*)0x7fff001fed42 = 0x8;
    *(uint8_t*)0x7fff001fed41 = 0xec;
    *(uint64_t*)0x7fff001fed40 = v3260;

    // 0x1405eff96: mov ecx, edx
    *(bytes<0>*)<sym> = t306;

    // 0x1405effc1: mov ecx, edx
    *(bytes<0>*)<sym> = t307;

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
    *(bytes<0>*)<sym> = t308;

    // 0x1405f003d: mov ecx, edx
    *(bytes<0>*)<sym> = t309;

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
    *(bytes<0>*)<sym> = t310;

    // 0x1405f00b5: cmp r15, rax
    *(bytes<0>*)<sym> = t311;

    // 0x1405f00bc: and r9d, ebx
    *(bytes<0>*)<sym> = t312;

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
    *(bytes<0>*)<sym> = 0x4f1486eca6dce43f;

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
    *(uint8_t*)0x7fff001fed57 = 0x40;
    *(uint8_t*)0x7fff001fed56 = 0x4;
    *(uint8_t*)0x7fff001fed55 = 0x81;
    *(uint8_t*)0x7fff001fed54 = 0xa5;
    *(uint8_t*)0x7fff001fed53 = 0x6d;
    *(uint8_t*)0x7fff001fed52 = 0x53;
    *(uint8_t*)0x7fff001fed51 = 0x20;
    *(uint64_t*)0x7fff001fed50 = v4154;

    // 0x1405f0286: mov ecx, edx
    *(bytes<0>*)<sym> = t313;

    // 0x1405f02bc: mov ecx, edx
    *(bytes<0>*)<sym> = t314;

    // 0x1405f02db: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t315;
    *(uint8_t*)0x7fff001fed7e = t316;
    *(uint8_t*)0x7fff001fed7d = t317;
    *(uint8_t*)0x7fff001fed7c = t318;
    *(uint8_t*)0x7fff001fed7b = t319;
    *(uint8_t*)0x7fff001fed7a = t320;
    *(uint8_t*)0x7fff001fed79 = t321;
    *(uint64_t*)0x7fff001fed78 = v4354;

    // 0x1405f0305: mov ecx, edx
    *(bytes<0>*)<sym> = t322;

    // 0x1405f0321: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t323;
    *(uint8_t*)0x7fff001fed76 = t324;
    *(uint8_t*)0x7fff001fed75 = t325;
    *(uint8_t*)0x7fff001fed74 = t326;
    *(uint8_t*)0x7fff001fed73 = t327;
    *(uint8_t*)0x7fff001fed72 = t328;
    *(uint8_t*)0x7fff001fed71 = t329;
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
    *(bytes<0>*)<sym> = t330;

    // 0x1405f0399: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t331;
    *(uint8_t*)0x7fff001fed86 = t332;
    *(uint8_t*)0x7fff001fed85 = t333;
    *(uint8_t*)0x7fff001fed84 = t334;
    *(uint8_t*)0x7fff001fed83 = t335;
    *(uint8_t*)0x7fff001fed82 = t336;
    *(uint8_t*)0x7fff001fed81 = t337;
    *(uint64_t*)0x7fff001fed80 = v4580;

    // 0x1405f03b1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4604;

    // 0x1405f03d5: mov ecx, edx
    *(bytes<0>*)<sym> = t338;

    // 0x1405f03e4: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t339;
    *(uint8_t*)0x7fff001fed5e = t340;
    *(uint8_t*)0x7fff001fed5d = t341;
    *(uint8_t*)0x7fff001fed5c = t342;
    *(uint8_t*)0x7fff001fed5b = t343;
    *(uint8_t*)0x7fff001fed5a = t344;
    *(uint8_t*)0x7fff001fed59 = t345;
    *(uint64_t*)0x7fff001fed58 = v4678;

    // 0x1405f042a: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x66;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0xc0;
    *(uint8_t*)0x7fff001fedec = 0x2b;
    *(uint8_t*)0x7fff001fedeb = 0xb5;
    *(uint8_t*)0x7fff001fedea = 0xd8;
    *(uint8_t*)0x7fff001fede9 = 0x7a;
    *(uint64_t*)0x7fff001fede8 = v4459;

    // 0x1405f04e9: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4988;

    // 0x1405f0537: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc98717fca427026e;

    // 0x1405f057d: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0xdd;
    *(uint8_t*)0x7fff001fed66 = 0x2f;
    *(uint8_t*)0x7fff001fed65 = 0x6c;
    *(uint8_t*)0x7fff001fed64 = 0x89;
    *(uint8_t*)0x7fff001fed63 = 0xae;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0xb4;
    *(uint64_t*)0x7fff001fed60 = v5163;

    // 0x1405f05a7: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xd1;
    *(uint8_t*)0x7fff001fed6e = 0x9d;
    *(uint8_t*)0x7fff001fed6d = 0xdd;
    *(uint8_t*)0x7fff001fed6c = 0x3d;
    *(uint8_t*)0x7fff001fed6b = 0xae;
    *(uint8_t*)0x7fff001fed6a = 0xd1;
    *(uint8_t*)0x7fff001fed69 = 0x51;
    *(uint64_t*)0x7fff001fed68 = v5227;

    // 0x1405f05c8: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5106;

    // 0x1405f05cf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t346;
    *(uint8_t*)0x7fff001fed8e = t347;
    *(uint8_t*)0x7fff001fed8d = t348;
    *(uint8_t*)0x7fff001fed8c = t349;
    *(uint8_t*)0x7fff001fed8b = t350;
    *(uint8_t*)0x7fff001fed8a = t351;
    *(uint8_t*)0x7fff001fed89 = t352;
    *(uint64_t*)0x7fff001fed88 = v5283;

    // 0x1405f0628: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5377;

    // 0x1405f0675: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f067d: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f06a8: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5584;

    // 0x1405f06b9: mov r8d, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1405f06bc: and r8d, r13d
    *(bytes<0>*)<sym> = t354;

    // 0x1405f06bf: mov edx, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1405f06c1: and edx, 0x2b36b6
    *(bytes<0>*)<sym> = t355;

    // 0x1405f06c7: add edx, edx
    *(bytes<0>*)<sym> = t356;

    // 0x1405f06c9: lea r15d, [rbx + 0x22b36b6]
    *(bytes<0>*)<sym> = t357;

    // 0x1405f06d0: and r15d, r13d
    *(bytes<0>*)<sym> = t358;

    // 0x1405f06d3: neg edx
    *(bytes<0>*)<sym> = t359;

    // 0x1405f06d5: add edx, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x1405f06d7: add edx, 0x22b36b6
    *(bytes<0>*)<sym> = t361;

    // 0x1405f06dd: and edx, r13d
    *(bytes<0>*)<sym> = t362;

    // 0x1405f06e7: mov edi, esi
    *(bytes<0>*)<sym> = t363;

    // 0x1405f06e9: and edi, r13d
    *(bytes<0>*)<sym> = t364;

    // 0x1405f06f2: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t365;
    *(uint8_t*)0x7fff001fed96 = t366;
    *(uint8_t*)0x7fff001fed95 = t367;
    *(uint8_t*)0x7fff001fed94 = t368;
    *(uint8_t*)0x7fff001fed93 = t369;
    *(uint8_t*)0x7fff001fed92 = t370;
    *(uint8_t*)0x7fff001fed91 = t371;
    *(uint64_t*)0x7fff001fed90 = v5604;

    // 0x1405f06fd: and r9d, 0x37b0aaf
    *(bytes<0>*)<sym> = t372;

    // 0x1405f0706: cmp edx, r15d
    *(bytes<0>*)<sym> = t373;

    // 0x1405f070c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x1405f070f: adc esi, 0x3bd8557
    *(bytes<0>*)<sym> = t375;

    // 0x1405f0718: sub r8d, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x1405f071b: sub r8d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x1405f0728: and r15d, r13d
    *(bytes<0>*)<sym> = t378;

    // 0x1405f0736: and r12d, 0x4cf
    *(bytes<0>*)<sym> = t379;

    // 0x1405f073d: and esi, r13d
    *(bytes<0>*)<sym> = t380;

    // 0x1405f0740: add r9d, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x1405f0743: neg r9d
    *(bytes<0>*)<sym> = t382;

    // 0x1405f0749: test r9d, 0x3ffffff
    *(bytes<0>*)<sym> = t383;

    // 0x1405f0754: and r13d, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x1405f0759: cmp r15d, esi
    *(bytes<0>*)<sym> = t385;

    // 0x1405f075f: or ebx, r13d
    *(bytes<0>*)<sym> = t386;

    // 0x1405f0762: add ebx, r12d
    *(bytes<0>*)<sym> = t387;

    // 0x1405f0765: cmp esi, edi
    *(bytes<0>*)<sym> = t388;

    // 0x1405f076c: sub r8d, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x1405f076f: add r8d, 0x267
    *(bytes<0>*)<sym> = t390;

    // 0x1405f07b5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6039;

    // 0x1405f07c0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t391;
    *(uint8_t*)0x7fff001fed9e = t392;
    *(uint8_t*)0x7fff001fed9d = t393;
    *(uint8_t*)0x7fff001fed9c = t394;
    *(uint8_t*)0x7fff001fed9b = t395;
    *(uint8_t*)0x7fff001fed9a = t396;
    *(uint8_t*)0x7fff001fed99 = t397;
    *(uint64_t*)0x7fff001fed98 = v6061;

    // 0x1405f07f3: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4726;

    // 0x1405f082e: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x8;
    *(uint8_t*)0x7fff001fedae = 0x3;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0x14;
    *(uint8_t*)0x7fff001fedab = 0x90;
    *(uint8_t*)0x7fff001fedaa = 0x8c;
    *(uint8_t*)0x7fff001feda9 = 0xc2;
    *(uint64_t*)0x7fff001feda8 = v6179;

    // 0x1405f0842: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v6200;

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
    *(uint64_t*)0x7fff001fedf8 = v6790;

    // 0x1405f09f0: movzx edx, bl
    *(bytes<0>*)<sym> = t398;
    *(bytes<0>*)<sym> = t399;

    // 0x1405f0a01: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t400;
    *(uint8_t*)0x7fff001fee06 = t401;
    *(uint8_t*)0x7fff001fee05 = t402;
    *(uint8_t*)0x7fff001fee04 = t403;
    *(uint8_t*)0x7fff001fee03 = t404;
    *(uint8_t*)0x7fff001fee02 = t405;
    *(uint8_t*)0x7fff001fee01 = t406;
    *(uint64_t*)0x7fff001fee00 = v6861;

    // 0x1405f0a5c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6971;

    // 0x1405f0b53: mov qword ptr [r11 + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xec;
    *(uint64_t*)0x7fff001ff008 = v7235;

    // 0x1405f0b96: and ecx, 0x1f2cde
    *(bytes<0>*)<sym> = t407;

    // 0x1405f0b9e: cmp r11, r15
    *(bytes<0>*)<sym> = t408;

    // 0x1405f0ba4: or eax, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x1405f0ba6: cmp r15, rbx
    *(bytes<0>*)<sym> = t410;

    // 0x1405f0bb0: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t411;
    *(uint8_t*)0x7fff001fee46 = t412;
    *(uint8_t*)0x7fff001fee45 = t413;
    *(uint8_t*)0x7fff001fee44 = t414;
    *(uint8_t*)0x7fff001fee43 = t415;
    *(uint8_t*)0x7fff001fee42 = t416;
    *(uint8_t*)0x7fff001fee41 = t417;
    *(uint64_t*)0x7fff001fee40 = v7356;

    // 0x1405f0bbb: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v7369;

    // 0x1405f0bbf: mov qword ptr [r13 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t425;
    *(uint8_t*)0x7fff001fee76 = t426;
    *(uint8_t*)0x7fff001fee75 = t427;
    *(uint8_t*)0x7fff001fee74 = t428;
    *(uint8_t*)0x7fff001fee73 = t429;
    *(uint8_t*)0x7fff001fee72 = t430;
    *(uint8_t*)0x7fff001fee71 = t431;
    *(uint64_t*)0x7fff001fee70 = v6708;

    // 0x1405f0bc7: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t432;
    *(uint8_t*)0x7fff001fef2e = t433;
    *(uint8_t*)0x7fff001fef2d = t434;
    *(uint8_t*)0x7fff001fef2c = t435;
    *(uint8_t*)0x7fff001fef2b = t436;
    *(uint8_t*)0x7fff001fef2a = t437;
    *(uint8_t*)0x7fff001fef29 = t438;
    *(uint64_t*)0x7fff001fef28 = v7393;

    // 0x1405f0bd2: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7406;

    // 0x1405f0bd9: mov qword ptr [r13 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t439;
    *(uint8_t*)0x7fff001fef46 = t440;
    *(uint8_t*)0x7fff001fef45 = t441;
    *(uint8_t*)0x7fff001fef44 = t442;
    *(uint8_t*)0x7fff001fef43 = t443;
    *(uint8_t*)0x7fff001fef42 = t444;
    *(uint8_t*)0x7fff001fef41 = t445;
    *(uint64_t*)0x7fff001fef40 = v7068;

    // 0x1405f0be0: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x7f;
    *(uint8_t*)0x7fff001fef94 = 0xff;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x1f;
    *(uint8_t*)0x7fff001fef91 = 0xf0;
    *(uint64_t*)0x7fff001fef90 = v7107;

    // 0x1405f0be7: mov qword ptr [r13 + 0x160], r14
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7213;

    // 0x1405f0bee: mov qword ptr [r13 + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v7223;

    // 0x1405f0bf5: adc r9d, 0
    *(bytes<0>*)<sym> = t446;

    // 0x1405f0bf9: sub r9d, eax
    *(bytes<0>*)<sym> = t447;

    // 0x1405f0bfc: add r9d, 0x2f966f
    *(bytes<0>*)<sym> = t448;

    // 0x1405f0c6c: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t449;
    *(uint8_t*)0x7fff001fefb6 = t450;
    *(uint8_t*)0x7fff001fefb5 = t451;
    *(uint8_t*)0x7fff001fefb4 = t452;
    *(uint8_t*)0x7fff001fefb3 = t453;
    *(uint8_t*)0x7fff001fefb2 = t454;
    *(uint8_t*)0x7fff001fefb1 = t455;
    *(uint64_t*)0x7fff001fefb0 = v7648;

    // 0x1405f0cd4: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7755;

    // 0x14040bef3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x14040bef8;

    // 0x14040bf00: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x14040bf04;

    // 0x14008ec7c: push r14
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v7990;

    // 0x14008ec7e: push rsi
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v7998;

    // 0x14008ec7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t470;
    *(uint8_t*)0x7fff001fefe6 = t471;
    *(uint8_t*)0x7fff001fefe5 = t472;
    *(uint8_t*)0x7fff001fefe4 = t473;
    *(uint8_t*)0x7fff001fefe3 = t474;
    *(uint8_t*)0x7fff001fefe2 = t475;
    *(uint8_t*)0x7fff001fefe1 = t476;
    *(uint64_t*)0x7fff001fefe0 = v8030;

    // 0x14008ec80: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v8028;

    // 0x14008ecc1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff067 = t477;
    *(uint8_t*)0x7fff001ff066 = t478;
    *(uint8_t*)0x7fff001ff065 = t479;
    *(uint8_t*)0x7fff001ff064 = t480;
    *(uint8_t*)0x7fff001ff063 = t481;
    *(uint8_t*)0x7fff001ff062 = t482;
    *(uint8_t*)0x7fff001ff061 = t483;
    *(uint64_t*)0x7fff001ff060 = v8114;

    // 0x14008ecfc: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xec;
    *(uint64_t*)0x7fff001fefa8 = 0x14008ecfe;

    // 0x46e90ba2922c5677: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t484;
    *(uint8_t*)0x46e90ba2922c5677 = t484;

    // 0x46e90ba2922c5679: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t485;
    *(uint8_t*)0x46e90ba2922c5677 = t485;

    // 0x46e90ba2922c567b: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t486;
    *(uint8_t*)0x46e90ba2922c5677 = t486;

    // 0x46e90ba2922c567d: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t487;
    *(uint8_t*)0x46e90ba2922c5677 = t487;

    // 0x46e90ba2922c567f: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t488;
    *(uint8_t*)0x46e90ba2922c5677 = t488;

    // 0x46e90ba2922c5681: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t489;
    *(uint8_t*)0x46e90ba2922c5677 = t489;

    // 0x46e90ba2922c5683: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t490;
    *(uint8_t*)0x46e90ba2922c5677 = t490;

    // 0x46e90ba2922c5685: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t491;
    *(uint8_t*)0x46e90ba2922c5677 = t491;

    // 0x46e90ba2922c5687: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t492;
    *(uint8_t*)0x46e90ba2922c5677 = t492;

    // 0x46e90ba2922c5689: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t493;
    *(uint8_t*)0x46e90ba2922c5677 = t493;

    // 0x46e90ba2922c568b: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t494;
    *(uint8_t*)0x46e90ba2922c5677 = t494;

    // 0x46e90ba2922c568d: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t495;
    *(uint8_t*)0x46e90ba2922c5677 = t495;

    // 0x46e90ba2922c568f: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t496;
    *(uint8_t*)0x46e90ba2922c5677 = t496;

    // 0x46e90ba2922c5691: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t497;
    *(uint8_t*)0x46e90ba2922c5677 = t497;

    // 0x46e90ba2922c5693: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t498;
    *(uint8_t*)0x46e90ba2922c5677 = t498;

    // 0x46e90ba2922c5695: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t499;
    *(uint8_t*)0x46e90ba2922c5677 = t499;

    // 0x46e90ba2922c5697: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t500;
    *(uint8_t*)0x46e90ba2922c5677 = t500;

    // 0x46e90ba2922c5699: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t501;
    *(uint8_t*)0x46e90ba2922c5677 = t501;

    // 0x46e90ba2922c569b: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t502;
    *(uint8_t*)0x46e90ba2922c5677 = t502;

    // 0x46e90ba2922c569d: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t503;
    *(uint8_t*)0x46e90ba2922c5677 = t503;

    // 0x46e90ba2922c569f: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t504;
    *(uint8_t*)0x46e90ba2922c5677 = t504;

    // 0x46e90ba2922c56a1: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t505;
    *(uint8_t*)0x46e90ba2922c5677 = t505;

    // 0x46e90ba2922c56a3: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t506;
    *(uint8_t*)0x46e90ba2922c5677 = t506;

    // 0x46e90ba2922c56a5: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t507;
    *(uint8_t*)0x46e90ba2922c5677 = t507;

    // 0x46e90ba2922c56a7: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t508;
    *(uint8_t*)0x46e90ba2922c5677 = t508;

    // 0x46e90ba2922c56a9: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t509;
    *(uint8_t*)0x46e90ba2922c5677 = t509;

    // 0x46e90ba2922c56ab: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t510;
    *(uint8_t*)0x46e90ba2922c5677 = t510;

    // 0x46e90ba2922c56ad: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t511;
    *(uint8_t*)0x46e90ba2922c5677 = t511;

    // 0x46e90ba2922c56af: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t512;
    *(uint8_t*)0x46e90ba2922c5677 = t512;

    // 0x46e90ba2922c56b1: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t513;
    *(uint8_t*)0x46e90ba2922c5677 = t513;

    // 0x46e90ba2922c56b3: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t514;
    *(uint8_t*)0x46e90ba2922c5677 = t514;

    // 0x46e90ba2922c56b5: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t515;
    *(uint8_t*)0x46e90ba2922c5677 = t515;

    // 0x46e90ba2922c56b7: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t516;
    *(uint8_t*)0x46e90ba2922c5677 = t516;

    // 0x46e90ba2922c56b9: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t517;
    *(uint8_t*)0x46e90ba2922c5677 = t517;

    // 0x46e90ba2922c56bb: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t518;
    *(uint8_t*)0x46e90ba2922c5677 = t518;

    // 0x46e90ba2922c56bd: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t519;
    *(uint8_t*)0x46e90ba2922c5677 = t519;

    // 0x46e90ba2922c56bf: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t520;
    *(uint8_t*)0x46e90ba2922c5677 = t520;

    // 0x46e90ba2922c56c1: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t521;
    *(uint8_t*)0x46e90ba2922c5677 = t521;

    // 0x46e90ba2922c56c3: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t522;
    *(uint8_t*)0x46e90ba2922c5677 = t522;

    // 0x46e90ba2922c56c5: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t523;
    *(uint8_t*)0x46e90ba2922c5677 = t523;

    // 0x46e90ba2922c56c7: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t524;
    *(uint8_t*)0x46e90ba2922c5677 = t524;

    // 0x46e90ba2922c56c9: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t525;
    *(uint8_t*)0x46e90ba2922c5677 = t525;

    // 0x46e90ba2922c56cb: add byte ptr [rax], al
    *(uint8_t*)0x46e90ba2922c5677 = t526;
    *(uint8_t*)0x46e90ba2922c5677 = t526;
```
