# Devirtualized pseudocode — chain driver_1403b096e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b096e` |
| seed | `0x316eabf9d8fb4f6b` |
| insns_emulated | `3363` |
| expected_insns | `942` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x126e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 5806 |
| stmts after lifting | 2068 |
| constant-only writes before fold | 1101 |
| constant-only writes after fold  | 1101 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 584 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1270
```

## CSE common sub-expressions

```
    t1 = (v2824 + v2053)
    t2 = (v2875 - v2865)
    t3 = (v2885 + v2877)
    t4 = (v2940 - v2865)
    t5 = (v2942 + v2933)
    t6 = (v2950 - v2895)
    t7 = (v2966 + v2958)
    t8 = (v2895 + v2865)
    t9 = (v3714 >> 0x28)
   t10 = zext<?>(v3780)
   t11 = zext<?>(v3783)
   t12 = (v3793 & v3791)
   t13 = zext<?>(v3863)
   t14 = (v3876 >> 0x1a)
   t15 = zext<?>(v3901)
   t16 = zext<?>(v3909)
   t17 = (v3917 >> 0x1b)
   t18 = zext<?>(v3935)
   t19 = zext<?>(v3938)
   t20 = zext<?>(v4001)
   t21 = zext<?>(v4027)
   t22 = (v4017 << 0x1b)
   t23 = (v4035 | v3910)
   t24 = (v2818 >> 0x36)
   t25 = concat(0x0, (((~(v4102) & ~(v4106)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4141)
   t27 = zext<?>(v4220)
   t28 = zext<?>(v4229)
   t29 = (v4246 & v4042)
   t30 = (v4238 << 0x36)
   t31 = (v4248 | v4255)
   t32 = (v4286 & v4282)
   t33 = (v4306 >> 0x1f)
   t34 = (v4310 & v4282)
   t35 = (v4308 >> 0x3e)
   t36 = (v4452 + v4269)
   t37 = (v4466 & v4468)
   t38 = (v4436 & v4468)
   t39 = (v4417 >> 0x28)
   t40 = (v4637 >> 0x27)
   t41 = zext<?>(v4668)
   t42 = (v4438 & v4685)
   t43 = (v4702 << 0x28)
   t44 = (v4710 | v4687)
   t45 = (v4452 + v4717)
   t46 = (v4735 - v4462)
   t47 = (v4462 + v3759)
   t48 = (v4759 + v4751)
   t49 = (v4865 * v3035)
   t50 = (v4873 ^ v4871)
   t51 = (v4877 * v4871)
   t52 = (v4888 >> 0x3c)
   t53 = (v4897 >> 0x20)
   t54 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t55 = (v4906 ^ v4884)
   t56 = (v4922 ^ v4920)
   t57 = (v4924 * v4920)
   t58 = (v4935 >> 0x3c)
   t59 = (v4944 >> 0x20)
   t60 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t61 = (v4913 * v4871)
   t62 = (v4953 ^ v4931)
   t63 = (v4964 * v4920)
   t64 = (v4960 ^ v4971)
   t65 = (v4984 ^ v4982)
   t66 = (v4997 * v4982)
   t67 = (v5008 >> 0x3c)
   t68 = (v5017 >> 0x20)
   t69 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t70 = (v5033 ^ v4975)
   t71 = (v5026 ^ v5004)
   t72 = (v5042 * v4982)
   t73 = (v5049 ^ v4971)
   t74 = (v5060 ^ v5053)
   t75 = (v5062 | v5035)
   t76 = concat(0x0, ((v5091 == 1) ? 0x1 : 0x0))
   t77 = (v5097 ^ v5095)
   t78 = (v5099 * v5095)
   t79 = (v5110 >> 0x3c)
   t80 = (v5119 >> 0x20)
   t81 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t82 = (v5128 ^ v5106)
   t83 = (v5135 * v5095)
   t84 = (v5142 ^ v4971)
   t85 = concat(0x0, ((v5168 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5216)
   t87 = (v5382 | v5217)
   t88 = (v5071 * v5384)
   t89 = (v5419 - v5402)
   t90 = (v5442 + v5402)
   t91 = (v5607 - v5614)
   t92 = (v5630 + v5622)
   t93 = (v5658 ^ v5654)
   t94 = (v5660 * v5654)
   t95 = (v5671 >> 0x3c)
   t96 = (v5680 >> 0x20)
   t97 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t98 = (v5698 ^ v5696)
   t99 = (v5702 * v5696)
  t100 = (v5713 >> 0x3c)
  t101 = (v5722 >> 0x20)
  t102 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
  t103 = (v5689 ^ v5667)
  t104 = (v5738 * v5654)
  t105 = (v5731 ^ v5709)
  t106 = (v5749 * v5696)
  t107 = (v5745 ^ v5756)
  t108 = (v5767 ^ v5760)
  t109 = (v5778 ^ v5776)
  t110 = (v5780 * v5776)
  t111 = (v5791 >> 0x3c)
  t112 = (v5800 >> 0x20)
  t113 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t114 = (v5809 ^ v5787)
  t115 = (v5816 * v5776)
  t116 = (v5823 ^ v5756)
  t117 = (v5834 ^ v5827)
  t118 = (v5845 ^ v5843)
  t119 = (v5847 * v5843)
  t120 = (v5858 >> 0x3c)
  t121 = (v5867 >> 0x20)
  t122 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t123 = (v5836 | v5769)
  t124 = (v5876 ^ v5854)
  t125 = (v5890 * v5843)
  t126 = (v5897 ^ v5756)
  t127 = (v5908 ^ v5901)
  t128 = (v5928 - v5652)
  t129 = (v5910 | v5883)
  t130 = concat(0x0, ((v5969 == 1) ? 0x1 : 0x0))
  t131 = (v5975 ^ v5973)
  t132 = (v5977 * v5973)
  t133 = (v5988 >> 0x3c)
  t134 = (v5997 >> 0x20)
  t135 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t136 = (v6006 ^ v5984)
  t137 = (v6031 * v5973)
  t138 = (v6038 ^ v5756)
  t139 = (v6049 - v5930)
  t140 = (v6135 + v6072)
  t141 = (v6330 - v6322)
  t142 = (v6529 - v5930)
  t143 = (v6563 + v6555)
  t144 = (v6322 + v2792)
  t145 = (v6589 + v6581)
  t146 = (v6622 - v6624)
  t147 = (v6636 * v6626)
  t148 = (v6624 + v6638)
  t149 = (v6661 - v6642)
  t150 = (v6638 + v6673)
  t151 = (v6626 - v6688)
  t152 = (v6730 + v6042)
  t153 = (v6742 * v6634)
  t154 = (v6634 * v6754)
  t155 = (v6756 + v6760)
  t156 = (v6732 + v6770)
  t157 = (v6829 + v6750)
  t158 = (v6750 - v6839)
  t159 = (v6862 + v6854)
  t160 = (v6960 + v6952)
  t161 = (v6993 + v6985)
  t162 = (v7015 + v7007)
  t163 = (v7039 + v7031)
  t164 = -(v7106)
  t165 = (v7108 - v7116)
  t166 = (v7116 + v7106)
  t167 = -(v7242)
  t168 = (v7256 - v7242)
  t169 = (v7319 * v3035)
  t170 = (v7325 + v4875)
  t171 = (v6936 | v5217)
  t172 = (v7348 | v3477)
  t173 = (v7355 * v7368)
  t174 = (v7362 & 0xffffffffffffff00)
  t175 = (v7397 - v7376)
  t176 = (v6762 + v6839)
  t177 = (v7537 + v7529)
  t178 = (v7539 + v6603)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v2805)
  t264 = extract<55:48>(v2805)
  t265 = extract<47:40>(v2805)
  t266 = extract<39:32>(v2805)
  t267 = extract<31:24>(v2805)
  t268 = extract<23:16>(v2805)
  t269 = extract<15:8>(v2805)
  t270 = extract<63:56>(v2976)
  t271 = extract<55:48>(v2976)
  t272 = extract<47:40>(v2976)
  t273 = extract<39:32>(v2976)
  t274 = extract<31:24>(v2976)
  t275 = extract<23:16>(v2976)
  t276 = extract<15:8>(v2976)
  t277 = extract<63:56>(v3035)
  t278 = extract<55:48>(v3035)
  t279 = extract<47:40>(v3035)
  t280 = extract<39:32>(v3035)
  t281 = extract<31:24>(v3035)
  t282 = extract<23:16>(v3035)
  t283 = extract<15:8>(v3035)
  t284 = extract<63:56>(v3048)
  t285 = extract<55:48>(v3048)
  t286 = extract<47:40>(v3048)
  t287 = extract<39:32>(v3048)
  t288 = extract<31:24>(v3048)
  t289 = extract<23:16>(v3048)
  t290 = extract<15:8>(v3048)
  t291 = extract<63:56>(v3061)
  t292 = extract<55:48>(v3061)
  t293 = extract<47:40>(v3061)
  t294 = extract<39:32>(v3061)
  t295 = extract<31:24>(v3061)
  t296 = extract<23:16>(v3061)
  t297 = extract<15:8>(v3061)
  t298 = extract<63:56>(v3074)
  t299 = extract<55:48>(v3074)
  t300 = extract<47:40>(v3074)
  t301 = extract<39:32>(v3074)
  t302 = extract<31:24>(v3074)
  t303 = extract<23:16>(v3074)
  t304 = extract<15:8>(v3074)
  t305 = extract<31:0>(v2818)
  t306 = (v3780 & 0x7ffffff)
  t307 = (v3863 & 0x7ffffff)
  t308 = extract<31:0>(v3919)
  t309 = (extract<31:0>(v3919) & 0x7ffffff)
  t310 = (v3935 & 0x7ffffff)
  t311 = (v3938 - v4001)
  t312 = extract<31:0>(v4108)
  t313 = extract<31:0>(v4079)
  t314 = (v4220 + v4141)
  t315 = extract<63:56>(v4262)
  t316 = extract<55:48>(v4262)
  t317 = extract<47:40>(v4262)
  t318 = extract<39:32>(v4262)
  t319 = extract<31:24>(v4262)
  t320 = extract<23:16>(v4262)
  t321 = extract<15:8>(v4262)
  t322 = extract<63:56>(v4470)
  t323 = extract<55:48>(v4470)
  t324 = extract<47:40>(v4470)
  t325 = extract<39:32>(v4470)
  t326 = extract<31:24>(v4470)
  t327 = extract<23:16>(v4470)
  t328 = extract<15:8>(v4470)
  t329 = extract<63:56>(v4495)
  t330 = extract<55:48>(v4495)
  t331 = extract<47:40>(v4495)
  t332 = extract<39:32>(v4495)
  t333 = extract<31:24>(v4495)
  t334 = extract<23:16>(v4495)
  t335 = extract<15:8>(v4495)
  t336 = (v4488 - v4470)
  t337 = (extract<31:0>(v4495) + zext<?>(v4662))
  t338 = extract<63:56>(v4717)
  t339 = extract<55:48>(v4717)
  t340 = extract<47:40>(v4717)
  t341 = extract<39:32>(v4717)
  t342 = extract<31:24>(v4717)
  t343 = extract<23:16>(v4717)
  t344 = extract<15:8>(v4717)
  t345 = extract<63:56>(v4815)
  t346 = extract<55:48>(v4815)
  t347 = extract<47:40>(v4815)
  t348 = extract<39:32>(v4815)
  t349 = extract<31:24>(v4815)
  t350 = extract<23:16>(v4815)
  t351 = extract<15:8>(v4815)
  t352 = extract<63:56>(v4875)
  t353 = extract<55:48>(v4875)
  t354 = extract<47:40>(v4875)
  t355 = extract<39:32>(v4875)
  t356 = extract<31:24>(v4875)
  t357 = extract<23:16>(v4875)
  t358 = extract<15:8>(v4875)
  t359 = (v5146 - v5153)
  t360 = (extract<31:0>(v5172) & extract<31:0>(v5093))
  t361 = extract<63:56>(v5217)
  t362 = extract<55:48>(v5217)
  t363 = extract<47:40>(v5217)
  t364 = extract<39:32>(v5217)
  t365 = extract<31:24>(v5216)
  t366 = extract<23:16>(v5216)
  t367 = extract<15:8>(v5216)
  t368 = extract<63:56>(v5384)
  t369 = extract<55:48>(v5384)
  t370 = extract<47:40>(v5384)
  t371 = extract<39:32>(v5384)
  t372 = extract<31:24>(v5384)
  t373 = extract<23:16>(v5384)
  t374 = extract<15:8>(v5384)
  t375 = extract<63:56>(v5930)
  t376 = extract<55:48>(v5930)
  t377 = extract<47:40>(v5930)
  t378 = extract<39:32>(v5930)
  t379 = extract<31:24>(v5930)
  t380 = extract<23:16>(v5930)
  t381 = extract<15:8>(v5930)
  t382 = extract<63:56>(v6399)
  t383 = extract<55:48>(v6399)
  t384 = extract<47:40>(v6399)
  t385 = extract<39:32>(v6399)
  t386 = extract<31:24>(v6399)
  t387 = extract<23:16>(v6399)
  t388 = extract<15:8>(v6399)
  t389 = extract<63:56>(v6603)
  t390 = extract<55:48>(v6603)
  t391 = extract<47:40>(v6603)
  t392 = extract<39:32>(v6603)
  t393 = extract<31:24>(v6603)
  t394 = extract<23:16>(v6603)
  t395 = extract<15:8>(v6603)
  t396 = extract<63:56>(v6642)
  t397 = extract<55:48>(v6642)
  t398 = extract<47:40>(v6642)
  t399 = extract<39:32>(v6642)
  t400 = extract<31:24>(v6642)
  t401 = extract<23:16>(v6642)
  t402 = extract<15:8>(v6642)
  t403 = extract<63:56>(v6673)
  t404 = extract<55:48>(v6673)
  t405 = extract<47:40>(v6673)
  t406 = extract<39:32>(v6673)
  t407 = extract<31:24>(v6673)
  t408 = extract<23:16>(v6673)
  t409 = extract<15:8>(v6673)
  t410 = extract<63:56>(v6839)
  t411 = extract<55:48>(v6839)
  t412 = extract<47:40>(v6839)
  t413 = extract<39:32>(v6839)
  t414 = extract<31:24>(v6839)
  t415 = extract<23:16>(v6839)
  t416 = extract<15:8>(v6839)
  t417 = extract<63:56>(v6914)
  t418 = extract<55:48>(v6914)
  t419 = extract<47:40>(v6914)
  t420 = extract<39:32>(v6914)
  t421 = extract<31:24>(v6914)
  t422 = extract<23:16>(v6914)
  t423 = extract<15:8>(v6914)
  t424 = extract<63:56>(v7168)
  t425 = extract<55:48>(v7168)
  t426 = extract<47:40>(v7168)
  t427 = extract<39:32>(v7168)
  t428 = extract<31:24>(v7168)
  t429 = extract<23:16>(v7168)
  t430 = extract<15:8>(v7168)
  t431 = extract<63:56>(v7158)
  t432 = extract<55:48>(v7158)
  t433 = extract<47:40>(v7158)
  t434 = extract<39:32>(v7158)
  t435 = extract<31:24>(v7158)
  t436 = extract<23:16>(v7158)
  t437 = extract<15:8>(v7158)
  t438 = extract<63:56>(v7208)
  t439 = extract<55:48>(v7208)
  t440 = extract<47:40>(v7208)
  t441 = extract<39:32>(v7208)
  t442 = extract<31:24>(v7208)
  t443 = extract<23:16>(v7208)
  t444 = extract<15:8>(v7208)
  t445 = extract<63:56>(v7300)
  t446 = extract<55:48>(v7300)
  t447 = extract<47:40>(v7300)
  t448 = extract<39:32>(v7300)
  t449 = extract<31:24>(v7300)
  t450 = extract<23:16>(v7300)
  t451 = extract<15:8>(v7300)
  t452 = extract<63:56>(v7329)
  t453 = extract<55:48>(v7329)
  t454 = extract<47:40>(v7329)
  t455 = extract<39:32>(v7329)
  t456 = extract<31:24>(v7329)
  t457 = extract<23:16>(v7329)
  t458 = extract<15:8>(v7329)
  t459 = extract<63:56>(v7425)
  t460 = extract<55:48>(v7425)
  t461 = extract<47:40>(v7425)
  t462 = extract<39:32>(v7425)
  t463 = extract<31:24>(v7425)
  t464 = extract<23:16>(v7425)
  t465 = extract<15:8>(v7425)
  t466 = extract<7:0>(v7615)
  t467 = (0x2 * extract<7:0>(v7615))
  t468 = (0x3 * extract<7:0>(v7615))
  t469 = (0x4 * extract<7:0>(v7615))
  t470 = (0x5 * extract<7:0>(v7615))
  t471 = (0x6 * extract<7:0>(v7615))
  t472 = (0x7 * extract<7:0>(v7615))
  t473 = (0x8 * extract<7:0>(v7615))
  t474 = (0x9 * extract<7:0>(v7615))
  t475 = (0xa * extract<7:0>(v7615))
  t476 = (0xb * extract<7:0>(v7615))
  t477 = (0xc * extract<7:0>(v7615))
  t478 = (0xd * extract<7:0>(v7615))
  t479 = (0xe * extract<7:0>(v7615))
  t480 = (0xf * extract<7:0>(v7615))
  t481 = (0x10 * extract<7:0>(v7615))
  t482 = (0x11 * extract<7:0>(v7615))
  t483 = (0x12 * extract<7:0>(v7615))
  t484 = (0x13 * extract<7:0>(v7615))
  t485 = (0x14 * extract<7:0>(v7615))
  t486 = (0x15 * extract<7:0>(v7615))
  t487 = (0x16 * extract<7:0>(v7615))
  t488 = (0x17 * extract<7:0>(v7615))
  t489 = (0x18 * extract<7:0>(v7615))
  t490 = (0x19 * extract<7:0>(v7615))
  t491 = (0x1a * extract<7:0>(v7615))
  t492 = (0x1b * extract<7:0>(v7615))
  t493 = (0x1c * extract<7:0>(v7615))
  t494 = (0x1d * extract<7:0>(v7615))
  t495 = (0x1e * extract<7:0>(v7615))
  t496 = (0x1f * extract<7:0>(v7615))
  t497 = (0x20 * extract<7:0>(v7615))
  t498 = (0x21 * extract<7:0>(v7615))
  t499 = (0x22 * extract<7:0>(v7615))
  t500 = (0x23 * extract<7:0>(v7615))
  t501 = (0x24 * extract<7:0>(v7615))
  t502 = (0x25 * extract<7:0>(v7615))
  t503 = (0x26 * extract<7:0>(v7615))
  t504 = (0x27 * extract<7:0>(v7615))
  t505 = (0x28 * extract<7:0>(v7615))
  t506 = (0x29 * extract<7:0>(v7615))
  t507 = (0x2a * extract<7:0>(v7615))
  t508 = (0x2b * extract<7:0>(v7615))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f64bd9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14273f05f: mov rbp, rsp
    rbp = v2770;

    // 0x14273f069: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14273f074: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14273f080: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x14273f085: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14273f0ad: mov r8, rsi
    r8 = v2848;

    // 0x14273f0b4: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x14273f0bc: add rcx, qword ptr [r12 + 0xf8]
    rcx = t1;

    // 0x14273f0cb: mov rdi, rdx
    rdi = v2873;

    // 0x14273f0ce: sub rdi, rcx
    rdi = t2;

    // 0x14273f0db: add rsi, rdi
    rsi = t3;

    // 0x14273f0de: imul rsi, r8
    rsi = v2887;

    // 0x14273f0f6: mov r10, r8
    r10 = v2916;

    // 0x14273f10a: mov r8, rbx
    r8 = v2863;

    // 0x14273f10d: sub r8, rcx
    r8 = t4;

    // 0x14273f110: add r8, rdi
    r8 = t5;

    // 0x14273f113: sub r8, rsi
    r8 = t6;

    // 0x14273f120: add rdi, r8
    rdi = t7;

    // 0x14273f123: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14273f12f: add rsi, rcx
    rsi = t8;

    // 0x14273f132: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14273f142: add rsi, rdi
    rsi = v2989;

    // 0x14273f145: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14273f151: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14273f160: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14273f16c: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14273f178: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14273f1a2: mov rdi, rbx
    rdi = v2863;

    // 0x14273f1b9: mov r10, r11
    r10 = v3089;

    // 0x14273f1bc: xor r10, r8
    r10 = v3129;

    // 0x14273f1c3: mov rcx, r10
    rcx = v3140;

    // 0x14273f1ca: mov rax, r10
    rax = v3140;

    // 0x14273f1f2: mov r8, r11
    r8 = v3089;

    // 0x14273f1f5: xor r8, rdi
    r8 = v3190;

    // 0x14273f1fc: mov rcx, r8
    rcx = v3201;

    // 0x14273f203: mov r10, r8
    r10 = v3201;

    // 0x14273f22e: mov r10, r11
    r10 = v3089;

    // 0x14273f231: mov r14, r11
    r14 = v3089;

    // 0x14273f23b: xor r10, r8
    r10 = v3257;

    // 0x14273f242: mov rcx, r10
    rcx = v3281;

    // 0x14273f249: mov r11, r10
    r11 = v3281;

    // 0x14273f250: shr r11, cl
    r11 = v3296;

    // 0x14273f29c: or rcx, rdi
    rcx = v3250;

    // 0x14273f2ac: mov r11, r14
    r11 = v3261;

    // 0x14273f2af: xor r11, rdi
    r11 = v3405;

    // 0x14273f2b6: mov rcx, r11
    rcx = v3416;

    // 0x14273f2bd: mov r14, r11
    r14 = v3416;

    // 0x14273f2ef: imul r8, rcx
    r8 = v3381;

    // 0x14273f314: imul rcx, qword ptr [rbp - 8]
    rcx = v3520;

    // 0x14273f35e: sub rsi, rdx
    rsi = v3631;

    // 0x14273f378: add r9, rdx
    r9 = v3673;

    // 0x14273f380: add r9, rdi
    r9 = v3681;

    // 0x14273f387: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3048;

    // 0x14273f38b: mov rax, rdx
    rax = v3712;

    // 0x14273f38e: shr rax, 0x28
    rax = t9;

    // 0x14273f392: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3022;

    // 0x14273f39a: mov r8, rcx
    r8 = v3723;

    // 0x14273f3a5: add r8, rax
    r8 = v3725;

    // 0x14273f3c3: mov r11d, r15d
    r11 = t10;

    // 0x14273f3c6: and r11d, r9d
    r11 = t11;

    // 0x14273f3d3: mov rax, rdx
    rax = v3712;

    // 0x14273f3d6: and rax, rsi
    rax = t12;

    // 0x14273f3df: mov r10, r8
    r10 = v3742;

    // 0x14273f3ea: add r8, rax
    r8 = v3809;

    // 0x14273f3f8: lea r14d, [r8 + r15]
    r14 = t13;

    // 0x14273f3fc: mov ecx, r14d
    rcx = t13;

    // 0x14273f3ff: sub r14d, eax
    r14 = t13;

    // 0x14273f402: mov rax, r15
    rax = v2818;

    // 0x14273f405: shr rax, 0x1a
    rax = t14;

    // 0x14273f409: mov rdx, r8
    rdx = v3830;

    // 0x14273f412: and ecx, r9d
    rcx = t15;

    // 0x14273f415: and r14d, r9d
    r14 = t16;

    // 0x14273f418: mov rdi, r15
    rdi = v2818;

    // 0x14273f41b: shr rdi, 0x1b
    rdi = t17;

    // 0x14273f41f: mov r13, r8
    r13 = v3830;

    // 0x14273f426: lea eax, [rdi + r13]
    rax = t18;

    // 0x14273f42a: and edi, r9d
    rdi = t19;

    // 0x14273f448: add eax, r12d
    rax = t18;

    // 0x14273f44b: mov esi, eax
    rsi = t18;

    // 0x14273f44d: and esi, r9d
    rsi = t20;

    // 0x14273f450: sub eax, edx
    rax = t18;

    // 0x14273f452: sub eax, r11d
    rax = t18;

    // 0x14273f455: mov ebx, eax
    rbx = t18;

    // 0x14273f457: and ebx, r9d
    rbx = t21;

    // 0x14273f45a: shl rax, 0x1b
    rax = t22;

    // 0x14273f45e: or rax, r14
    rax = t23;

    // 0x14273f465: mov rcx, r8
    rcx = v3830;

    // 0x14273f472: shr r15, 0x36
    r15 = t24;

    // 0x14273f47f: seta r10b
    r10 = t25;

    // 0x14273f496: or edi, r10d
    rdi = t26;

    // 0x14273f4bc: add r15d, ecx
    r15 = t27;

    // 0x14273f4bf: add r15d, edi
    r15 = t28;

    // 0x14273f4c2: sub r15d, esi
    r15 = t28;

    // 0x14273f4cf: and rcx, rax
    rcx = t29;

    // 0x14273f4d2: shl r15, 0x36
    r15 = t30;

    // 0x14273f4d6: or rcx, r15
    rcx = t31;

    // 0x14273f4d9: mov r13, rcx
    r13 = v4262;

    // 0x14273f4e5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2976;

    // 0x14273f4e9: mov rdx, rsi
    rdx = v4284;

    // 0x14273f4ec: and rdx, rcx
    rdx = t32;

    // 0x14273f4ef: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3022;

    // 0x14273f4f3: mov r8, rdi
    r8 = v4295;

    // 0x14273f4f9: mov rax, rsi
    rax = v4284;

    // 0x14273f4fc: mov r12, rsi
    r12 = v4284;

    // 0x14273f4ff: shr rax, 0x1f
    rax = t33;

    // 0x14273f503: and rax, rcx
    rax = t34;

    // 0x14273f50d: shr r12, 0x3e
    r12 = t35;

    // 0x14273f515: mov r14, r8
    r14 = v4299;

    // 0x14273f518: mov r9, r8
    r9 = v4299;

    // 0x14273f523: mov rcx, r14
    rcx = v4357;

    // 0x14273f52e: mov r8, rdx
    r8 = v4370;

    // 0x14273f535: add r8, r9
    r8 = v4353;

    // 0x14273f538: mov rbx, r8
    rbx = v4383;

    // 0x14273f53b: add r8, rcx
    r8 = v4363;

    // 0x14273f54e: mov r15, qword ptr [rbp - 0x30]
    r15 = v3061;

    // 0x14273f552: lea r10, [r8 + r15]
    r10 = v4417;

    // 0x14273f559: add r8, r8
    r8 = v4421;

    // 0x14273f55c: mov rcx, r10
    rcx = v4419;

    // 0x14273f55f: sub r10, r8
    r10 = v4419;

    // 0x14273f573: lea r8, [rsi + r13]
    r8 = t36;

    // 0x14273f577: imul r8, qword ptr [rbp - 8]
    r8 = v4460;

    // 0x14273f57c: mov r13, r15
    r13 = v4417;

    // 0x14273f589: and r13, rax
    r13 = t37;

    // 0x14273f590: and rcx, rax
    rcx = t38;

    // 0x14273f593: shr r15, 0x28
    r15 = t39;

    // 0x14273f59b: mov r13, r11
    r13 = v4410;

    // 0x14273f5aa: mov rax, qword ptr [rbp - 0x18]
    rax = v3022;

    // 0x14273f5e0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3061;

    // 0x14273f5e4: shr rdx, 0x27
    rdx = t40;

    // 0x14273f5f2: adc r13d, dword ptr [rbp - 0x20]
    r13 = t41;

    // 0x14273f5f6: add r13d, eax
    r13 = t41;

    // 0x14273f603: and r10, rax
    r10 = t42;

    // 0x14273f609: sbb r13d, r11d
    r13 = t41;

    // 0x14273f60c: shl r13, 0x28
    r13 = t43;

    // 0x14273f610: or r13, r10
    r13 = t44;

    // 0x14273f617: add rsi, r13
    rsi = t45;

    // 0x14273f61a: sub rsi, r8
    rsi = t46;

    // 0x14273f61d: add r8, qword ptr [rbp - 0x38]
    r8 = t47;

    // 0x14273f62b: add rax, r8
    rax = t48;

    // 0x14273f62e: mov r8, rax
    r8 = v4761;

    // 0x14273f63b: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3089;

    // 0x14273f642: xor rdx, rax
    rdx = v4771;

    // 0x14273f649: mov rcx, rdx
    rcx = v4782;

    // 0x14273f650: mov rdi, rdx
    rdi = v4782;

    // 0x14273f65f: add r8, rsi
    r8 = v4769;

    // 0x14273f671: mov r10, rdi
    r10 = v4845;

    // 0x14273f682: imul rax, qword ptr [rbp - 0xa8]
    rax = t49;

    // 0x14273f694: mov rdx, rax
    rdx = v4867;

    // 0x14273f697: mov r9, rax
    r9 = v4867;

    // 0x14273f69a: xor rdx, rsi
    rdx = t50;

    // 0x14273f69d: imul rdx, rsi
    rdx = t51;

    // 0x14273f6a1: mov rcx, rdx
    rcx = v4884;

    // 0x14273f6a4: shr rcx, 0x3c
    rcx = t52;

    // 0x14273f6a8: mov rax, rdx
    rax = v4884;

    // 0x14273f6ab: shr rax, 0x20
    rax = t53;

    // 0x14273f6af: shr rax, cl
    rax = t54;

    // 0x14273f6b2: xor rax, rdx
    rax = t55;

    // 0x14273f6bf: mov r8, r9
    r8 = v4875;

    // 0x14273f6c2: xor r8, rdi
    r8 = t56;

    // 0x14273f6c5: imul r8, rdi
    r8 = t57;

    // 0x14273f6c9: mov rcx, r8
    rcx = v4931;

    // 0x14273f6cc: shr rcx, 0x3c
    rcx = t58;

    // 0x14273f6d0: mov rdx, r8
    rdx = v4931;

    // 0x14273f6d3: shr rdx, 0x20
    rdx = t59;

    // 0x14273f6d7: shr rdx, cl
    rdx = t60;

    // 0x14273f6da: imul rax, rsi
    rax = t61;

    // 0x14273f6de: xor rdx, r8
    rdx = t62;

    // 0x14273f6e1: imul rdx, rdi
    rdx = t63;

    // 0x14273f6e5: xor rax, rdx
    rax = t64;

    // 0x14273f6f2: mov rdi, r9
    rdi = v4875;

    // 0x14273f6f9: xor rdi, rsi
    rdi = t65;

    // 0x14273f6fc: imul rdi, rsi
    rdi = t66;

    // 0x14273f700: mov rcx, rdi
    rcx = v5004;

    // 0x14273f703: shr rcx, 0x3c
    rcx = t67;

    // 0x14273f707: mov r8, rdi
    r8 = v5004;

    // 0x14273f70a: shr r8, 0x20
    r8 = t68;

    // 0x14273f70e: shr r8, cl
    r8 = t69;

    // 0x14273f71b: xor rcx, rax
    rcx = t70;

    // 0x14273f71e: xor r8, rdi
    r8 = t71;

    // 0x14273f721: imul r8, rsi
    r8 = t72;

    // 0x14273f725: xor r8, rdx
    r8 = t73;

    // 0x14273f732: xor rdi, r8
    rdi = t74;

    // 0x14273f744: or rdi, rcx
    rdi = t75;

    // 0x14273f747: sete sil
    rsi = t76;

    // 0x14273f755: mov r8, r9
    r8 = v4875;

    // 0x14273f758: xor r8, rdi
    r8 = t77;

    // 0x14273f75b: imul r8, rdi
    r8 = t78;

    // 0x14273f75f: mov rcx, r8
    rcx = v5106;

    // 0x14273f762: shr rcx, 0x3c
    rcx = t79;

    // 0x14273f766: mov r9, r8
    r9 = v5106;

    // 0x14273f769: shr r9, 0x20
    r9 = t80;

    // 0x14273f76d: shr r9, cl
    r9 = t81;

    // 0x14273f770: xor r9, r8
    r9 = t82;

    // 0x14273f773: imul r9, rdi
    r9 = t83;

    // 0x14273f777: xor r9, rdx
    r9 = t84;

    // 0x14273f789: sete dl
    rdx = t85;

    // 0x14273f78c: mov r10, rdx
    r10 = v5170;

    // 0x14273f799: mov r9, qword ptr [rbp - 0x18]
    r9 = v3022;

    // 0x14273f79d: mov r8, r9
    r8 = v5176;

    // 0x14273f7a0: xor r8, rdi
    r8 = v5174;

    // 0x14273f7a7: mov rcx, r8
    rcx = v5187;

    // 0x14273f7ae: mov rdx, r8
    rdx = v5187;

    // 0x14273f7b8: and r10d, esi
    r10 = t86;

    // 0x14273f7d0: mov rdi, r9
    rdi = v5176;

    // 0x14273f7d3: xor rdi, rsi
    rdi = v5246;

    // 0x14273f7da: mov rcx, rdi
    rcx = v5257;

    // 0x14273f7e1: mov r8, rdi
    r8 = v5257;

    // 0x14273f80c: mov r8, r9
    r8 = v5176;

    // 0x14273f80f: mov r14, r9
    r14 = v5176;

    // 0x14273f812: xor r8, rsi
    r8 = v5313;

    // 0x14273f819: mov rcx, r8
    rcx = v5326;

    // 0x14273f820: mov r9, r8
    r9 = v5326;

    // 0x14273f841: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3477;

    // 0x14273f848: or rsi, r10
    rsi = t87;

    // 0x14273f852: imul rax, rsi
    rax = t88;

    // 0x14273f856: mov rbx, qword ptr [rbp - 8]
    rbx = v2848;

    // 0x14273f85d: mov r13, qword ptr [rbp - 0x60]
    r13 = v2820;

    // 0x14273f86e: sub rsi, rax
    rsi = t89;

    // 0x14273f87c: imul rsi, r8
    rsi = v5421;

    // 0x14273f891: mov r9, r14
    r9 = v5317;

    // 0x14273f894: xor r9, r8
    r9 = v5455;

    // 0x14273f89b: mov rcx, r9
    rcx = v5466;

    // 0x14273f8a2: mov r10, r9
    r10 = v5466;

    // 0x14273f8d7: mov r10, r8
    r10 = v5536;

    // 0x14273f8e8: mov r8, r14
    r8 = v5317;

    // 0x14273f8eb: xor r8, rdi
    r8 = v5556;

    // 0x14273f8f2: mov rcx, r8
    rcx = v5567;

    // 0x14273f8f9: mov r9, r8
    r9 = v5567;

    // 0x14273f90d: add rsi, rax
    rsi = t90;

    // 0x14273f910: sub r9, rsi
    r9 = t91;

    // 0x14273f91d: add rax, r9
    rax = t92;

    // 0x14273f924: add rax, rsi
    rax = v5614;

    // 0x14273f927: mov rbx, rax
    rbx = v5644;

    // 0x14273f934: mov rax, qword ptr [rbp - 0x48]
    rax = v2976;

    // 0x14273f938: mov rdi, rax
    rdi = v5656;

    // 0x14273f93b: xor rdi, rdx
    rdi = t93;

    // 0x14273f93e: imul rdi, rdx
    rdi = t94;

    // 0x14273f942: mov rcx, rdi
    rcx = v5667;

    // 0x14273f945: shr rcx, 0x3c
    rcx = t95;

    // 0x14273f949: mov rsi, rdi
    rsi = v5667;

    // 0x14273f94c: shr rsi, 0x20
    rsi = t96;

    // 0x14273f950: shr rsi, cl
    rsi = t97;

    // 0x14273f95d: mov r9, rax
    r9 = v5656;

    // 0x14273f960: mov r10, rax
    r10 = v5656;

    // 0x14273f963: xor r9, r8
    r9 = t98;

    // 0x14273f966: imul r9, r8
    r9 = t99;

    // 0x14273f96a: mov rcx, r9
    rcx = v5709;

    // 0x14273f96d: shr rcx, 0x3c
    rcx = t100;

    // 0x14273f971: mov rax, r9
    rax = v5709;

    // 0x14273f974: shr rax, 0x20
    rax = t101;

    // 0x14273f978: shr rax, cl
    rax = t102;

    // 0x14273f97b: xor rsi, rdi
    rsi = t103;

    // 0x14273f97e: imul rsi, rdx
    rsi = t104;

    // 0x14273f982: xor rax, r9
    rax = t105;

    // 0x14273f985: imul rax, r8
    rax = t106;

    // 0x14273f989: xor rsi, rax
    rsi = t107;

    // 0x14273f996: xor rdx, rsi
    rdx = t108;

    // 0x14273f9a3: mov rdi, r10
    rdi = v5700;

    // 0x14273f9a6: xor rdi, rsi
    rdi = t109;

    // 0x14273f9a9: imul rdi, rsi
    rdi = t110;

    // 0x14273f9ad: mov rcx, rdi
    rcx = v5787;

    // 0x14273f9b0: shr rcx, 0x3c
    rcx = t111;

    // 0x14273f9b4: mov r8, rdi
    r8 = v5787;

    // 0x14273f9b7: shr r8, 0x20
    r8 = t112;

    // 0x14273f9bb: shr r8, cl
    r8 = t113;

    // 0x14273f9be: xor r8, rdi
    r8 = t114;

    // 0x14273f9c1: imul r8, rsi
    r8 = t115;

    // 0x14273f9c5: xor r8, rax
    r8 = t116;

    // 0x14273f9d2: xor rsi, r8
    rsi = t117;

    // 0x14273f9df: mov r8, r10
    r8 = v5700;

    // 0x14273f9e2: xor r8, rdi
    r8 = t118;

    // 0x14273f9e5: imul r8, rdi
    r8 = t119;

    // 0x14273f9e9: mov rcx, r8
    rcx = v5854;

    // 0x14273f9ec: shr rcx, 0x3c
    rcx = t120;

    // 0x14273f9f0: mov r9, r8
    r9 = v5854;

    // 0x14273f9f3: shr r9, 0x20
    r9 = t121;

    // 0x14273f9f7: shr r9, cl
    r9 = t122;

    // 0x14273f9fa: or rsi, rdx
    rsi = t123;

    // 0x14273f9fd: xor r9, r8
    r9 = t124;

    // 0x14273fa00: imul r9, rdi
    r9 = t125;

    // 0x14273fa04: xor r9, rax
    r9 = t126;

    // 0x14273fa11: xor rcx, r9
    rcx = t127;

    // 0x14273fa14: mov r8, qword ptr [rbp - 0x70]
    r8 = v3562;

    // 0x14273fa28: mov r11, rbx
    r11 = v5652;

    // 0x14273fa2b: sub r9, rbx
    r9 = t128;

    // 0x14273fa3e: or rcx, rsi
    rcx = t129;

    // 0x14273fa41: sete dil
    rdi = t130;

    // 0x14273fa4f: mov rsi, r10
    rsi = v5700;

    // 0x14273fa52: xor rsi, rdx
    rsi = t131;

    // 0x14273fa55: imul rsi, rdx
    rsi = t132;

    // 0x14273fa59: mov rcx, rsi
    rcx = v5984;

    // 0x14273fa5c: shr rcx, 0x3c
    rcx = t133;

    // 0x14273fa60: mov rbx, rsi
    rbx = v5984;

    // 0x14273fa63: shr rbx, 0x20
    rbx = t134;

    // 0x14273fa67: shr rbx, cl
    rbx = t135;

    // 0x14273fa74: xor rbx, rsi
    rbx = t136;

    // 0x14273fa77: imul rbx, rdx
    rbx = t137;

    // 0x14273fa7b: xor rbx, rax
    rbx = t138;

    // 0x14273fa7e: mov rax, rbx
    rax = v6042;

    // 0x14273fa81: sub rax, r11
    rax = t139;

    // 0x14273fa84: mov r15, r11
    r15 = v5930;

    // 0x14273fa8e: sub rax, r9
    rax = v6051;

    // 0x14273fa91: mov r10, r9
    r10 = v5953;

    // 0x14273faa5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3549;

    // 0x14273faac: mov r9, rsi
    r9 = v6095;

    // 0x14273faaf: xor r9, r8
    r9 = v6093;

    // 0x14273fab6: mov rcx, r9
    rcx = v6106;

    // 0x14273fabd: mov rdx, r9
    rdx = v6106;

    // 0x14273fad1: add r11, rax
    r11 = t140;

    // 0x14273fae5: mov r9, rsi
    r9 = v6095;

    // 0x14273fae8: mov rax, rsi
    rax = v6095;

    // 0x14273faeb: xor r9, r8
    r9 = v6156;

    // 0x14273faf2: mov rcx, r9
    rcx = v6169;

    // 0x14273faf9: mov rsi, r9
    rsi = v6169;

    // 0x14273fb00: shr rsi, cl
    rsi = v6184;

    // 0x14273fb24: mov r9, rax
    r9 = v6160;

    // 0x14273fb27: mov r14, rax
    r14 = v6160;

    // 0x14273fb2a: xor r9, rdx
    r9 = v6225;

    // 0x14273fb31: mov rcx, r9
    rcx = v6238;

    // 0x14273fb38: mov r12, r9
    r12 = v6238;

    // 0x14273fb5d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2916;

    // 0x14273fb70: add rdx, r15
    rdx = v6059;

    // 0x14273fb7d: sub r13, rdx
    r13 = t141;

    // 0x14273fb95: mov rax, r14
    rax = v6229;

    // 0x14273fb98: mov r10, r14
    r10 = v6229;

    // 0x14273fb9b: xor rax, r9
    rax = v6353;

    // 0x14273fba2: mov rcx, rax
    rcx = v6366;

    // 0x14273fba9: mov r12, rax
    r12 = v6366;

    // 0x14273fbbd: mov r15, qword ptr [rbp - 0x80]
    r15 = v3693;

    // 0x14273fbc1: mov r14, qword ptr [rbp - 0x58]
    r14 = v4815;

    // 0x14273fbf1: mov rdi, rcx
    rdi = v6453;

    // 0x14273fc02: xor r10, rax
    r10 = v6473;

    // 0x14273fc09: mov rcx, r10
    rcx = v6482;

    // 0x14273fc10: mov r8, r10
    r8 = v6482;

    // 0x14273fc24: mov rax, r8
    rax = v6522;

    // 0x14273fc27: sub rax, qword ptr [rbp - 0xb8]
    rax = t142;

    // 0x14273fc2e: sub rax, qword ptr [rbp - 0xc0]
    rax = v6531;

    // 0x14273fc35: sub rax, r11
    rax = v6539;

    // 0x14273fc38: sub rax, r13
    rax = v6547;

    // 0x14273fc45: add rcx, rax
    rcx = t143;

    // 0x14273fc48: add rdx, qword ptr [rbp - 0xb0]
    rdx = t144;

    // 0x14273fc4f: add rdx, r13
    rdx = v6573;

    // 0x14273fc5c: add rax, rdx
    rax = t145;

    // 0x14273fc63: add rax, rcx
    rax = v6591;

    // 0x14273fc6a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2805;

    // 0x14273fc71: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3048;

    // 0x14273fc75: sub r12, rcx
    r12 = t146;

    // 0x14273fc78: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5384;

    // 0x14273fc7f: mov rax, r9
    rax = v6634;

    // 0x14273fc82: imul rax, r12
    rax = t147;

    // 0x14273fc86: add rcx, rax
    rcx = t148;

    // 0x14273fc8d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3061;

    // 0x14273fc91: sub rdx, rcx
    rdx = t149;

    // 0x14273fc94: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5429;

    // 0x14273fc9b: imul rdx, rsi
    rdx = v6663;

    // 0x14273fca3: add rax, rdx
    rax = t150;

    // 0x14273fca6: sub r12, rax
    r12 = t151;

    // 0x14273fcb3: mov rax, qword ptr [rbp - 0x20]
    rax = v4845;

    // 0x14273fcba: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5940;

    // 0x14273fcc5: add r13, rax
    r13 = v6706;

    // 0x14273fcd2: add rdx, rbx
    rdx = t152;

    // 0x14273fce6: imul r11, r9
    r11 = t153;

    // 0x14273fcf4: imul r9, rax
    r9 = t154;

    // 0x14273fcf8: mov rax, qword ptr [rbp - 0x40]
    rax = v2997;

    // 0x14273fcfc: add r9, rax
    r9 = t155;

    // 0x14273fd02: add rdx, rax
    rdx = t156;

    // 0x14273fd05: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6013;

    // 0x14273fd17: sub r8, rdx
    r8 = v6803;

    // 0x14273fd31: add rdx, r11
    rdx = t157;

    // 0x14273fd34: imul rdx, rsi
    rdx = v6831;

    // 0x14273fd3f: sub r11, rdx
    r11 = t158;

    // 0x14273fd4c: add rcx, r11
    rcx = t159;

    // 0x14273fd4f: mov rbx, qword ptr [rbp - 8]
    rbx = v5536;

    // 0x14273fd5b: or rbx, r14
    rbx = v6786;

    // 0x14273fd68: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3022;

    // 0x14273fd70: mov rax, qword ptr [rbp - 0x28]
    rax = v4262;

    // 0x14273fd74: add rax, rdx
    rax = v6904;

    // 0x14273fd77: imul rax, rsi
    rax = v6906;

    // 0x14273fd7f: or rsi, r15
    rsi = v6671;

    // 0x14273fd82: or rsi, rbx
    rsi = v6929;

    // 0x14273fd85: or rbx, r15
    rbx = v6716;

    // 0x14273fd88: mov r8, r11
    r8 = v6854;

    // 0x14273fd8b: sub r8, rcx
    r8 = v6950;

    // 0x14273fd98: add rcx, r8
    rcx = t160;

    // 0x14273fda3: sub r8, rcx
    r8 = v6952;

    // 0x14273fdb0: add r15, r8
    r15 = t161;

    // 0x14273fdb7: sub r8, r15
    r8 = v6985;

    // 0x14273fdc4: add r14, r8
    r14 = t162;

    // 0x14273fdc7: mov rax, qword ptr [rbp - 0x70]
    rax = v6307;

    // 0x14273fdcf: sub r8, r14
    r8 = v7007;

    // 0x14273fddc: add rcx, r8
    rcx = t163;

    // 0x14273fddf: mov r8, rsi
    r8 = v6936;

    // 0x14273fde2: or r8, rax
    r8 = v7049;

    // 0x14273fde5: mov r11, qword ptr [rbp - 0x80]
    r11 = v6453;

    // 0x14273fde9: or r8, r11
    r8 = v7051;

    // 0x14273fdfc: or r11, rax
    r11 = v7025;

    // 0x14273fdff: mov rax, qword ptr [rbp - 0x90]
    rax = v3089;

    // 0x14273fe06: mov r10, qword ptr [rbp - 0x50]
    r10 = v6642;

    // 0x14273fe0a: sub rax, r10
    rax = t164;

    // 0x14273fe0d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6673;

    // 0x14273fe11: sub rax, rcx
    rax = t165;

    // 0x14273fe14: add rcx, r10
    rcx = t166;

    // 0x14273fe1b: sub rax, r12
    rax = v7118;

    // 0x14273fe1e: add rcx, r12
    rcx = v7126;

    // 0x14273fe25: add rcx, rax
    rcx = v7146;

    // 0x14273fe28: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x14273fe2f: mov rax, qword ptr [rbp - 0x10]
    rax = v6603;

    // 0x14273fe44: imul rax, r8
    rax = v7192;

    // 0x14273fe55: imul r12, qword ptr [rbp - 0x48]
    r12 = v2976;

    // 0x14273fe6b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3022;

    // 0x14273fe7a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6914;

    // 0x14273fe7e: sub rdi, rcx
    rdi = t167;

    // 0x14273fe85: add rdx, qword ptr [rbp - 0x78]
    rdx = v4717;

    // 0x14273fe89: add rax, rcx
    rax = v7242;

    // 0x14273fe8c: sub rdx, rcx
    rdx = t168;

    // 0x14273fe8f: add rax, rdi
    rax = v7264;

    // 0x14273fe92: sub rdx, rdi
    rdx = v7272;

    // 0x14273fe99: add rdx, rax
    rdx = v7280;

    // 0x14273fead: imul rax, qword ptr [rbp - 0xa8]
    rax = t169;

    // 0x14273feb5: imul rax, r8
    rax = v7321;

    // 0x14273feb9: add rax, qword ptr [rbp - 0x38]
    rax = t170;

    // 0x14273fec4: or rsi, qword ptr [rbp - 0x68]
    rsi = t171;

    // 0x14273fec8: or rsi, qword ptr [rbp - 0xa0]
    rsi = t172;

    // 0x14273fecf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3074;

    // 0x14273fed6: mov rax, rcx
    rax = v7362;

    // 0x14273fed9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3089;

    // 0x14273fee0: sub rax, rdx
    rax = v7364;

    // 0x14273fee3: imul rsi, rax
    rsi = t173;

    // 0x14273fee7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3549;

    // 0x14273feee: sub rdi, rdx
    rdi = v7380;

    // 0x14273fef1: and rcx, 0xffffffffffffff00
    rcx = t174;

    // 0x14273fef8: add rdi, rcx
    rdi = v7390;

    // 0x14273fefb: sub rdi, rsi
    rdi = t175;

    // 0x14273ff02: add rdi, rsi
    rdi = v7376;

    // 0x14273ff05: add rdi, rdx
    rdi = v7417;

    // 0x14273ff16: add r13, qword ptr [rbp - 0x40]
    r13 = v7444;

    // 0x14273ff27: add rax, qword ptr [rbp - 0x58]
    rax = v7462;

    // 0x14273ff32: add r9, qword ptr [rbp - 0x88]
    r9 = t176;

    // 0x14273ff39: add r9, qword ptr [rbp - 0x20]
    r9 = v7489;

    // 0x14273ff3d: add r9, qword ptr [rbp - 8]
    r9 = v7497;

    // 0x14273ff41: add r9, r15
    r9 = v7505;

    // 0x14273ff44: add r9, r14
    r9 = v7513;

    // 0x14273ff47: add r9, qword ptr [rbp - 0x60]
    r9 = v7521;

    // 0x14273ff55: add rax, r9
    rax = t177;

    // 0x14273ff58: add rax, qword ptr [rbp - 0x10]
    rax = t178;

    // 0x14273ff5c: mov r12, r10
    r12 = v7166;

    // 0x14273ff66: pop rbp
    rbp = v2057;

    // 0x14040a12e: mov rsp, r12
    rsp = v7555;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7158;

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
    rsi = v7208;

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
    rax = v7300;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7329;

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
    rdx = v7425;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040a13e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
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
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x1403b0985: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f64bea: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f64bfb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14273f05e: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14273f06d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xd5;
    *(uint8_t*)0x7fff001fed86 = 0x32;
    *(uint8_t*)0x7fff001fed85 = 0x3b;
    *(uint8_t*)0x7fff001fed84 = 0x53;
    *(uint8_t*)0x7fff001fed83 = 0x3c;
    *(uint8_t*)0x7fff001fed82 = 0xa5;
    *(uint8_t*)0x7fff001fed81 = 0x91;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14273f079: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t263;
    *(uint8_t*)0x7fff001fedae = t264;
    *(uint8_t*)0x7fff001fedad = t265;
    *(uint8_t*)0x7fff001fedac = t266;
    *(uint8_t*)0x7fff001fedab = t267;
    *(uint8_t*)0x7fff001fedaa = t268;
    *(uint8_t*)0x7fff001feda9 = t269;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x14273f0a6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2233af289d8a20f2;

    // 0x14273f0b0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2848;

    // 0x14273f0ef: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x9d0bed1b0d1b8130;

    // 0x14273f0f9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x14273f12b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t270;
    *(uint8_t*)0x7fff001fedee = t271;
    *(uint8_t*)0x7fff001feded = t272;
    *(uint8_t*)0x7fff001fedec = t273;
    *(uint8_t*)0x7fff001fedeb = t274;
    *(uint8_t*)0x7fff001fedea = t275;
    *(uint8_t*)0x7fff001fede9 = t276;
    *(uint64_t*)0x7fff001fede8 = v2976;

    // 0x14273f13a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2997;

    // 0x14273f14d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3022;

    // 0x14273f159: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t277;
    *(uint8_t*)0x7fff001fed8e = t278;
    *(uint8_t*)0x7fff001fed8d = t279;
    *(uint8_t*)0x7fff001fed8c = t280;
    *(uint8_t*)0x7fff001fed8b = t281;
    *(uint8_t*)0x7fff001fed8a = t282;
    *(uint8_t*)0x7fff001fed89 = t283;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x14273f168: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t284;
    *(uint8_t*)0x7fff001fede6 = t285;
    *(uint8_t*)0x7fff001fede5 = t286;
    *(uint8_t*)0x7fff001fede4 = t287;
    *(uint8_t*)0x7fff001fede3 = t288;
    *(uint8_t*)0x7fff001fede2 = t289;
    *(uint8_t*)0x7fff001fede1 = t290;
    *(uint64_t*)0x7fff001fede0 = v3048;

    // 0x14273f174: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t291;
    *(uint8_t*)0x7fff001fee06 = t292;
    *(uint8_t*)0x7fff001fee05 = t293;
    *(uint8_t*)0x7fff001fee04 = t294;
    *(uint8_t*)0x7fff001fee03 = t295;
    *(uint8_t*)0x7fff001fee02 = t296;
    *(uint8_t*)0x7fff001fee01 = t297;
    *(uint64_t*)0x7fff001fee00 = v3061;

    // 0x14273f180: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t298;
    *(uint8_t*)0x7fff001fed46 = t299;
    *(uint8_t*)0x7fff001fed45 = t300;
    *(uint8_t*)0x7fff001fed44 = t301;
    *(uint8_t*)0x7fff001fed43 = t302;
    *(uint8_t*)0x7fff001fed42 = t303;
    *(uint8_t*)0x7fff001fed41 = t304;
    *(uint64_t*)0x7fff001fed40 = v3074;

    // 0x14273f1a5: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2863;

    // 0x14273f234: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3089;

    // 0x14273f25d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3186;

    // 0x14273f2db: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f2e8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3477;

    // 0x14273f325: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xfe98a16b35bcfaf4;

    // 0x14273f32c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3549;

    // 0x14273f336: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3562;

    // 0x14273f34d: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x14273f383: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3693;

    // 0x14273f3b9: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3759;

    // 0x14273f3c3: mov r11d, r15d
    *(bytes<0>*)<sym> = t305;

    // 0x14273f3c6: and r11d, r9d
    *(bytes<0>*)<sym> = t306;

    // 0x14273f3f8: lea r14d, [r8 + r15]
    *(bytes<0>*)<sym> = t305;

    // 0x14273f412: and ecx, r9d
    *(bytes<0>*)<sym> = t307;

    // 0x14273f415: and r14d, r9d
    *(bytes<0>*)<sym> = t307;

    // 0x14273f426: lea eax, [rdi + r13]
    *(bytes<0>*)<sym> = t308;

    // 0x14273f42a: and edi, r9d
    *(bytes<0>*)<sym> = t309;

    // 0x14273f42d: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x14273f437: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f441: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f44d: and esi, r9d
    *(bytes<0>*)<sym> = t310;

    // 0x14273f457: and ebx, r9d
    *(bytes<0>*)<sym> = t310;

    // 0x14273f47d: cmp edi, esi
    *(bytes<0>*)<sym> = t311;

    // 0x14273f488: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f496: or edi, r10d
    *(bytes<0>*)<sym> = t312;

    // 0x14273f49c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f4a9: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f4bc: add r15d, ecx
    *(bytes<0>*)<sym> = t313;

    // 0x14273f4bf: add r15d, edi
    *(bytes<0>*)<sym> = t314;

    // 0x14273f4dc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t315;
    *(uint8_t*)0x7fff001fee0e = t316;
    *(uint8_t*)0x7fff001fee0d = t317;
    *(uint8_t*)0x7fff001fee0c = t318;
    *(uint8_t*)0x7fff001fee0b = t319;
    *(uint8_t*)0x7fff001fee0a = t320;
    *(uint8_t*)0x7fff001fee09 = t321;
    *(uint64_t*)0x7fff001fee08 = v4262;

    // 0x14273f58c: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t322;
    *(uint8_t*)0x7fff001fedbe = t323;
    *(uint8_t*)0x7fff001fedbd = t324;
    *(uint8_t*)0x7fff001fedbc = t325;
    *(uint8_t*)0x7fff001fedbb = t326;
    *(uint8_t*)0x7fff001fedba = t327;
    *(uint8_t*)0x7fff001fedb9 = t328;
    *(uint64_t*)0x7fff001fedb8 = v4470;

    // 0x14273f597: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t329;
    *(uint8_t*)0x7fff001fee16 = t330;
    *(uint8_t*)0x7fff001fee15 = t331;
    *(uint8_t*)0x7fff001fee14 = t332;
    *(uint8_t*)0x7fff001fee13 = t333;
    *(uint8_t*)0x7fff001fee12 = t334;
    *(uint8_t*)0x7fff001fee11 = t335;
    *(uint64_t*)0x7fff001fee10 = v4495;

    // 0x14273f5b9: cmp r9, rbx
    *(bytes<0>*)<sym> = v4353;

    // 0x14273f5cc: cmp r11, rbx
    *(bytes<0>*)<sym> = v4410;

    // 0x14273f5ee: cmp rcx, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t336;

    // 0x14273f5f2: adc r13d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t337;

    // 0x14273f606: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f613: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t338;
    *(uint8_t*)0x7fff001fedbe = t339;
    *(uint8_t*)0x7fff001fedbd = t340;
    *(uint8_t*)0x7fff001fedbc = t341;
    *(uint8_t*)0x7fff001fedbb = t342;
    *(uint8_t*)0x7fff001fedba = t343;
    *(uint8_t*)0x7fff001fedb9 = t344;
    *(uint64_t*)0x7fff001fedb8 = v4717;

    // 0x14273f662: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t345;
    *(uint8_t*)0x7fff001fedde = t346;
    *(uint8_t*)0x7fff001feddd = t347;
    *(uint8_t*)0x7fff001feddc = t348;
    *(uint8_t*)0x7fff001feddb = t349;
    *(uint8_t*)0x7fff001fedda = t350;
    *(uint8_t*)0x7fff001fedd9 = t351;
    *(uint64_t*)0x7fff001fedd8 = v4815;

    // 0x14273f674: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4845;

    // 0x14273f6f5: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v4875;

    // 0x14273f786: cmp r9, rcx
    *(bytes<0>*)<sym> = t359;

    // 0x14273f7b8: and r10d, esi
    *(bytes<0>*)<sym> = t360;

    // 0x14273f7bb: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t361;
    *(uint8_t*)0x7fff001fedce = t362;
    *(uint8_t*)0x7fff001fedcd = t363;
    *(uint8_t*)0x7fff001fedcc = t364;
    *(uint8_t*)0x7fff001fedcb = t365;
    *(uint8_t*)0x7fff001fedca = t366;
    *(uint8_t*)0x7fff001fedc9 = t367;
    *(uint64_t*)0x7fff001fedc8 = v5217;

    // 0x14273f84b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t368;
    *(uint8_t*)0x7fff001fed5e = t369;
    *(uint8_t*)0x7fff001fed5d = t370;
    *(uint8_t*)0x7fff001fed5c = t371;
    *(uint8_t*)0x7fff001fed5b = t372;
    *(uint8_t*)0x7fff001fed5a = t373;
    *(uint8_t*)0x7fff001fed59 = t374;
    *(uint64_t*)0x7fff001fed58 = v5384;

    // 0x14273f875: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5429;

    // 0x14273f8c3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe0d599cc3023ca57;

    // 0x14273f8da: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5536;

    // 0x14273fa31: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5940;

    // 0x14273fa6d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6013;

    // 0x14273fa87: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t375;
    *(uint8_t*)0x7fff001fed7e = t376;
    *(uint8_t*)0x7fff001fed7d = t377;
    *(uint8_t*)0x7fff001fed7c = t378;
    *(uint8_t*)0x7fff001fed7b = t379;
    *(uint8_t*)0x7fff001fed7a = t380;
    *(uint8_t*)0x7fff001fed79 = t381;
    *(uint64_t*)0x7fff001fed78 = v5930;

    // 0x14273fa94: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5953;

    // 0x14273fb68: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6307;

    // 0x14273fbc5: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001ff00f = t382;
    *(uint8_t*)0x7fff001ff00e = t383;
    *(uint8_t*)0x7fff001ff00d = t384;
    *(uint8_t*)0x7fff001ff00c = t385;
    *(uint8_t*)0x7fff001ff00b = t386;
    *(uint8_t*)0x7fff001ff00a = t387;
    *(uint8_t*)0x7fff001ff009 = t388;
    *(uint64_t*)0x7fff001ff008 = v6399;

    // 0x14273fbe0: cmp r12, rax
    *(bytes<0>*)<sym> = 0x78ebb3c634e3dd0a;

    // 0x14273fbf4: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6453;

    // 0x14273fc66: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v6603;

    // 0x14273fc89: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t396;
    *(uint8_t*)0x7fff001fede6 = t397;
    *(uint8_t*)0x7fff001fede5 = t398;
    *(uint8_t*)0x7fff001fede4 = t399;
    *(uint8_t*)0x7fff001fede3 = t400;
    *(uint8_t*)0x7fff001fede2 = t401;
    *(uint8_t*)0x7fff001fede1 = t402;
    *(uint64_t*)0x7fff001fede0 = v6642;

    // 0x14273fc9f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t403;
    *(uint8_t*)0x7fff001fee06 = t404;
    *(uint8_t*)0x7fff001fee05 = t405;
    *(uint8_t*)0x7fff001fee04 = t406;
    *(uint8_t*)0x7fff001fee03 = t407;
    *(uint8_t*)0x7fff001fee02 = t408;
    *(uint8_t*)0x7fff001fee01 = t409;
    *(uint64_t*)0x7fff001fee00 = v6673;

    // 0x14273fd10: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6788;

    // 0x14273fd38: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t410;
    *(uint8_t*)0x7fff001fedae = t411;
    *(uint8_t*)0x7fff001fedad = t412;
    *(uint8_t*)0x7fff001fedac = t413;
    *(uint8_t*)0x7fff001fedab = t414;
    *(uint8_t*)0x7fff001fedaa = t415;
    *(uint8_t*)0x7fff001feda9 = t416;
    *(uint64_t*)0x7fff001feda8 = v6839;

    // 0x14273fd57: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6874;

    // 0x14273fd7b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t417;
    *(uint8_t*)0x7fff001fee0e = t418;
    *(uint8_t*)0x7fff001fee0d = t419;
    *(uint8_t*)0x7fff001fee0c = t420;
    *(uint8_t*)0x7fff001fee0b = t421;
    *(uint8_t*)0x7fff001fee0a = t422;
    *(uint8_t*)0x7fff001fee09 = t423;
    *(uint64_t*)0x7fff001fee08 = v6914;

    // 0x14273fd9f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6970;

    // 0x14273fdf0: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7067;

    // 0x14273fdf8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7082;

    // 0x14273fe33: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t424;
    *(uint8_t*)0x7fff001fee46 = t425;
    *(uint8_t*)0x7fff001fee45 = t426;
    *(uint8_t*)0x7fff001fee44 = t427;
    *(uint8_t*)0x7fff001fee43 = t428;
    *(uint8_t*)0x7fff001fee42 = t429;
    *(uint8_t*)0x7fff001fee41 = t430;
    *(uint64_t*)0x7fff001fee40 = v7168;

    // 0x14273fe36: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t431;
    *(uint8_t*)0x7fff001fee4e = t432;
    *(uint8_t*)0x7fff001fee4d = t433;
    *(uint8_t*)0x7fff001fee4c = t434;
    *(uint8_t*)0x7fff001fee4b = t435;
    *(uint8_t*)0x7fff001fee4a = t436;
    *(uint8_t*)0x7fff001fee49 = t437;
    *(uint64_t*)0x7fff001fee48 = v7158;

    // 0x14273fe5a: mov qword ptr [r10 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t438;
    *(uint8_t*)0x7fff001feece = t439;
    *(uint8_t*)0x7fff001feecd = t440;
    *(uint8_t*)0x7fff001feecc = t441;
    *(uint8_t*)0x7fff001feecb = t442;
    *(uint8_t*)0x7fff001feeca = t443;
    *(uint8_t*)0x7fff001feec9 = t444;
    *(uint64_t*)0x7fff001feec8 = v7208;

    // 0x14273fe9c: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t445;
    *(uint8_t*)0x7fff001fef36 = t446;
    *(uint8_t*)0x7fff001fef35 = t447;
    *(uint8_t*)0x7fff001fef34 = t448;
    *(uint8_t*)0x7fff001fef33 = t449;
    *(uint8_t*)0x7fff001fef32 = t450;
    *(uint8_t*)0x7fff001fef31 = t451;
    *(uint64_t*)0x7fff001fef30 = v7300;

    // 0x14273febd: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t452;
    *(uint8_t*)0x7fff001fef46 = t453;
    *(uint8_t*)0x7fff001fef45 = t454;
    *(uint8_t*)0x7fff001fef44 = t455;
    *(uint8_t*)0x7fff001fef43 = t456;
    *(uint8_t*)0x7fff001fef42 = t457;
    *(uint8_t*)0x7fff001fef41 = t458;
    *(uint64_t*)0x7fff001fef40 = v7329;

    // 0x14273ff08: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
    *(uint64_t*)0x7fff001fefb0 = v7425;

    // 0x14273ff2b: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xdf;
    *(uint8_t*)0x7fff001fefde = 0x5b;
    *(uint8_t*)0x7fff001fefdd = 0xd2;
    *(uint8_t*)0x7fff001fefdc = 0xde;
    *(uint8_t*)0x7fff001fefdb = 0xf1;
    *(uint8_t*)0x7fff001fefda = 0x6;
    *(uint8_t*)0x7fff001fefd9 = 0x8a;
    *(uint64_t*)0x7fff001fefd8 = v7470;

    // 0x14040a131: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xa1;
    *(uint64_t*)0x7fff001fee38 = 0x14040a136;

    // 0x14040a13e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xa1;
    *(uint64_t*)0x7fff001feff8 = 0x14040a142;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;
```
