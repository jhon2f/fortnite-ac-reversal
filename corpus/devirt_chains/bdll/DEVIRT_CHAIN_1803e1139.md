# Devirtualized pseudocode — chain bdll_1803e1139

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e1139` |
| seed | `0xfbc72e701f9f3c49` |
| insns_emulated | `4000` |
| expected_insns | `819` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x185e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 789 |
| raw mem_writes | 7246 |
| stmts after lifting | 8035 |
| constant-only writes before fold | 7194 |
| constant-only writes after fold  | 7194 |
| byte-stores coalesced | 98 |
| stmts killed by DCE | 6659 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x3e8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1860
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2889)
    t2 = (v2900 + v2893)
    t3 = (v2960 + v2908)
    t4 = (v3278 + v3284)
    t5 = (v3292 + v3156)
    t6 = (v3377 - v3308)
    t7 = (v3393 + v3308)
    t8 = (v3425 ^ v3423)
    t9 = (v3427 * v3423)
   t10 = (v3438 >> 0x3c)
   t11 = (v3447 >> 0x20)
   t12 = (v3449 >> (zext<64>(extract<7:0>(v3440)) & 0x3f))
   t13 = (v3465 ^ v3463)
   t14 = (v3467 * v3463)
   t15 = (v3478 >> 0x3c)
   t16 = (v3487 >> 0x20)
   t17 = (v3489 >> (zext<64>(extract<7:0>(v3480)) & 0x3f))
   t18 = (v3456 ^ v3434)
   t19 = (v3503 * v3423)
   t20 = (v3496 ^ v3474)
   t21 = (v3514 * v3463)
   t22 = (v3521 ^ v3510)
   t23 = (v3532 ^ v3525)
   t24 = (v3556 ^ v3554)
   t25 = (v3558 * v3554)
   t26 = (v3569 >> 0x3c)
   t27 = (v3578 >> 0x20)
   t28 = (v3580 >> (zext<64>(extract<7:0>(v3571)) & 0x3f))
   t29 = (v3587 ^ v3565)
   t30 = (v3594 * v3554)
   t31 = (v3601 ^ v3510)
   t32 = (v3612 ^ v3605)
   t33 = (v3614 | v3541)
   t34 = concat(0x0, ((v3644 == 1) ? 0x1 : 0x0))
   t35 = (v3650 ^ v3648)
   t36 = (v3665 * v3648)
   t37 = (v3676 >> 0x3c)
   t38 = (v3685 >> 0x20)
   t39 = (v3687 >> (zext<64>(extract<7:0>(v3678)) & 0x3f))
   t40 = (v3694 ^ v3672)
   t41 = (v3701 * v3648)
   t42 = (v3708 ^ v3510)
   t43 = (v3719 ^ v3712)
   t44 = concat(0x0, ((v3726 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3743)
   t46 = (v3762 * v3744)
   t47 = (v3764 + v2234)
   t48 = (v4111 ^ v4109)
   t49 = (v4113 * v4109)
   t50 = (v4124 >> 0x3c)
   t51 = (v4133 >> 0x20)
   t52 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
   t53 = (v4142 ^ v4120)
   t54 = (v4149 * v4109)
   t55 = (v4156 ^ v3510)
   t56 = (v4182 ^ v4180)
   t57 = (v4184 * v4180)
   t58 = (v4195 >> 0x3c)
   t59 = (v4204 >> 0x20)
   t60 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t61 = (v4213 ^ v4191)
   t62 = (v4229 ^ v4227)
   t63 = (v4231 * v4227)
   t64 = (v4242 >> 0x3c)
   t65 = (v4251 >> 0x20)
   t66 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t67 = (v4220 * v4180)
   t68 = (v4260 ^ v4238)
   t69 = (v4271 * v4227)
   t70 = (v4278 ^ v4267)
   t71 = (v4291 ^ v4289)
   t72 = (v4293 * v4289)
   t73 = (v4304 >> 0x3c)
   t74 = (v4313 >> 0x20)
   t75 = (v4315 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t76 = (v4329 ^ v4282)
   t77 = (v4322 ^ v4300)
   t78 = (v4338 * v4289)
   t79 = (v4345 ^ v4267)
   t80 = (v4356 ^ v4349)
   t81 = (v4358 | v4331)
   t82 = (v4374 ^ v4372)
   t83 = (v4387 * v4372)
   t84 = (v4398 >> 0x3c)
   t85 = (v4407 >> 0x20)
   t86 = (v4409 >> (zext<64>(extract<7:0>(v4400)) & 0x3f))
   t87 = (v4416 ^ v4394)
   t88 = (v4423 * v4372)
   t89 = (v4430 ^ v4267)
   t90 = (v4441 ^ v4434)
   t91 = (v4450 + v4167)
   t92 = (v4452 * v3744)
   t93 = (v4486 - v4460)
   t94 = (v4443 | v4365)
   t95 = concat(0x0, ((v4512 == 1) ? 0x1 : 0x0))
   t96 = (v4520 ^ v4518)
   t97 = (v4522 * v4518)
   t98 = (v4533 >> 0x3c)
   t99 = (v4542 >> 0x20)
  t100 = (v4544 >> (zext<64>(extract<7:0>(v4535)) & 0x3f))
  t101 = (v4551 ^ v4529)
  t102 = (v4558 * v4518)
  t103 = (v4565 ^ v4267)
  t104 = (v4496 + v4460)
  t105 = (v4595 - v4587)
  t106 = (v4605 + v4597)
  t107 = zext<?>(v4657)
  t108 = (v4607 * v4658)
  t109 = (v4703 + v4587)
  t110 = (v4696 - v4707)
  t111 = (v4723 + v4715)
  t112 = (v4733 + v4707)
  t113 = (v4765 - v4748)
  t114 = (v4834 - v4748)
  t115 = (v5200 - v4748)
  t116 = (v5231 + v5223)
  t117 = (v4748 + v3798)
  t118 = (v5265 + v5257)
  t119 = (v5320 - v5322)
  t120 = (v5324 + v5313)
  t121 = (v5340 + v5332)
  t122 = (v5371 & v5369)
  t123 = (v5373 - v5322)
  t124 = (v5380 + v5388)
  t125 = (v5398 | v4658)
  t126 = (v5342 * v5400)
  t127 = (v5390 - v5407)
  t128 = (v5322 + v5425)
  t129 = -(v5425)
  t130 = (v5470 | v3534)
  t131 = -(v5479)
  t132 = concat(extract<63:8>(v5407), 0x40)
  t133 = (v5472 | v3614)
  t134 = concat(0x0, ((v5527 == 0) ? 0x1 : 0x0))
  t135 = concat(0x0, (0x40 & ((v5527 == 0) ? 0x1 : 0x0)))
  t136 = zext<?>(v5539)
  t137 = (v5540 | v5400)
  t138 = (v5542 * v5483)
  t139 = (v5562 - v5479)
  t140 = (v5564 + v5555)
  t141 = (v5572 - v5549)
  t142 = (v5588 + v5580)
  t143 = (v5610 + v5602)
  t144 = -(v5602)
  t145 = (v5644 - v5651)
  t146 = (v5661 + v5653)
  t147 = (v5663 * v5400)
  t148 = (v5682 ^ v5694)
  t149 = (v5703 - v5651)
  t150 = (v5705 - v5690)
  t151 = (v5651 + v5725)
  t152 = -(v5725)
  t153 = (v5791 * v5784)
  t154 = (v5797 + v5793)
  t155 = (v5799 * v3152)
  t156 = (v5811 - v5813)
  t157 = (v5815 * v5400)
  t158 = (v5827 - v5813)
  t159 = (v5829 - v5823)
  t160 = (v5813 + v5849)
  t161 = -(v5849)
  t162 = (v5897 | v4468)
  t163 = (v5899 | v4658)
  t164 = (v5913 | v5906)
  t165 = (v5915 * v5889)
  t166 = (v5926 - v5922)
  t167 = (v5889 - v5922)
  t168 = zext<?>(v6003)
  t169 = concat(extract<63:8>(v5753), 0x0)
  t170 = concat(extract<63:8>(v5753), v2856)
  t171 = (v6187 & v6185)
  t172 = (v6196 | v6189)
  t173 = (v6205 * v6198)
  t174 = (v6211 * v6198)
  t175 = (v6328 + v6213)
  t176 = (v6342 * v6330)
  t177 = (v6207 + v6349)
  t178 = (v6213 - v6361)
  t179 = (v6378 + v6189)
  t180 = (v6388 + v6380)
  t181 = (v6361 + v6406)
  t182 = (v6330 - v6410)
  t183 = (v6443 | v6189)
  t184 = (v6452 * v6445)
  t185 = (v6454 + v6380)
  t186 = (v6474 - v6406)
  t187 = (v6406 + v6353)
  t188 = (v6561 - v6563)
  t189 = (v6575 + v6563)
  t190 = (v6587 - v6579)
  t191 = (v6597 + v6589)
  t192 = (v6599 * v6338)
  t193 = (v6607 + v6579)
  t194 = (v6619 - v6611)
  t195 = (v6611 + v3798)
  t196 = (v6637 + v6629)
  t197 = (v6670 * v3744)
  t198 = (v6676 + v6672)
  t199 = (v6672 - v6686)
  t200 = (v6698 + v6690)
  t201 = (v6700 * v6338)
  t202 = (v6690 - v6708)
  t203 = (v6720 + v6712)
  t204 = (v6712 - v6730)
  t205 = (v6742 + v6734)
  t206 = (v6764 + v6756)
  t207 = (v6786 + v6778)
  t208 = (v6686 + v3779)
  t209 = (v6800 + v6708)
  t210 = (v6808 + v6730)
  t211 = (v6840 + v6039)
  t212 = (v6856 + v6848)
  t213 = extract<63:56>(v2059)
  t214 = extract<55:48>(v2059)
  t215 = extract<47:40>(v2059)
  t216 = extract<39:32>(v2059)
  t217 = extract<31:24>(v2059)
  t218 = extract<23:16>(v2059)
  t219 = extract<15:8>(v2059)
  t220 = extract<63:56>(v2050)
  t221 = extract<55:48>(v2050)
  t222 = extract<47:40>(v2050)
  t223 = extract<39:32>(v2050)
  t224 = extract<31:24>(v2050)
  t225 = extract<23:16>(v2050)
  t226 = extract<15:8>(v2050)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2049)
  t242 = extract<55:48>(v2049)
  t243 = extract<47:40>(v2049)
  t244 = extract<39:32>(v2049)
  t245 = extract<31:24>(v2049)
  t246 = extract<23:16>(v2049)
  t247 = extract<15:8>(v2049)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2051)
  t263 = extract<55:48>(v2051)
  t264 = extract<47:40>(v2051)
  t265 = extract<39:32>(v2051)
  t266 = extract<31:24>(v2051)
  t267 = extract<23:16>(v2051)
  t268 = extract<15:8>(v2051)
  t269 = extract<63:56>(v2247)
  t270 = extract<55:48>(v2247)
  t271 = extract<47:40>(v2247)
  t272 = extract<39:32>(v2247)
  t273 = extract<31:24>(v2247)
  t274 = extract<23:16>(v2247)
  t275 = extract<15:8>(v2247)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v2792)
  t298 = extract<55:48>(v2792)
  t299 = extract<47:40>(v2792)
  t300 = extract<39:32>(v2792)
  t301 = extract<31:24>(v2792)
  t302 = extract<23:16>(v2792)
  t303 = extract<15:8>(v2792)
  t304 = extract<63:56>(v3534)
  t305 = extract<55:48>(v3534)
  t306 = extract<47:40>(v3534)
  t307 = extract<39:32>(v3534)
  t308 = extract<31:24>(v3534)
  t309 = extract<23:16>(v3534)
  t310 = extract<15:8>(v3534)
  t311 = extract<63:56>(v3614)
  t312 = extract<55:48>(v3614)
  t313 = extract<47:40>(v3614)
  t314 = extract<39:32>(v3614)
  t315 = extract<31:24>(v3614)
  t316 = extract<23:16>(v3614)
  t317 = extract<15:8>(v3614)
  t318 = extract<63:56>(v3421)
  t319 = extract<55:48>(v3421)
  t320 = extract<47:40>(v3421)
  t321 = extract<39:32>(v3421)
  t322 = extract<31:24>(v3421)
  t323 = extract<23:16>(v3421)
  t324 = extract<15:8>(v3421)
  t325 = extract<63:56>(v3721)
  t326 = extract<55:48>(v3721)
  t327 = extract<47:40>(v3721)
  t328 = extract<39:32>(v3721)
  t329 = extract<31:24>(v3721)
  t330 = extract<23:16>(v3721)
  t331 = extract<15:8>(v3721)
  t332 = (extract<31:0>(v3741) & extract<31:0>(v3646))
  t333 = extract<63:56>(v3744)
  t334 = extract<55:48>(v3744)
  t335 = extract<47:40>(v3744)
  t336 = extract<39:32>(v3744)
  t337 = extract<31:24>(v3743)
  t338 = extract<23:16>(v3743)
  t339 = extract<15:8>(v3743)
  t340 = extract<63:56>(v3779)
  t341 = extract<55:48>(v3779)
  t342 = extract<47:40>(v3779)
  t343 = extract<39:32>(v3779)
  t344 = extract<31:24>(v3779)
  t345 = extract<23:16>(v3779)
  t346 = extract<15:8>(v3779)
  t347 = extract<63:56>(v3813)
  t348 = extract<55:48>(v3813)
  t349 = extract<47:40>(v3813)
  t350 = extract<39:32>(v3813)
  t351 = extract<31:24>(v3813)
  t352 = extract<23:16>(v3813)
  t353 = extract<15:8>(v3813)
  t354 = extract<63:56>(v3826)
  t355 = extract<55:48>(v3826)
  t356 = extract<47:40>(v3826)
  t357 = extract<39:32>(v3826)
  t358 = extract<31:24>(v3826)
  t359 = extract<23:16>(v3826)
  t360 = extract<15:8>(v3826)
  t361 = extract<63:56>(v3839)
  t362 = extract<55:48>(v3839)
  t363 = extract<47:40>(v3839)
  t364 = extract<39:32>(v3839)
  t365 = extract<31:24>(v3839)
  t366 = extract<23:16>(v3839)
  t367 = extract<15:8>(v3839)
  t368 = extract<63:56>(v3852)
  t369 = extract<55:48>(v3852)
  t370 = extract<47:40>(v3852)
  t371 = extract<39:32>(v3852)
  t372 = extract<31:24>(v3852)
  t373 = extract<23:16>(v3852)
  t374 = extract<15:8>(v3852)
  t375 = extract<63:56>(v3865)
  t376 = extract<55:48>(v3865)
  t377 = extract<47:40>(v3865)
  t378 = extract<39:32>(v3865)
  t379 = extract<31:24>(v3865)
  t380 = extract<23:16>(v3865)
  t381 = extract<15:8>(v3865)
  t382 = extract<63:56>(v3878)
  t383 = extract<55:48>(v3878)
  t384 = extract<47:40>(v3878)
  t385 = extract<39:32>(v3878)
  t386 = extract<31:24>(v3878)
  t387 = extract<23:16>(v3878)
  t388 = extract<15:8>(v3878)
  t389 = extract<63:56>(v4160)
  t390 = extract<55:48>(v4160)
  t391 = extract<47:40>(v4160)
  t392 = extract<39:32>(v4160)
  t393 = extract<31:24>(v4160)
  t394 = extract<23:16>(v4160)
  t395 = extract<15:8>(v4160)
  t396 = extract<63:56>(v3811)
  t397 = extract<55:48>(v3811)
  t398 = extract<47:40>(v3811)
  t399 = extract<39:32>(v3811)
  t400 = extract<31:24>(v3811)
  t401 = extract<23:16>(v3811)
  t402 = extract<15:8>(v3811)
  t403 = extract<63:56>(v4569)
  t404 = extract<55:48>(v4569)
  t405 = extract<47:40>(v4569)
  t406 = extract<39:32>(v4569)
  t407 = extract<31:24>(v4569)
  t408 = extract<23:16>(v4569)
  t409 = extract<15:8>(v4569)
  t410 = (extract<31:0>(v4516) & 0x1)
  t411 = extract<63:56>(v4658)
  t412 = extract<55:48>(v4658)
  t413 = extract<47:40>(v4658)
  t414 = extract<39:32>(v4658)
  t415 = extract<31:24>(v4657)
  t416 = extract<23:16>(v4657)
  t417 = extract<15:8>(v4657)
  t418 = extract<63:56>(v5292)
  t419 = extract<55:48>(v5292)
  t420 = extract<47:40>(v5292)
  t421 = extract<39:32>(v5292)
  t422 = extract<31:24>(v5292)
  t423 = extract<23:16>(v5292)
  t424 = extract<15:8>(v5292)
  t425 = (0x40 & ((v5527 == 0) ? 0x1 : 0x0))
  t426 = zext<?>(v5538)
  t427 = (0x41 & extract<31:0>(v5906))
  t428 = extract<63:56>(v6039)
  t429 = extract<55:48>(v6039)
  t430 = extract<47:40>(v6039)
  t431 = extract<39:32>(v6039)
  t432 = extract<31:24>(v6039)
  t433 = extract<23:16>(v6039)
  t434 = extract<15:8>(v6039)
  t435 = extract<63:56>(v5462)
  t436 = extract<55:48>(v5462)
  t437 = extract<47:40>(v5462)
  t438 = extract<39:32>(v5462)
  t439 = extract<31:24>(v5462)
  t440 = extract<23:16>(v5462)
  t441 = extract<15:8>(v5462)
  t442 = extract<63:56>(v5632)
  t443 = extract<55:48>(v5632)
  t444 = extract<47:40>(v5632)
  t445 = extract<39:32>(v5632)
  t446 = extract<31:24>(v5632)
  t447 = extract<23:16>(v5632)
  t448 = extract<15:8>(v5632)
  t449 = extract<63:56>(v5753)
  t450 = extract<55:48>(v5753)
  t451 = extract<47:40>(v5753)
  t452 = extract<39:32>(v5753)
  t453 = extract<31:24>(v5753)
  t454 = extract<23:16>(v5753)
  t455 = extract<15:8>(v5753)
  t456 = extract<63:56>(v5807)
  t457 = extract<55:48>(v5807)
  t458 = extract<47:40>(v5807)
  t459 = extract<39:32>(v5807)
  t460 = extract<31:24>(v5807)
  t461 = extract<23:16>(v5807)
  t462 = extract<15:8>(v5807)
  t463 = extract<63:56>(v5877)
  t464 = extract<55:48>(v5877)
  t465 = extract<47:40>(v5877)
  t466 = extract<39:32>(v5877)
  t467 = extract<31:24>(v5877)
  t468 = extract<23:16>(v5877)
  t469 = extract<15:8>(v5877)
  t470 = extract<63:56>(v5990)
  t471 = extract<55:48>(v5990)
  t472 = extract<47:40>(v5990)
  t473 = extract<39:32>(v5990)
  t474 = extract<31:24>(v5990)
  t475 = extract<23:16>(v5990)
  t476 = extract<15:8>(v5990)
  t477 = extract<63:56>(v6542)
  t478 = extract<55:48>(v6542)
  t479 = extract<47:40>(v6542)
  t480 = extract<39:32>(v6542)
  t481 = extract<31:24>(v6542)
  t482 = extract<23:16>(v6542)
  t483 = extract<15:8>(v6542)
  t484 = extract<63:56>(v6651)
  t485 = extract<55:48>(v6651)
  t486 = extract<47:40>(v6651)
  t487 = extract<39:32>(v6651)
  t488 = extract<31:24>(v6651)
  t489 = extract<23:16>(v6651)
  t490 = extract<15:8>(v6651)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181569e52: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180143d8c: mov rbp, rsp
    rbp = v2770;

    // 0x180143d96: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180143da5: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180143db1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x180143e06: sub rsi, rcx
    rsi = t1;

    // 0x180143e09: add rsi, rax
    rsi = t2;

    // 0x180143e1a: mov r10, rax
    r10 = v2916;

    // 0x180143e1d: xor r10, r9
    r10 = v2918;

    // 0x180143e24: mov rcx, r10
    rcx = v2929;

    // 0x180143e2b: mov r13, r12
    r13 = v2673;

    // 0x180143e2e: mov r12, r10
    r12 = v2929;

    // 0x180143e42: add r8, rsi
    r8 = t3;

    // 0x180143e56: mov r9, rax
    r9 = v2916;

    // 0x180143e59: xor r9, rsi
    r9 = v2981;

    // 0x180143e60: mov rcx, r9
    rcx = v2992;

    // 0x180143e67: mov r10, r9
    r10 = v2992;

    // 0x180143e88: mov rbx, rcx
    rbx = v3041;

    // 0x180143e9c: mov r9, rax
    r9 = v2916;

    // 0x180143e9f: mov r11, rax
    r11 = v2916;

    // 0x180143ea6: xor r9, rsi
    r9 = v3061;

    // 0x180143ead: mov rcx, r9
    rcx = v3085;

    // 0x180143eb4: mov r10, r9
    r10 = v3085;

    // 0x180143edc: mov r15, qword ptr [r13 + 0xc0]
    r15 = v2398;

    // 0x180143eef: or rcx, rbx
    rcx = v3048;

    // 0x180143f00: xor r11, r9
    r11 = v3180;

    // 0x180143f07: mov rcx, r11
    rcx = v3189;

    // 0x180143f0e: mov rbx, r11
    rbx = v3189;

    // 0x180143f44: imul r8, rax
    r8 = v2962;

    // 0x180143f55: add r8, rcx
    r8 = t4;

    // 0x180143f58: add r8, r10
    r8 = t5;

    // 0x180143f5b: imul r8, rdx
    r8 = v3300;

    // 0x180143f99: sub rcx, r8
    rcx = t6;

    // 0x180143f9f: add rdi, r8
    rdi = t7;

    // 0x180143fa6: add rdi, rcx
    rdi = v3401;

    // 0x180143fa9: mov rdx, qword ptr [r13 + 0xb8]
    rdx = v2054;

    // 0x180143fba: mov r11, rdx
    r11 = v3421;

    // 0x180143fbd: xor r11, r8
    r11 = t8;

    // 0x180143fc0: imul r11, r8
    r11 = t9;

    // 0x180143fc4: mov rcx, r11
    rcx = v3434;

    // 0x180143fc7: shr rcx, 0x3c
    rcx = t10;

    // 0x180143fcb: mov rbx, r11
    rbx = v3434;

    // 0x180143fce: shr rbx, 0x20
    rbx = t11;

    // 0x180143fd2: shr rbx, cl
    rbx = t12;

    // 0x180143fdf: mov rax, rdx
    rax = v3421;

    // 0x180143fe2: xor rax, r14
    rax = t13;

    // 0x180143fe5: imul rax, r14
    rax = t14;

    // 0x180143fe9: mov rcx, rax
    rcx = v3474;

    // 0x180143fec: shr rcx, 0x3c
    rcx = t15;

    // 0x180143ff0: mov r15, rax
    r15 = v3474;

    // 0x180143ff3: shr r15, 0x20
    r15 = t16;

    // 0x180143ff7: shr r15, cl
    r15 = t17;

    // 0x180143ffa: xor rbx, r11
    rbx = t18;

    // 0x180143ffd: imul rbx, r8
    rbx = t19;

    // 0x180144001: xor r15, rax
    r15 = t20;

    // 0x180144004: imul r15, r14
    r15 = t21;

    // 0x180144008: xor r15, rbx
    r15 = t22;

    // 0x180144015: xor rax, r15
    rax = t23;

    // 0x180144018: mov rsi, rax
    rsi = v3534;

    // 0x180144029: mov r8, rdx
    r8 = v3421;

    // 0x18014402c: xor r8, rax
    r8 = t24;

    // 0x18014402f: imul r8, rax
    r8 = t25;

    // 0x180144033: mov rcx, r8
    rcx = v3565;

    // 0x180144036: shr rcx, 0x3c
    rcx = t26;

    // 0x18014403a: mov r11, r8
    r11 = v3565;

    // 0x18014403d: shr r11, 0x20
    r11 = t27;

    // 0x180144041: shr r11, cl
    r11 = t28;

    // 0x180144044: xor r11, r8
    r11 = t29;

    // 0x180144047: imul r11, rax
    r11 = t30;

    // 0x18014404b: xor r11, rbx
    r11 = t31;

    // 0x180144058: xor rax, r11
    rax = t32;

    // 0x180144065: or rax, rsi
    rax = t33;

    // 0x180144068: sete r8b
    r8 = t34;

    // 0x180144076: mov r11, rdx
    r11 = v3421;

    // 0x180144079: mov rsi, rdx
    rsi = v3421;

    // 0x180144083: xor r11, rax
    r11 = t35;

    // 0x180144086: imul r11, rax
    r11 = t36;

    // 0x18014408a: mov rcx, r11
    rcx = v3672;

    // 0x18014408d: shr rcx, 0x3c
    rcx = t37;

    // 0x180144091: mov r14, r11
    r14 = v3672;

    // 0x180144094: shr r14, 0x20
    r14 = t38;

    // 0x180144098: shr r14, cl
    r14 = t39;

    // 0x18014409b: xor r14, r11
    r14 = t40;

    // 0x18014409e: imul r14, rax
    r14 = t41;

    // 0x1801440a2: xor r14, rbx
    r14 = t42;

    // 0x1801440af: xor rax, r14
    rax = t43;

    // 0x1801440be: sete cl
    rcx = t44;

    // 0x1801440c1: and ecx, r8d
    rcx = t45;

    // 0x1801440d2: imul rax, rcx
    rax = t46;

    // 0x1801440dd: add rax, qword ptr [r13 + 0x50]
    rax = t47;

    // 0x1801440e8: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x1801440f0: mov r11, qword ptr [r13 + 8]
    r11 = v2059;

    // 0x1801440f4: mov rax, qword ptr [r13 + 0x38]
    rax = v2050;

    // 0x1801440ff: mov rax, qword ptr [r13 + 0x78]
    rax = v2048;

    // 0x18014410a: mov rax, qword ptr [r13 + 0x80]
    rax = v2049;

    // 0x180144118: mov rax, qword ptr [r13 + 0xc8]
    rax = v2051;

    // 0x180144126: mov rax, qword ptr [r13 + 0xf0]
    rax = v2247;

    // 0x180144134: mov rax, qword ptr [r13 + 0x178]
    rax = v2057;

    // 0x180144161: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2846;

    // 0x180144165: or rcx, qword ptr [rbp - 0x10]
    rcx = v3260;

    // 0x180144169: imul rcx, rax
    rcx = v3908;

    // 0x180144177: mov r13, qword ptr [rbp - 0x48]
    r13 = v2818;

    // 0x18014417e: mov rdi, r10
    rdi = v3156;

    // 0x180144191: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3152;

    // 0x180144195: mov rdi, rdx
    rdi = v3960;

    // 0x18014419e: mov r14, qword ptr [rbp - 0x70]
    r14 = v2805;

    // 0x1801441aa: add rdi, r8
    rdi = v3972;

    // 0x180144204: add rax, rcx
    rax = v4074;

    // 0x180144219: mov rdx, rsi
    rdx = v3652;

    // 0x18014421c: xor rdx, rax
    rdx = t48;

    // 0x18014421f: imul rdx, rax
    rdx = t49;

    // 0x180144223: mov rcx, rdx
    rcx = v4120;

    // 0x180144226: shr rcx, 0x3c
    rcx = t50;

    // 0x18014422a: mov rsi, rdx
    rsi = v4120;

    // 0x18014422d: shr rsi, 0x20
    rsi = t51;

    // 0x180144231: shr rsi, cl
    rsi = t52;

    // 0x180144234: xor rsi, rdx
    rsi = t53;

    // 0x180144237: imul rsi, rax
    rsi = t54;

    // 0x18014423b: xor rsi, rbx
    rsi = t55;

    // 0x18014423e: mov rbx, rsi
    rbx = v4160;

    // 0x180144252: mov rax, r11
    rax = v3811;

    // 0x180144255: xor rax, rsi
    rax = t56;

    // 0x180144258: imul rax, rsi
    rax = t57;

    // 0x18014425c: mov rcx, rax
    rcx = v4191;

    // 0x18014425f: shr rcx, 0x3c
    rcx = t58;

    // 0x180144263: mov rdx, rax
    rdx = v4191;

    // 0x180144266: shr rdx, 0x20
    rdx = t59;

    // 0x18014426a: shr rdx, cl
    rdx = t60;

    // 0x18014426d: xor rdx, rax
    rdx = t61;

    // 0x18014427a: mov r8, r11
    r8 = v3811;

    // 0x18014427d: xor r8, rax
    r8 = t62;

    // 0x180144280: imul r8, rax
    r8 = t63;

    // 0x180144284: mov rcx, r8
    rcx = v4238;

    // 0x180144287: shr rcx, 0x3c
    rcx = t64;

    // 0x18014428b: mov rdi, r8
    rdi = v4238;

    // 0x18014428e: shr rdi, 0x20
    rdi = t65;

    // 0x180144292: shr rdi, cl
    rdi = t66;

    // 0x180144295: imul rdx, rsi
    rdx = t67;

    // 0x180144299: xor rdi, r8
    rdi = t68;

    // 0x18014429c: imul rdi, rax
    rdi = t69;

    // 0x1801442a0: xor rdi, rdx
    rdi = t70;

    // 0x1801442ad: mov rsi, r11
    rsi = v3811;

    // 0x1801442b0: xor rsi, rax
    rsi = t71;

    // 0x1801442b3: imul rsi, rax
    rsi = t72;

    // 0x1801442b7: mov rcx, rsi
    rcx = v4300;

    // 0x1801442ba: shr rcx, 0x3c
    rcx = t73;

    // 0x1801442be: mov r10, rsi
    r10 = v4300;

    // 0x1801442c1: shr r10, 0x20
    r10 = t74;

    // 0x1801442c5: shr r10, cl
    r10 = t75;

    // 0x1801442d2: xor rcx, rdi
    rcx = t76;

    // 0x1801442d5: xor r10, rsi
    r10 = t77;

    // 0x1801442d8: imul r10, rax
    r10 = t78;

    // 0x1801442dc: xor r10, rdx
    r10 = t79;

    // 0x1801442e9: xor r8, r10
    r8 = t80;

    // 0x1801442ec: or r8, rcx
    r8 = t81;

    // 0x1801442f9: mov rsi, r11
    rsi = v3811;

    // 0x180144303: xor rsi, rax
    rsi = t82;

    // 0x180144306: imul rsi, rax
    rsi = t83;

    // 0x18014430a: mov rcx, rsi
    rcx = v4394;

    // 0x18014430d: shr rcx, 0x3c
    rcx = t84;

    // 0x180144311: mov rdi, rsi
    rdi = v4394;

    // 0x180144314: shr rdi, 0x20
    rdi = t85;

    // 0x180144318: shr rdi, cl
    rdi = t86;

    // 0x18014431b: xor rdi, rsi
    rdi = t87;

    // 0x18014431e: imul rdi, rax
    rdi = t88;

    // 0x180144322: xor rdi, rdx
    rdi = t89;

    // 0x18014432f: xor rax, rdi
    rax = t90;

    // 0x18014433c: add rdi, rbx
    rdi = t91;

    // 0x18014433f: imul rdi, qword ptr [rbp - 0x40]
    rdi = t92;

    // 0x180144347: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2876;

    // 0x18014435b: sub rsi, rdi
    rsi = t93;

    // 0x18014435e: imul rsi, rcx
    rsi = v4488;

    // 0x180144364: or rax, r8
    rax = t94;

    // 0x180144367: sete cl
    rcx = t95;

    // 0x18014436a: mov r10, rcx
    r10 = v4514;

    // 0x180144377: mov r8, r11
    r8 = v3811;

    // 0x18014437a: xor r8, rax
    r8 = t96;

    // 0x18014437d: imul r8, rax
    r8 = t97;

    // 0x180144381: mov rcx, r8
    rcx = v4529;

    // 0x180144384: shr rcx, 0x3c
    rcx = t98;

    // 0x180144388: mov r11, r8
    r11 = v4529;

    // 0x18014438b: shr r11, 0x20
    r11 = t99;

    // 0x18014438f: shr r11, cl
    r11 = t100;

    // 0x180144392: xor r11, r8
    r11 = t101;

    // 0x180144395: imul r11, rax
    r11 = t102;

    // 0x180144399: xor r11, rdx
    r11 = t103;

    // 0x1801443a3: add rsi, rdi
    rsi = t104;

    // 0x1801443a6: mov rax, r11
    rax = v4569;

    // 0x1801443a9: sub rax, rsi
    rax = t105;

    // 0x1801443b6: add rdx, rax
    rdx = t106;

    // 0x1801443c3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2916;

    // 0x1801443c7: xor rdi, rax
    rdi = v4615;

    // 0x1801443ce: mov rcx, rdi
    rcx = v4626;

    // 0x1801443d5: mov r8, rdi
    r8 = v4626;

    // 0x1801443df: mov r11, rbx
    r11 = v4466;

    // 0x1801443e2: and r10d, r11d
    r10 = t107;

    // 0x1801443e9: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3260;

    // 0x1801443fa: imul rdx, r10
    rdx = t108;

    // 0x1801443fe: add rdx, rsi
    rdx = t109;

    // 0x180144401: sub r8, rdx
    r8 = t110;

    // 0x18014440e: add rax, r8
    rax = t111;

    // 0x180144411: imul rax, rbx
    rax = v4725;

    // 0x180144419: add rax, rdx
    rax = t112;

    // 0x18014442c: sub rdi, rax
    rdi = t113;

    // 0x180144439: mov r11, r15
    r11 = v4025;

    // 0x18014443c: mov r10, r15
    r10 = v4025;

    // 0x18014443f: xor r10, rsi
    r10 = v4775;

    // 0x180144446: mov rcx, r10
    rcx = v4788;

    // 0x18014444d: mov r8, r10
    r8 = v4788;

    // 0x18014446c: sub rdx, rax
    rdx = t114;

    // 0x18014446f: sub rdx, rdi
    rdx = v4836;

    // 0x180144483: xor r15, r10
    r15 = v4863;

    // 0x18014448a: mov rcx, r15
    rcx = v4872;

    // 0x180144491: mov rsi, r15
    rsi = v4872;

    // 0x180144498: shr rsi, cl
    rsi = v4887;

    // 0x1801444bc: mov r15, r11
    r15 = v4777;

    // 0x1801444bf: xor r15, r8
    r15 = v4928;

    // 0x1801444c6: mov rcx, r15
    rcx = v4939;

    // 0x1801444cd: mov r12, r15
    r12 = v4939;

    // 0x180144519: mov r15, r11
    r15 = v4777;

    // 0x180144523: mov r14, r11
    r14 = v4777;

    // 0x180144526: xor r14, r10
    r14 = v5041;

    // 0x18014452d: mov rcx, r14
    rcx = v5065;

    // 0x180144534: mov r12, r14
    r12 = v5065;

    // 0x18014455f: mov r11, r9
    r11 = v5136;

    // 0x18014456c: mov r10, r15
    r10 = v5043;

    // 0x18014456f: xor r10, r9
    r10 = v5140;

    // 0x180144576: mov rcx, r10
    rcx = v5151;

    // 0x18014457d: mov r14, r10
    r14 = v5151;

    // 0x180144584: shr r14, cl
    r14 = v5166;

    // 0x180144598: sub r14, rax
    r14 = t115;

    // 0x18014459b: sub r14, rdi
    r14 = v5207;

    // 0x18014459e: sub r14, rdx
    r14 = v5215;

    // 0x1801445ab: add rcx, r14
    rcx = t116;

    // 0x1801445ae: add rax, qword ptr [rbp - 0x78]
    rax = t117;

    // 0x1801445b2: add rax, rdi
    rax = v5241;

    // 0x1801445b5: add rax, rdx
    rax = v5249;

    // 0x1801445c2: add rdx, rax
    rdx = t118;

    // 0x1801445c9: mov r14, r11
    r14 = v5182;

    // 0x1801445d0: add rdx, rcx
    rdx = v5267;

    // 0x1801445e7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3152;

    // 0x1801445eb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3813;

    // 0x1801445f2: sub rcx, rdx
    rcx = t119;

    // 0x1801445f5: add rcx, rax
    rcx = t120;

    // 0x180144602: add rax, rcx
    rax = t121;

    // 0x180144608: mov rdi, r13
    rdi = v3931;

    // 0x180144618: mov r9, rdx
    r9 = v5322;

    // 0x18014461b: and r9, rsi
    r9 = t122;

    // 0x18014461e: sub r9, rdx
    r9 = t123;

    // 0x180144624: add r9, rcx
    r9 = t124;

    // 0x180144627: mov r8, rbx
    r8 = v4678;

    // 0x18014462a: or r8, qword ptr [rbp - 0x28]
    r8 = t125;

    // 0x18014462e: imul rax, r8
    rax = t126;

    // 0x180144632: sub r9, rax
    r9 = t127;

    // 0x180144635: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4817;

    // 0x18014463d: add r9, rax
    r9 = v5407;

    // 0x180144640: add rdx, r9
    rdx = t128;

    // 0x180144643: mov r12, qword ptr [rbp - 0x60]
    r12 = v5015;

    // 0x180144647: or r14, r12
    r14 = v5441;

    // 0x18014464a: neg r9
    r9 = t129;

    // 0x180144651: add r9, rdx
    r9 = v5433;

    // 0x180144654: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3721;

    // 0x18014465b: or rdx, qword ptr [rbp - 0x20]
    rdx = t130;

    // 0x18014465f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3826;

    // 0x180144666: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3893;

    // 0x18014466d: sub rsi, r10
    rsi = t131;

    // 0x180144670: mov al, byte ptr [rbp - 0x18]
    rax = t132;

    // 0x180144673: or al, byte ptr [rbp - 0x38]
    rax = t132;

    // 0x180144684: or rdx, qword ptr [rbp - 0xd8]
    rdx = t133;

    // 0x18014468b: setne cl
    rcx = t134;

    // 0x18014468e: and al, cl
    rax = t135;

    // 0x180144690: movzx eax, al
    rax = t136;

    // 0x180144693: or rax, r8
    rax = t137;

    // 0x180144696: imul rax, rsi
    rax = t138;

    // 0x1801446a7: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2792;

    // 0x1801446ae: sub rdx, r10
    rdx = t139;

    // 0x1801446b1: add rdx, rcx
    rdx = t140;

    // 0x1801446b4: sub rdx, rax
    rdx = t141;

    // 0x1801446c1: add rsi, rdx
    rsi = t142;

    // 0x1801446c8: add rsi, rax
    rsi = v5549;

    // 0x1801446cb: mov rax, r10
    rax = v5479;

    // 0x1801446ce: add rax, rsi
    rax = t143;

    // 0x1801446d1: neg rsi
    rsi = t144;

    // 0x1801446d8: add rsi, rax
    rsi = v5612;

    // 0x1801446e5: mov rcx, rdi
    rcx = v5352;

    // 0x1801446eb: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3839;

    // 0x1801446f2: sub rax, r10
    rax = t145;

    // 0x1801446ff: add rdi, rax
    rdi = t146;

    // 0x18014471c: imul rdi, r8
    rdi = t147;

    // 0x180144720: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3865;

    // 0x180144727: xor rcx, r15
    rcx = t148;

    // 0x18014472a: mov rax, rcx
    rax = v5696;

    // 0x18014472d: sub rax, r10
    rax = t149;

    // 0x180144730: sub rax, rdi
    rax = t150;

    // 0x180144737: add rax, rdi
    rax = v5690;

    // 0x18014473a: add r10, rax
    r10 = t151;

    // 0x18014473d: neg rax
    rax = t152;

    // 0x180144744: add rax, r10
    rax = v5733;

    // 0x180144747: or r13, r12
    r13 = v5441;

    // 0x18014474a: or r13, rbx
    r13 = v5419;

    // 0x18014474d: mov r11, rbx
    r11 = v5419;

    // 0x180144750: or r13, r8
    r13 = v5400;

    // 0x180144753: or r13, qword ptr [rbp - 0x58]
    r13 = v5777;

    // 0x180144761: imul r12, r13
    r12 = t153;

    // 0x18014476f: add rdi, r12
    rdi = t154;

    // 0x180144772: imul rdi, qword ptr [rbp - 0x30]
    rdi = t155;

    // 0x180144777: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3421;

    // 0x18014477e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v3852;

    // 0x180144785: sub r10, r12
    r10 = t156;

    // 0x180144788: imul r10, r8
    r10 = t157;

    // 0x18014478c: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3811;

    // 0x180144793: sub rbx, r12
    rbx = t158;

    // 0x180144796: sub rbx, r10
    rbx = t159;

    // 0x18014479d: add rbx, r10
    rbx = v5823;

    // 0x1801447a0: add r12, rbx
    r12 = t160;

    // 0x1801447a3: neg rbx
    rbx = t161;

    // 0x1801447aa: add rbx, r12
    rbx = v5857;

    // 0x1801447ad: mov r10, qword ptr [rbp - 0x70]
    r10 = v2805;

    // 0x1801447b4: sub r15, r12
    r15 = v5694;

    // 0x1801447b7: mov r8, qword ptr [rbp - 0x40]
    r8 = v3744;

    // 0x1801447bb: or r8, qword ptr [rbp - 0x68]
    r8 = t162;

    // 0x1801447bf: or r8, qword ptr [rbp - 0x28]
    r8 = t163;

    // 0x1801447c3: mov r13, qword ptr [rbp - 0x10]
    r13 = v4678;

    // 0x1801447c7: or r13, r8
    r13 = t164;

    // 0x1801447ca: imul r13, r15
    r13 = t165;

    // 0x1801447ce: sub rcx, r12
    rcx = v5696;

    // 0x1801447d1: add r12, r13
    r12 = v5922;

    // 0x1801447d4: sub rcx, r13
    rcx = t166;

    // 0x1801447d7: sub r15, r13
    r15 = t167;

    // 0x1801447de: add r12, rcx
    r12 = v5934;

    // 0x1801447e1: sub r15, rcx
    r15 = v5950;

    // 0x1801447e8: add r15, r12
    r15 = v5962;

    // 0x1801447eb: mov r13, r15
    r13 = v5982;

    // 0x1801447f7: and ecx, r8d
    rcx = t168;

    // 0x1801447fa: mov r15, qword ptr [rbp - 0x118]
    r15 = v3238;

    // 0x180144801: or r15, qword ptr [rbp - 0x120]
    r15 = v3134;

    // 0x180144808: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4777;

    // 0x18014480f: sub r10, rdx
    r10 = v5885;

    // 0x180144812: or r15, qword ptr [rbp - 0x128]
    r15 = v3041;

    // 0x180144819: mov r12, qword ptr [rbp - 0x100]
    r12 = v2942;

    // 0x180144820: mov r15, qword ptr [rbp - 0x90]
    r15 = v5292;

    // 0x180144855: setne al
    rax = t169;

    // 0x180144858: or al, byte ptr [rbp - 0x38]
    rax = t170;

    // 0x180144860: or rax, r14
    rax = v5443;

    // 0x180144867: add rax, rdx
    rax = v6020;

    // 0x180144872: mov r11, qword ptr [rbp - 0x48]
    r11 = v2818;

    // 0x18014487d: mov r9, qword ptr [rbp - 0x108]
    r9 = v3878;

    // 0x18014488b: and rbx, r9
    rbx = t171;

    // 0x180144891: or rcx, rbx
    rcx = t172;

    // 0x18014489e: imul rax, rcx
    rax = t173;

    // 0x1801448ac: imul rdx, rcx
    rdx = t174;

    // 0x1801448ba: mov r10, qword ptr [rbp - 0x80]
    r10 = v2916;

    // 0x1801448be: mov rdi, r10
    rdi = v6219;

    // 0x1801448c1: xor rdi, rsi
    rdi = v6217;

    // 0x1801448c8: mov rcx, rdi
    rcx = v6230;

    // 0x1801448cf: mov r8, rdi
    r8 = v6230;

    // 0x1801448e9: mov r8, r10
    r8 = v6219;

    // 0x1801448ec: xor r8, rdi
    r8 = v6270;

    // 0x1801448f3: mov rcx, r8
    rcx = v6281;

    // 0x1801448f6: mov r10, r8
    r10 = v6281;

    // 0x18014490d: mov r8, r9
    r8 = v6185;

    // 0x180144910: add r8, rdx
    r8 = t175;

    // 0x180144913: mov r10, qword ptr [rbp - 0x28]
    r10 = v4658;

    // 0x180144917: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5504;

    // 0x18014491b: or rcx, r10
    rcx = v6338;

    // 0x18014491e: imul rcx, r8
    rcx = t176;

    // 0x180144922: add rax, rcx
    rax = t177;

    // 0x180144925: mov rsi, rcx
    rsi = v6349;

    // 0x180144934: sub rdx, rsi
    rdx = t178;

    // 0x180144937: add rcx, rbx
    rcx = t179;

    // 0x18014493a: add rcx, rdx
    rcx = t180;

    // 0x18014493d: mov r9, qword ptr [rbp - 0x10]
    r9 = v4678;

    // 0x180144941: imul rcx, r9
    rcx = v6396;

    // 0x180144945: add rsi, rcx
    rsi = t181;

    // 0x180144948: sub r8, rsi
    r8 = t182;

    // 0x18014494b: mov rsi, r11
    rsi = v6166;

    // 0x18014495a: or rsi, rbx
    rsi = t183;

    // 0x180144967: imul rdi, rsi
    rdi = t184;

    // 0x18014496b: add rdi, rdx
    rdi = t185;

    // 0x18014496e: mov rdx, r8
    rdx = v6418;

    // 0x180144971: mov r14, qword ptr [rbp - 0x50]
    r14 = v4817;

    // 0x180144979: sub rdi, rdx
    rdi = v6458;

    // 0x18014497c: sub rdi, rcx
    rdi = t186;

    // 0x18014497f: add rcx, rax
    rcx = t187;

    // 0x180144982: sub r8, rdx
    r8 = v6418;

    // 0x180144985: add rcx, rdx
    rcx = v6490;

    // 0x180144988: mov r11, qword ptr [rbp - 0x60]
    r11 = v5015;

    // 0x180144990: sub r8, rdi
    r8 = v6498;

    // 0x180144993: add rcx, rdi
    rcx = v6506;

    // 0x180144996: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5182;

    // 0x18014499e: add rcx, r8
    rcx = v6528;

    // 0x1801449b3: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4160;

    // 0x1801449ba: sub rax, rcx
    rax = t188;

    // 0x1801449bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4468;

    // 0x1801449c1: imul rax, rsi
    rax = v6565;

    // 0x1801449c5: add rax, rcx
    rax = t189;

    // 0x1801449c8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4569;

    // 0x1801449cf: sub rdx, rax
    rdx = t190;

    // 0x1801449dc: add rcx, rdx
    rcx = t191;

    // 0x1801449df: imul rcx, r10
    rcx = t192;

    // 0x1801449e3: add rcx, rax
    rcx = t193;

    // 0x1801449f0: sub rax, rcx
    rax = t194;

    // 0x1801449f3: add rcx, qword ptr [rbp - 0x78]
    rcx = t195;

    // 0x180144a01: add rdx, rcx
    rdx = t196;

    // 0x180144a08: add rdx, rax
    rdx = v6639;

    // 0x180144a1d: imul rcx, qword ptr [rbp - 0x40]
    rcx = t197;

    // 0x180144a2c: add rax, rcx
    rax = t198;

    // 0x180144a2f: imul rax, rsi
    rax = v6678;

    // 0x180144a33: sub rcx, rax
    rcx = t199;

    // 0x180144a40: add rdx, rcx
    rdx = t200;

    // 0x180144a43: imul rdx, r10
    rdx = t201;

    // 0x180144a47: sub rcx, rdx
    rcx = t202;

    // 0x180144a54: add rsi, rcx
    rsi = t203;

    // 0x180144a57: imul rsi, r9
    rsi = v6722;

    // 0x180144a5b: sub rcx, rsi
    rcx = t204;

    // 0x180144a68: add rdi, rcx
    rdi = t205;

    // 0x180144a6f: sub rcx, rdi
    rcx = v6734;

    // 0x180144a7c: add r8, rcx
    r8 = t206;

    // 0x180144a83: sub rcx, r8
    rcx = v6756;

    // 0x180144a90: add r9, rcx
    r9 = t207;

    // 0x180144a97: add rax, qword ptr [rbp - 0x130]
    rax = t208;

    // 0x180144a9e: add rax, rdx
    rax = t209;

    // 0x180144aa1: add rax, rsi
    rax = t210;

    // 0x180144aa4: add rax, rdi
    rax = v6816;

    // 0x180144aa7: add rax, r8
    rax = v6824;

    // 0x180144aaa: add rax, r9
    rax = v6832;

    // 0x180144aad: add rax, r15
    rax = t211;

    // 0x180144aba: add rcx, rax
    rcx = t212;

    // 0x180144ac4: pop rbp
    rbp = v2057;

    // 0x1803a7c61: mov rsp, r12
    rsp = v6037;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5462;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5632;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5753;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5877;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v5990;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6147;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6542;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a7c71: call qword ptr [rax + 0x40]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t213;
    *(uint8_t*)0x7fff001fee4e = t214;
    *(uint8_t*)0x7fff001fee4d = t215;
    *(uint8_t*)0x7fff001fee4c = t216;
    *(uint8_t*)0x7fff001fee4b = t217;
    *(uint8_t*)0x7fff001fee4a = t218;
    *(uint8_t*)0x7fff001fee49 = t219;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t220;
    *(uint8_t*)0x7fff001fee7e = t221;
    *(uint8_t*)0x7fff001fee7d = t222;
    *(uint8_t*)0x7fff001fee7c = t223;
    *(uint8_t*)0x7fff001fee7b = t224;
    *(uint8_t*)0x7fff001fee7a = t225;
    *(uint8_t*)0x7fff001fee79 = t226;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t234;
    *(uint8_t*)0x7fff001feebe = t235;
    *(uint8_t*)0x7fff001feebd = t236;
    *(uint8_t*)0x7fff001feebc = t237;
    *(uint8_t*)0x7fff001feebb = t238;
    *(uint8_t*)0x7fff001feeba = t239;
    *(uint8_t*)0x7fff001feeb9 = t240;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t241;
    *(uint8_t*)0x7fff001feec6 = t242;
    *(uint8_t*)0x7fff001feec5 = t243;
    *(uint8_t*)0x7fff001feec4 = t244;
    *(uint8_t*)0x7fff001feec3 = t245;
    *(uint8_t*)0x7fff001feec2 = t246;
    *(uint8_t*)0x7fff001feec1 = t247;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t248;
    *(uint8_t*)0x7fff001feee6 = t249;
    *(uint8_t*)0x7fff001feee5 = t250;
    *(uint8_t*)0x7fff001feee4 = t251;
    *(uint8_t*)0x7fff001feee3 = t252;
    *(uint8_t*)0x7fff001feee2 = t253;
    *(uint8_t*)0x7fff001feee1 = t254;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t255;
    *(uint8_t*)0x7fff001feefe = t256;
    *(uint8_t*)0x7fff001feefd = t257;
    *(uint8_t*)0x7fff001feefc = t258;
    *(uint8_t*)0x7fff001feefb = t259;
    *(uint8_t*)0x7fff001feefa = t260;
    *(uint8_t*)0x7fff001feef9 = t261;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t262;
    *(uint8_t*)0x7fff001fef0e = t263;
    *(uint8_t*)0x7fff001fef0d = t264;
    *(uint8_t*)0x7fff001fef0c = t265;
    *(uint8_t*)0x7fff001fef0b = t266;
    *(uint8_t*)0x7fff001fef0a = t267;
    *(uint8_t*)0x7fff001fef09 = t268;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t269;
    *(uint8_t*)0x7fff001fef36 = t270;
    *(uint8_t*)0x7fff001fef35 = t271;
    *(uint8_t*)0x7fff001fef34 = t272;
    *(uint8_t*)0x7fff001fef33 = t273;
    *(uint8_t*)0x7fff001fef32 = t274;
    *(uint8_t*)0x7fff001fef31 = t275;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t276;
    *(uint8_t*)0x7fff001fef66 = t277;
    *(uint8_t*)0x7fff001fef65 = t278;
    *(uint8_t*)0x7fff001fef64 = t279;
    *(uint8_t*)0x7fff001fef63 = t280;
    *(uint8_t*)0x7fff001fef62 = t281;
    *(uint8_t*)0x7fff001fef61 = t282;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t283;
    *(uint8_t*)0x7fff001fef7e = t284;
    *(uint8_t*)0x7fff001fef7d = t285;
    *(uint8_t*)0x7fff001fef7c = t286;
    *(uint8_t*)0x7fff001fef7b = t287;
    *(uint8_t*)0x7fff001fef7a = t288;
    *(uint8_t*)0x7fff001fef79 = t289;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t290;
    *(uint8_t*)0x7fff001fefbe = t291;
    *(uint8_t*)0x7fff001fefbd = t292;
    *(uint8_t*)0x7fff001fefbc = t293;
    *(uint8_t*)0x7fff001fefbb = t294;
    *(uint8_t*)0x7fff001fefba = t295;
    *(uint8_t*)0x7fff001fefb9 = t296;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e1150: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181569e63: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181569e74: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180143d8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180143d9e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t297;
    *(uint8_t*)0x7fff001fed26 = t298;
    *(uint8_t*)0x7fff001fed25 = t299;
    *(uint8_t*)0x7fff001fed24 = t300;
    *(uint8_t*)0x7fff001fed23 = t301;
    *(uint8_t*)0x7fff001fed22 = t302;
    *(uint8_t*)0x7fff001fed21 = t303;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x180143dad: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x180143dd2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x61badeedafe6ee9;

    // 0x180143dd8: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x180143de8: cmp r14, rax
    *(bytes<0>*)<sym> = 0x61badeedafe6eea;

    // 0x180143dee: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2876;

    // 0x180143e8b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3041;

    // 0x180143ea2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2916;

    // 0x180143ed5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3134;

    // 0x180143f2f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3238;

    // 0x180143f40: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3260;

    // 0x180143f69: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x88;
    *(uint8_t*)0x7fff001fedee = 0x69;
    *(uint8_t*)0x7fff001feded = 0xe4;
    *(uint8_t*)0x7fff001fedec = 0xb;
    *(uint8_t*)0x7fff001fedeb = 0xde;
    *(uint8_t*)0x7fff001fedea = 0x42;
    *(uint8_t*)0x7fff001fede9 = 0xf7;
    *(uint64_t*)0x7fff001fede8 = v2818;

    // 0x180143f6d: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc0b4eb86c5d9b277;

    // 0x180143f70: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180143f81: cmp r14, rsi
    *(bytes<0>*)<sym> = 0xc0b4eb86c5d9b278;

    // 0x180143f92: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v3152;

    // 0x18014401b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t304;
    *(uint8_t*)0x7fff001fee16 = t305;
    *(uint8_t*)0x7fff001fee15 = t306;
    *(uint8_t*)0x7fff001fee14 = t307;
    *(uint8_t*)0x7fff001fee13 = t308;
    *(uint8_t*)0x7fff001fee12 = t309;
    *(uint8_t*)0x7fff001fee11 = t310;
    *(uint64_t*)0x7fff001fee10 = v3534;

    // 0x18014405b: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t311;
    *(uint8_t*)0x7fff001fed5e = t312;
    *(uint8_t*)0x7fff001fed5d = t313;
    *(uint8_t*)0x7fff001fed5c = t314;
    *(uint8_t*)0x7fff001fed5b = t315;
    *(uint8_t*)0x7fff001fed5a = t316;
    *(uint8_t*)0x7fff001fed59 = t317;
    *(uint64_t*)0x7fff001fed58 = v3614;

    // 0x18014407c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t318;
    *(uint8_t*)0x7fff001fed6e = t319;
    *(uint8_t*)0x7fff001fed6d = t320;
    *(uint8_t*)0x7fff001fed6c = t321;
    *(uint8_t*)0x7fff001fed6b = t322;
    *(uint8_t*)0x7fff001fed6a = t323;
    *(uint8_t*)0x7fff001fed69 = t324;
    *(uint64_t*)0x7fff001fed68 = v3421;

    // 0x1801440b2: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t325;
    *(uint8_t*)0x7fff001fed76 = t326;
    *(uint8_t*)0x7fff001fed75 = t327;
    *(uint8_t*)0x7fff001fed74 = t328;
    *(uint8_t*)0x7fff001fed73 = t329;
    *(uint8_t*)0x7fff001fed72 = t330;
    *(uint8_t*)0x7fff001fed71 = t331;
    *(uint64_t*)0x7fff001fed70 = v3721;

    // 0x1801440c1: and ecx, r8d
    *(bytes<0>*)<sym> = t332;

    // 0x1801440c4: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t333;
    *(uint8_t*)0x7fff001fedf6 = t334;
    *(uint8_t*)0x7fff001fedf5 = t335;
    *(uint8_t*)0x7fff001fedf4 = t336;
    *(uint8_t*)0x7fff001fedf3 = t337;
    *(uint8_t*)0x7fff001fedf2 = t338;
    *(uint8_t*)0x7fff001fedf1 = t339;
    *(uint64_t*)0x7fff001fedf0 = v3744;

    // 0x1801440d6: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2942;

    // 0x1801440e1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t340;
    *(uint8_t*)0x7fff001fed06 = t341;
    *(uint8_t*)0x7fff001fed05 = t342;
    *(uint8_t*)0x7fff001fed04 = t343;
    *(uint8_t*)0x7fff001fed03 = t344;
    *(uint8_t*)0x7fff001fed02 = t345;
    *(uint8_t*)0x7fff001fed01 = t346;
    *(uint64_t*)0x7fff001fed00 = v3779;

    // 0x1801440ec: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xdb;
    *(uint8_t*)0x7fff001fedbe = 0x4b;
    *(uint8_t*)0x7fff001fedbd = 0x43;
    *(uint8_t*)0x7fff001fedbc = 0xf9;
    *(uint8_t*)0x7fff001fedbb = 0xe7;
    *(uint8_t*)0x7fff001fedba = 0x2c;
    *(uint8_t*)0x7fff001fedb9 = 0xcd;
    *(uint64_t*)0x7fff001fedb8 = v3798;

    // 0x1801440f8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t347;
    *(uint8_t*)0x7fff001fed8e = t348;
    *(uint8_t*)0x7fff001fed8d = t349;
    *(uint8_t*)0x7fff001fed8c = t350;
    *(uint8_t*)0x7fff001fed8b = t351;
    *(uint8_t*)0x7fff001fed8a = t352;
    *(uint8_t*)0x7fff001fed89 = t353;
    *(uint64_t*)0x7fff001fed88 = v3813;

    // 0x180144103: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t354;
    *(uint8_t*)0x7fff001fed7e = t355;
    *(uint8_t*)0x7fff001fed7d = t356;
    *(uint8_t*)0x7fff001fed7c = t357;
    *(uint8_t*)0x7fff001fed7b = t358;
    *(uint8_t*)0x7fff001fed7a = t359;
    *(uint8_t*)0x7fff001fed79 = t360;
    *(uint64_t*)0x7fff001fed78 = v3826;

    // 0x180144111: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t361;
    *(uint8_t*)0x7fff001fed66 = t362;
    *(uint8_t*)0x7fff001fed65 = t363;
    *(uint8_t*)0x7fff001fed64 = t364;
    *(uint8_t*)0x7fff001fed63 = t365;
    *(uint8_t*)0x7fff001fed62 = t366;
    *(uint8_t*)0x7fff001fed61 = t367;
    *(uint64_t*)0x7fff001fed60 = v3839;

    // 0x18014411f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t368;
    *(uint8_t*)0x7fff001fed46 = t369;
    *(uint8_t*)0x7fff001fed45 = t370;
    *(uint8_t*)0x7fff001fed44 = t371;
    *(uint8_t*)0x7fff001fed43 = t372;
    *(uint8_t*)0x7fff001fed42 = t373;
    *(uint8_t*)0x7fff001fed41 = t374;
    *(uint64_t*)0x7fff001fed40 = v3852;

    // 0x18014412d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t375;
    *(uint8_t*)0x7fff001fed56 = t376;
    *(uint8_t*)0x7fff001fed55 = t377;
    *(uint8_t*)0x7fff001fed54 = t378;
    *(uint8_t*)0x7fff001fed53 = t379;
    *(uint8_t*)0x7fff001fed52 = t380;
    *(uint8_t*)0x7fff001fed51 = t381;
    *(uint64_t*)0x7fff001fed50 = v3865;

    // 0x18014413b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t382;
    *(uint8_t*)0x7fff001fed2e = t383;
    *(uint8_t*)0x7fff001fed2d = t384;
    *(uint8_t*)0x7fff001fed2c = t385;
    *(uint8_t*)0x7fff001fed2b = t386;
    *(uint8_t*)0x7fff001fed2a = t387;
    *(uint8_t*)0x7fff001fed29 = t388;
    *(uint64_t*)0x7fff001fed28 = v3878;

    // 0x180144150: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3893;

    // 0x18014420b: mov qword ptr [rax + rdi], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4025;

    // 0x180144241: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t389;
    *(uint8_t*)0x7fff001fed3e = t390;
    *(uint8_t*)0x7fff001fed3d = t391;
    *(uint8_t*)0x7fff001fed3c = t392;
    *(uint8_t*)0x7fff001fed3b = t393;
    *(uint8_t*)0x7fff001fed3a = t394;
    *(uint8_t*)0x7fff001fed39 = t395;
    *(uint64_t*)0x7fff001fed38 = v4160;

    // 0x1801442fc: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t396;
    *(uint8_t*)0x7fff001fed96 = t397;
    *(uint8_t*)0x7fff001fed95 = t398;
    *(uint8_t*)0x7fff001fed94 = t399;
    *(uint8_t*)0x7fff001fed93 = t400;
    *(uint8_t*)0x7fff001fed92 = t401;
    *(uint8_t*)0x7fff001fed91 = t402;
    *(uint64_t*)0x7fff001fed90 = v3811;

    // 0x18014434d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4468;

    // 0x18014439c: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v4569;

    // 0x1801443e2: and r10d, r11d
    *(bytes<0>*)<sym> = t410;

    // 0x1801443e5: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t411;
    *(uint8_t*)0x7fff001fee0e = t412;
    *(uint8_t*)0x7fff001fee0d = t413;
    *(uint8_t*)0x7fff001fee0c = t414;
    *(uint8_t*)0x7fff001fee0b = t415;
    *(uint8_t*)0x7fff001fee0a = t416;
    *(uint8_t*)0x7fff001fee09 = t417;
    *(uint64_t*)0x7fff001fee08 = v4658;

    // 0x180144415: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4678;

    // 0x18014445a: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4817;

    // 0x180144500: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5015;

    // 0x18014451c: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4777;

    // 0x180144558: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6795301bd70e9abf;

    // 0x1801445cc: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5182;

    // 0x1801445d3: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t418;
    *(uint8_t*)0x7fff001feda6 = t419;
    *(uint8_t*)0x7fff001feda5 = t420;
    *(uint8_t*)0x7fff001feda4 = t421;
    *(uint8_t*)0x7fff001feda3 = t422;
    *(uint8_t*)0x7fff001feda2 = t423;
    *(uint8_t*)0x7fff001feda1 = t424;
    *(uint64_t*)0x7fff001feda0 = v5292;

    // 0x180144680: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5504;

    // 0x180144690: movzx eax, al
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x1801447f7: and ecx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x180144827: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v6039;

    // 0x18014482b: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t435;
    *(uint8_t*)0x7fff001fee7e = t436;
    *(uint8_t*)0x7fff001fee7d = t437;
    *(uint8_t*)0x7fff001fee7c = t438;
    *(uint8_t*)0x7fff001fee7b = t439;
    *(uint8_t*)0x7fff001fee7a = t440;
    *(uint8_t*)0x7fff001fee79 = t441;
    *(uint64_t*)0x7fff001fee78 = v5462;

    // 0x180144830: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v5632;

    // 0x180144835: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
    *(uint64_t*)0x7fff001feec0 = v5753;

    // 0x18014483d: mov qword ptr [r12 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = t456;
    *(uint8_t*)0x7fff001fef06 = t457;
    *(uint8_t*)0x7fff001fef05 = t458;
    *(uint8_t*)0x7fff001fef04 = t459;
    *(uint8_t*)0x7fff001fef03 = t460;
    *(uint8_t*)0x7fff001fef02 = t461;
    *(uint8_t*)0x7fff001fef01 = t462;
    *(uint64_t*)0x7fff001fef00 = v5807;

    // 0x180144845: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t463;
    *(uint8_t*)0x7fff001fef0e = t464;
    *(uint8_t*)0x7fff001fef0d = t465;
    *(uint8_t*)0x7fff001fef0c = t466;
    *(uint8_t*)0x7fff001fef0b = t467;
    *(uint8_t*)0x7fff001fef0a = t468;
    *(uint8_t*)0x7fff001fef09 = t469;
    *(uint64_t*)0x7fff001fef08 = v5877;

    // 0x18014484d: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v5990;

    // 0x18014486a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6147;

    // 0x1801449a1: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t477;
    *(uint8_t*)0x7fff001fefbe = t478;
    *(uint8_t*)0x7fff001fefbd = t479;
    *(uint8_t*)0x7fff001fefbc = t480;
    *(uint8_t*)0x7fff001fefbb = t481;
    *(uint8_t*)0x7fff001fefba = t482;
    *(uint8_t*)0x7fff001fefb9 = t483;
    *(uint64_t*)0x7fff001fefb8 = v6542;

    // 0x180144a0b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t484;
    *(uint8_t*)0x7fff001fefde = t485;
    *(uint8_t*)0x7fff001fefdd = t486;
    *(uint8_t*)0x7fff001fefdc = t487;
    *(uint8_t*)0x7fff001fefdb = t488;
    *(uint8_t*)0x7fff001fefda = t489;
    *(uint8_t*)0x7fff001fefd9 = t490;
    *(uint64_t*)0x7fff001fefd8 = v6651;

    // 0x1803a7c64: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1803a7c69;

    // 0x1803a7c71: call qword ptr [rax + 0x40]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x1803a7c74;

    // 0x185e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
