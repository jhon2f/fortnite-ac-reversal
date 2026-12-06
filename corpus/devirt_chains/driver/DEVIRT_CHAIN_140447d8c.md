# Devirtualized pseudocode — chain driver_140447d8c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447d8c` |
| seed | `0x31c7e50c3ebc4e4d` |
| insns_emulated | `3565` |
| expected_insns | `942` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1402` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 896 |
| raw mem_writes | 6211 |
| stmts after lifting | 2069 |
| constant-only writes before fold | 1042 |
| constant-only writes after fold  | 1042 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 565 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1404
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
    t9 = (v2989 + v3010)
   t10 = (v3714 >> 0x28)
   t11 = zext<?>(v3780)
   t12 = zext<?>(v3783)
   t13 = (v3793 & v3791)
   t14 = zext<?>(v3863)
   t15 = (v3876 >> 0x1a)
   t16 = zext<?>(v3901)
   t17 = zext<?>(v3909)
   t18 = (v3917 >> 0x1b)
   t19 = zext<?>(v3935)
   t20 = zext<?>(v3938)
   t21 = zext<?>(v4001)
   t22 = zext<?>(v4027)
   t23 = (v4017 << 0x1b)
   t24 = (v4035 | v3910)
   t25 = (v2818 >> 0x36)
   t26 = concat(0x0, (((~(v4102) & ~(v4106)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v4141)
   t28 = zext<?>(v4220)
   t29 = zext<?>(v4229)
   t30 = (v4246 & v4042)
   t31 = (v4238 << 0x36)
   t32 = (v4248 | v4255)
   t33 = (v4286 & v4282)
   t34 = (v4306 >> 0x1f)
   t35 = (v4310 & v4282)
   t36 = (v4308 >> 0x3e)
   t37 = (v4452 + v4269)
   t38 = (v4466 & v4468)
   t39 = (v4436 & v4468)
   t40 = (v4417 >> 0x28)
   t41 = (v4637 >> 0x27)
   t42 = zext<?>(v4668)
   t43 = (v4438 & v4685)
   t44 = (v4702 << 0x28)
   t45 = (v4710 | v4687)
   t46 = (v4452 + v4717)
   t47 = (v4735 - v4462)
   t48 = (v4462 + v3759)
   t49 = (v4759 + v4751)
   t50 = (v4769 + v4811)
   t51 = (v4865 * v3035)
   t52 = (v4873 ^ v4871)
   t53 = (v4877 * v4871)
   t54 = (v4888 >> 0x3c)
   t55 = (v4897 >> 0x20)
   t56 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t57 = (v4906 ^ v4884)
   t58 = (v4922 ^ v4920)
   t59 = (v4924 * v4920)
   t60 = (v4935 >> 0x3c)
   t61 = (v4944 >> 0x20)
   t62 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t63 = (v4913 * v4871)
   t64 = (v4953 ^ v4931)
   t65 = (v4964 * v4920)
   t66 = (v4960 ^ v4971)
   t67 = (v4984 ^ v4982)
   t68 = (v4997 * v4982)
   t69 = (v5008 >> 0x3c)
   t70 = (v5017 >> 0x20)
   t71 = (v5019 >> (zext<64>(extract<7:0>(v5010)) & 0x3f))
   t72 = (v5033 ^ v4975)
   t73 = (v5026 ^ v5004)
   t74 = (v5042 * v4982)
   t75 = (v5049 ^ v4971)
   t76 = (v5060 ^ v5053)
   t77 = (v5062 | v5035)
   t78 = concat(0x0, ((v5091 == 1) ? 0x1 : 0x0))
   t79 = (v5097 ^ v5095)
   t80 = (v5099 * v5095)
   t81 = (v5110 >> 0x3c)
   t82 = (v5119 >> 0x20)
   t83 = (v5121 >> (zext<64>(extract<7:0>(v5112)) & 0x3f))
   t84 = (v5128 ^ v5106)
   t85 = (v5135 * v5095)
   t86 = (v5142 ^ v4971)
   t87 = concat(0x0, ((v5168 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5216)
   t89 = (v5382 | v5217)
   t90 = (v5071 * v5384)
   t91 = (v5419 - v5402)
   t92 = (v5442 + v5402)
   t93 = (v5607 - v5614)
   t94 = (v5630 + v5622)
   t95 = (v5658 ^ v5654)
   t96 = (v5660 * v5654)
   t97 = (v5671 >> 0x3c)
   t98 = (v5680 >> 0x20)
   t99 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
  t100 = (v5698 ^ v5696)
  t101 = (v5702 * v5696)
  t102 = (v5713 >> 0x3c)
  t103 = (v5722 >> 0x20)
  t104 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
  t105 = (v5689 ^ v5667)
  t106 = (v5738 * v5654)
  t107 = (v5731 ^ v5709)
  t108 = (v5749 * v5696)
  t109 = (v5745 ^ v5756)
  t110 = (v5767 ^ v5760)
  t111 = (v5778 ^ v5776)
  t112 = (v5780 * v5776)
  t113 = (v5791 >> 0x3c)
  t114 = (v5800 >> 0x20)
  t115 = (v5802 >> (zext<64>(extract<7:0>(v5793)) & 0x3f))
  t116 = (v5809 ^ v5787)
  t117 = (v5816 * v5776)
  t118 = (v5823 ^ v5756)
  t119 = (v5834 ^ v5827)
  t120 = (v5845 ^ v5843)
  t121 = (v5847 * v5843)
  t122 = (v5858 >> 0x3c)
  t123 = (v5867 >> 0x20)
  t124 = (v5869 >> (zext<64>(extract<7:0>(v5860)) & 0x3f))
  t125 = (v5836 | v5769)
  t126 = (v5876 ^ v5854)
  t127 = (v5890 * v5843)
  t128 = (v5897 ^ v5756)
  t129 = (v5908 ^ v5901)
  t130 = (v5928 - v5652)
  t131 = (v5910 | v5883)
  t132 = concat(0x0, ((v5969 == 1) ? 0x1 : 0x0))
  t133 = (v5975 ^ v5973)
  t134 = (v5977 * v5973)
  t135 = (v5988 >> 0x3c)
  t136 = (v5997 >> 0x20)
  t137 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t138 = zext<?>(v6013)
  t139 = (v6006 ^ v5984)
  t140 = (v6032 * v5973)
  t141 = (v6039 ^ v5756)
  t142 = (v6050 - v5930)
  t143 = (v6052 - v5953)
  t144 = (v6136 + v6073)
  t145 = (v6138 * v6014)
  t146 = (v6081 + v6295)
  t147 = (v6321 + v6060)
  t148 = (v6331 - v6323)
  t149 = (v6530 - v5930)
  t150 = (v6532 - v5953)
  t151 = (v6540 - v6295)
  t152 = (v6548 - v6341)
  t153 = (v6564 + v6556)
  t154 = (v6323 + v2792)
  t155 = (v6574 + v6341)
  t156 = (v6590 + v6582)
  t157 = (v6623 - v6625)
  t158 = (v6637 * v6627)
  t159 = (v6625 + v6639)
  t160 = (v6662 - v6643)
  t161 = (v6639 + v6674)
  t162 = (v6627 - v6689)
  t163 = (v6731 + v6043)
  t164 = (v6743 * v6635)
  t165 = (v6635 * v6755)
  t166 = (v6757 + v6761)
  t167 = (v6733 + v6771)
  t168 = (v6779 * v6787)
  t169 = (v6804 - v6789)
  t170 = (v6820 + v6812)
  t171 = (v6830 + v6751)
  t172 = (v6751 - v6840)
  t173 = (v6863 + v6855)
  t174 = (v6930 | v6890)
  t175 = (v6890 | v6717)
  t176 = (v6961 + v6953)
  t177 = (v6953 - v6971)
  t178 = (v6994 + v6986)
  t179 = (v6996 * v6787)
  t180 = (v6986 - v7004)
  t181 = (v7016 + v7008)
  t182 = (v7008 - v7028)
  t183 = (v7040 + v7032)
  t184 = (v7050 | v7026)
  t185 = -(v7107)
  t186 = (v7109 - v7117)
  t187 = (v7117 + v7107)
  t188 = (v6697 * v6944)
  t189 = (v7119 - v7135)
  t190 = (v7127 + v7135)
  t191 = (v7147 + v7155)
  t192 = (v7193 * v7061)
  t193 = (v7199 + v7195)
  t194 = (v7201 * v2976)
  t195 = -(v7243)
  t196 = (v7245 * v6944)
  t197 = (v7257 - v7243)
  t198 = (v7265 + v7253)
  t199 = (v7273 - v7253)
  t200 = (v7297 + v7281)
  t201 = (v7320 * v3035)
  t202 = (v7322 * v7061)
  t203 = (v7326 + v4875)
  t204 = (v6937 | v5217)
  t205 = (v7349 | v3477)
  t206 = (v7356 * v7369)
  t207 = (v7363 & 0xffffffffffffff00)
  t208 = (v7398 - v7377)
  t209 = (v7414 + v7377)
  t210 = (v7445 + v6789)
  t211 = (v7461 + v7453)
  t212 = (v6763 + v6840)
  t213 = (v7498 + v6971)
  t214 = (v7506 + v7004)
  t215 = (v7514 + v7028)
  t216 = (v7538 + v7530)
  t217 = (v7540 + v6604)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v2805)
  t303 = extract<55:48>(v2805)
  t304 = extract<47:40>(v2805)
  t305 = extract<39:32>(v2805)
  t306 = extract<31:24>(v2805)
  t307 = extract<23:16>(v2805)
  t308 = extract<15:8>(v2805)
  t309 = extract<63:56>(v2976)
  t310 = extract<55:48>(v2976)
  t311 = extract<47:40>(v2976)
  t312 = extract<39:32>(v2976)
  t313 = extract<31:24>(v2976)
  t314 = extract<23:16>(v2976)
  t315 = extract<15:8>(v2976)
  t316 = extract<63:56>(v3035)
  t317 = extract<55:48>(v3035)
  t318 = extract<47:40>(v3035)
  t319 = extract<39:32>(v3035)
  t320 = extract<31:24>(v3035)
  t321 = extract<23:16>(v3035)
  t322 = extract<15:8>(v3035)
  t323 = extract<63:56>(v3048)
  t324 = extract<55:48>(v3048)
  t325 = extract<47:40>(v3048)
  t326 = extract<39:32>(v3048)
  t327 = extract<31:24>(v3048)
  t328 = extract<23:16>(v3048)
  t329 = extract<15:8>(v3048)
  t330 = extract<63:56>(v3061)
  t331 = extract<55:48>(v3061)
  t332 = extract<47:40>(v3061)
  t333 = extract<39:32>(v3061)
  t334 = extract<31:24>(v3061)
  t335 = extract<23:16>(v3061)
  t336 = extract<15:8>(v3061)
  t337 = extract<63:56>(v3074)
  t338 = extract<55:48>(v3074)
  t339 = extract<47:40>(v3074)
  t340 = extract<39:32>(v3074)
  t341 = extract<31:24>(v3074)
  t342 = extract<23:16>(v3074)
  t343 = extract<15:8>(v3074)
  t344 = extract<31:0>(v2818)
  t345 = (v3780 & 0x7ffffff)
  t346 = (v3863 & 0x7ffffff)
  t347 = extract<31:0>(v3919)
  t348 = (extract<31:0>(v3919) & 0x7ffffff)
  t349 = (v3935 & 0x7ffffff)
  t350 = (v3938 - v4001)
  t351 = extract<31:0>(v4108)
  t352 = extract<31:0>(v4079)
  t353 = (v4220 + v4141)
  t354 = extract<63:56>(v4262)
  t355 = extract<55:48>(v4262)
  t356 = extract<47:40>(v4262)
  t357 = extract<39:32>(v4262)
  t358 = extract<31:24>(v4262)
  t359 = extract<23:16>(v4262)
  t360 = extract<15:8>(v4262)
  t361 = extract<63:56>(v4470)
  t362 = extract<55:48>(v4470)
  t363 = extract<47:40>(v4470)
  t364 = extract<39:32>(v4470)
  t365 = extract<31:24>(v4470)
  t366 = extract<23:16>(v4470)
  t367 = extract<15:8>(v4470)
  t368 = extract<63:56>(v4495)
  t369 = extract<55:48>(v4495)
  t370 = extract<47:40>(v4495)
  t371 = extract<39:32>(v4495)
  t372 = extract<31:24>(v4495)
  t373 = extract<23:16>(v4495)
  t374 = extract<15:8>(v4495)
  t375 = (v4488 - v4470)
  t376 = (extract<31:0>(v4495) + zext<?>(v4662))
  t377 = extract<63:56>(v4717)
  t378 = extract<55:48>(v4717)
  t379 = extract<47:40>(v4717)
  t380 = extract<39:32>(v4717)
  t381 = extract<31:24>(v4717)
  t382 = extract<23:16>(v4717)
  t383 = extract<15:8>(v4717)
  t384 = extract<63:56>(v4815)
  t385 = extract<55:48>(v4815)
  t386 = extract<47:40>(v4815)
  t387 = extract<39:32>(v4815)
  t388 = extract<31:24>(v4815)
  t389 = extract<23:16>(v4815)
  t390 = extract<15:8>(v4815)
  t391 = extract<63:56>(v4875)
  t392 = extract<55:48>(v4875)
  t393 = extract<47:40>(v4875)
  t394 = extract<39:32>(v4875)
  t395 = extract<31:24>(v4875)
  t396 = extract<23:16>(v4875)
  t397 = extract<15:8>(v4875)
  t398 = (v5146 - v5153)
  t399 = (extract<31:0>(v5172) & extract<31:0>(v5093))
  t400 = extract<63:56>(v5217)
  t401 = extract<55:48>(v5217)
  t402 = extract<47:40>(v5217)
  t403 = extract<39:32>(v5217)
  t404 = extract<31:24>(v5216)
  t405 = extract<23:16>(v5216)
  t406 = extract<15:8>(v5216)
  t407 = extract<63:56>(v5384)
  t408 = extract<55:48>(v5384)
  t409 = extract<47:40>(v5384)
  t410 = extract<39:32>(v5384)
  t411 = extract<31:24>(v5384)
  t412 = extract<23:16>(v5384)
  t413 = extract<15:8>(v5384)
  t414 = (extract<31:0>(v5971) & 0x1)
  t415 = extract<63:56>(v6014)
  t416 = extract<55:48>(v6014)
  t417 = extract<47:40>(v6014)
  t418 = extract<39:32>(v6014)
  t419 = extract<31:24>(v6013)
  t420 = extract<23:16>(v6013)
  t421 = extract<15:8>(v6013)
  t422 = extract<63:56>(v5930)
  t423 = extract<55:48>(v5930)
  t424 = extract<47:40>(v5930)
  t425 = extract<39:32>(v5930)
  t426 = extract<31:24>(v5930)
  t427 = extract<23:16>(v5930)
  t428 = extract<15:8>(v5930)
  t429 = extract<63:56>(v5953)
  t430 = extract<55:48>(v5953)
  t431 = extract<47:40>(v5953)
  t432 = extract<39:32>(v5953)
  t433 = extract<31:24>(v5953)
  t434 = extract<23:16>(v5953)
  t435 = extract<15:8>(v5953)
  t436 = extract<63:56>(v6400)
  t437 = extract<55:48>(v6400)
  t438 = extract<47:40>(v6400)
  t439 = extract<39:32>(v6400)
  t440 = extract<31:24>(v6400)
  t441 = extract<23:16>(v6400)
  t442 = extract<15:8>(v6400)
  t443 = extract<63:56>(v6604)
  t444 = extract<55:48>(v6604)
  t445 = extract<47:40>(v6604)
  t446 = extract<39:32>(v6604)
  t447 = extract<31:24>(v6604)
  t448 = extract<23:16>(v6604)
  t449 = extract<15:8>(v6604)
  t450 = extract<63:56>(v6643)
  t451 = extract<55:48>(v6643)
  t452 = extract<47:40>(v6643)
  t453 = extract<39:32>(v6643)
  t454 = extract<31:24>(v6643)
  t455 = extract<23:16>(v6643)
  t456 = extract<15:8>(v6643)
  t457 = extract<63:56>(v6674)
  t458 = extract<55:48>(v6674)
  t459 = extract<47:40>(v6674)
  t460 = extract<39:32>(v6674)
  t461 = extract<31:24>(v6674)
  t462 = extract<23:16>(v6674)
  t463 = extract<15:8>(v6674)
  t464 = extract<63:56>(v6789)
  t465 = extract<55:48>(v6789)
  t466 = extract<47:40>(v6789)
  t467 = extract<39:32>(v6789)
  t468 = extract<31:24>(v6789)
  t469 = extract<23:16>(v6789)
  t470 = extract<15:8>(v6789)
  t471 = extract<63:56>(v6840)
  t472 = extract<55:48>(v6840)
  t473 = extract<47:40>(v6840)
  t474 = extract<39:32>(v6840)
  t475 = extract<31:24>(v6840)
  t476 = extract<23:16>(v6840)
  t477 = extract<15:8>(v6840)
  t478 = extract<63:56>(v6915)
  t479 = extract<55:48>(v6915)
  t480 = extract<47:40>(v6915)
  t481 = extract<39:32>(v6915)
  t482 = extract<31:24>(v6915)
  t483 = extract<23:16>(v6915)
  t484 = extract<15:8>(v6915)
  t485 = extract<63:56>(v6971)
  t486 = extract<55:48>(v6971)
  t487 = extract<47:40>(v6971)
  t488 = extract<39:32>(v6971)
  t489 = extract<31:24>(v6971)
  t490 = extract<23:16>(v6971)
  t491 = extract<15:8>(v6971)
  t492 = extract<63:56>(v7169)
  t493 = extract<55:48>(v7169)
  t494 = extract<47:40>(v7169)
  t495 = extract<39:32>(v7169)
  t496 = extract<31:24>(v7169)
  t497 = extract<23:16>(v7169)
  t498 = extract<15:8>(v7169)
  t499 = extract<63:56>(v7159)
  t500 = extract<55:48>(v7159)
  t501 = extract<47:40>(v7159)
  t502 = extract<39:32>(v7159)
  t503 = extract<31:24>(v7159)
  t504 = extract<23:16>(v7159)
  t505 = extract<15:8>(v7159)
  t506 = extract<63:56>(v7209)
  t507 = extract<55:48>(v7209)
  t508 = extract<47:40>(v7209)
  t509 = extract<39:32>(v7209)
  t510 = extract<31:24>(v7209)
  t511 = extract<23:16>(v7209)
  t512 = extract<15:8>(v7209)
  t513 = extract<63:56>(v7301)
  t514 = extract<55:48>(v7301)
  t515 = extract<47:40>(v7301)
  t516 = extract<39:32>(v7301)
  t517 = extract<31:24>(v7301)
  t518 = extract<23:16>(v7301)
  t519 = extract<15:8>(v7301)
  t520 = extract<63:56>(v7330)
  t521 = extract<55:48>(v7330)
  t522 = extract<47:40>(v7330)
  t523 = extract<39:32>(v7330)
  t524 = extract<31:24>(v7330)
  t525 = extract<23:16>(v7330)
  t526 = extract<15:8>(v7330)
  t527 = extract<63:56>(v7426)
  t528 = extract<55:48>(v7426)
  t529 = extract<47:40>(v7426)
  t530 = extract<39:32>(v7426)
  t531 = extract<31:24>(v7426)
  t532 = extract<23:16>(v7426)
  t533 = extract<15:8>(v7426)
  t534 = extract<63:56>(v7471)
  t535 = extract<55:48>(v7471)
  t536 = extract<47:40>(v7471)
  t537 = extract<39:32>(v7471)
  t538 = extract<31:24>(v7471)
  t539 = extract<23:16>(v7471)
  t540 = extract<15:8>(v7471)
  t541 = extract<7:0>(v7616)
  t542 = (0x2 * extract<7:0>(v7616))
  t543 = (0x3 * extract<7:0>(v7616))
  t544 = (0x4 * extract<7:0>(v7616))
  t545 = (0x5 * extract<7:0>(v7616))
  t546 = (0x6 * extract<7:0>(v7616))
  t547 = (0x7 * extract<7:0>(v7616))
  t548 = (0x8 * extract<7:0>(v7616))
  t549 = (0x9 * extract<7:0>(v7616))
  t550 = (0xa * extract<7:0>(v7616))
  t551 = (0xb * extract<7:0>(v7616))
  t552 = (0xc * extract<7:0>(v7616))
  t553 = (0xd * extract<7:0>(v7616))
  t554 = (0xe * extract<7:0>(v7616))
  t555 = (0xf * extract<7:0>(v7616))
  t556 = (0x10 * extract<7:0>(v7616))
  t557 = (0x11 * extract<7:0>(v7616))
  t558 = (0x12 * extract<7:0>(v7616))
  t559 = (0x13 * extract<7:0>(v7616))
  t560 = (0x14 * extract<7:0>(v7616))
  t561 = (0x15 * extract<7:0>(v7616))
  t562 = (0x16 * extract<7:0>(v7616))
  t563 = (0x17 * extract<7:0>(v7616))
  t564 = (0x18 * extract<7:0>(v7616))
  t565 = (0x19 * extract<7:0>(v7616))
  t566 = (0x1a * extract<7:0>(v7616))
  t567 = (0x1b * extract<7:0>(v7616))
  t568 = (0x1c * extract<7:0>(v7616))
  t569 = (0x1d * extract<7:0>(v7616))
  t570 = (0x1e * extract<7:0>(v7616))
  t571 = (0x1f * extract<7:0>(v7616))
  t572 = (0x20 * extract<7:0>(v7616))
  t573 = (0x21 * extract<7:0>(v7616))
  t574 = (0x22 * extract<7:0>(v7616))
  t575 = (0x23 * extract<7:0>(v7616))
  t576 = (0x24 * extract<7:0>(v7616))
  t577 = (0x25 * extract<7:0>(v7616))
  t578 = (0x26 * extract<7:0>(v7616))
  t579 = (0x27 * extract<7:0>(v7616))
  t580 = (0x28 * extract<7:0>(v7616))
  t581 = (0x29 * extract<7:0>(v7616))
  t582 = (0x2a * extract<7:0>(v7616))
  t583 = (0x2b * extract<7:0>(v7616))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dd724: mov rax, qword ptr [r12]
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

    // 0x14273f13e: imul rdi, r10
    rdi = v2968;

    // 0x14273f142: add rsi, rdi
    rsi = t9;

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

    // 0x14273f26e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3171;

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

    // 0x14273f357: imul rdx, rbx
    rdx = v3619;

    // 0x14273f37b: imul rdi, qword ptr [rbp - 0x10]
    rdi = v3649;

    // 0x14273f387: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3048;

    // 0x14273f38b: mov rax, rdx
    rax = v3712;

    // 0x14273f38e: shr rax, 0x28
    rax = t10;

    // 0x14273f392: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3022;

    // 0x14273f39a: mov r8, rcx
    r8 = v3723;

    // 0x14273f3a5: add r8, rax
    r8 = v3725;

    // 0x14273f3c3: mov r11d, r15d
    r11 = t11;

    // 0x14273f3c6: and r11d, r9d
    r11 = t12;

    // 0x14273f3d3: mov rax, rdx
    rax = v3712;

    // 0x14273f3d6: and rax, rsi
    rax = t13;

    // 0x14273f3df: mov r10, r8
    r10 = v3742;

    // 0x14273f3ea: add r8, rax
    r8 = v3809;

    // 0x14273f3f8: lea r14d, [r8 + r15]
    r14 = t14;

    // 0x14273f3fc: mov ecx, r14d
    rcx = t14;

    // 0x14273f3ff: sub r14d, eax
    r14 = t14;

    // 0x14273f402: mov rax, r15
    rax = v2818;

    // 0x14273f405: shr rax, 0x1a
    rax = t15;

    // 0x14273f409: mov rdx, r8
    rdx = v3830;

    // 0x14273f412: and ecx, r9d
    rcx = t16;

    // 0x14273f415: and r14d, r9d
    r14 = t17;

    // 0x14273f418: mov rdi, r15
    rdi = v2818;

    // 0x14273f41b: shr rdi, 0x1b
    rdi = t18;

    // 0x14273f41f: mov r13, r8
    r13 = v3830;

    // 0x14273f426: lea eax, [rdi + r13]
    rax = t19;

    // 0x14273f42a: and edi, r9d
    rdi = t20;

    // 0x14273f448: add eax, r12d
    rax = t19;

    // 0x14273f44b: mov esi, eax
    rsi = t19;

    // 0x14273f44d: and esi, r9d
    rsi = t21;

    // 0x14273f450: sub eax, edx
    rax = t19;

    // 0x14273f452: sub eax, r11d
    rax = t19;

    // 0x14273f455: mov ebx, eax
    rbx = t19;

    // 0x14273f457: and ebx, r9d
    rbx = t22;

    // 0x14273f45a: shl rax, 0x1b
    rax = t23;

    // 0x14273f45e: or rax, r14
    rax = t24;

    // 0x14273f465: mov rcx, r8
    rcx = v3830;

    // 0x14273f472: shr r15, 0x36
    r15 = t25;

    // 0x14273f47f: seta r10b
    r10 = t26;

    // 0x14273f496: or edi, r10d
    rdi = t27;

    // 0x14273f4bc: add r15d, ecx
    r15 = t28;

    // 0x14273f4bf: add r15d, edi
    r15 = t29;

    // 0x14273f4c2: sub r15d, esi
    r15 = t29;

    // 0x14273f4cf: and rcx, rax
    rcx = t30;

    // 0x14273f4d2: shl r15, 0x36
    r15 = t31;

    // 0x14273f4d6: or rcx, r15
    rcx = t32;

    // 0x14273f4d9: mov r13, rcx
    r13 = v4262;

    // 0x14273f4e5: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2976;

    // 0x14273f4e9: mov rdx, rsi
    rdx = v4284;

    // 0x14273f4ec: and rdx, rcx
    rdx = t33;

    // 0x14273f4ef: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3022;

    // 0x14273f4f3: mov r8, rdi
    r8 = v4295;

    // 0x14273f4f9: mov rax, rsi
    rax = v4284;

    // 0x14273f4fc: mov r12, rsi
    r12 = v4284;

    // 0x14273f4ff: shr rax, 0x1f
    rax = t34;

    // 0x14273f503: and rax, rcx
    rax = t35;

    // 0x14273f50d: shr r12, 0x3e
    r12 = t36;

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
    r8 = t37;

    // 0x14273f577: imul r8, qword ptr [rbp - 8]
    r8 = v4460;

    // 0x14273f57c: mov r13, r15
    r13 = v4417;

    // 0x14273f589: and r13, rax
    r13 = t38;

    // 0x14273f590: and rcx, rax
    rcx = t39;

    // 0x14273f593: shr r15, 0x28
    r15 = t40;

    // 0x14273f59b: mov r13, r11
    r13 = v4410;

    // 0x14273f5aa: mov rax, qword ptr [rbp - 0x18]
    rax = v3022;

    // 0x14273f5e0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3061;

    // 0x14273f5e4: shr rdx, 0x27
    rdx = t41;

    // 0x14273f5f2: adc r13d, dword ptr [rbp - 0x20]
    r13 = t42;

    // 0x14273f5f6: add r13d, eax
    r13 = t42;

    // 0x14273f603: and r10, rax
    r10 = t43;

    // 0x14273f609: sbb r13d, r11d
    r13 = t42;

    // 0x14273f60c: shl r13, 0x28
    r13 = t44;

    // 0x14273f610: or r13, r10
    r13 = t45;

    // 0x14273f617: add rsi, r13
    rsi = t46;

    // 0x14273f61a: sub rsi, r8
    rsi = t47;

    // 0x14273f61d: add r8, qword ptr [rbp - 0x38]
    r8 = t48;

    // 0x14273f62b: add rax, r8
    rax = t49;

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

    // 0x14273f65a: imul rsi, qword ptr [rbp - 0x10]
    rsi = v4743;

    // 0x14273f65f: add r8, rsi
    r8 = t50;

    // 0x14273f671: mov r10, rdi
    r10 = v4845;

    // 0x14273f682: imul rax, qword ptr [rbp - 0xa8]
    rax = t51;

    // 0x14273f694: mov rdx, rax
    rdx = v4867;

    // 0x14273f697: mov r9, rax
    r9 = v4867;

    // 0x14273f69a: xor rdx, rsi
    rdx = t52;

    // 0x14273f69d: imul rdx, rsi
    rdx = t53;

    // 0x14273f6a1: mov rcx, rdx
    rcx = v4884;

    // 0x14273f6a4: shr rcx, 0x3c
    rcx = t54;

    // 0x14273f6a8: mov rax, rdx
    rax = v4884;

    // 0x14273f6ab: shr rax, 0x20
    rax = t55;

    // 0x14273f6af: shr rax, cl
    rax = t56;

    // 0x14273f6b2: xor rax, rdx
    rax = t57;

    // 0x14273f6bf: mov r8, r9
    r8 = v4875;

    // 0x14273f6c2: xor r8, rdi
    r8 = t58;

    // 0x14273f6c5: imul r8, rdi
    r8 = t59;

    // 0x14273f6c9: mov rcx, r8
    rcx = v4931;

    // 0x14273f6cc: shr rcx, 0x3c
    rcx = t60;

    // 0x14273f6d0: mov rdx, r8
    rdx = v4931;

    // 0x14273f6d3: shr rdx, 0x20
    rdx = t61;

    // 0x14273f6d7: shr rdx, cl
    rdx = t62;

    // 0x14273f6da: imul rax, rsi
    rax = t63;

    // 0x14273f6de: xor rdx, r8
    rdx = t64;

    // 0x14273f6e1: imul rdx, rdi
    rdx = t65;

    // 0x14273f6e5: xor rax, rdx
    rax = t66;

    // 0x14273f6f2: mov rdi, r9
    rdi = v4875;

    // 0x14273f6f9: xor rdi, rsi
    rdi = t67;

    // 0x14273f6fc: imul rdi, rsi
    rdi = t68;

    // 0x14273f700: mov rcx, rdi
    rcx = v5004;

    // 0x14273f703: shr rcx, 0x3c
    rcx = t69;

    // 0x14273f707: mov r8, rdi
    r8 = v5004;

    // 0x14273f70a: shr r8, 0x20
    r8 = t70;

    // 0x14273f70e: shr r8, cl
    r8 = t71;

    // 0x14273f71b: xor rcx, rax
    rcx = t72;

    // 0x14273f71e: xor r8, rdi
    r8 = t73;

    // 0x14273f721: imul r8, rsi
    r8 = t74;

    // 0x14273f725: xor r8, rdx
    r8 = t75;

    // 0x14273f732: xor rdi, r8
    rdi = t76;

    // 0x14273f744: or rdi, rcx
    rdi = t77;

    // 0x14273f747: sete sil
    rsi = t78;

    // 0x14273f755: mov r8, r9
    r8 = v4875;

    // 0x14273f758: xor r8, rdi
    r8 = t79;

    // 0x14273f75b: imul r8, rdi
    r8 = t80;

    // 0x14273f75f: mov rcx, r8
    rcx = v5106;

    // 0x14273f762: shr rcx, 0x3c
    rcx = t81;

    // 0x14273f766: mov r9, r8
    r9 = v5106;

    // 0x14273f769: shr r9, 0x20
    r9 = t82;

    // 0x14273f76d: shr r9, cl
    r9 = t83;

    // 0x14273f770: xor r9, r8
    r9 = t84;

    // 0x14273f773: imul r9, rdi
    r9 = t85;

    // 0x14273f777: xor r9, rdx
    r9 = t86;

    // 0x14273f789: sete dl
    rdx = t87;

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
    r10 = t88;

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
    rsi = t89;

    // 0x14273f852: imul rax, rsi
    rax = t90;

    // 0x14273f856: mov rbx, qword ptr [rbp - 8]
    rbx = v2848;

    // 0x14273f85d: mov r13, qword ptr [rbp - 0x60]
    r13 = v2820;

    // 0x14273f86e: sub rsi, rax
    rsi = t91;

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
    rsi = t92;

    // 0x14273f910: sub r9, rsi
    r9 = t93;

    // 0x14273f91d: add rax, r9
    rax = t94;

    // 0x14273f924: add rax, rsi
    rax = v5614;

    // 0x14273f927: mov rbx, rax
    rbx = v5644;

    // 0x14273f934: mov rax, qword ptr [rbp - 0x48]
    rax = v2976;

    // 0x14273f938: mov rdi, rax
    rdi = v5656;

    // 0x14273f93b: xor rdi, rdx
    rdi = t95;

    // 0x14273f93e: imul rdi, rdx
    rdi = t96;

    // 0x14273f942: mov rcx, rdi
    rcx = v5667;

    // 0x14273f945: shr rcx, 0x3c
    rcx = t97;

    // 0x14273f949: mov rsi, rdi
    rsi = v5667;

    // 0x14273f94c: shr rsi, 0x20
    rsi = t98;

    // 0x14273f950: shr rsi, cl
    rsi = t99;

    // 0x14273f95d: mov r9, rax
    r9 = v5656;

    // 0x14273f960: mov r10, rax
    r10 = v5656;

    // 0x14273f963: xor r9, r8
    r9 = t100;

    // 0x14273f966: imul r9, r8
    r9 = t101;

    // 0x14273f96a: mov rcx, r9
    rcx = v5709;

    // 0x14273f96d: shr rcx, 0x3c
    rcx = t102;

    // 0x14273f971: mov rax, r9
    rax = v5709;

    // 0x14273f974: shr rax, 0x20
    rax = t103;

    // 0x14273f978: shr rax, cl
    rax = t104;

    // 0x14273f97b: xor rsi, rdi
    rsi = t105;

    // 0x14273f97e: imul rsi, rdx
    rsi = t106;

    // 0x14273f982: xor rax, r9
    rax = t107;

    // 0x14273f985: imul rax, r8
    rax = t108;

    // 0x14273f989: xor rsi, rax
    rsi = t109;

    // 0x14273f996: xor rdx, rsi
    rdx = t110;

    // 0x14273f9a3: mov rdi, r10
    rdi = v5700;

    // 0x14273f9a6: xor rdi, rsi
    rdi = t111;

    // 0x14273f9a9: imul rdi, rsi
    rdi = t112;

    // 0x14273f9ad: mov rcx, rdi
    rcx = v5787;

    // 0x14273f9b0: shr rcx, 0x3c
    rcx = t113;

    // 0x14273f9b4: mov r8, rdi
    r8 = v5787;

    // 0x14273f9b7: shr r8, 0x20
    r8 = t114;

    // 0x14273f9bb: shr r8, cl
    r8 = t115;

    // 0x14273f9be: xor r8, rdi
    r8 = t116;

    // 0x14273f9c1: imul r8, rsi
    r8 = t117;

    // 0x14273f9c5: xor r8, rax
    r8 = t118;

    // 0x14273f9d2: xor rsi, r8
    rsi = t119;

    // 0x14273f9df: mov r8, r10
    r8 = v5700;

    // 0x14273f9e2: xor r8, rdi
    r8 = t120;

    // 0x14273f9e5: imul r8, rdi
    r8 = t121;

    // 0x14273f9e9: mov rcx, r8
    rcx = v5854;

    // 0x14273f9ec: shr rcx, 0x3c
    rcx = t122;

    // 0x14273f9f0: mov r9, r8
    r9 = v5854;

    // 0x14273f9f3: shr r9, 0x20
    r9 = t123;

    // 0x14273f9f7: shr r9, cl
    r9 = t124;

    // 0x14273f9fa: or rsi, rdx
    rsi = t125;

    // 0x14273f9fd: xor r9, r8
    r9 = t126;

    // 0x14273fa00: imul r9, rdi
    r9 = t127;

    // 0x14273fa04: xor r9, rax
    r9 = t128;

    // 0x14273fa11: xor rcx, r9
    rcx = t129;

    // 0x14273fa14: mov r8, qword ptr [rbp - 0x70]
    r8 = v3562;

    // 0x14273fa28: mov r11, rbx
    r11 = v5652;

    // 0x14273fa2b: sub r9, rbx
    r9 = t130;

    // 0x14273fa38: imul r9, rdx
    r9 = v5932;

    // 0x14273fa3e: or rcx, rsi
    rcx = t131;

    // 0x14273fa41: sete dil
    rdi = t132;

    // 0x14273fa4f: mov rsi, r10
    rsi = v5700;

    // 0x14273fa52: xor rsi, rdx
    rsi = t133;

    // 0x14273fa55: imul rsi, rdx
    rsi = t134;

    // 0x14273fa59: mov rcx, rsi
    rcx = v5984;

    // 0x14273fa5c: shr rcx, 0x3c
    rcx = t135;

    // 0x14273fa60: mov rbx, rsi
    rbx = v5984;

    // 0x14273fa63: shr rbx, 0x20
    rbx = t136;

    // 0x14273fa67: shr rbx, cl
    rbx = t137;

    // 0x14273fa6a: and edi, r8d
    rdi = t138;

    // 0x14273fa74: xor rbx, rsi
    rbx = t139;

    // 0x14273fa77: imul rbx, rdx
    rbx = t140;

    // 0x14273fa7b: xor rbx, rax
    rbx = t141;

    // 0x14273fa7e: mov rax, rbx
    rax = v6043;

    // 0x14273fa81: sub rax, r11
    rax = t142;

    // 0x14273fa84: mov r15, r11
    r15 = v5930;

    // 0x14273fa8e: sub rax, r9
    rax = t143;

    // 0x14273fa91: mov r10, r9
    r10 = v5953;

    // 0x14273faa5: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3549;

    // 0x14273faac: mov r9, rsi
    r9 = v6096;

    // 0x14273faaf: xor r9, r8
    r9 = v6094;

    // 0x14273fab6: mov rcx, r9
    rcx = v6107;

    // 0x14273fabd: mov rdx, r9
    rdx = v6107;

    // 0x14273fad1: add r11, rax
    r11 = t144;

    // 0x14273fae5: mov r9, rsi
    r9 = v6096;

    // 0x14273fae8: mov rax, rsi
    rax = v6096;

    // 0x14273faeb: xor r9, r8
    r9 = v6157;

    // 0x14273faf2: mov rcx, r9
    rcx = v6170;

    // 0x14273faf9: mov rsi, r9
    rsi = v6170;

    // 0x14273fb00: shr rsi, cl
    rsi = v6185;

    // 0x14273fb24: mov r9, rax
    r9 = v6161;

    // 0x14273fb27: mov r14, rax
    r14 = v6161;

    // 0x14273fb2a: xor r9, rdx
    r9 = v6226;

    // 0x14273fb31: mov rcx, r9
    rcx = v6239;

    // 0x14273fb38: mov r12, r9
    r12 = v6239;

    // 0x14273fb59: imul r11, rdi
    r11 = t145;

    // 0x14273fb5d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2916;

    // 0x14273fb6c: lea rdx, [r10 + r11]
    rdx = t146;

    // 0x14273fb70: add rdx, r15
    rdx = t147;

    // 0x14273fb7d: sub r13, rdx
    r13 = t148;

    // 0x14273fb80: imul r13, rax
    r13 = v6333;

    // 0x14273fb95: mov rax, r14
    rax = v6230;

    // 0x14273fb98: mov r10, r14
    r10 = v6230;

    // 0x14273fb9b: xor rax, r9
    rax = v6354;

    // 0x14273fba2: mov rcx, rax
    rcx = v6367;

    // 0x14273fba9: mov r12, rax
    r12 = v6367;

    // 0x14273fbbd: mov r15, qword ptr [rbp - 0x80]
    r15 = v3693;

    // 0x14273fbc1: mov r14, qword ptr [rbp - 0x58]
    r14 = v4815;

    // 0x14273fbf1: mov rdi, rcx
    rdi = v6454;

    // 0x14273fc02: xor r10, rax
    r10 = v6474;

    // 0x14273fc09: mov rcx, r10
    rcx = v6483;

    // 0x14273fc10: mov r8, r10
    r8 = v6483;

    // 0x14273fc24: mov rax, r8
    rax = v6523;

    // 0x14273fc27: sub rax, qword ptr [rbp - 0xb8]
    rax = t149;

    // 0x14273fc2e: sub rax, qword ptr [rbp - 0xc0]
    rax = t150;

    // 0x14273fc35: sub rax, r11
    rax = t151;

    // 0x14273fc38: sub rax, r13
    rax = t152;

    // 0x14273fc45: add rcx, rax
    rcx = t153;

    // 0x14273fc48: add rdx, qword ptr [rbp - 0xb0]
    rdx = t154;

    // 0x14273fc4f: add rdx, r13
    rdx = t155;

    // 0x14273fc5c: add rax, rdx
    rax = t156;

    // 0x14273fc63: add rax, rcx
    rax = v6592;

    // 0x14273fc6a: mov r12, qword ptr [rbp - 0x88]
    r12 = v2805;

    // 0x14273fc71: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3048;

    // 0x14273fc75: sub r12, rcx
    r12 = t157;

    // 0x14273fc78: mov r9, qword ptr [rbp - 0xd8]
    r9 = v5384;

    // 0x14273fc7f: mov rax, r9
    rax = v6635;

    // 0x14273fc82: imul rax, r12
    rax = t158;

    // 0x14273fc86: add rcx, rax
    rcx = t159;

    // 0x14273fc8d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3061;

    // 0x14273fc91: sub rdx, rcx
    rdx = t160;

    // 0x14273fc94: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5429;

    // 0x14273fc9b: imul rdx, rsi
    rdx = v6664;

    // 0x14273fca3: add rax, rdx
    rax = t161;

    // 0x14273fca6: sub r12, rax
    r12 = t162;

    // 0x14273fcb3: mov rax, qword ptr [rbp - 0x20]
    rax = v4845;

    // 0x14273fcba: mov r15, qword ptr [rbp - 0xd0]
    r15 = v5940;

    // 0x14273fcc5: add r13, rax
    r13 = v6707;

    // 0x14273fcd2: add rdx, rbx
    rdx = t163;

    // 0x14273fce6: imul r11, r9
    r11 = t164;

    // 0x14273fcf4: imul r9, rax
    r9 = t165;

    // 0x14273fcf8: mov rax, qword ptr [rbp - 0x40]
    rax = v2997;

    // 0x14273fcfc: add r9, rax
    r9 = t166;

    // 0x14273fd02: add rdx, rax
    rdx = t167;

    // 0x14273fd05: mov r14, qword ptr [rbp - 0xc8]
    r14 = v6014;

    // 0x14273fd0c: imul rdx, r14
    rdx = t168;

    // 0x14273fd17: sub r8, rdx
    r8 = t169;

    // 0x14273fd24: add r10, r8
    r10 = t170;

    // 0x14273fd31: add rdx, r11
    rdx = t171;

    // 0x14273fd34: imul rdx, rsi
    rdx = v6832;

    // 0x14273fd3f: sub r11, rdx
    r11 = t172;

    // 0x14273fd4c: add rcx, r11
    rcx = t173;

    // 0x14273fd4f: mov rbx, qword ptr [rbp - 8]
    rbx = v5536;

    // 0x14273fd5b: or rbx, r14
    rbx = v6787;

    // 0x14273fd68: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3022;

    // 0x14273fd70: mov rax, qword ptr [rbp - 0x28]
    rax = v4262;

    // 0x14273fd74: add rax, rdx
    rax = v6905;

    // 0x14273fd77: imul rax, rsi
    rax = v6907;

    // 0x14273fd7f: or rsi, r15
    rsi = v6672;

    // 0x14273fd82: or rsi, rbx
    rsi = t174;

    // 0x14273fd85: or rbx, r15
    rbx = t175;

    // 0x14273fd88: mov r8, r11
    r8 = v6855;

    // 0x14273fd8b: sub r8, rcx
    r8 = v6951;

    // 0x14273fd98: add rcx, r8
    rcx = t176;

    // 0x14273fd9b: imul rcx, r15
    rcx = v6963;

    // 0x14273fda3: sub r8, rcx
    r8 = t177;

    // 0x14273fdb0: add r15, r8
    r15 = t178;

    // 0x14273fdb3: imul r15, r14
    r15 = t179;

    // 0x14273fdb7: sub r8, r15
    r8 = t180;

    // 0x14273fdc4: add r14, r8
    r14 = t181;

    // 0x14273fdc7: mov rax, qword ptr [rbp - 0x70]
    rax = v6308;

    // 0x14273fdcb: imul r14, rax
    r14 = v7018;

    // 0x14273fdcf: sub r8, r14
    r8 = t182;

    // 0x14273fddc: add rcx, r8
    rcx = t183;

    // 0x14273fddf: mov r8, rsi
    r8 = v6937;

    // 0x14273fde2: or r8, rax
    r8 = t184;

    // 0x14273fde5: mov r11, qword ptr [rbp - 0x80]
    r11 = v6454;

    // 0x14273fde9: or r8, r11
    r8 = v7052;

    // 0x14273fdfc: or r11, rax
    r11 = v7026;

    // 0x14273fdff: mov rax, qword ptr [rbp - 0x90]
    rax = v3089;

    // 0x14273fe06: mov r10, qword ptr [rbp - 0x50]
    r10 = v6643;

    // 0x14273fe0a: sub rax, r10
    rax = t185;

    // 0x14273fe0d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6674;

    // 0x14273fe11: sub rax, rcx
    rax = t186;

    // 0x14273fe14: add rcx, r10
    rcx = t187;

    // 0x14273fe17: imul r12, rbx
    r12 = t188;

    // 0x14273fe1b: sub rax, r12
    rax = t189;

    // 0x14273fe1e: add rcx, r12
    rcx = t190;

    // 0x14273fe21: imul rax, r11
    rax = v7139;

    // 0x14273fe25: add rcx, rax
    rcx = t191;

    // 0x14273fe28: mov r10, qword ptr [rbp - 0xe8]
    r10 = v2673;

    // 0x14273fe2f: mov rax, qword ptr [rbp - 0x10]
    rax = v6604;

    // 0x14273fe44: imul rax, r8
    rax = t192;

    // 0x14273fe52: add r12, rax
    r12 = t193;

    // 0x14273fe55: imul r12, qword ptr [rbp - 0x48]
    r12 = t194;

    // 0x14273fe6b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3022;

    // 0x14273fe7a: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6915;

    // 0x14273fe7e: sub rdi, rcx
    rdi = t195;

    // 0x14273fe81: imul rdi, rbx
    rdi = t196;

    // 0x14273fe85: add rdx, qword ptr [rbp - 0x78]
    rdx = v4717;

    // 0x14273fe89: add rax, rcx
    rax = v7243;

    // 0x14273fe8c: sub rdx, rcx
    rdx = t197;

    // 0x14273fe8f: add rax, rdi
    rax = t198;

    // 0x14273fe92: sub rdx, rdi
    rdx = t199;

    // 0x14273fe95: imul rdx, r11
    rdx = v7289;

    // 0x14273fe99: add rdx, rax
    rdx = t200;

    // 0x14273fead: imul rax, qword ptr [rbp - 0xa8]
    rax = t201;

    // 0x14273feb5: imul rax, r8
    rax = t202;

    // 0x14273feb9: add rax, qword ptr [rbp - 0x38]
    rax = t203;

    // 0x14273fec4: or rsi, qword ptr [rbp - 0x68]
    rsi = t204;

    // 0x14273fec8: or rsi, qword ptr [rbp - 0xa0]
    rsi = t205;

    // 0x14273fecf: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3074;

    // 0x14273fed6: mov rax, rcx
    rax = v7363;

    // 0x14273fed9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3089;

    // 0x14273fee0: sub rax, rdx
    rax = v7365;

    // 0x14273fee3: imul rsi, rax
    rsi = t206;

    // 0x14273fee7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3549;

    // 0x14273feee: sub rdi, rdx
    rdi = v7381;

    // 0x14273fef1: and rcx, 0xffffffffffffff00
    rcx = t207;

    // 0x14273fef8: add rdi, rcx
    rdi = v7391;

    // 0x14273fefb: sub rdi, rsi
    rdi = t208;

    // 0x14273fefe: imul rdi, r11
    rdi = v7406;

    // 0x14273ff02: add rdi, rsi
    rdi = t209;

    // 0x14273ff05: add rdi, rdx
    rdi = v7418;

    // 0x14273ff16: add r13, qword ptr [rbp - 0x40]
    r13 = t210;

    // 0x14273ff24: add rax, r13
    rax = t211;

    // 0x14273ff27: add rax, qword ptr [rbp - 0x58]
    rax = v7463;

    // 0x14273ff32: add r9, qword ptr [rbp - 0x88]
    r9 = t212;

    // 0x14273ff39: add r9, qword ptr [rbp - 0x20]
    r9 = v7490;

    // 0x14273ff3d: add r9, qword ptr [rbp - 8]
    r9 = t213;

    // 0x14273ff41: add r9, r15
    r9 = t214;

    // 0x14273ff44: add r9, r14
    r9 = t215;

    // 0x14273ff47: add r9, qword ptr [rbp - 0x60]
    r9 = v7522;

    // 0x14273ff55: add rax, r9
    rax = t216;

    // 0x14273ff58: add rax, qword ptr [rbp - 0x10]
    rax = t217;

    // 0x14273ff5c: mov r12, r10
    r12 = v7167;

    // 0x14273ff66: pop rbp
    rbp = v2057;

    // 0x1403faf8c: mov rsp, r12
    rsp = v7556;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7159;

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
    rsi = v7209;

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
    rax = v7301;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7330;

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
    rdx = v7426;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403faf9c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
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

    // 0x140447da3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dd735: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dd746: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14273f05e: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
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
    *(uint8_t*)0x7fff001fedaf = t302;
    *(uint8_t*)0x7fff001fedae = t303;
    *(uint8_t*)0x7fff001fedad = t304;
    *(uint8_t*)0x7fff001fedac = t305;
    *(uint8_t*)0x7fff001fedab = t306;
    *(uint8_t*)0x7fff001fedaa = t307;
    *(uint8_t*)0x7fff001feda9 = t308;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x14273f0a6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xafa067f2bd1830b8;

    // 0x14273f0b0: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2848;

    // 0x14273f0ef: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x2a78a5e52ca990f6;

    // 0x14273f0f9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x14273f12b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t309;
    *(uint8_t*)0x7fff001fedee = t310;
    *(uint8_t*)0x7fff001feded = t311;
    *(uint8_t*)0x7fff001fedec = t312;
    *(uint8_t*)0x7fff001fedeb = t313;
    *(uint8_t*)0x7fff001fedea = t314;
    *(uint8_t*)0x7fff001fede9 = t315;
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
    *(uint8_t*)0x7fff001fed8f = t316;
    *(uint8_t*)0x7fff001fed8e = t317;
    *(uint8_t*)0x7fff001fed8d = t318;
    *(uint8_t*)0x7fff001fed8c = t319;
    *(uint8_t*)0x7fff001fed8b = t320;
    *(uint8_t*)0x7fff001fed8a = t321;
    *(uint8_t*)0x7fff001fed89 = t322;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x14273f168: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t323;
    *(uint8_t*)0x7fff001fede6 = t324;
    *(uint8_t*)0x7fff001fede5 = t325;
    *(uint8_t*)0x7fff001fede4 = t326;
    *(uint8_t*)0x7fff001fede3 = t327;
    *(uint8_t*)0x7fff001fede2 = t328;
    *(uint8_t*)0x7fff001fede1 = t329;
    *(uint64_t*)0x7fff001fede0 = v3048;

    // 0x14273f174: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t330;
    *(uint8_t*)0x7fff001fee06 = t331;
    *(uint8_t*)0x7fff001fee05 = t332;
    *(uint8_t*)0x7fff001fee04 = t333;
    *(uint8_t*)0x7fff001fee03 = t334;
    *(uint8_t*)0x7fff001fee02 = t335;
    *(uint8_t*)0x7fff001fee01 = t336;
    *(uint64_t*)0x7fff001fee00 = v3061;

    // 0x14273f180: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t337;
    *(uint8_t*)0x7fff001fed46 = t338;
    *(uint8_t*)0x7fff001fed45 = t339;
    *(uint8_t*)0x7fff001fed44 = t340;
    *(uint8_t*)0x7fff001fed43 = t341;
    *(uint8_t*)0x7fff001fed42 = t342;
    *(uint8_t*)0x7fff001fed41 = t343;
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
    *(bytes<0>*)<sym> = 0x8c055a35554b0aba;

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
    *(bytes<0>*)<sym> = t344;

    // 0x14273f3c6: and r11d, r9d
    *(bytes<0>*)<sym> = t345;

    // 0x14273f3f8: lea r14d, [r8 + r15]
    *(bytes<0>*)<sym> = t344;

    // 0x14273f412: and ecx, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x14273f415: and r14d, r9d
    *(bytes<0>*)<sym> = t346;

    // 0x14273f426: lea eax, [rdi + r13]
    *(bytes<0>*)<sym> = t347;

    // 0x14273f42a: and edi, r9d
    *(bytes<0>*)<sym> = t348;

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
    *(bytes<0>*)<sym> = t349;

    // 0x14273f457: and ebx, r9d
    *(bytes<0>*)<sym> = t349;

    // 0x14273f47d: cmp edi, esi
    *(bytes<0>*)<sym> = t350;

    // 0x14273f488: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f496: or edi, r10d
    *(bytes<0>*)<sym> = t351;

    // 0x14273f49c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f4a9: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f4bc: add r15d, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x14273f4bf: add r15d, edi
    *(bytes<0>*)<sym> = t353;

    // 0x14273f4dc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t354;
    *(uint8_t*)0x7fff001fee0e = t355;
    *(uint8_t*)0x7fff001fee0d = t356;
    *(uint8_t*)0x7fff001fee0c = t357;
    *(uint8_t*)0x7fff001fee0b = t358;
    *(uint8_t*)0x7fff001fee0a = t359;
    *(uint8_t*)0x7fff001fee09 = t360;
    *(uint64_t*)0x7fff001fee08 = v4262;

    // 0x14273f58c: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t361;
    *(uint8_t*)0x7fff001fedbe = t362;
    *(uint8_t*)0x7fff001fedbd = t363;
    *(uint8_t*)0x7fff001fedbc = t364;
    *(uint8_t*)0x7fff001fedbb = t365;
    *(uint8_t*)0x7fff001fedba = t366;
    *(uint8_t*)0x7fff001fedb9 = t367;
    *(uint64_t*)0x7fff001fedb8 = v4470;

    // 0x14273f597: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t368;
    *(uint8_t*)0x7fff001fee16 = t369;
    *(uint8_t*)0x7fff001fee15 = t370;
    *(uint8_t*)0x7fff001fee14 = t371;
    *(uint8_t*)0x7fff001fee13 = t372;
    *(uint8_t*)0x7fff001fee12 = t373;
    *(uint8_t*)0x7fff001fee11 = t374;
    *(uint64_t*)0x7fff001fee10 = v4495;

    // 0x14273f5b9: cmp r9, rbx
    *(bytes<0>*)<sym> = v4353;

    // 0x14273f5cc: cmp r11, rbx
    *(bytes<0>*)<sym> = v4410;

    // 0x14273f5ee: cmp rcx, qword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t375;

    // 0x14273f5f2: adc r13d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t376;

    // 0x14273f606: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273f613: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t377;
    *(uint8_t*)0x7fff001fedbe = t378;
    *(uint8_t*)0x7fff001fedbd = t379;
    *(uint8_t*)0x7fff001fedbc = t380;
    *(uint8_t*)0x7fff001fedbb = t381;
    *(uint8_t*)0x7fff001fedba = t382;
    *(uint8_t*)0x7fff001fedb9 = t383;
    *(uint64_t*)0x7fff001fedb8 = v4717;

    // 0x14273f662: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t384;
    *(uint8_t*)0x7fff001fedde = t385;
    *(uint8_t*)0x7fff001feddd = t386;
    *(uint8_t*)0x7fff001feddc = t387;
    *(uint8_t*)0x7fff001feddb = t388;
    *(uint8_t*)0x7fff001fedda = t389;
    *(uint8_t*)0x7fff001fedd9 = t390;
    *(uint64_t*)0x7fff001fedd8 = v4815;

    // 0x14273f674: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4845;

    // 0x14273f6f5: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t391;
    *(uint8_t*)0x7fff001fedfe = t392;
    *(uint8_t*)0x7fff001fedfd = t393;
    *(uint8_t*)0x7fff001fedfc = t394;
    *(uint8_t*)0x7fff001fedfb = t395;
    *(uint8_t*)0x7fff001fedfa = t396;
    *(uint8_t*)0x7fff001fedf9 = t397;
    *(uint64_t*)0x7fff001fedf8 = v4875;

    // 0x14273f786: cmp r9, rcx
    *(bytes<0>*)<sym> = t398;

    // 0x14273f7b8: and r10d, esi
    *(bytes<0>*)<sym> = t399;

    // 0x14273f7bb: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t400;
    *(uint8_t*)0x7fff001fedce = t401;
    *(uint8_t*)0x7fff001fedcd = t402;
    *(uint8_t*)0x7fff001fedcc = t403;
    *(uint8_t*)0x7fff001fedcb = t404;
    *(uint8_t*)0x7fff001fedca = t405;
    *(uint8_t*)0x7fff001fedc9 = t406;
    *(uint64_t*)0x7fff001fedc8 = v5217;

    // 0x14273f84b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t407;
    *(uint8_t*)0x7fff001fed5e = t408;
    *(uint8_t*)0x7fff001fed5d = t409;
    *(uint8_t*)0x7fff001fed5c = t410;
    *(uint8_t*)0x7fff001fed5b = t411;
    *(uint8_t*)0x7fff001fed5a = t412;
    *(uint8_t*)0x7fff001fed59 = t413;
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

    // 0x14273fa6a: and edi, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x14273fa6d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t415;
    *(uint8_t*)0x7fff001fed6e = t416;
    *(uint8_t*)0x7fff001fed6d = t417;
    *(uint8_t*)0x7fff001fed6c = t418;
    *(uint8_t*)0x7fff001fed6b = t419;
    *(uint8_t*)0x7fff001fed6a = t420;
    *(uint8_t*)0x7fff001fed69 = t421;
    *(uint64_t*)0x7fff001fed68 = v6014;

    // 0x14273fa87: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t422;
    *(uint8_t*)0x7fff001fed7e = t423;
    *(uint8_t*)0x7fff001fed7d = t424;
    *(uint8_t*)0x7fff001fed7c = t425;
    *(uint8_t*)0x7fff001fed7b = t426;
    *(uint8_t*)0x7fff001fed7a = t427;
    *(uint8_t*)0x7fff001fed79 = t428;
    *(uint64_t*)0x7fff001fed78 = v5930;

    // 0x14273fa94: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t429;
    *(uint8_t*)0x7fff001fed76 = t430;
    *(uint8_t*)0x7fff001fed75 = t431;
    *(uint8_t*)0x7fff001fed74 = t432;
    *(uint8_t*)0x7fff001fed73 = t433;
    *(uint8_t*)0x7fff001fed72 = t434;
    *(uint8_t*)0x7fff001fed71 = t435;
    *(uint64_t*)0x7fff001fed70 = v5953;

    // 0x14273fb68: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6308;

    // 0x14273fbc5: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001ff00f = t436;
    *(uint8_t*)0x7fff001ff00e = t437;
    *(uint8_t*)0x7fff001ff00d = t438;
    *(uint8_t*)0x7fff001ff00c = t439;
    *(uint8_t*)0x7fff001ff00b = t440;
    *(uint8_t*)0x7fff001ff00a = t441;
    *(uint8_t*)0x7fff001ff009 = t442;
    *(uint64_t*)0x7fff001ff008 = v6400;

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
    *(uint64_t*)0x7fff001fedb0 = v6454;

    // 0x14273fc66: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v6604;

    // 0x14273fc89: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v6643;

    // 0x14273fc9f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t457;
    *(uint8_t*)0x7fff001fee06 = t458;
    *(uint8_t*)0x7fff001fee05 = t459;
    *(uint8_t*)0x7fff001fee04 = t460;
    *(uint8_t*)0x7fff001fee03 = t461;
    *(uint8_t*)0x7fff001fee02 = t462;
    *(uint8_t*)0x7fff001fee01 = t463;
    *(uint64_t*)0x7fff001fee00 = v6674;

    // 0x14273fd10: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t464;
    *(uint8_t*)0x7fff001fedf6 = t465;
    *(uint8_t*)0x7fff001fedf5 = t466;
    *(uint8_t*)0x7fff001fedf4 = t467;
    *(uint8_t*)0x7fff001fedf3 = t468;
    *(uint8_t*)0x7fff001fedf2 = t469;
    *(uint8_t*)0x7fff001fedf1 = t470;
    *(uint64_t*)0x7fff001fedf0 = v6789;

    // 0x14273fd38: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t471;
    *(uint8_t*)0x7fff001fedae = t472;
    *(uint8_t*)0x7fff001fedad = t473;
    *(uint8_t*)0x7fff001fedac = t474;
    *(uint8_t*)0x7fff001fedab = t475;
    *(uint8_t*)0x7fff001fedaa = t476;
    *(uint8_t*)0x7fff001feda9 = t477;
    *(uint64_t*)0x7fff001feda8 = v6840;

    // 0x14273fd57: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6875;

    // 0x14273fd7b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t478;
    *(uint8_t*)0x7fff001fee0e = t479;
    *(uint8_t*)0x7fff001fee0d = t480;
    *(uint8_t*)0x7fff001fee0c = t481;
    *(uint8_t*)0x7fff001fee0b = t482;
    *(uint8_t*)0x7fff001fee0a = t483;
    *(uint8_t*)0x7fff001fee09 = t484;
    *(uint64_t*)0x7fff001fee08 = v6915;

    // 0x14273fd9f: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t485;
    *(uint8_t*)0x7fff001fee2e = t486;
    *(uint8_t*)0x7fff001fee2d = t487;
    *(uint8_t*)0x7fff001fee2c = t488;
    *(uint8_t*)0x7fff001fee2b = t489;
    *(uint8_t*)0x7fff001fee2a = t490;
    *(uint8_t*)0x7fff001fee29 = t491;
    *(uint64_t*)0x7fff001fee28 = v6971;

    // 0x14273fdf0: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7068;

    // 0x14273fdf8: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7083;

    // 0x14273fe33: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v7169;

    // 0x14273fe36: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t499;
    *(uint8_t*)0x7fff001fee4e = t500;
    *(uint8_t*)0x7fff001fee4d = t501;
    *(uint8_t*)0x7fff001fee4c = t502;
    *(uint8_t*)0x7fff001fee4b = t503;
    *(uint8_t*)0x7fff001fee4a = t504;
    *(uint8_t*)0x7fff001fee49 = t505;
    *(uint64_t*)0x7fff001fee48 = v7159;

    // 0x14273fe5a: mov qword ptr [r10 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
    *(uint64_t*)0x7fff001feec8 = v7209;

    // 0x14273fe9c: mov qword ptr [r10 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t513;
    *(uint8_t*)0x7fff001fef36 = t514;
    *(uint8_t*)0x7fff001fef35 = t515;
    *(uint8_t*)0x7fff001fef34 = t516;
    *(uint8_t*)0x7fff001fef33 = t517;
    *(uint8_t*)0x7fff001fef32 = t518;
    *(uint8_t*)0x7fff001fef31 = t519;
    *(uint64_t*)0x7fff001fef30 = v7301;

    // 0x14273febd: mov qword ptr [r10 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t520;
    *(uint8_t*)0x7fff001fef46 = t521;
    *(uint8_t*)0x7fff001fef45 = t522;
    *(uint8_t*)0x7fff001fef44 = t523;
    *(uint8_t*)0x7fff001fef43 = t524;
    *(uint8_t*)0x7fff001fef42 = t525;
    *(uint8_t*)0x7fff001fef41 = t526;
    *(uint64_t*)0x7fff001fef40 = v7330;

    // 0x14273ff08: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v7426;

    // 0x14273ff2b: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t534;
    *(uint8_t*)0x7fff001fefde = t535;
    *(uint8_t*)0x7fff001fefdd = t536;
    *(uint8_t*)0x7fff001fefdc = t537;
    *(uint8_t*)0x7fff001fefdb = t538;
    *(uint8_t*)0x7fff001fefda = t539;
    *(uint8_t*)0x7fff001fefd9 = t540;
    *(uint64_t*)0x7fff001fefd8 = v7471;

    // 0x1403faf8f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x1403faf94;

    // 0x1403faf9c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x1403fafa0;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;
```
