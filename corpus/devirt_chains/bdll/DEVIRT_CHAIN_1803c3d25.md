# Devirtualized pseudocode — chain bdll_1803c3d25

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c3d25` |
| seed | `0x7d53ad7abb58b7c1` |
| insns_emulated | `3436` |
| expected_insns | `767` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x46ef5a15583e7d6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 721 |
| raw mem_writes | 6255 |
| stmts after lifting | 1846 |
| constant-only writes before fold | 953 |
| constant-only writes after fold  | 953 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 421 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x46ef5a15583e690e
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x46ef5a15583e7d6e
```

## CSE common sub-expressions

```
    t1 = (v2848 + v2058)
    t2 = (v2865 - v2855)
    t3 = (v2877 + v2869)
    t4 = concat(extract<63:8>(v2247), 0x0)
    t5 = concat(extract<63:8>(v2247), 0x1)
    t6 = (v2974 + v2855)
    t7 = (v3227 ^ v3225)
    t8 = (v3229 * v3225)
    t9 = (v3240 >> 0x3c)
   t10 = (v3249 >> 0x20)
   t11 = (v3251 >> (zext<64>(extract<7:0>(v3242)) & 0x3f))
   t12 = (v3258 ^ v3236)
   t13 = (v3280 * v3225)
   t14 = (v3293 ^ v3291)
   t15 = (v3295 * v3291)
   t16 = (v3306 >> 0x3c)
   t17 = (v3315 >> 0x20)
   t18 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t19 = (v3324 ^ v3302)
   t20 = (v3331 * v3291)
   t21 = (v3338 ^ v3287)
   t22 = (v3349 + v3342)
   t23 = (v3361 ^ v3359)
   t24 = (v3363 * v3359)
   t25 = (v3374 >> 0x3c)
   t26 = (v3383 >> 0x20)
   t27 = (v3385 >> (zext<64>(extract<7:0>(v3376)) & 0x3f))
   t28 = (v3392 ^ v3370)
   t29 = (v3399 * v3359)
   t30 = (v3406 ^ v3287)
   t31 = (v3419 ^ v3417)
   t32 = (v3421 * v3417)
   t33 = (v3432 >> 0x3c)
   t34 = (v3441 >> 0x20)
   t35 = (v3443 >> (zext<64>(extract<7:0>(v3434)) & 0x3f))
   t36 = (v3457 ^ v3410)
   t37 = (v3450 ^ v3428)
   t38 = (v3466 * v3417)
   t39 = (v3473 ^ v3287)
   t40 = (v3484 ^ v3477)
   t41 = (v3486 | v3459)
   t42 = concat(0x0, ((v3505 == 1) ? 0x1 : 0x0))
   t43 = (v3012 ^ v3509)
   t44 = (v3511 * v3509)
   t45 = (v3522 >> 0x3c)
   t46 = (v3531 >> 0x20)
   t47 = (v3533 >> (zext<64>(extract<7:0>(v3524)) & 0x3f))
   t48 = (v3540 ^ v3518)
   t49 = (v3547 * v3509)
   t50 = (v3554 ^ v3287)
   t51 = concat(0x0, ((v3580 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3584)
   t53 = (v3585 * v3351)
   t54 = (v3838 - v3632)
   t55 = (v3848 + v3632)
   t56 = (v4014 - v4021)
   t57 = (v4037 + v4029)
   t58 = (v4255 - v4051)
   t59 = (v4475 - v4051)
   t60 = (v4482 - v4278)
   t61 = (v4498 + v4490)
   t62 = (v4541 ^ v4537)
   t63 = (v4543 * v4537)
   t64 = (v4554 >> 0x3c)
   t65 = (v4563 >> 0x20)
   t66 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t67 = (v4572 ^ v4550)
   t68 = (v4579 * v4537)
   t69 = (v4592 ^ v4590)
   t70 = (v4594 * v4590)
   t71 = (v4605 >> 0x3c)
   t72 = (v4614 >> 0x20)
   t73 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t74 = (v4623 ^ v4601)
   t75 = (v4630 * v4590)
   t76 = (v4586 ^ v4637)
   t77 = (v4650 ^ v4648)
   t78 = (v4652 * v4648)
   t79 = (v4663 >> 0x3c)
   t80 = (v4672 >> 0x20)
   t81 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t82 = (v4688 ^ v4641)
   t83 = (v4681 ^ v4659)
   t84 = (v4697 * v4648)
   t85 = (v4704 ^ v4637)
   t86 = (v4715 ^ v4708)
   t87 = (v4733 + v4051)
   t88 = (v4743 - v4735)
   t89 = (v4717 | v4690)
   t90 = concat(extract<63:8>(v4770), ((v4775 == 1) ? 0x1 : 0x0))
   t91 = (v4792 ^ v4779)
   t92 = (v4794 * v4779)
   t93 = (v4805 >> 0x3c)
   t94 = (v4814 >> 0x20)
   t95 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t96 = (v4823 ^ v4801)
   t97 = (v4830 * v4779)
   t98 = concat(extract<63:8>(v4770), 0x0)
   t99 = (v4837 ^ v4637)
  t100 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
  t101 = (v4539 ^ v4876)
  t102 = (v4878 * v4876)
  t103 = (v4889 >> 0x3c)
  t104 = (v4898 >> 0x20)
  t105 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t106 = (v4907 ^ v4885)
  t107 = (v4923 * v4876)
  t108 = (v4930 ^ v4637)
  t109 = (v4952 - v4051)
  t110 = (v4954 - v4278)
  t111 = (v4986 + v4978)
  t112 = (v4735 + v2805)
  t113 = (v5012 + v5004)
  t114 = concat(extract<63:8>(v5026), 0x74)
  t115 = concat(extract<63:8>(v5004), 0x0)
  t116 = -(v5180)
  t117 = (v5212 - v5180)
  t118 = (v5214 - v5199)
  t119 = (v5230 + v5199)
  t120 = (v5180 + v5234)
  t121 = -(v5234)
  t122 = (v5312 ^ v5320)
  t123 = (v5329 - v5322)
  t124 = (v5339 + v5322)
  t125 = (v5320 - v5369)
  t126 = (v5386 + v5369)
  t127 = (v5411 >> 0x1a)
  t128 = zext<?>(v5459)
  t129 = zext<?>(v5481)
  t130 = zext<?>(v5496)
  t131 = zext<?>(v5504)
  t132 = (v5497 * 0x455465)
  t133 = (v5516 << 0x1a)
  t134 = (v5505 * 0x455465)
  t135 = (v5518 + v5525)
  t136 = (v5505 * 0x341f75b)
  t137 = (v5552 << 0x1a)
  t138 = (v5554 + v5540)
  t139 = (v5540 & v5569)
  t140 = (v5589 & v5569)
  t141 = zext<?>(v5600)
  t142 = zext<?>(v5603)
  t143 = zext<?>(v5611)
  t144 = zext<?>(v5620)
  t145 = zext<?>(v5623)
  t146 = zext<?>(v5631)
  t147 = zext<?>(v5640)
  t148 = zext<?>(v5649)
  t149 = zext<?>(v5658)
  t150 = (v5666 >> 0x1a)
  t151 = (v5561 >> 0x19)
  t152 = zext<?>(v5682)
  t153 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, (((~(v5723) & ~(v5727)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5738)
  t156 = zext<?>(v5749)
  t157 = zext<?>(v5760)
  t158 = zext<?>(v5775)
  t159 = zext<?>(v5784)
  t160 = zext<?>(v5793)
  t161 = (v5785 << 0x1a)
  t162 = (v5659 | v5801)
  t163 = zext<?>(v5815)
  t164 = zext<?>(v5820)
  t165 = zext<?>(v5825)
  t166 = (v5512 >> 0x1a)
  t167 = zext<?>(v5841)
  t168 = (v5548 >> 0x1a)
  t169 = zext<?>(v5857)
  t170 = concat(0x0, (((~(v5877) & ~(v5881)) == 1) ? 0x1 : 0x0))
  t171 = (v5926 >> 0x34)
  t172 = zext<?>(v5951)
  t173 = concat(extract<63:16>(v5928), (extract<15:0>(v5928) + zext<?>(v5981)))
  t174 = zext<?>(v5995)
  t175 = zext<?>(v6012)
  t176 = zext<?>(v6017)
  t177 = zext<?>(v6034)
  t178 = concat(0x0, ((v6055 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6059)
  t180 = concat(0x0, ((v6080 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v6088)
  t182 = (v5591 >> 0x33)
  t183 = zext<?>(v6103)
  t184 = zext<?>(v6106)
  t185 = concat(0x0, (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v6131)
  t187 = zext<?>(v6134)
  t188 = zext<?>(v6142)
  t189 = concat(0x0, ((v6163 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v6167)
  t191 = zext<?>(v6175)
  t192 = zext<?>(v6183)
  t193 = zext<?>(v6192)
  t194 = zext<?>(v6201)
  t195 = (v5808 & v6210)
  t196 = zext<?>(v6219)
  t197 = (v6220 << 0x34)
  t198 = (v6212 | v6228)
  t199 = concat(extract<63:8>(v6035), 0x0)
  t200 = concat(extract<63:8>(v6143), 0x74)
  t201 = concat(extract<63:8>(v6316), 0x1)
  t202 = concat(extract<63:8>(v6316), 0x0)
  t203 = -(v6235)
  t204 = (v6419 + v4934)
  t205 = (v6620 + v6264)
  t206 = extract<63:56>(v2059)
  t207 = extract<55:48>(v2059)
  t208 = extract<47:40>(v2059)
  t209 = extract<39:32>(v2059)
  t210 = extract<31:24>(v2059)
  t211 = extract<23:16>(v2059)
  t212 = extract<15:8>(v2059)
  t213 = extract<63:56>(v2050)
  t214 = extract<55:48>(v2050)
  t215 = extract<47:40>(v2050)
  t216 = extract<39:32>(v2050)
  t217 = extract<31:24>(v2050)
  t218 = extract<23:16>(v2050)
  t219 = extract<15:8>(v2050)
  t220 = extract<63:56>(v2056)
  t221 = extract<55:48>(v2056)
  t222 = extract<47:40>(v2056)
  t223 = extract<39:32>(v2056)
  t224 = extract<31:24>(v2056)
  t225 = extract<23:16>(v2056)
  t226 = extract<15:8>(v2056)
  t227 = extract<63:56>(v2048)
  t228 = extract<55:48>(v2048)
  t229 = extract<47:40>(v2048)
  t230 = extract<39:32>(v2048)
  t231 = extract<31:24>(v2048)
  t232 = extract<23:16>(v2048)
  t233 = extract<15:8>(v2048)
  t234 = extract<63:56>(v2049)
  t235 = extract<55:48>(v2049)
  t236 = extract<47:40>(v2049)
  t237 = extract<39:32>(v2049)
  t238 = extract<31:24>(v2049)
  t239 = extract<23:16>(v2049)
  t240 = extract<15:8>(v2049)
  t241 = extract<63:56>(v2055)
  t242 = extract<55:48>(v2055)
  t243 = extract<47:40>(v2055)
  t244 = extract<39:32>(v2055)
  t245 = extract<31:24>(v2055)
  t246 = extract<23:16>(v2055)
  t247 = extract<15:8>(v2055)
  t248 = extract<63:56>(v2054)
  t249 = extract<55:48>(v2054)
  t250 = extract<47:40>(v2054)
  t251 = extract<39:32>(v2054)
  t252 = extract<31:24>(v2054)
  t253 = extract<23:16>(v2054)
  t254 = extract<15:8>(v2054)
  t255 = extract<63:56>(v2051)
  t256 = extract<55:48>(v2051)
  t257 = extract<47:40>(v2051)
  t258 = extract<39:32>(v2051)
  t259 = extract<31:24>(v2051)
  t260 = extract<23:16>(v2051)
  t261 = extract<15:8>(v2051)
  t262 = extract<63:56>(v2247)
  t263 = extract<55:48>(v2247)
  t264 = extract<47:40>(v2247)
  t265 = extract<39:32>(v2247)
  t266 = extract<31:24>(v2247)
  t267 = extract<23:16>(v2247)
  t268 = extract<15:8>(v2247)
  t269 = extract<63:56>(v2058)
  t270 = extract<55:48>(v2058)
  t271 = extract<47:40>(v2058)
  t272 = extract<39:32>(v2058)
  t273 = extract<31:24>(v2058)
  t274 = extract<23:16>(v2058)
  t275 = extract<15:8>(v2058)
  t276 = extract<63:56>(v2053)
  t277 = extract<55:48>(v2053)
  t278 = extract<47:40>(v2053)
  t279 = extract<39:32>(v2053)
  t280 = extract<31:24>(v2053)
  t281 = extract<23:16>(v2053)
  t282 = extract<15:8>(v2053)
  t283 = extract<63:56>(v2057)
  t284 = extract<55:48>(v2057)
  t285 = extract<47:40>(v2057)
  t286 = extract<39:32>(v2057)
  t287 = extract<31:24>(v2057)
  t288 = extract<23:16>(v2057)
  t289 = extract<15:8>(v2057)
  t290 = extract<63:56>(v2818)
  t291 = extract<55:48>(v2818)
  t292 = extract<47:40>(v2818)
  t293 = extract<39:32>(v2818)
  t294 = extract<31:24>(v2818)
  t295 = extract<23:16>(v2818)
  t296 = extract<15:8>(v2818)
  t297 = extract<63:56>(v2936)
  t298 = extract<55:48>(v2936)
  t299 = extract<47:40>(v2936)
  t300 = extract<39:32>(v2936)
  t301 = extract<31:24>(v2936)
  t302 = extract<23:16>(v2936)
  t303 = extract<15:8>(v2936)
  t304 = extract<63:56>(v2986)
  t305 = extract<55:48>(v2986)
  t306 = extract<47:40>(v2986)
  t307 = extract<39:32>(v2986)
  t308 = extract<31:24>(v2986)
  t309 = extract<23:16>(v2986)
  t310 = extract<15:8>(v2986)
  t311 = extract<63:56>(v2999)
  t312 = extract<55:48>(v2999)
  t313 = extract<47:40>(v2999)
  t314 = extract<39:32>(v2999)
  t315 = extract<31:24>(v2999)
  t316 = extract<23:16>(v2999)
  t317 = extract<15:8>(v2999)
  t318 = extract<63:56>(v3014)
  t319 = extract<55:48>(v3014)
  t320 = extract<47:40>(v3014)
  t321 = extract<39:32>(v3014)
  t322 = extract<31:24>(v3014)
  t323 = extract<23:16>(v3014)
  t324 = extract<15:8>(v3014)
  t325 = extract<63:56>(v3042)
  t326 = extract<55:48>(v3042)
  t327 = extract<47:40>(v3042)
  t328 = extract<39:32>(v3042)
  t329 = extract<31:24>(v3042)
  t330 = extract<23:16>(v3042)
  t331 = extract<15:8>(v3042)
  t332 = (v3558 - v3565)
  t333 = (extract<31:0>(v3582) & extract<31:0>(v3507))
  t334 = (v4848 - v4855)
  t335 = extract<63:56>(v4934)
  t336 = extract<55:48>(v4934)
  t337 = extract<47:40>(v4934)
  t338 = extract<39:32>(v4934)
  t339 = extract<31:24>(v4934)
  t340 = extract<23:16>(v4934)
  t341 = extract<15:8>(v4934)
  t342 = extract<63:56>(v5026)
  t343 = extract<55:48>(v5026)
  t344 = extract<47:40>(v5026)
  t345 = extract<39:32>(v5026)
  t346 = extract<31:24>(v5026)
  t347 = extract<23:16>(v5026)
  t348 = extract<15:8>(v5026)
  t349 = extract<63:56>(v5161)
  t350 = extract<55:48>(v5161)
  t351 = extract<47:40>(v5161)
  t352 = extract<39:32>(v5161)
  t353 = extract<31:24>(v5161)
  t354 = extract<23:16>(v5161)
  t355 = extract<15:8>(v5161)
  t356 = extract<63:56>(v5282)
  t357 = extract<55:48>(v5282)
  t358 = extract<47:40>(v5282)
  t359 = extract<39:32>(v5282)
  t360 = extract<31:24>(v5282)
  t361 = extract<23:16>(v5282)
  t362 = extract<15:8>(v5282)
  t363 = extract<63:56>(v5343)
  t364 = extract<55:48>(v5343)
  t365 = extract<47:40>(v5343)
  t366 = extract<39:32>(v5343)
  t367 = extract<31:24>(v5343)
  t368 = extract<23:16>(v5343)
  t369 = extract<15:8>(v5343)
  t370 = extract<63:56>(v5390)
  t371 = extract<55:48>(v5390)
  t372 = extract<47:40>(v5390)
  t373 = extract<39:32>(v5390)
  t374 = extract<31:24>(v5390)
  t375 = extract<23:16>(v5390)
  t376 = extract<15:8>(v5390)
  t377 = extract<31:0>(v5413)
  t378 = (v5459 & 0x3ffffff)
  t379 = extract<31:24>(v5481)
  t380 = extract<23:16>(v5481)
  t381 = extract<15:8>(v5481)
  t382 = (extract<31:0>(v5409) & 0x3ffffff)
  t383 = extract<63:56>(v5525)
  t384 = extract<55:48>(v5525)
  t385 = extract<47:40>(v5525)
  t386 = extract<39:32>(v5525)
  t387 = extract<31:24>(v5525)
  t388 = extract<23:16>(v5525)
  t389 = extract<15:8>(v5525)
  t390 = extract<63:56>(v5571)
  t391 = extract<55:48>(v5571)
  t392 = extract<47:40>(v5571)
  t393 = extract<39:32>(v5571)
  t394 = extract<31:24>(v5571)
  t395 = extract<23:16>(v5571)
  t396 = extract<15:8>(v5571)
  t397 = extract<31:0>(v5561)
  t398 = (v5600 & 0x3e690e)
  t399 = (v5603 + v5603)
  t400 = extract<31:0>((v5561 + v5598))
  t401 = (v5620 & 0x3ffffff)
  t402 = -(v5611)
  t403 = (v5631 + extract<31:0>(v5561))
  t404 = (v5640 + 0x3e690e)
  t405 = (v5649 & 0x3ffffff)
  t406 = (extract<31:0>(v5675) & 0x3ad0aac)
  t407 = (v5623 - 0x3e690e)
  t408 = extract<31:0>(v5705)
  t409 = (v5658 - v5623)
  t410 = extract<31:0>(v5729)
  t411 = (extract<31:0>(v5668) + extract<31:0>(v5705))
  t412 = (0x3d68556 + v5738)
  t413 = (v5749 & 0x3ffffff)
  t414 = extract<31:24>(v5760)
  t415 = extract<23:16>(v5760)
  t416 = extract<15:8>(v5760)
  t417 = (v5749 - v5682)
  t418 = (v5775 - extract<31:0>(v5729))
  t419 = (0x3ffffff & v5784)
  t420 = (v5504 * 0x6bd)
  t421 = (v5496 * 0x341f75b)
  t422 = (v5815 + v5820)
  t423 = (extract<31:0>(v5834) + v5825)
  t424 = (extract<31:0>(v5850) + v5841)
  t425 = (v5525 - v5873)
  t426 = extract<31:0>(v5928)
  t427 = extract<31:0>(v5987)
  t428 = (v5995 * 0x455465)
  t429 = (v6012 + v5857)
  t430 = (v5591 - v5873)
  t431 = ((extract<31:0>(v5883) + v6017) + zext<?>(v6028))
  t432 = (v5738 & 0x3ffffff)
  t433 = (extract<31:0>(v6057) & extract<31:0>(v5705))
  t434 = (v5760 - 0x3d68556)
  t435 = (extract<31:0>(v6086) | v6059)
  t436 = extract<31:0>((v6096 + (v6035 * 0x2)))
  t437 = (v6103 & 0x8dd)
  t438 = (v5793 - v5760)
  t439 = (v5682 | v6131)
  t440 = -(v6134)
  t441 = (v6142 & 0x3ffffff)
  t442 = (extract<31:0>(v6165) & v6131)
  t443 = (v6167 | extract<31:0>(v6129))
  t444 = (v6175 + v6106)
  t445 = (v6088 + v6034)
  t446 = (v6192 - v6183)
  t447 = (v6201 + 0x46e)
  t448 = extract<63:56>(v6264)
  t449 = extract<55:48>(v6264)
  t450 = extract<47:40>(v6264)
  t451 = extract<39:32>(v6264)
  t452 = extract<31:24>(v6264)
  t453 = extract<23:16>(v6264)
  t454 = extract<15:8>(v6264)
  t455 = extract<63:56>(v6277)
  t456 = extract<55:48>(v6277)
  t457 = extract<47:40>(v6277)
  t458 = extract<39:32>(v6277)
  t459 = extract<31:24>(v6277)
  t460 = extract<23:16>(v6277)
  t461 = extract<15:8>(v6277)
  t462 = extract<63:56>(v6290)
  t463 = extract<55:48>(v6290)
  t464 = extract<47:40>(v6290)
  t465 = extract<39:32>(v6290)
  t466 = extract<31:24>(v6290)
  t467 = extract<23:16>(v6290)
  t468 = extract<15:8>(v6290)
  t469 = extract<63:56>(v6303)
  t470 = extract<55:48>(v6303)
  t471 = extract<47:40>(v6303)
  t472 = extract<39:32>(v6303)
  t473 = extract<31:24>(v6303)
  t474 = extract<23:16>(v6303)
  t475 = extract<15:8>(v6303)
  t476 = extract<63:56>(v6316)
  t477 = extract<55:48>(v6316)
  t478 = extract<47:40>(v6316)
  t479 = extract<39:32>(v6316)
  t480 = extract<31:24>(v6316)
  t481 = extract<23:16>(v6316)
  t482 = extract<15:8>(v6316)
  t483 = extract<63:56>(v6370)
  t484 = extract<55:48>(v6370)
  t485 = extract<47:40>(v6370)
  t486 = extract<39:32>(v6370)
  t487 = extract<31:24>(v6370)
  t488 = extract<23:16>(v6370)
  t489 = extract<15:8>(v6370)
  t490 = extract<7:0>(v6716)
  t491 = (0x2 * extract<7:0>(v6716))
  t492 = (0x3 * extract<7:0>(v6716))
  t493 = (0x4 * extract<7:0>(v6716))
  t494 = (0x5 * extract<7:0>(v6716))
  t495 = (0x6 * extract<7:0>(v6716))
  t496 = (0x7 * extract<7:0>(v6716))
  t497 = (0x8 * extract<7:0>(v6716))
  t498 = (0x9 * extract<7:0>(v6716))
  t499 = (0xa * extract<7:0>(v6716))
  t500 = (0xb * extract<7:0>(v6716))
  t501 = (0xc * extract<7:0>(v6716))
  t502 = (0xd * extract<7:0>(v6716))
  t503 = (0xe * extract<7:0>(v6716))
  t504 = (0xf * extract<7:0>(v6716))
  t505 = (0x10 * extract<7:0>(v6716))
  t506 = (0x11 * extract<7:0>(v6716))
  t507 = (0x12 * extract<7:0>(v6716))
  t508 = (0x13 * extract<7:0>(v6716))
  t509 = (0x14 * extract<7:0>(v6716))
  t510 = (0x15 * extract<7:0>(v6716))
  t511 = (0x16 * extract<7:0>(v6716))
  t512 = (0x17 * extract<7:0>(v6716))
  t513 = (0x18 * extract<7:0>(v6716))
  t514 = (0x19 * extract<7:0>(v6716))
  t515 = (0x1a * extract<7:0>(v6716))
  t516 = (0x1b * extract<7:0>(v6716))
  t517 = (0x1c * extract<7:0>(v6716))
  t518 = (0x1d * extract<7:0>(v6716))
  t519 = (0x1e * extract<7:0>(v6716))
  t520 = (0x1f * extract<7:0>(v6716))
  t521 = (0x20 * extract<7:0>(v6716))
  t522 = (0x21 * extract<7:0>(v6716))
  t523 = (0x22 * extract<7:0>(v6716))
  t524 = (0x23 * extract<7:0>(v6716))
  t525 = (0x24 * extract<7:0>(v6716))
  t526 = (0x25 * extract<7:0>(v6716))
  t527 = (0x26 * extract<7:0>(v6716))
  t528 = (0x27 * extract<7:0>(v6716))
  t529 = (0x28 * extract<7:0>(v6716))
  t530 = (0x29 * extract<7:0>(v6716))
  t531 = (0x2a * extract<7:0>(v6716))
  t532 = (0x2b * extract<7:0>(v6716))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18155a159: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180dec3ce: mov rbp, rsp
    rbp = v2783;

    // 0x180dec3d8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180dec3e3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180dec3ec: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180dec3f8: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2744;

    // 0x180dec40d: add rax, qword ptr [r12 + 0x120]
    rax = t1;

    // 0x180dec41c: mov rdx, rcx
    rdx = v2863;

    // 0x180dec41f: mov r14, rcx
    r14 = v2863;

    // 0x180dec422: sub rdx, rax
    rdx = t2;

    // 0x180dec42f: add rcx, rdx
    rcx = t3;

    // 0x180dec469: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180dec47f: setb bl
    rbx = t4;

    // 0x180dec485: or bl, dl
    rbx = t5;

    // 0x180dec48a: imul rcx, rsi
    rcx = v2879;

    // 0x180dec48e: add rcx, rax
    rcx = t6;

    // 0x180dec491: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180dec49d: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180dec4a9: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180dec4b1: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180dec4c9: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180dec4d1: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180dec4e0: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x180dec50a: mov r9, rax
    r9 = v3070;

    // 0x180dec529: or rcx, r9
    rcx = v3085;

    // 0x180dec52c: mov r8, rax
    r8 = v3070;

    // 0x180dec54b: or rax, r8
    rax = v3185;

    // 0x180dec55f: mov r11, rdx
    r11 = v3012;

    // 0x180dec562: xor r11, r9
    r11 = t7;

    // 0x180dec565: imul r11, r9
    r11 = t8;

    // 0x180dec569: mov rcx, r11
    rcx = v3236;

    // 0x180dec56c: shr rcx, 0x3c
    rcx = t9;

    // 0x180dec570: mov r8, r11
    r8 = v3236;

    // 0x180dec573: shr r8, 0x20
    r8 = t10;

    // 0x180dec577: shr r8, cl
    r8 = t11;

    // 0x180dec57a: imul r14, rsi
    r14 = v3217;

    // 0x180dec582: xor r8, r11
    r8 = t12;

    // 0x180dec585: imul r8, r9
    r8 = t13;

    // 0x180dec593: mov r9, rdx
    r9 = v3012;

    // 0x180dec596: xor r9, rsi
    r9 = t14;

    // 0x180dec599: imul r9, rsi
    r9 = t15;

    // 0x180dec59d: mov rcx, r9
    rcx = v3302;

    // 0x180dec5a0: shr rcx, 0x3c
    rcx = t16;

    // 0x180dec5a4: mov r11, r9
    r11 = v3302;

    // 0x180dec5a7: shr r11, 0x20
    r11 = t17;

    // 0x180dec5ab: shr r11, cl
    r11 = t18;

    // 0x180dec5ae: xor r11, r9
    r11 = t19;

    // 0x180dec5b1: imul r11, rsi
    r11 = t20;

    // 0x180dec5b5: xor r11, r8
    r11 = t21;

    // 0x180dec5c2: add rsi, r11
    rsi = t22;

    // 0x180dec5cf: mov rbx, rdx
    rbx = v3012;

    // 0x180dec5d2: xor rbx, r11
    rbx = t23;

    // 0x180dec5d5: imul rbx, r11
    rbx = t24;

    // 0x180dec5d9: mov rcx, rbx
    rcx = v3370;

    // 0x180dec5dc: shr rcx, 0x3c
    rcx = t25;

    // 0x180dec5e0: mov r9, rbx
    r9 = v3370;

    // 0x180dec5e3: shr r9, 0x20
    r9 = t26;

    // 0x180dec5e7: shr r9, cl
    r9 = t27;

    // 0x180dec5ea: xor r9, rbx
    r9 = t28;

    // 0x180dec5ed: imul r9, r11
    r9 = t29;

    // 0x180dec5f1: xor r9, r8
    r9 = t30;

    // 0x180dec5fe: mov rbx, rdx
    rbx = v3012;

    // 0x180dec601: xor rbx, r11
    rbx = t31;

    // 0x180dec604: imul rbx, r11
    rbx = t32;

    // 0x180dec608: mov rcx, rbx
    rcx = v3428;

    // 0x180dec60b: shr rcx, 0x3c
    rcx = t33;

    // 0x180dec60f: mov r14, rbx
    r14 = v3428;

    // 0x180dec612: shr r14, 0x20
    r14 = t34;

    // 0x180dec616: shr r14, cl
    r14 = t35;

    // 0x180dec623: xor rcx, r9
    rcx = t36;

    // 0x180dec626: xor r14, rbx
    r14 = t37;

    // 0x180dec629: imul r14, r11
    r14 = t38;

    // 0x180dec62d: xor r14, r8
    r14 = t39;

    // 0x180dec63a: xor r9, r14
    r9 = t40;

    // 0x180dec63f: or r9, rcx
    r9 = t41;

    // 0x180dec642: sete bl
    rbx = t42;

    // 0x180dec64f: xor rdx, r9
    rdx = t43;

    // 0x180dec652: imul rdx, r9
    rdx = t44;

    // 0x180dec656: mov rcx, rdx
    rcx = v3518;

    // 0x180dec659: shr rcx, 0x3c
    rcx = t45;

    // 0x180dec65d: mov r11, rdx
    r11 = v3518;

    // 0x180dec660: shr r11, 0x20
    r11 = t46;

    // 0x180dec664: shr r11, cl
    r11 = t47;

    // 0x180dec667: xor r11, rdx
    r11 = t48;

    // 0x180dec66a: imul r11, r9
    r11 = t49;

    // 0x180dec66e: xor r11, r8
    r11 = t50;

    // 0x180dec680: sete al
    rax = t51;

    // 0x180dec683: and eax, ebx
    rax = t52;

    // 0x180dec68f: mov r11, r13
    r11 = v3040;

    // 0x180dec692: xor r11, r9
    r11 = v3592;

    // 0x180dec699: mov rcx, r11
    rcx = v3603;

    // 0x180dec6a0: mov r8, r11
    r8 = v3603;

    // 0x180dec6aa: imul rax, rsi
    rax = t53;

    // 0x180dec6bf: mov r11, r13
    r11 = v3040;

    // 0x180dec6c2: xor r11, r9
    r11 = v3647;

    // 0x180dec6c9: mov rcx, r11
    rcx = v3658;

    // 0x180dec6d0: mov rsi, r11
    rsi = v3658;

    // 0x180dec6d7: shr rsi, cl
    rsi = v3673;

    // 0x180dec6f1: mov rdx, rcx
    rdx = v3707;

    // 0x180dec705: mov r9, r13
    r9 = v3040;

    // 0x180dec708: xor r9, r8
    r9 = v3727;

    // 0x180dec70f: mov rcx, r9
    rcx = v3738;

    // 0x180dec716: mov r11, r9
    r11 = v3738;

    // 0x180dec75d: sub r8, rax
    r8 = t54;

    // 0x180dec760: imul r8, rcx
    r8 = v3840;

    // 0x180dec764: mov rcx, rdx
    rcx = v3714;

    // 0x180dec777: mov r11, r13
    r11 = v3040;

    // 0x180dec77a: xor r11, r9
    r11 = v3863;

    // 0x180dec781: mov rcx, r11
    rcx = v3874;

    // 0x180dec788: mov r14, r11
    r14 = v3874;

    // 0x180dec7bd: mov r14, r9
    r14 = v3943;

    // 0x180dec7d1: mov r9, r13
    r9 = v3040;

    // 0x180dec7d4: xor r9, rdx
    r9 = v3963;

    // 0x180dec7db: mov rcx, r9
    rcx = v3974;

    // 0x180dec7e2: mov rbx, r9
    rbx = v3974;

    // 0x180dec7f6: add r8, rax
    r8 = t55;

    // 0x180dec7f9: sub rbx, r8
    rbx = t56;

    // 0x180dec806: add r10, rbx
    r10 = t57;

    // 0x180dec80d: add r10, r8
    r10 = v4021;

    // 0x180dec81a: mov r9, r13
    r9 = v3040;

    // 0x180dec81d: xor r9, r8
    r9 = v4059;

    // 0x180dec824: mov rcx, r9
    rcx = v4070;

    // 0x180dec82b: mov rsi, r9
    rsi = v4070;

    // 0x180dec83f: mov r14, r13
    r14 = v3040;

    // 0x180dec842: xor r14, rbx
    r14 = v4099;

    // 0x180dec849: mov rcx, r14
    rcx = v4110;

    // 0x180dec850: mov rax, r14
    rax = v4110;

    // 0x180dec882: mov r9, r13
    r9 = v3040;

    // 0x180dec885: xor r9, rsi
    r9 = v4177;

    // 0x180dec88c: mov rcx, r9
    rcx = v4188;

    // 0x180dec893: mov rbx, r9
    rbx = v4188;

    // 0x180dec89a: shr rbx, cl
    rbx = v4203;

    // 0x180dec8c6: sub rsi, r10
    rsi = t58;

    // 0x180dec8d0: imul rsi, rcx
    rsi = v4257;

    // 0x180dec8eb: mov r9, r13
    r9 = v3040;

    // 0x180dec8f2: xor r9, r8
    r9 = v4302;

    // 0x180dec8f9: mov rcx, r9
    rcx = v4324;

    // 0x180dec900: mov r14, r9
    r14 = v4324;

    // 0x180dec938: mov rdx, rdi
    rdx = v4404;

    // 0x180dec949: mov r8, r13
    r8 = v3040;

    // 0x180dec94c: xor r8, rdi
    r8 = v4424;

    // 0x180dec953: mov rcx, r8
    rcx = v4435;

    // 0x180dec95a: mov r9, r8
    r9 = v4435;

    // 0x180dec96e: sub r9, r10
    r9 = t59;

    // 0x180dec971: sub r9, rsi
    r9 = t60;

    // 0x180dec97e: add rax, r9
    rax = t61;

    // 0x180dec992: mov r13, r15
    r13 = v2844;

    // 0x180dec9a9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3014;

    // 0x180dec9ad: mov r9, rdx
    r9 = v4539;

    // 0x180dec9b0: xor r9, rdi
    r9 = t62;

    // 0x180dec9b3: imul r9, rdi
    r9 = t63;

    // 0x180dec9b7: mov rcx, r9
    rcx = v4550;

    // 0x180dec9ba: shr rcx, 0x3c
    rcx = t64;

    // 0x180dec9be: mov r8, r9
    r8 = v4550;

    // 0x180dec9c1: shr r8, 0x20
    r8 = t65;

    // 0x180dec9c5: shr r8, cl
    r8 = t66;

    // 0x180dec9c8: xor r8, r9
    r8 = t67;

    // 0x180dec9cb: imul r8, rdi
    r8 = t68;

    // 0x180dec9d9: mov r14, rdx
    r14 = v4539;

    // 0x180dec9dc: xor r14, r9
    r14 = t69;

    // 0x180dec9df: imul r14, r9
    r14 = t70;

    // 0x180dec9e3: mov rcx, r14
    rcx = v4601;

    // 0x180dec9e6: shr rcx, 0x3c
    rcx = t71;

    // 0x180dec9ea: mov rdi, r14
    rdi = v4601;

    // 0x180dec9ed: shr rdi, 0x20
    rdi = t72;

    // 0x180dec9f1: shr rdi, cl
    rdi = t73;

    // 0x180dec9f4: xor rdi, r14
    rdi = t74;

    // 0x180dec9f7: imul rdi, r9
    rdi = t75;

    // 0x180dec9fb: xor r8, rdi
    r8 = t76;

    // 0x180deca08: mov r14, rdx
    r14 = v4539;

    // 0x180deca0b: xor r14, r9
    r14 = t77;

    // 0x180deca0e: imul r14, r9
    r14 = t78;

    // 0x180deca12: mov rcx, r14
    rcx = v4659;

    // 0x180deca15: shr rcx, 0x3c
    rcx = t79;

    // 0x180deca19: mov r15, r14
    r15 = v4659;

    // 0x180deca1c: shr r15, 0x20
    r15 = t80;

    // 0x180deca20: shr r15, cl
    r15 = t81;

    // 0x180deca2d: xor rcx, r8
    rcx = t82;

    // 0x180deca30: xor r15, r14
    r15 = t83;

    // 0x180deca33: imul r15, r9
    r15 = t84;

    // 0x180deca37: xor r15, rdi
    r15 = t85;

    // 0x180deca44: xor r14, r15
    r14 = t86;

    // 0x180deca4d: lea r8, [rsi + rax]
    r8 = v4278;

    // 0x180deca51: add r8, r10
    r8 = t87;

    // 0x180deca5e: sub r9, r8
    r9 = t88;

    // 0x180deca6d: or r14, rcx
    r14 = t89;

    // 0x180deca70: sete r14b
    r14 = t90;

    // 0x180deca85: mov r12, rdx
    r12 = v4539;

    // 0x180deca88: xor r12, r15
    r12 = t91;

    // 0x180deca8b: imul r12, r15
    r12 = t92;

    // 0x180deca8f: mov rcx, r12
    rcx = v4801;

    // 0x180deca92: shr rcx, 0x3c
    rcx = t93;

    // 0x180deca96: mov r13, r12
    r13 = v4801;

    // 0x180deca99: shr r13, 0x20
    r13 = t94;

    // 0x180deca9d: shr r13, cl
    r13 = t95;

    // 0x180decaa0: xor r13, r12
    r13 = t96;

    // 0x180decaa3: imul r13, r15
    r13 = t97;

    // 0x180decaa7: and r14b, bl
    r14 = t98;

    // 0x180decaaa: xor r13, rdi
    r13 = t99;

    // 0x180decabc: sete bl
    rbx = t100;

    // 0x180decabf: mov r15, rbx
    r15 = v4872;

    // 0x180decacc: xor rdx, rbx
    rdx = t101;

    // 0x180decacf: imul rdx, rbx
    rdx = t102;

    // 0x180decad3: mov rcx, rdx
    rcx = v4885;

    // 0x180decad6: shr rcx, 0x3c
    rcx = t103;

    // 0x180decada: mov r12, rdx
    r12 = v4885;

    // 0x180decadd: shr r12, 0x20
    r12 = t104;

    // 0x180decae1: shr r12, cl
    r12 = t105;

    // 0x180decaeb: xor r12, rdx
    r12 = t106;

    // 0x180decaee: imul r12, rbx
    r12 = t107;

    // 0x180decaf2: xor r12, rdi
    r12 = t108;

    // 0x180decaf9: mov rcx, r12
    rcx = v4934;

    // 0x180decafc: sub rcx, r10
    rcx = t109;

    // 0x180decaff: sub rcx, rsi
    rcx = t110;

    // 0x180decb02: sub rcx, rax
    rcx = v4962;

    // 0x180decb05: sub rcx, r9
    rcx = v4970;

    // 0x180decb12: add rax, rcx
    rax = t111;

    // 0x180decb15: add r8, qword ptr [rbp - 0xa8]
    r8 = t112;

    // 0x180decb1c: add r8, r9
    r8 = v4996;

    // 0x180decb29: add rcx, r8
    rcx = t113;

    // 0x180decb30: add rcx, rax
    rcx = v5014;

    // 0x180decb41: mov rdi, qword ptr [rbp - 0x68]
    rdi = v2818;

    // 0x180decb45: mov r9, qword ptr [rbp - 0x30]
    r9 = v3070;

    // 0x180decb49: sub rdi, r9
    rdi = v5052;

    // 0x180decb4c: mov r12, qword ptr [rbp - 0x10]
    r12 = v4753;

    // 0x180decb50: mov rax, r12
    rax = v5064;

    // 0x180decb53: mov r10, qword ptr [rbp - 0x80]
    r10 = v4265;

    // 0x180decb57: or rax, r10
    rax = v5068;

    // 0x180decb5a: or rax, r15
    rax = v5070;

    // 0x180decb64: mov rsi, rax
    rsi = v5077;

    // 0x180decb67: mov r14, qword ptr [rbp - 0x78]
    r14 = v4404;

    // 0x180decb6b: or rsi, r14
    rsi = v5095;

    // 0x180decb6e: mov cl, byte ptr [rbp - 1]
    rcx = t114;

    // 0x180decb71: mov r8b, byte ptr [rbp - 0x38]
    r8 = t115;

    // 0x180decb75: or cl, r8b
    rcx = t114;

    // 0x180decb7f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3199;

    // 0x180decb83: mov r11, qword ptr [rbp - 0x20]
    r11 = v3265;

    // 0x180decb96: or rcx, rsi
    rcx = v5099;

    // 0x180decb99: mov rsi, rdi
    rsi = v5056;

    // 0x180decb9c: imul rsi, rcx
    rsi = v5155;

    // 0x180decba0: add rsi, r9
    rsi = v5157;

    // 0x180decba7: mov r8, qword ptr [rbp - 0x40]
    r8 = v2936;

    // 0x180decbab: sub rdx, r8
    rdx = t116;

    // 0x180decbae: mov r9, qword ptr [rbp - 0x90]
    r9 = v3943;

    // 0x180decbb5: or r9, qword ptr [rbp - 0xa0]
    r9 = v3820;

    // 0x180decbbc: imul rdx, r9
    rdx = v5182;

    // 0x180decbc0: mov rsi, r14
    rsi = v5097;

    // 0x180decbc3: or rsi, r10
    rsi = v5068;

    // 0x180decbc6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3027;

    // 0x180decbca: sub rdi, r8
    rdi = t117;

    // 0x180decbcd: sub rdi, rdx
    rdi = t118;

    // 0x180decbd0: imul rdi, rsi
    rdi = v5222;

    // 0x180decbd4: add rdi, rdx
    rdi = t119;

    // 0x180decbd7: add r8, rdi
    r8 = t120;

    // 0x180decbda: mov rdx, r12
    rdx = v5064;

    // 0x180decbdd: or rdx, r15
    rdx = v4916;

    // 0x180decbe4: neg rdi
    rdi = t121;

    // 0x180decbeb: add rdi, r8
    rdi = v5242;

    // 0x180decc10: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2999;

    // 0x180decc14: xor rsi, rdi
    rsi = t122;

    // 0x180decc17: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2986;

    // 0x180decc1b: sub rdx, rsi
    rdx = t123;

    // 0x180decc1e: imul rdx, rcx
    rdx = v5331;

    // 0x180decc22: add rdx, rsi
    rdx = t124;

    // 0x180decc2c: mov rax, qword ptr [rbp - 0x50]
    rax = v3055;

    // 0x180decc30: sub rdi, rax
    rdi = t125;

    // 0x180decc33: or r9, r14
    r9 = v5362;

    // 0x180decc36: imul r9, rdi
    r9 = v5371;

    // 0x180decc3a: add r9, rax
    r9 = t126;

    // 0x180decc41: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3042;

    // 0x180decc48: mov rax, rdi
    rax = v5409;

    // 0x180decc4b: shr rax, 0x1a
    rax = t127;

    // 0x180decc4f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3040;

    // 0x180decc6f: lea r9d, [r11 + rax]
    r9 = t128;

    // 0x180decc76: mov ecx, r9d
    rcx = t128;

    // 0x180decc79: sub r9d, eax
    r9 = t128;

    // 0x180decc82: and ecx, r13d
    rcx = t129;

    // 0x180decc88: and r9d, r13d
    r9 = t130;

    // 0x180decc8b: and edi, 0x3ffffff
    rdi = t131;

    // 0x180decc91: imul rsi, r9, 0x455465
    rsi = t132;

    // 0x180decc98: mov rdx, rsi
    rdx = v5512;

    // 0x180decc9b: shl rdx, 0x1a
    rdx = t133;

    // 0x180decc9f: imul rax, rdi, 0x455465
    rax = t134;

    // 0x180deccaa: add rdx, rax
    rdx = t135;

    // 0x180deccad: imul r14, rdi, 0x341f75b
    r14 = t136;

    // 0x180deccb4: mov rbx, r14
    rbx = v5548;

    // 0x180deccb7: shl rbx, 0x1a
    rbx = t137;

    // 0x180deccbb: add rbx, rdx
    rbx = t138;

    // 0x180deccc8: and rdx, rax
    rdx = t139;

    // 0x180decccf: mov r10, rbx
    r10 = v5561;

    // 0x180deccd2: and r10, rax
    r10 = t140;

    // 0x180deccda: mov edx, ebx
    rdx = t141;

    // 0x180deccdc: and edx, eax
    rdx = t142;

    // 0x180deccde: add edx, edx
    rdx = t143;

    // 0x180decce0: lea ecx, [rbx + rax]
    rcx = t144;

    // 0x180decce3: and ecx, r13d
    rcx = t145;

    // 0x180decce6: neg edx
    rdx = t146;

    // 0x180decce8: add edx, ebx
    rdx = t147;

    // 0x180deccea: add edx, 0x3e690e
    rdx = t148;

    // 0x180deccf0: and edx, r13d
    rdx = t149;

    // 0x180deccf3: mov r8, r10
    r8 = v5591;

    // 0x180deccf6: shr r8, 0x1a
    r8 = t150;

    // 0x180deccfa: shr rbx, 0x19
    rbx = t151;

    // 0x180deccfe: and ebx, 0x3ad0aac
    rbx = t152;

    // 0x180decd09: setb r15b
    r15 = t153;

    // 0x180decd15: seta al
    rax = t154;

    // 0x180decd1b: add r8d, r15d
    r8 = t155;

    // 0x180decd23: add ecx, r8d
    rcx = t156;

    // 0x180decd26: mov r15d, ecx
    r15 = t156;

    // 0x180decd29: and r15d, r13d
    r15 = t157;

    // 0x180decd30: sub ecx, ebx
    rcx = t158;

    // 0x180decd32: sub ecx, eax
    rcx = t159;

    // 0x180decd34: and r13d, ecx
    r13 = t160;

    // 0x180decd37: shl rcx, 0x1a
    rcx = t161;

    // 0x180decd3b: or rdx, rcx
    rdx = t162;

    // 0x180decd3e: imul ecx, edi, 0x6bd
    rcx = t163;

    // 0x180decd44: imul edi, r9d, 0x341f75b
    rdi = t164;

    // 0x180decd4b: add ecx, edi
    rcx = t165;

    // 0x180decd4d: shr rsi, 0x1a
    rsi = t166;

    // 0x180decd51: add esi, ecx
    rsi = t167;

    // 0x180decd53: shr r14, 0x1a
    r14 = t168;

    // 0x180decd57: add r14d, esi
    r14 = t169;

    // 0x180decd5c: mov r15, qword ptr [rbp - 0x20]
    r15 = v5571;

    // 0x180decd64: seta cl
    rcx = t170;

    // 0x180decd67: mov rax, qword ptr [rbp - 0x58]
    rax = v3040;

    // 0x180decd6b: mov rsi, rax
    rsi = v5885;

    // 0x180decd7f: mov rax, qword ptr [rbp - 0x98]
    rax = v3042;

    // 0x180decd86: shr rax, 0x34
    rax = t171;

    // 0x180decd90: mov esi, eax
    rsi = t172;

    // 0x180decd94: mov r12d, dword ptr [rbp - 0x50]
    r12 = t129;

    // 0x180decda2: adc ax, 0
    rax = t173;

    // 0x180decda6: add eax, edi
    rax = t174;

    // 0x180decda8: sub eax, esi
    rax = t174;

    // 0x180decdaa: imul esi, eax, 0x455465
    rsi = t175;

    // 0x180decdb0: add esi, r14d
    rsi = t176;

    // 0x180decdb6: adc ecx, esi
    rcx = t177;

    // 0x180decdc1: sete dil
    rdi = t178;

    // 0x180decdc5: and edi, dword ptr [rbp - 0x30]
    rdi = t179;

    // 0x180decdca: mov r8d, dword ptr [rbp - 0x28]
    r8 = t157;

    // 0x180decdd6: setb sil
    rsi = t180;

    // 0x180decdda: or esi, edi
    rsi = t181;

    // 0x180decddc: shr r10, 0x33
    r10 = t182;

    // 0x180decde0: lea edi, [r10 + rcx*2]
    rdi = t183;

    // 0x180decde4: and edi, 0x8dd
    rdi = t184;

    // 0x180decdef: seta al
    rax = t185;

    // 0x180decdf2: mov r9d, dword ptr [rbp - 0x40]
    r9 = t186;

    // 0x180decdf6: or ebx, r9d
    rbx = t187;

    // 0x180decdf9: neg ebx
    rbx = t188;

    // 0x180dece04: sete r8b
    r8 = t189;

    // 0x180dece08: and r8d, r9d
    r8 = t190;

    // 0x180dece0b: or r8d, eax
    r8 = t191;

    // 0x180dece0e: add r8d, edi
    r8 = t192;

    // 0x180dece11: add esi, ecx
    rsi = t193;

    // 0x180dece13: sub esi, r8d
    rsi = t194;

    // 0x180dece20: and rdx, rax
    rdx = t195;

    // 0x180dece23: add esi, 0x46e
    rsi = t196;

    // 0x180dece29: shl rsi, 0x34
    rsi = t197;

    // 0x180dece2d: or rdx, rsi
    rdx = t198;

    // 0x180dece30: mov cl, byte ptr [rbp - 2]
    rcx = t199;

    // 0x180dece33: mov bl, byte ptr [rbp - 1]
    rbx = t200;

    // 0x180dece36: or bl, cl
    rbx = t200;

    // 0x180dece38: mov rax, qword ptr [rbp - 0xd8]
    rax = v4380;

    // 0x180dece46: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x180dece4d: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5026;

    // 0x180dece58: mov rax, qword ptr [rbp - 0x68]
    rax = v5161;

    // 0x180dece61: mov rax, qword ptr [rbp - 0x60]
    rax = v5282;

    // 0x180dece6a: mov rax, qword ptr [rbp - 0x70]
    rax = v5343;

    // 0x180dece76: mov rax, qword ptr [rbp - 0x48]
    rax = v5390;

    // 0x180dece82: setne al
    rax = t201;

    // 0x180dece85: or al, cl
    rax = t201;

    // 0x180dece87: and al, bl
    rax = t202;

    // 0x180dece8c: mov r11, qword ptr [rbp - 0x10]
    r11 = v5252;

    // 0x180dece90: or rax, r11
    rax = v6347;

    // 0x180dece93: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3040;

    // 0x180dece97: sub rcx, rdx
    rcx = t203;

    // 0x180dece9e: add rcx, rdx
    rcx = v6235;

    // 0x180deced9: add rax, qword ptr [rbp - 0x18]
    rax = t204;

    // 0x180decee5: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2831;

    // 0x180deceec: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2805;

    // 0x180decf03: add rcx, rax
    rcx = v6447;

    // 0x180decf18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3820;

    // 0x180decf1f: imul rax, rcx
    rax = v6474;

    // 0x180decf34: imul rdi, rcx
    rdi = v6484;

    // 0x180decf4d: sub rdi, rcx
    rdi = v6492;

    // 0x180decf5d: imul rdx, qword ptr [rbp - 0x80]
    rdx = v6520;

    // 0x180decf77: sub rdi, rsi
    rdi = v6532;

    // 0x180decf7a: mov r9, rdi
    r9 = v6554;

    // 0x180decf91: add rax, rcx
    rax = v6578;

    // 0x180decf97: add rax, rsi
    rax = v6594;

    // 0x180decf9a: add rax, rdi
    rax = v6602;

    // 0x180decfaa: add rcx, r10
    rcx = t205;

    // 0x180decfb4: pop rbp
    rbp = v2057;

    // 0x1803b2529: mov rsp, r12
    rsp = v6262;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6277;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6290;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6303;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6316;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v6370;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b2539: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t206;
    *(uint8_t*)0x7fff001fee4e = t207;
    *(uint8_t*)0x7fff001fee4d = t208;
    *(uint8_t*)0x7fff001fee4c = t209;
    *(uint8_t*)0x7fff001fee4b = t210;
    *(uint8_t*)0x7fff001fee4a = t211;
    *(uint8_t*)0x7fff001fee49 = t212;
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
    *(uint8_t*)0x7fff001fee7f = t213;
    *(uint8_t*)0x7fff001fee7e = t214;
    *(uint8_t*)0x7fff001fee7d = t215;
    *(uint8_t*)0x7fff001fee7c = t216;
    *(uint8_t*)0x7fff001fee7b = t217;
    *(uint8_t*)0x7fff001fee7a = t218;
    *(uint8_t*)0x7fff001fee79 = t219;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t220;
    *(uint8_t*)0x7fff001fee26 = t221;
    *(uint8_t*)0x7fff001fee25 = t222;
    *(uint8_t*)0x7fff001fee24 = t223;
    *(uint8_t*)0x7fff001fee23 = t224;
    *(uint8_t*)0x7fff001fee22 = t225;
    *(uint8_t*)0x7fff001fee21 = t226;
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
    *(uint8_t*)0x7fff001feebf = t227;
    *(uint8_t*)0x7fff001feebe = t228;
    *(uint8_t*)0x7fff001feebd = t229;
    *(uint8_t*)0x7fff001feebc = t230;
    *(uint8_t*)0x7fff001feebb = t231;
    *(uint8_t*)0x7fff001feeba = t232;
    *(uint8_t*)0x7fff001feeb9 = t233;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t234;
    *(uint8_t*)0x7fff001feec6 = t235;
    *(uint8_t*)0x7fff001feec5 = t236;
    *(uint8_t*)0x7fff001feec4 = t237;
    *(uint8_t*)0x7fff001feec3 = t238;
    *(uint8_t*)0x7fff001feec2 = t239;
    *(uint8_t*)0x7fff001feec1 = t240;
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
    *(uint8_t*)0x7fff001feee7 = t241;
    *(uint8_t*)0x7fff001feee6 = t242;
    *(uint8_t*)0x7fff001feee5 = t243;
    *(uint8_t*)0x7fff001feee4 = t244;
    *(uint8_t*)0x7fff001feee3 = t245;
    *(uint8_t*)0x7fff001feee2 = t246;
    *(uint8_t*)0x7fff001feee1 = t247;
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
    *(uint8_t*)0x7fff001feeff = t248;
    *(uint8_t*)0x7fff001feefe = t249;
    *(uint8_t*)0x7fff001feefd = t250;
    *(uint8_t*)0x7fff001feefc = t251;
    *(uint8_t*)0x7fff001feefb = t252;
    *(uint8_t*)0x7fff001feefa = t253;
    *(uint8_t*)0x7fff001feef9 = t254;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t255;
    *(uint8_t*)0x7fff001fef0e = t256;
    *(uint8_t*)0x7fff001fef0d = t257;
    *(uint8_t*)0x7fff001fef0c = t258;
    *(uint8_t*)0x7fff001fef0b = t259;
    *(uint8_t*)0x7fff001fef0a = t260;
    *(uint8_t*)0x7fff001fef09 = t261;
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
    *(uint8_t*)0x7fff001fef37 = t262;
    *(uint8_t*)0x7fff001fef36 = t263;
    *(uint8_t*)0x7fff001fef35 = t264;
    *(uint8_t*)0x7fff001fef34 = t265;
    *(uint8_t*)0x7fff001fef33 = t266;
    *(uint8_t*)0x7fff001fef32 = t267;
    *(uint8_t*)0x7fff001fef31 = t268;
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
    *(uint8_t*)0x7fff001fef67 = t269;
    *(uint8_t*)0x7fff001fef66 = t270;
    *(uint8_t*)0x7fff001fef65 = t271;
    *(uint8_t*)0x7fff001fef64 = t272;
    *(uint8_t*)0x7fff001fef63 = t273;
    *(uint8_t*)0x7fff001fef62 = t274;
    *(uint8_t*)0x7fff001fef61 = t275;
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
    *(uint8_t*)0x7fff001fef7f = t276;
    *(uint8_t*)0x7fff001fef7e = t277;
    *(uint8_t*)0x7fff001fef7d = t278;
    *(uint8_t*)0x7fff001fef7c = t279;
    *(uint8_t*)0x7fff001fef7b = t280;
    *(uint8_t*)0x7fff001fef7a = t281;
    *(uint8_t*)0x7fff001fef79 = t282;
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
    *(uint8_t*)0x7fff001fefbf = t283;
    *(uint8_t*)0x7fff001fefbe = t284;
    *(uint8_t*)0x7fff001fefbd = t285;
    *(uint8_t*)0x7fff001fefbc = t286;
    *(uint8_t*)0x7fff001fefbb = t287;
    *(uint8_t*)0x7fff001fefba = t288;
    *(uint8_t*)0x7fff001fefb9 = t289;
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

    // 0x1803c3d3c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18155a16a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18155a178: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18155a18d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180dec3cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t283;
    *(uint8_t*)0x7fff001fee36 = t284;
    *(uint8_t*)0x7fff001fee35 = t285;
    *(uint8_t*)0x7fff001fee34 = t286;
    *(uint8_t*)0x7fff001fee33 = t287;
    *(uint8_t*)0x7fff001fee32 = t288;
    *(uint8_t*)0x7fff001fee31 = t289;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180dec3dc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xa6;
    *(uint8_t*)0x7fff001fed8e = 0x50;
    *(uint8_t*)0x7fff001fed8d = 0xae;
    *(uint8_t*)0x7fff001fed8c = 0xc3;
    *(uint8_t*)0x7fff001fed8b = 0xbf;
    *(uint8_t*)0x7fff001fed8a = 0x64;
    *(uint8_t*)0x7fff001fed89 = 0x26;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x180dec3e8: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t290;
    *(uint8_t*)0x7fff001fedce = t291;
    *(uint8_t*)0x7fff001fedcd = t292;
    *(uint8_t*)0x7fff001fedcc = t293;
    *(uint8_t*)0x7fff001fedcb = t294;
    *(uint8_t*)0x7fff001fedca = t295;
    *(uint8_t*)0x7fff001fedc9 = t296;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x180dec3f1: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x180dec43c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x81858ad0f0e221b;

    // 0x180dec43f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180dec44d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x81858ad0f0e221c;

    // 0x180dec462: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x322b0e738978c402;

    // 0x180dec46e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t297;
    *(uint8_t*)0x7fff001fedf6 = t298;
    *(uint8_t*)0x7fff001fedf5 = t299;
    *(uint8_t*)0x7fff001fedf4 = t300;
    *(uint8_t*)0x7fff001fedf3 = t301;
    *(uint8_t*)0x7fff001fedf2 = t302;
    *(uint8_t*)0x7fff001fedf1 = t303;
    *(uint64_t*)0x7fff001fedf0 = v2936;

    // 0x180dec47c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x322b0e738978c401;

    // 0x180dec499: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t304;
    *(uint8_t*)0x7fff001fedc6 = t305;
    *(uint8_t*)0x7fff001fedc5 = t306;
    *(uint8_t*)0x7fff001fedc4 = t307;
    *(uint8_t*)0x7fff001fedc3 = t308;
    *(uint8_t*)0x7fff001fedc2 = t309;
    *(uint8_t*)0x7fff001fedc1 = t310;
    *(uint64_t*)0x7fff001fedc0 = v2986;

    // 0x180dec4a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t311;
    *(uint8_t*)0x7fff001fedee = t312;
    *(uint8_t*)0x7fff001feded = t313;
    *(uint8_t*)0x7fff001fedec = t314;
    *(uint8_t*)0x7fff001fedeb = t315;
    *(uint8_t*)0x7fff001fedea = t316;
    *(uint8_t*)0x7fff001fede9 = t317;
    *(uint64_t*)0x7fff001fede8 = v2999;

    // 0x180dec4b9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t318;
    *(uint8_t*)0x7fff001fee1e = t319;
    *(uint8_t*)0x7fff001fee1d = t320;
    *(uint8_t*)0x7fff001fee1c = t321;
    *(uint8_t*)0x7fff001fee1b = t322;
    *(uint8_t*)0x7fff001fee1a = t323;
    *(uint8_t*)0x7fff001fee19 = t324;
    *(uint64_t*)0x7fff001fee18 = v3014;

    // 0x180dec4c5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3027;

    // 0x180dec4d9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t325;
    *(uint8_t*)0x7fff001fed9e = t326;
    *(uint8_t*)0x7fff001fed9d = t327;
    *(uint8_t*)0x7fff001fed9c = t328;
    *(uint8_t*)0x7fff001fed9b = t329;
    *(uint8_t*)0x7fff001fed9a = t330;
    *(uint8_t*)0x7fff001fed99 = t331;
    *(uint64_t*)0x7fff001fed98 = v3042;

    // 0x180dec4e8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x8;
    *(uint8_t*)0x7fff001fede6 = 0x3;
    *(uint8_t*)0x7fff001fede5 = 0xc9;
    *(uint8_t*)0x7fff001fede4 = 0xbc;
    *(uint64_t*)0x7fff001fede0 = v3055;

    // 0x180dec50d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3070;

    // 0x180dec51b: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180dec533: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180dec54e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3199;

    // 0x180dec57e: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3265;

    // 0x180dec67d: cmp r11, rcx
    *(bytes<0>*)<sym> = t332;

    // 0x180dec683: and eax, ebx
    *(bytes<0>*)<sym> = t333;

    // 0x180dec6f4: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x35;
    *(uint8_t*)0x7fff001fed6e = 0x1b;
    *(uint8_t*)0x7fff001fed6d = 0xd9;
    *(uint8_t*)0x7fff001fed6c = 0x93;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x25;
    *(uint8_t*)0x7fff001fed69 = 0xd4;
    *(uint64_t*)0x7fff001fed68 = v3707;

    // 0x180dec737: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0xb1;
    *(uint8_t*)0x7fff001fed76 = 0xbd;
    *(uint8_t*)0x7fff001fed75 = 0x7a;
    *(uint8_t*)0x7fff001fed74 = 0x2b;
    *(uint8_t*)0x7fff001fed73 = 0xb;
    *(uint8_t*)0x7fff001fed72 = 0xa4;
    *(uint8_t*)0x7fff001fed71 = 0x7d;
    *(uint64_t*)0x7fff001fed70 = v3787;

    // 0x180dec744: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x74;

    // 0x180dec74c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3820;

    // 0x180dec7c0: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3943;

    // 0x180dec8cc: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4265;

    // 0x180dec8d7: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xf2;
    *(uint8_t*)0x7fff001fed56 = 0x73;
    *(uint8_t*)0x7fff001fed55 = 0xfd;
    *(uint8_t*)0x7fff001fed54 = 0xd5;
    *(uint8_t*)0x7fff001fed53 = 0xea;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xf7;
    *(uint64_t*)0x7fff001fed50 = v4282;

    // 0x180dec8ee: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3040;

    // 0x180dec923: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfb;
    *(uint8_t*)0x7fff001fed5e = 0x56;
    *(uint8_t*)0x7fff001fed5d = 0x19;
    *(uint8_t*)0x7fff001fed5c = 0x1d;
    *(uint8_t*)0x7fff001fed5b = 0x7;
    *(uint8_t*)0x7fff001fed5a = 0x8a;
    *(uint8_t*)0x7fff001fed59 = 0x81;
    *(uint64_t*)0x7fff001fed58 = v4380;

    // 0x180dec93b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4404;

    // 0x180dec98f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc38ca617762ad97c;

    // 0x180dec995: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0x83;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0xe2;
    *(uint8_t*)0x7fff001fedab = 0xad;
    *(uint8_t*)0x7fff001fedaa = 0x68;
    *(uint8_t*)0x7fff001feda9 = 0x1a;
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x180deca65: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v4753;

    // 0x180deca7e: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180decab9: cmp r13, rcx
    *(bytes<0>*)<sym> = t334;

    // 0x180decaf5: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t335;
    *(uint8_t*)0x7fff001fee1e = t336;
    *(uint8_t*)0x7fff001fee1d = t337;
    *(uint8_t*)0x7fff001fee1c = t338;
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint64_t*)0x7fff001fee18 = v4934;

    // 0x180decb33: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t342;
    *(uint8_t*)0x7fff001fed7e = t343;
    *(uint8_t*)0x7fff001fed7d = t344;
    *(uint8_t*)0x7fff001fed7c = t345;
    *(uint8_t*)0x7fff001fed7b = t346;
    *(uint8_t*)0x7fff001fed7a = t347;
    *(uint8_t*)0x7fff001fed79 = t348;
    *(uint64_t*)0x7fff001fed78 = v5026;

    // 0x180decb5d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4916;

    // 0x180decba3: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t349;
    *(uint8_t*)0x7fff001fedce = t350;
    *(uint8_t*)0x7fff001fedcd = t351;
    *(uint8_t*)0x7fff001fedcc = t352;
    *(uint8_t*)0x7fff001fedcb = t353;
    *(uint8_t*)0x7fff001fedca = t354;
    *(uint8_t*)0x7fff001fedc9 = t355;
    *(uint64_t*)0x7fff001fedc8 = v5161;

    // 0x180decbe0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5252;

    // 0x180decbee: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t356;
    *(uint8_t*)0x7fff001fedd6 = t357;
    *(uint8_t*)0x7fff001fedd5 = t358;
    *(uint8_t*)0x7fff001fedd4 = t359;
    *(uint8_t*)0x7fff001fedd3 = t360;
    *(uint8_t*)0x7fff001fedd2 = t361;
    *(uint8_t*)0x7fff001fedd1 = t362;
    *(uint64_t*)0x7fff001fedd0 = v5282;

    // 0x180decc25: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t363;
    *(uint8_t*)0x7fff001fedc6 = t364;
    *(uint8_t*)0x7fff001fedc5 = t365;
    *(uint8_t*)0x7fff001fedc4 = t366;
    *(uint8_t*)0x7fff001fedc3 = t367;
    *(uint8_t*)0x7fff001fedc2 = t368;
    *(uint8_t*)0x7fff001fedc1 = t369;
    *(uint64_t*)0x7fff001fedc0 = v5343;

    // 0x180decc3d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t370;
    *(uint8_t*)0x7fff001fedee = t371;
    *(uint8_t*)0x7fff001feded = t372;
    *(uint8_t*)0x7fff001fedec = t373;
    *(uint8_t*)0x7fff001fedeb = t374;
    *(uint8_t*)0x7fff001fedea = t375;
    *(uint8_t*)0x7fff001fede9 = t376;
    *(uint64_t*)0x7fff001fede8 = v5390;

    // 0x180decc6f: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t377;

    // 0x180decc82: and ecx, r13d
    *(bytes<0>*)<sym> = t378;

    // 0x180decc85: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t379;
    *(uint8_t*)0x7fff001fede2 = t380;
    *(uint8_t*)0x7fff001fede1 = t381;
    *(uint32_t*)0x7fff001fede0 = v5481;

    // 0x180decc88: and r9d, r13d
    *(bytes<0>*)<sym> = t378;

    // 0x180decc8b: and edi, 0x3ffffff
    *(bytes<0>*)<sym> = t382;

    // 0x180decca6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t383;
    *(uint8_t*)0x7fff001fedfe = t384;
    *(uint8_t*)0x7fff001fedfd = t385;
    *(uint8_t*)0x7fff001fedfc = t386;
    *(uint8_t*)0x7fff001fedfb = t387;
    *(uint8_t*)0x7fff001fedfa = t388;
    *(uint8_t*)0x7fff001fedf9 = t389;
    *(uint64_t*)0x7fff001fedf8 = v5525;

    // 0x180decccb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t390;
    *(uint8_t*)0x7fff001fee16 = t391;
    *(uint8_t*)0x7fff001fee15 = t392;
    *(uint8_t*)0x7fff001fee14 = t393;
    *(uint8_t*)0x7fff001fee13 = t394;
    *(uint8_t*)0x7fff001fee12 = t395;
    *(uint8_t*)0x7fff001fee11 = t396;
    *(uint64_t*)0x7fff001fee10 = v5571;

    // 0x180deccda: mov edx, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x180deccdc: and edx, eax
    *(bytes<0>*)<sym> = t398;

    // 0x180deccde: add edx, edx
    *(bytes<0>*)<sym> = t399;

    // 0x180decce0: lea ecx, [rbx + rax]
    *(bytes<0>*)<sym> = t400;

    // 0x180decce3: and ecx, r13d
    *(bytes<0>*)<sym> = t401;

    // 0x180decce6: neg edx
    *(bytes<0>*)<sym> = t402;

    // 0x180decce8: add edx, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x180deccea: add edx, 0x3e690e
    *(bytes<0>*)<sym> = t404;

    // 0x180deccf0: and edx, r13d
    *(bytes<0>*)<sym> = t405;

    // 0x180deccfe: and ebx, 0x3ad0aac
    *(bytes<0>*)<sym> = t406;

    // 0x180decd07: cmp ecx, eax
    *(bytes<0>*)<sym> = t407;

    // 0x180decd0d: mov dword ptr [rbp - 0x30], r15d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t408;

    // 0x180decd13: cmp edx, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x180decd18: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t410;

    // 0x180decd1b: add r8d, r15d
    *(bytes<0>*)<sym> = t411;

    // 0x180decd23: add ecx, r8d
    *(bytes<0>*)<sym> = t412;

    // 0x180decd29: and r15d, r13d
    *(bytes<0>*)<sym> = t413;

    // 0x180decd2c: mov dword ptr [rbp - 0x28], r15d
    *(uint8_t*)0x7fff001fee0b = t414;
    *(uint8_t*)0x7fff001fee0a = t415;
    *(uint8_t*)0x7fff001fee09 = t416;
    *(uint32_t*)0x7fff001fee08 = v5760;

    // 0x180decd30: sub ecx, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x180decd32: sub ecx, eax
    *(bytes<0>*)<sym> = t418;

    // 0x180decd34: and r13d, ecx
    *(bytes<0>*)<sym> = t419;

    // 0x180decd3e: imul ecx, edi, 0x6bd
    *(bytes<0>*)<sym> = t420;

    // 0x180decd44: imul edi, r9d, 0x341f75b
    *(bytes<0>*)<sym> = t421;

    // 0x180decd4b: add ecx, edi
    *(bytes<0>*)<sym> = t422;

    // 0x180decd51: add esi, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x180decd57: add r14d, esi
    *(bytes<0>*)<sym> = t424;

    // 0x180decd60: cmp qword ptr [rbp - 0x38], r15
    *(bytes<0>*)<sym> = t425;

    // 0x180decd8a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180decd90: mov esi, eax
    *(bytes<0>*)<sym> = t426;

    // 0x180decd98: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180decd9f: cmp r12d, r11d
    *(bytes<0>*)<sym> = v5481;

    // 0x180decda6: add eax, edi
    *(bytes<0>*)<sym> = t427;

    // 0x180decdaa: imul esi, eax, 0x455465
    *(bytes<0>*)<sym> = t428;

    // 0x180decdb0: add esi, r14d
    *(bytes<0>*)<sym> = t429;

    // 0x180decdb3: cmp r10, r15
    *(bytes<0>*)<sym> = t430;

    // 0x180decdb6: adc ecx, esi
    *(bytes<0>*)<sym> = t431;

    // 0x180decdba: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t432;

    // 0x180decdc5: and edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t433;

    // 0x180decdd3: cmp r8d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x180decdda: or esi, edi
    *(bytes<0>*)<sym> = t435;

    // 0x180decde0: lea edi, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t436;

    // 0x180decde4: and edi, 0x8dd
    *(bytes<0>*)<sym> = t437;

    // 0x180decdec: cmp r13d, r8d
    *(bytes<0>*)<sym> = t438;

    // 0x180decdf2: mov r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t410;

    // 0x180decdf6: or ebx, r9d
    *(bytes<0>*)<sym> = t439;

    // 0x180decdf9: neg ebx
    *(bytes<0>*)<sym> = t440;

    // 0x180decdfe: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t441;

    // 0x180dece08: and r8d, r9d
    *(bytes<0>*)<sym> = t442;

    // 0x180dece0b: or r8d, eax
    *(bytes<0>*)<sym> = t443;

    // 0x180dece0e: add r8d, edi
    *(bytes<0>*)<sym> = t444;

    // 0x180dece11: add esi, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x180dece13: sub esi, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x180dece23: add esi, 0x46e
    *(bytes<0>*)<sym> = t447;

    // 0x180dece54: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t448;
    *(uint8_t*)0x7fff001fee46 = t449;
    *(uint8_t*)0x7fff001fee45 = t450;
    *(uint8_t*)0x7fff001fee44 = t451;
    *(uint8_t*)0x7fff001fee43 = t452;
    *(uint8_t*)0x7fff001fee42 = t453;
    *(uint8_t*)0x7fff001fee41 = t454;
    *(uint64_t*)0x7fff001fee40 = v6264;

    // 0x180dece5c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t455;
    *(uint8_t*)0x7fff001fee4e = t456;
    *(uint8_t*)0x7fff001fee4d = t457;
    *(uint8_t*)0x7fff001fee4c = t458;
    *(uint8_t*)0x7fff001fee4b = t459;
    *(uint8_t*)0x7fff001fee4a = t460;
    *(uint8_t*)0x7fff001fee49 = t461;
    *(uint64_t*)0x7fff001fee48 = v6277;

    // 0x180dece65: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t462;
    *(uint8_t*)0x7fff001feebe = t463;
    *(uint8_t*)0x7fff001feebd = t464;
    *(uint8_t*)0x7fff001feebc = t465;
    *(uint8_t*)0x7fff001feebb = t466;
    *(uint8_t*)0x7fff001feeba = t467;
    *(uint8_t*)0x7fff001feeb9 = t468;
    *(uint64_t*)0x7fff001feeb8 = v6290;

    // 0x180dece6e: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t469;
    *(uint8_t*)0x7fff001feec6 = t470;
    *(uint8_t*)0x7fff001feec5 = t471;
    *(uint8_t*)0x7fff001feec4 = t472;
    *(uint8_t*)0x7fff001feec3 = t473;
    *(uint8_t*)0x7fff001feec2 = t474;
    *(uint8_t*)0x7fff001feec1 = t475;
    *(uint64_t*)0x7fff001feec0 = v6303;

    // 0x180dece7a: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t476;
    *(uint8_t*)0x7fff001feee6 = t477;
    *(uint8_t*)0x7fff001feee5 = t478;
    *(uint8_t*)0x7fff001feee4 = t479;
    *(uint8_t*)0x7fff001feee3 = t480;
    *(uint8_t*)0x7fff001feee2 = t481;
    *(uint8_t*)0x7fff001feee1 = t482;
    *(uint64_t*)0x7fff001feee0 = v6316;

    // 0x180decea1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v6370;

    // 0x180decec7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x36;
    *(uint8_t*)0x7fff001fefde = 0xab;
    *(uint8_t*)0x7fff001fefdd = 0x6c;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0xe2;
    *(uint8_t*)0x7fff001fefda = 0x83;
    *(uint8_t*)0x7fff001fefd9 = 0x61;
    *(uint64_t*)0x7fff001fefd8 = v6400;

    // 0x180decf06: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3a;
    *(uint8_t*)0x7fff001fefe1 = 0x56;
    *(uint64_t*)0x7fff001fefe0 = v6455;

    // 0x1803b252c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x25;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2531;

    // 0x1803b2539: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x25;
    *(uint64_t*)0x7fff001feff8 = 0x1803b253b;

    // 0x46ef5a15583e690e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t490;
    *(uint8_t*)0x46ef5a15583e690e = t490;

    // 0x46ef5a15583e6910: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t491;
    *(uint8_t*)0x46ef5a15583e690e = t491;

    // 0x46ef5a15583e6912: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t492;
    *(uint8_t*)0x46ef5a15583e690e = t492;

    // 0x46ef5a15583e6914: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t493;
    *(uint8_t*)0x46ef5a15583e690e = t493;

    // 0x46ef5a15583e6916: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t494;
    *(uint8_t*)0x46ef5a15583e690e = t494;

    // 0x46ef5a15583e6918: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t495;
    *(uint8_t*)0x46ef5a15583e690e = t495;

    // 0x46ef5a15583e691a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t496;
    *(uint8_t*)0x46ef5a15583e690e = t496;

    // 0x46ef5a15583e691c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t497;
    *(uint8_t*)0x46ef5a15583e690e = t497;

    // 0x46ef5a15583e691e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t498;
    *(uint8_t*)0x46ef5a15583e690e = t498;

    // 0x46ef5a15583e6920: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t499;
    *(uint8_t*)0x46ef5a15583e690e = t499;

    // 0x46ef5a15583e6922: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t500;
    *(uint8_t*)0x46ef5a15583e690e = t500;

    // 0x46ef5a15583e6924: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t501;
    *(uint8_t*)0x46ef5a15583e690e = t501;

    // 0x46ef5a15583e6926: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t502;
    *(uint8_t*)0x46ef5a15583e690e = t502;

    // 0x46ef5a15583e6928: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t503;
    *(uint8_t*)0x46ef5a15583e690e = t503;

    // 0x46ef5a15583e692a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t504;
    *(uint8_t*)0x46ef5a15583e690e = t504;

    // 0x46ef5a15583e692c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t505;
    *(uint8_t*)0x46ef5a15583e690e = t505;

    // 0x46ef5a15583e692e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t506;
    *(uint8_t*)0x46ef5a15583e690e = t506;

    // 0x46ef5a15583e6930: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t507;
    *(uint8_t*)0x46ef5a15583e690e = t507;

    // 0x46ef5a15583e6932: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t508;
    *(uint8_t*)0x46ef5a15583e690e = t508;

    // 0x46ef5a15583e6934: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t509;
    *(uint8_t*)0x46ef5a15583e690e = t509;

    // 0x46ef5a15583e6936: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t510;
    *(uint8_t*)0x46ef5a15583e690e = t510;

    // 0x46ef5a15583e6938: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t511;
    *(uint8_t*)0x46ef5a15583e690e = t511;

    // 0x46ef5a15583e693a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t512;
    *(uint8_t*)0x46ef5a15583e690e = t512;

    // 0x46ef5a15583e693c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t513;
    *(uint8_t*)0x46ef5a15583e690e = t513;

    // 0x46ef5a15583e693e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t514;
    *(uint8_t*)0x46ef5a15583e690e = t514;

    // 0x46ef5a15583e6940: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t515;
    *(uint8_t*)0x46ef5a15583e690e = t515;

    // 0x46ef5a15583e6942: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t516;
    *(uint8_t*)0x46ef5a15583e690e = t516;

    // 0x46ef5a15583e6944: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t517;
    *(uint8_t*)0x46ef5a15583e690e = t517;

    // 0x46ef5a15583e6946: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t518;
    *(uint8_t*)0x46ef5a15583e690e = t518;

    // 0x46ef5a15583e6948: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t519;
    *(uint8_t*)0x46ef5a15583e690e = t519;

    // 0x46ef5a15583e694a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t520;
    *(uint8_t*)0x46ef5a15583e690e = t520;

    // 0x46ef5a15583e694c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t521;
    *(uint8_t*)0x46ef5a15583e690e = t521;

    // 0x46ef5a15583e694e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t522;
    *(uint8_t*)0x46ef5a15583e690e = t522;

    // 0x46ef5a15583e6950: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t523;
    *(uint8_t*)0x46ef5a15583e690e = t523;

    // 0x46ef5a15583e6952: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t524;
    *(uint8_t*)0x46ef5a15583e690e = t524;

    // 0x46ef5a15583e6954: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t525;
    *(uint8_t*)0x46ef5a15583e690e = t525;

    // 0x46ef5a15583e6956: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t526;
    *(uint8_t*)0x46ef5a15583e690e = t526;

    // 0x46ef5a15583e6958: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t527;
    *(uint8_t*)0x46ef5a15583e690e = t527;

    // 0x46ef5a15583e695a: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t528;
    *(uint8_t*)0x46ef5a15583e690e = t528;

    // 0x46ef5a15583e695c: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t529;
    *(uint8_t*)0x46ef5a15583e690e = t529;

    // 0x46ef5a15583e695e: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t530;
    *(uint8_t*)0x46ef5a15583e690e = t530;

    // 0x46ef5a15583e6960: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t531;
    *(uint8_t*)0x46ef5a15583e690e = t531;

    // 0x46ef5a15583e6962: add byte ptr [rax], al
    *(uint8_t*)0x46ef5a15583e690e = t532;
    *(uint8_t*)0x46ef5a15583e690e = t532;
```
