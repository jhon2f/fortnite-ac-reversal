# Devirtualized pseudocode — chain driver_1404516f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404516f8` |
| seed | `0xa862f3161df02828` |
| insns_emulated | `3507` |
| expected_insns | `834` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x54111c6562818423` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 787 |
| raw mem_writes | 6306 |
| stmts after lifting | 1955 |
| constant-only writes before fold | 1052 |
| constant-only writes after fold  | 1052 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 505 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.50 |

## Final register state (meta.final_regs)

```
   rax = 0x54111c6562816fbd
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x54111c6562818425
```

## CSE common sub-expressions

```
    t1 = (v2824 & v2822)
    t2 = (0x540 + v2818)
    t3 = (v2833 & v2822)
    t4 = (v2842 >> 0x21)
    t5 = zext<?>(v2861)
    t6 = (v2862 << 0x21)
    t7 = (v2870 | v2835)
    t8 = (v2914 - v2877)
    t9 = (v2973 ^ v2971)
   t10 = (v2975 * v2971)
   t11 = (v2986 >> 0x3c)
   t12 = (v2995 >> 0x20)
   t13 = (v2997 >> (zext<64>(extract<7:0>(v2988)) & 0x3f))
   t14 = (v3004 ^ v2982)
   t15 = (v3022 ^ v3020)
   t16 = (v3024 * v3020)
   t17 = (v3035 >> 0x3c)
   t18 = (v3044 >> 0x20)
   t19 = (v3046 >> (zext<64>(extract<7:0>(v3037)) & 0x3f))
   t20 = (v3018 * v2971)
   t21 = (v3053 ^ v3031)
   t22 = (v3064 * v3020)
   t23 = (v3071 ^ v3060)
   t24 = (v3082 ^ v3075)
   t25 = concat(0x0, ((v3096 == 0) ? 0x1 : 0x0))
   t26 = (v3135 ^ v3122)
   t27 = (v3137 * v3122)
   t28 = (v3148 >> 0x3c)
   t29 = (v3157 >> 0x20)
   t30 = (v3159 >> (zext<64>(extract<7:0>(v3150)) & 0x3f))
   t31 = (v3166 ^ v3144)
   t32 = (v3173 * v3122)
   t33 = (v3180 ^ v3060)
   t34 = (v3202 ^ v3195)
   t35 = concat(0x0, ((v3216 == 0) ? 0x1 : 0x0))
   t36 = (v3233 ^ v3231)
   t37 = (v3235 * v3231)
   t38 = (v3246 >> 0x3c)
   t39 = (v3255 >> 0x20)
   t40 = (v3257 >> (zext<64>(extract<7:0>(v3248)) & 0x3f))
   t41 = (v3264 ^ v3242)
   t42 = (v3271 * v3231)
   t43 = (v3278 ^ v3060)
   t44 = concat(0x0, ((v3311 == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, ((v3311 == 0) ? 0x1 : 0x0))
   t46 = (v3699 ^ v3697)
   t47 = (v3701 * v3697)
   t48 = (v3712 >> 0x3c)
   t49 = (v3721 >> 0x20)
   t50 = (v3723 >> (zext<64>(extract<7:0>(v3714)) & 0x3f))
   t51 = (v3730 ^ v3708)
   t52 = (v3746 ^ v3744)
   t53 = (v3748 * v3744)
   t54 = (v3759 >> 0x3c)
   t55 = (v3768 >> 0x20)
   t56 = (v3770 >> (zext<64>(extract<7:0>(v3761)) & 0x3f))
   t57 = (v3737 * v3697)
   t58 = (v3777 ^ v3755)
   t59 = (v3788 * v3744)
   t60 = (v3784 ^ v3795)
   t61 = (v3819 ^ v3806)
   t62 = (v3821 * v3806)
   t63 = (v3832 >> 0x3c)
   t64 = (v3841 >> 0x20)
   t65 = (v3843 >> (zext<64>(extract<7:0>(v3834)) & 0x3f))
   t66 = (v3857 ^ v3799)
   t67 = (v3850 ^ v3828)
   t68 = (v3866 * v3806)
   t69 = (v3873 ^ v3795)
   t70 = (v3895 ^ v3877)
   t71 = (v3897 | v3859)
   t72 = concat(extract<63:8>(v3913), ((v3918 == 1) ? 0x1 : 0x0))
   t73 = (v3924 ^ v3922)
   t74 = (v3926 * v3922)
   t75 = (v3937 >> 0x3c)
   t76 = (v3946 >> 0x20)
   t77 = (v3948 >> (zext<64>(extract<7:0>(v3939)) & 0x3f))
   t78 = (v3955 ^ v3933)
   t79 = (v3962 * v3922)
   t80 = concat(extract<63:8>(v3913), 0x0)
   t81 = (v3969 ^ v3795)
   t82 = concat(0x0, ((v4002 == 1) ? 0x1 : 0x0))
   t83 = (v3229 | v3326)
   t84 = (v4348 | v4341)
   t85 = (v4350 | v4390)
   t86 = (v4440 * v4422)
   t87 = (v4446 + v4442)
   t88 = (v4606 + v2057)
   t89 = (v4456 * v2058)
   t90 = (v5471 ^ v5469)
   t91 = (v5473 * v5469)
   t92 = (v5484 >> 0x3c)
   t93 = (v5493 >> 0x20)
   t94 = (v5495 >> (zext<64>(extract<7:0>(v5486)) & 0x3f))
   t95 = (v5502 ^ v5480)
   t96 = (v5509 * v5469)
   t97 = (v5516 ^ v3060)
   t98 = (v5527 + v5520)
   t99 = (v5544 | v3091)
  t100 = concat(0x0, ((v5551 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5597)
  t102 = (v5529 * v5598)
  t103 = (v5627 - v5623)
  t104 = (v5637 + v5623)
  t105 = (v5649 - v5641)
  t106 = (v5659 + v5651)
  t107 = (v5673 - v5641)
  t108 = (v5693 ^ v5691)
  t109 = (v5695 * v5691)
  t110 = (v5706 >> 0x3c)
  t111 = (v5715 >> 0x20)
  t112 = (v5717 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
  t113 = (v5724 ^ v5702)
  t114 = (v5731 * v5691)
  t115 = (v5738 ^ v3795)
  t116 = (v5753 - v5641)
  t117 = (v5819 + v5771)
  t118 = (v5851 - v5641)
  t119 = (v5885 + v5877)
  t120 = (v5641 + v5208)
  t121 = (v5927 + v5919)
  t122 = (v5981 + v4613)
  t123 = (v5973 & v5983)
  t124 = -(v5991)
  t125 = (v5221 - v5991)
  t126 = (v6031 * v5598)
  t127 = (v5991 + v6033)
  t128 = (v6015 - v6033)
  t129 = (v6023 - v6033)
  t130 = (v6037 + v6063)
  t131 = (v6053 - v6063)
  t132 = (v6137 | v5598)
  t133 = (v5983 >> 0x21)
  t134 = (v6230 - v6223)
  t135 = (v6232 * v6173)
  t136 = (v6240 + v6223)
  t137 = (v6278 ^ v5262)
  t138 = (v6293 - v6286)
  t139 = (v6295 * v6173)
  t140 = (v6303 + v6286)
  t141 = (v6338 * v6139)
  t142 = (v6199 + v6340)
  t143 = (v6346 - v6352)
  t144 = (v6354 + v6336)
  t145 = (v6336 - v6370)
  t146 = (v6382 - v6352)
  t147 = (v6384 + v6348)
  t148 = (v6328 + v6374)
  t149 = (v6413 - v6340)
  t150 = (v6374 + v6441)
  t151 = (v6443 - v6199)
  t152 = (v6451 - v6340)
  t153 = (v6370 + v6352)
  t154 = (v6507 + v6499)
  t155 = (v6542 * v4422)
  t156 = (v6548 + v6544)
  t157 = (v6550 * v5262)
  t158 = (v6640 - v6633)
  t159 = (v6642 * v6166)
  t160 = (v6650 + v6633)
  t161 = (v5616 - v5520)
  t162 = (v6681 + v6673)
  t163 = (v6441 - v6697)
  t164 = (v6701 - v6699)
  t165 = (v6717 + v6709)
  t166 = (v5840 - v6697)
  t167 = (v6749 + v6741)
  t168 = (v5520 + v6699)
  t169 = (v6783 + v6775)
  t170 = (v6832 + v5742)
  t171 = (v6859 * v6861)
  t172 = (v6867 * v6861)
  t173 = (v6873 + v6869)
  t174 = (v6869 - v6883)
  t175 = (v6895 + v6887)
  t176 = (v6917 + v6909)
  t177 = (v6939 + v6931)
  t178 = (v6961 + v6953)
  t179 = (v6863 + v6818)
  t180 = (v6975 + v6883)
  t181 = (v7023 + v7015)
  t182 = (v7025 + v5943)
  t183 = extract<63:56>(v2048)
  t184 = extract<55:48>(v2048)
  t185 = extract<47:40>(v2048)
  t186 = extract<39:32>(v2048)
  t187 = extract<31:24>(v2048)
  t188 = extract<23:16>(v2048)
  t189 = extract<15:8>(v2048)
  t190 = extract<63:56>(v2050)
  t191 = extract<55:48>(v2050)
  t192 = extract<47:40>(v2050)
  t193 = extract<39:32>(v2050)
  t194 = extract<31:24>(v2050)
  t195 = extract<23:16>(v2050)
  t196 = extract<15:8>(v2050)
  t197 = extract<63:56>(v2054)
  t198 = extract<55:48>(v2054)
  t199 = extract<47:40>(v2054)
  t200 = extract<39:32>(v2054)
  t201 = extract<31:24>(v2054)
  t202 = extract<23:16>(v2054)
  t203 = extract<15:8>(v2054)
  t204 = extract<63:56>(v2058)
  t205 = extract<55:48>(v2058)
  t206 = extract<47:40>(v2058)
  t207 = extract<39:32>(v2058)
  t208 = extract<31:24>(v2058)
  t209 = extract<23:16>(v2058)
  t210 = extract<15:8>(v2058)
  t211 = extract<63:56>(v2056)
  t212 = extract<55:48>(v2056)
  t213 = extract<47:40>(v2056)
  t214 = extract<39:32>(v2056)
  t215 = extract<31:24>(v2056)
  t216 = extract<23:16>(v2056)
  t217 = extract<15:8>(v2056)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2055)
  t233 = extract<55:48>(v2055)
  t234 = extract<47:40>(v2055)
  t235 = extract<39:32>(v2055)
  t236 = extract<31:24>(v2055)
  t237 = extract<23:16>(v2055)
  t238 = extract<15:8>(v2055)
  t239 = extract<63:56>(v2057)
  t240 = extract<55:48>(v2057)
  t241 = extract<47:40>(v2057)
  t242 = extract<39:32>(v2057)
  t243 = extract<31:24>(v2057)
  t244 = extract<23:16>(v2057)
  t245 = extract<15:8>(v2057)
  t246 = extract<63:56>(v2403)
  t247 = extract<55:48>(v2403)
  t248 = extract<47:40>(v2403)
  t249 = extract<39:32>(v2403)
  t250 = extract<31:24>(v2403)
  t251 = extract<23:16>(v2403)
  t252 = extract<15:8>(v2403)
  t253 = extract<63:56>(v2059)
  t254 = extract<55:48>(v2059)
  t255 = extract<47:40>(v2059)
  t256 = extract<39:32>(v2059)
  t257 = extract<31:24>(v2059)
  t258 = extract<23:16>(v2059)
  t259 = extract<15:8>(v2059)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = (v2835 - v2826)
  t268 = (extract<31:0>(v2846) + zext<?>(v2855))
  t269 = extract<63:56>(v2877)
  t270 = extract<55:48>(v2877)
  t271 = extract<47:40>(v2877)
  t272 = extract<39:32>(v2877)
  t273 = extract<31:24>(v2877)
  t274 = extract<23:16>(v2877)
  t275 = extract<15:8>(v2877)
  t276 = extract<63:56>(v2924)
  t277 = extract<55:48>(v2924)
  t278 = extract<47:40>(v2924)
  t279 = extract<39:32>(v2924)
  t280 = extract<31:24>(v2924)
  t281 = extract<23:16>(v2924)
  t282 = extract<15:8>(v2924)
  t283 = extract<63:56>(v3091)
  t284 = extract<55:48>(v3091)
  t285 = extract<47:40>(v3091)
  t286 = extract<39:32>(v3091)
  t287 = extract<31:24>(v3091)
  t288 = extract<23:16>(v3091)
  t289 = extract<15:8>(v3091)
  t290 = extract<63:56>(v2844)
  t291 = extract<55:48>(v2844)
  t292 = extract<47:40>(v2844)
  t293 = extract<39:32>(v2844)
  t294 = extract<31:24>(v2844)
  t295 = extract<23:16>(v2844)
  t296 = extract<15:8>(v2844)
  t297 = extract<63:56>(v3060)
  t298 = extract<55:48>(v3060)
  t299 = extract<47:40>(v3060)
  t300 = extract<39:32>(v3060)
  t301 = extract<31:24>(v3060)
  t302 = extract<23:16>(v3060)
  t303 = extract<15:8>(v3060)
  t304 = extract<63:56>(v3211)
  t305 = extract<55:48>(v3211)
  t306 = extract<47:40>(v3211)
  t307 = extract<39:32>(v3211)
  t308 = extract<31:24>(v3211)
  t309 = extract<23:16>(v3211)
  t310 = extract<15:8>(v3211)
  t311 = (v3282 - v3289)
  t312 = extract<63:56>(v3695)
  t313 = extract<55:48>(v3695)
  t314 = extract<47:40>(v3695)
  t315 = extract<39:32>(v3695)
  t316 = extract<31:24>(v3695)
  t317 = extract<23:16>(v3695)
  t318 = extract<15:8>(v3695)
  t319 = extract<63:56>(v3795)
  t320 = extract<55:48>(v3795)
  t321 = extract<47:40>(v3795)
  t322 = extract<39:32>(v3795)
  t323 = extract<31:24>(v3795)
  t324 = extract<23:16>(v3795)
  t325 = extract<15:8>(v3795)
  t326 = (v3980 - v3987)
  t327 = extract<63:56>(v4422)
  t328 = extract<55:48>(v4422)
  t329 = extract<47:40>(v4422)
  t330 = extract<39:32>(v4422)
  t331 = extract<31:24>(v4422)
  t332 = extract<23:16>(v4422)
  t333 = extract<15:8>(v4422)
  t334 = extract<63:56>(v4613)
  t335 = extract<55:48>(v4613)
  t336 = extract<47:40>(v4613)
  t337 = extract<39:32>(v4613)
  t338 = extract<31:24>(v4613)
  t339 = extract<23:16>(v4613)
  t340 = extract<15:8>(v4613)
  t341 = extract<63:56>(v4632)
  t342 = extract<55:48>(v4632)
  t343 = extract<47:40>(v4632)
  t344 = extract<39:32>(v4632)
  t345 = extract<31:24>(v4632)
  t346 = extract<23:16>(v4632)
  t347 = extract<15:8>(v4632)
  t348 = extract<63:56>(v5223)
  t349 = extract<55:48>(v5223)
  t350 = extract<47:40>(v5223)
  t351 = extract<39:32>(v5223)
  t352 = extract<31:24>(v5223)
  t353 = extract<23:16>(v5223)
  t354 = extract<15:8>(v5223)
  t355 = extract<63:56>(v5249)
  t356 = extract<55:48>(v5249)
  t357 = extract<47:40>(v5249)
  t358 = extract<39:32>(v5249)
  t359 = extract<31:24>(v5249)
  t360 = extract<23:16>(v5249)
  t361 = extract<15:8>(v5249)
  t362 = extract<63:56>(v5262)
  t363 = extract<55:48>(v5262)
  t364 = extract<47:40>(v5262)
  t365 = extract<39:32>(v5262)
  t366 = extract<31:24>(v5262)
  t367 = extract<23:16>(v5262)
  t368 = extract<15:8>(v5262)
  t369 = extract<63:56>(v5275)
  t370 = extract<55:48>(v5275)
  t371 = extract<47:40>(v5275)
  t372 = extract<39:32>(v5275)
  t373 = extract<31:24>(v5275)
  t374 = extract<23:16>(v5275)
  t375 = extract<15:8>(v5275)
  t376 = (extract<31:0>(v5595) & extract<31:0>(v5553))
  t377 = extract<63:56>(v5943)
  t378 = extract<55:48>(v5943)
  t379 = extract<47:40>(v5943)
  t380 = extract<39:32>(v5943)
  t381 = extract<31:24>(v5943)
  t382 = extract<23:16>(v5943)
  t383 = extract<15:8>(v5943)
  t384 = extract<63:56>(v6105)
  t385 = extract<55:48>(v6105)
  t386 = extract<47:40>(v6105)
  t387 = extract<39:32>(v6105)
  t388 = extract<31:24>(v6105)
  t389 = extract<23:16>(v6105)
  t390 = extract<15:8>(v6105)
  t391 = extract<63:56>(v5598)
  t392 = extract<55:48>(v5598)
  t393 = extract<47:40>(v5598)
  t394 = extract<39:32>(v5598)
  t395 = extract<31:24>(v5597)
  t396 = extract<23:16>(v5597)
  t397 = extract<15:8>(v5597)
  t398 = extract<63:56>(v6166)
  t399 = extract<55:48>(v6166)
  t400 = extract<47:40>(v6166)
  t401 = extract<39:32>(v6166)
  t402 = extract<31:24>(v6166)
  t403 = extract<23:16>(v6166)
  t404 = extract<15:8>(v6166)
  t405 = extract<63:56>(v6244)
  t406 = extract<55:48>(v6244)
  t407 = extract<47:40>(v6244)
  t408 = extract<39:32>(v6244)
  t409 = extract<31:24>(v6244)
  t410 = extract<23:16>(v6244)
  t411 = extract<15:8>(v6244)
  t412 = extract<63:56>(v6263)
  t413 = extract<55:48>(v6263)
  t414 = extract<47:40>(v6263)
  t415 = extract<39:32>(v6263)
  t416 = extract<31:24>(v6263)
  t417 = extract<23:16>(v6263)
  t418 = extract<15:8>(v6263)
  t419 = extract<63:56>(v6307)
  t420 = extract<55:48>(v6307)
  t421 = extract<47:40>(v6307)
  t422 = extract<39:32>(v6307)
  t423 = extract<31:24>(v6307)
  t424 = extract<23:16>(v6307)
  t425 = extract<15:8>(v6307)
  t426 = extract<63:56>(v6523)
  t427 = extract<55:48>(v6523)
  t428 = extract<47:40>(v6523)
  t429 = extract<39:32>(v6523)
  t430 = extract<31:24>(v6523)
  t431 = extract<23:16>(v6523)
  t432 = extract<15:8>(v6523)
  t433 = extract<63:56>(v6558)
  t434 = extract<55:48>(v6558)
  t435 = extract<47:40>(v6558)
  t436 = extract<39:32>(v6558)
  t437 = extract<31:24>(v6558)
  t438 = extract<23:16>(v6558)
  t439 = extract<15:8>(v6558)
  t440 = extract<63:56>(v6654)
  t441 = extract<55:48>(v6654)
  t442 = extract<47:40>(v6654)
  t443 = extract<39:32>(v6654)
  t444 = extract<31:24>(v6654)
  t445 = extract<23:16>(v6654)
  t446 = extract<15:8>(v6654)
  t447 = extract<63:56>(v6799)
  t448 = extract<55:48>(v6799)
  t449 = extract<47:40>(v6799)
  t450 = extract<39:32>(v6799)
  t451 = extract<31:24>(v6799)
  t452 = extract<23:16>(v6799)
  t453 = extract<15:8>(v6799)
  t454 = extract<63:56>(v6840)
  t455 = extract<55:48>(v6840)
  t456 = extract<47:40>(v6840)
  t457 = extract<39:32>(v6840)
  t458 = extract<31:24>(v6840)
  t459 = extract<23:16>(v6840)
  t460 = extract<15:8>(v6840)
  t461 = extract<7:0>(v7101)
  t462 = (0x2 * extract<7:0>(v7101))
  t463 = (0x3 * extract<7:0>(v7101))
  t464 = (0x4 * extract<7:0>(v7101))
  t465 = (0x5 * extract<7:0>(v7101))
  t466 = (0x6 * extract<7:0>(v7101))
  t467 = (0x7 * extract<7:0>(v7101))
  t468 = (0x8 * extract<7:0>(v7101))
  t469 = (0x9 * extract<7:0>(v7101))
  t470 = (0xa * extract<7:0>(v7101))
  t471 = (0xb * extract<7:0>(v7101))
  t472 = (0xc * extract<7:0>(v7101))
  t473 = (0xd * extract<7:0>(v7101))
  t474 = (0xe * extract<7:0>(v7101))
  t475 = (0xf * extract<7:0>(v7101))
  t476 = (0x10 * extract<7:0>(v7101))
  t477 = (0x11 * extract<7:0>(v7101))
  t478 = (0x12 * extract<7:0>(v7101))
  t479 = (0x13 * extract<7:0>(v7101))
  t480 = (0x14 * extract<7:0>(v7101))
  t481 = (0x15 * extract<7:0>(v7101))
  t482 = (0x16 * extract<7:0>(v7101))
  t483 = (0x17 * extract<7:0>(v7101))
  t484 = (0x18 * extract<7:0>(v7101))
  t485 = (0x19 * extract<7:0>(v7101))
  t486 = (0x1a * extract<7:0>(v7101))
  t487 = (0x1b * extract<7:0>(v7101))
  t488 = (0x1c * extract<7:0>(v7101))
  t489 = (0x1d * extract<7:0>(v7101))
  t490 = (0x1e * extract<7:0>(v7101))
  t491 = (0x1f * extract<7:0>(v7101))
  t492 = (0x20 * extract<7:0>(v7101))
  t493 = (0x21 * extract<7:0>(v7101))
  t494 = (0x22 * extract<7:0>(v7101))
  t495 = (0x23 * extract<7:0>(v7101))
  t496 = (0x24 * extract<7:0>(v7101))
  t497 = (0x25 * extract<7:0>(v7101))
  t498 = (0x26 * extract<7:0>(v7101))
  t499 = (0x27 * extract<7:0>(v7101))
  t500 = (0x28 * extract<7:0>(v7101))
  t501 = (0x29 * extract<7:0>(v7101))
  t502 = (0x2a * extract<7:0>(v7101))
  t503 = (0x2b * extract<7:0>(v7101))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423d41ca: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140183a77: mov rbp, rsp
    rbp = v2796;

    // 0x140183a81: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x140183a86: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x140183a98: mov rax, rsi
    rax = v2818;

    // 0x140183a9b: and rax, rdx
    rax = t1;

    // 0x140183a9e: lea rcx, [rsi + 0x540]
    rcx = t2;

    // 0x140183aa5: and rcx, rdx
    rcx = t3;

    // 0x140183aa8: mov rdx, rsi
    rdx = v2818;

    // 0x140183aab: mov r8, rsi
    r8 = v2818;

    // 0x140183aae: shr rdx, 0x21
    rdx = t4;

    // 0x140183ab5: adc edx, 0
    rdx = t5;

    // 0x140183ab8: shl rdx, 0x21
    rdx = t6;

    // 0x140183abc: or rdx, rcx
    rdx = t7;

    // 0x140183adc: sub rax, rdx
    rax = t8;

    // 0x140183adf: imul rax, rcx
    rax = v2916;

    // 0x140183ae7: mov r10, rcx
    r10 = v2912;

    // 0x140183b0a: mov rdx, rsi
    rdx = v2818;

    // 0x140183b0d: xor rdx, rax
    rdx = t9;

    // 0x140183b10: imul rdx, rax
    rdx = t10;

    // 0x140183b14: mov rcx, rdx
    rcx = v2982;

    // 0x140183b17: shr rcx, 0x3c
    rcx = t11;

    // 0x140183b1b: mov rsi, rdx
    rsi = v2982;

    // 0x140183b1e: shr rsi, 0x20
    rsi = t12;

    // 0x140183b22: shr rsi, cl
    rsi = t13;

    // 0x140183b25: xor rsi, rdx
    rsi = t14;

    // 0x140183b28: mov r9, rsi
    r9 = v3011;

    // 0x140183b35: mov rsi, r8
    rsi = v2844;

    // 0x140183b38: xor rsi, rdx
    rsi = t15;

    // 0x140183b3b: imul rsi, rdx
    rsi = t16;

    // 0x140183b3f: mov rcx, rsi
    rcx = v3031;

    // 0x140183b42: shr rcx, 0x3c
    rcx = t17;

    // 0x140183b46: mov rdi, rsi
    rdi = v3031;

    // 0x140183b49: shr rdi, 0x20
    rdi = t18;

    // 0x140183b4d: shr rdi, cl
    rdi = t19;

    // 0x140183b50: imul r9, rax
    r9 = t20;

    // 0x140183b54: xor rdi, rsi
    rdi = t21;

    // 0x140183b57: imul rdi, rdx
    rdi = t22;

    // 0x140183b5b: xor rdi, r9
    rdi = t23;

    // 0x140183b6a: xor rax, rdi
    rax = t24;

    // 0x140183b74: setne cl
    rcx = t25;

    // 0x140183b8c: mov rdx, r8
    rdx = v2844;

    // 0x140183b8f: xor rdx, rax
    rdx = t26;

    // 0x140183b92: imul rdx, rax
    rdx = t27;

    // 0x140183b96: mov rcx, rdx
    rcx = v3144;

    // 0x140183b99: shr rcx, 0x3c
    rcx = t28;

    // 0x140183b9d: mov rsi, rdx
    rsi = v3144;

    // 0x140183ba0: shr rsi, 0x20
    rsi = t29;

    // 0x140183ba4: shr rsi, cl
    rsi = t30;

    // 0x140183ba7: xor rsi, rdx
    rsi = t31;

    // 0x140183baa: imul rsi, rax
    rsi = t32;

    // 0x140183bb5: xor rsi, r9
    rsi = t33;

    // 0x140183bc5: xor rax, rsi
    rax = t34;

    // 0x140183bcf: setne r15b
    r15 = t35;

    // 0x140183bdd: mov rsi, r8
    rsi = v2844;

    // 0x140183be0: xor rsi, rdx
    rsi = t36;

    // 0x140183be3: imul rsi, rdx
    rsi = t37;

    // 0x140183be7: mov rcx, rsi
    rcx = v3242;

    // 0x140183bea: shr rcx, 0x3c
    rcx = t38;

    // 0x140183bee: mov rdi, rsi
    rdi = v3242;

    // 0x140183bf1: shr rdi, 0x20
    rdi = t39;

    // 0x140183bf5: shr rdi, cl
    rdi = t40;

    // 0x140183bf8: xor rdi, rsi
    rdi = t41;

    // 0x140183bfb: imul rdi, rdx
    rdi = t42;

    // 0x140183bff: xor rdi, r9
    rdi = t43;

    // 0x140183c14: sete al
    rax = t44;

    // 0x140183c1b: setne r11b
    r11 = t45;

    // 0x140183c1f: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140183c31: mov rdi, rax
    rdi = v3328;

    // 0x140183c34: mov rdx, rax
    rdx = v3328;

    // 0x140183c37: xor rdi, rsi
    rdi = v3330;

    // 0x140183c3e: mov rcx, rdi
    rcx = v3343;

    // 0x140183c45: mov rax, rdi
    rax = v3343;

    // 0x140183c5c: mov r9, rdx
    r9 = v3334;

    // 0x140183c5f: xor r9, r8
    r9 = v3379;

    // 0x140183c66: mov rcx, r9
    rcx = v3390;

    // 0x140183c6d: mov rdi, r9
    rdi = v3390;

    // 0x140183c8f: mov r8, rdx
    r8 = v3334;

    // 0x140183c96: xor r8, rsi
    r8 = v3441;

    // 0x140183c9d: mov rcx, r8
    rcx = v3463;

    // 0x140183ca4: mov r9, r8
    r9 = v3463;

    // 0x140183cc5: mov r14, rax
    r14 = v3419;

    // 0x140183cfe: mov r8, rdx
    r8 = v3334;

    // 0x140183d01: xor r8, rdi
    r8 = v3592;

    // 0x140183d08: mov rcx, r8
    rcx = v3603;

    // 0x140183d0f: mov r9, r8
    r9 = v3603;

    // 0x140183d16: shr r9, cl
    r9 = v3618;

    // 0x140183d44: mov r14, rsi
    r14 = v3675;

    // 0x140183d4b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140183d5d: mov r8, rax
    r8 = v3695;

    // 0x140183d60: xor r8, rdi
    r8 = t46;

    // 0x140183d63: imul r8, rdi
    r8 = t47;

    // 0x140183d67: mov rcx, r8
    rcx = v3708;

    // 0x140183d6a: shr rcx, 0x3c
    rcx = t48;

    // 0x140183d6e: mov rsi, r8
    rsi = v3708;

    // 0x140183d71: shr rsi, 0x20
    rsi = t49;

    // 0x140183d75: shr rsi, cl
    rsi = t50;

    // 0x140183d78: xor rsi, r8
    rsi = t51;

    // 0x140183d85: mov r9, rax
    r9 = v3695;

    // 0x140183d88: xor r9, r8
    r9 = t52;

    // 0x140183d8b: imul r9, r8
    r9 = t53;

    // 0x140183d8f: mov rcx, r9
    rcx = v3755;

    // 0x140183d92: shr rcx, 0x3c
    rcx = t54;

    // 0x140183d96: mov rdx, r9
    rdx = v3755;

    // 0x140183d99: shr rdx, 0x20
    rdx = t55;

    // 0x140183d9d: shr rdx, cl
    rdx = t56;

    // 0x140183da0: imul rsi, rdi
    rsi = t57;

    // 0x140183da4: xor rdx, r9
    rdx = t58;

    // 0x140183da7: imul rdx, r8
    rdx = t59;

    // 0x140183dab: xor rsi, rdx
    rsi = t60;

    // 0x140183dbf: mov r8, rax
    r8 = v3695;

    // 0x140183dc2: xor r8, rdi
    r8 = t61;

    // 0x140183dc5: imul r8, rdi
    r8 = t62;

    // 0x140183dc9: mov rcx, r8
    rcx = v3828;

    // 0x140183dcc: shr rcx, 0x3c
    rcx = t63;

    // 0x140183dd0: mov r9, r8
    r9 = v3828;

    // 0x140183dd3: shr r9, 0x20
    r9 = t64;

    // 0x140183dd7: shr r9, cl
    r9 = t65;

    // 0x140183de4: xor rcx, rsi
    rcx = t66;

    // 0x140183de7: xor r9, r8
    r9 = t67;

    // 0x140183dea: imul r9, rdi
    r9 = t68;

    // 0x140183dee: xor r9, rdx
    r9 = t69;

    // 0x140183e02: xor rdi, r9
    rdi = t70;

    // 0x140183e05: mov r13, qword ptr [rbp - 8]
    r13 = v2958;

    // 0x140183e0c: or rdi, rcx
    rdi = t71;

    // 0x140183e0f: sete dil
    rdi = t72;

    // 0x140183e1d: mov r9, rax
    r9 = v3695;

    // 0x140183e20: xor r9, r8
    r9 = t73;

    // 0x140183e23: imul r9, r8
    r9 = t74;

    // 0x140183e27: mov rcx, r9
    rcx = v3933;

    // 0x140183e2a: shr rcx, 0x3c
    rcx = t75;

    // 0x140183e2e: mov r10, r9
    r10 = v3933;

    // 0x140183e31: shr r10, 0x20
    r10 = t76;

    // 0x140183e35: shr r10, cl
    r10 = t77;

    // 0x140183e38: xor r10, r9
    r10 = t78;

    // 0x140183e3b: imul r10, r8
    r10 = t79;

    // 0x140183e3f: and dil, r13b
    rdi = t80;

    // 0x140183e42: xor r10, rdx
    r10 = t81;

    // 0x140183e54: sete sil
    rsi = t82;

    // 0x140183e58: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x140183e6a: mov r9, rax
    r9 = v4006;

    // 0x140183e74: mov rcx, r9
    rcx = v4019;

    // 0x140183e7b: mov rdx, r9
    rdx = v4019;

    // 0x140183ea0: mov r9, rax
    r9 = v4006;

    // 0x140183eaa: mov rcx, r9
    rcx = v4090;

    // 0x140183eb1: mov rdi, r9
    rdi = v4090;

    // 0x140183ecf: mov r9, rax
    r9 = v4006;

    // 0x140183ee0: mov rcx, r9
    rcx = v4159;

    // 0x140183ee7: mov r10, r9
    r10 = v4159;

    // 0x140183f34: mov rcx, rax
    rcx = v4253;

    // 0x140183f3b: mov r10, rax
    r10 = v4253;

    // 0x140183f77: or r15, r11
    r15 = t83;

    // 0x140183f7a: mov r11, qword ptr [rbp - 0x58]
    r11 = v3109;

    // 0x140183f7e: or r11, r15
    r11 = t84;

    // 0x140183f81: or rsi, r14
    rsi = v3682;

    // 0x140183f92: mov rcx, rax
    rcx = v4375;

    // 0x140183f95: or rcx, qword ptr [rbp - 0x28]
    rcx = v3565;

    // 0x140183f9d: or r11, rcx
    r11 = t85;

    // 0x140183fa0: or r11, r8
    r11 = v4408;

    // 0x140183fa3: or r11, rsi
    r11 = v4415;

    // 0x140183fb4: imul rax, r11
    rax = t86;

    // 0x140183fc2: add rcx, rax
    rcx = t87;

    // 0x140183fc5: mov rsi, rcx
    rsi = v4448;

    // 0x140183fd2: mov r15, qword ptr [rbp - 0x40]
    r15 = v2820;

    // 0x140183ff6: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4488;

    // 0x140184005: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14018402a: add r8, rdx
    r8 = v4550;

    // 0x140184039: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3334;

    // 0x14018403d: mov r8, rdi
    r8 = v4579;

    // 0x140184057: add rax, qword ptr [r12 + 0x120]
    rax = t88;

    // 0x140184066: imul rsi, qword ptr [r12 + 0x88]
    rsi = t89;

    // 0x140184091: mov r15, r9
    r15 = v4667;

    // 0x1401840a3: add r15, rax
    r15 = v4680;

    // 0x1401840ad: mov r10, r14
    r10 = v4703;

    // 0x1401840b4: add r10, r15
    r10 = v4695;

    // 0x1401840f6: mov rsi, r10
    rsi = v4716;

    // 0x14018414d: add rdi, rdx
    rdi = v4950;

    // 0x140184154: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3334;

    // 0x140184163: add rdx, r14
    rdx = v4966;

    // 0x140184166: add rdx, rdi
    rdx = v4958;

    // 0x14018416d: add r9, rdx
    r9 = v4994;

    // 0x140184170: mov r8, qword ptr [rbp - 0x70]
    r8 = v4733;

    // 0x140184174: mov rdx, r8
    rdx = v5017;

    // 0x140184188: mov r15, r8
    r15 = v5017;

    // 0x1401841b6: mov rsi, r15
    rsi = v5053;

    // 0x1401841e7: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x1401841eb: mov rsi, qword ptr [rax]
    rsi = v2710;

    // 0x1401841f2: mov rsi, qword ptr [rax + 8]
    rsi = v2048;

    // 0x1401841f6: mov r11, qword ptr [rax + 0x30]
    r11 = v2050;

    // 0x140184201: mov r12, qword ptr [rax + 0xc0]
    r12 = v2390;

    // 0x14018420f: mov r11, qword ptr [rax + 0xe8]
    r11 = v2051;

    // 0x14018421d: mov r11, qword ptr [rax + 0x150]
    r11 = v2403;

    // 0x140184228: mov r11, qword ptr [rax + 0x170]
    r11 = v2049;

    // 0x140184236: mov r11, qword ptr [rax + 0x198]
    r11 = v2729;

    // 0x140184244: mov rax, qword ptr [rbp - 0x38]
    rax = v2877;

    // 0x140184248: mov r11, qword ptr [rbp - 0x30]
    r11 = v2924;

    // 0x140184286: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4649;

    // 0x140184290: mov rcx, rax
    rcx = v5382;

    // 0x140184296: mov rax, rdx
    rax = v5402;

    // 0x1401842a6: imul rdx, qword ptr [rbp - 0x10]
    rdx = v5424;

    // 0x1401842c5: mov rax, qword ptr [rbp - 0x90]
    rax = v4558;

    // 0x1401842da: mov rax, qword ptr [rbp - 0x110]
    rax = v2844;

    // 0x1401842e1: xor rax, rdx
    rax = t90;

    // 0x1401842e4: imul rax, rdx
    rax = t91;

    // 0x1401842e8: mov rcx, rax
    rcx = v5480;

    // 0x1401842eb: shr rcx, 0x3c
    rcx = t92;

    // 0x1401842ef: mov rbx, rax
    rbx = v5480;

    // 0x1401842f2: shr rbx, 0x20
    rbx = t93;

    // 0x1401842f6: shr rbx, cl
    rbx = t94;

    // 0x1401842f9: xor rbx, rax
    rbx = t95;

    // 0x1401842fc: imul rbx, rdx
    rbx = t96;

    // 0x140184300: xor rbx, qword ptr [rbp - 0x108]
    rbx = t97;

    // 0x140184311: add r8, rbx
    r8 = t98;

    // 0x140184316: mov rax, qword ptr [rbp - 0x118]
    rax = v3211;

    // 0x14018431d: or rax, qword ptr [rbp - 0x120]
    rax = t99;

    // 0x140184324: sete dl
    rdx = t100;

    // 0x140184331: mov r14, qword ptr [rbp - 0x20]
    r14 = v3334;

    // 0x140184335: xor r14, r10
    r14 = v5555;

    // 0x14018433c: mov rcx, r14
    rcx = v5566;

    // 0x140184343: mov r12, r14
    r12 = v5566;

    // 0x14018434d: mov r9, qword ptr [rbp - 0x68]
    r9 = v3313;

    // 0x140184351: and r9d, edx
    r9 = t101;

    // 0x140184362: imul r8, r9
    r8 = t102;

    // 0x140184370: sub rdx, r8
    rdx = t103;

    // 0x140184373: imul rdx, qword ptr [rbp - 0x28]
    rdx = v5629;

    // 0x140184378: add rdx, r8
    rdx = t104;

    // 0x14018437b: mov rcx, r12
    rcx = v5616;

    // 0x14018437e: sub rcx, rdx
    rcx = t105;

    // 0x14018438b: add r8, rcx
    r8 = t106;

    // 0x14018439d: sub r10, rdx
    r10 = t107;

    // 0x1401843a0: sub r10, r8
    r10 = v5675;

    // 0x1401843ad: mov rax, qword ptr [rbp - 0xf8]
    rax = v3695;

    // 0x1401843b4: xor rax, r15
    rax = t108;

    // 0x1401843b7: imul rax, r15
    rax = t109;

    // 0x1401843bb: mov rcx, rax
    rcx = v5702;

    // 0x1401843be: shr rcx, 0x3c
    rcx = t110;

    // 0x1401843c2: mov r14, rax
    r14 = v5702;

    // 0x1401843c5: shr r14, 0x20
    r14 = t111;

    // 0x1401843c9: shr r14, cl
    r14 = t112;

    // 0x1401843cc: xor r14, rax
    r14 = t113;

    // 0x1401843cf: imul r14, r15
    r14 = t114;

    // 0x1401843d3: xor r14, qword ptr [rbp - 0xf0]
    r14 = t115;

    // 0x1401843df: mov r15, r14
    r15 = v5742;

    // 0x1401843e2: sub r15, rdx
    r15 = t116;

    // 0x1401843e5: sub r15, r8
    r15 = v5755;

    // 0x1401843e8: sub r15, r10
    r15 = v5763;

    // 0x1401843f5: mov r13, qword ptr [rbp - 0xd0]
    r13 = v4006;

    // 0x140184403: mov rcx, r13
    rcx = v5790;

    // 0x14018440a: mov r11, r13
    r11 = v5790;

    // 0x14018441e: add rcx, r15
    rcx = t117;

    // 0x140184434: mov rax, r11
    rax = v5840;

    // 0x140184437: sub rax, rdx
    rax = t118;

    // 0x14018443a: sub rax, r8
    rax = v5853;

    // 0x14018443d: sub rax, r10
    rax = v5861;

    // 0x140184440: sub rax, rcx
    rax = v5869;

    // 0x14018444d: add r15, rax
    r15 = t119;

    // 0x140184450: add rdx, qword ptr [rbp - 8]
    rdx = t120;

    // 0x140184454: add rdx, r8
    rdx = v5895;

    // 0x140184457: add rdx, r10
    rdx = v5903;

    // 0x14018445a: add rdx, rcx
    rdx = v5911;

    // 0x140184467: add r10, rdx
    r10 = t121;

    // 0x14018446a: mov r8, qword ptr [rbp - 0x88]
    r8 = v4323;

    // 0x140184475: add r10, r15
    r10 = v5929;

    // 0x1401844a1: add rdx, qword ptr [rbp - 0xb8]
    rdx = t122;

    // 0x1401844a8: and rcx, rdx
    rcx = t123;

    // 0x1401844af: mov r13, qword ptr [rbp - 0x70]
    r13 = v4733;

    // 0x1401844b3: sub r13, rcx
    r13 = t124;

    // 0x1401844b6: add r13, rdi
    r13 = v6007;

    // 0x1401844b9: sub rsi, rcx
    rsi = t125;

    // 0x1401844bc: mov rax, rsi
    rax = v6023;

    // 0x1401844bf: imul rax, r9
    rax = t126;

    // 0x1401844c3: add rcx, rax
    rcx = t127;

    // 0x1401844c6: sub r13, rax
    r13 = t128;

    // 0x1401844c9: sub rsi, rax
    rsi = t129;

    // 0x1401844cc: mov r15, qword ptr [rbp - 0x28]
    r15 = v3565;

    // 0x1401844d0: imul r13, r15
    r13 = v6045;

    // 0x1401844d4: add rcx, r13
    rcx = t130;

    // 0x1401844d7: sub rsi, r13
    rsi = t131;

    // 0x1401844da: mov rax, qword ptr [rbp - 0x18]
    rax = v4375;

    // 0x1401844de: or rax, r8
    rax = v5937;

    // 0x1401844e1: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4357;

    // 0x1401844e8: or rax, rdi
    rax = v6092;

    // 0x1401844ef: add rsi, rcx
    rsi = v6067;

    // 0x1401844f2: mov r13, qword ptr [rbp - 0x78]
    r13 = v2673;

    // 0x1401844fe: mov rax, qword ptr [rbp - 0x48]
    rax = v4390;

    // 0x140184502: mov rsi, r9
    rsi = v5598;

    // 0x140184509: or rax, r9
    rax = t132;

    // 0x14018450c: or rax, r8
    rax = v6152;

    // 0x14018450f: or rax, rdi
    rax = v6159;

    // 0x140184512: mov r9, rax
    r9 = v6166;

    // 0x140184523: mov rax, qword ptr [rbp - 0x40]
    rax = v2820;

    // 0x14018453f: shr rdx, cl
    rdx = t133;

    // 0x140184542: mov rax, qword ptr [rbp - 0xa0]
    rax = v5223;

    // 0x140184549: sub rax, rdx
    rax = t134;

    // 0x14018454c: imul rax, r9
    rax = t135;

    // 0x140184550: add rax, rdx
    rax = t136;

    // 0x140184557: mov rax, qword ptr [rbp - 0xe0]
    rax = v4632;

    // 0x140184572: xor rcx, qword ptr [rbp - 0x80]
    rcx = t137;

    // 0x140184576: mov rax, qword ptr [rbp - 0xa8]
    rax = v5249;

    // 0x14018457d: sub rax, rcx
    rax = t138;

    // 0x140184580: imul rax, r9
    rax = t139;

    // 0x140184584: add rax, rcx
    rax = t140;

    // 0x14018458e: mov rax, qword ptr [rbp - 0x20]
    rax = v3334;

    // 0x1401845a3: imul rdx, rsi
    rdx = t141;

    // 0x1401845b1: mov r9, qword ptr [rbp - 0x30]
    r9 = v5382;

    // 0x1401845b9: lea rdi, [r8 + rdx]
    rdi = t142;

    // 0x1401845bd: sub r9, rdi
    r9 = t143;

    // 0x1401845c0: add r9, rcx
    r9 = t144;

    // 0x1401845c3: imul r9, r15
    r9 = v6362;

    // 0x1401845c7: sub rcx, r9
    rcx = t145;

    // 0x1401845ca: mov r10, rcx
    r10 = v6374;

    // 0x1401845cd: sub r10, rdi
    r10 = t146;

    // 0x1401845d0: add r10, rsi
    r10 = t147;

    // 0x1401845d8: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4050;

    // 0x1401845dc: or rsi, qword ptr [rbp - 0x18]
    rsi = v4375;

    // 0x1401845e0: add rax, rcx
    rax = t148;

    // 0x1401845e3: sub rax, rdx
    rax = t149;

    // 0x1401845e6: sub rax, r10
    rax = v6421;

    // 0x1401845ed: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5288;

    // 0x1401845f4: add rcx, r15
    rcx = t150;

    // 0x1401845f7: sub rcx, r8
    rcx = t151;

    // 0x1401845fa: sub rcx, rdx
    rcx = t152;

    // 0x1401845fd: add r9, rdi
    r9 = t153;

    // 0x140184600: sub rcx, r10
    rcx = v6459;

    // 0x140184603: add r9, r10
    r9 = v6467;

    // 0x140184606: sub rcx, rax
    rcx = v6475;

    // 0x140184609: add r9, rax
    r9 = v6483;

    // 0x140184616: add rax, r9
    rax = t154;

    // 0x140184619: mov r9, qword ptr [rbp - 0x88]
    r9 = v4323;

    // 0x140184624: add rax, rcx
    rax = v6509;

    // 0x140184638: imul rax, qword ptr [rbp - 0x58]
    rax = t155;

    // 0x140184647: add rcx, rax
    rcx = t156;

    // 0x14018464a: imul rcx, qword ptr [rbp - 0x80]
    rcx = t157;

    // 0x140184656: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5305;

    // 0x14018465a: mov rax, rsi
    rax = v6573;

    // 0x140184674: add rcx, rsi
    rcx = v6586;

    // 0x14018468e: mov rax, qword ptr [rbp - 0xc0]
    rax = v5275;

    // 0x140184695: sub rax, rsi
    rax = t158;

    // 0x140184698: imul rax, qword ptr [rbp - 0x48]
    rax = t159;

    // 0x14018469d: add rax, rsi
    rax = t160;

    // 0x1401846a7: sub r12, rbx
    r12 = t161;

    // 0x1401846b4: add rax, r12
    rax = t162;

    // 0x1401846b7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3675;

    // 0x1401846bf: lea rcx, [rbx + rax]
    rcx = v5520;

    // 0x1401846c3: mov rsi, qword ptr [rbp - 8]
    rsi = v5208;

    // 0x1401846c7: sub r15, rcx
    r15 = t163;

    // 0x1401846ca: sub r15, rsi
    r15 = t164;

    // 0x1401846d7: add rdx, r15
    rdx = t165;

    // 0x1401846da: sub r11, rcx
    r11 = t166;

    // 0x1401846dd: mov r8, qword ptr [rbp - 0x60]
    r8 = v4050;

    // 0x1401846e5: sub r11, rdx
    r11 = v6727;

    // 0x1401846f2: add rcx, r11
    rcx = t167;

    // 0x1401846f5: add rbx, rsi
    rbx = t168;

    // 0x1401846f8: add rbx, rax
    rbx = v6759;

    // 0x1401846fb: add rbx, rdx
    rbx = v6767;

    // 0x140184708: add rax, rbx
    rax = t169;

    // 0x14018470b: mov rbx, r9
    rbx = v6517;

    // 0x140184712: add rax, rcx
    rax = v6785;

    // 0x14018471c: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5236;

    // 0x140184723: mov rcx, rsi
    rcx = v6699;

    // 0x140184736: add rax, r14
    rax = t170;

    // 0x14018474a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5598;

    // 0x14018474e: imul rax, rcx
    rax = t171;

    // 0x14018475c: imul rdx, rcx
    rdx = t172;

    // 0x14018476a: add rcx, rdx
    rcx = t173;

    // 0x14018476d: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6875;

    // 0x140184772: sub rdx, rcx
    rdx = t174;

    // 0x14018477f: add rsi, rdx
    rsi = t175;

    // 0x140184786: sub rdx, rsi
    rdx = v6887;

    // 0x140184793: add rdi, rdx
    rdi = t176;

    // 0x14018479b: sub rdx, rdi
    rdx = v6909;

    // 0x1401847a8: add r9, rdx
    r9 = t177;

    // 0x1401847af: sub rdx, r9
    rdx = v6931;

    // 0x1401847bc: add r10, rdx
    r10 = t178;

    // 0x1401847c3: add rax, r11
    rax = t179;

    // 0x1401847c6: add rax, rcx
    rax = t180;

    // 0x1401847c9: add rax, rsi
    rax = v6983;

    // 0x1401847cc: add rax, rdi
    rax = v6991;

    // 0x1401847cf: add rax, r9
    rax = v6999;

    // 0x1401847d2: add rax, r10
    rax = v7007;

    // 0x1401847df: add rcx, rax
    rcx = t181;

    // 0x1401847e2: add rcx, qword ptr [rbp - 0x10]
    rcx = t182;

    // 0x1401847e6: mov r12, r13
    r12 = v6113;

    // 0x1401847f0: pop rbp
    rbp = v2057;

    // 0x14039deb1: mov rsp, r12
    rsp = v7041;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6105;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6244;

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
    rsi = v6263;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6307;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6523;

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
    rbx = v6558;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6654;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039dec1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t183;
    *(uint8_t*)0x7fff001fee4e = t184;
    *(uint8_t*)0x7fff001fee4d = t185;
    *(uint8_t*)0x7fff001fee4c = t186;
    *(uint8_t*)0x7fff001fee4b = t187;
    *(uint8_t*)0x7fff001fee4a = t188;
    *(uint8_t*)0x7fff001fee49 = t189;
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
    *(uint8_t*)0x7fff001fee77 = t190;
    *(uint8_t*)0x7fff001fee76 = t191;
    *(uint8_t*)0x7fff001fee75 = t192;
    *(uint8_t*)0x7fff001fee74 = t193;
    *(uint8_t*)0x7fff001fee73 = t194;
    *(uint8_t*)0x7fff001fee72 = t195;
    *(uint8_t*)0x7fff001fee71 = t196;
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
    *(uint8_t*)0x7fff001fee97 = t197;
    *(uint8_t*)0x7fff001fee96 = t198;
    *(uint8_t*)0x7fff001fee95 = t199;
    *(uint8_t*)0x7fff001fee94 = t200;
    *(uint8_t*)0x7fff001fee93 = t201;
    *(uint8_t*)0x7fff001fee92 = t202;
    *(uint8_t*)0x7fff001fee91 = t203;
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
    *(uint8_t*)0x7fff001feecf = t204;
    *(uint8_t*)0x7fff001feece = t205;
    *(uint8_t*)0x7fff001feecd = t206;
    *(uint8_t*)0x7fff001feecc = t207;
    *(uint8_t*)0x7fff001feecb = t208;
    *(uint8_t*)0x7fff001feeca = t209;
    *(uint8_t*)0x7fff001feec9 = t210;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t211;
    *(uint8_t*)0x7fff001fee26 = t212;
    *(uint8_t*)0x7fff001fee25 = t213;
    *(uint8_t*)0x7fff001fee24 = t214;
    *(uint8_t*)0x7fff001fee23 = t215;
    *(uint8_t*)0x7fff001fee22 = t216;
    *(uint8_t*)0x7fff001fee21 = t217;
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
    *(uint8_t*)0x7fff001fef2f = t218;
    *(uint8_t*)0x7fff001fef2e = t219;
    *(uint8_t*)0x7fff001fef2d = t220;
    *(uint8_t*)0x7fff001fef2c = t221;
    *(uint8_t*)0x7fff001fef2b = t222;
    *(uint8_t*)0x7fff001fef2a = t223;
    *(uint8_t*)0x7fff001fef29 = t224;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t225;
    *(uint8_t*)0x7fff001fef3e = t226;
    *(uint8_t*)0x7fff001fef3d = t227;
    *(uint8_t*)0x7fff001fef3c = t228;
    *(uint8_t*)0x7fff001fef3b = t229;
    *(uint8_t*)0x7fff001fef3a = t230;
    *(uint8_t*)0x7fff001fef39 = t231;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t232;
    *(uint8_t*)0x7fff001fef46 = t233;
    *(uint8_t*)0x7fff001fef45 = t234;
    *(uint8_t*)0x7fff001fef44 = t235;
    *(uint8_t*)0x7fff001fef43 = t236;
    *(uint8_t*)0x7fff001fef42 = t237;
    *(uint8_t*)0x7fff001fef41 = t238;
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
    *(uint8_t*)0x7fff001fef67 = t239;
    *(uint8_t*)0x7fff001fef66 = t240;
    *(uint8_t*)0x7fff001fef65 = t241;
    *(uint8_t*)0x7fff001fef64 = t242;
    *(uint8_t*)0x7fff001fef63 = t243;
    *(uint8_t*)0x7fff001fef62 = t244;
    *(uint8_t*)0x7fff001fef61 = t245;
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
    *(uint8_t*)0x7fff001fef97 = t246;
    *(uint8_t*)0x7fff001fef96 = t247;
    *(uint8_t*)0x7fff001fef95 = t248;
    *(uint8_t*)0x7fff001fef94 = t249;
    *(uint8_t*)0x7fff001fef93 = t250;
    *(uint8_t*)0x7fff001fef92 = t251;
    *(uint8_t*)0x7fff001fef91 = t252;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t253;
    *(uint8_t*)0x7fff001fef9e = t254;
    *(uint8_t*)0x7fff001fef9d = t255;
    *(uint8_t*)0x7fff001fef9c = t256;
    *(uint8_t*)0x7fff001fef9b = t257;
    *(uint8_t*)0x7fff001fef9a = t258;
    *(uint8_t*)0x7fff001fef99 = t259;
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
    *(uint8_t*)0x7fff001fefb7 = t260;
    *(uint8_t*)0x7fff001fefb6 = t261;
    *(uint8_t*)0x7fff001fefb5 = t262;
    *(uint8_t*)0x7fff001fefb4 = t263;
    *(uint8_t*)0x7fff001fefb3 = t264;
    *(uint8_t*)0x7fff001fefb2 = t265;
    *(uint8_t*)0x7fff001fefb1 = t266;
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

    // 0x14045170f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423d41db: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423d41e9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1423d41fb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x81;
    *(uint8_t*)0x7fff001fefe5 = 0xf5;
    *(uint8_t*)0x7fff001fefe4 = 0x61;
    *(uint8_t*)0x7fff001fefe3 = 0xcc;
    *(uint8_t*)0x7fff001fefe2 = 0x33;
    *(uint8_t*)0x7fff001fefe1 = 0x7c;
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1423d4210: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x140183a76: push rbp
    *(uint8_t*)0x7fff001fee37 = t239;
    *(uint8_t*)0x7fff001fee36 = t240;
    *(uint8_t*)0x7fff001fee35 = t241;
    *(uint8_t*)0x7fff001fee34 = t242;
    *(uint8_t*)0x7fff001fee33 = t243;
    *(uint8_t*)0x7fff001fee32 = t244;
    *(uint8_t*)0x7fff001fee31 = t245;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140183ab2: cmp rcx, rax
    *(bytes<0>*)<sym> = t267;

    // 0x140183ab5: adc edx, 0
    *(bytes<0>*)<sym> = t268;

    // 0x140183abf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t269;
    *(uint8_t*)0x7fff001fedfe = t270;
    *(uint8_t*)0x7fff001fedfd = t271;
    *(uint8_t*)0x7fff001fedfc = t272;
    *(uint8_t*)0x7fff001fedfb = t273;
    *(uint8_t*)0x7fff001fedfa = t274;
    *(uint8_t*)0x7fff001fedf9 = t275;
    *(uint64_t*)0x7fff001fedf8 = v2877;

    // 0x140183acf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x13d9e02140d78af6;

    // 0x140183ae3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t276;
    *(uint8_t*)0x7fff001fee06 = t277;
    *(uint8_t*)0x7fff001fee05 = t278;
    *(uint8_t*)0x7fff001fee04 = t279;
    *(uint8_t*)0x7fff001fee03 = t280;
    *(uint8_t*)0x7fff001fee02 = t281;
    *(uint8_t*)0x7fff001fee01 = t282;
    *(uint64_t*)0x7fff001fee00 = v2924;

    // 0x140183af6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf38f9d423a574178;

    // 0x140183afc: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2958;

    // 0x140183b6d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t283;
    *(uint8_t*)0x7fff001fed16 = t284;
    *(uint8_t*)0x7fff001fed15 = t285;
    *(uint8_t*)0x7fff001fed14 = t286;
    *(uint8_t*)0x7fff001fed13 = t287;
    *(uint8_t*)0x7fff001fed12 = t288;
    *(uint8_t*)0x7fff001fed11 = t289;
    *(uint64_t*)0x7fff001fed10 = v3091;

    // 0x140183b77: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3109;

    // 0x140183b85: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t290;
    *(uint8_t*)0x7fff001fed26 = t291;
    *(uint8_t*)0x7fff001fed25 = t292;
    *(uint8_t*)0x7fff001fed24 = t293;
    *(uint8_t*)0x7fff001fed23 = t294;
    *(uint8_t*)0x7fff001fed22 = t295;
    *(uint8_t*)0x7fff001fed21 = t296;
    *(uint64_t*)0x7fff001fed20 = v2844;

    // 0x140183bae: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t297;
    *(uint8_t*)0x7fff001fed2e = t298;
    *(uint8_t*)0x7fff001fed2d = t299;
    *(uint8_t*)0x7fff001fed2c = t300;
    *(uint8_t*)0x7fff001fed2b = t301;
    *(uint8_t*)0x7fff001fed2a = t302;
    *(uint8_t*)0x7fff001fed29 = t303;
    *(uint64_t*)0x7fff001fed28 = v3060;

    // 0x140183bc8: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t304;
    *(uint8_t*)0x7fff001fed1e = t305;
    *(uint8_t*)0x7fff001fed1d = t306;
    *(uint8_t*)0x7fff001fed1c = t307;
    *(uint8_t*)0x7fff001fed1b = t308;
    *(uint8_t*)0x7fff001fed1a = t309;
    *(uint8_t*)0x7fff001fed19 = t310;
    *(uint64_t*)0x7fff001fed18 = v3211;

    // 0x140183c11: cmp rdi, rcx
    *(bytes<0>*)<sym> = t311;

    // 0x140183c17: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3313;

    // 0x140183c92: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3334;

    // 0x140183cc8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xd3;
    *(uint8_t*)0x7fff001fed36 = 0xf6;
    *(uint8_t*)0x7fff001fed35 = 0xa7;
    *(uint8_t*)0x7fff001fed34 = 0x36;
    *(uint8_t*)0x7fff001fed33 = 0x4b;
    *(uint8_t*)0x7fff001fed32 = 0x43;
    *(uint8_t*)0x7fff001fed31 = 0x7d;
    *(uint64_t*)0x7fff001fed30 = v3419;

    // 0x140183cde: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x97;
    *(uint8_t*)0x7fff001fedf6 = 0x1d;
    *(uint8_t*)0x7fff001fedf5 = 0x2d;
    *(uint8_t*)0x7fff001fedf4 = 0xf5;
    *(uint8_t*)0x7fff001fedf3 = 0x70;
    *(uint8_t*)0x7fff001fedf2 = 0xa0;
    *(uint8_t*)0x7fff001fedf1 = 0x78;
    *(uint64_t*)0x7fff001fedf0 = v2820;

    // 0x140183ce2: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2939;

    // 0x140183ce9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3565;

    // 0x140183d33: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x1791099525d55a6a;

    // 0x140183d47: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3675;

    // 0x140183db8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t312;
    *(uint8_t*)0x7fff001fed3e = t313;
    *(uint8_t*)0x7fff001fed3d = t314;
    *(uint8_t*)0x7fff001fed3c = t315;
    *(uint8_t*)0x7fff001fed3b = t316;
    *(uint8_t*)0x7fff001fed3a = t317;
    *(uint8_t*)0x7fff001fed39 = t318;
    *(uint64_t*)0x7fff001fed38 = v3695;

    // 0x140183df1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t319;
    *(uint8_t*)0x7fff001fed46 = t320;
    *(uint8_t*)0x7fff001fed45 = t321;
    *(uint8_t*)0x7fff001fed44 = t322;
    *(uint8_t*)0x7fff001fed43 = t323;
    *(uint8_t*)0x7fff001fed42 = t324;
    *(uint8_t*)0x7fff001fed41 = t325;
    *(uint64_t*)0x7fff001fed40 = v3795;

    // 0x140183e51: cmp r10, rcx
    *(bytes<0>*)<sym> = t326;

    // 0x140183e8b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4050;

    // 0x140183ed2: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xa2;
    *(uint8_t*)0x7fff001fed66 = 0x81;
    *(uint8_t*)0x7fff001fed65 = 0xf5;
    *(uint8_t*)0x7fff001fed64 = 0x61;
    *(uint8_t*)0x7fff001fed63 = 0xcc;
    *(uint8_t*)0x7fff001fed62 = 0x33;
    *(uint8_t*)0x7fff001fed61 = 0x7c;
    *(uint64_t*)0x7fff001fed60 = v4006;

    // 0x140183f05: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x88;
    *(uint8_t*)0x7fff001fed5e = 0x29;
    *(uint8_t*)0x7fff001fed5d = 0xa2;
    *(uint8_t*)0x7fff001fed5c = 0xea;
    *(uint8_t*)0x7fff001fed5b = 0x2e;
    *(uint8_t*)0x7fff001fed5a = 0x3f;
    *(uint8_t*)0x7fff001fed59 = 0x86;
    *(uint64_t*)0x7fff001fed58 = v4075;

    // 0x140183f5c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5801aad70557eb51;

    // 0x140183f70: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4323;

    // 0x140183f84: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4357;

    // 0x140183f8e: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4375;

    // 0x140183f99: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4390;

    // 0x140183fa6: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t327;
    *(uint8_t*)0x7fff001fedde = t328;
    *(uint8_t*)0x7fff001feddd = t329;
    *(uint8_t*)0x7fff001feddc = t330;
    *(uint8_t*)0x7fff001feddb = t331;
    *(uint8_t*)0x7fff001fedda = t332;
    *(uint8_t*)0x7fff001fedd9 = t333;
    *(uint64_t*)0x7fff001fedd8 = v4422;

    // 0x14018402d: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x4d;
    *(uint8_t*)0x7fff001feda6 = 0x15;
    *(uint8_t*)0x7fff001feda5 = 0xd0;
    *(uint8_t*)0x7fff001feda4 = 0x20;
    *(uint8_t*)0x7fff001feda3 = 0xbd;
    *(uint8_t*)0x7fff001feda2 = 0x79;
    *(uint8_t*)0x7fff001feda1 = 0x9e;
    *(uint64_t*)0x7fff001feda0 = v4558;

    // 0x14018405f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t334;
    *(uint8_t*)0x7fff001fed7e = t335;
    *(uint8_t*)0x7fff001fed7d = t336;
    *(uint8_t*)0x7fff001fed7c = t337;
    *(uint8_t*)0x7fff001fed7b = t338;
    *(uint8_t*)0x7fff001fed7a = t339;
    *(uint8_t*)0x7fff001fed79 = t340;
    *(uint64_t*)0x7fff001fed78 = v4613;

    // 0x14018406f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v4632;

    // 0x140184083: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x25;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0xdd;
    *(uint8_t*)0x7fff001fed9c = 0x69;
    *(uint8_t*)0x7fff001fed9b = 0xf0;
    *(uint8_t*)0x7fff001fed9a = 0x84;
    *(uint8_t*)0x7fff001fed99 = 0x7f;
    *(uint64_t*)0x7fff001fed98 = v4649;

    // 0x14018409f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4680;

    // 0x1401840c7: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4733;

    // 0x14018410a: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140184110: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140184117: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14018417d: cmp qword ptr [rbp - 8], r15
    *(bytes<0>*)<sym> = v4680;

    // 0x140184185: cmp r8, r15
    *(bytes<0>*)<sym> = v5017;

    // 0x14018419d: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401841a6: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401841d3: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401841e4: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401841ee: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0xcb;
    *(uint8_t*)0x7fff001fee2e = 0xe3;
    *(uint8_t*)0x7fff001fee2d = 0x75;
    *(uint8_t*)0x7fff001fee2c = 0xd6;
    *(uint8_t*)0x7fff001fee2b = 0x55;
    *(uint8_t*)0x7fff001fee2a = 0x64;
    *(uint8_t*)0x7fff001fee29 = 0xc2;
    *(uint64_t*)0x7fff001fee28 = v5208;

    // 0x1401841fa: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t348;
    *(uint8_t*)0x7fff001fed96 = t349;
    *(uint8_t*)0x7fff001fed95 = t350;
    *(uint8_t*)0x7fff001fed94 = t351;
    *(uint8_t*)0x7fff001fed93 = t352;
    *(uint8_t*)0x7fff001fed92 = t353;
    *(uint8_t*)0x7fff001fed91 = t354;
    *(uint64_t*)0x7fff001fed90 = v5223;

    // 0x140184208: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v5236;

    // 0x140184216: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t355;
    *(uint8_t*)0x7fff001fed8e = t356;
    *(uint8_t*)0x7fff001fed8d = t357;
    *(uint8_t*)0x7fff001fed8c = t358;
    *(uint8_t*)0x7fff001fed8b = t359;
    *(uint8_t*)0x7fff001fed8a = t360;
    *(uint8_t*)0x7fff001fed89 = t361;
    *(uint64_t*)0x7fff001fed88 = v5249;

    // 0x140184224: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = v5262;

    // 0x14018422f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t369;
    *(uint8_t*)0x7fff001fed76 = t370;
    *(uint8_t*)0x7fff001fed75 = t371;
    *(uint8_t*)0x7fff001fed74 = t372;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v5275;

    // 0x14018423d: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x23;
    *(uint8_t*)0x7fff001fed86 = 0xda;
    *(uint8_t*)0x7fff001fed85 = 0x6a;
    *(uint8_t*)0x7fff001fed84 = 0x72;
    *(uint8_t*)0x7fff001fed83 = 0x9d;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0xe6;
    *(uint64_t*)0x7fff001fed80 = v5288;

    // 0x140184250: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5305;

    // 0x140184282: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x54;
    *(uint8_t*)0x7fff001fee06 = 0x11;
    *(uint8_t*)0x7fff001fee05 = 0x1c;
    *(uint8_t*)0x7fff001fee04 = 0x65;
    *(uint8_t*)0x7fff001fee03 = 0x62;
    *(uint8_t*)0x7fff001fee02 = 0x81;
    *(uint8_t*)0x7fff001fee01 = 0x6f;
    *(uint64_t*)0x7fff001fee00 = v5382;

    // 0x1401842cc: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff00f = 0x54;
    *(uint8_t*)0x7fff001ff00e = 0x11;
    *(uint8_t*)0x7fff001ff00d = 0x1c;
    *(uint8_t*)0x7fff001ff00c = 0x65;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x81;
    *(uint8_t*)0x7fff001ff009 = 0x6f;
    *(uint64_t*)0x7fff001ff008 = v5446;

    // 0x140184351: and r9d, edx
    *(bytes<0>*)<sym> = t376;

    // 0x140184478: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v5943;

    // 0x1401844f6: mov qword ptr [r13], r10
    *(uint8_t*)0x7fff001fee47 = t377;
    *(uint8_t*)0x7fff001fee46 = t378;
    *(uint8_t*)0x7fff001fee45 = t379;
    *(uint8_t*)0x7fff001fee44 = t380;
    *(uint8_t*)0x7fff001fee43 = t381;
    *(uint8_t*)0x7fff001fee42 = t382;
    *(uint8_t*)0x7fff001fee41 = t383;
    *(uint64_t*)0x7fff001fee40 = v5943;

    // 0x1401844fa: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t384;
    *(uint8_t*)0x7fff001fee4e = t385;
    *(uint8_t*)0x7fff001fee4d = t386;
    *(uint8_t*)0x7fff001fee4c = t387;
    *(uint8_t*)0x7fff001fee4b = t388;
    *(uint8_t*)0x7fff001fee4a = t389;
    *(uint8_t*)0x7fff001fee49 = t390;
    *(uint64_t*)0x7fff001fee48 = v6105;

    // 0x140184505: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t391;
    *(uint8_t*)0x7fff001fedce = t392;
    *(uint8_t*)0x7fff001fedcd = t393;
    *(uint8_t*)0x7fff001fedcc = t394;
    *(uint8_t*)0x7fff001fedcb = t395;
    *(uint8_t*)0x7fff001fedca = t396;
    *(uint8_t*)0x7fff001fedc9 = t397;
    *(uint64_t*)0x7fff001fedc8 = v5598;

    // 0x140184515: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v6166;

    // 0x140184553: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v6244;

    // 0x14018455e: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t412;
    *(uint8_t*)0x7fff001feece = t413;
    *(uint8_t*)0x7fff001feecd = t414;
    *(uint8_t*)0x7fff001feecc = t415;
    *(uint8_t*)0x7fff001feecb = t416;
    *(uint8_t*)0x7fff001feeca = t417;
    *(uint8_t*)0x7fff001feec9 = t418;
    *(uint64_t*)0x7fff001feec8 = v6263;

    // 0x140184587: mov qword ptr [r13 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t419;
    *(uint8_t*)0x7fff001fef2e = t420;
    *(uint8_t*)0x7fff001fef2d = t421;
    *(uint8_t*)0x7fff001fef2c = t422;
    *(uint8_t*)0x7fff001fef2b = t423;
    *(uint8_t*)0x7fff001fef2a = t424;
    *(uint8_t*)0x7fff001fef29 = t425;
    *(uint64_t*)0x7fff001fef28 = v6307;

    // 0x140184627: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t426;
    *(uint8_t*)0x7fff001fef36 = t427;
    *(uint8_t*)0x7fff001fef35 = t428;
    *(uint8_t*)0x7fff001fef34 = t429;
    *(uint8_t*)0x7fff001fef33 = t430;
    *(uint8_t*)0x7fff001fef32 = t431;
    *(uint8_t*)0x7fff001fef31 = t432;
    *(uint64_t*)0x7fff001fef30 = v6523;

    // 0x14018464f: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v6558;

    // 0x14018467e: cmp rcx, rax
    *(bytes<0>*)<sym> = v6596;

    // 0x1401846a0: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v6654;

    // 0x140184715: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v6799;

    // 0x140184739: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t454;
    *(uint8_t*)0x7fff001fefee = t455;
    *(uint8_t*)0x7fff001fefed = t456;
    *(uint8_t*)0x7fff001fefec = t457;
    *(uint8_t*)0x7fff001fefeb = t458;
    *(uint8_t*)0x7fff001fefea = t459;
    *(uint8_t*)0x7fff001fefe9 = t460;
    *(uint64_t*)0x7fff001fefe8 = v6840;

    // 0x14039deb4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x14039deb9;

    // 0x14039dec1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14039dec5;

    // 0x54111c6562816fbd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t461;
    *(uint8_t*)0x54111c6562816fbd = t461;

    // 0x54111c6562816fbf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t462;
    *(uint8_t*)0x54111c6562816fbd = t462;

    // 0x54111c6562816fc1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t463;
    *(uint8_t*)0x54111c6562816fbd = t463;

    // 0x54111c6562816fc3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t464;
    *(uint8_t*)0x54111c6562816fbd = t464;

    // 0x54111c6562816fc5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t465;
    *(uint8_t*)0x54111c6562816fbd = t465;

    // 0x54111c6562816fc7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t466;
    *(uint8_t*)0x54111c6562816fbd = t466;

    // 0x54111c6562816fc9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t467;
    *(uint8_t*)0x54111c6562816fbd = t467;

    // 0x54111c6562816fcb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t468;
    *(uint8_t*)0x54111c6562816fbd = t468;

    // 0x54111c6562816fcd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t469;
    *(uint8_t*)0x54111c6562816fbd = t469;

    // 0x54111c6562816fcf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t470;
    *(uint8_t*)0x54111c6562816fbd = t470;

    // 0x54111c6562816fd1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t471;
    *(uint8_t*)0x54111c6562816fbd = t471;

    // 0x54111c6562816fd3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t472;
    *(uint8_t*)0x54111c6562816fbd = t472;

    // 0x54111c6562816fd5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t473;
    *(uint8_t*)0x54111c6562816fbd = t473;

    // 0x54111c6562816fd7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t474;
    *(uint8_t*)0x54111c6562816fbd = t474;

    // 0x54111c6562816fd9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t475;
    *(uint8_t*)0x54111c6562816fbd = t475;

    // 0x54111c6562816fdb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t476;
    *(uint8_t*)0x54111c6562816fbd = t476;

    // 0x54111c6562816fdd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t477;
    *(uint8_t*)0x54111c6562816fbd = t477;

    // 0x54111c6562816fdf: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t478;
    *(uint8_t*)0x54111c6562816fbd = t478;

    // 0x54111c6562816fe1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t479;
    *(uint8_t*)0x54111c6562816fbd = t479;

    // 0x54111c6562816fe3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t480;
    *(uint8_t*)0x54111c6562816fbd = t480;

    // 0x54111c6562816fe5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t481;
    *(uint8_t*)0x54111c6562816fbd = t481;

    // 0x54111c6562816fe7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t482;
    *(uint8_t*)0x54111c6562816fbd = t482;

    // 0x54111c6562816fe9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t483;
    *(uint8_t*)0x54111c6562816fbd = t483;

    // 0x54111c6562816feb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t484;
    *(uint8_t*)0x54111c6562816fbd = t484;

    // 0x54111c6562816fed: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t485;
    *(uint8_t*)0x54111c6562816fbd = t485;

    // 0x54111c6562816fef: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t486;
    *(uint8_t*)0x54111c6562816fbd = t486;

    // 0x54111c6562816ff1: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t487;
    *(uint8_t*)0x54111c6562816fbd = t487;

    // 0x54111c6562816ff3: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t488;
    *(uint8_t*)0x54111c6562816fbd = t488;

    // 0x54111c6562816ff5: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t489;
    *(uint8_t*)0x54111c6562816fbd = t489;

    // 0x54111c6562816ff7: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t490;
    *(uint8_t*)0x54111c6562816fbd = t490;

    // 0x54111c6562816ff9: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t491;
    *(uint8_t*)0x54111c6562816fbd = t491;

    // 0x54111c6562816ffb: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t492;
    *(uint8_t*)0x54111c6562816fbd = t492;

    // 0x54111c6562816ffd: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t493;
    *(uint8_t*)0x54111c6562816fbd = t493;

    // 0x54111c6562816fff: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t494;
    *(uint8_t*)0x54111c6562816fbd = t494;

    // 0x54111c6562817001: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t495;
    *(uint8_t*)0x54111c6562816fbd = t495;

    // 0x54111c6562817003: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t496;
    *(uint8_t*)0x54111c6562816fbd = t496;

    // 0x54111c6562817005: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t497;
    *(uint8_t*)0x54111c6562816fbd = t497;

    // 0x54111c6562817007: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t498;
    *(uint8_t*)0x54111c6562816fbd = t498;

    // 0x54111c6562817009: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t499;
    *(uint8_t*)0x54111c6562816fbd = t499;

    // 0x54111c656281700b: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t500;
    *(uint8_t*)0x54111c6562816fbd = t500;

    // 0x54111c656281700d: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t501;
    *(uint8_t*)0x54111c6562816fbd = t501;

    // 0x54111c656281700f: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t502;
    *(uint8_t*)0x54111c6562816fbd = t502;

    // 0x54111c6562817011: add byte ptr [rax], al
    *(uint8_t*)0x54111c6562816fbd = t503;
    *(uint8_t*)0x54111c6562816fbd = t503;
```
