# Devirtualized pseudocode — chain driver_1403f17ee

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f17ee` |
| seed | `0xa822bc19d3be213d` |
| insns_emulated | `4000` |
| expected_insns | `826` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1850` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 787 |
| raw mem_writes | 7189 |
| stmts after lifting | 7976 |
| constant-only writes before fold | 7176 |
| constant-only writes after fold  | 7176 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 6661 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1852
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2794)
    t2 = (v2860 ^ v2858)
    t3 = (v2862 * v2858)
    t4 = (v2873 >> 0x3c)
    t5 = (v2882 >> 0x20)
    t6 = (v2884 >> (zext<64>(extract<7:0>(v2875)) & 0x3f))
    t7 = (v2891 ^ v2869)
    t8 = (v2926 * v2858)
    t9 = (v2939 ^ v2937)
   t10 = (v2943 * v2937)
   t11 = (v2954 >> 0x3c)
   t12 = (v2963 >> 0x20)
   t13 = (v2965 >> (zext<64>(extract<7:0>(v2956)) & 0x3f))
   t14 = (v2972 ^ v2950)
   t15 = (v2979 * v2937)
   t16 = (v2986 ^ v2933)
   t17 = (v2999 ^ v2990)
   t18 = (v3010 ^ v3008)
   t19 = (v3025 * v3008)
   t20 = (v3036 >> 0x3c)
   t21 = (v3045 >> 0x20)
   t22 = (v3047 >> (zext<64>(extract<7:0>(v3038)) & 0x3f))
   t23 = (v3054 ^ v3032)
   t24 = (v3061 * v3008)
   t25 = (v3068 ^ v2997)
   t26 = (v3090 ^ v3072)
   t27 = (v3092 | v3001)
   t28 = concat(0x0, ((v3111 == 1) ? 0x1 : 0x0))
   t29 = (v3117 ^ v3115)
   t30 = (v3119 * v3115)
   t31 = (v3130 >> 0x3c)
   t32 = (v3139 >> 0x20)
   t33 = (v3141 >> (zext<64>(extract<7:0>(v3132)) & 0x3f))
   t34 = (v3148 ^ v3126)
   t35 = (v3155 * v3115)
   t36 = (v3162 ^ v2997)
   t37 = concat(0x0, ((v3181 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3189)
   t39 = (v3267 * v3197)
   t40 = (v3269 + v2390)
   t41 = (v4643 ^ v4641)
   t42 = (v4645 * v4641)
   t43 = (v4656 >> 0x3c)
   t44 = (v4665 >> 0x20)
   t45 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t46 = (v4674 ^ v4652)
   t47 = (v4681 * v4641)
   t48 = (v4688 ^ v2997)
   t49 = (v4714 ^ v4712)
   t50 = (v4716 * v4712)
   t51 = (v4727 >> 0x3c)
   t52 = (v4736 >> 0x20)
   t53 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t54 = (v4745 ^ v4723)
   t55 = (v4761 ^ v4759)
   t56 = (v4763 * v4759)
   t57 = (v4774 >> 0x3c)
   t58 = (v4783 >> 0x20)
   t59 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t60 = (v4752 * v4712)
   t61 = (v4792 ^ v4770)
   t62 = (v4803 * v4759)
   t63 = (v4810 ^ v4799)
   t64 = (v4823 ^ v4821)
   t65 = (v4825 * v4821)
   t66 = (v4836 >> 0x3c)
   t67 = (v4845 >> 0x20)
   t68 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t69 = (v4861 ^ v4814)
   t70 = (v4854 ^ v4832)
   t71 = (v4870 * v4821)
   t72 = (v4877 ^ v4799)
   t73 = (v4888 ^ v4881)
   t74 = (v4897 + v4699)
   t75 = (v4899 * v3190)
   t76 = (v4924 - v4907)
   t77 = (v4890 | v4863)
   t78 = concat(0x0, ((v4956 == 1) ? 0x1 : 0x0))
   t79 = (v4969 ^ v4967)
   t80 = (v4971 * v4967)
   t81 = (v4982 >> 0x3c)
   t82 = (v4991 >> 0x20)
   t83 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t84 = (v5000 ^ v4978)
   t85 = (v5007 * v4967)
   t86 = (v5014 ^ v4799)
   t87 = concat(0x0, ((v5033 == 1) ? 0x1 : 0x0))
   t88 = (v5063 ^ v5061)
   t89 = (v5065 * v5061)
   t90 = (v5076 >> 0x3c)
   t91 = (v5085 >> 0x20)
   t92 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
   t93 = (v5094 ^ v5072)
   t94 = (v5101 * v5061)
   t95 = (v5108 ^ v4799)
   t96 = (v5112 - v5119)
   t97 = (v5135 + v5127)
   t98 = (v5151 ^ v5149)
   t99 = (v5153 * v5149)
  t100 = (v5164 >> 0x3c)
  t101 = (v5173 >> 0x20)
  t102 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
  t103 = (v5182 ^ v5160)
  t104 = (v5197 * v5149)
  t105 = (v5210 ^ v5208)
  t106 = (v5212 * v5208)
  t107 = (v5223 >> 0x3c)
  t108 = (v5232 >> 0x20)
  t109 = (v5234 >> (zext<64>(extract<7:0>(v5225)) & 0x3f))
  t110 = (v5241 ^ v5219)
  t111 = (v5248 * v5208)
  t112 = (v5255 ^ v5204)
  t113 = (v5266 ^ v5259)
  t114 = (v5290 ^ v5288)
  t115 = (v5292 * v5288)
  t116 = (v5303 >> 0x3c)
  t117 = (v5312 >> 0x20)
  t118 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
  t119 = (v5321 ^ v5299)
  t120 = (v5328 * v5288)
  t121 = (v5335 ^ v5204)
  t122 = (v5346 ^ v5339)
  t123 = (v5377 - v5189)
  t124 = (v5404 | v5348)
  t125 = concat(extract<63:8>(v5348), ((v5411 == 1) ? 0x1 : 0x0))
  t126 = concat(extract<63:8>(v5348), 0x0)
  t127 = (v5424 ^ v5422)
  t128 = (v5426 * v5422)
  t129 = (v5437 >> 0x3c)
  t130 = (v5446 >> 0x20)
  t131 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
  t132 = (v5455 ^ v5433)
  t133 = (v5462 * v5422)
  t134 = (v5469 ^ v5204)
  t135 = (v5480 ^ v5473)
  t136 = concat(0x0, ((v5487 == 1) ? 0x1 : 0x0))
  t137 = (v4221 ^ v5513)
  t138 = (v5515 * v5513)
  t139 = (v5526 >> 0x3c)
  t140 = (v5535 >> 0x20)
  t141 = (v5537 >> (zext<64>(extract<7:0>(v5528)) & 0x3f))
  t142 = (v5544 ^ v5522)
  t143 = (v5551 * v5513)
  t144 = (v5558 ^ v5204)
  t145 = (v5562 - v5189)
  t146 = (v5589 ^ v5585)
  t147 = (v5591 * v5585)
  t148 = (v5602 >> 0x3c)
  t149 = (v5611 >> 0x20)
  t150 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
  t151 = (v5627 + v5577)
  t152 = (v5620 ^ v5598)
  t153 = (v5637 * v5585)
  t154 = (v5650 ^ v5648)
  t155 = (v5652 * v5648)
  t156 = (v5663 >> 0x3c)
  t157 = (v5672 >> 0x20)
  t158 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t159 = (v5681 ^ v5659)
  t160 = (v5688 * v5648)
  t161 = (v5644 ^ v5695)
  t162 = (v5708 ^ v5706)
  t163 = (v5710 * v5706)
  t164 = (v5721 >> 0x3c)
  t165 = (v5730 >> 0x20)
  t166 = (v5732 >> (zext<64>(extract<7:0>(v5723)) & 0x3f))
  t167 = (v5746 ^ v5699)
  t168 = (v5739 ^ v5717)
  t169 = (v5755 * v5706)
  t170 = (v5762 ^ v5695)
  t171 = (v5773 ^ v5766)
  t172 = (v5775 | v5748)
  t173 = (v5791 ^ v5789)
  t174 = (v5793 * v5789)
  t175 = (v5804 >> 0x3c)
  t176 = (v5813 >> 0x20)
  t177 = (v5815 >> (zext<64>(extract<7:0>(v5806)) & 0x3f))
  t178 = (v5822 ^ v5800)
  t179 = (v5829 * v5789)
  t180 = (v5836 ^ v5695)
  t181 = (v5847 ^ v5840)
  t182 = (v5903 - v5895)
  t183 = (v5849 | v5782)
  t184 = concat(0x0, ((v5942 == 1) ? 0x1 : 0x0))
  t185 = (v5955 ^ v5953)
  t186 = (v5957 * v5953)
  t187 = (v5968 >> 0x3c)
  t188 = (v5977 >> 0x20)
  t189 = (v5979 >> (zext<64>(extract<7:0>(v5970)) & 0x3f))
  t190 = (v5986 ^ v5964)
  t191 = (v5993 * v5953)
  t192 = (v6000 ^ v5695)
  t193 = (v6011 - v5189)
  t194 = (v6045 + v6037)
  t195 = (v5895 + v4117)
  t196 = (v6071 + v6063)
  t197 = (v6093 - v6095)
  t198 = (v6137 - v6120)
  t199 = (v6151 - v6120)
  t200 = (v6198 | v5268)
  t201 = zext<?>(v6207)
  t202 = (v6210 - v6208)
  t203 = concat(extract<63:8>(v5189), 0x1)
  t204 = zext<?>(v6222)
  t205 = concat(extract<63:8>(v6223), 0x7d)
  t206 = (v6200 | v5348)
  t207 = concat(extract<63:8>(v6190), ((v6237 == 0) ? 0x1 : 0x0))
  t208 = concat(extract<63:8>(v6190), (((v6237 == 0) ? 0x1 : 0x0) | 0x1))
  t209 = concat(extract<63:8>(v6190), ((((v6237 == 0) ? 0x1 : 0x0) | 0x1) & 0x7d))
  t210 = zext<?>(v6280)
  t211 = (v6290 * v6283)
  t212 = (v6292 + v6208)
  t213 = (v6324 * v5587)
  t214 = (v6352 * v6350)
  t215 = (v6354 + v6326)
  t216 = (v6346 * v6322)
  t217 = (v6379 * v5587)
  t218 = (v5587 * v6350)
  t219 = (v6381 + v6401)
  t220 = (v6409 + v6375)
  t221 = (v6385 + v6375)
  t222 = (v6476 - v6391)
  t223 = (v6478 - v6368)
  t224 = (v6496 + v6494)
  t225 = (v6498 * v6283)
  t226 = (v6506 + v6401)
  t227 = (v6618 - v6616)
  t228 = (v6620 * v6283)
  t229 = (v6628 + v6616)
  t230 = (v6651 - v6653)
  t231 = (v6004 - v6653)
  t232 = (v6685 + v6677)
  t233 = (v6653 + v4117)
  t234 = (v6711 + v6703)
  t235 = (v6744 * v3190)
  t236 = (v6746 + v6750)
  t237 = (v6766 + v6758)
  t238 = (v6788 + v6780)
  t239 = (v6819 + v6811)
  t240 = (v6833 + v6750)
  t241 = (v6893 + v6885)
  t242 = (v6895 + v6085)
  t243 = extract<63:56>(v2048)
  t244 = extract<55:48>(v2048)
  t245 = extract<47:40>(v2048)
  t246 = extract<39:32>(v2048)
  t247 = extract<31:24>(v2048)
  t248 = extract<23:16>(v2048)
  t249 = extract<15:8>(v2048)
  t250 = extract<63:56>(v2050)
  t251 = extract<55:48>(v2050)
  t252 = extract<47:40>(v2050)
  t253 = extract<39:32>(v2050)
  t254 = extract<31:24>(v2050)
  t255 = extract<23:16>(v2050)
  t256 = extract<15:8>(v2050)
  t257 = extract<63:56>(v2054)
  t258 = extract<55:48>(v2054)
  t259 = extract<47:40>(v2054)
  t260 = extract<39:32>(v2054)
  t261 = extract<31:24>(v2054)
  t262 = extract<23:16>(v2054)
  t263 = extract<15:8>(v2054)
  t264 = extract<63:56>(v2058)
  t265 = extract<55:48>(v2058)
  t266 = extract<47:40>(v2058)
  t267 = extract<39:32>(v2058)
  t268 = extract<31:24>(v2058)
  t269 = extract<23:16>(v2058)
  t270 = extract<15:8>(v2058)
  t271 = extract<63:56>(v2056)
  t272 = extract<55:48>(v2056)
  t273 = extract<47:40>(v2056)
  t274 = extract<39:32>(v2056)
  t275 = extract<31:24>(v2056)
  t276 = extract<23:16>(v2056)
  t277 = extract<15:8>(v2056)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2053)
  t286 = extract<55:48>(v2053)
  t287 = extract<47:40>(v2053)
  t288 = extract<39:32>(v2053)
  t289 = extract<31:24>(v2053)
  t290 = extract<23:16>(v2053)
  t291 = extract<15:8>(v2053)
  t292 = extract<63:56>(v2055)
  t293 = extract<55:48>(v2055)
  t294 = extract<47:40>(v2055)
  t295 = extract<39:32>(v2055)
  t296 = extract<31:24>(v2055)
  t297 = extract<23:16>(v2055)
  t298 = extract<15:8>(v2055)
  t299 = extract<63:56>(v2057)
  t300 = extract<55:48>(v2057)
  t301 = extract<47:40>(v2057)
  t302 = extract<39:32>(v2057)
  t303 = extract<31:24>(v2057)
  t304 = extract<23:16>(v2057)
  t305 = extract<15:8>(v2057)
  t306 = extract<63:56>(v2403)
  t307 = extract<55:48>(v2403)
  t308 = extract<47:40>(v2403)
  t309 = extract<39:32>(v2403)
  t310 = extract<31:24>(v2403)
  t311 = extract<23:16>(v2403)
  t312 = extract<15:8>(v2403)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2049)
  t321 = extract<55:48>(v2049)
  t322 = extract<47:40>(v2049)
  t323 = extract<39:32>(v2049)
  t324 = extract<31:24>(v2049)
  t325 = extract<23:16>(v2049)
  t326 = extract<15:8>(v2049)
  t327 = extract<63:56>(v2794)
  t328 = extract<55:48>(v2794)
  t329 = extract<47:40>(v2794)
  t330 = extract<39:32>(v2794)
  t331 = extract<31:24>(v2794)
  t332 = extract<23:16>(v2794)
  t333 = extract<15:8>(v2794)
  t334 = extract<63:56>(v2941)
  t335 = extract<55:48>(v2941)
  t336 = extract<47:40>(v2941)
  t337 = extract<39:32>(v2941)
  t338 = extract<31:24>(v2941)
  t339 = extract<23:16>(v2941)
  t340 = extract<15:8>(v2941)
  t341 = extract<63:56>(v2997)
  t342 = extract<55:48>(v2997)
  t343 = extract<47:40>(v2997)
  t344 = extract<39:32>(v2997)
  t345 = extract<31:24>(v2997)
  t346 = extract<23:16>(v2997)
  t347 = extract<15:8>(v2997)
  t348 = (v3166 - v3173)
  t349 = (extract<31:0>(v3187) & extract<31:0>(v3113))
  t350 = extract<63:56>(v3190)
  t351 = extract<55:48>(v3190)
  t352 = extract<47:40>(v3190)
  t353 = extract<39:32>(v3190)
  t354 = extract<31:24>(v3189)
  t355 = extract<23:16>(v3189)
  t356 = extract<15:8>(v3189)
  t357 = extract<63:56>(v3273)
  t358 = extract<55:48>(v3273)
  t359 = extract<47:40>(v3273)
  t360 = extract<39:32>(v3273)
  t361 = extract<31:24>(v3273)
  t362 = extract<23:16>(v3273)
  t363 = extract<15:8>(v3273)
  t364 = extract<63:56>(v4130)
  t365 = extract<55:48>(v4130)
  t366 = extract<47:40>(v4130)
  t367 = extract<39:32>(v4130)
  t368 = extract<31:24>(v4130)
  t369 = extract<23:16>(v4130)
  t370 = extract<15:8>(v4130)
  t371 = extract<63:56>(v4143)
  t372 = extract<55:48>(v4143)
  t373 = extract<47:40>(v4143)
  t374 = extract<39:32>(v4143)
  t375 = extract<31:24>(v4143)
  t376 = extract<23:16>(v4143)
  t377 = extract<15:8>(v4143)
  t378 = extract<63:56>(v4169)
  t379 = extract<55:48>(v4169)
  t380 = extract<47:40>(v4169)
  t381 = extract<39:32>(v4169)
  t382 = extract<31:24>(v4169)
  t383 = extract<23:16>(v4169)
  t384 = extract<15:8>(v4169)
  t385 = extract<63:56>(v4182)
  t386 = extract<55:48>(v4182)
  t387 = extract<47:40>(v4182)
  t388 = extract<39:32>(v4182)
  t389 = extract<31:24>(v4182)
  t390 = extract<23:16>(v4182)
  t391 = extract<15:8>(v4182)
  t392 = extract<63:56>(v4195)
  t393 = extract<55:48>(v4195)
  t394 = extract<47:40>(v4195)
  t395 = extract<39:32>(v4195)
  t396 = extract<31:24>(v4195)
  t397 = extract<23:16>(v4195)
  t398 = extract<15:8>(v4195)
  t399 = extract<63:56>(v4208)
  t400 = extract<55:48>(v4208)
  t401 = extract<47:40>(v4208)
  t402 = extract<39:32>(v4208)
  t403 = extract<31:24>(v4208)
  t404 = extract<23:16>(v4208)
  t405 = extract<15:8>(v4208)
  t406 = extract<63:56>(v4692)
  t407 = extract<55:48>(v4692)
  t408 = extract<47:40>(v4692)
  t409 = extract<39:32>(v4692)
  t410 = extract<31:24>(v4692)
  t411 = extract<23:16>(v4692)
  t412 = extract<15:8>(v4692)
  t413 = (v5018 - v5025)
  t414 = extract<63:56>(v5268)
  t415 = extract<55:48>(v5268)
  t416 = extract<47:40>(v5268)
  t417 = extract<39:32>(v5268)
  t418 = extract<31:24>(v5268)
  t419 = extract<23:16>(v5268)
  t420 = extract<15:8>(v5268)
  t421 = extract<63:56>(v5348)
  t422 = extract<55:48>(v5348)
  t423 = extract<47:40>(v5348)
  t424 = extract<39:32>(v5348)
  t425 = extract<31:24>(v5348)
  t426 = extract<23:16>(v5348)
  t427 = extract<15:8>(v5348)
  t428 = extract<63:56>(v5482)
  t429 = extract<55:48>(v5482)
  t430 = extract<47:40>(v5482)
  t431 = extract<39:32>(v5482)
  t432 = extract<31:24>(v5482)
  t433 = extract<23:16>(v5482)
  t434 = extract<15:8>(v5482)
  t435 = extract<31:0>(v5587)
  t436 = extract<31:0>(v6220)
  t437 = extract<63:56>(v6085)
  t438 = extract<55:48>(v6085)
  t439 = extract<47:40>(v6085)
  t440 = extract<39:32>(v6085)
  t441 = extract<31:24>(v6085)
  t442 = extract<23:16>(v6085)
  t443 = extract<15:8>(v6085)
  t444 = extract<63:56>(v6190)
  t445 = extract<55:48>(v6190)
  t446 = extract<47:40>(v6190)
  t447 = extract<39:32>(v6190)
  t448 = extract<31:24>(v6190)
  t449 = extract<23:16>(v6190)
  t450 = extract<15:8>(v6190)
  t451 = ((((v6237 == 0) ? 0x1 : 0x0) | 0x1) & 0x7d)
  t452 = zext<?>(v6279)
  t453 = extract<63:56>(v6296)
  t454 = extract<55:48>(v6296)
  t455 = extract<47:40>(v6296)
  t456 = extract<39:32>(v6296)
  t457 = extract<31:24>(v6296)
  t458 = extract<23:16>(v6296)
  t459 = extract<15:8>(v6296)
  t460 = extract<63:56>(v6457)
  t461 = extract<55:48>(v6457)
  t462 = extract<47:40>(v6457)
  t463 = extract<39:32>(v6457)
  t464 = extract<31:24>(v6457)
  t465 = extract<23:16>(v6457)
  t466 = extract<15:8>(v6457)
  t467 = extract<63:56>(v6510)
  t468 = extract<55:48>(v6510)
  t469 = extract<47:40>(v6510)
  t470 = extract<39:32>(v6510)
  t471 = extract<31:24>(v6510)
  t472 = extract<23:16>(v6510)
  t473 = extract<15:8>(v6510)
  t474 = extract<63:56>(v6632)
  t475 = extract<55:48>(v6632)
  t476 = extract<47:40>(v6632)
  t477 = extract<39:32>(v6632)
  t478 = extract<31:24>(v6632)
  t479 = extract<23:16>(v6632)
  t480 = extract<15:8>(v6632)
  t481 = extract<63:56>(v6725)
  t482 = extract<55:48>(v6725)
  t483 = extract<47:40>(v6725)
  t484 = extract<39:32>(v6725)
  t485 = extract<31:24>(v6725)
  t486 = extract<23:16>(v6725)
  t487 = extract<15:8>(v6725)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f32073: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1414a4d8c: mov rbp, rsp
    rbp = v2770;

    // 0x1414a4d96: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1414a4d9b: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1414a4daa: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1414a4db9: mov rdx, rdi
    rdx = v2809;

    // 0x1414a4dbc: sub rdx, rax
    rdx = t1;

    // 0x1414a4dbf: mov r11, rdx
    r11 = v2813;

    // 0x1414a4de5: mov r8, rdx
    r8 = v2854;

    // 0x1414a4df2: mov rdx, rsi
    rdx = v2792;

    // 0x1414a4df5: xor rdx, rax
    rdx = t2;

    // 0x1414a4df8: imul rdx, rax
    rdx = t3;

    // 0x1414a4dfc: mov rcx, rdx
    rcx = v2869;

    // 0x1414a4dff: shr rcx, 0x3c
    rcx = t4;

    // 0x1414a4e03: mov r10, rdx
    r10 = v2869;

    // 0x1414a4e06: shr r10, 0x20
    r10 = t5;

    // 0x1414a4e0a: shr r10, cl
    r10 = t6;

    // 0x1414a4e15: mov r11, r8
    r11 = v2856;

    // 0x1414a4e1c: xor r10, rdx
    r10 = t7;

    // 0x1414a4e1f: imul r10, rax
    r10 = t8;

    // 0x1414a4e2d: mov rdx, rsi
    rdx = v2792;

    // 0x1414a4e30: mov r8, rsi
    r8 = v2792;

    // 0x1414a4e33: xor rdx, rax
    rdx = t9;

    // 0x1414a4e36: imul rdx, rax
    rdx = t10;

    // 0x1414a4e3a: mov rcx, rdx
    rcx = v2950;

    // 0x1414a4e3d: shr rcx, 0x3c
    rcx = t11;

    // 0x1414a4e41: mov rsi, rdx
    rsi = v2950;

    // 0x1414a4e44: shr rsi, 0x20
    rsi = t12;

    // 0x1414a4e48: shr rsi, cl
    rsi = t13;

    // 0x1414a4e4b: xor rsi, rdx
    rsi = t14;

    // 0x1414a4e4e: imul rsi, rax
    rsi = t15;

    // 0x1414a4e52: xor rsi, r10
    rsi = t16;

    // 0x1414a4e55: mov rbx, r10
    rbx = v2933;

    // 0x1414a4e62: xor rdx, rsi
    rdx = t17;

    // 0x1414a4e6f: mov rsi, r8
    rsi = v2941;

    // 0x1414a4e72: mov r10, r8
    r10 = v2941;

    // 0x1414a4e79: xor rsi, rax
    rsi = t18;

    // 0x1414a4e7c: imul rsi, rax
    rsi = t19;

    // 0x1414a4e80: mov rcx, rsi
    rcx = v3032;

    // 0x1414a4e83: shr rcx, 0x3c
    rcx = t20;

    // 0x1414a4e87: mov r8, rsi
    r8 = v3032;

    // 0x1414a4e8a: shr r8, 0x20
    r8 = t21;

    // 0x1414a4e8e: shr r8, cl
    r8 = t22;

    // 0x1414a4e91: xor r8, rsi
    r8 = t23;

    // 0x1414a4e94: imul r8, rax
    r8 = t24;

    // 0x1414a4e98: xor r8, rbx
    r8 = t25;

    // 0x1414a4ea9: xor rcx, r8
    rcx = t26;

    // 0x1414a4eae: or rcx, rdx
    rcx = t27;

    // 0x1414a4eb1: sete al
    rax = t28;

    // 0x1414a4ebe: mov rsi, r10
    rsi = v3012;

    // 0x1414a4ec1: xor rsi, rdx
    rsi = t29;

    // 0x1414a4ec4: imul rsi, rdx
    rsi = t30;

    // 0x1414a4ec8: mov rcx, rsi
    rcx = v3126;

    // 0x1414a4ecb: shr rcx, 0x3c
    rcx = t31;

    // 0x1414a4ecf: mov r8, rsi
    r8 = v3126;

    // 0x1414a4ed2: shr r8, 0x20
    r8 = t32;

    // 0x1414a4ed6: shr r8, cl
    r8 = t33;

    // 0x1414a4ed9: xor r8, rsi
    r8 = t34;

    // 0x1414a4edc: imul r8, rdx
    r8 = t35;

    // 0x1414a4ee0: xor r8, rbx
    r8 = t36;

    // 0x1414a4ef0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1414a4efd: sete cl
    rcx = t37;

    // 0x1414a4f00: and ecx, eax
    rcx = t38;

    // 0x1414a4f02: mov rdx, rcx
    rdx = v3190;

    // 0x1414a4f3e: imul rcx, rdx
    rcx = t39;

    // 0x1414a4f42: add rcx, qword ptr [r12 + 0xc0]
    rcx = t40;

    // 0x1414a4f7c: add r13, rax
    r13 = v3223;

    // 0x1414a4fb2: mov rdi, rdx
    rdi = v3396;

    // 0x1414a4fc9: sub rax, rcx
    rax = v3420;

    // 0x1414a4fdc: add r13, rcx
    r13 = v3446;

    // 0x1414a4fe3: add r13, rdx
    r13 = v3454;

    // 0x1414a4fe6: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1414a4ff7: mov rcx, rdx
    rcx = v3474;

    // 0x1414a500f: mov r14, r12
    r14 = v3523;

    // 0x1414a5021: add r14, rax
    r14 = v3536;

    // 0x1414a502b: mov r9, r8
    r9 = v3559;

    // 0x1414a5032: add r9, r14
    r9 = v3551;

    // 0x1414a5076: mov rbx, r9
    rbx = v3572;

    // 0x1414a50d1: mov r11, qword ptr [rbp - 0x60]
    r11 = v3474;

    // 0x1414a50d5: mov rax, r11
    rax = v3822;

    // 0x1414a50e8: mov rax, rdi
    rax = v3589;

    // 0x1414a5156: mov rsi, rcx
    rsi = v4057;

    // 0x1414a5160: mov rax, r11
    rax = v3822;

    // 0x1414a5190: add r8, rcx
    r8 = v4088;

    // 0x1414a5193: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1414a5197: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1414a519e: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1414a51a9: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1414a51bc: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1414a51ca: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1414a51d8: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1414a51e6: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1414a51f4: mov r12, qword ptr [rbp - 0x90]
    r12 = v2794;

    // 0x1414a51fb: mov rax, qword ptr [rbp - 0x18]
    rax = v2898;

    // 0x1414a5203: mov rdx, rsi
    rdx = v4064;

    // 0x1414a5206: sub rdx, rdi
    rdx = v4227;

    // 0x1414a5234: mov r10, r8
    r10 = v4107;

    // 0x1414a523b: mov r9, r8
    r9 = v4107;

    // 0x1414a527c: mov r14, r8
    r14 = v4107;

    // 0x1414a52eb: mov rax, r8
    rax = v4572;

    // 0x1414a52ee: sub rax, rdi
    rax = v4590;

    // 0x1414a52f1: sub rax, rdx
    rax = v4592;

    // 0x1414a52f9: add rax, rdx
    rax = v4237;

    // 0x1414a52fc: add rax, rdi
    rax = v4225;

    // 0x1414a5317: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2941;

    // 0x1414a531b: xor rdx, rax
    rdx = t41;

    // 0x1414a531e: imul rdx, rax
    rdx = t42;

    // 0x1414a5322: mov rcx, rdx
    rcx = v4652;

    // 0x1414a5325: shr rcx, 0x3c
    rcx = t43;

    // 0x1414a5329: mov rsi, rdx
    rsi = v4652;

    // 0x1414a532c: shr rsi, 0x20
    rsi = t44;

    // 0x1414a5330: shr rsi, cl
    rsi = t45;

    // 0x1414a5333: xor rsi, rdx
    rsi = t46;

    // 0x1414a5336: imul rsi, rax
    rsi = t47;

    // 0x1414a533a: xor rsi, qword ptr [rbp - 0x28]
    rsi = t48;

    // 0x1414a533e: mov r9, rsi
    r9 = v4692;

    // 0x1414a5352: mov rsi, r12
    rsi = v4221;

    // 0x1414a5355: xor rsi, rdx
    rsi = t49;

    // 0x1414a5358: imul rsi, rdx
    rsi = t50;

    // 0x1414a535c: mov rcx, rsi
    rcx = v4723;

    // 0x1414a535f: shr rcx, 0x3c
    rcx = t51;

    // 0x1414a5363: mov rax, rsi
    rax = v4723;

    // 0x1414a5366: shr rax, 0x20
    rax = t52;

    // 0x1414a536a: shr rax, cl
    rax = t53;

    // 0x1414a536d: xor rax, rsi
    rax = t54;

    // 0x1414a537a: mov r8, r12
    r8 = v4221;

    // 0x1414a537d: xor r8, rdi
    r8 = t55;

    // 0x1414a5380: imul r8, rdi
    r8 = t56;

    // 0x1414a5384: mov rcx, r8
    rcx = v4770;

    // 0x1414a5387: shr rcx, 0x3c
    rcx = t57;

    // 0x1414a538b: mov rsi, r8
    rsi = v4770;

    // 0x1414a538e: shr rsi, 0x20
    rsi = t58;

    // 0x1414a5392: shr rsi, cl
    rsi = t59;

    // 0x1414a5395: imul rax, rdx
    rax = t60;

    // 0x1414a5399: xor rsi, r8
    rsi = t61;

    // 0x1414a539c: imul rsi, rdi
    rsi = t62;

    // 0x1414a53a0: xor rsi, rax
    rsi = t63;

    // 0x1414a53ad: mov rdi, r12
    rdi = v4221;

    // 0x1414a53b0: xor rdi, rdx
    rdi = t64;

    // 0x1414a53b3: imul rdi, rdx
    rdi = t65;

    // 0x1414a53b7: mov rcx, rdi
    rcx = v4832;

    // 0x1414a53ba: shr rcx, 0x3c
    rcx = t66;

    // 0x1414a53be: mov r8, rdi
    r8 = v4832;

    // 0x1414a53c1: shr r8, 0x20
    r8 = t67;

    // 0x1414a53c5: shr r8, cl
    r8 = t68;

    // 0x1414a53d2: xor rcx, rsi
    rcx = t69;

    // 0x1414a53d5: xor r8, rdi
    r8 = t70;

    // 0x1414a53d8: imul r8, rdx
    r8 = t71;

    // 0x1414a53dc: xor r8, rax
    r8 = t72;

    // 0x1414a53e9: xor rdi, r8
    rdi = t73;

    // 0x1414a53f6: add rsi, r9
    rsi = t74;

    // 0x1414a53f9: imul rsi, qword ptr [rbp - 0x68]
    rsi = t75;

    // 0x1414a53fe: mov r8, qword ptr [rbp - 0x20]
    r8 = v2856;

    // 0x1414a5405: mov r13, qword ptr [rbp - 0x48]
    r13 = v2807;

    // 0x1414a5416: sub rdx, rsi
    rdx = t76;

    // 0x1414a5425: or rdi, rcx
    rdi = t77;

    // 0x1414a5428: sete bl
    rbx = t78;

    // 0x1414a5438: mov r8, r12
    r8 = v4221;

    // 0x1414a543b: xor r8, rdi
    r8 = t79;

    // 0x1414a543e: imul r8, rdi
    r8 = t80;

    // 0x1414a5442: mov rcx, r8
    rcx = v4978;

    // 0x1414a5445: shr rcx, 0x3c
    rcx = t81;

    // 0x1414a5449: mov r9, r8
    r9 = v4978;

    // 0x1414a544c: shr r9, 0x20
    r9 = t82;

    // 0x1414a5450: shr r9, cl
    r9 = t83;

    // 0x1414a5453: xor r9, r8
    r9 = t84;

    // 0x1414a5456: imul r9, rdi
    r9 = t85;

    // 0x1414a545a: xor r9, rax
    r9 = t86;

    // 0x1414a546f: sete dil
    rdi = t87;

    // 0x1414a5478: mov rbx, rdi
    rbx = v5041;

    // 0x1414a5489: mov r8, r12
    r8 = v4221;

    // 0x1414a548c: xor r8, rdi
    r8 = t88;

    // 0x1414a548f: imul r8, rdi
    r8 = t89;

    // 0x1414a5493: mov rcx, r8
    rcx = v5072;

    // 0x1414a5496: shr rcx, 0x3c
    rcx = t90;

    // 0x1414a549a: mov r9, r8
    r9 = v5072;

    // 0x1414a549d: shr r9, 0x20
    r9 = t91;

    // 0x1414a54a1: shr r9, cl
    r9 = t92;

    // 0x1414a54a4: xor r9, r8
    r9 = t93;

    // 0x1414a54a7: imul r9, rdi
    r9 = t94;

    // 0x1414a54ab: xor r9, rax
    r9 = t95;

    // 0x1414a54ae: add rdx, rsi
    rdx = v4907;

    // 0x1414a54b1: sub r9, rdx
    r9 = t96;

    // 0x1414a54be: add r10, r9
    r10 = t97;

    // 0x1414a54cf: mov rdi, r12
    rdi = v4221;

    // 0x1414a54d2: xor rdi, rsi
    rdi = t98;

    // 0x1414a54d5: imul rdi, rsi
    rdi = t99;

    // 0x1414a54d9: mov rcx, rdi
    rcx = v5160;

    // 0x1414a54dc: shr rcx, 0x3c
    rcx = t100;

    // 0x1414a54e0: mov rax, rdi
    rax = v5160;

    // 0x1414a54e3: shr rax, 0x20
    rax = t101;

    // 0x1414a54e7: shr rax, cl
    rax = t102;

    // 0x1414a54ea: add r10, rdx
    r10 = v5119;

    // 0x1414a54ed: xor rax, rdi
    rax = t103;

    // 0x1414a54f0: imul rax, rsi
    rax = t104;

    // 0x1414a54fe: mov rsi, r12
    rsi = v4221;

    // 0x1414a5501: xor rsi, rdx
    rsi = t105;

    // 0x1414a5504: imul rsi, rdx
    rsi = t106;

    // 0x1414a5508: mov rcx, rsi
    rcx = v5219;

    // 0x1414a550b: shr rcx, 0x3c
    rcx = t107;

    // 0x1414a550f: mov rdi, rsi
    rdi = v5219;

    // 0x1414a5512: shr rdi, 0x20
    rdi = t108;

    // 0x1414a5516: shr rdi, cl
    rdi = t109;

    // 0x1414a5519: xor rdi, rsi
    rdi = t110;

    // 0x1414a551c: imul rdi, rdx
    rdi = t111;

    // 0x1414a5520: xor rdi, rax
    rdi = t112;

    // 0x1414a552d: xor rcx, rdi
    rcx = t113;

    // 0x1414a5530: mov r8, rcx
    r8 = v5268;

    // 0x1414a5541: mov rsi, r12
    rsi = v4221;

    // 0x1414a5544: xor rsi, rdx
    rsi = t114;

    // 0x1414a5547: imul rsi, rdx
    rsi = t115;

    // 0x1414a554b: mov rcx, rsi
    rcx = v5299;

    // 0x1414a554e: shr rcx, 0x3c
    rcx = t116;

    // 0x1414a5552: mov rdi, rsi
    rdi = v5299;

    // 0x1414a5555: shr rdi, 0x20
    rdi = t117;

    // 0x1414a5559: shr rdi, cl
    rdi = t118;

    // 0x1414a555c: xor rdi, rsi
    rdi = t119;

    // 0x1414a555f: imul rdi, rdx
    rdi = t120;

    // 0x1414a5563: xor rdi, rax
    rdi = t121;

    // 0x1414a5570: xor rdx, rdi
    rdx = t122;

    // 0x1414a557a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3327;

    // 0x1414a558d: sub r14, r10
    r14 = t123;

    // 0x1414a559b: mov rcx, r8
    rcx = v5275;

    // 0x1414a559e: or rcx, rdx
    rcx = t124;

    // 0x1414a55a1: sete dl
    rdx = t125;

    // 0x1414a55a4: and dl, sil
    rdx = t126;

    // 0x1414a55b1: mov rdi, r12
    rdi = v4221;

    // 0x1414a55b4: xor rdi, rsi
    rdi = t127;

    // 0x1414a55b7: imul rdi, rsi
    rdi = t128;

    // 0x1414a55bb: mov rcx, rdi
    rcx = v5433;

    // 0x1414a55be: shr rcx, 0x3c
    rcx = t129;

    // 0x1414a55c2: mov r11, rdi
    r11 = v5433;

    // 0x1414a55c5: shr r11, 0x20
    r11 = t130;

    // 0x1414a55c9: shr r11, cl
    r11 = t131;

    // 0x1414a55cc: xor r11, rdi
    r11 = t132;

    // 0x1414a55cf: imul r11, rsi
    r11 = t133;

    // 0x1414a55d3: xor r11, rax
    r11 = t134;

    // 0x1414a55e0: xor rcx, r11
    rcx = t135;

    // 0x1414a55ed: sete r8b
    r8 = t136;

    // 0x1414a5601: xor r12, rsi
    r12 = t137;

    // 0x1414a5604: imul r12, rsi
    r12 = t138;

    // 0x1414a5608: mov rcx, r12
    rcx = v5522;

    // 0x1414a560b: shr rcx, 0x3c
    rcx = t139;

    // 0x1414a560f: mov rdx, r12
    rdx = v5522;

    // 0x1414a5612: shr rdx, 0x20
    rdx = t140;

    // 0x1414a5616: shr rdx, cl
    rdx = t141;

    // 0x1414a5619: xor rdx, r12
    rdx = t142;

    // 0x1414a561c: imul rdx, rsi
    rdx = t143;

    // 0x1414a5620: xor rdx, rax
    rdx = t144;

    // 0x1414a5623: sub rdx, r10
    rdx = t145;

    // 0x1414a5626: sub rdx, r14
    rdx = v5569;

    // 0x1414a5633: mov r15, qword ptr [rbp - 0x40]
    r15 = v2941;

    // 0x1414a5637: mov r11, r15
    r11 = v5587;

    // 0x1414a563a: xor r11, rax
    r11 = t146;

    // 0x1414a563d: imul r11, rax
    r11 = t147;

    // 0x1414a5641: mov rcx, r11
    rcx = v5598;

    // 0x1414a5644: shr rcx, 0x3c
    rcx = t148;

    // 0x1414a5648: mov rsi, r11
    rsi = v5598;

    // 0x1414a564b: shr rsi, 0x20
    rsi = t149;

    // 0x1414a564f: shr rsi, cl
    rsi = t150;

    // 0x1414a565c: add r9, rdx
    r9 = t151;

    // 0x1414a565f: xor rsi, r11
    rsi = t152;

    // 0x1414a5662: imul rsi, rax
    rsi = t153;

    // 0x1414a5670: mov r11, r15
    r11 = v5587;

    // 0x1414a5673: xor r11, rdx
    r11 = t154;

    // 0x1414a5676: imul r11, rdx
    r11 = t155;

    // 0x1414a567a: mov rcx, r11
    rcx = v5659;

    // 0x1414a567d: shr rcx, 0x3c
    rcx = t156;

    // 0x1414a5681: mov rax, r11
    rax = v5659;

    // 0x1414a5684: shr rax, 0x20
    rax = t157;

    // 0x1414a5688: shr rax, cl
    rax = t158;

    // 0x1414a568b: xor rax, r11
    rax = t159;

    // 0x1414a568e: imul rax, rdx
    rax = t160;

    // 0x1414a5692: xor rsi, rax
    rsi = t161;

    // 0x1414a569f: mov r11, r15
    r11 = v5587;

    // 0x1414a56a2: xor r11, rdx
    r11 = t162;

    // 0x1414a56a5: imul r11, rdx
    r11 = t163;

    // 0x1414a56a9: mov rcx, r11
    rcx = v5717;

    // 0x1414a56ac: shr rcx, 0x3c
    rcx = t164;

    // 0x1414a56b0: mov rbx, r11
    rbx = v5717;

    // 0x1414a56b3: shr rbx, 0x20
    rbx = t165;

    // 0x1414a56b7: shr rbx, cl
    rbx = t166;

    // 0x1414a56c4: xor rcx, rsi
    rcx = t167;

    // 0x1414a56c7: xor rbx, r11
    rbx = t168;

    // 0x1414a56ca: imul rbx, rdx
    rbx = t169;

    // 0x1414a56ce: xor rbx, rax
    rbx = t170;

    // 0x1414a56db: xor rsi, rbx
    rsi = t171;

    // 0x1414a56de: or rsi, rcx
    rsi = t172;

    // 0x1414a56eb: mov r11, r15
    r11 = v5587;

    // 0x1414a56ee: xor r11, rdx
    r11 = t173;

    // 0x1414a56f1: imul r11, rdx
    r11 = t174;

    // 0x1414a56f5: mov rcx, r11
    rcx = v5800;

    // 0x1414a56f8: shr rcx, 0x3c
    rcx = t175;

    // 0x1414a56fc: mov rbx, r11
    rbx = v5800;

    // 0x1414a56ff: shr rbx, 0x20
    rbx = t176;

    // 0x1414a5703: shr rbx, cl
    rbx = t177;

    // 0x1414a5706: xor rbx, r11
    rbx = t178;

    // 0x1414a5709: imul rbx, rdx
    rbx = t179;

    // 0x1414a570d: xor rbx, rax
    rbx = t180;

    // 0x1414a571a: xor rcx, rbx
    rcx = t181;

    // 0x1414a5721: mov r12, r8
    r12 = v5506;

    // 0x1414a572e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3396;

    // 0x1414a573c: add r13, r10
    r13 = v5189;

    // 0x1414a5749: sub rdx, r13
    rdx = t182;

    // 0x1414a575b: or rcx, rsi
    rcx = t183;

    // 0x1414a575e: sete r11b
    r11 = t184;

    // 0x1414a576f: mov rsi, r15
    rsi = v5587;

    // 0x1414a5772: xor rsi, r8
    rsi = t185;

    // 0x1414a5775: imul rsi, r8
    rsi = t186;

    // 0x1414a5779: mov rcx, rsi
    rcx = v5964;

    // 0x1414a577c: shr rcx, 0x3c
    rcx = t187;

    // 0x1414a5780: mov rdi, rsi
    rdi = v5964;

    // 0x1414a5783: shr rdi, 0x20
    rdi = t188;

    // 0x1414a5787: shr rdi, cl
    rdi = t189;

    // 0x1414a578a: xor rdi, rsi
    rdi = t190;

    // 0x1414a578d: imul rdi, r8
    rdi = t191;

    // 0x1414a5791: xor rdi, rax
    rdi = t192;

    // 0x1414a5794: mov rax, rdi
    rax = v6004;

    // 0x1414a5797: sub rax, r10
    rax = t193;

    // 0x1414a579a: sub rax, r14
    rax = v6013;

    // 0x1414a579d: sub rax, r9
    rax = v6021;

    // 0x1414a57a0: sub rax, rdx
    rax = v6029;

    // 0x1414a57ad: add rsi, rax
    rsi = t194;

    // 0x1414a57b0: add r13, qword ptr [rbp - 0x30]
    r13 = t195;

    // 0x1414a57b4: add r13, rdx
    r13 = v6055;

    // 0x1414a57c1: add rcx, r13
    rcx = t196;

    // 0x1414a57c8: add rcx, rsi
    rcx = v6073;

    // 0x1414a57cb: mov rax, qword ptr [rbp - 0xa8]
    rax = v4130;

    // 0x1414a57d2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4195;

    // 0x1414a57d9: sub rax, rdx
    rax = t197;

    // 0x1414a57dc: mov r13, qword ptr [rbp - 0x20]
    r13 = v5041;

    // 0x1414a57e0: mov r8, r13
    r8 = v6105;

    // 0x1414a57e3: or r8, qword ptr [rbp - 0x28]
    r8 = v4934;

    // 0x1414a57eb: add r8, rdx
    r8 = v6095;

    // 0x1414a57ee: mov rdx, r12
    rdx = v5860;

    // 0x1414a57f1: or rdx, qword ptr [rbp - 0x18]
    rdx = v5387;

    // 0x1414a57f5: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v4182;

    // 0x1414a57fc: sub rsi, r8
    rsi = t198;

    // 0x1414a5803: mov rax, r15
    rax = v5587;

    // 0x1414a5806: sub rax, r8
    rax = t199;

    // 0x1414a5809: add r8, rsi
    r8 = v6120;

    // 0x1414a580c: sub rax, rsi
    rax = v6153;

    // 0x1414a580f: mov rsi, r11
    rsi = v5946;

    // 0x1414a5812: or rsi, qword ptr [rbp - 0x10]
    rsi = v5913;

    // 0x1414a581a: add rax, r8
    rax = v6161;

    // 0x1414a581d: mov r12, qword ptr [rbp - 0x78]
    r12 = v5482;

    // 0x1414a5821: or r12, qword ptr [rbp - 0x80]
    r12 = t200;

    // 0x1414a5825: mov r8d, r15d
    r8 = t201;

    // 0x1414a5828: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4143;

    // 0x1414a582f: sub r14, r8
    r14 = t202;

    // 0x1414a5832: mov r10b, byte ptr [rbp - 1]
    r10 = t203;

    // 0x1414a5836: mov r9d, r10d
    r9 = t204;

    // 0x1414a5839: or r9b, bl
    r9 = t205;

    // 0x1414a583c: or r12, qword ptr [rbp - 0x88]
    r12 = t206;

    // 0x1414a5843: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1414a5850: setne al
    rax = t207;

    // 0x1414a5853: or al, r10b
    rax = t208;

    // 0x1414a5856: and al, r9b
    rax = t209;

    // 0x1414a5859: movzx eax, al
    rax = t210;

    // 0x1414a585c: or rax, rsi
    rax = v6281;

    // 0x1414a585f: mov r9, r14
    r9 = v6212;

    // 0x1414a5862: imul r9, rax
    r9 = t211;

    // 0x1414a5866: add r9, r8
    r9 = t212;

    // 0x1414a587f: imul r9, r15
    r9 = t213;

    // 0x1414a588b: or r8, r13
    r8 = v6332;

    // 0x1414a588e: imul r8, r15
    r8 = v5587;

    // 0x1414a589c: mov rbx, r8
    rbx = v6346;

    // 0x1414a589f: imul rbx, r14
    rbx = t214;

    // 0x1414a58a3: add rbx, r9
    rbx = t215;

    // 0x1414a58b4: imul r8, r10
    r8 = t216;

    // 0x1414a58bc: imul r10, r15
    r10 = t217;

    // 0x1414a58c0: imul r15, r14
    r15 = t218;

    // 0x1414a58ce: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3183;

    // 0x1414a58db: add r10, r14
    r10 = t219;

    // 0x1414a58de: add r10, r8
    r10 = t220;

    // 0x1414a58e1: add r15, r8
    r15 = t221;

    // 0x1414a58e8: add rbx, r10
    rbx = v6358;

    // 0x1414a58eb: sub r15, r10
    r15 = v6425;

    // 0x1414a58f2: add r15, rbx
    r15 = v6437;

    // 0x1414a58fa: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4169;

    // 0x1414a5901: sub rsi, r13
    rsi = t222;

    // 0x1414a5904: sub rsi, r9
    rsi = t223;

    // 0x1414a5907: mov r8, rsi
    r8 = v6486;

    // 0x1414a5914: add rsi, r8
    rsi = t224;

    // 0x1414a5917: imul rsi, rax
    rsi = t225;

    // 0x1414a591b: add rsi, r14
    rsi = t226;

    // 0x1414a5926: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3474;

    // 0x1414a592a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4057;

    // 0x1414a5931: sub r8, rsi
    r8 = v6531;

    // 0x1414a5938: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4572;

    // 0x1414a593f: sub rdx, rsi
    rdx = v6545;

    // 0x1414a5942: sub rdx, r8
    rdx = v6547;

    // 0x1414a5945: mov r9, qword ptr [rbp - 0x10]
    r9 = v5913;

    // 0x1414a594d: add rdx, r8
    rdx = v6541;

    // 0x1414a5950: add rsi, rdx
    rsi = v6569;

    // 0x1414a595a: add rdx, rsi
    rdx = v6577;

    // 0x1414a5965: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4156;

    // 0x1414a5969: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4208;

    // 0x1414a5970: sub rsi, rdx
    rsi = t227;

    // 0x1414a5973: imul rsi, rax
    rsi = t228;

    // 0x1414a5977: add rsi, rdx
    rsi = t229;

    // 0x1414a598c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4692;

    // 0x1414a5993: sub rax, rsi
    rax = t230;

    // 0x1414a5996: mov r8, qword ptr [rbp - 0x28]
    r8 = v4934;

    // 0x1414a599e: sub rdi, rsi
    rdi = t231;

    // 0x1414a59a1: sub rdi, rax
    rdi = v6669;

    // 0x1414a59ae: add rdx, rdi
    rdx = t232;

    // 0x1414a59b1: add rsi, qword ptr [rbp - 0x30]
    rsi = t233;

    // 0x1414a59b5: add rsi, rax
    rsi = v6695;

    // 0x1414a59c2: add rax, rsi
    rax = t234;

    // 0x1414a59c9: add rax, rdx
    rax = v6713;

    // 0x1414a59de: imul rax, qword ptr [rbp - 0x68]
    rax = t235;

    // 0x1414a59ed: lea rdx, [rax + rsi]
    rdx = t236;

    // 0x1414a59f5: sub rax, rdx
    rax = v6746;

    // 0x1414a5a02: add rdi, rax
    rdi = t237;

    // 0x1414a5a0a: sub rax, rdi
    rax = v6758;

    // 0x1414a5a17: add r8, rax
    r8 = t238;

    // 0x1414a5a1f: mov r10, qword ptr [rbp - 0x70]
    r10 = v5506;

    // 0x1414a5a23: or r10, r9
    r10 = v6563;

    // 0x1414a5a26: sub rax, r8
    rax = v6780;

    // 0x1414a5a33: add r9, rax
    r9 = t239;

    // 0x1414a5a3a: sub rax, r9
    rax = v6811;

    // 0x1414a5a3d: add rax, rsi
    rax = t240;

    // 0x1414a5a44: add rdx, qword ptr [rbp - 0xe8]
    rdx = v3273;

    // 0x1414a5a4b: add rdx, rdi
    rdx = v6853;

    // 0x1414a5a4e: add rdx, r8
    rdx = v6861;

    // 0x1414a5a51: add rdx, r9
    rdx = v6869;

    // 0x1414a5a54: add rdx, rax
    rdx = v6877;

    // 0x1414a5a61: add rax, rdx
    rax = t241;

    // 0x1414a5a64: add rax, rcx
    rax = t242;

    // 0x1414a5a6e: pop rbp
    rbp = v2057;

    // 0x14040033f: mov rsp, r12
    rsp = v6239;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6190;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6296;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6457;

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
    r9 = v6510;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6597;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6632;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040034f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t243;
    *(uint8_t*)0x7fff001fee4e = t244;
    *(uint8_t*)0x7fff001fee4d = t245;
    *(uint8_t*)0x7fff001fee4c = t246;
    *(uint8_t*)0x7fff001fee4b = t247;
    *(uint8_t*)0x7fff001fee4a = t248;
    *(uint8_t*)0x7fff001fee49 = t249;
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
    *(uint8_t*)0x7fff001fee77 = t250;
    *(uint8_t*)0x7fff001fee76 = t251;
    *(uint8_t*)0x7fff001fee75 = t252;
    *(uint8_t*)0x7fff001fee74 = t253;
    *(uint8_t*)0x7fff001fee73 = t254;
    *(uint8_t*)0x7fff001fee72 = t255;
    *(uint8_t*)0x7fff001fee71 = t256;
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
    *(uint8_t*)0x7fff001fee97 = t257;
    *(uint8_t*)0x7fff001fee96 = t258;
    *(uint8_t*)0x7fff001fee95 = t259;
    *(uint8_t*)0x7fff001fee94 = t260;
    *(uint8_t*)0x7fff001fee93 = t261;
    *(uint8_t*)0x7fff001fee92 = t262;
    *(uint8_t*)0x7fff001fee91 = t263;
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
    *(uint8_t*)0x7fff001feecf = t264;
    *(uint8_t*)0x7fff001feece = t265;
    *(uint8_t*)0x7fff001feecd = t266;
    *(uint8_t*)0x7fff001feecc = t267;
    *(uint8_t*)0x7fff001feecb = t268;
    *(uint8_t*)0x7fff001feeca = t269;
    *(uint8_t*)0x7fff001feec9 = t270;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t271;
    *(uint8_t*)0x7fff001fee26 = t272;
    *(uint8_t*)0x7fff001fee25 = t273;
    *(uint8_t*)0x7fff001fee24 = t274;
    *(uint8_t*)0x7fff001fee23 = t275;
    *(uint8_t*)0x7fff001fee22 = t276;
    *(uint8_t*)0x7fff001fee21 = t277;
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
    *(uint8_t*)0x7fff001fef2f = t278;
    *(uint8_t*)0x7fff001fef2e = t279;
    *(uint8_t*)0x7fff001fef2d = t280;
    *(uint8_t*)0x7fff001fef2c = t281;
    *(uint8_t*)0x7fff001fef2b = t282;
    *(uint8_t*)0x7fff001fef2a = t283;
    *(uint8_t*)0x7fff001fef29 = t284;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t285;
    *(uint8_t*)0x7fff001fef3e = t286;
    *(uint8_t*)0x7fff001fef3d = t287;
    *(uint8_t*)0x7fff001fef3c = t288;
    *(uint8_t*)0x7fff001fef3b = t289;
    *(uint8_t*)0x7fff001fef3a = t290;
    *(uint8_t*)0x7fff001fef39 = t291;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t292;
    *(uint8_t*)0x7fff001fef46 = t293;
    *(uint8_t*)0x7fff001fef45 = t294;
    *(uint8_t*)0x7fff001fef44 = t295;
    *(uint8_t*)0x7fff001fef43 = t296;
    *(uint8_t*)0x7fff001fef42 = t297;
    *(uint8_t*)0x7fff001fef41 = t298;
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
    *(uint8_t*)0x7fff001fef67 = t299;
    *(uint8_t*)0x7fff001fef66 = t300;
    *(uint8_t*)0x7fff001fef65 = t301;
    *(uint8_t*)0x7fff001fef64 = t302;
    *(uint8_t*)0x7fff001fef63 = t303;
    *(uint8_t*)0x7fff001fef62 = t304;
    *(uint8_t*)0x7fff001fef61 = t305;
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
    *(uint8_t*)0x7fff001fef97 = t306;
    *(uint8_t*)0x7fff001fef96 = t307;
    *(uint8_t*)0x7fff001fef95 = t308;
    *(uint8_t*)0x7fff001fef94 = t309;
    *(uint8_t*)0x7fff001fef93 = t310;
    *(uint8_t*)0x7fff001fef92 = t311;
    *(uint8_t*)0x7fff001fef91 = t312;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t313;
    *(uint8_t*)0x7fff001fef9e = t314;
    *(uint8_t*)0x7fff001fef9d = t315;
    *(uint8_t*)0x7fff001fef9c = t316;
    *(uint8_t*)0x7fff001fef9b = t317;
    *(uint8_t*)0x7fff001fef9a = t318;
    *(uint8_t*)0x7fff001fef99 = t319;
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
    *(uint8_t*)0x7fff001fefb7 = t320;
    *(uint8_t*)0x7fff001fefb6 = t321;
    *(uint8_t*)0x7fff001fefb5 = t322;
    *(uint8_t*)0x7fff001fefb4 = t323;
    *(uint8_t*)0x7fff001fefb3 = t324;
    *(uint8_t*)0x7fff001fefb2 = t325;
    *(uint8_t*)0x7fff001fefb1 = t326;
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

    // 0x1403f1805: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f32084: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f32095: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1414a4d8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t299;
    *(uint8_t*)0x7fff001fee36 = t300;
    *(uint8_t*)0x7fff001fee35 = t301;
    *(uint8_t*)0x7fff001fee34 = t302;
    *(uint8_t*)0x7fff001fee33 = t303;
    *(uint8_t*)0x7fff001fee32 = t304;
    *(uint8_t*)0x7fff001fee31 = t305;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1414a4da3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t327;
    *(uint8_t*)0x7fff001feda6 = t328;
    *(uint8_t*)0x7fff001feda5 = t329;
    *(uint8_t*)0x7fff001feda4 = t330;
    *(uint8_t*)0x7fff001feda3 = t331;
    *(uint8_t*)0x7fff001feda2 = t332;
    *(uint8_t*)0x7fff001feda1 = t333;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1414a4dcc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf3fa48c4961b6e07;

    // 0x1414a4dcf: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1414a4ddf: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf3fa48c4961b6e08;

    // 0x1414a4e11: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x1414a4e18: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2856;

    // 0x1414a4e75: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t334;
    *(uint8_t*)0x7fff001fedf6 = t335;
    *(uint8_t*)0x7fff001fedf5 = t336;
    *(uint8_t*)0x7fff001fedf4 = t337;
    *(uint8_t*)0x7fff001fedf3 = t338;
    *(uint8_t*)0x7fff001fedf2 = t339;
    *(uint8_t*)0x7fff001fedf1 = t340;
    *(uint64_t*)0x7fff001fedf0 = v2941;

    // 0x1414a4e9b: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t341;
    *(uint8_t*)0x7fff001fee0e = t342;
    *(uint8_t*)0x7fff001fee0d = t343;
    *(uint8_t*)0x7fff001fee0c = t344;
    *(uint8_t*)0x7fff001fee0b = t345;
    *(uint8_t*)0x7fff001fee0a = t346;
    *(uint8_t*)0x7fff001fee09 = t347;
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x1414a4eed: cmp r8, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x1414a4f00: and ecx, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1414a4f05: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t350;
    *(uint8_t*)0x7fff001fedce = t351;
    *(uint8_t*)0x7fff001fedcd = t352;
    *(uint8_t*)0x7fff001fedcc = t353;
    *(uint8_t*)0x7fff001fedcb = t354;
    *(uint8_t*)0x7fff001fedca = t355;
    *(uint8_t*)0x7fff001fedc9 = t356;
    *(uint64_t*)0x7fff001fedc8 = v3190;

    // 0x1414a4f13: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x28;
    *(uint8_t*)0x7fff001fedee = 0x4d;
    *(uint8_t*)0x7fff001feded = 0xda;
    *(uint8_t*)0x7fff001fedec = 0x16;
    *(uint8_t*)0x7fff001fedeb = 0x93;
    *(uint8_t*)0x7fff001fedea = 0xb;
    *(uint8_t*)0x7fff001fede9 = 0xea;
    *(uint64_t*)0x7fff001fede8 = v2807;

    // 0x1414a4f1d: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3183;

    // 0x1414a4f4a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t357;
    *(uint8_t*)0x7fff001fed4e = t358;
    *(uint8_t*)0x7fff001fed4d = t359;
    *(uint8_t*)0x7fff001fed4c = t360;
    *(uint8_t*)0x7fff001fed4b = t361;
    *(uint8_t*)0x7fff001fed4a = t362;
    *(uint8_t*)0x7fff001fed49 = t363;
    *(uint64_t*)0x7fff001fed48 = v3273;

    // 0x1414a4f5f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7b64c073832ddea7;

    // 0x1414a4f62: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1414a4f72: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7b64c073832ddea8;

    // 0x1414a4f78: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3327;

    // 0x1414a4fac: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310de3c6f909de52;

    // 0x1414a4fb5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3396;

    // 0x1414a4fee: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3474;

    // 0x1414a5004: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1414a501d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3536;

    // 0x1414a5082: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1414a5092: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5099: cmp eax, r15d
    *(bytes<0>*)<sym> = 0xf73662;

    // 0x1414a50f1: cmp qword ptr [rbp - 0x38], r14
    *(bytes<0>*)<sym> = v3536;

    // 0x1414a50f8: cmp rdi, r14
    *(bytes<0>*)<sym> = v3589;

    // 0x1414a5119: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5127: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5134: cmp ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = 0x43c9ac;

    // 0x1414a5159: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x2c;
    *(uint8_t*)0x7fff001fed66 = 0x52;
    *(uint8_t*)0x7fff001fed65 = 0x43;
    *(uint8_t*)0x7fff001fed64 = 0xc9;
    *(uint8_t*)0x7fff001fed63 = 0xac;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x36;
    *(uint64_t*)0x7fff001fed60 = v4057;

    // 0x1414a519a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x10;
    *(uint8_t*)0x7fff001fee06 = 0x95;
    *(uint8_t*)0x7fff001fee05 = 0x29;
    *(uint8_t*)0x7fff001fee04 = 0xb1;
    *(uint8_t*)0x7fff001fee03 = 0x8e;
    *(uint8_t*)0x7fff001fee02 = 0x55;
    *(uint8_t*)0x7fff001fee01 = 0xa7;
    *(uint64_t*)0x7fff001fee00 = v4117;

    // 0x1414a51a2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t364;
    *(uint8_t*)0x7fff001fed8e = t365;
    *(uint8_t*)0x7fff001fed8d = t366;
    *(uint8_t*)0x7fff001fed8c = t367;
    *(uint8_t*)0x7fff001fed8b = t368;
    *(uint8_t*)0x7fff001fed8a = t369;
    *(uint8_t*)0x7fff001fed89 = t370;
    *(uint64_t*)0x7fff001fed88 = v4130;

    // 0x1414a51ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t371;
    *(uint8_t*)0x7fff001fed76 = t372;
    *(uint8_t*)0x7fff001fed75 = t373;
    *(uint8_t*)0x7fff001fed74 = t374;
    *(uint8_t*)0x7fff001fed73 = t375;
    *(uint8_t*)0x7fff001fed72 = t376;
    *(uint8_t*)0x7fff001fed71 = t377;
    *(uint64_t*)0x7fff001fed70 = v4143;

    // 0x1414a51b8: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint64_t*)0x7fff001fedf8 = v4156;

    // 0x1414a51c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t378;
    *(uint8_t*)0x7fff001fed6e = t379;
    *(uint8_t*)0x7fff001fed6d = t380;
    *(uint8_t*)0x7fff001fed6c = t381;
    *(uint8_t*)0x7fff001fed6b = t382;
    *(uint8_t*)0x7fff001fed6a = t383;
    *(uint8_t*)0x7fff001fed69 = t384;
    *(uint64_t*)0x7fff001fed68 = v4169;

    // 0x1414a51d1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v4182;

    // 0x1414a51df: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v4195;

    // 0x1414a51ed: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t399;
    *(uint8_t*)0x7fff001fed5e = t400;
    *(uint8_t*)0x7fff001fed5d = t401;
    *(uint8_t*)0x7fff001fed5c = t402;
    *(uint8_t*)0x7fff001fed5b = t403;
    *(uint8_t*)0x7fff001fed5a = t404;
    *(uint8_t*)0x7fff001fed59 = t405;
    *(uint64_t*)0x7fff001fed58 = v4208;

    // 0x1414a524b: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5253: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a528b: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a5292: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a52a9: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a52b7: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a52e4: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xb4;
    *(uint8_t*)0x7fff001fed7e = 0x73;
    *(uint8_t*)0x7fff001fed7d = 0xee;
    *(uint8_t*)0x7fff001fed7c = 0x7a;
    *(uint8_t*)0x7fff001fed7b = 0xc7;
    *(uint8_t*)0x7fff001fed7a = 0xc8;
    *(uint8_t*)0x7fff001fed79 = 0xba;
    *(uint64_t*)0x7fff001fed78 = v4572;

    // 0x1414a5309: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4620;

    // 0x1414a5341: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t406;
    *(uint8_t*)0x7fff001fed9e = t407;
    *(uint8_t*)0x7fff001fed9d = t408;
    *(uint8_t*)0x7fff001fed9c = t409;
    *(uint8_t*)0x7fff001fed9b = t410;
    *(uint8_t*)0x7fff001fed9a = t411;
    *(uint8_t*)0x7fff001fed99 = t412;
    *(uint64_t*)0x7fff001fed98 = v4692;

    // 0x1414a541d: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4934;

    // 0x1414a5467: cmp r9, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x1414a547b: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5041;

    // 0x1414a5533: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v5268;

    // 0x1414a5573: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t421;
    *(uint8_t*)0x7fff001fedae = t422;
    *(uint8_t*)0x7fff001fedad = t423;
    *(uint8_t*)0x7fff001fedac = t424;
    *(uint8_t*)0x7fff001fedab = t425;
    *(uint8_t*)0x7fff001fedaa = t426;
    *(uint8_t*)0x7fff001feda9 = t427;
    *(uint64_t*)0x7fff001feda8 = v5348;

    // 0x1414a5593: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5387;

    // 0x1414a55e3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t428;
    *(uint8_t*)0x7fff001fedbe = t429;
    *(uint8_t*)0x7fff001fedbd = t430;
    *(uint8_t*)0x7fff001fedbc = t431;
    *(uint8_t*)0x7fff001fedbb = t432;
    *(uint8_t*)0x7fff001fedba = t433;
    *(uint8_t*)0x7fff001fedb9 = t434;
    *(uint64_t*)0x7fff001fedb8 = v5482;

    // 0x1414a5724: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5506;

    // 0x1414a5750: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5913;

    // 0x1414a5825: mov r8d, r15d
    *(bytes<0>*)<sym> = t435;

    // 0x1414a5836: mov r9d, r10d
    *(bytes<0>*)<sym> = t436;

    // 0x1414a5847: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6085;

    // 0x1414a584b: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v6190;

    // 0x1414a5859: movzx eax, al
    *(bytes<0>*)<sym> = t451;
    *(bytes<0>*)<sym> = t452;

    // 0x1414a5869: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t453;
    *(uint8_t*)0x7fff001fee76 = t454;
    *(uint8_t*)0x7fff001fee75 = t455;
    *(uint8_t*)0x7fff001fee74 = t456;
    *(uint8_t*)0x7fff001fee73 = t457;
    *(uint8_t*)0x7fff001fee72 = t458;
    *(uint8_t*)0x7fff001fee71 = t459;
    *(uint64_t*)0x7fff001fee70 = v6296;

    // 0x1414a58f5: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
    *(uint64_t*)0x7fff001fee90 = v6457;

    // 0x1414a591e: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v6510;

    // 0x1414a595d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6597;

    // 0x1414a597a: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t474;
    *(uint8_t*)0x7fff001fefb6 = t475;
    *(uint8_t*)0x7fff001fefb5 = t476;
    *(uint8_t*)0x7fff001fefb4 = t477;
    *(uint8_t*)0x7fff001fefb3 = t478;
    *(uint8_t*)0x7fff001fefb2 = t479;
    *(uint8_t*)0x7fff001fefb1 = t480;
    *(uint64_t*)0x7fff001fefb0 = v6632;

    // 0x1414a59cc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t481;
    *(uint8_t*)0x7fff001fefde = t482;
    *(uint8_t*)0x7fff001fefdd = t483;
    *(uint8_t*)0x7fff001fefdc = t484;
    *(uint8_t*)0x7fff001fefdb = t485;
    *(uint8_t*)0x7fff001fefda = t486;
    *(uint8_t*)0x7fff001fefd9 = t487;
    *(uint64_t*)0x7fff001fefd8 = v6725;

    // 0x140400342: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x140400347;

    // 0x14040034f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x3;
    *(uint64_t*)0x7fff001feff8 = 0x140400353;

    // 0x1850: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
