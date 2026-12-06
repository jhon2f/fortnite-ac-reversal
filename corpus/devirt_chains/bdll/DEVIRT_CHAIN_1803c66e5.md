# Devirtualized pseudocode — chain bdll_1803c66e5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c66e5` |
| seed | `0x3c5ed87349d110a5` |
| insns_emulated | `3489` |
| expected_insns | `767` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x97cb0e9add6b48f8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 780 |
| raw mem_writes | 6348 |
| stmts after lifting | 2022 |
| constant-only writes before fold | 1023 |
| constant-only writes after fold  | 1023 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 519 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x17f6fd5230cfde5f
   rcx = 0x0
   rdx = 0x322c0e52278264ca
   r12 = 0x1def68b0fcdc75a
   r13 = 0x0
   rsp = 0x7fff001fef68
   rip = 0x97cb0e9add6b48fa
```

## CSE common sub-expressions

```
    t1 = (v2848 + v2058)
    t2 = (v2865 - v2855)
    t3 = (v2877 + v2869)
    t4 = concat(extract<63:8>(v2247), 0x0)
    t5 = (v3227 ^ v3225)
    t6 = (v3229 * v3225)
    t7 = (v3240 >> 0x3c)
    t8 = (v3249 >> 0x20)
    t9 = (v3251 >> (zext<64>(extract<7:0>(v3242)) & 0x3f))
   t10 = (v3258 ^ v3236)
   t11 = (v3280 * v3225)
   t12 = (v3293 ^ v3291)
   t13 = (v3295 * v3291)
   t14 = (v3306 >> 0x3c)
   t15 = (v3315 >> 0x20)
   t16 = (v3317 >> (zext<64>(extract<7:0>(v3308)) & 0x3f))
   t17 = (v3324 ^ v3302)
   t18 = (v3331 * v3291)
   t19 = (v3338 ^ v3287)
   t20 = (v3349 + v3342)
   t21 = (v3361 ^ v3359)
   t22 = (v3363 * v3359)
   t23 = (v3374 >> 0x3c)
   t24 = (v3383 >> 0x20)
   t25 = (v3385 >> (zext<64>(extract<7:0>(v3376)) & 0x3f))
   t26 = (v3392 ^ v3370)
   t27 = (v3399 * v3359)
   t28 = (v3406 ^ v3287)
   t29 = (v3419 ^ v3417)
   t30 = (v3421 * v3417)
   t31 = (v3432 >> 0x3c)
   t32 = (v3441 >> 0x20)
   t33 = (v3443 >> (zext<64>(extract<7:0>(v3434)) & 0x3f))
   t34 = (v3457 ^ v3410)
   t35 = (v3450 ^ v3428)
   t36 = (v3466 * v3417)
   t37 = (v3473 ^ v3287)
   t38 = (v3484 ^ v3477)
   t39 = (v3486 | v3459)
   t40 = concat(0x0, ((v3505 == 1) ? 0x1 : 0x0))
   t41 = (v3012 ^ v3509)
   t42 = (v3511 * v3509)
   t43 = (v3522 >> 0x3c)
   t44 = (v3531 >> 0x20)
   t45 = (v3533 >> (zext<64>(extract<7:0>(v3524)) & 0x3f))
   t46 = (v3540 ^ v3518)
   t47 = (v3547 * v3509)
   t48 = (v3554 ^ v3287)
   t49 = concat(0x0, ((v3580 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v3584)
   t51 = (v3585 * v3351)
   t52 = (v3838 - v3632)
   t53 = (v3848 + v3632)
   t54 = (v4014 - v4021)
   t55 = (v4037 + v4029)
   t56 = (v4255 - v4051)
   t57 = (v4475 - v4051)
   t58 = (v4498 + v4490)
   t59 = (v4541 ^ v4537)
   t60 = (v4543 * v4537)
   t61 = (v4554 >> 0x3c)
   t62 = (v4563 >> 0x20)
   t63 = (v4565 >> (zext<64>(extract<7:0>(v4556)) & 0x3f))
   t64 = (v4572 ^ v4550)
   t65 = (v4579 * v4537)
   t66 = (v4592 ^ v4590)
   t67 = (v4594 * v4590)
   t68 = (v4605 >> 0x3c)
   t69 = (v4614 >> 0x20)
   t70 = (v4616 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
   t71 = (v4623 ^ v4601)
   t72 = (v4630 * v4590)
   t73 = (v4586 ^ v4637)
   t74 = (v4650 ^ v4648)
   t75 = (v4652 * v4648)
   t76 = (v4663 >> 0x3c)
   t77 = (v4672 >> 0x20)
   t78 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t79 = (v4688 ^ v4641)
   t80 = (v4681 ^ v4659)
   t81 = (v4697 * v4648)
   t82 = (v4704 ^ v4637)
   t83 = (v4715 ^ v4708)
   t84 = (v4743 - v4735)
   t85 = (v4717 | v4690)
   t86 = concat(extract<63:8>(v4770), ((v4775 == 1) ? 0x1 : 0x0))
   t87 = (v4792 ^ v4779)
   t88 = (v4794 * v4779)
   t89 = (v4805 >> 0x3c)
   t90 = (v4814 >> 0x20)
   t91 = (v4816 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
   t92 = (v4823 ^ v4801)
   t93 = (v4830 * v4779)
   t94 = concat(extract<63:8>(v4770), 0x0)
   t95 = (v4837 ^ v4637)
   t96 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t97 = (v4539 ^ v4876)
   t98 = (v4878 * v4876)
   t99 = (v4889 >> 0x3c)
  t100 = (v4898 >> 0x20)
  t101 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
  t102 = (v4907 ^ v4885)
  t103 = (v4923 * v4876)
  t104 = (v4930 ^ v4637)
  t105 = (v4952 - v4051)
  t106 = (v4986 + v4978)
  t107 = (v4735 + v2805)
  t108 = (v5012 + v5004)
  t109 = concat(extract<63:8>(v5026), 0xae)
  t110 = concat(extract<63:8>(v5004), 0x0)
  t111 = -(v5180)
  t112 = (v5212 - v5180)
  t113 = (v5214 - v5199)
  t114 = (v5180 + v5234)
  t115 = -(v5234)
  t116 = (v5312 ^ v5320)
  t117 = (v5329 - v5322)
  t118 = (v5320 - v5369)
  t119 = (v5386 + v5369)
  t120 = (v5411 >> 0x1a)
  t121 = zext<?>(v5459)
  t122 = zext<?>(v5481)
  t123 = zext<?>(v5496)
  t124 = zext<?>(v5504)
  t125 = (v5497 * 0x455465)
  t126 = (v5516 << 0x1a)
  t127 = (v5505 * 0x455465)
  t128 = (v5518 + v5525)
  t129 = (v5505 * 0x341f75b)
  t130 = (v5552 << 0x1a)
  t131 = (v5554 + v5540)
  t132 = (v5540 & v5569)
  t133 = (v5589 & v5569)
  t134 = zext<?>(v5600)
  t135 = zext<?>(v5603)
  t136 = zext<?>(v5611)
  t137 = zext<?>(v5620)
  t138 = zext<?>(v5623)
  t139 = zext<?>(v5631)
  t140 = zext<?>(v5640)
  t141 = zext<?>(v5649)
  t142 = zext<?>(v5658)
  t143 = (v5666 >> 0x1a)
  t144 = (v5561 >> 0x19)
  t145 = zext<?>(v5682)
  t146 = concat(0x0, ((v5699 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (((~(v5723) & ~(v5727)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v5738)
  t149 = zext<?>(v5749)
  t150 = zext<?>(v5760)
  t151 = zext<?>(v5775)
  t152 = zext<?>(v5784)
  t153 = zext<?>(v5793)
  t154 = (v5785 << 0x1a)
  t155 = (v5659 | v5801)
  t156 = zext<?>(v5815)
  t157 = zext<?>(v5820)
  t158 = zext<?>(v5825)
  t159 = (v5512 >> 0x1a)
  t160 = zext<?>(v5841)
  t161 = (v5548 >> 0x1a)
  t162 = zext<?>(v5857)
  t163 = concat(0x0, (((~(v5877) & ~(v5881)) == 1) ? 0x1 : 0x0))
  t164 = (v5926 >> 0x34)
  t165 = zext<?>(v5951)
  t166 = concat(extract<63:16>(v5928), (extract<15:0>(v5928) + zext<?>(v5981)))
  t167 = zext<?>(v5995)
  t168 = zext<?>(v6012)
  t169 = zext<?>(v6017)
  t170 = zext<?>(v6034)
  t171 = concat(0x0, ((v6055 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v6059)
  t173 = concat(0x0, ((v6080 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6088)
  t175 = (v5591 >> 0x33)
  t176 = zext<?>(v6103)
  t177 = zext<?>(v6106)
  t178 = concat(0x0, (((~(v6123) & ~(v6127)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6131)
  t180 = zext<?>(v6134)
  t181 = zext<?>(v6142)
  t182 = concat(0x0, ((v6163 == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6167)
  t184 = zext<?>(v6175)
  t185 = zext<?>(v6183)
  t186 = zext<?>(v6192)
  t187 = zext<?>(v6201)
  t188 = (v5808 & v6210)
  t189 = zext<?>(v6219)
  t190 = (v6220 << 0x34)
  t191 = (v6212 | v6228)
  t192 = concat(extract<63:8>(v6035), 0x1)
  t193 = concat(extract<63:8>(v6143), 0xae)
  t194 = concat(extract<63:8>(v6143), 0xaf)
  t195 = concat(extract<63:8>(v6316), 0x1)
  t196 = -(v6235)
  t197 = (v6366 + v6235)
  t198 = (v6419 + v4934)
  t199 = (v6620 + v6264)
  t200 = (v6859 * v6846)
  t201 = (v6865 >> 0x20)
  t202 = (v6874 >> 0x3c)
  t203 = (v6883 >> (zext<64>(extract<7:0>(v6876)) & 0x3f))
  t204 = (v6885 ^ v6861)
  t205 = (v6901 * v6846)
  t206 = (v6908 ^ v6912)
  t207 = (v6867 >> (zext<64>(extract<7:0>(v6876)) & 0x3f))
  t208 = (v6921 ^ v6861)
  t209 = (v6928 * v6846)
  t210 = (v6935 ^ v6912)
  t211 = zext<?>(v6946)
  t212 = zext<?>(v6958)
  t213 = (v6966 * v6939)
  t214 = (v6972 ^ v6968)
  t215 = (v6992 * v6939)
  t216 = (v6998 ^ v6994)
  t217 = (v7018 * v6939)
  t218 = (v7024 ^ v6912)
  t219 = (v7026 ^ v7020)
  t220 = (v7040 * v6939)
  t221 = (v7046 ^ v7042)
  t222 = (v7055 * v6914)
  t223 = (v7061 - v7057)
  t224 = (v7071 * v6914)
  t225 = (v7077 - v7073)
  t226 = zext<?>(v7087)
  t227 = extract<63:56>(v2059)
  t228 = extract<55:48>(v2059)
  t229 = extract<47:40>(v2059)
  t230 = extract<39:32>(v2059)
  t231 = extract<31:24>(v2059)
  t232 = extract<23:16>(v2059)
  t233 = extract<15:8>(v2059)
  t234 = extract<63:56>(v2050)
  t235 = extract<55:48>(v2050)
  t236 = extract<47:40>(v2050)
  t237 = extract<39:32>(v2050)
  t238 = extract<31:24>(v2050)
  t239 = extract<23:16>(v2050)
  t240 = extract<15:8>(v2050)
  t241 = extract<63:56>(v2056)
  t242 = extract<55:48>(v2056)
  t243 = extract<47:40>(v2056)
  t244 = extract<39:32>(v2056)
  t245 = extract<31:24>(v2056)
  t246 = extract<23:16>(v2056)
  t247 = extract<15:8>(v2056)
  t248 = extract<63:56>(v2048)
  t249 = extract<55:48>(v2048)
  t250 = extract<47:40>(v2048)
  t251 = extract<39:32>(v2048)
  t252 = extract<31:24>(v2048)
  t253 = extract<23:16>(v2048)
  t254 = extract<15:8>(v2048)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2055)
  t263 = extract<55:48>(v2055)
  t264 = extract<47:40>(v2055)
  t265 = extract<39:32>(v2055)
  t266 = extract<31:24>(v2055)
  t267 = extract<23:16>(v2055)
  t268 = extract<15:8>(v2055)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2247)
  t284 = extract<55:48>(v2247)
  t285 = extract<47:40>(v2247)
  t286 = extract<39:32>(v2247)
  t287 = extract<31:24>(v2247)
  t288 = extract<23:16>(v2247)
  t289 = extract<15:8>(v2247)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2057)
  t305 = extract<55:48>(v2057)
  t306 = extract<47:40>(v2057)
  t307 = extract<39:32>(v2057)
  t308 = extract<31:24>(v2057)
  t309 = extract<23:16>(v2057)
  t310 = extract<15:8>(v2057)
  t311 = extract<63:56>(v2818)
  t312 = extract<55:48>(v2818)
  t313 = extract<47:40>(v2818)
  t314 = extract<39:32>(v2818)
  t315 = extract<31:24>(v2818)
  t316 = extract<23:16>(v2818)
  t317 = extract<15:8>(v2818)
  t318 = extract<63:56>(v2936)
  t319 = extract<55:48>(v2936)
  t320 = extract<47:40>(v2936)
  t321 = extract<39:32>(v2936)
  t322 = extract<31:24>(v2936)
  t323 = extract<23:16>(v2936)
  t324 = extract<15:8>(v2936)
  t325 = extract<63:56>(v2986)
  t326 = extract<55:48>(v2986)
  t327 = extract<47:40>(v2986)
  t328 = extract<39:32>(v2986)
  t329 = extract<31:24>(v2986)
  t330 = extract<23:16>(v2986)
  t331 = extract<15:8>(v2986)
  t332 = extract<63:56>(v2999)
  t333 = extract<55:48>(v2999)
  t334 = extract<47:40>(v2999)
  t335 = extract<39:32>(v2999)
  t336 = extract<31:24>(v2999)
  t337 = extract<23:16>(v2999)
  t338 = extract<15:8>(v2999)
  t339 = extract<63:56>(v3014)
  t340 = extract<55:48>(v3014)
  t341 = extract<47:40>(v3014)
  t342 = extract<39:32>(v3014)
  t343 = extract<31:24>(v3014)
  t344 = extract<23:16>(v3014)
  t345 = extract<15:8>(v3014)
  t346 = extract<63:56>(v3042)
  t347 = extract<55:48>(v3042)
  t348 = extract<47:40>(v3042)
  t349 = extract<39:32>(v3042)
  t350 = extract<31:24>(v3042)
  t351 = extract<23:16>(v3042)
  t352 = extract<15:8>(v3042)
  t353 = (v3558 - v3565)
  t354 = (extract<31:0>(v3582) & extract<31:0>(v3507))
  t355 = (v4848 - v4855)
  t356 = extract<63:56>(v4934)
  t357 = extract<55:48>(v4934)
  t358 = extract<47:40>(v4934)
  t359 = extract<39:32>(v4934)
  t360 = extract<31:24>(v4934)
  t361 = extract<23:16>(v4934)
  t362 = extract<15:8>(v4934)
  t363 = extract<63:56>(v5026)
  t364 = extract<55:48>(v5026)
  t365 = extract<47:40>(v5026)
  t366 = extract<39:32>(v5026)
  t367 = extract<31:24>(v5026)
  t368 = extract<23:16>(v5026)
  t369 = extract<15:8>(v5026)
  t370 = extract<63:56>(v5282)
  t371 = extract<55:48>(v5282)
  t372 = extract<47:40>(v5282)
  t373 = extract<39:32>(v5282)
  t374 = extract<31:24>(v5282)
  t375 = extract<23:16>(v5282)
  t376 = extract<15:8>(v5282)
  t377 = extract<63:56>(v5343)
  t378 = extract<55:48>(v5343)
  t379 = extract<47:40>(v5343)
  t380 = extract<39:32>(v5343)
  t381 = extract<31:24>(v5343)
  t382 = extract<23:16>(v5343)
  t383 = extract<15:8>(v5343)
  t384 = extract<63:56>(v5390)
  t385 = extract<55:48>(v5390)
  t386 = extract<47:40>(v5390)
  t387 = extract<39:32>(v5390)
  t388 = extract<31:24>(v5390)
  t389 = extract<23:16>(v5390)
  t390 = extract<15:8>(v5390)
  t391 = extract<31:0>(v5413)
  t392 = (v5459 & 0x3ffffff)
  t393 = extract<31:24>(v5481)
  t394 = extract<23:16>(v5481)
  t395 = extract<15:8>(v5481)
  t396 = (extract<31:0>(v5409) & 0x3ffffff)
  t397 = extract<63:56>(v5525)
  t398 = extract<55:48>(v5525)
  t399 = extract<47:40>(v5525)
  t400 = extract<39:32>(v5525)
  t401 = extract<31:24>(v5525)
  t402 = extract<23:16>(v5525)
  t403 = extract<15:8>(v5525)
  t404 = extract<63:56>(v5571)
  t405 = extract<55:48>(v5571)
  t406 = extract<47:40>(v5571)
  t407 = extract<39:32>(v5571)
  t408 = extract<31:24>(v5571)
  t409 = extract<23:16>(v5571)
  t410 = extract<15:8>(v5571)
  t411 = extract<31:0>(v5561)
  t412 = (v5600 & 0x3e690e)
  t413 = (v5603 + v5603)
  t414 = extract<31:0>((v5561 + v5598))
  t415 = (v5620 & 0x3ffffff)
  t416 = -(v5611)
  t417 = (v5631 + extract<31:0>(v5561))
  t418 = (v5640 + 0x3e690e)
  t419 = (v5649 & 0x3ffffff)
  t420 = (extract<31:0>(v5675) & 0x3ad0aac)
  t421 = (v5623 - 0x3e690e)
  t422 = extract<31:0>(v5705)
  t423 = (v5658 - v5623)
  t424 = extract<31:0>(v5729)
  t425 = (extract<31:0>(v5668) + extract<31:0>(v5705))
  t426 = (0x3d68556 + v5738)
  t427 = (v5749 & 0x3ffffff)
  t428 = extract<31:24>(v5760)
  t429 = extract<23:16>(v5760)
  t430 = extract<15:8>(v5760)
  t431 = (v5749 - v5682)
  t432 = (v5775 - extract<31:0>(v5729))
  t433 = (0x3ffffff & v5784)
  t434 = (v5504 * 0x6bd)
  t435 = (v5496 * 0x341f75b)
  t436 = (v5815 + v5820)
  t437 = (extract<31:0>(v5834) + v5825)
  t438 = (extract<31:0>(v5850) + v5841)
  t439 = (v5525 - v5873)
  t440 = extract<31:0>(v5928)
  t441 = extract<31:0>(v5987)
  t442 = (v5995 * 0x455465)
  t443 = (v6012 + v5857)
  t444 = (v5591 - v5873)
  t445 = ((extract<31:0>(v5883) + v6017) + zext<?>(v6028))
  t446 = (v5738 & 0x3ffffff)
  t447 = (extract<31:0>(v6057) & extract<31:0>(v5705))
  t448 = (v5760 - 0x3d68556)
  t449 = (extract<31:0>(v6086) | v6059)
  t450 = extract<31:0>((v6096 + (v6035 * 0x2)))
  t451 = (v6103 & 0x8dd)
  t452 = (v5793 - v5760)
  t453 = (v5682 | v6131)
  t454 = -(v6134)
  t455 = (v6142 & 0x3ffffff)
  t456 = (extract<31:0>(v6165) & v6131)
  t457 = (v6167 | extract<31:0>(v6129))
  t458 = (v6175 + v6106)
  t459 = (v6088 + v6034)
  t460 = (v6192 - v6183)
  t461 = (v6201 + 0x46e)
  t462 = extract<63:56>(v6264)
  t463 = extract<55:48>(v6264)
  t464 = extract<47:40>(v6264)
  t465 = extract<39:32>(v6264)
  t466 = extract<31:24>(v6264)
  t467 = extract<23:16>(v6264)
  t468 = extract<15:8>(v6264)
  t469 = extract<63:56>(v6290)
  t470 = extract<55:48>(v6290)
  t471 = extract<47:40>(v6290)
  t472 = extract<39:32>(v6290)
  t473 = extract<31:24>(v6290)
  t474 = extract<23:16>(v6290)
  t475 = extract<15:8>(v6290)
  t476 = extract<63:56>(v6303)
  t477 = extract<55:48>(v6303)
  t478 = extract<47:40>(v6303)
  t479 = extract<39:32>(v6303)
  t480 = extract<31:24>(v6303)
  t481 = extract<23:16>(v6303)
  t482 = extract<15:8>(v6303)
  t483 = extract<63:56>(v6316)
  t484 = extract<55:48>(v6316)
  t485 = extract<47:40>(v6316)
  t486 = extract<39:32>(v6316)
  t487 = extract<31:24>(v6316)
  t488 = extract<23:16>(v6316)
  t489 = extract<15:8>(v6316)
  t490 = extract<63:56>(v6370)
  t491 = extract<55:48>(v6370)
  t492 = extract<47:40>(v6370)
  t493 = extract<39:32>(v6370)
  t494 = extract<31:24>(v6370)
  t495 = extract<23:16>(v6370)
  t496 = extract<15:8>(v6370)
  t497 = extract<63:56>(v6684)
  t498 = extract<55:48>(v6684)
  t499 = extract<47:40>(v6684)
  t500 = extract<39:32>(v6684)
  t501 = extract<31:24>(v6684)
  t502 = extract<23:16>(v6684)
  t503 = extract<15:8>(v6684)
  t504 = extract<63:56>(v6688)
  t505 = extract<55:48>(v6688)
  t506 = extract<47:40>(v6688)
  t507 = extract<39:32>(v6688)
  t508 = extract<31:24>(v6688)
  t509 = extract<23:16>(v6688)
  t510 = extract<15:8>(v6688)
  t511 = extract<63:56>(v6708)
  t512 = extract<55:48>(v6708)
  t513 = extract<47:40>(v6708)
  t514 = extract<39:32>(v6708)
  t515 = extract<31:24>(v6708)
  t516 = extract<23:16>(v6708)
  t517 = extract<15:8>(v6708)
  t518 = extract<63:56>(v6704)
  t519 = extract<55:48>(v6704)
  t520 = extract<47:40>(v6704)
  t521 = extract<39:32>(v6704)
  t522 = extract<31:24>(v6704)
  t523 = extract<23:16>(v6704)
  t524 = extract<15:8>(v6704)
  t525 = extract<63:56>(v6718)
  t526 = extract<55:48>(v6718)
  t527 = extract<47:40>(v6718)
  t528 = extract<39:32>(v6718)
  t529 = extract<31:24>(v6718)
  t530 = extract<23:16>(v6718)
  t531 = extract<15:8>(v6718)
  t532 = extract<63:56>(v6696)
  t533 = extract<55:48>(v6696)
  t534 = extract<47:40>(v6696)
  t535 = extract<39:32>(v6696)
  t536 = extract<31:24>(v6696)
  t537 = extract<23:16>(v6696)
  t538 = extract<15:8>(v6696)
  t539 = extract<63:56>(v6678)
  t540 = extract<55:48>(v6678)
  t541 = extract<47:40>(v6678)
  t542 = extract<39:32>(v6678)
  t543 = extract<31:24>(v6678)
  t544 = extract<23:16>(v6678)
  t545 = extract<15:8>(v6678)
  t546 = (extract<31:0>(v6939) * 0x7d748d02)
  t547 = extract<31:24>(v6946)
  t548 = extract<23:16>(v6946)
  t549 = extract<15:8>(v6946)
  t550 = extract<7:0>(v6946)
  t551 = (v6946 ^ 0x56c8b4ab)
  t552 = extract<63:56>(v6974)
  t553 = extract<55:48>(v6974)
  t554 = extract<47:40>(v6974)
  t555 = extract<39:32>(v6974)
  t556 = extract<31:24>(v6974)
  t557 = extract<23:16>(v6974)
  t558 = extract<15:8>(v6974)
  t559 = extract<63:56>(v7000)
  t560 = extract<55:48>(v7000)
  t561 = extract<47:40>(v7000)
  t562 = extract<39:32>(v7000)
  t563 = extract<31:24>(v7000)
  t564 = extract<23:16>(v7000)
  t565 = extract<15:8>(v7000)
  t566 = -(v6958)
  t567 = extract<7:0>(v6914)
  t568 = (0x2 * extract<7:0>(v6914))
  t569 = (0x3 * extract<7:0>(v6914))
  t570 = (0x4 * extract<7:0>(v6914))
  t571 = (0x5 * extract<7:0>(v6914))
  t572 = (0x6 * extract<7:0>(v6914))
  t573 = (0x7 * extract<7:0>(v6914))
  t574 = (0x8 * extract<7:0>(v6914))
  t575 = (0x9 * extract<7:0>(v6914))
  t576 = (0xa * extract<7:0>(v6914))
  t577 = (0xb * extract<7:0>(v6914))
  t578 = (0xc * extract<7:0>(v6914))
  t579 = (0xd * extract<7:0>(v6914))
  t580 = (0xe * extract<7:0>(v6914))
  t581 = (0xf * extract<7:0>(v6914))
  t582 = (0x10 * extract<7:0>(v6914))
  t583 = (0x11 * extract<7:0>(v6914))
  t584 = (0x12 * extract<7:0>(v6914))
  t585 = (0x13 * extract<7:0>(v6914))
  t586 = (0x14 * extract<7:0>(v6914))
  t587 = (0x15 * extract<7:0>(v6914))
  t588 = (0x16 * extract<7:0>(v6914))
  t589 = (0x17 * extract<7:0>(v6914))
  t590 = (0x18 * extract<7:0>(v6914))
  t591 = (0x19 * extract<7:0>(v6914))
  t592 = (0x1a * extract<7:0>(v6914))
  t593 = (0x1b * extract<7:0>(v6914))
  t594 = (0x1c * extract<7:0>(v6914))
  t595 = (0x1d * extract<7:0>(v6914))
  t596 = (0x1e * extract<7:0>(v6914))
  t597 = (0x1f * extract<7:0>(v6914))
  t598 = (0x20 * extract<7:0>(v6914))
  t599 = (0x21 * extract<7:0>(v6914))
  t600 = (0x22 * extract<7:0>(v6914))
  t601 = (0x23 * extract<7:0>(v6914))
  t602 = (0x24 * extract<7:0>(v6914))
  t603 = (0x25 * extract<7:0>(v6914))
  t604 = (0x26 * extract<7:0>(v6914))
  t605 = (0x27 * extract<7:0>(v6914))
  t606 = (0x28 * extract<7:0>(v6914))
  t607 = (0x29 * extract<7:0>(v6914))
  t608 = (0x2a * extract<7:0>(v6914))
  t609 = (0x2b * extract<7:0>(v6914))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18086be2e: mov rax, qword ptr [r12]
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
    rbx = t4;

    // 0x180dec48e: add rcx, rax
    rcx = v2855;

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
    r11 = t5;

    // 0x180dec565: imul r11, r9
    r11 = t6;

    // 0x180dec569: mov rcx, r11
    rcx = v3236;

    // 0x180dec56c: shr rcx, 0x3c
    rcx = t7;

    // 0x180dec570: mov r8, r11
    r8 = v3236;

    // 0x180dec573: shr r8, 0x20
    r8 = t8;

    // 0x180dec577: shr r8, cl
    r8 = t9;

    // 0x180dec582: xor r8, r11
    r8 = t10;

    // 0x180dec585: imul r8, r9
    r8 = t11;

    // 0x180dec593: mov r9, rdx
    r9 = v3012;

    // 0x180dec596: xor r9, rsi
    r9 = t12;

    // 0x180dec599: imul r9, rsi
    r9 = t13;

    // 0x180dec59d: mov rcx, r9
    rcx = v3302;

    // 0x180dec5a0: shr rcx, 0x3c
    rcx = t14;

    // 0x180dec5a4: mov r11, r9
    r11 = v3302;

    // 0x180dec5a7: shr r11, 0x20
    r11 = t15;

    // 0x180dec5ab: shr r11, cl
    r11 = t16;

    // 0x180dec5ae: xor r11, r9
    r11 = t17;

    // 0x180dec5b1: imul r11, rsi
    r11 = t18;

    // 0x180dec5b5: xor r11, r8
    r11 = t19;

    // 0x180dec5c2: add rsi, r11
    rsi = t20;

    // 0x180dec5cf: mov rbx, rdx
    rbx = v3012;

    // 0x180dec5d2: xor rbx, r11
    rbx = t21;

    // 0x180dec5d5: imul rbx, r11
    rbx = t22;

    // 0x180dec5d9: mov rcx, rbx
    rcx = v3370;

    // 0x180dec5dc: shr rcx, 0x3c
    rcx = t23;

    // 0x180dec5e0: mov r9, rbx
    r9 = v3370;

    // 0x180dec5e3: shr r9, 0x20
    r9 = t24;

    // 0x180dec5e7: shr r9, cl
    r9 = t25;

    // 0x180dec5ea: xor r9, rbx
    r9 = t26;

    // 0x180dec5ed: imul r9, r11
    r9 = t27;

    // 0x180dec5f1: xor r9, r8
    r9 = t28;

    // 0x180dec5fe: mov rbx, rdx
    rbx = v3012;

    // 0x180dec601: xor rbx, r11
    rbx = t29;

    // 0x180dec604: imul rbx, r11
    rbx = t30;

    // 0x180dec608: mov rcx, rbx
    rcx = v3428;

    // 0x180dec60b: shr rcx, 0x3c
    rcx = t31;

    // 0x180dec60f: mov r14, rbx
    r14 = v3428;

    // 0x180dec612: shr r14, 0x20
    r14 = t32;

    // 0x180dec616: shr r14, cl
    r14 = t33;

    // 0x180dec623: xor rcx, r9
    rcx = t34;

    // 0x180dec626: xor r14, rbx
    r14 = t35;

    // 0x180dec629: imul r14, r11
    r14 = t36;

    // 0x180dec62d: xor r14, r8
    r14 = t37;

    // 0x180dec63a: xor r9, r14
    r9 = t38;

    // 0x180dec63f: or r9, rcx
    r9 = t39;

    // 0x180dec642: sete bl
    rbx = t40;

    // 0x180dec64f: xor rdx, r9
    rdx = t41;

    // 0x180dec652: imul rdx, r9
    rdx = t42;

    // 0x180dec656: mov rcx, rdx
    rcx = v3518;

    // 0x180dec659: shr rcx, 0x3c
    rcx = t43;

    // 0x180dec65d: mov r11, rdx
    r11 = v3518;

    // 0x180dec660: shr r11, 0x20
    r11 = t44;

    // 0x180dec664: shr r11, cl
    r11 = t45;

    // 0x180dec667: xor r11, rdx
    r11 = t46;

    // 0x180dec66a: imul r11, r9
    r11 = t47;

    // 0x180dec66e: xor r11, r8
    r11 = t48;

    // 0x180dec680: sete al
    rax = t49;

    // 0x180dec683: and eax, ebx
    rax = t50;

    // 0x180dec68f: mov r11, r13
    r11 = v3040;

    // 0x180dec692: xor r11, r9
    r11 = v3592;

    // 0x180dec699: mov rcx, r11
    rcx = v3603;

    // 0x180dec6a0: mov r8, r11
    r8 = v3603;

    // 0x180dec6aa: imul rax, rsi
    rax = t51;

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
    r8 = t52;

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
    r8 = t53;

    // 0x180dec7f9: sub rbx, r8
    rbx = t54;

    // 0x180dec806: add r10, rbx
    r10 = t55;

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
    rsi = t56;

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
    r9 = t57;

    // 0x180dec971: sub r9, rsi
    r9 = v4482;

    // 0x180dec97e: add rax, r9
    rax = t58;

    // 0x180dec992: mov r13, r15
    r13 = v2844;

    // 0x180dec9a9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3014;

    // 0x180dec9ad: mov r9, rdx
    r9 = v4539;

    // 0x180dec9b0: xor r9, rdi
    r9 = t59;

    // 0x180dec9b3: imul r9, rdi
    r9 = t60;

    // 0x180dec9b7: mov rcx, r9
    rcx = v4550;

    // 0x180dec9ba: shr rcx, 0x3c
    rcx = t61;

    // 0x180dec9be: mov r8, r9
    r8 = v4550;

    // 0x180dec9c1: shr r8, 0x20
    r8 = t62;

    // 0x180dec9c5: shr r8, cl
    r8 = t63;

    // 0x180dec9c8: xor r8, r9
    r8 = t64;

    // 0x180dec9cb: imul r8, rdi
    r8 = t65;

    // 0x180dec9d9: mov r14, rdx
    r14 = v4539;

    // 0x180dec9dc: xor r14, r9
    r14 = t66;

    // 0x180dec9df: imul r14, r9
    r14 = t67;

    // 0x180dec9e3: mov rcx, r14
    rcx = v4601;

    // 0x180dec9e6: shr rcx, 0x3c
    rcx = t68;

    // 0x180dec9ea: mov rdi, r14
    rdi = v4601;

    // 0x180dec9ed: shr rdi, 0x20
    rdi = t69;

    // 0x180dec9f1: shr rdi, cl
    rdi = t70;

    // 0x180dec9f4: xor rdi, r14
    rdi = t71;

    // 0x180dec9f7: imul rdi, r9
    rdi = t72;

    // 0x180dec9fb: xor r8, rdi
    r8 = t73;

    // 0x180deca08: mov r14, rdx
    r14 = v4539;

    // 0x180deca0b: xor r14, r9
    r14 = t74;

    // 0x180deca0e: imul r14, r9
    r14 = t75;

    // 0x180deca12: mov rcx, r14
    rcx = v4659;

    // 0x180deca15: shr rcx, 0x3c
    rcx = t76;

    // 0x180deca19: mov r15, r14
    r15 = v4659;

    // 0x180deca1c: shr r15, 0x20
    r15 = t77;

    // 0x180deca20: shr r15, cl
    r15 = t78;

    // 0x180deca2d: xor rcx, r8
    rcx = t79;

    // 0x180deca30: xor r15, r14
    r15 = t80;

    // 0x180deca33: imul r15, r9
    r15 = t81;

    // 0x180deca37: xor r15, rdi
    r15 = t82;

    // 0x180deca44: xor r14, r15
    r14 = t83;

    // 0x180deca51: add r8, r10
    r8 = v4051;

    // 0x180deca5e: sub r9, r8
    r9 = t84;

    // 0x180deca6d: or r14, rcx
    r14 = t85;

    // 0x180deca70: sete r14b
    r14 = t86;

    // 0x180deca85: mov r12, rdx
    r12 = v4539;

    // 0x180deca88: xor r12, r15
    r12 = t87;

    // 0x180deca8b: imul r12, r15
    r12 = t88;

    // 0x180deca8f: mov rcx, r12
    rcx = v4801;

    // 0x180deca92: shr rcx, 0x3c
    rcx = t89;

    // 0x180deca96: mov r13, r12
    r13 = v4801;

    // 0x180deca99: shr r13, 0x20
    r13 = t90;

    // 0x180deca9d: shr r13, cl
    r13 = t91;

    // 0x180decaa0: xor r13, r12
    r13 = t92;

    // 0x180decaa3: imul r13, r15
    r13 = t93;

    // 0x180decaa7: and r14b, bl
    r14 = t94;

    // 0x180decaaa: xor r13, rdi
    r13 = t95;

    // 0x180decabc: sete bl
    rbx = t96;

    // 0x180decabf: mov r15, rbx
    r15 = v4872;

    // 0x180decacc: xor rdx, rbx
    rdx = t97;

    // 0x180decacf: imul rdx, rbx
    rdx = t98;

    // 0x180decad3: mov rcx, rdx
    rcx = v4885;

    // 0x180decad6: shr rcx, 0x3c
    rcx = t99;

    // 0x180decada: mov r12, rdx
    r12 = v4885;

    // 0x180decadd: shr r12, 0x20
    r12 = t100;

    // 0x180decae1: shr r12, cl
    r12 = t101;

    // 0x180decaeb: xor r12, rdx
    r12 = t102;

    // 0x180decaee: imul r12, rbx
    r12 = t103;

    // 0x180decaf2: xor r12, rdi
    r12 = t104;

    // 0x180decaf9: mov rcx, r12
    rcx = v4934;

    // 0x180decafc: sub rcx, r10
    rcx = t105;

    // 0x180decaff: sub rcx, rsi
    rcx = v4954;

    // 0x180decb02: sub rcx, rax
    rcx = v4962;

    // 0x180decb05: sub rcx, r9
    rcx = v4970;

    // 0x180decb12: add rax, rcx
    rax = t106;

    // 0x180decb15: add r8, qword ptr [rbp - 0xa8]
    r8 = t107;

    // 0x180decb1c: add r8, r9
    r8 = v4996;

    // 0x180decb29: add rcx, r8
    rcx = t108;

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
    rax = v4916;

    // 0x180decb64: mov rsi, rax
    rsi = v5077;

    // 0x180decb67: mov r14, qword ptr [rbp - 0x78]
    r14 = v4404;

    // 0x180decb6b: or rsi, r14
    rsi = v5097;

    // 0x180decb6e: mov cl, byte ptr [rbp - 1]
    rcx = t109;

    // 0x180decb71: mov r8b, byte ptr [rbp - 0x38]
    r8 = t110;

    // 0x180decb75: or cl, r8b
    rcx = t109;

    // 0x180decb7f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3199;

    // 0x180decb83: mov r11, qword ptr [rbp - 0x20]
    r11 = v3265;

    // 0x180decb96: or rcx, rsi
    rcx = v5099;

    // 0x180decb99: mov rsi, rdi
    rsi = v5056;

    // 0x180decba0: add rsi, r9
    rsi = v5054;

    // 0x180decba7: mov r8, qword ptr [rbp - 0x40]
    r8 = v2936;

    // 0x180decbab: sub rdx, r8
    rdx = t111;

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
    rdi = t112;

    // 0x180decbcd: sub rdi, rdx
    rdi = t113;

    // 0x180decbd4: add rdi, rdx
    rdi = v5199;

    // 0x180decbd7: add r8, rdi
    r8 = t114;

    // 0x180decbda: mov rdx, r12
    rdx = v5064;

    // 0x180decbdd: or rdx, r15
    rdx = v4916;

    // 0x180decbe4: neg rdi
    rdi = t115;

    // 0x180decbeb: add rdi, r8
    rdi = v5242;

    // 0x180decc10: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2999;

    // 0x180decc14: xor rsi, rdi
    rsi = t116;

    // 0x180decc17: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2986;

    // 0x180decc1b: sub rdx, rsi
    rdx = t117;

    // 0x180decc22: add rdx, rsi
    rdx = v5322;

    // 0x180decc29: or r9, rax
    r9 = v5192;

    // 0x180decc2c: mov rax, qword ptr [rbp - 0x50]
    rax = v3055;

    // 0x180decc30: sub rdi, rax
    rdi = t118;

    // 0x180decc33: or r9, r14
    r9 = v5362;

    // 0x180decc36: imul r9, rdi
    r9 = v5371;

    // 0x180decc3a: add r9, rax
    r9 = t119;

    // 0x180decc41: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3042;

    // 0x180decc48: mov rax, rdi
    rax = v5409;

    // 0x180decc4b: shr rax, 0x1a
    rax = t120;

    // 0x180decc4f: mov r11, qword ptr [rbp - 0x58]
    r11 = v3040;

    // 0x180decc6f: lea r9d, [r11 + rax]
    r9 = t121;

    // 0x180decc76: mov ecx, r9d
    rcx = t121;

    // 0x180decc79: sub r9d, eax
    r9 = t121;

    // 0x180decc82: and ecx, r13d
    rcx = t122;

    // 0x180decc88: and r9d, r13d
    r9 = t123;

    // 0x180decc8b: and edi, 0x3ffffff
    rdi = t124;

    // 0x180decc91: imul rsi, r9, 0x455465
    rsi = t125;

    // 0x180decc98: mov rdx, rsi
    rdx = v5512;

    // 0x180decc9b: shl rdx, 0x1a
    rdx = t126;

    // 0x180decc9f: imul rax, rdi, 0x455465
    rax = t127;

    // 0x180deccaa: add rdx, rax
    rdx = t128;

    // 0x180deccad: imul r14, rdi, 0x341f75b
    r14 = t129;

    // 0x180deccb4: mov rbx, r14
    rbx = v5548;

    // 0x180deccb7: shl rbx, 0x1a
    rbx = t130;

    // 0x180deccbb: add rbx, rdx
    rbx = t131;

    // 0x180deccc8: and rdx, rax
    rdx = t132;

    // 0x180decccf: mov r10, rbx
    r10 = v5561;

    // 0x180deccd2: and r10, rax
    r10 = t133;

    // 0x180deccda: mov edx, ebx
    rdx = t134;

    // 0x180deccdc: and edx, eax
    rdx = t135;

    // 0x180deccde: add edx, edx
    rdx = t136;

    // 0x180decce0: lea ecx, [rbx + rax]
    rcx = t137;

    // 0x180decce3: and ecx, r13d
    rcx = t138;

    // 0x180decce6: neg edx
    rdx = t139;

    // 0x180decce8: add edx, ebx
    rdx = t140;

    // 0x180deccea: add edx, 0x3e690e
    rdx = t141;

    // 0x180deccf0: and edx, r13d
    rdx = t142;

    // 0x180deccf3: mov r8, r10
    r8 = v5591;

    // 0x180deccf6: shr r8, 0x1a
    r8 = t143;

    // 0x180deccfa: shr rbx, 0x19
    rbx = t144;

    // 0x180deccfe: and ebx, 0x3ad0aac
    rbx = t145;

    // 0x180decd09: setb r15b
    r15 = t146;

    // 0x180decd15: seta al
    rax = t147;

    // 0x180decd1b: add r8d, r15d
    r8 = t148;

    // 0x180decd23: add ecx, r8d
    rcx = t149;

    // 0x180decd26: mov r15d, ecx
    r15 = t149;

    // 0x180decd29: and r15d, r13d
    r15 = t150;

    // 0x180decd30: sub ecx, ebx
    rcx = t151;

    // 0x180decd32: sub ecx, eax
    rcx = t152;

    // 0x180decd34: and r13d, ecx
    r13 = t153;

    // 0x180decd37: shl rcx, 0x1a
    rcx = t154;

    // 0x180decd3b: or rdx, rcx
    rdx = t155;

    // 0x180decd3e: imul ecx, edi, 0x6bd
    rcx = t156;

    // 0x180decd44: imul edi, r9d, 0x341f75b
    rdi = t157;

    // 0x180decd4b: add ecx, edi
    rcx = t158;

    // 0x180decd4d: shr rsi, 0x1a
    rsi = t159;

    // 0x180decd51: add esi, ecx
    rsi = t160;

    // 0x180decd53: shr r14, 0x1a
    r14 = t161;

    // 0x180decd57: add r14d, esi
    r14 = t162;

    // 0x180decd5c: mov r15, qword ptr [rbp - 0x20]
    r15 = v5571;

    // 0x180decd64: seta cl
    rcx = t163;

    // 0x180decd67: mov rax, qword ptr [rbp - 0x58]
    rax = v3040;

    // 0x180decd6b: mov rsi, rax
    rsi = v5885;

    // 0x180decd7f: mov rax, qword ptr [rbp - 0x98]
    rax = v3042;

    // 0x180decd86: shr rax, 0x34
    rax = t164;

    // 0x180decd90: mov esi, eax
    rsi = t165;

    // 0x180decd94: mov r12d, dword ptr [rbp - 0x50]
    r12 = t122;

    // 0x180decda2: adc ax, 0
    rax = t166;

    // 0x180decda6: add eax, edi
    rax = t167;

    // 0x180decda8: sub eax, esi
    rax = t167;

    // 0x180decdaa: imul esi, eax, 0x455465
    rsi = t168;

    // 0x180decdb0: add esi, r14d
    rsi = t169;

    // 0x180decdb6: adc ecx, esi
    rcx = t170;

    // 0x180decdc1: sete dil
    rdi = t171;

    // 0x180decdc5: and edi, dword ptr [rbp - 0x30]
    rdi = t172;

    // 0x180decdca: mov r8d, dword ptr [rbp - 0x28]
    r8 = t150;

    // 0x180decdd6: setb sil
    rsi = t173;

    // 0x180decdda: or esi, edi
    rsi = t174;

    // 0x180decddc: shr r10, 0x33
    r10 = t175;

    // 0x180decde0: lea edi, [r10 + rcx*2]
    rdi = t176;

    // 0x180decde4: and edi, 0x8dd
    rdi = t177;

    // 0x180decdef: seta al
    rax = t178;

    // 0x180decdf2: mov r9d, dword ptr [rbp - 0x40]
    r9 = t179;

    // 0x180decdf6: or ebx, r9d
    rbx = t180;

    // 0x180decdf9: neg ebx
    rbx = t181;

    // 0x180dece04: sete r8b
    r8 = t182;

    // 0x180dece08: and r8d, r9d
    r8 = t183;

    // 0x180dece0b: or r8d, eax
    r8 = t184;

    // 0x180dece0e: add r8d, edi
    r8 = t185;

    // 0x180dece11: add esi, ecx
    rsi = t186;

    // 0x180dece13: sub esi, r8d
    rsi = t187;

    // 0x180dece20: and rdx, rax
    rdx = t188;

    // 0x180dece23: add esi, 0x46e
    rsi = t189;

    // 0x180dece29: shl rsi, 0x34
    rsi = t190;

    // 0x180dece2d: or rdx, rsi
    rdx = t191;

    // 0x180dece30: mov cl, byte ptr [rbp - 2]
    rcx = t192;

    // 0x180dece33: mov bl, byte ptr [rbp - 1]
    rbx = t193;

    // 0x180dece36: or bl, cl
    rbx = t194;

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
    rax = t195;

    // 0x180dece85: or al, cl
    rax = t195;

    // 0x180dece87: and al, bl
    rax = t195;

    // 0x180dece8c: mov r11, qword ptr [rbp - 0x10]
    r11 = v5252;

    // 0x180dece90: or rax, r11
    rax = v6345;

    // 0x180dece93: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3040;

    // 0x180dece97: sub rcx, rdx
    rcx = t196;

    // 0x180dece9a: imul rcx, rax
    rcx = v6358;

    // 0x180dece9e: add rcx, rdx
    rcx = t197;

    // 0x180deced9: add rax, qword ptr [rbp - 0x18]
    rax = t198;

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

    // 0x180decf62: sub rdi, rdx
    rdi = v6510;

    // 0x180decf77: sub rdi, rsi
    rdi = v6532;

    // 0x180decf7a: mov r9, rdi
    r9 = v6554;

    // 0x180decf91: add rax, rcx
    rax = v6578;

    // 0x180decf94: add rax, rdx
    rax = v6586;

    // 0x180decf97: add rax, rsi
    rax = v6594;

    // 0x180decf9a: add rax, rdi
    rax = v6602;

    // 0x180decfaa: add rcx, r10
    rcx = t199;

    // 0x180decfb4: pop rbp
    rbp = v2057;

    // 0x1803d4e77: mov rsp, r12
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

    // 0x18016f500: mov rdi, rcx
    rdi = v6676;

    // 0x18016f512: mov r9, rdx
    r9 = v6678;

    // 0x18016f515: imul r9, r8
    r9 = t200;

    // 0x18016f519: mov rdx, r9
    rdx = v6861;

    // 0x18016f51c: shr rdx, 0x20
    rdx = t201;

    // 0x18016f520: mov rcx, r9
    rcx = v6861;

    // 0x18016f523: shr rcx, 0x3c
    rcx = t202;

    // 0x18016f527: mov rax, rdx
    rax = v6867;

    // 0x18016f52a: shr rax, cl
    rax = t203;

    // 0x18016f537: xor rax, r9
    rax = t204;

    // 0x18016f53a: imul rax, r8
    rax = t205;

    // 0x18016f53e: mov r10, qword ptr [rsp + 0x30]
    r10 = v6678;

    // 0x18016f543: xor rax, r10
    rax = t206;

    // 0x18016f546: shr rdx, cl
    rdx = t207;

    // 0x18016f549: xor rdx, r9
    rdx = t208;

    // 0x18016f54c: imul rdx, r8
    rdx = t209;

    // 0x18016f550: xor rdx, r10
    rdx = t210;

    // 0x18016f553: imul r14d, edx, 0x7d748d02
    r14 = t211;

    // 0x18016f55f: xor r14d, 0x56c8b4ab
    r14 = t212;

    // 0x18016f570: imul rcx, rdx
    rcx = t213;

    // 0x18016f57e: xor r8, rcx
    r8 = t214;

    // 0x18016f590: imul rcx, rdx
    rcx = t215;

    // 0x18016f59e: xor r8, rcx
    r8 = t216;

    // 0x18016f5b0: imul rcx, rdx
    rcx = t217;

    // 0x18016f5be: xor r15, r10
    r15 = t218;

    // 0x18016f5c1: xor r15, rcx
    r15 = t219;

    // 0x18016f5ce: imul rcx, rdx
    rcx = t220;

    // 0x18016f5dc: xor r12, rcx
    r12 = t221;

    // 0x18016f5e9: imul rcx, rax
    rcx = t222;

    // 0x18016f5f4: sub rsi, rcx
    rsi = t223;

    // 0x18016f601: imul rcx, rax
    rcx = t224;

    // 0x18016f60c: sub rbx, rcx
    rbx = t225;

    // 0x18016f60f: neg r14d
    r14 = t226;

    // 0x18016f612: mov r13, rdi
    r13 = v6844;

    // 0x18016f615: mov rcx, qword ptr [rdi + 0x10]
    rcx = 0x0;

    // 0x18016f619: mov rdx, qword ptr [rsp + 0x30]
    rdx = v6678;

    // 0x18016f61e: call rsi
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t227;
    *(uint8_t*)0x7fff001fee4e = t228;
    *(uint8_t*)0x7fff001fee4d = t229;
    *(uint8_t*)0x7fff001fee4c = t230;
    *(uint8_t*)0x7fff001fee4b = t231;
    *(uint8_t*)0x7fff001fee4a = t232;
    *(uint8_t*)0x7fff001fee49 = t233;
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
    *(uint8_t*)0x7fff001fee7f = t234;
    *(uint8_t*)0x7fff001fee7e = t235;
    *(uint8_t*)0x7fff001fee7d = t236;
    *(uint8_t*)0x7fff001fee7c = t237;
    *(uint8_t*)0x7fff001fee7b = t238;
    *(uint8_t*)0x7fff001fee7a = t239;
    *(uint8_t*)0x7fff001fee79 = t240;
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
    *(uint8_t*)0x7fff001fee27 = t241;
    *(uint8_t*)0x7fff001fee26 = t242;
    *(uint8_t*)0x7fff001fee25 = t243;
    *(uint8_t*)0x7fff001fee24 = t244;
    *(uint8_t*)0x7fff001fee23 = t245;
    *(uint8_t*)0x7fff001fee22 = t246;
    *(uint8_t*)0x7fff001fee21 = t247;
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
    *(uint8_t*)0x7fff001feebf = t248;
    *(uint8_t*)0x7fff001feebe = t249;
    *(uint8_t*)0x7fff001feebd = t250;
    *(uint8_t*)0x7fff001feebc = t251;
    *(uint8_t*)0x7fff001feebb = t252;
    *(uint8_t*)0x7fff001feeba = t253;
    *(uint8_t*)0x7fff001feeb9 = t254;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t255;
    *(uint8_t*)0x7fff001feec6 = t256;
    *(uint8_t*)0x7fff001feec5 = t257;
    *(uint8_t*)0x7fff001feec4 = t258;
    *(uint8_t*)0x7fff001feec3 = t259;
    *(uint8_t*)0x7fff001feec2 = t260;
    *(uint8_t*)0x7fff001feec1 = t261;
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
    *(uint8_t*)0x7fff001feee7 = t262;
    *(uint8_t*)0x7fff001feee6 = t263;
    *(uint8_t*)0x7fff001feee5 = t264;
    *(uint8_t*)0x7fff001feee4 = t265;
    *(uint8_t*)0x7fff001feee3 = t266;
    *(uint8_t*)0x7fff001feee2 = t267;
    *(uint8_t*)0x7fff001feee1 = t268;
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
    *(uint8_t*)0x7fff001feeff = t269;
    *(uint8_t*)0x7fff001feefe = t270;
    *(uint8_t*)0x7fff001feefd = t271;
    *(uint8_t*)0x7fff001feefc = t272;
    *(uint8_t*)0x7fff001feefb = t273;
    *(uint8_t*)0x7fff001feefa = t274;
    *(uint8_t*)0x7fff001feef9 = t275;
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
    *(uint8_t*)0x7fff001fef0f = t276;
    *(uint8_t*)0x7fff001fef0e = t277;
    *(uint8_t*)0x7fff001fef0d = t278;
    *(uint8_t*)0x7fff001fef0c = t279;
    *(uint8_t*)0x7fff001fef0b = t280;
    *(uint8_t*)0x7fff001fef0a = t281;
    *(uint8_t*)0x7fff001fef09 = t282;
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
    *(uint8_t*)0x7fff001fef37 = t283;
    *(uint8_t*)0x7fff001fef36 = t284;
    *(uint8_t*)0x7fff001fef35 = t285;
    *(uint8_t*)0x7fff001fef34 = t286;
    *(uint8_t*)0x7fff001fef33 = t287;
    *(uint8_t*)0x7fff001fef32 = t288;
    *(uint8_t*)0x7fff001fef31 = t289;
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
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t297;
    *(uint8_t*)0x7fff001fef7e = t298;
    *(uint8_t*)0x7fff001fef7d = t299;
    *(uint8_t*)0x7fff001fef7c = t300;
    *(uint8_t*)0x7fff001fef7b = t301;
    *(uint8_t*)0x7fff001fef7a = t302;
    *(uint8_t*)0x7fff001fef79 = t303;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t304;
    *(uint8_t*)0x7fff001fefbe = t305;
    *(uint8_t*)0x7fff001fefbd = t306;
    *(uint8_t*)0x7fff001fefbc = t307;
    *(uint8_t*)0x7fff001fefbb = t308;
    *(uint8_t*)0x7fff001fefba = t309;
    *(uint8_t*)0x7fff001fefb9 = t310;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c66fc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18086be3f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18086be4d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18086be62: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180dec3cd: push rbp
    *(uint8_t*)0x7fff001fee37 = t304;
    *(uint8_t*)0x7fff001fee36 = t305;
    *(uint8_t*)0x7fff001fee35 = t306;
    *(uint8_t*)0x7fff001fee34 = t307;
    *(uint8_t*)0x7fff001fee33 = t308;
    *(uint8_t*)0x7fff001fee32 = t309;
    *(uint8_t*)0x7fff001fee31 = t310;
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
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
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
    *(bytes<0>*)<sym> = 0xf54752c6ef639b55;

    // 0x180dec43f: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180dec44d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf54752c6ef639b56;

    // 0x180dec462: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x1f5a088d69ce3d3c;

    // 0x180dec46e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t318;
    *(uint8_t*)0x7fff001fedf6 = t319;
    *(uint8_t*)0x7fff001fedf5 = t320;
    *(uint8_t*)0x7fff001fedf4 = t321;
    *(uint8_t*)0x7fff001fedf3 = t322;
    *(uint8_t*)0x7fff001fedf2 = t323;
    *(uint8_t*)0x7fff001fedf1 = t324;
    *(uint64_t*)0x7fff001fedf0 = v2936;

    // 0x180dec47c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x1f5a088d69ce3d3b;

    // 0x180dec499: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t325;
    *(uint8_t*)0x7fff001fedc6 = t326;
    *(uint8_t*)0x7fff001fedc5 = t327;
    *(uint8_t*)0x7fff001fedc4 = t328;
    *(uint8_t*)0x7fff001fedc3 = t329;
    *(uint8_t*)0x7fff001fedc2 = t330;
    *(uint8_t*)0x7fff001fedc1 = t331;
    *(uint64_t*)0x7fff001fedc0 = v2986;

    // 0x180dec4a5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t332;
    *(uint8_t*)0x7fff001fedee = t333;
    *(uint8_t*)0x7fff001feded = t334;
    *(uint8_t*)0x7fff001fedec = t335;
    *(uint8_t*)0x7fff001fedeb = t336;
    *(uint8_t*)0x7fff001fedea = t337;
    *(uint8_t*)0x7fff001fede9 = t338;
    *(uint64_t*)0x7fff001fede8 = v2999;

    // 0x180dec4b9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v3014;

    // 0x180dec4c5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3027;

    // 0x180dec4d9: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t346;
    *(uint8_t*)0x7fff001fed9e = t347;
    *(uint8_t*)0x7fff001fed9d = t348;
    *(uint8_t*)0x7fff001fed9c = t349;
    *(uint8_t*)0x7fff001fed9b = t350;
    *(uint8_t*)0x7fff001fed9a = t351;
    *(uint8_t*)0x7fff001fed99 = t352;
    *(uint64_t*)0x7fff001fed98 = v3042;

    // 0x180dec4e8: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0xda;
    *(uint8_t*)0x7fff001fede6 = 0x5d;
    *(uint8_t*)0x7fff001fede5 = 0x5d;
    *(uint8_t*)0x7fff001fede4 = 0x92;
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
    *(bytes<0>*)<sym> = t353;

    // 0x180dec683: and eax, ebx
    *(bytes<0>*)<sym> = t354;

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
    *(uint8_t*)0x7fff001fee2f = 0xae;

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
    *(bytes<0>*)<sym> = 0xb0bba031568052b6;

    // 0x180dec995: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x6e;
    *(uint8_t*)0x7fff001fedae = 0xb2;
    *(uint8_t*)0x7fff001fedad = 0xb0;
    *(uint8_t*)0x7fff001fedac = 0xfc;
    *(uint8_t*)0x7fff001fedab = 0x8d;
    *(uint8_t*)0x7fff001fedaa = 0xbd;
    *(uint8_t*)0x7fff001feda9 = 0x93;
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
    *(bytes<0>*)<sym> = t355;

    // 0x180decaf5: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t356;
    *(uint8_t*)0x7fff001fee1e = t357;
    *(uint8_t*)0x7fff001fee1d = t358;
    *(uint8_t*)0x7fff001fee1c = t359;
    *(uint8_t*)0x7fff001fee1b = t360;
    *(uint8_t*)0x7fff001fee1a = t361;
    *(uint8_t*)0x7fff001fee19 = t362;
    *(uint64_t*)0x7fff001fee18 = v4934;

    // 0x180decb33: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t363;
    *(uint8_t*)0x7fff001fed7e = t364;
    *(uint8_t*)0x7fff001fed7d = t365;
    *(uint8_t*)0x7fff001fed7c = t366;
    *(uint8_t*)0x7fff001fed7b = t367;
    *(uint8_t*)0x7fff001fed7a = t368;
    *(uint8_t*)0x7fff001fed79 = t369;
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
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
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
    *(uint8_t*)0x7fff001fedd7 = t370;
    *(uint8_t*)0x7fff001fedd6 = t371;
    *(uint8_t*)0x7fff001fedd5 = t372;
    *(uint8_t*)0x7fff001fedd4 = t373;
    *(uint8_t*)0x7fff001fedd3 = t374;
    *(uint8_t*)0x7fff001fedd2 = t375;
    *(uint8_t*)0x7fff001fedd1 = t376;
    *(uint64_t*)0x7fff001fedd0 = v5282;

    // 0x180decc25: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t377;
    *(uint8_t*)0x7fff001fedc6 = t378;
    *(uint8_t*)0x7fff001fedc5 = t379;
    *(uint8_t*)0x7fff001fedc4 = t380;
    *(uint8_t*)0x7fff001fedc3 = t381;
    *(uint8_t*)0x7fff001fedc2 = t382;
    *(uint8_t*)0x7fff001fedc1 = t383;
    *(uint64_t*)0x7fff001fedc0 = v5343;

    // 0x180decc3d: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t384;
    *(uint8_t*)0x7fff001fedee = t385;
    *(uint8_t*)0x7fff001feded = t386;
    *(uint8_t*)0x7fff001fedec = t387;
    *(uint8_t*)0x7fff001fedeb = t388;
    *(uint8_t*)0x7fff001fedea = t389;
    *(uint8_t*)0x7fff001fede9 = t390;
    *(uint64_t*)0x7fff001fede8 = v5390;

    // 0x180decc6f: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t391;

    // 0x180decc82: and ecx, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x180decc85: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint32_t*)0x7fff001fede0 = v5481;

    // 0x180decc88: and r9d, r13d
    *(bytes<0>*)<sym> = t392;

    // 0x180decc8b: and edi, 0x3ffffff
    *(bytes<0>*)<sym> = t396;

    // 0x180decca6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t397;
    *(uint8_t*)0x7fff001fedfe = t398;
    *(uint8_t*)0x7fff001fedfd = t399;
    *(uint8_t*)0x7fff001fedfc = t400;
    *(uint8_t*)0x7fff001fedfb = t401;
    *(uint8_t*)0x7fff001fedfa = t402;
    *(uint8_t*)0x7fff001fedf9 = t403;
    *(uint64_t*)0x7fff001fedf8 = v5525;

    // 0x180decccb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t404;
    *(uint8_t*)0x7fff001fee16 = t405;
    *(uint8_t*)0x7fff001fee15 = t406;
    *(uint8_t*)0x7fff001fee14 = t407;
    *(uint8_t*)0x7fff001fee13 = t408;
    *(uint8_t*)0x7fff001fee12 = t409;
    *(uint8_t*)0x7fff001fee11 = t410;
    *(uint64_t*)0x7fff001fee10 = v5571;

    // 0x180deccda: mov edx, ebx
    *(bytes<0>*)<sym> = t411;

    // 0x180deccdc: and edx, eax
    *(bytes<0>*)<sym> = t412;

    // 0x180deccde: add edx, edx
    *(bytes<0>*)<sym> = t413;

    // 0x180decce0: lea ecx, [rbx + rax]
    *(bytes<0>*)<sym> = t414;

    // 0x180decce3: and ecx, r13d
    *(bytes<0>*)<sym> = t415;

    // 0x180decce6: neg edx
    *(bytes<0>*)<sym> = t416;

    // 0x180decce8: add edx, ebx
    *(bytes<0>*)<sym> = t417;

    // 0x180deccea: add edx, 0x3e690e
    *(bytes<0>*)<sym> = t418;

    // 0x180deccf0: and edx, r13d
    *(bytes<0>*)<sym> = t419;

    // 0x180deccfe: and ebx, 0x3ad0aac
    *(bytes<0>*)<sym> = t420;

    // 0x180decd07: cmp ecx, eax
    *(bytes<0>*)<sym> = t421;

    // 0x180decd0d: mov dword ptr [rbp - 0x30], r15d
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t422;

    // 0x180decd13: cmp edx, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x180decd18: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t424;

    // 0x180decd1b: add r8d, r15d
    *(bytes<0>*)<sym> = t425;

    // 0x180decd23: add ecx, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x180decd29: and r15d, r13d
    *(bytes<0>*)<sym> = t427;

    // 0x180decd2c: mov dword ptr [rbp - 0x28], r15d
    *(uint8_t*)0x7fff001fee0b = t428;
    *(uint8_t*)0x7fff001fee0a = t429;
    *(uint8_t*)0x7fff001fee09 = t430;
    *(uint32_t*)0x7fff001fee08 = v5760;

    // 0x180decd30: sub ecx, ebx
    *(bytes<0>*)<sym> = t431;

    // 0x180decd32: sub ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x180decd34: and r13d, ecx
    *(bytes<0>*)<sym> = t433;

    // 0x180decd3e: imul ecx, edi, 0x6bd
    *(bytes<0>*)<sym> = t434;

    // 0x180decd44: imul edi, r9d, 0x341f75b
    *(bytes<0>*)<sym> = t435;

    // 0x180decd4b: add ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x180decd51: add esi, ecx
    *(bytes<0>*)<sym> = t437;

    // 0x180decd57: add r14d, esi
    *(bytes<0>*)<sym> = t438;

    // 0x180decd60: cmp qword ptr [rbp - 0x38], r15
    *(bytes<0>*)<sym> = t439;

    // 0x180decd8a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180decd90: mov esi, eax
    *(bytes<0>*)<sym> = t440;

    // 0x180decd98: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180decd9f: cmp r12d, r11d
    *(bytes<0>*)<sym> = v5481;

    // 0x180decda6: add eax, edi
    *(bytes<0>*)<sym> = t441;

    // 0x180decdaa: imul esi, eax, 0x455465
    *(bytes<0>*)<sym> = t442;

    // 0x180decdb0: add esi, r14d
    *(bytes<0>*)<sym> = t443;

    // 0x180decdb3: cmp r10, r15
    *(bytes<0>*)<sym> = t444;

    // 0x180decdb6: adc ecx, esi
    *(bytes<0>*)<sym> = t445;

    // 0x180decdba: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t446;

    // 0x180decdc5: and edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t447;

    // 0x180decdd3: cmp r8d, eax
    *(bytes<0>*)<sym> = t448;

    // 0x180decdda: or esi, edi
    *(bytes<0>*)<sym> = t449;

    // 0x180decde0: lea edi, [r10 + rcx*2]
    *(bytes<0>*)<sym> = t450;

    // 0x180decde4: and edi, 0x8dd
    *(bytes<0>*)<sym> = t451;

    // 0x180decdec: cmp r13d, r8d
    *(bytes<0>*)<sym> = t452;

    // 0x180decdf2: mov r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t424;

    // 0x180decdf6: or ebx, r9d
    *(bytes<0>*)<sym> = t453;

    // 0x180decdf9: neg ebx
    *(bytes<0>*)<sym> = t454;

    // 0x180decdfe: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = t455;

    // 0x180dece08: and r8d, r9d
    *(bytes<0>*)<sym> = t456;

    // 0x180dece0b: or r8d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x180dece0e: add r8d, edi
    *(bytes<0>*)<sym> = t458;

    // 0x180dece11: add esi, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x180dece13: sub esi, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x180dece23: add esi, 0x46e
    *(bytes<0>*)<sym> = t461;

    // 0x180dece54: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t462;
    *(uint8_t*)0x7fff001fee46 = t463;
    *(uint8_t*)0x7fff001fee45 = t464;
    *(uint8_t*)0x7fff001fee44 = t465;
    *(uint8_t*)0x7fff001fee43 = t466;
    *(uint8_t*)0x7fff001fee42 = t467;
    *(uint8_t*)0x7fff001fee41 = t468;
    *(uint64_t*)0x7fff001fee40 = v6264;

    // 0x180dece5c: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6277;

    // 0x180dece65: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t469;
    *(uint8_t*)0x7fff001feebe = t470;
    *(uint8_t*)0x7fff001feebd = t471;
    *(uint8_t*)0x7fff001feebc = t472;
    *(uint8_t*)0x7fff001feebb = t473;
    *(uint8_t*)0x7fff001feeba = t474;
    *(uint8_t*)0x7fff001feeb9 = t475;
    *(uint64_t*)0x7fff001feeb8 = v6290;

    // 0x180dece6e: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t476;
    *(uint8_t*)0x7fff001feec6 = t477;
    *(uint8_t*)0x7fff001feec5 = t478;
    *(uint8_t*)0x7fff001feec4 = t479;
    *(uint8_t*)0x7fff001feec3 = t480;
    *(uint8_t*)0x7fff001feec2 = t481;
    *(uint8_t*)0x7fff001feec1 = t482;
    *(uint64_t*)0x7fff001feec0 = v6303;

    // 0x180dece7a: mov qword ptr [r12 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t483;
    *(uint8_t*)0x7fff001feee6 = t484;
    *(uint8_t*)0x7fff001feee5 = t485;
    *(uint8_t*)0x7fff001feee4 = t486;
    *(uint8_t*)0x7fff001feee3 = t487;
    *(uint8_t*)0x7fff001feee2 = t488;
    *(uint8_t*)0x7fff001feee1 = t489;
    *(uint64_t*)0x7fff001feee0 = v6316;

    // 0x180decea1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v6370;

    // 0x180decec7: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6400;

    // 0x180decf06: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6455;

    // 0x1803d4e7a: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d4e7f;

    // 0x1803d4e87: call 0x18016f4f0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d4e8c;

    // 0x18016f4f0: push r15
    *(uint8_t*)0x7fff001feff7 = t497;
    *(uint8_t*)0x7fff001feff6 = t498;
    *(uint8_t*)0x7fff001feff5 = t499;
    *(uint8_t*)0x7fff001feff4 = t500;
    *(uint8_t*)0x7fff001feff3 = t501;
    *(uint8_t*)0x7fff001feff2 = t502;
    *(uint8_t*)0x7fff001feff1 = t503;
    *(uint64_t*)0x7fff001feff0 = v6684;

    // 0x18016f4f2: push r14
    *(uint8_t*)0x7fff001fefef = t504;
    *(uint8_t*)0x7fff001fefee = t505;
    *(uint8_t*)0x7fff001fefed = t506;
    *(uint8_t*)0x7fff001fefec = t507;
    *(uint8_t*)0x7fff001fefeb = t508;
    *(uint8_t*)0x7fff001fefea = t509;
    *(uint8_t*)0x7fff001fefe9 = t510;
    *(uint64_t*)0x7fff001fefe8 = v6688;

    // 0x18016f4f4: push r13
    *(uint8_t*)0x7fff001fefe7 = t511;
    *(uint8_t*)0x7fff001fefe6 = t512;
    *(uint8_t*)0x7fff001fefe5 = t513;
    *(uint8_t*)0x7fff001fefe4 = t514;
    *(uint8_t*)0x7fff001fefe3 = t515;
    *(uint8_t*)0x7fff001fefe2 = t516;
    *(uint8_t*)0x7fff001fefe1 = t517;
    *(uint64_t*)0x7fff001fefe0 = v6708;

    // 0x18016f4f6: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6698;

    // 0x18016f4f8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t518;
    *(uint8_t*)0x7fff001fefd6 = t519;
    *(uint8_t*)0x7fff001fefd5 = t520;
    *(uint8_t*)0x7fff001fefd4 = t521;
    *(uint8_t*)0x7fff001fefd3 = t522;
    *(uint8_t*)0x7fff001fefd2 = t523;
    *(uint8_t*)0x7fff001fefd1 = t524;
    *(uint64_t*)0x7fff001fefd0 = v6704;

    // 0x18016f4f9: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v6662;

    // 0x18016f4fa: push rbp
    *(uint8_t*)0x7fff001fefc7 = t525;
    *(uint8_t*)0x7fff001fefc6 = t526;
    *(uint8_t*)0x7fff001fefc5 = t527;
    *(uint8_t*)0x7fff001fefc4 = t528;
    *(uint8_t*)0x7fff001fefc3 = t529;
    *(uint8_t*)0x7fff001fefc2 = t530;
    *(uint8_t*)0x7fff001fefc1 = t531;
    *(uint64_t*)0x7fff001fefc0 = v6718;

    // 0x18016f4fb: push rbx
    *(uint8_t*)0x7fff001fefbf = t532;
    *(uint8_t*)0x7fff001fefbe = t533;
    *(uint8_t*)0x7fff001fefbd = t534;
    *(uint8_t*)0x7fff001fefbc = t535;
    *(uint8_t*)0x7fff001fefbb = t536;
    *(uint8_t*)0x7fff001fefba = t537;
    *(uint8_t*)0x7fff001fefb9 = t538;
    *(uint64_t*)0x7fff001fefb8 = v6696;

    // 0x18016f50d: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefa7 = t539;
    *(uint8_t*)0x7fff001fefa6 = t540;
    *(uint8_t*)0x7fff001fefa5 = t541;
    *(uint8_t*)0x7fff001fefa4 = t542;
    *(uint8_t*)0x7fff001fefa3 = t543;
    *(uint8_t*)0x7fff001fefa2 = t544;
    *(uint8_t*)0x7fff001fefa1 = t545;
    *(uint64_t*)0x7fff001fefa0 = v6678;

    // 0x18016f52d: cmp byte ptr [rdi + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18016f553: imul r14d, edx, 0x7d748d02
    *(bytes<0>*)<sym> = t546;

    // 0x18016f55a: mov dword ptr [rsp + 0x2c], r14d
    *(uint8_t*)0x7fff001fef9f = t547;
    *(uint8_t*)0x7fff001fef9e = t548;
    *(uint8_t*)0x7fff001fef9d = t549;
    *(uint8_t*)0x7fff001fef9c = t550;
    *(uint32_t*)0x7fff001fef9c = v6946;

    // 0x18016f55f: xor r14d, 0x56c8b4ab
    *(bytes<0>*)<sym> = t551;

    // 0x18016f581: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fefb7 = t552;
    *(uint8_t*)0x7fff001fefb6 = t553;
    *(uint8_t*)0x7fff001fefb5 = t554;
    *(uint8_t*)0x7fff001fefb4 = t555;
    *(uint8_t*)0x7fff001fefb3 = t556;
    *(uint8_t*)0x7fff001fefb2 = t557;
    *(uint8_t*)0x7fff001fefb1 = t558;
    *(uint64_t*)0x7fff001fefb0 = v6974;

    // 0x18016f5a1: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fefaf = t559;
    *(uint8_t*)0x7fff001fefae = t560;
    *(uint8_t*)0x7fff001fefad = t561;
    *(uint8_t*)0x7fff001fefac = t562;
    *(uint8_t*)0x7fff001fefab = t563;
    *(uint8_t*)0x7fff001fefaa = t564;
    *(uint8_t*)0x7fff001fefa9 = t565;
    *(uint64_t*)0x7fff001fefa8 = v7000;

    // 0x18016f60f: neg r14d
    *(bytes<0>*)<sym> = t566;

    // 0x18016f61e: call rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x16;
    *(uint8_t*)0x7fff001fef69 = 0xf6;
    *(uint64_t*)0x7fff001fef68 = 0x18016f620;

    // 0x97cb0e9add6b34b2: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t567;
    *(uint8_t*)0x17f6fd5230cfde5f = t567;

    // 0x97cb0e9add6b34b4: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t568;
    *(uint8_t*)0x17f6fd5230cfde5f = t568;

    // 0x97cb0e9add6b34b6: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t569;
    *(uint8_t*)0x17f6fd5230cfde5f = t569;

    // 0x97cb0e9add6b34b8: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t570;
    *(uint8_t*)0x17f6fd5230cfde5f = t570;

    // 0x97cb0e9add6b34ba: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t571;
    *(uint8_t*)0x17f6fd5230cfde5f = t571;

    // 0x97cb0e9add6b34bc: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t572;
    *(uint8_t*)0x17f6fd5230cfde5f = t572;

    // 0x97cb0e9add6b34be: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t573;
    *(uint8_t*)0x17f6fd5230cfde5f = t573;

    // 0x97cb0e9add6b34c0: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t574;
    *(uint8_t*)0x17f6fd5230cfde5f = t574;

    // 0x97cb0e9add6b34c2: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t575;
    *(uint8_t*)0x17f6fd5230cfde5f = t575;

    // 0x97cb0e9add6b34c4: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t576;
    *(uint8_t*)0x17f6fd5230cfde5f = t576;

    // 0x97cb0e9add6b34c6: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t577;
    *(uint8_t*)0x17f6fd5230cfde5f = t577;

    // 0x97cb0e9add6b34c8: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t578;
    *(uint8_t*)0x17f6fd5230cfde5f = t578;

    // 0x97cb0e9add6b34ca: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t579;
    *(uint8_t*)0x17f6fd5230cfde5f = t579;

    // 0x97cb0e9add6b34cc: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t580;
    *(uint8_t*)0x17f6fd5230cfde5f = t580;

    // 0x97cb0e9add6b34ce: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t581;
    *(uint8_t*)0x17f6fd5230cfde5f = t581;

    // 0x97cb0e9add6b34d0: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t582;
    *(uint8_t*)0x17f6fd5230cfde5f = t582;

    // 0x97cb0e9add6b34d2: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t583;
    *(uint8_t*)0x17f6fd5230cfde5f = t583;

    // 0x97cb0e9add6b34d4: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t584;
    *(uint8_t*)0x17f6fd5230cfde5f = t584;

    // 0x97cb0e9add6b34d6: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t585;
    *(uint8_t*)0x17f6fd5230cfde5f = t585;

    // 0x97cb0e9add6b34d8: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t586;
    *(uint8_t*)0x17f6fd5230cfde5f = t586;

    // 0x97cb0e9add6b34da: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t587;
    *(uint8_t*)0x17f6fd5230cfde5f = t587;

    // 0x97cb0e9add6b34dc: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t588;
    *(uint8_t*)0x17f6fd5230cfde5f = t588;

    // 0x97cb0e9add6b34de: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t589;
    *(uint8_t*)0x17f6fd5230cfde5f = t589;

    // 0x97cb0e9add6b34e0: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t590;
    *(uint8_t*)0x17f6fd5230cfde5f = t590;

    // 0x97cb0e9add6b34e2: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t591;
    *(uint8_t*)0x17f6fd5230cfde5f = t591;

    // 0x97cb0e9add6b34e4: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t592;
    *(uint8_t*)0x17f6fd5230cfde5f = t592;

    // 0x97cb0e9add6b34e6: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t593;
    *(uint8_t*)0x17f6fd5230cfde5f = t593;

    // 0x97cb0e9add6b34e8: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t594;
    *(uint8_t*)0x17f6fd5230cfde5f = t594;

    // 0x97cb0e9add6b34ea: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t595;
    *(uint8_t*)0x17f6fd5230cfde5f = t595;

    // 0x97cb0e9add6b34ec: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t596;
    *(uint8_t*)0x17f6fd5230cfde5f = t596;

    // 0x97cb0e9add6b34ee: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t597;
    *(uint8_t*)0x17f6fd5230cfde5f = t597;

    // 0x97cb0e9add6b34f0: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t598;
    *(uint8_t*)0x17f6fd5230cfde5f = t598;

    // 0x97cb0e9add6b34f2: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t599;
    *(uint8_t*)0x17f6fd5230cfde5f = t599;

    // 0x97cb0e9add6b34f4: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t600;
    *(uint8_t*)0x17f6fd5230cfde5f = t600;

    // 0x97cb0e9add6b34f6: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t601;
    *(uint8_t*)0x17f6fd5230cfde5f = t601;

    // 0x97cb0e9add6b34f8: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t602;
    *(uint8_t*)0x17f6fd5230cfde5f = t602;

    // 0x97cb0e9add6b34fa: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t603;
    *(uint8_t*)0x17f6fd5230cfde5f = t603;

    // 0x97cb0e9add6b34fc: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t604;
    *(uint8_t*)0x17f6fd5230cfde5f = t604;

    // 0x97cb0e9add6b34fe: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t605;
    *(uint8_t*)0x17f6fd5230cfde5f = t605;

    // 0x97cb0e9add6b3500: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t606;
    *(uint8_t*)0x17f6fd5230cfde5f = t606;

    // 0x97cb0e9add6b3502: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t607;
    *(uint8_t*)0x17f6fd5230cfde5f = t607;

    // 0x97cb0e9add6b3504: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t608;
    *(uint8_t*)0x17f6fd5230cfde5f = t608;

    // 0x97cb0e9add6b3506: add byte ptr [rax], al
    *(uint8_t*)0x17f6fd5230cfde5f = t609;
    *(uint8_t*)0x17f6fd5230cfde5f = t609;
```
