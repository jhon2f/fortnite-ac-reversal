# Devirtualized pseudocode — chain driver_14039fb3c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039fb3c` |
| seed | `0x9d054edeb38c8483` |
| insns_emulated | `3413` |
| expected_insns | `945` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cedbe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 928 |
| raw mem_writes | 5835 |
| stmts after lifting | 2099 |
| constant-only writes before fold | 1045 |
| constant-only writes after fold  | 1045 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 503 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.39 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cedc0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2811)
    t2 = zext<?>(v2814)
    t3 = zext<?>(v2829)
    t4 = zext<?>(v2832)
    t5 = (v2840 >> 0x18)
    t6 = zext<?>(v2849)
    t7 = zext<?>(v2852)
    t8 = concat(0x0, ((v2876 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2884)
   t10 = (v2887 << 0x18)
   t11 = (v2833 | v2889)
   t12 = (v2903 >> 0x30)
   t13 = concat(0x0, ((v2924 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2928)
   t15 = zext<?>(v2936)
   t16 = (v2937 << 0x30)
   t17 = (v2896 & v2952)
   t18 = (v2954 | v2945)
   t19 = (v3007 - v2961)
   t20 = zext<?>(v3085)
   t21 = zext<?>(v3088)
   t22 = zext<?>(v3103)
   t23 = zext<?>(v3106)
   t24 = (v3125 >> 0x1a)
   t25 = zext<?>(v3134)
   t26 = zext<?>(v3150)
   t27 = concat(0x0, ((v3174 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3182)
   t29 = (v3185 << 0x1a)
   t30 = (v3107 | v3187)
   t31 = (v3201 >> 0x34)
   t32 = concat(0x0, ((v3233 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3237)
   t34 = zext<?>(v3245)
   t35 = (v3246 << 0x34)
   t36 = (v3194 & v3261)
   t37 = (v3263 | v3254)
   t38 = (v3270 - v2961)
   t39 = (v2961 + v3019)
   t40 = (v3277 - v3019)
   t41 = (v3285 + v3301)
   t42 = (v3009 - v3019)
   t43 = (v3365 - v3301)
   t44 = (v3392 ^ v2059)
   t45 = zext<?>(v3422)
   t46 = zext<?>(v3427)
   t47 = zext<?>(v3443)
   t48 = zext<?>(v3446)
   t49 = (v3447 << 0x18)
   t50 = (v3428 | v3457)
   t51 = zext<?>(v3471)
   t52 = zext<?>(v3489)
   t53 = concat(extract<63:16>(v3490), (extract<15:0>(v2905) + zext<?>(v3483)))
   t54 = zext<?>(v3501)
   t55 = (v3502 << 0x30)
   t56 = (v3464 & v3511)
   t57 = (v3513 | v3504)
   t58 = (v3527 - v3520)
   t59 = zext<?>(v3545)
   t60 = zext<?>(v3552)
   t61 = zext<?>(v3570)
   t62 = (v3571 << 0x1a)
   t63 = (v3553 | v3581)
   t64 = zext<?>(v3595)
   t65 = zext<?>(v3613)
   t66 = concat(extract<63:16>(v3614), (extract<15:0>(v3611) + zext<?>(v3605)))
   t67 = zext<?>(v3625)
   t68 = (v3626 << 0x34)
   t69 = (v3588 & v3635)
   t70 = (v3637 | v3628)
   t71 = (v3644 - v3520)
   t72 = (v3520 + v3541)
   t73 = (v3651 - v3541)
   t74 = (v3529 - v3541)
   t75 = (v3659 + v3683)
   t76 = (v3675 - v3683)
   t77 = zext<?>(v3707)
   t78 = zext<?>(v3712)
   t79 = zext<?>(v3728)
   t80 = (v3729 << 0x18)
   t81 = (v3713 | v3739)
   t82 = zext<?>(v3753)
   t83 = concat(extract<63:16>(v2905), (extract<15:0>(v2905) + zext<?>(v3763)))
   t84 = zext<?>(v3778)
   t85 = (v3779 << 0x30)
   t86 = (v3746 & v3788)
   t87 = (v3790 | v3781)
   t88 = (v3804 - v3797)
   t89 = zext<?>(v3820)
   t90 = zext<?>(v3825)
   t91 = zext<?>(v3843)
   t92 = (v3844 << 0x1a)
   t93 = (v3826 | v3854)
   t94 = zext<?>(v3868)
   t95 = zext<?>(v3884)
   t96 = concat(extract<63:16>(v3885), (extract<15:0>(v3611) + zext<?>(v3878)))
   t97 = zext<?>(v4019)
   t98 = (v4020 << 0x34)
   t99 = (v3861 & v4029)
  t100 = (v4031 | v4022)
  t101 = (v4038 - v3797)
  t102 = (v3797 + v3816)
  t103 = (v4045 - v3816)
  t104 = (v3806 - v3816)
  t105 = (v4053 + v4079)
  t106 = (v4069 - v4079)
  t107 = zext<?>(v4375)
  t108 = zext<?>(v4378)
  t109 = concat(0x0, ((v4452 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4462)
  t111 = (v4471 << 0x1a)
  t112 = (v4379 | v4475)
  t113 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v4505)
  t115 = zext<?>(v4513)
  t116 = (v4482 & v4029)
  t117 = (v4514 << 0x34)
  t118 = (v4522 + v4540)
  t119 = (v4548 - v4436)
  t120 = (v4556 + v4529)
  t121 = (v4436 + v4574)
  t122 = (v4580 - v4589)
  t123 = (v4599 + v4591)
  t124 = (v4619 - v4574)
  t125 = (v4589 + v4538)
  t126 = (v4627 - v4643)
  t127 = (v4635 + v4643)
  t128 = (v4795 ^ v4793)
  t129 = (v4797 * v4793)
  t130 = (v4808 >> 0x3c)
  t131 = (v4817 >> 0x20)
  t132 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
  t133 = (v4835 ^ v4833)
  t134 = (v4837 * v4833)
  t135 = (v4848 >> 0x3c)
  t136 = (v4857 >> 0x20)
  t137 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
  t138 = (v4826 ^ v4804)
  t139 = (v4873 * v4793)
  t140 = (v4866 ^ v4844)
  t141 = (v4884 * v4833)
  t142 = (v4880 ^ v4891)
  t143 = (v4902 + v4895)
  t144 = (v4914 ^ v4912)
  t145 = (v4916 * v4912)
  t146 = (v4927 >> 0x3c)
  t147 = (v4936 >> 0x20)
  t148 = (v4938 >> (zext<64>(extract<7:0>(v4929)) & 0x3f))
  t149 = (v4945 ^ v4923)
  t150 = (v4952 * v4912)
  t151 = (v4959 ^ v4891)
  t152 = (v4970 ^ v4963)
  t153 = (v4981 ^ v4979)
  t154 = (v4983 * v4979)
  t155 = (v4994 >> 0x3c)
  t156 = (v5003 >> 0x20)
  t157 = (v5005 >> (zext<64>(extract<7:0>(v4996)) & 0x3f))
  t158 = (v5012 ^ v4990)
  t159 = (v5019 * v4979)
  t160 = (v5026 ^ v4891)
  t161 = (v5037 ^ v5030)
  t162 = (v5039 | v4972)
  t163 = concat(0x0, ((v5058 == 1) ? 0x1 : 0x0))
  t164 = (v5064 ^ v5062)
  t165 = (v5066 * v5062)
  t166 = (v5077 >> 0x3c)
  t167 = (v5086 >> 0x20)
  t168 = (v5088 >> (zext<64>(extract<7:0>(v5079)) & 0x3f))
  t169 = (v5095 ^ v5073)
  t170 = (v5115 * v5062)
  t171 = (v5122 ^ v4891)
  t172 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v5194)
  t174 = (v4904 * v5195)
  t175 = (v5427 - v5384)
  t176 = (v5437 + v5384)
  t177 = (v5655 - v5647)
  t178 = (v5665 + v5657)
  t179 = (v5677 ^ v5675)
  t180 = (v5679 * v5675)
  t181 = (v5690 >> 0x3c)
  t182 = (v5699 >> 0x20)
  t183 = (v5701 >> (zext<64>(extract<7:0>(v5692)) & 0x3f))
  t184 = (v5708 ^ v5686)
  t185 = (v5727 * v5675)
  t186 = (v5740 ^ v5738)
  t187 = (v5742 * v5738)
  t188 = (v5753 >> 0x3c)
  t189 = (v5762 >> 0x20)
  t190 = (v5764 >> (zext<64>(extract<7:0>(v5755)) & 0x3f))
  t191 = (v5771 ^ v5749)
  t192 = (v5778 * v5738)
  t193 = (v5734 ^ v5785)
  t194 = (v5798 ^ v5796)
  t195 = (v5800 * v5796)
  t196 = (v5811 >> 0x3c)
  t197 = (v5820 >> 0x20)
  t198 = (v5822 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
  t199 = (v5836 ^ v5789)
  t200 = (v5829 ^ v5807)
  t201 = (v5845 * v5796)
  t202 = (v5852 ^ v5785)
  t203 = (v5863 ^ v5856)
  t204 = (v5865 | v5838)
  t205 = (v5881 ^ v5879)
  t206 = (v5883 * v5879)
  t207 = (v5894 >> 0x3c)
  t208 = (v5903 >> 0x20)
  t209 = (v5905 >> (zext<64>(extract<7:0>(v5896)) & 0x3f))
  t210 = (v5912 ^ v5890)
  t211 = (v5919 * v5879)
  t212 = (v5926 ^ v5785)
  t213 = (v5937 ^ v5930)
  t214 = (v5959 - v5719)
  t215 = (v5939 | v5872)
  t216 = concat(0x0, ((v5998 == 1) ? 0x1 : 0x0))
  t217 = (v3548 ^ v6004)
  t218 = (v6006 * v6004)
  t219 = (v6017 >> 0x3c)
  t220 = (v6026 >> 0x20)
  t221 = (v6028 >> (zext<64>(extract<7:0>(v6019)) & 0x3f))
  t222 = zext<?>(v6042)
  t223 = (v6035 ^ v6013)
  t224 = (v6063 * v6004)
  t225 = (v6070 ^ v5785)
  t226 = (v6074 - v5719)
  t227 = (v6081 - v5982)
  t228 = (v6097 + v6089)
  t229 = (v6099 * v6050)
  t230 = (v5982 + v6294)
  t231 = (v6309 + v5719)
  t232 = (v6319 - v6311)
  t233 = (v6488 - v5719)
  t234 = (v6495 - v5982)
  t235 = (v6503 - v6294)
  t236 = (v6527 + v6519)
  t237 = (v6311 + v3897)
  t238 = (v6553 + v6545)
  t239 = (v6584 - v6582)
  t240 = (v6596 | v5195)
  t241 = (v6621 * v6586)
  t242 = (v6627 - v6629)
  t243 = (v6629 - v6582)
  t244 = (v6582 + v6623)
  t245 = (v6662 - v6623)
  t246 = (v6586 - v6623)
  t247 = (v6670 + v6696)
  t248 = (v6686 - v6696)
  t249 = (v6708 * v6718)
  t250 = (v6725 + v6700)
  t251 = (v6614 * v6741)
  t252 = (v6739 + v6749)
  t253 = (v6761 - v6749)
  t254 = (v6741 - v6749)
  t255 = (v6753 + v6779)
  t256 = (v6771 - v6779)
  t257 = (v6791 * v6718)
  t258 = (v6799 + v6783)
  t259 = (v7086 & 0xffffffffffffff00)
  t260 = (v7111 * v7095)
  t261 = concat(extract<63:8>(v6843), 0x1)
  t262 = concat(extract<63:8>(v6843), 0x0)
  t263 = (v7210 | v6718)
  t264 = (v7224 * v7095)
  t265 = (v7226 + v7084)
  t266 = (v7230 * v7217)
  t267 = (v7238 + v7113)
  t268 = (v7270 - v7263)
  t269 = (v7280 + v7272)
  t270 = (v7308 * v7282)
  t271 = (v7321 + v7315)
  t272 = (v7391 * v7393)
  t273 = (v7399 * v7393)
  t274 = (v7405 + v7401)
  t275 = (v7401 - v7415)
  t276 = (v7427 + v7419)
  t277 = (v7419 - v7437)
  t278 = (v7449 + v7441)
  t279 = (v7451 * v7299)
  t280 = (v7441 - v7459)
  t281 = (v7471 + v7463)
  t282 = (v7395 + v3949)
  t283 = (v7485 + v7415)
  t284 = (v7493 + v7437)
  t285 = (v7501 + v7459)
  t286 = (v7525 + v7517)
  t287 = (v7527 + v6567)
  t288 = (v7697 * v7695)
  t289 = (v7703 >> 0x20)
  t290 = (v7712 >> 0x3c)
  t291 = (v7705 >> (zext<64>(extract<7:0>(v7714)) & 0x3f))
  t292 = (v7721 ^ v7699)
  t293 = (v7728 * v7695)
  t294 = (v7735 ^ v7693)
  t295 = (v7746 * v7739)
  t296 = (v7752 ^ v7693)
  t297 = (v7754 ^ v7748)
  t298 = (v7768 * v7739)
  t299 = (v7774 ^ v7770)
  t300 = (v7783 * v7739)
  t301 = (v7789 - v7785)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v2403)
  t366 = extract<55:48>(v2403)
  t367 = extract<47:40>(v2403)
  t368 = extract<39:32>(v2403)
  t369 = extract<31:24>(v2403)
  t370 = extract<23:16>(v2403)
  t371 = extract<15:8>(v2403)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<31:0>(v2805)
  t387 = (v2811 & 0xffffff)
  t388 = extract<31:24>(v2814)
  t389 = extract<23:16>(v2814)
  t390 = extract<15:8>(v2814)
  t391 = extract<31:0>((0x48 + v2805))
  t392 = (v2829 & 0xffffff)
  t393 = extract<31:0>(v2842)
  t394 = (v2849 & 0xffffff)
  t395 = extract<31:24>(v2852)
  t396 = extract<23:16>(v2852)
  t397 = extract<15:8>(v2852)
  t398 = (v2832 - 0x48)
  t399 = extract<31:0>((v2882 + v2842))
  t400 = (v2884 & 0xffffff)
  t401 = (extract<31:0>(v2926) & extract<31:0>(v2882))
  t402 = (v2928 + extract<31:0>(v2905))
  t403 = (v3085 & 0x3ffffff)
  t404 = extract<31:24>(v3088)
  t405 = extract<23:16>(v3088)
  t406 = extract<15:8>(v3088)
  t407 = extract<31:0>((0x30 + v2805))
  t408 = (v3103 & 0x3ffffff)
  t409 = extract<31:0>(v3127)
  t410 = extract<63:56>(v3127)
  t411 = extract<55:48>(v3127)
  t412 = extract<47:40>(v3127)
  t413 = extract<39:32>(v3127)
  t414 = extract<31:24>(v3127)
  t415 = extract<23:16>(v3127)
  t416 = extract<15:8>(v3127)
  t417 = (v3134 & 0x3ffffff)
  t418 = extract<31:24>(v3150)
  t419 = extract<23:16>(v3150)
  t420 = extract<15:8>(v3150)
  t421 = (v3106 - 0x30)
  t422 = extract<31:0>((v3180 + v3137))
  t423 = extract<63:56>(v3203)
  t424 = extract<55:48>(v3203)
  t425 = extract<47:40>(v3203)
  t426 = extract<39:32>(v3203)
  t427 = extract<31:24>(v3203)
  t428 = extract<23:16>(v3203)
  t429 = extract<15:8>(v3203)
  t430 = (v3182 & 0x3ffffff)
  t431 = (extract<31:0>(v3235) & extract<31:0>(v3180))
  t432 = (v3237 + extract<31:0>(v3203))
  t433 = extract<63:56>(v3305)
  t434 = extract<55:48>(v3305)
  t435 = extract<47:40>(v3305)
  t436 = extract<39:32>(v3305)
  t437 = extract<31:24>(v3305)
  t438 = extract<23:16>(v3305)
  t439 = extract<15:8>(v3305)
  t440 = extract<63:56>(v3404)
  t441 = extract<55:48>(v3404)
  t442 = extract<47:40>(v3404)
  t443 = extract<39:32>(v3404)
  t444 = extract<31:24>(v3404)
  t445 = extract<23:16>(v3404)
  t446 = extract<15:8>(v3404)
  t447 = extract<31:0>((0x50 + v2805))
  t448 = (v3422 & 0xffffff)
  t449 = (v3427 - v2814)
  t450 = (v3443 + zext<?>(v3437))
  t451 = (v3446 & 0xffffff)
  t452 = (v3471 - v2852)
  t453 = extract<31:0>(v2905)
  t454 = (extract<15:0>(v2905) + zext<?>(v3483))
  t455 = zext<?>(v3500)
  t456 = extract<31:0>((0x38 + v2805))
  t457 = (v3545 & 0x3ffffff)
  t458 = (v3552 - v3088)
  t459 = (extract<31:0>(v3568) + zext<?>(v3562))
  t460 = (v3570 & 0x3ffffff)
  t461 = (v3595 - v3150)
  t462 = extract<31:0>(v3611)
  t463 = (extract<15:0>(v3611) + zext<?>(v3605))
  t464 = zext<?>(v3624)
  t465 = extract<31:0>((0x58 + v3548))
  t466 = (v3707 & 0xffffff)
  t467 = (v3712 - v2814)
  t468 = (extract<31:0>(v2842) + zext<?>(v3722))
  t469 = (v3728 & 0xffffff)
  t470 = (v3753 - v2852)
  t471 = (extract<15:0>(v2905) + zext<?>(v3763))
  t472 = zext<?>(v3777)
  t473 = extract<31:0>((0x40 + v3548))
  t474 = (v3820 & 0x3ffffff)
  t475 = (v3825 - v3088)
  t476 = (extract<31:0>(v3841) + zext<?>(v3835))
  t477 = (v3843 & 0x3ffffff)
  t478 = (v3868 - v3150)
  t479 = extract<63:56>(v3910)
  t480 = extract<55:48>(v3910)
  t481 = extract<47:40>(v3910)
  t482 = extract<39:32>(v3910)
  t483 = extract<31:24>(v3910)
  t484 = extract<23:16>(v3910)
  t485 = extract<15:8>(v3910)
  t486 = extract<63:56>(v3923)
  t487 = extract<55:48>(v3923)
  t488 = extract<47:40>(v3923)
  t489 = extract<39:32>(v3923)
  t490 = extract<31:24>(v3923)
  t491 = extract<23:16>(v3923)
  t492 = extract<15:8>(v3923)
  t493 = extract<63:56>(v3975)
  t494 = extract<55:48>(v3975)
  t495 = extract<47:40>(v3975)
  t496 = extract<39:32>(v3975)
  t497 = extract<31:24>(v3975)
  t498 = extract<23:16>(v3975)
  t499 = extract<15:8>(v3975)
  t500 = extract<63:56>(v3988)
  t501 = extract<55:48>(v3988)
  t502 = extract<47:40>(v3988)
  t503 = extract<39:32>(v3988)
  t504 = extract<31:24>(v3988)
  t505 = extract<23:16>(v3988)
  t506 = extract<15:8>(v3988)
  t507 = (extract<15:0>(v3611) + zext<?>(v3878))
  t508 = zext<?>(v4018)
  t509 = extract<63:56>(v4083)
  t510 = extract<55:48>(v4083)
  t511 = extract<47:40>(v4083)
  t512 = extract<39:32>(v4083)
  t513 = extract<31:24>(v4083)
  t514 = extract<23:16>(v4083)
  t515 = extract<15:8>(v4083)
  t516 = extract<31:0>((0x70 + v3548))
  t517 = (v4375 & 0x3ffffff)
  t518 = (v4378 - 0x70)
  t519 = (extract<31:0>(v4460) + extract<31:0>(v4458))
  t520 = (v4462 & 0x3ffffff)
  t521 = (extract<31:0>(v4503) & extract<31:0>(v4458))
  t522 = (v4505 + extract<31:0>(v3203))
  t523 = (v5126 - v5133)
  t524 = (extract<31:0>(v5152) & extract<31:0>(v5060))
  t525 = extract<63:56>(v5195)
  t526 = extract<55:48>(v5195)
  t527 = extract<47:40>(v5195)
  t528 = extract<39:32>(v5195)
  t529 = extract<31:24>(v5194)
  t530 = extract<23:16>(v5194)
  t531 = extract<15:8>(v5194)
  t532 = (extract<31:0>(v6002) & 0x1)
  t533 = extract<63:56>(v6043)
  t534 = extract<55:48>(v6043)
  t535 = extract<47:40>(v6043)
  t536 = extract<39:32>(v6043)
  t537 = extract<31:24>(v6042)
  t538 = extract<23:16>(v6042)
  t539 = extract<15:8>(v6042)
  t540 = extract<63:56>(v6643)
  t541 = extract<55:48>(v6643)
  t542 = extract<47:40>(v6643)
  t543 = extract<39:32>(v6643)
  t544 = extract<31:24>(v6643)
  t545 = extract<23:16>(v6643)
  t546 = extract<15:8>(v6643)
  t547 = extract<63:56>(v6567)
  t548 = extract<55:48>(v6567)
  t549 = extract<47:40>(v6567)
  t550 = extract<39:32>(v6567)
  t551 = extract<31:24>(v6567)
  t552 = extract<23:16>(v6567)
  t553 = extract<15:8>(v6567)
  t554 = extract<63:56>(v6729)
  t555 = extract<55:48>(v6729)
  t556 = extract<47:40>(v6729)
  t557 = extract<39:32>(v6729)
  t558 = extract<31:24>(v6729)
  t559 = extract<23:16>(v6729)
  t560 = extract<15:8>(v6729)
  t561 = extract<63:56>(v7168)
  t562 = extract<55:48>(v7168)
  t563 = extract<47:40>(v7168)
  t564 = extract<39:32>(v7168)
  t565 = extract<31:24>(v7168)
  t566 = extract<23:16>(v7168)
  t567 = extract<15:8>(v7168)
  t568 = extract<63:56>(v6843)
  t569 = extract<55:48>(v6843)
  t570 = extract<47:40>(v6843)
  t571 = extract<39:32>(v6843)
  t572 = extract<31:24>(v6843)
  t573 = extract<23:16>(v6843)
  t574 = extract<15:8>(v6843)
  t575 = extract<63:56>(v7242)
  t576 = extract<55:48>(v7242)
  t577 = extract<47:40>(v7242)
  t578 = extract<39:32>(v7242)
  t579 = extract<31:24>(v7242)
  t580 = extract<23:16>(v7242)
  t581 = extract<15:8>(v7242)
  t582 = extract<63:56>(v7329)
  t583 = extract<55:48>(v7329)
  t584 = extract<47:40>(v7329)
  t585 = extract<39:32>(v7329)
  t586 = extract<31:24>(v7329)
  t587 = extract<23:16>(v7329)
  t588 = extract<15:8>(v7329)
  t589 = extract<63:56>(v7589)
  t590 = extract<55:48>(v7589)
  t591 = extract<47:40>(v7589)
  t592 = extract<39:32>(v7589)
  t593 = extract<31:24>(v7589)
  t594 = extract<23:16>(v7589)
  t595 = extract<15:8>(v7589)
  t596 = extract<63:56>(v7621)
  t597 = extract<55:48>(v7621)
  t598 = extract<47:40>(v7621)
  t599 = extract<39:32>(v7621)
  t600 = extract<31:24>(v7621)
  t601 = extract<23:16>(v7621)
  t602 = extract<15:8>(v7621)
  t603 = extract<63:56>(v7619)
  t604 = extract<55:48>(v7619)
  t605 = extract<47:40>(v7619)
  t606 = extract<39:32>(v7619)
  t607 = extract<31:24>(v7619)
  t608 = extract<23:16>(v7619)
  t609 = extract<15:8>(v7619)
  t610 = extract<7:0>(v7785)
  t611 = (0x2 * extract<7:0>(v7785))
  t612 = (0x3 * extract<7:0>(v7785))
  t613 = (0x4 * extract<7:0>(v7785))
  t614 = (0x5 * extract<7:0>(v7785))
  t615 = (0x6 * extract<7:0>(v7785))
  t616 = (0x7 * extract<7:0>(v7785))
  t617 = (0x8 * extract<7:0>(v7785))
  t618 = (0x9 * extract<7:0>(v7785))
  t619 = (0xa * extract<7:0>(v7785))
  t620 = (0xb * extract<7:0>(v7785))
  t621 = (0xc * extract<7:0>(v7785))
  t622 = (0xd * extract<7:0>(v7785))
  t623 = (0xe * extract<7:0>(v7785))
  t624 = (0xf * extract<7:0>(v7785))
  t625 = (0x10 * extract<7:0>(v7785))
  t626 = (0x11 * extract<7:0>(v7785))
  t627 = (0x12 * extract<7:0>(v7785))
  t628 = (0x13 * extract<7:0>(v7785))
  t629 = (0x14 * extract<7:0>(v7785))
  t630 = (0x15 * extract<7:0>(v7785))
  t631 = (0x16 * extract<7:0>(v7785))
  t632 = (0x17 * extract<7:0>(v7785))
  t633 = (0x18 * extract<7:0>(v7785))
  t634 = (0x19 * extract<7:0>(v7785))
  t635 = (0x1a * extract<7:0>(v7785))
  t636 = (0x1b * extract<7:0>(v7785))
  t637 = (0x1c * extract<7:0>(v7785))
  t638 = (0x1d * extract<7:0>(v7785))
  t639 = (0x1e * extract<7:0>(v7785))
  t640 = (0x1f * extract<7:0>(v7785))
  t641 = (0x20 * extract<7:0>(v7785))
  t642 = (0x21 * extract<7:0>(v7785))
  t643 = (0x22 * extract<7:0>(v7785))
  t644 = (0x23 * extract<7:0>(v7785))
  t645 = (0x24 * extract<7:0>(v7785))
  t646 = (0x25 * extract<7:0>(v7785))
  t647 = (0x26 * extract<7:0>(v7785))
  t648 = (0x27 * extract<7:0>(v7785))
  t649 = (0x28 * extract<7:0>(v7785))
  t650 = (0x29 * extract<7:0>(v7785))
  t651 = (0x2a * extract<7:0>(v7785))
  t652 = (0x2b * extract<7:0>(v7785))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140179888: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f0cec3: mov rbp, rsp
    rbp = v2783;

    // 0x141f0cecd: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141f0ced5: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v2744;

    // 0x141f0cee2: mov eax, r8d
    rax = t1;

    // 0x141f0cee5: and eax, edx
    rax = t2;

    // 0x141f0ceea: lea eax, [r8 + 0x48]
    rax = t3;

    // 0x141f0ceee: and eax, edx
    rax = t4;

    // 0x141f0cef0: mov rbx, r8
    rbx = v2805;

    // 0x141f0cef3: shr rbx, 0x18
    rbx = t5;

    // 0x141f0cef7: mov ecx, ebx
    rcx = t6;

    // 0x141f0cef9: and ecx, edx
    rcx = t7;

    // 0x141f0cf03: setb cl
    rcx = t8;

    // 0x141f0cf06: lea edx, [rcx + rbx]
    rdx = t9;

    // 0x141f0cf09: mov rdi, rdx
    rdi = v2885;

    // 0x141f0cf0c: shl rdi, 0x18
    rdi = t10;

    // 0x141f0cf10: or rax, rdi
    rax = t11;

    // 0x141f0cf13: mov r13, r8
    r13 = v2805;

    // 0x141f0cf16: shr r13, 0x30
    r13 = t12;

    // 0x141f0cf22: sete dil
    rdi = t13;

    // 0x141f0cf26: and edi, ecx
    rdi = t14;

    // 0x141f0cf28: add edi, r13d
    rdi = t15;

    // 0x141f0cf2b: shl rdi, 0x30
    rdi = t16;

    // 0x141f0cf39: and rax, rcx
    rax = t17;

    // 0x141f0cf3c: or rax, rdi
    rax = t18;

    // 0x141f0cf6d: sub r10, rax
    r10 = t19;

    // 0x141f0cf70: mov r9, r10
    r9 = v3009;

    // 0x141f0cf73: imul r9, rcx
    r9 = v3017;

    // 0x141f0cfad: mov ecx, r8d
    rcx = t20;

    // 0x141f0cfb0: and ecx, edi
    rcx = t21;

    // 0x141f0cfb5: lea ecx, [r8 + 0x30]
    rcx = t22;

    // 0x141f0cfb9: and ecx, edi
    rcx = t23;

    // 0x141f0cfbf: mov rdx, r8
    rdx = v2805;

    // 0x141f0cfc2: shr rdx, 0x1a
    rdx = t24;

    // 0x141f0cfc6: mov r14d, edx
    r14 = t25;

    // 0x141f0cfc9: mov rsi, rdx
    rsi = v3127;

    // 0x141f0cfd0: and r14d, edi
    r14 = t26;

    // 0x141f0cfdc: setb dl
    rdx = t27;

    // 0x141f0cfdf: lea edi, [rdx + rsi]
    rdi = t28;

    // 0x141f0cfe2: mov r14, rdi
    r14 = v3183;

    // 0x141f0cfe5: shl r14, 0x1a
    r14 = t29;

    // 0x141f0cfe9: or rcx, r14
    rcx = t30;

    // 0x141f0cfec: mov rsi, r8
    rsi = v2805;

    // 0x141f0cfef: shr rsi, 0x34
    rsi = t31;

    // 0x141f0d000: sete r14b
    r14 = t32;

    // 0x141f0d004: and r14d, edx
    r14 = t33;

    // 0x141f0d007: add r14d, esi
    r14 = t34;

    // 0x141f0d00a: shl r14, 0x34
    r14 = t35;

    // 0x141f0d018: and rcx, rdx
    rcx = t36;

    // 0x141f0d01b: or rcx, r14
    rcx = t37;

    // 0x141f0d01e: sub rcx, rax
    rcx = t38;

    // 0x141f0d021: add rax, r9
    rax = t39;

    // 0x141f0d024: sub rcx, r9
    rcx = t40;

    // 0x141f0d027: imul rcx, r15
    rcx = v3293;

    // 0x141f0d02b: add rax, rcx
    rax = t41;

    // 0x141f0d04c: sub r10, r9
    r10 = t42;

    // 0x141f0d04f: sub r10, rcx
    r10 = t43;

    // 0x141f0d070: xor rcx, qword ptr [r12 + 0x158]
    rcx = t44;

    // 0x141f0d07f: lea r9d, [r8 + 0x50]
    r9 = t45;

    // 0x141f0d088: and r9d, edx
    r9 = t46;

    // 0x141f0d08f: mov eax, ebx
    rax = t47;

    // 0x141f0d091: adc eax, 0
    rax = t48;

    // 0x141f0d094: mov ecx, eax
    rcx = t48;

    // 0x141f0d096: shl rax, 0x18
    rax = t49;

    // 0x141f0d09a: or r9, rax
    r9 = t50;

    // 0x141f0d09d: and ecx, edx
    rcx = t51;

    // 0x141f0d09f: mov r14d, dword ptr [rbp - 0x60]
    r14 = t7;

    // 0x141f0d0a6: mov eax, r13d
    rax = t52;

    // 0x141f0d0a9: adc ax, 0
    rax = t53;

    // 0x141f0d0ad: movzx eax, ax
    rax = t54;

    // 0x141f0d0b0: shl rax, 0x30
    rax = t55;

    // 0x141f0d0be: and r9, rcx
    r9 = t56;

    // 0x141f0d0c1: or r9, rax
    r9 = t57;

    // 0x141f0d0c8: sub rdi, r9
    rdi = t58;

    // 0x141f0d0cb: mov rdx, rdi
    rdx = v3529;

    // 0x141f0d0ce: mov r11, qword ptr [rbp - 0x18]
    r11 = v2994;

    // 0x141f0d0d2: imul rdx, r11
    rdx = v3537;

    // 0x141f0d0d6: lea eax, [r8 + 0x38]
    rax = t59;

    // 0x141f0d0da: mov r15, r8
    r15 = v2805;

    // 0x141f0d0e3: and eax, r8d
    rax = t60;

    // 0x141f0d0e9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3127;

    // 0x141f0d0ed: adc esi, 0
    rsi = t61;

    // 0x141f0d0f0: mov ecx, esi
    rcx = t61;

    // 0x141f0d0f2: shl rsi, 0x1a
    rsi = t62;

    // 0x141f0d0f6: or rax, rsi
    rax = t63;

    // 0x141f0d0f9: and ecx, r8d
    rcx = t64;

    // 0x141f0d0ff: mov r12, qword ptr [rbp - 0x30]
    r12 = v3203;

    // 0x141f0d103: mov ecx, r12d
    rcx = t65;

    // 0x141f0d106: adc cx, 0
    rcx = t66;

    // 0x141f0d10a: movzx ecx, cx
    rcx = t67;

    // 0x141f0d10d: shl rcx, 0x34
    rcx = t68;

    // 0x141f0d11b: and rax, rsi
    rax = t69;

    // 0x141f0d11e: or rax, rcx
    rax = t70;

    // 0x141f0d121: sub rax, r9
    rax = t71;

    // 0x141f0d124: add r9, rdx
    r9 = t72;

    // 0x141f0d127: sub rax, rdx
    rax = t73;

    // 0x141f0d12a: sub rdi, rdx
    rdi = t74;

    // 0x141f0d12d: imul rax, qword ptr [rbp - 0x20]
    rax = v3667;

    // 0x141f0d132: add r9, rax
    r9 = t75;

    // 0x141f0d135: sub rdi, rax
    rdi = t76;

    // 0x141f0d13d: lea ecx, [r15 + 0x58]
    rcx = t77;

    // 0x141f0d146: and ecx, edx
    rcx = t78;

    // 0x141f0d14b: adc ebx, 0
    rbx = t79;

    // 0x141f0d14e: mov eax, ebx
    rax = t79;

    // 0x141f0d150: shl rbx, 0x18
    rbx = t80;

    // 0x141f0d154: or rcx, rbx
    rcx = t81;

    // 0x141f0d157: and eax, edx
    rax = t82;

    // 0x141f0d15c: adc r13w, 0
    r13 = t83;

    // 0x141f0d161: movzx eax, r13w
    rax = t84;

    // 0x141f0d165: shl rax, 0x30
    rax = t85;

    // 0x141f0d173: and rcx, rdx
    rcx = t86;

    // 0x141f0d176: or rcx, rax
    rcx = t87;

    // 0x141f0d17d: sub r8, rcx
    r8 = t88;

    // 0x141f0d180: mov r13, r8
    r13 = v3806;

    // 0x141f0d183: imul r13, r11
    r13 = v3814;

    // 0x141f0d187: lea eax, [r15 + 0x40]
    rax = t89;

    // 0x141f0d191: and eax, r11d
    rax = t90;

    // 0x141f0d197: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3127;

    // 0x141f0d19b: adc edx, 0
    rdx = t91;

    // 0x141f0d19e: mov esi, edx
    rsi = t91;

    // 0x141f0d1a0: shl rdx, 0x1a
    rdx = t92;

    // 0x141f0d1a4: or rax, rdx
    rax = t93;

    // 0x141f0d1a7: and esi, r11d
    rsi = t94;

    // 0x141f0d1ad: mov edx, r12d
    rdx = t95;

    // 0x141f0d1b0: adc dx, 0
    rdx = t96;

    // 0x141f0d1b4: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x141f0d1b8: mov r11, qword ptr [rsi]
    r11 = v2710;

    // 0x141f0d1bf: mov r11, qword ptr [rsi + 8]
    r11 = v2048;

    // 0x141f0d1ca: mov r11, qword ptr [rsi + 0x50]
    r11 = v2054;

    // 0x141f0d1d5: mov r11, qword ptr [rsi + 0xa8]
    r11 = v2315;

    // 0x141f0d1e0: mov r11, qword ptr [rsi + 0xc0]
    r11 = v2390;

    // 0x141f0d1eb: mov r11, qword ptr [rsi + 0xf0]
    r11 = v2406;

    // 0x141f0d1f9: mov r11, qword ptr [rsi + 0x150]
    r11 = v2403;

    // 0x141f0d207: mov r11, qword ptr [rsi + 0x170]
    r11 = v2049;

    // 0x141f0d212: mov rsi, qword ptr [rsi + 0x198]
    rsi = v2729;

    // 0x141f0d21d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3305;

    // 0x141f0d225: movzx edx, dx
    rdx = t97;

    // 0x141f0d228: shl rdx, 0x34
    rdx = t98;

    // 0x141f0d236: and rax, r12
    rax = t99;

    // 0x141f0d239: or rax, rdx
    rax = t100;

    // 0x141f0d23c: sub rax, rcx
    rax = t101;

    // 0x141f0d23f: add rcx, r13
    rcx = t102;

    // 0x141f0d242: sub rax, r13
    rax = t103;

    // 0x141f0d245: sub r8, r13
    r8 = t104;

    // 0x141f0d248: mov r13, qword ptr [rbp - 0x20]
    r13 = v3070;

    // 0x141f0d24c: imul rax, r13
    rax = v4061;

    // 0x141f0d250: add rcx, rax
    rcx = t105;

    // 0x141f0d257: sub r8, rax
    r8 = t106;

    // 0x141f0d25a: mov r14, qword ptr [rbp - 0x70]
    r14 = v3352;

    // 0x141f0d275: mov rcx, r11
    rcx = v4016;

    // 0x141f0d28b: or rsi, rcx
    rsi = v4129;

    // 0x141f0d28e: mov rax, r11
    rax = v4016;

    // 0x141f0d2b3: or rsi, rax
    rsi = v4229;

    // 0x141f0d2c9: mov rcx, r11
    rcx = v4016;

    // 0x141f0d2df: or rdi, rcx
    rdi = v4265;

    // 0x141f0d2fa: or rdi, rax
    rdi = v4361;

    // 0x141f0d2fd: lea ecx, [r15 + 0x70]
    rcx = t107;

    // 0x141f0d301: and ecx, ebx
    rcx = t108;

    // 0x141f0d30a: mov rbx, rdi
    rbx = v4368;

    // 0x141f0d314: mov r10, r13
    r10 = v4077;

    // 0x141f0d317: imul rbx, r13
    rbx = v4399;

    // 0x141f0d328: mov r9, qword ptr [rbp - 0x68]
    r9 = v2807;

    // 0x141f0d334: setb al
    rax = t109;

    // 0x141f0d337: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3127;

    // 0x141f0d33b: add edi, eax
    rdi = t110;

    // 0x141f0d33d: mov rdx, rdi
    rdx = v4463;

    // 0x141f0d340: mov r11, rdi
    r11 = v4463;

    // 0x141f0d343: shl rdx, 0x1a
    rdx = t111;

    // 0x141f0d347: or rcx, rdx
    rcx = t112;

    // 0x141f0d353: sete dil
    rdi = t113;

    // 0x141f0d357: and edi, eax
    rdi = t114;

    // 0x141f0d359: add edi, dword ptr [rbp - 0x30]
    rdi = t115;

    // 0x141f0d35c: and rcx, r12
    rcx = t116;

    // 0x141f0d35f: shl rdi, 0x34
    rdi = t117;

    // 0x141f0d36d: mov r13, qword ptr [rbp - 0x48]
    r13 = v3936;

    // 0x141f0d374: add rcx, rdx
    rcx = t118;

    // 0x141f0d377: sub rcx, rsi
    rcx = t119;

    // 0x141f0d37a: add rcx, rdi
    rcx = t120;

    // 0x141f0d37d: mov r11, qword ptr [rbp - 0x18]
    r11 = v2994;

    // 0x141f0d381: imul rcx, r11
    rcx = v4564;

    // 0x141f0d392: mov r12, r9
    r12 = v4434;

    // 0x141f0d395: lea rax, [rsi + rcx]
    rax = t121;

    // 0x141f0d399: sub rdi, rax
    rdi = t122;

    // 0x141f0d3a6: add r9, rdi
    r9 = t123;

    // 0x141f0d3b3: sub rdx, rcx
    rdx = t124;

    // 0x141f0d3b6: add rax, r13
    rax = t125;

    // 0x141f0d3b9: imul r9, r10
    r9 = v4601;

    // 0x141f0d3bd: sub rdx, r9
    rdx = t126;

    // 0x141f0d3c0: add rax, r9
    rax = t127;

    // 0x141f0d3c7: add rax, rdx
    rax = v4655;

    // 0x141f0d3d7: mov r13, qword ptr [rbp - 0x88]
    r13 = v3962;

    // 0x141f0d3de: mov rdx, r13
    rdx = v4684;

    // 0x141f0d3e1: mov r9, qword ptr [rbp - 0x38]
    r9 = v3949;

    // 0x141f0d3f8: imul rsi, r11
    rsi = v4708;

    // 0x141f0d42f: imul rdi, r10
    rdi = v4747;

    // 0x141f0d433: add rsi, rdi
    rsi = v4781;

    // 0x141f0d440: mov r11, r15
    r11 = v3548;

    // 0x141f0d443: xor r11, rdx
    r11 = t128;

    // 0x141f0d446: imul r11, rdx
    r11 = t129;

    // 0x141f0d44a: mov rcx, r11
    rcx = v4804;

    // 0x141f0d44d: shr rcx, 0x3c
    rcx = t130;

    // 0x141f0d451: mov rdi, r11
    rdi = v4804;

    // 0x141f0d454: shr rdi, 0x20
    rdi = t131;

    // 0x141f0d458: shr rdi, cl
    rdi = t132;

    // 0x141f0d465: mov r12, r15
    r12 = v3548;

    // 0x141f0d468: xor r12, r14
    r12 = t133;

    // 0x141f0d46b: imul r12, r14
    r12 = t134;

    // 0x141f0d46f: mov rcx, r12
    rcx = v4844;

    // 0x141f0d472: shr rcx, 0x3c
    rcx = t135;

    // 0x141f0d476: mov r9, r12
    r9 = v4844;

    // 0x141f0d479: shr r9, 0x20
    r9 = t136;

    // 0x141f0d47d: shr r9, cl
    r9 = t137;

    // 0x141f0d480: xor rdi, r11
    rdi = t138;

    // 0x141f0d483: imul rdi, rdx
    rdi = t139;

    // 0x141f0d487: xor r9, r12
    r9 = t140;

    // 0x141f0d48a: imul r9, r14
    r9 = t141;

    // 0x141f0d48e: xor rdi, r9
    rdi = t142;

    // 0x141f0d49b: add rdx, rdi
    rdx = t143;

    // 0x141f0d4a8: mov r11, r15
    r11 = v3548;

    // 0x141f0d4ab: xor r11, rdi
    r11 = t144;

    // 0x141f0d4ae: imul r11, rdi
    r11 = t145;

    // 0x141f0d4b2: mov rcx, r11
    rcx = v4923;

    // 0x141f0d4b5: shr rcx, 0x3c
    rcx = t146;

    // 0x141f0d4b9: mov r14, r11
    r14 = v4923;

    // 0x141f0d4bc: shr r14, 0x20
    r14 = t147;

    // 0x141f0d4c0: shr r14, cl
    r14 = t148;

    // 0x141f0d4c3: xor r14, r11
    r14 = t149;

    // 0x141f0d4c6: imul r14, rdi
    r14 = t150;

    // 0x141f0d4ca: xor r14, r9
    r14 = t151;

    // 0x141f0d4d7: xor r11, r14
    r11 = t152;

    // 0x141f0d4e4: mov r14, r15
    r14 = v3548;

    // 0x141f0d4e7: xor r14, rdi
    r14 = t153;

    // 0x141f0d4ea: imul r14, rdi
    r14 = t154;

    // 0x141f0d4ee: mov rcx, r14
    rcx = v4990;

    // 0x141f0d4f1: shr rcx, 0x3c
    rcx = t155;

    // 0x141f0d4f5: mov r12, r14
    r12 = v4990;

    // 0x141f0d4f8: shr r12, 0x20
    r12 = t156;

    // 0x141f0d4fc: shr r12, cl
    r12 = t157;

    // 0x141f0d4ff: xor r12, r14
    r12 = t158;

    // 0x141f0d502: imul r12, rdi
    r12 = t159;

    // 0x141f0d506: xor r12, r9
    r12 = t160;

    // 0x141f0d513: xor rcx, r12
    rcx = t161;

    // 0x141f0d518: or rcx, r11
    rcx = t162;

    // 0x141f0d51b: sete dil
    rdi = t163;

    // 0x141f0d529: mov r14, r15
    r14 = v3548;

    // 0x141f0d52c: xor r14, r11
    r14 = t164;

    // 0x141f0d52f: imul r14, r11
    r14 = t165;

    // 0x141f0d533: mov rcx, r14
    rcx = v5073;

    // 0x141f0d536: shr rcx, 0x3c
    rcx = t166;

    // 0x141f0d53a: mov r12, r14
    r12 = v5073;

    // 0x141f0d53d: shr r12, 0x20
    r12 = t167;

    // 0x141f0d541: shr r12, cl
    r12 = t168;

    // 0x141f0d544: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4083;

    // 0x141f0d54c: xor r12, r14
    r12 = t169;

    // 0x141f0d54f: imul r12, r11
    r12 = t170;

    // 0x141f0d553: xor r12, r9
    r12 = t171;

    // 0x141f0d566: sete r8b
    r8 = t172;

    // 0x141f0d56a: mov r10, r8
    r10 = v5150;

    // 0x141f0d577: mov r11, r13
    r11 = v4684;

    // 0x141f0d57a: xor r11, r9
    r11 = v5154;

    // 0x141f0d581: mov rcx, r11
    rcx = v5165;

    // 0x141f0d588: mov r8, r11
    r8 = v5165;

    // 0x141f0d592: and r10d, edi
    r10 = t173;

    // 0x141f0d5aa: mov r11, r13
    r11 = v4684;

    // 0x141f0d5ad: xor r11, rdi
    r11 = v5224;

    // 0x141f0d5b4: mov rcx, r11
    rcx = v5235;

    // 0x141f0d5bb: mov r9, r11
    r9 = v5235;

    // 0x141f0d5dc: mov rbx, rcx
    rbx = v5284;

    // 0x141f0d5f0: mov r8, r13
    r8 = v4684;

    // 0x141f0d5f3: xor r8, rdi
    r8 = v5304;

    // 0x141f0d5fa: mov rcx, r8
    rcx = v5315;

    // 0x141f0d601: mov r11, r8
    r11 = v5315;

    // 0x141f0d622: mov rdi, rcx
    rdi = v5364;

    // 0x141f0d629: imul rdx, r10
    rdx = t174;

    // 0x141f0d62d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2807;

    // 0x141f0d63f: mov r12, rcx
    r12 = v5388;

    // 0x141f0d642: mov r10, qword ptr [rbp - 0x18]
    r10 = v2994;

    // 0x141f0d657: sub r14, rdx
    r14 = t175;

    // 0x141f0d65a: imul r14, r8
    r14 = v5429;

    // 0x141f0d65e: mov rcx, rbx
    rcx = v5291;

    // 0x141f0d671: mov r8, r13
    r8 = v4684;

    // 0x141f0d674: xor r8, rdi
    r8 = v5452;

    // 0x141f0d67b: mov rcx, r8
    rcx = v5463;

    // 0x141f0d682: mov r11, r8
    r11 = v5463;

    // 0x141f0d6a1: mov rax, r10
    rax = v5407;

    // 0x141f0d6ca: mov rdi, rcx
    rdi = v5558;

    // 0x141f0d6db: mov rsi, r13
    rsi = v4684;

    // 0x141f0d6de: xor rsi, rax
    rsi = v5578;

    // 0x141f0d6e5: mov rcx, rsi
    rcx = v5589;

    // 0x141f0d6ec: mov r8, rsi
    r8 = v5589;

    // 0x141f0d6f3: shr r8, cl
    r8 = v5604;

    // 0x141f0d707: add r14, rdx
    r14 = t176;

    // 0x141f0d70a: mov rax, r8
    rax = v5629;

    // 0x141f0d70d: sub rax, r14
    rax = t177;

    // 0x141f0d71a: add r10, rax
    r10 = t178;

    // 0x141f0d727: mov rsi, r15
    rsi = v3548;

    // 0x141f0d72a: xor rsi, rdx
    rsi = t179;

    // 0x141f0d72d: imul rsi, rdx
    rsi = t180;

    // 0x141f0d731: mov rcx, rsi
    rcx = v5686;

    // 0x141f0d734: shr rcx, 0x3c
    rcx = t181;

    // 0x141f0d738: mov rax, rsi
    rax = v5686;

    // 0x141f0d73b: shr rax, 0x20
    rax = t182;

    // 0x141f0d73f: shr rax, cl
    rax = t183;

    // 0x141f0d746: add r10, r14
    r10 = v5647;

    // 0x141f0d749: xor rax, rsi
    rax = t184;

    // 0x141f0d74c: imul rax, rdx
    rax = t185;

    // 0x141f0d75a: mov rsi, r15
    rsi = v3548;

    // 0x141f0d75d: xor rsi, rdx
    rsi = t186;

    // 0x141f0d760: imul rsi, rdx
    rsi = t187;

    // 0x141f0d764: mov rcx, rsi
    rcx = v5749;

    // 0x141f0d767: shr rcx, 0x3c
    rcx = t188;

    // 0x141f0d76b: mov r9, rsi
    r9 = v5749;

    // 0x141f0d76e: shr r9, 0x20
    r9 = t189;

    // 0x141f0d772: shr r9, cl
    r9 = t190;

    // 0x141f0d775: xor r9, rsi
    r9 = t191;

    // 0x141f0d778: imul r9, rdx
    r9 = t192;

    // 0x141f0d77c: xor rax, r9
    rax = t193;

    // 0x141f0d789: mov rsi, r15
    rsi = v3548;

    // 0x141f0d78c: xor rsi, rdx
    rsi = t194;

    // 0x141f0d78f: imul rsi, rdx
    rsi = t195;

    // 0x141f0d793: mov rcx, rsi
    rcx = v5807;

    // 0x141f0d796: shr rcx, 0x3c
    rcx = t196;

    // 0x141f0d79a: mov r8, rsi
    r8 = v5807;

    // 0x141f0d79d: shr r8, 0x20
    r8 = t197;

    // 0x141f0d7a1: shr r8, cl
    r8 = t198;

    // 0x141f0d7ae: xor rcx, rax
    rcx = t199;

    // 0x141f0d7b1: xor r8, rsi
    r8 = t200;

    // 0x141f0d7b4: imul r8, rdx
    r8 = t201;

    // 0x141f0d7b8: xor r8, r9
    r8 = t202;

    // 0x141f0d7c5: xor rax, r8
    rax = t203;

    // 0x141f0d7c8: or rax, rcx
    rax = t204;

    // 0x141f0d7d5: mov rsi, r15
    rsi = v3548;

    // 0x141f0d7d8: xor rsi, rdx
    rsi = t205;

    // 0x141f0d7db: imul rsi, rdx
    rsi = t206;

    // 0x141f0d7df: mov rcx, rsi
    rcx = v5890;

    // 0x141f0d7e2: shr rcx, 0x3c
    rcx = t207;

    // 0x141f0d7e6: mov r8, rsi
    r8 = v5890;

    // 0x141f0d7e9: shr r8, 0x20
    r8 = t208;

    // 0x141f0d7ed: shr r8, cl
    r8 = t209;

    // 0x141f0d7f0: xor r8, rsi
    r8 = t210;

    // 0x141f0d7f3: imul r8, rdx
    r8 = t211;

    // 0x141f0d7f7: xor r8, r9
    r8 = t212;

    // 0x141f0d804: xor rcx, r8
    rcx = t213;

    // 0x141f0d807: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3070;

    // 0x141f0d80d: mov rdi, r12
    rdi = v5405;

    // 0x141f0d81d: sub r8, r10
    r8 = t214;

    // 0x141f0d82a: imul r8, rdx
    r8 = v5961;

    // 0x141f0d830: or rcx, rax
    rcx = t215;

    // 0x141f0d833: sete dl
    rdx = t216;

    // 0x141f0d836: mov r11, rdx
    r11 = v6000;

    // 0x141f0d843: xor r15, rax
    r15 = t217;

    // 0x141f0d846: imul r15, rax
    r15 = t218;

    // 0x141f0d84a: mov rcx, r15
    rcx = v6013;

    // 0x141f0d84d: shr rcx, 0x3c
    rcx = t219;

    // 0x141f0d851: mov rdx, r15
    rdx = v6013;

    // 0x141f0d854: shr rdx, 0x20
    rdx = t220;

    // 0x141f0d858: shr rdx, cl
    rdx = t221;

    // 0x141f0d85b: and r11d, esi
    r11 = t222;

    // 0x141f0d85e: mov rsi, r11
    rsi = v6043;

    // 0x141f0d865: xor rdx, r15
    rdx = t223;

    // 0x141f0d868: imul rdx, rax
    rdx = t224;

    // 0x141f0d86c: xor rdx, r9
    rdx = t225;

    // 0x141f0d86f: sub rdx, r10
    rdx = t226;

    // 0x141f0d872: sub rdx, r8
    rdx = t227;

    // 0x141f0d87f: add r12, rdx
    r12 = t228;

    // 0x141f0d88c: mov rdx, r13
    rdx = v4684;

    // 0x141f0d88f: xor rdx, rax
    rdx = v6107;

    // 0x141f0d896: mov rcx, rdx
    rcx = v6118;

    // 0x141f0d89d: mov r14, rdx
    r14 = v6118;

    // 0x141f0d8b1: mov rbx, r13
    rbx = v4684;

    // 0x141f0d8b4: mov r11, r13
    r11 = v4684;

    // 0x141f0d8b7: xor rbx, r9
    rbx = v6147;

    // 0x141f0d8be: mov rcx, rbx
    rcx = v6160;

    // 0x141f0d8c5: mov r15, rbx
    r15 = v6160;

    // 0x141f0d8f7: mov rdx, r13
    rdx = v4684;

    // 0x141f0d8fa: xor rdx, rax
    rdx = v6227;

    // 0x141f0d901: mov rcx, rdx
    rcx = v6238;

    // 0x141f0d908: mov rbx, rdx
    rbx = v6238;

    // 0x141f0d929: imul r12, rsi
    r12 = t229;

    // 0x141f0d92f: mov rax, qword ptr [rbp - 0x70]
    rax = v3352;

    // 0x141f0d935: lea rdx, [r8 + r12]
    rdx = t230;

    // 0x141f0d939: add rdx, r10
    rdx = t231;

    // 0x141f0d946: sub rsi, rdx
    rsi = t232;

    // 0x141f0d963: mov rax, r11
    rax = v6151;

    // 0x141f0d966: xor rax, r9
    rax = v6351;

    // 0x141f0d96d: mov rcx, rax
    rcx = v6362;

    // 0x141f0d974: mov r15, rax
    r15 = v6362;

    // 0x141f0d9a6: mov rax, r11
    rax = v6151;

    // 0x141f0d9a9: xor rax, rdi
    rax = v6428;

    // 0x141f0d9b0: mov rcx, rax
    rcx = v6439;

    // 0x141f0d9b7: mov r15, rax
    r15 = v6439;

    // 0x141f0d9d1: sub r15, r10
    r15 = t233;

    // 0x141f0d9d4: sub r15, r8
    r15 = t234;

    // 0x141f0d9d7: sub r15, r12
    r15 = t235;

    // 0x141f0d9da: sub r15, rsi
    r15 = v6511;

    // 0x141f0d9e7: add rax, r15
    rax = t236;

    // 0x141f0d9ea: add rdx, qword ptr [rbp - 0x40]
    rdx = t237;

    // 0x141f0d9ee: add rdx, rsi
    rdx = v6537;

    // 0x141f0d9fb: add r14, rdx
    r14 = t238;

    // 0x141f0da02: add r14, rax
    r14 = v6555;

    // 0x141f0da05: or r9, r13
    r9 = v6329;

    // 0x141f0da08: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3404;

    // 0x141f0da0f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3910;

    // 0x141f0da16: sub r13, rsi
    r13 = t239;

    // 0x141f0da19: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5409;

    // 0x141f0da1d: or rcx, qword ptr [rbp - 0x18]
    rcx = v6594;

    // 0x141f0da25: or rcx, qword ptr [rbp - 0x30]
    rcx = t240;

    // 0x141f0da29: mov rax, rcx
    rax = v6614;

    // 0x141f0da2c: imul rax, r13
    rax = t241;

    // 0x141f0da30: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4001;

    // 0x141f0da34: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3923;

    // 0x141f0da3b: sub rdi, rdx
    rdi = t242;

    // 0x141f0da42: add rdi, rdx
    rdi = v6629;

    // 0x141f0da49: sub rdx, rsi
    rdx = t243;

    // 0x141f0da4c: add rsi, rax
    rsi = t244;

    // 0x141f0da4f: sub rdx, rax
    rdx = t245;

    // 0x141f0da52: sub r13, rax
    r13 = t246;

    // 0x141f0da55: mov r15, qword ptr [rbp - 0x90]
    r15 = v5969;

    // 0x141f0da5c: imul rdx, r15
    rdx = v6678;

    // 0x141f0da60: add rsi, rdx
    rsi = t247;

    // 0x141f0da63: sub r13, rdx
    r13 = t248;

    // 0x141f0da66: mov rax, r9
    rax = v6575;

    // 0x141f0da69: or rax, qword ptr [rbp - 0x20]
    rax = v6043;

    // 0x141f0da6d: imul r13, rax
    r13 = t249;

    // 0x141f0da71: add r13, rsi
    r13 = t250;

    // 0x141f0da74: mov rdx, r11
    rdx = v6151;

    // 0x141f0da77: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4245;

    // 0x141f0da81: imul rcx, rdx
    rcx = t251;

    // 0x141f0da85: add r10, rcx
    r10 = t252;

    // 0x141f0da88: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4399;

    // 0x141f0da8c: sub rsi, rcx
    rsi = t253;

    // 0x141f0da8f: sub rdx, rcx
    rdx = t254;

    // 0x141f0da92: imul rsi, r15
    rsi = v6763;

    // 0x141f0da96: add r10, rsi
    r10 = t255;

    // 0x141f0da99: sub rdx, rsi
    rdx = t256;

    // 0x141f0da9c: imul rdx, rax
    rdx = t257;

    // 0x141f0daaa: mov r8, r11
    r8 = v6151;

    // 0x141f0daad: xor r8, rdi
    r8 = v6803;

    // 0x141f0dab4: mov rcx, r8
    rcx = v6814;

    // 0x141f0dabb: mov rsi, r8
    rsi = v6814;

    // 0x141f0dac5: add rdx, r10
    rdx = t258;

    // 0x141f0dad9: mov r8, r11
    r8 = v6151;

    // 0x141f0dadc: xor r8, rdi
    r8 = v6862;

    // 0x141f0dae3: mov rcx, r8
    rcx = v6873;

    // 0x141f0daea: mov r10, r8
    r10 = v6873;

    // 0x141f0db15: mov r10, r11
    r10 = v6151;

    // 0x141f0db18: xor r10, r8
    r10 = v6929;

    // 0x141f0db1f: mov rcx, r10
    rcx = v6940;

    // 0x141f0db26: mov rbx, r10
    rbx = v6940;

    // 0x141f0db51: xor r11, r8
    r11 = v6996;

    // 0x141f0db58: mov rcx, r11
    rcx = v7005;

    // 0x141f0db5f: mov rbx, r11
    rbx = v7005;

    // 0x141f0db66: shr rbx, cl
    rbx = v7020;

    // 0x141f0db69: or r10, rdi
    r10 = v6922;

    // 0x141f0db85: or rsi, r10
    rsi = v7034;

    // 0x141f0db8b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3975;

    // 0x141f0db92: mov rsi, r10
    rsi = v7084;

    // 0x141f0db95: and rsi, 0xffffffffffffff00
    rsi = t259;

    // 0x141f0db9c: or rcx, rsi
    rcx = v7088;

    // 0x141f0db9f: mov r11, qword ptr [rbp - 0x98]
    r11 = v5534;

    // 0x141f0dbb7: imul rdi, rcx
    rdi = t260;

    // 0x141f0dbd0: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x141f0dbdd: mov r11, qword ptr [rbp - 0x28]
    r11 = v6643;

    // 0x141f0dbee: setne dl
    rdx = t261;

    // 0x141f0dbf1: or dl, bl
    rdx = t261;

    // 0x141f0dbf3: and dl, r8b
    rdx = t262;

    // 0x141f0dbf9: or rdx, r15
    rdx = v6694;

    // 0x141f0dbfc: or rdx, rax
    rdx = t263;

    // 0x141f0dc09: imul rax, rcx
    rax = t264;

    // 0x141f0dc0d: add rax, r10
    rax = t265;

    // 0x141f0dc10: imul rax, rdx
    rax = t266;

    // 0x141f0dc14: add rax, rdi
    rax = t267;

    // 0x141f0dc2d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3988;

    // 0x141f0dc31: sub rdx, rax
    rdx = t268;

    // 0x141f0dc3e: add rcx, rdx
    rcx = t269;

    // 0x141f0dc41: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3040;

    // 0x141f0dc48: or rdx, rsi
    rdx = v7121;

    // 0x141f0dc4b: mov r8, qword ptr [rbp - 0x20]
    r8 = v6043;

    // 0x141f0dc4f: or rdx, r8
    rdx = v7299;

    // 0x141f0dc52: or rdx, r9
    rdx = v7301;

    // 0x141f0dc55: imul rdx, rcx
    rdx = t270;

    // 0x141f0dc66: add rcx, rdx
    rcx = t271;

    // 0x141f0dc95: add rcx, rax
    rcx = v7364;

    // 0x141f0dcaa: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5195;

    // 0x141f0dcae: imul rax, rcx
    rax = t272;

    // 0x141f0dcbc: imul rdx, rcx
    rdx = t273;

    // 0x141f0dcca: add rcx, rdx
    rcx = t274;

    // 0x141f0dccd: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7407;

    // 0x141f0dcd2: sub rdx, rcx
    rdx = t275;

    // 0x141f0dcdf: add rsi, rdx
    rsi = t276;

    // 0x141f0dce2: imul rsi, r15
    rsi = v7429;

    // 0x141f0dce6: sub rdx, rsi
    rdx = t277;

    // 0x141f0dcf3: add rdi, rdx
    rdi = t278;

    // 0x141f0dcf6: imul rdi, r8
    rdi = t279;

    // 0x141f0dcfa: sub rdx, rdi
    rdx = t280;

    // 0x141f0dd07: add r8, rdx
    r8 = t281;

    // 0x141f0dd0e: add rax, qword ptr [rbp - 0x38]
    rax = t282;

    // 0x141f0dd12: add rax, rcx
    rax = t283;

    // 0x141f0dd15: add rax, rsi
    rax = t284;

    // 0x141f0dd18: add rax, rdi
    rax = t285;

    // 0x141f0dd1b: add rax, r8
    rax = v7509;

    // 0x141f0dd28: add rcx, rax
    rcx = t286;

    // 0x141f0dd2b: add rcx, r14
    rcx = t287;

    // 0x141f0dd35: pop rbp
    rbp = v2057;

    // 0x1403faf4b: mov rsp, r12
    rsp = v7144;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6729;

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
    r14 = v7168;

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
    rax = v6843;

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
    rbx = v7242;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7329;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7625;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7569;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7569;

    // 0x1401b0898: imul rdx, rax
    rdx = t288;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7699;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t289;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7699;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t290;

    // 0x1401b08aa: shr rbx, cl
    rbx = t291;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t292;

    // 0x1401b08b0: imul rbx, rax
    rbx = t293;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t294;

    // 0x1401b08c1: imul rax, rbx
    rax = t295;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t296;

    // 0x1401b08d2: xor rcx, rax
    rcx = t297;

    // 0x1401b08df: imul rax, rbx
    rax = t298;

    // 0x1401b08ed: xor r8, rax
    r8 = t299;

    // 0x1401b08fa: imul rax, rbx
    rax = t300;

    // 0x1401b0905: sub r9, rax
    r9 = t301;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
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
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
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
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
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
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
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
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t344;
    *(uint8_t*)0x7fff001fef3e = t345;
    *(uint8_t*)0x7fff001fef3d = t346;
    *(uint8_t*)0x7fff001fef3c = t347;
    *(uint8_t*)0x7fff001fef3b = t348;
    *(uint8_t*)0x7fff001fef3a = t349;
    *(uint8_t*)0x7fff001fef39 = t350;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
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
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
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

    // 0x14039fb53: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140179899: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401798a7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401798bc: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141f0cec2: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f0cee2: mov eax, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x141f0cee5: and eax, edx
    *(bytes<0>*)<sym> = t387;

    // 0x141f0cee7: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t388;
    *(uint8_t*)0x7fff001fee0a = t389;
    *(uint8_t*)0x7fff001fee09 = t390;
    *(uint32_t*)0x7fff001fee08 = v2814;

    // 0x141f0ceea: lea eax, [r8 + 0x48]
    *(bytes<0>*)<sym> = t391;

    // 0x141f0ceee: and eax, edx
    *(bytes<0>*)<sym> = t392;

    // 0x141f0cef7: mov ecx, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x141f0cef9: and ecx, edx
    *(bytes<0>*)<sym> = t394;

    // 0x141f0cefb: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t395;
    *(uint8_t*)0x7fff001fedd2 = t396;
    *(uint8_t*)0x7fff001fedd1 = t397;
    *(uint32_t*)0x7fff001fedd0 = v2852;

    // 0x141f0cf00: cmp eax, 0x48
    *(bytes<0>*)<sym> = t398;

    // 0x141f0cf06: lea edx, [rcx + rbx]
    *(bytes<0>*)<sym> = t399;

    // 0x141f0cf1c: test edx, 0xffffff
    *(bytes<0>*)<sym> = t400;

    // 0x141f0cf26: and edi, ecx
    *(bytes<0>*)<sym> = t401;

    // 0x141f0cf28: add edi, r13d
    *(bytes<0>*)<sym> = t402;

    // 0x141f0cf49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3af64f40765a3b9d;

    // 0x141f0cf4c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141f0cf5a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3af64f40765a3b9e;

    // 0x141f0cf65: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2994;

    // 0x141f0cf83: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb4fa71c0785eb1;

    // 0x141f0cf89: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3040;

    // 0x141f0cf9d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb4fa71c0785eb2;

    // 0x141f0cfa4: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3070;

    // 0x141f0cfad: mov ecx, r8d
    *(bytes<0>*)<sym> = t386;

    // 0x141f0cfb0: and ecx, edi
    *(bytes<0>*)<sym> = t403;

    // 0x141f0cfb2: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t406;
    *(uint32_t*)0x7fff001fedf8 = v3088;

    // 0x141f0cfb5: lea ecx, [r8 + 0x30]
    *(bytes<0>*)<sym> = t407;

    // 0x141f0cfb9: and ecx, edi
    *(bytes<0>*)<sym> = t408;

    // 0x141f0cfbb: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141f0cfc6: mov r14d, edx
    *(bytes<0>*)<sym> = t409;

    // 0x141f0cfcc: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v3127;

    // 0x141f0cfd0: and r14d, edi
    *(bytes<0>*)<sym> = t417;

    // 0x141f0cfd3: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = t418;
    *(uint8_t*)0x7fff001fedf2 = t419;
    *(uint8_t*)0x7fff001fedf1 = t420;
    *(uint32_t*)0x7fff001fedf0 = v3150;

    // 0x141f0cfd9: cmp ecx, 0x30
    *(bytes<0>*)<sym> = t421;

    // 0x141f0cfdf: lea edi, [rdx + rsi]
    *(bytes<0>*)<sym> = t422;

    // 0x141f0cff3: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t423;
    *(uint8_t*)0x7fff001fee06 = t424;
    *(uint8_t*)0x7fff001fee05 = t425;
    *(uint8_t*)0x7fff001fee04 = t426;
    *(uint8_t*)0x7fff001fee03 = t427;
    *(uint8_t*)0x7fff001fee02 = t428;
    *(uint8_t*)0x7fff001fee01 = t429;
    *(uint64_t*)0x7fff001fee00 = v3203;

    // 0x141f0cffa: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t430;

    // 0x141f0d004: and r14d, edx
    *(bytes<0>*)<sym> = t431;

    // 0x141f0d007: add r14d, esi
    *(bytes<0>*)<sym> = t432;

    // 0x141f0d02e: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t433;
    *(uint8_t*)0x7fff001fedde = t434;
    *(uint8_t*)0x7fff001feddd = t435;
    *(uint8_t*)0x7fff001feddc = t436;
    *(uint8_t*)0x7fff001feddb = t437;
    *(uint8_t*)0x7fff001fedda = t438;
    *(uint8_t*)0x7fff001fedd9 = t439;
    *(uint64_t*)0x7fff001fedd8 = v3305;

    // 0x141f0d03e: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xbf;
    *(uint8_t*)0x7fff001fedce = 0x29;
    *(uint8_t*)0x7fff001fedcd = 0x59;
    *(uint8_t*)0x7fff001fedcc = 0x8f;
    *(uint8_t*)0x7fff001fedcb = 0xa;
    *(uint8_t*)0x7fff001fedca = 0xe7;
    *(uint8_t*)0x7fff001fedc9 = 0x65;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x141f0d042: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf2c4cada7736b88e;

    // 0x141f0d048: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3352;

    // 0x141f0d078: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t440;
    *(uint8_t*)0x7fff001fed6e = t441;
    *(uint8_t*)0x7fff001fed6d = t442;
    *(uint8_t*)0x7fff001fed6c = t443;
    *(uint8_t*)0x7fff001fed6b = t444;
    *(uint8_t*)0x7fff001fed6a = t445;
    *(uint8_t*)0x7fff001fed69 = t446;
    *(uint64_t*)0x7fff001fed68 = v3404;

    // 0x141f0d07f: lea r9d, [r8 + 0x50]
    *(bytes<0>*)<sym> = t447;

    // 0x141f0d088: and r9d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x141f0d08b: cmp r9d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t449;

    // 0x141f0d08f: mov eax, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x141f0d091: adc eax, 0
    *(bytes<0>*)<sym> = t450;

    // 0x141f0d09d: and ecx, edx
    *(bytes<0>*)<sym> = t451;

    // 0x141f0d0a3: cmp ecx, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x141f0d0a6: mov eax, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x141f0d0ad: movzx eax, ax
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x141f0d0d6: lea eax, [r8 + 0x38]
    *(bytes<0>*)<sym> = t456;

    // 0x141f0d0e3: and eax, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x141f0d0e6: cmp eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t458;

    // 0x141f0d0ed: adc esi, 0
    *(bytes<0>*)<sym> = t459;

    // 0x141f0d0f9: and ecx, r8d
    *(bytes<0>*)<sym> = t460;

    // 0x141f0d0fc: cmp ecx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t461;

    // 0x141f0d103: mov ecx, r12d
    *(bytes<0>*)<sym> = t462;

    // 0x141f0d10a: movzx ecx, cx
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x141f0d13d: lea ecx, [r15 + 0x58]
    *(bytes<0>*)<sym> = t465;

    // 0x141f0d146: and ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x141f0d148: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t467;

    // 0x141f0d14b: adc ebx, 0
    *(bytes<0>*)<sym> = t468;

    // 0x141f0d157: and eax, edx
    *(bytes<0>*)<sym> = t469;

    // 0x141f0d159: cmp eax, r14d
    *(bytes<0>*)<sym> = t470;

    // 0x141f0d161: movzx eax, r13w
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x141f0d187: lea eax, [r15 + 0x40]
    *(bytes<0>*)<sym> = t473;

    // 0x141f0d191: and eax, r11d
    *(bytes<0>*)<sym> = t474;

    // 0x141f0d194: cmp eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t475;

    // 0x141f0d19b: adc edx, 0
    *(bytes<0>*)<sym> = t476;

    // 0x141f0d1a7: and esi, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x141f0d1aa: cmp esi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t478;

    // 0x141f0d1ad: mov edx, r12d
    *(bytes<0>*)<sym> = t462;

    // 0x141f0d1bb: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x25;
    *(uint8_t*)0x7fff001fedf6 = 0x10;
    *(uint8_t*)0x7fff001fedf5 = 0x67;
    *(uint8_t*)0x7fff001fedf4 = 0x41;
    *(uint8_t*)0x7fff001fedf3 = 0xf0;
    *(uint8_t*)0x7fff001fedf2 = 0xa4;
    *(uint8_t*)0x7fff001fedf1 = 0x76;
    *(uint64_t*)0x7fff001fedf0 = v3897;

    // 0x141f0d1c3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t479;
    *(uint8_t*)0x7fff001fed7e = t480;
    *(uint8_t*)0x7fff001fed7d = t481;
    *(uint8_t*)0x7fff001fed7c = t482;
    *(uint8_t*)0x7fff001fed7b = t483;
    *(uint8_t*)0x7fff001fed7a = t484;
    *(uint8_t*)0x7fff001fed79 = t485;
    *(uint64_t*)0x7fff001fed78 = v3910;

    // 0x141f0d1ce: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t486;
    *(uint8_t*)0x7fff001fed76 = t487;
    *(uint8_t*)0x7fff001fed75 = t488;
    *(uint8_t*)0x7fff001fed74 = t489;
    *(uint8_t*)0x7fff001fed73 = t490;
    *(uint8_t*)0x7fff001fed72 = t491;
    *(uint8_t*)0x7fff001fed71 = t492;
    *(uint64_t*)0x7fff001fed70 = v3923;

    // 0x141f0d1dc: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3936;

    // 0x141f0d1e7: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3949;

    // 0x141f0d1f2: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3962;

    // 0x141f0d200: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t493;
    *(uint8_t*)0x7fff001fed66 = t494;
    *(uint8_t*)0x7fff001fed65 = t495;
    *(uint8_t*)0x7fff001fed64 = t496;
    *(uint8_t*)0x7fff001fed63 = t497;
    *(uint8_t*)0x7fff001fed62 = t498;
    *(uint8_t*)0x7fff001fed61 = t499;
    *(uint64_t*)0x7fff001fed60 = v3975;

    // 0x141f0d20e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t500;
    *(uint8_t*)0x7fff001fedd6 = t501;
    *(uint8_t*)0x7fff001fedd5 = t502;
    *(uint8_t*)0x7fff001fedd4 = t503;
    *(uint8_t*)0x7fff001fedd3 = t504;
    *(uint8_t*)0x7fff001fedd2 = t505;
    *(uint8_t*)0x7fff001fedd1 = t506;
    *(uint64_t*)0x7fff001fedd0 = v3988;

    // 0x141f0d219: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4001;

    // 0x141f0d225: movzx edx, dx
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x141f0d253: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t509;
    *(uint8_t*)0x7fff001fede6 = t510;
    *(uint8_t*)0x7fff001fede5 = t511;
    *(uint8_t*)0x7fff001fede4 = t512;
    *(uint8_t*)0x7fff001fede3 = t513;
    *(uint8_t*)0x7fff001fede2 = t514;
    *(uint8_t*)0x7fff001fede1 = t515;
    *(uint64_t*)0x7fff001fede0 = v4083;

    // 0x141f0d280: cmp esi, eax
    *(bytes<0>*)<sym> = 0xa50;

    // 0x141f0d295: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0d29b: mov qword ptr [rdi + r9], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v4016;

    // 0x141f0d2d4: cmp edi, eax
    *(bytes<0>*)<sym> = 0xaca8;

    // 0x141f0d2e8: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f0d2fd: lea ecx, [r15 + 0x70]
    *(bytes<0>*)<sym> = t516;

    // 0x141f0d301: and ecx, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x141f0d303: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0xa;
    *(uint64_t*)0x7fff001fed80 = v4245;

    // 0x141f0d310: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0xa2;
    *(uint64_t*)0x7fff001fedd8 = v4399;

    // 0x141f0d331: cmp ecx, 0x70
    *(bytes<0>*)<sym> = t518;

    // 0x141f0d33b: add edi, eax
    *(bytes<0>*)<sym> = t519;

    // 0x141f0d34c: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t520;

    // 0x141f0d357: and edi, eax
    *(bytes<0>*)<sym> = t521;

    // 0x141f0d359: add edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t522;

    // 0x141f0d548: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x47 = 0x0;
    *(uint8_t*)0x46 = 0x0;
    *(uint8_t*)0x45 = 0x0;
    *(uint8_t*)0x44 = 0x0;
    *(uint8_t*)0x43 = 0x0;
    *(uint8_t*)0x42 = 0x0;
    *(uint8_t*)0x41 = 0xac;
    *(uint64_t*)0x40 = v4424;

    // 0x141f0d563: cmp r12, rcx
    *(bytes<0>*)<sym> = t523;

    // 0x141f0d592: and r10d, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141f0d595: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t525;
    *(uint8_t*)0x7fff001fee06 = t526;
    *(uint8_t*)0x7fff001fee05 = t527;
    *(uint8_t*)0x7fff001fee04 = t528;
    *(uint8_t*)0x7fff001fee03 = t529;
    *(uint8_t*)0x7fff001fee02 = t530;
    *(uint8_t*)0x7fff001fee01 = t531;
    *(uint64_t*)0x7fff001fee00 = v5195;

    // 0x141f0d5df: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x9d;
    *(uint8_t*)0x7fff001fed95 = 0x4e;
    *(uint8_t*)0x7fff001fed94 = 0xde;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0x7e;
    *(uint8_t*)0x7fff001fed91 = 0xf5;
    *(uint64_t*)0x7fff001fed90 = v5284;

    // 0x141f0d625: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xab;
    *(uint8_t*)0x7fff001fedee = 0x7b;
    *(uint8_t*)0x7fff001feded = 0x48;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0xf4;
    *(uint8_t*)0x7fff001fede9 = 0x86;
    *(uint64_t*)0x7fff001fede8 = v5364;

    // 0x141f0d649: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5409;

    // 0x141f0d696: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v4785;

    // 0x141f0d6b6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x7a;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0x80;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x6;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0x15;
    *(uint64_t*)0x7fff001fed98 = v5534;

    // 0x141f0d6cd: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5558;

    // 0x141f0d700: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x94;
    *(uint8_t*)0x7fff001fed8e = 0x7f;
    *(uint8_t*)0x7fff001fed8d = 0xd9;
    *(uint8_t*)0x7fff001fed8c = 0xfb;
    *(uint8_t*)0x7fff001fed8b = 0x3e;
    *(uint8_t*)0x7fff001fed8a = 0xf5;
    *(uint8_t*)0x7fff001fed89 = 0x86;
    *(uint64_t*)0x7fff001fed88 = v5629;

    // 0x141f0d823: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5969;

    // 0x141f0d85b: and r11d, esi
    *(bytes<0>*)<sym> = t532;

    // 0x141f0d861: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v6043;

    // 0x141f0d995: cmp r15, rax
    *(bytes<0>*)<sym> = 0x862bcbe54f881a3f;

    // 0x141f0da21: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6596;

    // 0x141f0da45: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t540;
    *(uint8_t*)0x7fff001fee0e = t541;
    *(uint8_t*)0x7fff001fee0d = t542;
    *(uint8_t*)0x7fff001fee0c = t543;
    *(uint8_t*)0x7fff001fee0b = t544;
    *(uint8_t*)0x7fff001fee0a = t545;
    *(uint8_t*)0x7fff001fee09 = t546;
    *(uint64_t*)0x7fff001fee08 = v6643;

    // 0x141f0dbd4: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t547;
    *(uint8_t*)0x7fff001fee46 = t548;
    *(uint8_t*)0x7fff001fee45 = t549;
    *(uint8_t*)0x7fff001fee44 = t550;
    *(uint8_t*)0x7fff001fee43 = t551;
    *(uint8_t*)0x7fff001fee42 = t552;
    *(uint8_t*)0x7fff001fee41 = t553;
    *(uint64_t*)0x7fff001fee40 = v6567;

    // 0x141f0dbd8: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t554;
    *(uint8_t*)0x7fff001fee4e = t555;
    *(uint8_t*)0x7fff001fee4d = t556;
    *(uint8_t*)0x7fff001fee4c = t557;
    *(uint8_t*)0x7fff001fee4b = t558;
    *(uint8_t*)0x7fff001fee4a = t559;
    *(uint8_t*)0x7fff001fee49 = t560;
    *(uint64_t*)0x7fff001fee48 = v6729;

    // 0x141f0dbe1: mov qword ptr [r12 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t561;
    *(uint8_t*)0x7fff001fee96 = t562;
    *(uint8_t*)0x7fff001fee95 = t563;
    *(uint8_t*)0x7fff001fee94 = t564;
    *(uint8_t*)0x7fff001fee93 = t565;
    *(uint8_t*)0x7fff001fee92 = t566;
    *(uint8_t*)0x7fff001fee91 = t567;
    *(uint64_t*)0x7fff001fee90 = v7168;

    // 0x141f0dbe6: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t568;
    *(uint8_t*)0x7fff001fef36 = t569;
    *(uint8_t*)0x7fff001fef35 = t570;
    *(uint8_t*)0x7fff001fef34 = t571;
    *(uint8_t*)0x7fff001fef33 = t572;
    *(uint8_t*)0x7fff001fef32 = t573;
    *(uint8_t*)0x7fff001fef31 = t574;
    *(uint64_t*)0x7fff001fef30 = v6843;

    // 0x141f0dc17: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t575;
    *(uint8_t*)0x7fff001fef96 = t576;
    *(uint8_t*)0x7fff001fef95 = t577;
    *(uint8_t*)0x7fff001fef94 = t578;
    *(uint8_t*)0x7fff001fef93 = t579;
    *(uint8_t*)0x7fff001fef92 = t580;
    *(uint8_t*)0x7fff001fef91 = t581;
    *(uint64_t*)0x7fff001fef90 = v7242;

    // 0x141f0dc69: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t582;
    *(uint8_t*)0x7fff001fefb6 = t583;
    *(uint8_t*)0x7fff001fefb5 = t584;
    *(uint8_t*)0x7fff001fefb4 = t585;
    *(uint8_t*)0x7fff001fefb3 = t586;
    *(uint8_t*)0x7fff001fefb2 = t587;
    *(uint8_t*)0x7fff001fefb1 = t588;
    *(uint64_t*)0x7fff001fefb0 = v7329;

    // 0x141f0dc98: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x61;
    *(uint8_t*)0x7fff001fefde = 0xbb;
    *(uint8_t*)0x7fff001fefdd = 0xbb;
    *(uint8_t*)0x7fff001fefdc = 0x62;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x16;
    *(uint8_t*)0x7fff001fefd9 = 0x61;
    *(uint64_t*)0x7fff001fefd8 = v7372;

    // 0x1403faf4e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1403faf53;

    // 0x1403faf5b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1403faf5f;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t589;
    *(uint8_t*)0x7fff001feff6 = t590;
    *(uint8_t*)0x7fff001feff5 = t591;
    *(uint8_t*)0x7fff001feff4 = t592;
    *(uint8_t*)0x7fff001feff3 = t593;
    *(uint8_t*)0x7fff001feff2 = t594;
    *(uint8_t*)0x7fff001feff1 = t595;
    *(uint64_t*)0x7fff001feff0 = v7589;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t596;
    *(uint8_t*)0x7fff001fefee = t597;
    *(uint8_t*)0x7fff001fefed = t598;
    *(uint8_t*)0x7fff001fefec = t599;
    *(uint8_t*)0x7fff001fefeb = t600;
    *(uint8_t*)0x7fff001fefea = t601;
    *(uint8_t*)0x7fff001fefe9 = t602;
    *(uint64_t*)0x7fff001fefe8 = v7621;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t603;
    *(uint8_t*)0x7fff001fefe6 = t604;
    *(uint8_t*)0x7fff001fefe5 = t605;
    *(uint8_t*)0x7fff001fefe4 = t606;
    *(uint8_t*)0x7fff001fefe3 = t607;
    *(uint8_t*)0x7fff001fefe2 = t608;
    *(uint8_t*)0x7fff001fefe1 = t609;
    *(uint64_t*)0x7fff001fefe0 = v7619;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;
```
